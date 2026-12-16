import hashlib
import json
import subprocess
import tempfile
import unittest
from pathlib import Path

from research_repair_freeze_packet import (
    authority_path, canonical, read_authority, require_lane_head, prepare_packet,
    verify_publication,
)


class FreezePublicationPacketTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.repo = Path(temp.name) / "repo"
        self.repo.mkdir()
        self.origin = Path(temp.name) / "origin.git"
        subprocess.check_call(["git", "init", "-q", "--bare", str(self.origin)])
        self.git("init", "-q")
        self.git("config", "user.name", "Fixture")
        self.git("config", "user.email", "fixture@example.invalid")
        self.git("remote", "add", "origin", str(self.origin))
        self.write("research/test-school/stage6.json", b"fixture\n")
        self.stage6 = self.commit()
        self.req = {"school_key": "test-school", "stage6_commit": self.stage6,
                    "stage6_checkpoint_sha256": "1"*64, "input_sha256": "2"*64,
                    "research_base_sha": self.stage6, "protected_main_sha": self.stage6,
                    "runtime_sha": "3"*40}
        self.scope = {"school_key": "test-school", "request_sha": "4"*40,
                      "request_sha256": "5"*64, "input_sha256": "2"*64,
                      "research_base_sha": self.stage6, "stage6_checkpoint_sha256": "1"*64,
                      "accepted_stage6_package_sha256": "6"*64,
                      "scope": {"candidate_tree": "7"*40, "base": self.stage6,
                                "candidate": "3"*40}}
        self.auth = {"schema_version": 1, "kind": "OWNER_AUTHORIZED_REPAIR_STAGE7",
                     "school_key": "test-school", "stage": "STAGE_7", "stage7_authorized": True,
                     "owner_approval": {"decision": "PROCEED_STAGE_7", "provenance": "fixture only"},
                     "stage6_commit": self.stage6, "stage6_checkpoint_sha256": "1"*64,
                     "request_sha": "4"*40, "request_sha256": "5"*64, "candidate_tree": "7"*40,
                     "input_sha256": "2"*64, "research_base_sha": self.stage6,
                     "protected_main_sha": self.stage6}
        self.archive = Path(temp.name) / "archive.zip"
        self.archive.write_bytes(b"fixture only")
        self.certificate = {"kind": "TRUSTED_EXPANSION_REPAIR_CANDIDATE_CERTIFICATE",
                            "status": "PASS", "candidate_only": True, "runtime_admitted": False,
                            "research_frozen": False, "request_scope": self.scope,
                            "verifier_runtime": self.stage6,
                            "independent_result": {"candidate_only": True, "operation": "INDEPENDENT_VERIFY",
                            "freeze": {"status": "VERIFIED_EXPANSION_RESEARCH_FROZEN",
                            "school_key": "test-school", "research_base_sha": self.stage6,
                            "zip_sha256": hashlib.sha256(self.archive.read_bytes()).hexdigest(),
                            "manifest_sha256": "8"*64, "supplemental_source_game_count": 1}}}

    def git(self, *args):
        return subprocess.check_output(["git", "-C", str(self.repo), *args], text=True).strip()

    def write(self, path, raw):
        p = self.repo / path
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(raw)

    def commit(self):
        self.git("add", "-A")
        self.git("commit", "-qm", "fixture")
        return self.git("rev-parse", "HEAD")

    def publish(self):
        self.git("push", "-q", "origin", "HEAD:refs/heads/research/test-school")

    def authorize(self, extra=False):
        self.write(authority_path("test-school"), canonical(self.auth))
        if extra:
            self.write("other.txt", b"not authorized")
        commit = self.commit()
        self.publish()
        return commit

    def packet(self, auth):
        return prepare_packet(self.repo, self.req, self.certificate, auth, self.archive, "123", "1")

    def test_packet_requires_cas_and_readback(self):
        auth = self.authorize()
        packet = self.packet(auth)
        self.assertFalse(packet["research_frozen"])
        self.assertEqual(packet["expected_parent"], auth)
        self.write(packet["archive_path"], self.archive.read_bytes())
        self.write(packet["receipt_path"], canonical(packet["receipt"]))
        self.write(packet["certificate_path"], canonical(self.certificate))
        commit = self.commit()
        with self.assertRaises(ValueError):
            verify_publication(self.repo, packet, commit)
        self.publish()
        result = verify_publication(self.repo, packet, commit)
        self.assertEqual(result["status"], "PASS")

    def test_reject_moved_lane(self):
        auth = self.authorize()
        self.write("other.txt", b"new checkpoint")
        self.commit()
        self.publish()
        with self.assertRaises(ValueError):
            self.packet(auth)

    def test_reject_missing_approval(self):
        self.auth["stage7_authorized"] = False
        with self.assertRaises(ValueError):
            self.packet(self.authorize())

    def test_reject_wrong_checkpoint(self):
        self.auth["stage6_checkpoint_sha256"] = "9"*64
        with self.assertRaises(ValueError):
            self.packet(self.authorize())

    def test_reject_authority_extra_changes(self):
        with self.assertRaises(ValueError):
            self.packet(self.authorize(extra=True))

    def test_reject_changed_archive(self):
        auth = self.authorize()
        self.archive.write_bytes(b"wrong bytes")
        with self.assertRaises(ValueError):
            self.packet(auth)

    def test_reject_unapproved_publication_change(self):
        packet = self.packet(self.authorize())
        self.write(packet["archive_path"], self.archive.read_bytes())
        self.write(packet["receipt_path"], canonical(packet["receipt"]))
        self.write(packet["certificate_path"], canonical(self.certificate))
        self.write("other.txt", b"not in packet")
        commit = self.commit()
        self.publish()
        with self.assertRaises(ValueError):
            verify_publication(self.repo, packet, commit)
