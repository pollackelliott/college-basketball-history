"""Controller request and prepared-state safety for unpublished supersession."""
import copy
import tempfile
import unittest
from pathlib import Path
from remote_implementation_io import git, configure_git
from rehearse_unpublished_seal_local_transaction import checkout_exact_predecessor
from remote_implementation_control import (
    OP_UNPUBLISHED_SEAL_SUPERSESSION, RemoteImplementationError,
    validate_request, begin_request, bind_lock_commit,
)
from remote_implementation_unpublished_seal_transaction import (
    bind_prepared_state, validate_active_intent, successor_document,
)


class UnpublishedSealTransactionTests(unittest.TestCase):
    def setUp(self):
        self.request = {
            "schema_version": 1, "kind": "REMOTE_IMPLEMENTATION_REQUEST",
            "request_id": "new-mexico-unpublished-seal-0001",
            "operation": OP_UNPUBLISHED_SEAL_SUPERSESSION, "school_key": "new-mexico",
            "target_branch": "data/new-mexico-onboarding", "target_sha": "a"*40,
            "preapply_predecessor_sha": "b"*40, "expected_protected_main_sha": "c"*40,
            "previous_control_state_commit": "d"*40, "previous_control_state_sha256": "e"*64,
            "owner_approval_sha256": "f"*64, "pr_number": 763,
            "approval_reference": "1"*40 + ":transport/new-mexico-stage2-recommendations/0017-supplemental-owner-gate1-approval.json:" + "2"*40,
            "creation_provenance": {"origin": "test", "authorization": "test"},
            "authority": {"unpublished_seal_supersession": True, "supplemental_owner_gate_1": True,
                          "phase0": False, "recovery": False, "owner_gate_1": False,
                          "owner_gate_2": False, "release": False},
        }

    def test_request_authority_is_exact_and_exclusive(self):
        validate_request(self.request)
        for key, value in (("target_branch", "main"), ("school_key", "other"),
                           ("preapply_predecessor_sha", "a"*40), ("pr_number", 764),
                           ("approval_reference", "invalid"), ("owner_approval_sha256", "invalid")):
            bad = dict(self.request, **{key: value})
            with self.subTest(key=key), self.assertRaises(RemoteImplementationError):
                validate_request(bad)
        for key in ("owner_gate_1", "owner_gate_2", "release", "recovery"):
            bad = copy.deepcopy(self.request)
            bad["authority"][key] = True
            with self.subTest(key=key), self.assertRaises(RemoteImplementationError):
                validate_request(bad)
        bad = dict(self.request, operation="RELEASE_READINESS")
        with self.assertRaises(RemoteImplementationError):
            validate_request(bad)

    def test_prepared_binding_and_finalization_document(self):
        intent = {"request_id": self.request["request_id"], "request_sha256": "a"*64,
                  "global_lock_commit": "3"*40, "target_branch": self.request["target_branch"],
                  "protected_main_sha": "c"*40, "prepared_commit_sha": "4"*40,
                  "prepared_tree_sha": "5"*40}
        active = {"active_operation": OP_UNPUBLISHED_SEAL_SUPERSESSION,
                  "active_request_id": intent["request_id"], "active_request_sha256": intent["request_sha256"],
                  "active_lock_commit": intent["global_lock_commit"], "active_target_branch": intent["target_branch"],
                  "active_expected_main_sha": intent["protected_main_sha"],
                  "lifecycle_state": "ACTIVE", "recovery_required": True}
        bound = bind_prepared_state(active, intent, "path", "6"*64)
        bound["active_writeahead_commit"] = "7"*40
        validate_active_intent(bound, intent, path="path", digest="6"*64, writeahead_commit="7"*40)
        for key in ("active_lock_commit", "active_prepared_commit_sha", "active_writeahead_commit",
                    "active_writeahead_sha256", "active_prepared_tree_sha"):
            with self.subTest(key=key), self.assertRaises(RemoteImplementationError):
                validate_active_intent(dict(bound, **{key: "changed"}), intent, path="path",
                                       digest="6"*64, writeahead_commit="7"*40)
        result = successor_document(intent, path="path", digest="6"*64, writeahead_commit="7"*40,
                                    publication_cas="RECOVERY_ADOPTION_EXACT_MATCH",
                                    recovery_request_id="recovery", recovery_classification="PUBLISHED")
        self.assertEqual(result["actual_published_target_sha"], intent["prepared_commit_sha"])
        self.assertEqual(result["final_transaction_state"], "COMPLETE")

class UnpublishedSealCloneCheckoutTests(unittest.TestCase):
    def test_shared_clone_already_has_control_branch(self):
        with tempfile.TemporaryDirectory() as scratch:
            root = Path(scratch)
            source, clone = root / "source", root / "clone"
            source.mkdir()
            git("init", "-b", "control/remote-implementation", cwd=source)
            configure_git(source)
            (source / "state.json").write_text("original")
            git("add", "state.json", cwd=source)
            git("commit", "-m", "original", cwd=source)
            predecessor = git("rev-parse", "HEAD", cwd=source).stdout.strip()
            git("clone", "--shared", "--no-checkout", str(source), str(clone), cwd=root)
            refs_before = git("show-ref", cwd=clone).stdout
            self.assertIn("refs/heads/control/remote-implementation", refs_before)
            checkout_exact_predecessor(clone, predecessor)
            self.assertEqual(git("rev-parse", "HEAD", cwd=clone).stdout.strip(), predecessor)
            self.assertEqual(git("branch", "--show-current", cwd=clone).stdout.strip(), "")
            self.assertEqual(git("show-ref", cwd=clone).stdout, refs_before)
            self.assertEqual(git("status", "--porcelain", cwd=clone).stdout.strip(), "")
            self.assertEqual(git("rev-parse", "HEAD", cwd=source).stdout.strip(), predecessor)
