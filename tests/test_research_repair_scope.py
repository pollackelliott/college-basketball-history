import subprocess
import tempfile
import unittest
from pathlib import Path
from tools.research_repair_scope import scope_receipt


class ResearchRepairScopeTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.repo = Path(self.temp.name)
        self.git("init", "-q")
        self.git("config", "user.name", "Test")
        self.git("config", "user.email", "test@example.invalid")
        for name in ("tools/repair.py", "tests/test_repair.py",
                     "tools/research_stage7_runner.py", "data/shared.csv"):
            path = self.repo / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("old\n")
        self.git("add", ".")
        self.git("commit", "-qm", "base")
        self.base = self.git("rev-parse", "HEAD")

    def git(self, *args):
        return subprocess.check_output(["git", "-C", str(self.repo), *args],
                                       text=True).strip()

    def change(self, name, value="new\n"):
        (self.repo / name).write_text(value)

    def commit(self):
        self.git("add", "-A")
        self.git("commit", "-qm", "candidate")
        return self.git("rev-parse", "HEAD"), self.git("rev-parse", "HEAD^{tree}")

    def test_exact_repair_scope_only(self):
        self.change("tools/repair.py")
        self.change("tests/test_repair.py")
        candidate, tree = self.commit()
        receipt = scope_receipt(self.repo, self.base, candidate, tree,
                                ("tools/repair.py", "tests/test_repair.py"))
        self.assertEqual(receipt["status"], "PASS")
        self.assertFalse(receipt["runtime_admitted"])
        self.assertFalse(receipt["research_frozen"])
        self.assertEqual(len(receipt["changed_files"]), 2)

    def test_unrelated_data_rejected(self):
        self.change("tools/repair.py")
        self.change("data/shared.csv")
        candidate, tree = self.commit()
        with self.assertRaises(ValueError):
            scope_receipt(self.repo, self.base, candidate, tree, ("tools/repair.py",))

    def test_verifier_change_rejected_even_if_listed(self):
        self.change("tools/research_stage7_runner.py")
        candidate, tree = self.commit()
        with self.assertRaises(ValueError):
            scope_receipt(self.repo, self.base, candidate, tree,
                          ("tools/research_stage7_runner.py",))

    def test_wrong_tree_or_parent_rejected(self):
        self.change("tools/repair.py")
        candidate, tree = self.commit()
        with self.assertRaises(ValueError):
            scope_receipt(self.repo, self.base, candidate, "0"*40, ("tools/repair.py",))
        self.change("tools/repair.py", "later\n")
        later, later_tree = self.commit()
        with self.assertRaises(ValueError):
            scope_receipt(self.repo, self.base, later, later_tree, ("tools/repair.py",))

    def test_symlink_rejected(self):
        path = self.repo / "tools/repair.py"
        path.unlink()
        path.symlink_to("../data/shared.csv")
        candidate, tree = self.commit()
        with self.assertRaises(ValueError):
            scope_receipt(self.repo, self.base, candidate, tree, ("tools/repair.py",))


if __name__ == "__main__":
    unittest.main()
