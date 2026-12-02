"""New plan fingerprints bind home chronology runtime and exact revised Freeze."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from expansion_venue_phase0_contract import CONTRACT, ACTIONS
from onboarding_plan import (WorkflowError, canonical_json, input_fingerprint,
                             sha256_text, verify_approved_plan)


class ChronologySealedInputTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.repo = Path(self.tmp.name)
        self.freeze = self.repo / ".onboarding/sample/integration-freeze.json"
        self.freeze.parent.mkdir(parents=True)
        self.manifest = {"venue_relationship_contract": CONTRACT,
                         "venue_support_actions": {action: 0 for action in ACTIONS},
                         "venue_relationship_partition": {"inherited_relationship_count": 1,
                             "appended_relationship_count": 0, "physical_anchor_count": 0,
                             "physical_anchor_indexes": [], "appended_relationships": []},
                         "venue_relationship_rebase_inputs": []}

    def write(self, path, value):
        full = self.repo / path
        full.parent.mkdir(parents=True, exist_ok=True)
        full.write_bytes(value)

    def fingerprint(self):
        return input_fingerprint(self.repo, "sample")

    def seal(self):
        plan = {"school_key": "sample", "input_fingerprint": self.fingerprint()}
        plan["approved_plan_hash"] = sha256_text(canonical_json(plan))
        return plan

    def test_new_plan_binds_chronology_dependencies(self):
        paths = self.fingerprint()["files"]
        for path in ("tools/primary_home_history.py", "tools/home_arena_annotation_overrides.py",
                     "tools/home_chronology_contract.py", "tools/home_chronology_accounting.py",
                     "tools/home_chronology_applicability.py", "tools/expansion_venue_phase0_contract.py",
                     "tools/all_history_expansion_display_successor_guard.py", "data/reference/venues.csv",
                     "data/reference/venue-names.csv"):
            self.assertIn(path, paths)
            self.write(path, b"before")
            approved = self.seal()
            verify_approved_plan(self.repo, approved, approved["approved_plan_hash"])
            self.write(path, b"changed")
            with self.assertRaisesRegex(WorkflowError, "Repository inputs changed"):
                verify_approved_plan(self.repo, approved, approved["approved_plan_hash"])

    def test_exact_revised_freeze_bytes_are_sealed_even_for_zero_anchors(self):
        self.freeze.write_text(json.dumps(self.manifest))
        approved = self.seal()
        self.assertIn(self.freeze.relative_to(self.repo).as_posix(), approved["input_fingerprint"]["files"])
        verify_approved_plan(self.repo, approved, approved["approved_plan_hash"])
        self.freeze.write_text(json.dumps(self.manifest, indent=2))
        with self.assertRaisesRegex(WorkflowError, "Repository inputs changed"):
            verify_approved_plan(self.repo, approved, approved["approved_plan_hash"])
        self.freeze.unlink()
        with self.assertRaisesRegex(WorkflowError, "Repository inputs changed"):
            verify_approved_plan(self.repo, approved, approved["approved_plan_hash"])

    def test_missing_restoration_blocks_new_plan(self):
        del self.manifest["venue_relationship_rebase_inputs"]
        self.freeze.write_text(json.dumps(self.manifest))
        with self.assertRaisesRegex(WorkflowError, "mandatory relationship restoration"):
            self.fingerprint()

    def test_legacy_ignored_freeze_transport_is_unchanged(self):
        self.freeze.write_text(json.dumps({"kind": "ALL_HISTORY_EXPANSION_INTEGRATION_FREEZE",
                                          "venue_support_actions": {"NEW_SUPPLEMENTAL": 1}}))
        self.assertNotIn(self.freeze.relative_to(self.repo).as_posix(), self.fingerprint()["files"])


if __name__ == "__main__":
    unittest.main()
