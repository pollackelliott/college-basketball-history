import os
import subprocess
import tempfile
import textwrap
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

WORKFLOW = ROOT / ".github/workflows/opponent-identity-tooling-validation.yml"


class FrozenReleasePrRevalidationWorkflowTests(unittest.TestCase):
    def test_bundled_workflow_supports_reopen_live_main_revalidation(self):
        source = WORKFLOW.read_text(encoding="utf-8")

        self.assertIn("types: [opened, synchronize, reopened]", source)
        self.assertIn('ref: ${{ github.event.pull_request.head.sha }}', source)
        self.assertIn(
            'git fetch --no-tags origin "+refs/heads/main:refs/remotes/origin/main"',
            source,
        )
        self.assertIn('git merge --no-ff --no-edit "$EXPECTED_HEAD_SHA"', source)
        self.assertIn('test "$(git rev-parse HEAD^1)" = "$live_main"', source)
        self.assertIn('test "$(git rev-parse HEAD^2)" = "$EXPECTED_HEAD_SHA"', source)
        self.assertIn("git ls-remote origin refs/heads/main", source)
        self.assertIn("LIVE_MAIN_STABILITY=PASS", source)
        self.assertIn("  validate:", source)
        self.assertIn("  rehearse:", source)
        self.assertNotIn(
            'refs/pull/${{ github.event.pull_request.number }}/merge',
            source,
        )
        self.assertNotIn(
            'EXPECTED_BASE_SHA: ${{ github.event.pull_request.base.sha }}',
            source,
        )
        self.assertNotIn("assigned", source)

        self.assertFalse(
            (ROOT / ".github/workflows/opponent-identity-transaction-validation.yml").exists()
        )


    def test_parallel_workers_bind_exact_candidate_and_colocate_full_suite(self):
        source = WORKFLOW.read_text(encoding="utf-8")
        validate, rest = source.split("  validate:\n", 1)[1].split("  rehearse-transaction:\n", 1)
        transaction, join = rest.split("  rehearse:\n", 1)
        self.assertNotIn("    needs:", validate)
        self.assertNotIn("    needs:", transaction)
        self.assertIn("needs: [validate, rehearse-transaction]", join)
        self.assertIn("if: always()", join)
        self.assertEqual(source.count("python -m unittest discover -s tests -v"), 2)
        self.assertNotIn("Run full repository test suite", validate)
        self.assertIn("Run full repository test suite on transaction runtime", transaction)
        self.assertNotIn("Run full repository tests before lifecycle validation", transaction)
        self.assertIn("Validate disposable post-transaction repository", transaction)
        self.assertIn("working-directory: /tmp/opponent-identity-rehearsal", transaction)
        self.assertIn("python -m unittest discover -s tests -v", transaction)
        self.assertLess(transaction.index("id: suite-binding"),
                        transaction.index("Run full repository test suite on transaction runtime"))
        self.assertLess(transaction.index("Run full repository test suite on transaction runtime"),
                        transaction.index("Run All-History expansion implementation acceptance gate"))
        self.assertLess(transaction.index("Validate disposable post-transaction repository"),
                        transaction.index("id: final-runtime"))
        self.assertIn('test "$binding" = "$EXPECTED_BINDING"', transaction)
        self.assertIn('test "$TRANSACTION_BINDING" = "$FULL_SUITE_BINDING"', join)
        self.assertIn('test "$TRANSACTION_BINDING" = "$FINAL_TRANSACTION_BINDING"', join)
        self.assertIn('test "$VALIDATE_CANDIDATE" = "$TRANSACTION_CANDIDATE"', join)
        binding = validate.split("id: suite-binding", 1)[1].split("      - name:", 1)[0]
        other = transaction.split("id: suite-binding", 1)[1].split("      - name:", 1)[0]
        self.assertEqual(binding, other)
        for marker in ("HEAD^1", "HEAD^2", "HEAD^{tree}", "git status --porcelain",
                       "ImageOS", "ImageVersion", "RUNNER_OS", "RUNNER_ARCH", "python -VV"):
            self.assertIn(marker, binding)

    def test_shared_suite_join_fails_closed_on_unmatched_proof(self):
        source = WORKFLOW.read_text(encoding="utf-8")
        join = source.split("  rehearse:\n", 1)[1]
        script = textwrap.dedent(join.split("        run: |\n", 1)[1])
        main = "a" * 40
        binding = "b" * 64
        candidate = "d" * 64
        independent_runtime = "e" * 64
        with tempfile.TemporaryDirectory() as directory:
            gh = Path(directory) / "gh"
            gh.write_text('#!/bin/sh\nif [ "$MOCK_GH_FAIL" = 1 ]; then exit 1; fi\nprintf "%s\\n" "$MOCK_MAIN"\n')
            gh.chmod(0o755)
            baseline = dict(os.environ, PATH=directory + os.pathsep + os.environ["PATH"],
                            GITHUB_REPOSITORY="fixture/repository",
                            VALIDATE_RESULT="success", TRANSACTION_RESULT="success",
                            VALIDATE_BINDING=independent_runtime, TRANSACTION_BINDING=binding,
                            VALIDATE_CANDIDATE=candidate, TRANSACTION_CANDIDATE=candidate,
                            FULL_SUITE_BINDING=binding, FINAL_TRANSACTION_BINDING=binding,
                            VALIDATE_MAIN=main, TRANSACTION_MAIN=main,
                            MOCK_MAIN=main, MOCK_GH_FAIL="0")
            cases = (
                ({}, True),  # Distinct hosted images, identical candidate.
                ({"VALIDATE_BINDING": binding}, True),  # Same image also valid.
                ({"VALIDATE_BINDING": "bad-runtime"}, False),
                ({"VALIDATE_CANDIDATE": ""}, False),
                ({"TRANSACTION_CANDIDATE": "f" * 64}, False),
                ({"TRANSACTION_CANDIDATE": ""}, False),
                ({"FULL_SUITE_BINDING": ""}, False),
                ({"FULL_SUITE_BINDING": "f" * 64}, False),
                ({"FINAL_TRANSACTION_BINDING": ""}, False),
                ({"FINAL_TRANSACTION_BINDING": "f" * 64}, False),
                ({"TRANSACTION_BINDING": ""}, False),
                ({"TRANSACTION_BINDING": "bad-runtime"}, False),
                ({"VALIDATE_RESULT": "failure"}, False),
                ({"TRANSACTION_RESULT": "skipped"}, False),
                ({"VALIDATE_BINDING": ""}, False),
                ({"TRANSACTION_BINDING": "c" * 64}, False),
                ({"VALIDATE_MAIN": "not-a-sha"}, False),
                ({"TRANSACTION_MAIN": "c" * 40}, False),
                ({"MOCK_MAIN": "c" * 40}, False),
                ({"MOCK_GH_FAIL": "1"}, False),
            )
            for changes, expected in cases:
                with self.subTest(changes=changes):
                    result = subprocess.run(["bash", "-c", script], env=dict(baseline, **changes),
                                            capture_output=True, text=True, check=False)
                    self.assertEqual(result.returncode == 0, expected, result.stderr)
                    self.assertEqual("EXACT_SHARED_FULL_SUITE_AND_TRANSACTION=PASS" in result.stdout, expected)


if __name__ == "__main__":
    unittest.main()
