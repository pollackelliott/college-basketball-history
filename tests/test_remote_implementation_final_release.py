"""Final-release merge packet binding tests."""
from __future__ import annotations

import hashlib
import json
import sys
import unittest
import os
import subprocess
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import remote_implementation_final_release as final_release  # noqa: E402
import remote_implementation_production as production  # noqa: E402
import remote_implementation_verify as verifier  # noqa: E402

SCHOOL = "example-school"
BRANCH = "data/example-school-onboarding"
GATE2_ID = "example-release-gate2-0001"
PRODUCTION_ID = "example-production-0001"
PR = 321
HEAD = "a" * 40
APPROVED_MAIN = "b" * 40
HASH = "c" * 64


def dump(value):
    return (json.dumps(value, sort_keys=True) + "\n").encode()


def digest(value):
    return hashlib.sha256(value).hexdigest()


def fixture(*, packet_method="merge", production_request_id=PRODUCTION_ID):
    checkpoint_path = (
        f".remote-implementation/checkpoints/{SCHOOL}/{GATE2_ID}/"
        "checkpoint-manifest.json"
    )
    verification_path = (
        f".remote-implementation/verifications/{SCHOOL}/{GATE2_ID}/"
        "gate2-approval-verification.json"
    )
    gate2_request_path = (
        f".remote-implementation/checkpoints/{SCHOOL}/{GATE2_ID}/request.json"
    )
    packet_path = (
        f".remote-implementation/checkpoints/{SCHOOL}/{GATE2_ID}/"
        "gate2-merge-packet.json"
    )

    gate2_request = {
        "schema_version": 1,
        "kind": "REMOTE_IMPLEMENTATION_REQUEST",
        "request_id": GATE2_ID,
        "operation": "RELEASE_GATE2_APPROVAL",
        "school_key": SCHOOL,
        "expected_protected_main_sha": APPROVED_MAIN,
        "target_branch": BRANCH,
        "target_sha": HEAD,
        "pr_number": PR,
        "final_release_continuation": {
            "kind": final_release.FINAL_RELEASE_CONTINUATION_KIND,
            "production_request_id": production_request_id,
        },
    }
    gate2_request_bytes = dump(gate2_request)

    packet = {
        "schema_version": 1,
        "kind": final_release.MERGE_PACKET_KIND,
        "gate2_request_id": GATE2_ID,
        "production_request_id": production_request_id,
        "school_key": SCHOOL,
        "pr_number": PR,
        "pr_head_sha": HEAD,
        "target_branch": BRANCH,
        "base_branch": "main",
        "approved_main_sha": APPROVED_MAIN,
        "merge_method": packet_method,
        "preview_deployment_id": 777,
        "preview_url": "https://example-preview.vercel.app",
        "owner_gate_2_approved": True,
        "merged": False,
        "production_proof": False,
    }
    packet_bytes = dump(packet)
    packet_hash = digest(packet_bytes)

    checkpoint = {
        "schema_version": 1,
        "kind": "REMOTE_IMPLEMENTATION_OWNER_GATE_2_APPROVED_CHECKPOINT",
        "request_id": GATE2_ID,
        "request_sha256": digest(gate2_request_bytes),
        "school_key": SCHOOL,
        "status": "OWNER_GATE_2_APPROVED",
        "target_branch": BRANCH,
        "target_sha": HEAD,
        "pr_number": PR,
        "owner_gate_2_approved": True,
        "merged": False,
        "production_proof": False,
        "gate2_merge_packet_path": packet_path,
        "gate2_merge_packet_sha256": packet_hash,
        "production_request_id": production_request_id,
    }
    checkpoint_bytes = dump(checkpoint)

    verification = {
        "schema_version": 1,
        "kind": "REMOTE_IMPLEMENTATION_OWNER_GATE_2_APPROVAL_VERIFICATION",
        "status": "PASS",
        "request_id": GATE2_ID,
        "school_key": SCHOOL,
        "checkpoint_sha256": digest(checkpoint_bytes),
        "pr_number": PR,
        "pr_head_sha": HEAD,
        "owner_gate_2_approved": True,
        "merged": False,
        "gate2_merge_packet_sha256": packet_hash,
        "production_request_id": production_request_id,
        "remote_gate2_approval_equivalence": "PASS",
    }
    verification_bytes = dump(verification)

    request = {
        "request_id": production_request_id,
        "school_key": SCHOOL,
        "target_branch": BRANCH,
        "target_sha": HEAD,
        "pr_number": PR,
        "owner_gate_2_checkpoint": {
            "path": checkpoint_path,
            "sha256": digest(checkpoint_bytes),
        },
        "owner_gate_2_verification": {
            "path": verification_path,
            "sha256": digest(verification_bytes),
        },
    }

    storage = {
        checkpoint_path: checkpoint_bytes,
        verification_path: verification_bytes,
        gate2_request_path: gate2_request_bytes,
        packet_path: packet_bytes,
    }
    return request, storage


class FinalReleaseVerifierImportTests(unittest.TestCase):
    def test_gate2_fresh_verifier_imports_merge_packet_builder(self):
        self.assertIs(
            verifier.build_gate2_merge_packet,
            production.build_gate2_merge_packet,
        )

    def test_production_fresh_verifier_imports_packet_binding(self):
        self.assertIs(
            verifier.verify_final_release_packet_binding,
            final_release.verify_final_release_packet_binding,
        )


class FinalReleasePacketTests(unittest.TestCase):
    def authenticate(self, request, storage):
        with patch.object(
            final_release,
            "git_show_bytes",
            side_effect=lambda _head, path, **_: storage[path],
        ):
            return final_release.verify_final_release_packet_binding(
                request,
                "d" * 40,
                repo=ROOT,
            )

    def test_exact_packet_is_accepted(self):
        request, storage = fixture()
        packet = self.authenticate(request, storage)
        self.assertEqual(packet["merge_method"], "merge")
        self.assertEqual(packet["approved_main_sha"], APPROVED_MAIN)
        self.assertEqual(packet["production_request_id"], PRODUCTION_ID)

    def test_wrong_production_request_id_is_refused(self):
        request, storage = fixture()
        request["request_id"] = "example-production-wrong"
        with self.assertRaisesRegex(
            final_release.Stop,
            "PRODUCTION_REQUEST_ID_MISMATCH",
        ):
            self.authenticate(request, storage)

    def test_original_packet_cannot_claim_recovery(self):
        request, storage = fixture()
        request["production_recovery"] = {"recovered_request_id": "x"}
        with self.assertRaisesRegex(final_release.Stop, "RECOVERY_ORIGINAL_PACKET_ID"):
            self.authenticate(request, storage)

    def test_wrong_merge_method_is_refused(self):
        request, storage = fixture(packet_method="squash")
        with self.assertRaisesRegex(
            final_release.Stop,
            "MERGE_PACKET_FIELD_MISMATCH:merge_method",
        ):
            self.authenticate(request, storage)

    def test_wrong_pr_head_is_refused(self):
        request, storage = fixture()
        request["target_sha"] = "e" * 40
        with self.assertRaisesRegex(
            final_release.Stop,
            "MERGE_PACKET_FIELD_MISMATCH:pr_head_sha",
        ):
            self.authenticate(request, storage)

    def test_legacy_gate2_without_packet_remains_supported(self):
        request, storage = fixture()
        checkpoint_path = request["owner_gate_2_checkpoint"]["path"]
        checkpoint = json.loads(storage[checkpoint_path])
        for key in (
            "production_request_id",
            "gate2_merge_packet_path",
            "gate2_merge_packet_sha256",
        ):
            checkpoint.pop(key, None)
        storage[checkpoint_path] = dump(checkpoint)
        request["owner_gate_2_checkpoint"]["sha256"] = digest(
            storage[checkpoint_path]
        )
        self.assertIsNone(self.authenticate(request, storage))


class ExactRecoveredProductionCheckpointTests(unittest.TestCase):
    """Immutable real interruption fixture; no live mutation or deployment calls."""
    RECOVERY = "14dcdccc4d0404198b7f9c694f8d3e3ffce6bafa"
    MERGE = "335a14571bcb407c6a287615e1f261b9729df8ba"
    OLD = "east-carolina-release-production-0001"
    RECOVER = "east-carolina-release-production-recovery-0001"

    def setUp(self):
        available = subprocess.run(
            ["git", "cat-file", "-e", self.RECOVERY + "^{commit}"],
            cwd=ROOT, capture_output=True,
        ).returncode == 0
        if not available:
            self.skipTest("Exact control history not fetched")
        self.request = json.loads(final_release.git_show_bytes(
            self.RECOVERY, f".remote-implementation/requests/{self.OLD}/request.json", cwd=ROOT))
        self.request.update(
            request_id="east-carolina-release-production-0002",
            previous_control_state_commit=self.RECOVERY,
            previous_control_state_sha256=digest(final_release.git_show_bytes(
                self.RECOVERY, ".remote-implementation/control-state.json", cwd=ROOT)),
            production_recovery={"recovered_request_id": self.OLD,
                                 "recovery_request_id": self.RECOVER},
        )

    def authenticate(self):
        return final_release.verify_final_release_packet_binding(
            self.request, self.RECOVERY, repo=ROOT)

    def test_exact_abandoned_proof_can_receive_fresh_id(self):
        packet = self.authenticate()
        self.assertTrue(packet["production_recovery_verified"])
        self.assertEqual(packet["production_request_id"], self.OLD)
        self.assertEqual(packet["pr_number"], 886)
        self.assertEqual(self.request["merge_sha"], self.MERGE)
        runtime = final_release.git("rev-parse", "HEAD", cwd=ROOT).stdout.strip()
        self.request["expected_protected_main_sha"] = runtime
        real_git = production.release_school.git
        def observe(repo, *args):
            if args[0] == "ls-remote":
                return runtime + " refs/heads/main"
            return real_git(repo, *args)
        pr = {"number": 886, "state": "MERGED", "mergedAt": "recorded",
              "mergeCommit": {"oid": self.MERGE},
              "headRefOid": packet["pr_head_sha"],
              "headRefName": packet["target_branch"], "baseRefName": "main"}
        names = real_git(ROOT, "diff", "--name-only", "--no-renames", self.MERGE, runtime).splitlines()
        tooling_only = all(production.is_recovery_tooling_path(path) for path in names)
        with patch.object(production.release_school, "git", side_effect=observe), \
             patch.object(production.release_school, "gh_json", return_value=pr):
            auth = {"original_main_sha": packet["approved_main_sha"],
                    "production_recovery_verified": True}
            if tooling_only:
                merge = production.verify_exact_merge(self.request, auth, repo=ROOT)
                self.assertEqual(merge["merge_sha"], self.MERGE)
                print("EXACT_ECU_PRODUCTION_RECOVERY=PASS checkpoint=1247 PR=886")
            else:
                with self.assertRaisesRegex(production.Stop, "MAIN_ADVANCE_NOT_TOOLING_ONLY"):
                    production.verify_exact_merge(self.request, auth, repo=ROOT)

    def test_runner_accepts_exact_recovered_request_after_unaccepted_inbox(self):
        """Exercise the permanent runner through real authority preflight.
        
        Stop at begin_request, before any write or remote publication.
        """
        import remote_implementation_runner as runner
        from unittest.mock import Mock
        inbox = "31631ab0c04d7dc66932730ddabc1dd65ed874ea"
        if subprocess.run(["git", "cat-file", "-e", inbox + "^{commit}"],
                          cwd=ROOT, capture_output=True).returncode:
            self.skipTest("Exact rejected inbox commit not fetched")
        runtime = final_release.git("rev-parse", "HEAD", cwd=ROOT).stdout.strip()
        raw = final_release.git_show_bytes(
            inbox, ".remote-implementation/control-state.json", cwd=ROOT)
        self.request.update(
            previous_control_state_commit=inbox,
            previous_control_state_sha256=digest(raw),
            expected_protected_main_sha=runtime,
        )
        state = json.loads(raw)
        packet = final_release.verify_final_release_packet_binding(
            self.request, inbox, repo=ROOT)
        self.assertTrue(packet["production_recovery_verified"])
        real_git = production.release_school.git
        paths = real_git(ROOT, "diff", "--name-only", "--no-renames",
                         self.MERGE, runtime).splitlines()
        if not all(production.is_recovery_tooling_path(p) for p in paths):
            self.skipTest("Runtime contains later non-tooling changes")
        def observe(repo, *args):
            if args[0] == "ls-remote":
                return runtime + " refs/heads/main"
            return real_git(repo, *args)
        pr = {"number": 886, "state": "MERGED", "mergedAt": "recorded",
              "mergeCommit": {"oid": self.MERGE},
              "headRefOid": packet["pr_head_sha"],
              "headRefName": packet["target_branch"], "baseRefName": "main"}
        class ReachedAcceptance(Exception):
            pass
        with patch.object(runner, "ROOT", ROOT), \
             patch.object(production.release_school, "git", side_effect=observe), \
             patch.object(production.release_school, "gh_json", return_value=pr), \
             patch.object(runner, "verify_gate2_approved_chain",
                          return_value={"original_main_sha": packet["approved_main_sha"]}), \
             patch.object(runner, "begin_request", side_effect=ReachedAcceptance) as begin, \
             patch.object(runner, "write_json") as write, \
             patch.object(runner, "commit_control") as commit:
            with self.assertRaises(ReachedAcceptance):
                runner.run_read_only_production_proof(
                    state, self.request, dump(self.request), "f" * 40, inbox, runtime)
            begin.assert_called_once()
            write.assert_not_called()
            commit.assert_not_called()
            begin.reset_mock()
            wrong = dict(self.request, expected_protected_main_sha="e" * 40)
            with self.assertRaisesRegex(runner.Stop, "PRODUCTION_REQUEST_NOT_EXACT_CURRENT_MAIN"):
                runner.run_read_only_production_proof(
                    state, wrong, dump(wrong), "f" * 40, inbox, runtime)
            begin.assert_not_called()
            wrong = dict(self.request, merge_sha="e" * 40)
            with self.assertRaisesRegex(runner.Stop, "RECOVERY_AUTHORITY_MISMATCH:merge_sha"):
                runner.run_read_only_production_proof(
                    state, wrong, dump(wrong), "f" * 40, inbox, runtime)
            begin.assert_not_called()
        print("EXACT_ECU_PRODUCTION_RUNNER_ENTRYPOINT=PASS checkpoint=1247 PR=886")

    def test_recovered_production_candidate_ci_binds_actual_base(self):
        inbox = "31631ab0c04d7dc66932730ddabc1dd65ed874ea"
        if subprocess.run(["git", "cat-file", "-e", inbox + "^{commit}"],
                          cwd=ROOT, capture_output=True).returncode:
            self.skipTest("Exact rejected inbox commit not fetched")
        state = json.loads(final_release.git_show_bytes(
            inbox, ".remote-implementation/control-state.json", cwd=ROOT))
        base = "2d480b7882a8285ddc8950619de452d6ff5ad852"
        authenticate = lambda base_sha: production.authenticate_recovered_production_ci_base(
            state, inbox, base_sha, control_repo=ROOT, candidate_repo=ROOT)
        self.assertEqual(authenticate(base), base)
        with self.assertRaisesRegex(Exception, "CHANGED_PROTECTED_MAIN"):
            authenticate(self.MERGE)
        self.assertTrue(production.is_recovery_tooling_path(
            ".github/workflows/stage2-candidate-runtime-rehearsal.yml"))
        self.assertFalse(production.is_recovery_tooling_path(
            ".github/workflows/remote-implementation.yml"))
        self.assertFalse(production.is_recovery_tooling_path("site/index.html"))
        print("EXACT_ECU_RECOVERED_PRODUCTION_CI_BASE=PASS checkpoint=1247 PR=886")

    def test_changed_merge_rejected(self):
        self.request["merge_sha"] = "e" * 40
        with self.assertRaisesRegex(final_release.Stop, "RECOVERY_AUTHORITY_MISMATCH:merge_sha"):
            self.authenticate()

    def test_wrong_recovery_id_rejected(self):
        self.request["production_recovery"]["recovery_request_id"] = "unrelated"
        with self.assertRaisesRegex(final_release.Stop, "RECOVERY_NOT_EXPLICIT_ABANDONMENT"):
            self.authenticate()

    def test_reused_id_rejected(self):
        self.request["request_id"] = self.OLD
        with self.assertRaisesRegex(final_release.Stop, "RECOVERY_ORIGINAL_PACKET_ID"):
            self.authenticate()

    def test_state_hash_mismatch_rejected(self):
        self.request["previous_control_state_sha256"] = "e" * 64
        with self.assertRaisesRegex(final_release.Stop, "RECOVERY_STATE_HASH_MISMATCH"):
            self.authenticate()


if __name__ == "__main__":
    unittest.main()
