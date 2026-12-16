import copy
import hashlib
import io
import json
import unittest
import zipfile

from research_repair_freeze_packet import canonical
from research_repair_freeze_recovery import authenticate_run, authenticate_archive, WORKFLOW


class TrustedArtifactRecoveryTests(unittest.TestCase):
    def setUp(self):
        self.repo = "fixture/project"
        self.main = "1"*40
        self.candidate = "2"*40
        self.request = "3"*40
        self.parent = "4"*40
        self.run = {"id": 123, "run_attempt": 1, "repository": {"full_name": self.repo},
                    "path": WORKFLOW, "event": "workflow_dispatch", "head_branch": "main",
                    "head_sha": self.main, "status": "completed", "conclusion": "success"}
        self.jobs = {"total_count": 2, "jobs": [
            {"name": name, "run_id": 123, "run_attempt": 1, "head_sha": self.main,
             "status": "completed", "conclusion": "success"}
            for name in ("author", "independent")]}
        self.archive = b"fixture only"
        self.sha = lambda b: hashlib.sha256(b).hexdigest()
        self.independent = {"freeze": {"zip_sha256": self.sha(self.archive)}}
        self.cert = {"kind": "TRUSTED_EXPANSION_REPAIR_CANDIDATE_CERTIFICATE",
                     "status": "PASS", "candidate_only": True, "research_frozen": False,
                     "runtime_admitted": False, "implementation_authorized": False,
                     "verifier_runtime": self.main,
                     "request_scope": {"school_key": "fixture", "request_sha": self.request,
                                       "scope": {"candidate": self.candidate}},
                     "independent_result": self.independent}
        self.receipt = {"school_key": "fixture", "workflow_run": "123", "workflow_attempt": "1",
                        "trusted_verifier": self.main, "protected_main_sha": self.main,
                        "request_sha": self.request, "candidate": self.candidate,
                        "authority": {"commit": self.parent}, "freeze_sha256": self.sha(self.archive),
                        "certificate_sha256": self.sha(canonical(self.cert))}
        root = "research/fixture/stage7/repair-freeze/"
        self.packet = {"kind": "PREPARED_RESEARCH_FREEZE_PUBLICATION_PACKET",
                       "status": "PREPARED_NOT_PUBLISHED", "research_frozen": False,
                       "runtime_admitted": False, "implementation_authorized": False,
                       "receipt": self.receipt, "expected_ref": "refs/heads/research/fixture",
                       "expected_parent": self.parent, "archive_path": root+"expansion-research-freeze.zip",
                       "receipt_path": root+"freeze-receipt.json",
                       "certificate_path": root+"trusted-candidate-certificate.json",
                       "archive_sha256": self.sha(self.archive),
                       "certificate_sha256": self.receipt["certificate_sha256"],
                       "receipt_sha256": self.sha(canonical(self.receipt))}

    def fixture(self, extra=None):
        members = {"publication-packet.json": canonical(self.packet),
                   "freeze-receipt.json": canonical(self.receipt),
                   "trusted-candidate-certificate.json": canonical(self.cert),
                   "author-output/author-receipt.json": b"{}",
                   "author-output/independent-verification.json": canonical(self.independent),
                   "author-output/expansion-research-freeze.zip": self.archive}
        if extra:
            members.update(extra)
        data = io.BytesIO()
        with zipfile.ZipFile(data, "w") as z:
            for name, raw in members.items():
                z.writestr(name, raw)
        raw = data.getvalue()
        artifact = {"name": "trusted-repair-certificate-123-1", "expired": False,
                    "size_in_bytes": len(raw), "digest": "sha256:"+self.sha(raw),
                    "workflow_run": {"id": 123, "head_sha": self.main}}
        return raw, artifact

    def test_exact_provenance_and_bytes(self):
        raw, artifact = self.fixture()
        authenticate_run(self.repo, 123, 1, self.run, self.jobs, artifact)
        self.assertEqual(authenticate_archive(raw, self.run, artifact), self.packet)

    def test_reject_candidate_branch_or_wrong_workflow(self):
        _, artifact = self.fixture()
        for key, value in (("head_branch", "tooling/candidate"), ("path", "other.yml"),
                           ("run_attempt", 2), ("conclusion", "failure")):
            with self.subTest(key=key), self.assertRaises(ValueError):
                authenticate_run(self.repo, 123, 1, {**self.run, key: value}, self.jobs, artifact)

    def test_reject_missing_fresh_job(self):
        _, artifact = self.fixture()
        jobs = copy.deepcopy(self.jobs)
        jobs["jobs"][1]["conclusion"] = "skipped"
        with self.assertRaises(ValueError):
            authenticate_run(self.repo, 123, 1, self.run, jobs, artifact)

    def test_reject_archive_mutation(self):
        raw, artifact = self.fixture()
        with self.assertRaises(ValueError):
            authenticate_archive(raw + b"x", self.run, artifact)

    def test_reject_wrong_school_destination(self):
        self.packet["expected_ref"] = "refs/heads/main"
        raw, artifact = self.fixture()
        with self.assertRaises(ValueError):
            authenticate_archive(raw, self.run, artifact)

    def test_reject_unexpected_archive_member(self):
        raw, artifact = self.fixture({"candidate.py": b"untrusted"})
        with self.assertRaises(ValueError):
            authenticate_archive(raw, self.run, artifact)
