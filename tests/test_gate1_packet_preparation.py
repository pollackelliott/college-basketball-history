import csv
import io
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import gate1_packet_preparation as prep


def encoded(value):
    return json.dumps(value, sort_keys=True).encode()


class Gate1PacketPreparationTests(unittest.TestCase):
    def setUp(self):
        self.row = {
            "decision_id": "DISCREPANCY-test-SCORE", "category": "discrepancy",
            "source_game_id": "test-1", "canonical_game_id": "CBBG-123",
            "field_name": "score", "source_value": "20-21", "canonical_value": "20-22",
            "relevant_evidence": "Literal institutional assertion",
            "recommended_action": "KEEP_CANONICAL",
            "allowed_actions": ["KEEP_CANONICAL", "LEAVE_UNRESOLVED", "USE_SOURCE"],
            "decision": "PENDING", "resolution_basis": "", "notes": "Original note",
            "source_patch_json": "{}", "canonical_patch_json": "{}",
        }
        self.plan = {"school_key": "test", "blockers": [], "warnings": [],
                     "decisions": [self.row], "identity_cardinality_constraints": [{"source": "test-1"}]}
        self.manifest = {
            "school_key": "test", "protected_main_sha": "a"*40, "target_sha": "b"*40,
            "integration_freeze_sha256": "c"*64, "semantic_snapshot_sha256": "d"*64,
            "artifact_sha256": {}, "preflight": {"decision_count": 1,
                "decision_categories": {"discrepancy": 1}},
        }
        self.provenance = {"archive_only": True}

    def invoke(self, mapping=None, digest=None):
        self.manifest["decision_universe_sha256"] = prep._decision_universe_sha256(self.plan)
        review = dict(self.row)
        review["allowed_actions"] = " | ".join(self.row["allowed_actions"])
        stream = io.StringIO(newline="")
        writer = csv.DictWriter(stream, fieldnames=list(review))
        writer.writeheader()
        writer.writerow(review)
        artifacts = {"plan.json": encoded(self.plan), "review.csv": stream.getvalue().encode()}
        raw = None if mapping is None else encoded(mapping)
        return prep.prepare_packet(self.manifest, artifacts, self.provenance,
                                  map_bytes=raw, map_sha=(digest or prep.sha256_bytes(raw)) if raw is not None else None)

    def test_worklist_preserves_literal_evidence_and_pending_status(self):
        packet = self.invoke()
        self.assertEqual(packet["status"], "RESEARCH_WORKLIST")
        self.assertFalse(packet["owner_approval"])
        self.assertEqual(packet["decision_count"], 1)
        self.assertEqual(packet["groups"][0]["decisions"][0]["original_plan_decision"], self.row)
        self.assertIsNone(packet["recommendation_draft"])
        self.assertEqual(packet["identity_cardinality_constraints"], self.plan["identity_cardinality_constraints"])

    def test_researched_map_uses_permanent_parser_not_machine_suggestion(self):
        did = self.row["decision_id"]
        mapping = {"decisions": {did: "LEAVE_UNRESOLVED"},
                   "basis_by_decision": {did: "Conflicting evidence, no resolution"}}
        packet = self.invoke(mapping)
        item = packet["groups"][0]["decisions"][0]
        self.assertEqual(item["original_plan_decision"]["recommended_action"], "KEEP_CANONICAL")
        self.assertEqual(item["research_map_draft"]["decision"], "LEAVE_UNRESOLVED")
        self.assertEqual(item["research_map_draft"]["resolution_basis"], mapping["basis_by_decision"][did])
        self.assertEqual(packet["recommendation_draft"]["action_counts"], {"LEAVE_UNRESOLVED": 1})
        self.assertEqual(packet["status"], "DRAFT_REQUIRES_PERMANENT_PROPOSAL_REHEARSAL")
        self.assertFalse(packet["owner_approval"])

    def test_unknown_map_ids_and_wrong_hash_stop(self):
        with self.assertRaisesRegex(prep.Stop, "MAP_UNKNOWN_DECISION"):
            self.invoke({"decisions": {"unknown": "KEEP_CANONICAL"}})
        with self.assertRaisesRegex(prep.Stop, "MAP_HASH_MISMATCH"):
            self.invoke({}, digest="0"*64)

    def test_duplicate_decision_ids_stop(self):
        self.plan["decisions"].append(dict(self.row))
        with self.assertRaisesRegex(prep.Stop, "DUPLICATE_OR_MISSING_DECISION_ID"):
            self.invoke()

    def test_wrong_population_and_prefilled_review_stop(self):
        self.manifest["preflight"]["decision_count"] = 2
        with self.assertRaisesRegex(prep.Stop, "DECISION_COUNT_MISMATCH"):
            self.invoke()
        self.manifest["preflight"]["decision_count"] = 1
        self.row["decision"] = "KEEP_CANONICAL"
        with self.assertRaisesRegex(prep.Stop, "REVIEW_NOT_UNFILLED"):
            self.invoke()

    def test_duplicate_json_keys_stop(self):
        with self.assertRaisesRegex(prep.Stop, "DUPLICATE_JSON_KEY"):
            prep.unique_json(b'{"decisions":{"x":1,"x":2}}')

    def test_invalid_action_or_missing_basis_not_invented(self):
        did = self.row["decision_id"]
        for mapping in ({"decisions": {did: "NOT_APPLICABLE"}, "basis_by_decision": {did: "x"}},
                        {"decisions": {did: "USE_SOURCE"}}):
            with self.subTest(mapping=mapping), self.assertRaises(Exception) as result:
                self.invoke(mapping)
            self.assertIn("allowed" if "NOT_APPLICABLE" in mapping["decisions"].values() else "basis",
                          str(result.exception))


if __name__ == "__main__":
    unittest.main()
