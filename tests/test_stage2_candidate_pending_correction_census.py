"""Regression checks for the narrow pending-census candidate route."""
import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from stage2_candidate_pending_correction_census import validate_replay, FIELDS


class PendingCorrectionCensusTests(unittest.TestCase):
    def test_only_key_order_and_timestamp_may_differ(self):
        item = {"category": "correction_site_patch",
                "canonical_site_expected": {k: "" for k in sorted(FIELDS, reverse=True)},
                "relevant_evidence": "literal evidence"}
        archived = {"created_at": "old", "decisions": [item]}
        actual = copy.deepcopy(archived)
        actual["created_at"] = "new"
        actual["decisions"][0]["canonical_site_expected"] = {k: "" for k in sorted(FIELDS)}
        manifest = {"stage2_status": "CAPABILITY_CENSUS_READY", "preflight": {"decision_count": 1},
                    "artifact_normalized_sha256": {"plan.json": "old", "review.csv": "same"}}
        result = {"stage2_status": manifest["stage2_status"],
                  "status": {"preflight": manifest["preflight"]},
                  "tracked_mutation_proof": {"tracked_stage2_mutation": "NONE"},
                  "artifact_normalized_sha256": {"plan.json": "new", "review.csv": "same"}}
        validate_replay(manifest, archived, result, actual)
        for key in ("relevant_evidence", "category"):
            changed = copy.deepcopy(actual)
            changed["decisions"][0][key] = "different"
            with self.assertRaises(ValueError):
                validate_replay(manifest, archived, result, changed)
        with self.assertRaises(ValueError):
            validate_replay(manifest, archived, result, archived)
        changed = copy.deepcopy(result)
        changed["artifact_normalized_sha256"]["review.csv"] = "different"
        with self.assertRaises(ValueError):
            validate_replay(manifest, archived, changed, actual)
        changed = copy.deepcopy(result)
        changed["tracked_mutation_proof"]["tracked_stage2_mutation"] = "CHANGED"
        with self.assertRaises(ValueError):
            validate_replay(manifest, archived, changed, actual)
