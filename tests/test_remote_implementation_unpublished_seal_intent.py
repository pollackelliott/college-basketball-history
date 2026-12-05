"""Narrow write-ahead binding and recovery classification regressions."""
import copy
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from remote_implementation_io import Stop
from remote_implementation_unpublished_seal_intent import (
    OPERATION, make_writeahead, publication_classification,
)
from remote_implementation_control import MUTATION_PREPARED, MUTATION_PUBLISHED, MUTATION_DIVERGED


class UnpublishedIntentTests(unittest.TestCase):
    def setUp(self):
        self.request = {
            "operation": OPERATION, "school_key": "new-mexico",
            "target_branch": "data/new-mexico-onboarding", "target_sha": "a"*40,
            "preapply_predecessor_sha": "b"*40, "approval_reference": "exact",
            "expected_protected_main_sha": "c"*40, "previous_control_state_commit": "d"*40,
            "owner_approval_sha256": "e"*64, "request_id": "new-mexico-supersession-0001",
            "authority": {"unpublished_seal_supersession": True, "supplemental_owner_gate_1": True,
                          "phase0": False, "recovery": False, "owner_gate_1": False,
                          "owner_gate_2": False, "release": False},
        }
        self.bundle = {
            "school_key": "new-mexico", "original_sealed_sha": "a"*40,
            "preapply_predecessor_sha": "b"*40, "approval_reference": "exact",
            "protected_main_sha": "c"*40, "predecessor_control_commit": "d"*40,
            "sidecars": {"owner-approval.json": "e"*64}, "prepared_commit_sha": "f"*40,
            "fresh_prepublication_apply_equivalence": "PASS", "live_publication": False,
            "owner_gate_2": False,
        }

    def make(self, request=None, bundle=None):
        request = self.request if request is None else request
        return make_writeahead(request, json.dumps(request).encode(), self.bundle if bundle is None else bundle,
                               lock_commit="1"*40)

    def test_exact_predecessor_and_recovery(self):
        intent = self.make()
        self.assertEqual(intent["expected_target_predecessor_sha"], "a"*40)
        self.assertEqual(publication_classification(intent, "a"*40), MUTATION_PREPARED)
        self.assertEqual(publication_classification(intent, "f"*40), MUTATION_PUBLISHED)
        self.assertEqual(publication_classification(intent, "2"*40), MUTATION_DIVERGED)

    def test_refuse_changed_authority_or_target(self):
        for key, value in (("target_sha", "2"*40), ("preapply_predecessor_sha", "3"*40),
                           ("approval_reference", "changed"), ("owner_approval_sha256", "9"*64),
                           ("target_branch", "main"), ("expected_protected_main_sha", "4"*40)):
            request = dict(self.request, **{key: value})
            with self.subTest(key=key), self.assertRaises(Stop):
                self.make(request)
        for key in ("owner_gate_2", "release", "owner_gate_1"):
            request = copy.deepcopy(self.request)
            request["authority"][key] = True
            with self.subTest(key=key), self.assertRaises(Stop):
                self.make(request)
        with self.assertRaises(Stop):
            self.make(bundle=dict(self.bundle, fresh_prepublication_apply_equivalence="FAIL"))
        with self.assertRaises(Stop):
            make_writeahead(self.request, b"{}", self.bundle, lock_commit="1"*40)
