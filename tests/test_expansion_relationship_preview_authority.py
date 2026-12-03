"""Regression for the distinct Phase 0 relationship and registration counts."""
import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from expansion_venue_phase0_contract import CONTRACT, ACTIONS, verify_relationship_preview_counts, frozen_relationship_rebase_inputs
from all_history_expansion_integration import (
    MANIFEST_NAME, PACKAGE_FILES, STAGE1_REPORT, IntegrationAuthorityError, canonical_bytes, sha256,
)
from all_history_expansion_remote_contract import authenticate_intent, MUTABLE_GLOBALS
from remote_implementation_stage2_census import _verify_phase0_package_member
from remote_implementation_io import Stop


class RelationshipPreviewAuthorityTests(unittest.TestCase):
    def setUp(self):
        self.school = "sample"
        self.main = "a" * 40
        self.original = "b" * 64
        self.proof = "c" * 64
        self.expected = "d" * 64
        self.actual = "e" * 64
        self.manifest = {
            "kind": "ALL_HISTORY_EXPANSION_INTEGRATION_FREEZE", "status": "INTEGRATION_FROZEN",
            "school_key": self.school, "protected_main_sha": self.main,
            "research_freeze_zip_sha256": self.original, "independent_stage1_proof_sha256": self.proof,
            "venue_relationship_contract": CONTRACT,
            "venue_relationship_partition": {
                "inherited_relationship_count": 1, "appended_relationship_count": 3, "physical_anchor_count": 1,
                "physical_anchor_indexes": [2], "appended_relationships": [
                    {"index": 1, "venue_key": "arena-a", "action": "ADD_INHERITED_RELATIONSHIP"},
                    {"index": 2, "venue_key": "arena-b", "action": "NEW_SUPPLEMENTAL"},
                    {"index": 3, "venue_key": "arena-b", "action": "ADD_SUPPLEMENTAL_RELATIONSHIP"},
                ],
            },
            "venue_support_actions": {a: int(a in {"ADD_INHERITED_RELATIONSHIP", "NEW_SUPPLEMENTAL", "ADD_SUPPLEMENTAL_RELATIONSHIP"}) for a in ACTIONS},
            "venue_reconciliation": None, "venue_reconciliation_sha256": "",
            "venue_reconciliation_census": {"blocker_count": 0, "venue_count": 1,
                "classification_counts": {"NEW_GLOBAL_IDENTITY": 1},
                "rows": [{"venue_key": "arena-b", "classification": "NEW_GLOBAL_IDENTITY"}]},
            "global_venue_reconciliation": {"REUSE_REGISTERED_GLOBAL_VENUE": 1,
                "NEW_GLOBAL_VENUE_REGISTRATION_REQUIRED": 1, "GLOBAL_VENUE_IDENTITY_REVIEW_BLOCKER": 0},
            "canonical_identity_counts": {"IDENTITY_REVIEW_BLOCKER": 0},
            "source_preservation": {"combined_count": 3, "inherited_count": 1, "supplemental_count": 2},
            "scope_mutation_authorized": False, "tracked_mutation": "NONE", "release_authority": False,
        }
        self.venue_rows = [dict(venue_key=key, venue_id="", city="Example", state="VA", notes=note)
                           for key, note in (("arena-a", "inherited"), ("arena-a", "earlier"),
                                             ("arena-b", "first"), ("arena-b", "return"))]
        self.manifest["venue_relationship_rebase_inputs"] = frozen_relationship_rebase_inputs(
            self.venue_rows, self.manifest["venue_relationship_partition"])
        self.preview = {
            "kind": "ALL_HISTORY_EXPANSION_PHASE0_DISPOSABLE_PREVIEW", "status": "DISPOSABLE_ONLY_NOT_PUBLISHED",
            "school_key": self.school, "protected_main_sha": self.main,
            "integration_freeze_sha256": "f" * 64,
            "venue_relationship_contract": CONTRACT,
            "venue_relationship_partition": copy.deepcopy(self.manifest["venue_relationship_partition"]),
            "supplemental_relationship_count": 3, "supplemental_venue_rows_rebased": 1,
            "rebased_venue_mapping_count": 1, "inherited_venue_rows_preserved_without_rebase": 1,
            "venue_reconciliation_sha256": "",
            "venue_reconciliation_census": copy.deepcopy(self.manifest["venue_reconciliation_census"]),
            "venue_identity_census": {"status": "PASS", "blocker_count": 0, "new_support_count": 1,
                "rows": [{"venue_key": "arena-b", "registration_safe": True, "existing_key_reuse_id": ""}]},
            "global_venue_registration_count": 1, "new_global_venue_ids_and_keys": [{"venue_key": "arena-b", "venue_id": "VEN-000002"}],
            "six_file_preview_sha256": {"venues.csv": self.actual},
            "source_game_count": 3, "inherited_source_game_count": 1, "supplemental_source_game_count": 2,
            "authorized_live_mutation": False, "branch_published": False, "lock_acquired": False,
            "permitted_new_coverage_status": "COMPLETE_INSTITUTIONAL", "scope_mutation_authorized": False,
            "protected_top_level_and_accomplishments": "UNCHANGED",
        }
        self.successor = {"operation": "EXPANSION_PHASE0", "integration_freeze_sha256": "f" * 64,
                          "protected_main_sha": self.main, "changed_paths": ["schools/sample/venues.csv"],
                          "changed_file_sha256": {"schools/sample/venues.csv": self.actual}}
        self.writeahead = dict(self.successor, package_member_sha256={"venues.csv": self.expected})

    def stage2(self, actual=None):
        _verify_phase0_package_member(name="venues.csv", expected=self.expected,
            actual=self.actual if actual is None else actual, school_key=self.school,
            successor=self.successor, writeahead=self.writeahead, integration=self.manifest, phase0_preview=self.preview)

    def test_three_relationships_one_anchor(self):
        self.assertEqual(verify_relationship_preview_counts(self.manifest, self.preview),
            {"physical_anchor_count": 1, "appended_relationship_count": 3, "inherited_reuse_support_count": 1})
        self.stage2()

    def test_stage2_requires_restoration_evidence(self):
        del self.manifest["venue_relationship_rebase_inputs"]
        with self.assertRaisesRegex(Stop, "mandatory relationship restoration"):
            self.stage2()

    def test_stage2_rejects_malformed_or_misindexed_restoration(self):
        self.manifest["venue_relationship_rebase_inputs"][0]["frozen_row_sha256"] = "unbound"
        with self.assertRaisesRegex(Stop, "restoration input schema"):
            self.stage2()

    def test_wrong_reuse_total_rejected_by_stage2(self):
        self.manifest["global_venue_reconciliation"]["REUSE_REGISTERED_GLOBAL_VENUE"] = 0
        with self.assertRaisesRegex(Stop, "COUNTS_MISMATCH"):
            self.stage2()

    def test_preview_partition_changed(self):
        self.preview["venue_relationship_partition"]["physical_anchor_indexes"] = [3]
        with self.assertRaisesRegex(Stop, "partition mismatch"):
            self.stage2()

    def test_missing_or_unversioned_authority(self):
        del self.manifest["venue_relationship_contract"]
        with self.assertRaisesRegex(Stop, "contract mismatch"):
            self.stage2()
        del self.manifest["venue_relationship_partition"]
        del self.manifest["venue_relationship_rebase_inputs"]
        with self.assertRaisesRegex(Stop, "unversioned relationship authority"):
            self.stage2()

    def test_anchor_count_is_not_appended_count(self):
        self.preview["supplemental_venue_rows_rebased"] = 3
        with self.assertRaisesRegex(Stop, "preview count mismatch"):
            self.stage2()

    def test_duplicate_or_wrong_indexes_fail(self):
        self.manifest["venue_relationship_partition"]["appended_relationships"][2]["index"] = 2
        self.preview["venue_relationship_partition"] = copy.deepcopy(self.manifest["venue_relationship_partition"])
        with self.assertRaisesRegex(Stop, "index or identity"):
            self.stage2()

    def test_missing_anchor_for_additional_tenure(self):
        self.manifest["venue_relationship_partition"]["appended_relationships"][2]["venue_key"] = "other"
        self.preview["venue_relationship_partition"] = copy.deepcopy(self.manifest["venue_relationship_partition"])
        with self.assertRaisesRegex(Stop, "action/anchor partition"):
            self.stage2()

    def test_registration_count_cannot_be_relationship_count(self):
        self.preview["global_venue_registration_count"] = 3
        with self.assertRaisesRegex(Stop, "global registration count mismatch"):
            self.stage2()

    def test_missing_clean_identity_status_rejected(self):
        self.preview["venue_identity_census"]["status"] = "BLOCKED"
        with self.assertRaisesRegex(Stop, "physical census missing or changed"):
            self.stage2()

    def test_census_key_substitution_fails(self):
        self.preview["venue_identity_census"]["rows"][0]["venue_key"] = "other"
        with self.assertRaisesRegex(Stop, "physical census population"):
            self.stage2()

    def test_inherited_only_no_rebase_still_requires_preview_binding(self):
        p = self.manifest["venue_relationship_partition"]
        p.update(appended_relationship_count=1, physical_anchor_count=0, physical_anchor_indexes=[],
                 appended_relationships=p["appended_relationships"][:1])
        self.manifest["venue_support_actions"].update(NEW_SUPPLEMENTAL=0, ADD_SUPPLEMENTAL_RELATIONSHIP=0)
        self.manifest["venue_relationship_rebase_inputs"] = []
        self.manifest["venue_reconciliation_census"].update(venue_count=0, rows=[], classification_counts={})
        self.preview.update(venue_relationship_partition=copy.deepcopy(p), supplemental_relationship_count=1,
            supplemental_venue_rows_rebased=0, rebased_venue_mapping_count=0, global_venue_registration_count=0,
            new_global_venue_ids_and_keys=[], venue_reconciliation_census=copy.deepcopy(self.manifest["venue_reconciliation_census"]))
        self.preview["venue_identity_census"].update(new_support_count=0, rows=[])
        self.preview["six_file_preview_sha256"]["venues.csv"] = self.expected
        self.stage2(actual=self.expected)
        self.preview["supplemental_relationship_count"] = 0
        with self.assertRaisesRegex(Stop, "preview count mismatch"):
            self.stage2(actual=self.expected)

    def test_legacy_stage2_still_uses_original_counts(self):
        for k in ("venue_relationship_contract", "venue_relationship_partition"):
            del self.manifest[k]; del self.preview[k]
        del self.preview["supplemental_relationship_count"]
        del self.manifest["venue_relationship_rebase_inputs"]
        self.manifest["venue_support_actions"] = {"NEW_SUPPLEMENTAL": 1, "REUSE_INHERITED": 1, "EXTEND_INHERITED": 0}
        self.assertIsNone(verify_relationship_preview_counts(self.manifest, self.preview))
        self.stage2()

    def test_guarded_intent_checks_partition_and_exact_package_hashes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); freeze = root / "freeze"; freeze.mkdir(); preview = root / "preview"; preview.mkdir()
            (preview / "references").mkdir()
            for name in PACKAGE_FILES:
                (freeze / name).write_bytes(b"frozen " + name.encode())
                (preview / name).write_bytes(b"preview " + name.encode())
            from all_history_expansion_display_successor_guard import _csv_bytes
            (freeze / "venues.csv").write_bytes(_csv_bytes(list(self.venue_rows[0]), self.venue_rows))
            stage1 = canonical_bytes({"census": {"venue_relationship_contract": CONTRACT,
                "venue_relationship_partition": self.manifest["venue_relationship_partition"]}})
            (freeze / STAGE1_REPORT).write_bytes(stage1)
            self.manifest["stage1_report_sha256"] = sha256(stage1)
            self.manifest["candidate_member_sha256"] = {n: sha256((freeze / n).read_bytes()) for n in PACKAGE_FILES}
            self.manifest["manifest_self_fingerprint_sha256"] = ""
            self.manifest["manifest_self_fingerprint_sha256"] = sha256(canonical_bytes(self.manifest))
            raw = canonical_bytes(self.manifest)
            (freeze / MANIFEST_NAME).write_bytes(raw)
            self.preview["integration_freeze_sha256"] = sha256(raw)
            self.preview["six_file_preview_sha256"] = {n: sha256((preview / n).read_bytes()) for n in PACKAGE_FILES}
            for name in MUTABLE_GLOBALS:
                (preview / "references" / Path(name).name).write_bytes(name.encode())
            self.preview["global_reference_preview_sha256"] = {n: sha256((preview / "references" / Path(n).name).read_bytes()) for n in MUTABLE_GLOBALS}
            request = {"operation": "EXPANSION_PHASE0", "school_key": self.school, "target_branch": "data/sample-onboarding",
                "expected_protected_main_sha": self.main, "target_sha": self.main, "integration_freeze_sha256": sha256(raw),
                "research_freeze_sha256": self.original, "stage1_independent_proof_sha256": self.proof,
                "authority": dict.fromkeys(("owner_gate_1", "owner_gate_2", "release", "stage2_census", "phase0", "recovery", "stage2_sealed_apply"), False)}
            request["authority"]["expansion_phase0"] = True
            def run():
                (preview / "phase0-preview.json").write_bytes(canonical_bytes(self.preview))
                return authenticate_intent(request=request, current_main=self.main, current_target=self.main,
                    target_is_ancestor_of_main=True, freeze=freeze, phase0_preview=preview,
                    original_research_sha256=self.original, accepted_stage1_proof_sha256=self.proof,
                    exact_freeze_manifest_sha256=sha256(raw))
            with self.assertRaisesRegex(IntegrationAuthorityError, "CHRONOLOGY_PREVIEW_PROOF_INVALID"):
                run()
            self.preview["supplemental_relationship_count"] = 1
            with self.assertRaisesRegex(IntegrationAuthorityError, "RELATIONSHIP_PREVIEW_INVALID"):
                run()


if __name__ == "__main__":
    unittest.main()
