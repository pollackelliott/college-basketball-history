import hashlib
import tempfile
import unittest
import warnings
import zipfile
from pathlib import Path
from tools.research_freeze_acceptance_replay import PACKAGE, verify_stage6_package


class ImmutableFreezePackageTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.parent = self.root / "stage6.zip"
        self.package = self.root / "package.zip"
        self.member = "accepted/package.zip"
        self.write_package()
        self.write_parent()

    def write_package(self, names=PACKAGE):
        with zipfile.ZipFile(self.package, "w") as archive:
            for name in sorted(names):
                archive.writestr(name, "fixture " + name)

    def write_parent(self, payload=None, duplicate=False):
        with zipfile.ZipFile(self.parent, "w") as archive:
            archive.writestr(self.member, self.package.read_bytes()
                             if payload is None else payload)
            if duplicate:
                with warnings.catch_warnings():
                    warnings.simplefilter("ignore", UserWarning)
                    archive.writestr(self.member, self.package.read_bytes())

    def sha(self, path):
        return hashlib.sha256(path.read_bytes()).hexdigest()

    def verify(self, **overrides):
        kwargs = dict(stage6_sha256=self.sha(self.parent),
                      package_sha256=self.sha(self.package),
                      package_member=self.member)
        kwargs.update(overrides)
        return verify_stage6_package(self.parent, self.package, **kwargs)

    def test_exact_nested_zip_and_member_hashes(self):
        proof = self.verify()
        self.assertEqual(set(proof["members"]), PACKAGE)
        self.assertEqual(proof["package_sha256"], self.sha(self.package))

    def test_wrong_parent_or_package_digest(self):
        for field in ("stage6_sha256", "package_sha256"):
            with self.subTest(field=field), self.assertRaises(ValueError):
                self.verify(**{field: "0"*64})

    def test_different_nested_bytes(self):
        self.write_parent(payload=b"different")
        with self.assertRaises(ValueError):
            self.verify()

    def test_duplicate_nested_member(self):
        self.write_parent(duplicate=True)
        with self.assertRaises(ValueError):
            self.verify()

    def test_missing_or_extra_package_member(self):
        for names in (PACKAGE - {"notes.md"}, PACKAGE | {"other.csv"}):
            self.write_package(names)
            self.write_parent()
            with self.assertRaises(ValueError):
                self.verify()

    def test_untrusted_nested_path(self):
        with self.assertRaises(ValueError):
            self.verify(package_member="../package.zip")


if __name__ == "__main__":
    unittest.main()
