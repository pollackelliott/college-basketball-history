import subprocess
import sys
import tempfile
import unittest
from contextlib import chdir
from pathlib import Path
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = ROOT / ".github/workflows/remote-implementation.yml"
TOOLS = ROOT / "tools"
sys.path.insert(0, str(TOOLS))

import remote_implementation_io  # noqa: E402
from remote_implementation_control import publish_ref_cas, remote_head  # noqa: E402


class RemoteImplementationWorkflowRuntimeAuthorityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.workflow = WORKFLOW.read_text(encoding="utf-8")

    def test_request_processing_authenticates_and_executes_exact_main_runner(self):
        text = self.workflow
        self.assertIn(
            "protected_main_sha: ${{ steps.detect.outputs.protected_main_sha }}",
            text,
        )
        self.assertIn(
            'print("protected_main_sha="+str(request.get("expected_protected_main_sha","")))',
            text,
        )
        self.assertIn(
            'git fetch --no-tags origin "+refs/heads/main:refs/remotes/origin/main"',
            text,
        )
        self.assertIn(
            'actual_main="$(git rev-parse refs/remotes/origin/main)"',
            text,
        )
        self.assertIn(
            'if [[ "$actual_main" != "$expected_main" ]]; then',
            text,
        )
        self.assertIn(
            "ref: ${{ steps.detect.outputs.protected_main_sha }}\n"
            "          path: runtime",
            text,
        )
        self.assertIn(
            'working-directory: control\n'
            "        env:\n"
            "          GH_TOKEN: ${{ github.token }}\n"
            "          CBB_VERCEL_PREVIEW_AUTOMATION_BYPASS_SECRET: ${{ (steps.detect.outputs.operation == 'RELEASE_PREVIEW_VERIFY' || steps.detect.outputs.operation == 'RELEASE_GATE2_APPROVAL') && secrets.CBB_VERCEL_PREVIEW_AUTOMATION_BYPASS_SECRET || '' }}\n"
            '        run: python "$GITHUB_WORKSPACE/runtime/tools/remote_implementation_runner.py"',
            text,
        )

    def test_pending_refresh_expansion_or_rebootstrap_verification_uses_current_verifier_only_after_linear_advance(self):
        text = self.workflow
        self.assertIn(
            "pending_operation: ${{ steps.detect.outputs.pending_operation }}",
            text,
        )
        self.assertIn(
            "verification_runtime_sha: ${{ steps.authenticate.outputs.verification_runtime_sha }}",
            text,
        )
        self.assertIn(
            'if [[ "${{ steps.detect.outputs.has_request }}" == "true" || "${{ steps.detect.outputs.has_expansion_startup }}" == "true" ]]; then',
            text,
        )
        self.assertIn(
            "has_expansion_startup: ${{ steps.detect.outputs.has_expansion_startup }}",
            text,
        )
        self.assertIn(
            'if [[ "$pending_operation" != "STAGE2_CURRENT_MAIN_REFRESH" && "$pending_operation" != "EXPANSION_PHASE0" && "$pending_operation" != "EXPANSION_REBOOTSTRAP_FROM_FREEZE" ]]; then',
            text,
        )
        self.assertIn(
            'git merge-base --is-ancestor "$expected_main" "$actual_main"',
            text,
        )
        self.assertIn(
            "Pending verification bound main is no longer an ancestor of protected main",
            text,
        )
        self.assertIn(
            'runtime_sha="$actual_main"',
            text,
        )
        self.assertIn(
            'pending_operation="${{ steps.detect.outputs.pending_operation }}"',
            text,
        )
        recovery = text.split(
            "  fresh-pending-verification-recovery:", 1
        )[1].split(
            "  fresh-owner-gate2-approval-verification:", 1
        )[0]
        self.assertIn(
            "ref: ${{ needs.process-request.outputs.verification_runtime_sha }}",
            recovery,
        )

    def test_stale_control_runner_and_verifier_copies_are_not_executable_paths(self):
        text = self.workflow
        self.assertNotIn("run: python tools/remote_implementation_runner.py", text)
        self.assertNotIn("run: python tools/remote_implementation_verify.py", text)
        self.assertEqual(
            text.count(
                'run: python "$GITHUB_WORKSPACE/runtime/tools/remote_implementation_runner.py"'
            ),
            1,
        )
        verifier_count = text.count(
            'run: python "$GITHUB_WORKSPACE/runtime/tools/remote_implementation_verify.py"'
        )
        self.assertGreater(verifier_count, 0)
        bound_runtime_count = text.count(
            "ref: ${{ needs.process-request.outputs.protected_main_sha }}\n"
            "          path: runtime"
        )
        recovery_runtime_count = text.count(
            "ref: ${{ needs.process-request.outputs.verification_runtime_sha }}\n"
            "          path: runtime"
        )
        self.assertEqual(recovery_runtime_count, 1)
        self.assertEqual(
            bound_runtime_count + recovery_runtime_count,
            verifier_count,
        )

    def test_stage2_phase_continuation_runs_only_from_exact_main_runtime(self):
        text = self.workflow
        runtime_call = (
            'run: python "$GITHUB_WORKSPACE/runtime/tools/'
            'remote_implementation_stage2_continuation.py"'
        )
        self.assertEqual(text.count(runtime_call), 9)
        self.assertNotIn(
            "run: python tools/remote_implementation_stage2_continuation.py",
            text,
        )
        startup = text.split("      - name: Queue authorized ordinary Stage 1 startup continuation", 1)[1].split("      - name: Upload request diagnostics", 1)[0]
        self.assertIn("if: steps.detect.outputs.operation == 'STAGE1_INVENTORY'", startup)
        self.assertIn(runtime_call, startup)
        self.assertLess(text.index("remote_implementation_runner.py"), text.index("Queue authorized ordinary Stage 1 startup continuation"))
        display = text.split("  fresh-stage2-opponent-display-verification:", 1)[1].split("      - name: Upload Stage 2 opponent-display verification diagnostics", 1)[0]
        self.assertIn("Queue authorized single-batch Stage 2 recensus", display)
        self.assertLess(display.index("remote_implementation_verify.py"), display.index(runtime_call))
        phase0 = text.split("  fresh-phase0-verification:", 1)[1].split(
            "  fresh-registered-key-rebase-verification:", 1
        )[0]
        self.assertIn("Queue authorized ordinary Phase 0 census continuation", phase0)
        self.assertIn("if: needs.process-request.outputs.operation == 'PHASE0'", phase0)
        self.assertLess(phase0.index("remote_implementation_verify.py"),
                        phase0.index(runtime_call))
        self.assertIn(
            "Queue authorized Stage 2 census continuation",
            text,
        )
        self.assertIn(
            "Queue authorized Stage 2 proposal continuation",
            text,
        )

        self.assertIn(
            "Resume any authorized Stage 2 phase continuation",
            text,
        )
        self.assertIn(
            "Queue authorized Stage 2 pre-seal continuation",
            text,
        )
        self.assertIn(
            "Queue authorized Stage 2 Gate 1 seal continuation",
            text,
        )
        self.assertIn(
            "Queue authorized Stage 2 sealed-apply continuation",
            text,
        )

    def test_control_checkout_remains_state_authority(self):
        text = self.workflow
        self.assertIn(
            "ref: ${{ github.sha }}\n"
            "          path: control",
            text,
        )
        self.assertIn(
            "ref: control/remote-implementation\n"
            "          path: control",
            text,
        )
        process = text.split(
            "  fresh-owner-gate2-approval-verification:", 1
        )[0]
        self.assertIn("working-directory: control", process)
        self.assertNotIn("working-directory: runtime", process)


    def test_pending_fresh_verification_recovery_never_replays_consumed_request(self):
        text = self.workflow
        self.assertIn(
            "pending_verification: ${{ steps.detect.outputs.pending_verification }}",
            text,
        )
        self.assertIn(
            'used = set(state.get("accepted_request_ids") or [])',
            text,
        )
        self.assertIn(
            'last.get("fresh_runner_verification") == "PENDING"',
            text,
        )
        self.assertIn("fresh-pending-verification-recovery:", text)
        recovery = text.split(
            "  fresh-pending-verification-recovery:", 1
        )[1].split(
            "  fresh-owner-gate2-approval-verification:", 1
        )[0]
        self.assertIn(
            "needs.process-request.outputs.has_request == 'false'",
            recovery,
        )
        self.assertIn(
            "needs.process-request.outputs.pending_verification == 'true'",
            recovery,
        )
        self.assertIn(
            'run: python "$GITHUB_WORKSPACE/runtime/tools/remote_implementation_verify.py"',
            recovery,
        )
        self.assertNotIn("remote_implementation_runner.py", recovery)

    def test_new_request_fails_closed_when_control_workflow_is_stale(self):
        text = self.workflow
        guard = "Require control workflow snapshot to match protected-main scheduling authority"
        self.assertIn(guard, text)
        self.assertIn(
            'cmp --silent "$control_workflow" "$runtime_workflow"',
            text,
        )
        self.assertIn(
            "Control workflow is stale relative to request-bound protected main",
            text,
        )
        self.assertLess(
            text.index(guard),
            text.index("      - name: Process remote Implementation request"),
        )


class RemoteImplementationPhase0ObjectStoreTests(unittest.TestCase):
    def git(self, repo, *args, check=True):
        cp = subprocess.run(
            ["git", *args],
            cwd=repo,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            check=False,
        )
        if check and cp.returncode != 0:
            self.fail(cp.stdout)
        return cp

    def test_phase0_prepared_commit_is_owned_and_publishable_from_runtime(self):
        # Match Actions: independent Git checkouts, process cwd=control,
        # authenticated executable ROOT=runtime, and one remote origin.
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            bare = root / "origin.git"
            seed = root / "seed"
            control = root / "control"
            runtime = root / "runtime"
            self.git(root, "init", "--bare", str(bare))
            self.git(root, "init", str(seed))
            self.git(seed, "config", "user.name", "Test")
            self.git(seed, "config", "user.email", "test@example.com")
            (seed / "state.txt").write_text("initial\n", encoding="utf-8")
            self.git(seed, "add", "state.txt")
            self.git(seed, "commit", "-m", "initial")
            self.git(seed, "branch", "-M", "main")
            self.git(seed, "remote", "add", "origin", str(bare))
            self.git(seed, "push", "origin", "main")
            self.git(root, "clone", "--branch", "main", str(bare), str(control))
            self.git(root, "clone", "--branch", "main", str(bare), str(runtime))
            main_sha = self.git(runtime, "rev-parse", "HEAD").stdout.strip()

            # With the old implicit-cwd helper, the resulting linked worktree
            # belongs to control; its new commit is missing from runtime.
            worktree = None
            with chdir(control), patch.object(remote_implementation_io, "ROOT", runtime):
                try:
                    worktree = remote_implementation_io.add_isolated_worktree(
                        main_sha, "example-school"
                    )
                    (worktree / "state.txt").write_text(
                        "prepared Phase 0\n", encoding="utf-8"
                    )
                    self.git(worktree, "add", "state.txt")
                    self.git(worktree, "commit", "-m", "prepared Phase 0")
                    prepared = self.git(worktree, "rev-parse", "HEAD").stdout.strip()

                    common_dir = Path(
                        self.git(worktree, "rev-parse", "--git-common-dir").stdout.strip()
                    ).resolve()
                    self.assertEqual(common_dir, (runtime / ".git").resolve())
                    self.assertEqual(
                        self.git(runtime, "cat-file", "-t", prepared).stdout.strip(),
                        "commit",
                    )
                    self.assertNotEqual(
                        self.git(control, "cat-file", "-e", prepared, check=False).returncode,
                        0,
                    )

                    # Use the unchanged create-once production CAS, not a direct
                    # push or a manually reconstructed publication mechanism.
                    publish_ref_cas(
                        runtime,
                        branch="data/example-school-onboarding",
                        prepared_commit=prepared,
                        expected_predecessor=None,
                    )
                    self.assertEqual(
                        remote_head(runtime, "data/example-school-onboarding"),
                        prepared,
                    )
                    self.assertEqual(
                        self.git(runtime, "rev-parse", "HEAD").stdout.strip(),
                        main_sha,
                    )
                    self.assertEqual(
                        self.git(control, "rev-parse", "HEAD").stdout.strip(),
                        main_sha,
                    )
                finally:
                    if worktree is not None:
                        self.git(
                            runtime, "worktree", "remove", "--force", str(worktree),
                            check=False,
                        )
                        if worktree.exists():
                            self.git(
                                control, "worktree", "remove", "--force", str(worktree),
                                check=False,
                            )




if __name__ == "__main__":
    unittest.main()
