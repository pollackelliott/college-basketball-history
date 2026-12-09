import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import known_good_conformance_scope as scope


class KnownGoodScopeTests(unittest.TestCase):
    def test_only_exact_ordinary_modifications_are_scoped(self):
        for path in scope.SCHEDULING_ONLY:
            with self.subTest(path=path):
                self.assertEqual(scope.classify_diff(f"M\0{path}\0".encode()), "SCOPED")
        combined = "".join(f"M\0{path}\0" for path in sorted(scope.SCHEDULING_ONLY))
        self.assertEqual(scope.classify_diff(combined.encode()), "SCOPED")

    def test_shared_unknown_and_scope_policy_changes_require_all_witnesses(self):
        for path in (
            "tools/remote_implementation_control.py",
            "tools/remote_implementation_runner.py",
            "tools/remote_implementation_verify.py",
            "tools/implementation_stage2.py",
            "tools/remote_implementation_stage2_census.py",
            "tools/remote_implementation_stage2_proposal.py",
            "tools/onboard_school.py",
            "tools/known_good_conformance_scope.py",
            ".github/workflows/all-history-expansion-known-good-conformance.yml",
            ".github/workflows/remote-implementation.yml",
            "tests/unknown_test.py", "data/canonical/games.csv",
        ):
            self.assertEqual(scope.classify_diff(f"M\0{path}\0".encode()), "FULL")

    def test_mixed_unknown_population_requires_full(self):
        p = next(iter(scope.SCHEDULING_ONLY))
        self.assertEqual(scope.classify_diff(f"M\0{p}\0M\0tools/unknown.py\0".encode()), "FULL")

    def test_add_delete_rename_type_empty_and_malformed_require_full(self):
        p = next(iter(scope.SCHEDULING_ONLY))
        for raw in (b"", b"M", b"M\0", b"M\0\xff\0",
                    f"M\0{p}".encode(), f"M\0{p}\0M\0{p}\0".encode(),
                    *(f"{status}\0{p}\0".encode() for status in ("A", "D", "T", "R100", "C100"))):
            with self.subTest(raw=raw):
                self.assertEqual(scope.classify_diff(raw), "FULL")

    def test_real_git_diff_and_live_main_guards(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            remote = root / "remote.git"
            repo = root / "repo"
            def git(*args):
                return subprocess.check_output(["git", "-C", str(repo), *args],
                                               stderr=subprocess.DEVNULL).decode().strip()
            subprocess.run(["git", "init", "--bare", str(remote)], check=True, capture_output=True)
            repo.mkdir()
            git("init", "-b", "main")
            git("config", "user.name", "scope test")
            git("config", "user.email", "scope@example.invalid")
            git("remote", "add", "origin", str(remote))
            relative = "tools/remote_implementation_stage2_continuation.py"
            p = repo / relative
            p.parent.mkdir()
            p.write_text("base\n")
            git("add", ".")
            git("commit", "-m", "base")
            base = git("rev-parse", "HEAD")
            git("push", "origin", "main")
            git("checkout", "-b", "candidate")
            p.write_text("candidate\n")
            git("add", ".")
            git("commit", "-m", "candidate")
            head = git("rev-parse", "HEAD")
            self.assertEqual(scope.classify(repo, base, head), "SCOPED")
            self.assertEqual(scope.classify(repo, base, "0" * 40), "FULL")
            # Keep index and worktree modes synchronized; an index-only
            # chmod leaves a dirty file on Linux and can block checkout.
            p.chmod(0o755)
            git("update-index", "--chmod=+x", relative)
            git("commit", "-m", "mode")
            self.assertEqual(scope.classify(repo, base, git("rev-parse", "HEAD")), "FULL")
            # Restore the otherwise eligible candidate so the stale-main
            # assertion tests main advancement, not the prior mode change.
            git("reset", "--hard", head)
            self.assertEqual(scope.classify(repo, base, head), "SCOPED")
            self.assertEqual(git("status", "--porcelain"), "")
            git("checkout", "main")
            p.write_text("main advanced\n")
            git("add", ".")
            git("commit", "-m", "advance main")
            git("push", "origin", "main")
            git("checkout", "candidate")
            self.assertEqual(scope.classify(repo, base, git("rev-parse", "HEAD")), "FULL")

    def test_transport_error_defaults_full(self):
        with patch.object(scope.subprocess, "check_output", side_effect=OSError("offline")):
            self.assertEqual(scope.classify(Path("."), "a"*40, "b"*40), "FULL")

    def test_workflow_uses_base_classifier_and_rechecks_scoped_result(self):
        workflow = (ROOT / ".github/workflows/all-history-expansion-known-good-conformance.yml").read_text()
        self.assertEqual(workflow.count('git show "$BASE_SHA:tools/known_good_conformance_scope.py"'), 2)
        self.assertIn("needs: [conformance-scope, known-good-witness]", workflow)
        self.assertIn('test "$MATRIX_RESULT" = "skipped"', workflow)
        self.assertIn('test "$MATRIX_RESULT" = "success"', workflow)
        self.assertIn("NOT_APPLICABLE_SCHEDULING_ONLY", workflow)
        self.assertIn("school: [vcu, arizona-state, houston, ucf]", workflow)


if __name__ == "__main__":
    unittest.main()
