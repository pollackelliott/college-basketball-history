import sys
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"
sys.path.insert(0, str(TOOLS))

from check_site_data_freshness import copy_repository, freshness_report  # noqa: E402


class SiteDataFreshnessTests(unittest.TestCase):
    def test_disposable_copy_retains_history_and_actual_worktree(self):
        with tempfile.TemporaryDirectory() as d:
            source = Path(d) / "source"
            source.mkdir()
            def git(root, *args):
                return subprocess.check_output(["git", "-C", str(root), *args],
                                               text=True, stderr=subprocess.STDOUT).strip()
            git(source, "init")
            git(source, "config", "user.name", "Fixture")
            git(source, "config", "user.email", "fixture@example.invalid")
            (source / "evidence.csv").write_text("original\n")
            (source / "deleted.txt").write_text("present\n")
            git(source, "add", ".")
            git(source, "commit", "-m", "original")
            original = git(source, "rev-parse", "HEAD")
            (source / "evidence.csv").write_text("normalized\n")
            git(source, "add", ".")
            git(source, "commit", "-m", "display change")
            head = git(source, "rev-parse", "HEAD")
            git(source, "checkout", "--detach", head)
            (source / "evidence.csv").write_text("dirty input\n")
            (source / "deleted.txt").unlink()
            (source / ".onboarding").mkdir()
            (source / ".onboarding" / "private").write_text("excluded")
            git(source, "config", "test.private", "source-only")
            before = git(source, "status", "--porcelain")
            destination = Path(d) / "disposable"
            copy_repository(source, destination)
            self.assertEqual(git(destination, "rev-parse", "HEAD"), head)
            self.assertEqual(git(destination, "show", original + ":evidence.csv"), "original")
            self.assertEqual((destination / "evidence.csv").read_text(), "dirty input\n")
            self.assertFalse((destination / "deleted.txt").exists())
            self.assertFalse((destination / ".onboarding").exists())
            self.assertTrue((destination / ".git").is_dir())
            self.assertNotIn("test.private", git(destination, "config", "--local", "--list"))
            self.assertEqual(git(source, "status", "--porcelain"), before)
            self.assertEqual(git(source, "rev-parse", "HEAD"), head)

    def test_plain_copy_does_not_invent_history(self):
        with tempfile.TemporaryDirectory() as d:
            source = Path(d) / "source"
            source.mkdir()
            (source / "evidence.csv").write_text("input\n")
            destination = Path(d) / "disposable"
            copy_repository(source, destination)
            self.assertFalse((destination / ".git").exists())
            self.assertEqual((destination / "evidence.csv").read_text(), "input\n")

    def test_committed_public_json_matches_deterministic_rebuild(self):
        report = freshness_report(ROOT)
        self.assertEqual(
            report["stale_paths"],
            [],
            "Committed site/data is stale relative to canonical/reference inputs. "
            "Run `python tools/build_site_data.py --apply` and commit every changed "
            "generated JSON file before Preview/release. Stale paths: "
            + ", ".join(report["stale_paths"][:20]),
        )


if __name__ == "__main__":
    unittest.main()
