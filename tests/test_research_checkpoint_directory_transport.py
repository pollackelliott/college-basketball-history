import hashlib
import json
import subprocess
import tempfile
import unittest
import zipfile
from pathlib import Path
from tools.research_checkpoint_directory_transport import materialize


class CheckpointDirectoryTransportTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.repo = self.root / "repo"
        self.repo.mkdir()
        self.git("init", "-q")
        self.git("config", "user.name", "test")
        self.git("config", "user.email", "test@example.invalid")
        self.path = "research/test/stage3b/checkpoint"
        self.checkpoint = self.repo / self.path
        self.checkpoint.mkdir(parents=True)
        self.data = b"raw,field\r\n" * 240000
        (self.checkpoint / "stage3b-working-ledger.csv").write_bytes(self.data)
        (self.checkpoint / "stage4-authoring").mkdir()
        (self.checkpoint / "stage4-authoring/opponents.csv").write_bytes(b"key\nexample\n")
        self.files = {}
        for p in self.checkpoint.rglob("*"):
            if p.is_file():
                data = p.read_bytes()
                self.files[p.relative_to(self.checkpoint).as_posix()] = {
                    "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()
                }

    def git(self, *args):
        return subprocess.check_output(["git", "-C", str(self.repo), *args]).decode().strip()

    def commit(self):
        (self.checkpoint / "checkpoint-manifest.json").write_text(json.dumps({"files": self.files}))
        self.git("add", "--", self.path)
        self.git("commit", "-qm", "checkpoint")
        sha = self.git("rev-parse", "HEAD")
        blob = self.git("rev-parse", sha + ":" + self.path + "/checkpoint-manifest.json")
        return sha, blob

    def test_large_ledger_nested_members_exact_zip(self):
        sha, blob = self.commit()
        output = self.root / "out"
        proof = materialize(self.repo, sha, self.path, blob, output)
        self.assertEqual(proof["manifested_members"], 2)
        with zipfile.ZipFile(output / "stage3b-checkpoint.zip") as z:
            self.assertEqual(z.read("stage3b-working-ledger.csv"), self.data)
            self.assertEqual(z.read("checkpoint-manifest.json"),
                             (self.checkpoint / "checkpoint-manifest.json").read_bytes())
        proof2 = materialize(self.repo, sha, self.path, blob, self.root / "out2")
        self.assertEqual(proof["checkpoint_zip_sha256"], proof2["checkpoint_zip_sha256"])

    def test_hash_mismatch_fails_closed(self):
        self.files["stage3b-working-ledger.csv"]["sha256"] = "0" * 64
        sha, blob = self.commit()
        with self.assertRaisesRegex(ValueError, "integrity mismatch"):
            materialize(self.repo, sha, self.path, blob, self.root / "out")

    def test_extra_member_fails_closed(self):
        (self.checkpoint / "extra").write_bytes(b"extra")
        sha, blob = self.commit()
        with self.assertRaisesRegex(ValueError, "member mismatch"):
            materialize(self.repo, sha, self.path, blob, self.root / "out")

    def test_wrong_manifest_and_unsafe_path_fail_closed(self):
        sha, blob = self.commit()
        with self.assertRaisesRegex(ValueError, "manifest blob mismatch"):
            materialize(self.repo, sha, self.path, "0" * 40, self.root / "out")
        with self.assertRaisesRegex(ValueError, "invalid checkpoint path"):
            materialize(self.repo, sha, "research/../other", blob, self.root / "out")
