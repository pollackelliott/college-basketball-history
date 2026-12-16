import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from research_repair_certification import request_identity, PROFILE, PATHS, REQUEST


class TrustedRepairRequestTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name)
        self.git("init", "-q")
        self.git("config", "user.name", "Test")
        self.git("config", "user.email", "test@example.invalid")
        for name in (*PATHS, "tools/research_stage7_runner.py", "data/shared.csv"):
            self.write(name, "old\n")
        self.base = self.commit("base")
        for name in PATHS:
            self.write(name, "new\n")
        self.candidate = self.commit("candidate")
        self.tree = self.git("rev-parse", "HEAD^{tree}")
        self.req = {
            "mode": "STAGE7_FREEZE_CANDIDATE_VALIDATION",
            "protected_main_sha": self.base, "runtime_sha": self.candidate,
            "research_base_sha": self.base, "school_key": "test-school",
            "researched_inception_season": "1900-1901",
            "stage6_commit": "1"*40, "stage6_receipt_path": "research/test-school/stage6.json",
            "stage6_receipt_blob": "2"*40, "stage6_checkpoint_sha256": "3"*64,
            "owner_scan_commit": "4"*40, "owner_scan_path": "research/test-school/owner.json",
            "owner_scan_blob": "5"*40, "input_commit": "6"*40,
            "input_path": "research/test-school/input.zip",
            "input_blob": "7"*40, "input_sha256": "8"*64,
        }

    def git(self, *args):
        return subprocess.check_output(["git", "-C", str(self.repo), *args],
                                       text=True).strip()

    def write(self, name, value):
        path = self.repo / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(value)

    def commit(self, message):
        self.git("add", "-A")
        self.git("commit", "-qm", message)
        return self.git("rev-parse", "HEAD")

    def request(self, extra=None):
        self.write(REQUEST, json.dumps(self.req))
        if extra:
            self.write(extra, "unapproved\n")
        request = self.commit("request")
        self.git("checkout", "-q", "--detach", self.base)
        return request

    def test_exact_scope_non_authorizing(self):
        req, proof = request_identity(self.repo, self.request(), self.tree, PROFILE)
        self.assertEqual(req, self.req)
        self.assertFalse(proof["runtime_admitted"])
        self.assertFalse(proof["research_frozen"])
        self.assertEqual(len(proof["scope"]["changed_files"]), 2)

    def test_reject_wrong_tree_or_profile(self):
        request = self.request()
        for tree, profile in (("0"*40, PROFILE), (self.tree, "ANY_PYTHON")):
            with self.subTest(profile=profile), self.assertRaises(ValueError):
                request_identity(self.repo, request, tree, profile)

    def test_reject_cross_school_authority(self):
        self.req["owner_scan_path"] = "research/other-school/owner.json"
        with self.assertRaises(ValueError):
            request_identity(self.repo, self.request(), self.tree, PROFILE)

    def test_reject_production_mode_relabel(self):
        self.req["mode"] = "STAGE7_FREEZE"
        with self.assertRaises(ValueError):
            request_identity(self.repo, self.request(), self.tree, PROFILE)

    def test_reject_request_with_unrelated_mutation(self):
        with self.assertRaises(ValueError):
            request_identity(self.repo, self.request("data/shared.csv"), self.tree, PROFILE)

    def test_reject_candidate_verifier_changes(self):
        self.write("tools/research_stage7_runner.py", "tampered\n")
        self.git("add", "-A")
        self.git("commit", "--amend", "--no-edit", "-q")
        self.candidate = self.git("rev-parse", "HEAD")
        self.tree = self.git("rev-parse", "HEAD^{tree}")
        self.req["runtime_sha"] = self.candidate
        with self.assertRaises(ValueError):
            request_identity(self.repo, self.request(), self.tree, PROFILE)


if __name__ == "__main__":
    unittest.main()
