import sys
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from ci_stage2_rehearsal_scope import RESEARCH_PATHS, BOOTSTRAP_PATHS, route_for_paths, exact_scope


class ScopeTests(unittest.TestCase):
    def test_exact_research_transport_scope(self):
        self.assertEqual(route_for_paths(RESEARCH_PATHS, "pull_request"), "DISJOINT")
        self.assertEqual(route_for_paths(BOOTSTRAP_PATHS, "pull_request", bootstrap=True), "DISJOINT")
        self.assertEqual(route_for_paths(BOOTSTRAP_PATHS, "pull_request"), "REPLAY")
        self.assertEqual(route_for_paths(BOOTSTRAP_PATHS - {
            "tests/test_frozen_release_pr_revalidation_workflow.py"
        }, "pull_request", bootstrap=True), "REPLAY")
        self.assertEqual(route_for_paths(RESEARCH_PATHS | BOOTSTRAP_PATHS, "pull_request",
                                         bootstrap=True), "REPLAY")
        self.assertEqual(route_for_paths({".github/workflows/stage2-candidate-runtime-rehearsal.yml"},
                                         "pull_request", bootstrap=True), "REPLAY")

    def test_mixed_unknown_empty_and_explicit_dispatch_replay(self):
        for path in ("tools/onboarding_plan.py", "tools/remote_implementation_control.py",
                     "tools/research_stage5.py", "data/canonical/games.csv",
                     "tests/test_stage2_candidate_runtime_rehearsal.py",
                     ".github/workflows/remote-implementation.yml"):
            with self.subTest(path=path):
                self.assertEqual(route_for_paths(RESEARCH_PATHS | {path}, "pull_request"), "REPLAY")
        self.assertEqual(route_for_paths([], "pull_request"), "REPLAY")
        self.assertEqual(route_for_paths(RESEARCH_PATHS, "workflow_dispatch"), "REPLAY")

    def test_exact_git_scope_and_moved_authority(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            repo, remote = root / "candidate", root / "remote"
            def git(*args, cwd=root):
                return subprocess.check_output(["git", *args], cwd=cwd, stderr=subprocess.STDOUT,
                                               text=True).strip()
            git("init", "--bare", str(remote))
            git("init", "-b", "main", str(repo))
            git("config", "user.email", "fixture@example.invalid", cwd=repo)
            git("config", "user.name", "Fixture", cwd=repo)
            git("commit", "--allow-empty", "-m", "main", cwd=repo)
            base = git("rev-parse", "HEAD", cwd=repo)
            git("remote", "add", "origin", str(remote), cwd=repo)
            git("push", "origin", "main", cwd=repo)
            git("checkout", "-b", "tooling/research", cwd=repo)
            path = repo / "tools/research_stage4.py"
            path.parent.mkdir()
            path.write_text("# fixture\n")
            git("add", ".", cwd=repo)
            git("commit", "-m", "research", cwd=repo)
            head = git("rev-parse", "HEAD", cwd=repo)
            git("push", "origin", "tooling/research", cwd=repo)
            self.assertEqual(exact_scope(repo, base, head, "tooling/research", "pull_request"), "DISJOINT")
            git("push", "origin", "HEAD:main", cwd=repo)
            with self.assertRaisesRegex(SystemExit, "authority moved"):
                exact_scope(repo, base, head, "tooling/research", "pull_request")

    def test_existing_replay_stays_guarded_and_disjoint_route_rechecks(self):
        text = (ROOT / ".github/workflows/stage2-candidate-runtime-rehearsal.yml").read_text()
        section = text.split("      - name: Resolve exact PR-head", 1)[1].split(
            "      - name: Prove disjoint Research", 1)[0]
        self.assertEqual(section.count("steps.scope.outputs.route != 'DISJOINT'"), 20)
        self.assertIn("--require-disjoint", text)
        self.assertIn("github.event_name == 'workflow_dispatch'", section)
        self.assertIn("Test read-only Stage 1 applicability and existing candidate safety", text)

    def test_full_suite_and_transaction_share_runtime(self):
        text = (ROOT / ".github/workflows/opponent-identity-tooling-validation.yml").read_text()
        validation, rest = text.split("  rehearse-transaction:", 1)
        transaction, join = rest.split("  rehearse:", 1)
        self.assertNotIn("Run full repository test suite", validation)
        self.assertIn("Run full repository test suite on transaction runtime", transaction)
        self.assertIn("python -m unittest discover -s tests -v", transaction)
        self.assertIn("EXACT_TRANSACTION_RUNTIME_STABILITY=PASS", transaction)
        self.assertIn('"$ImageOS" "$ImageVersion" "$RUNNER_OS" "$RUNNER_ARCH" "$python_version"', transaction)
        for assertion in ('test "$VALIDATE_CANDIDATE" = "$TRANSACTION_CANDIDATE"',
                          'test "$TRANSACTION_BINDING" = "$FULL_SUITE_BINDING"',
                          'test "$TRANSACTION_BINDING" = "$FINAL_TRANSACTION_BINDING"',
                          'test "$VALIDATE_RESULT" = success',
                          'test "$TRANSACTION_RESULT" = success',
                          'test "$live_main" = "$VALIDATE_MAIN"'):
            self.assertIn(assertion, join)


if __name__ == "__main__":
    unittest.main()
