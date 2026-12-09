import csv
import io
import json
import sys
import unittest
from unittest.mock import patch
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


class AutomaticWorklistTests(unittest.TestCase):
    def setUp(self):
        self.commit = "a" * 40
        self.main = "b" * 40
        self.target = "c" * 40
        self.last = {"operation": prep.OP_STAGE2_CENSUS, "request_id": "school-census",
                     "fresh_runner_verification": "PASS",
                     "remote_stage2_census_equivalence": "PASS",
                     "stage2_status": "CAPABILITY_CENSUS_READY",
                     "protected_main_sha": self.main, "target_branch": "data/school-onboarding",
                     "target_sha": self.target}
        self.state = {"lifecycle_state": "IDLE", "transaction_state": "COMPLETE",
                      "recovery_required": False, "last_operation": self.last}
        self.refs = {prep.CONTROL_BRANCH: self.commit, "main": self.main,
                     self.last["target_branch"]: self.target}

    def invoke(self):
        with patch.object(prep, "git_show_bytes", return_value=encoded(self.state)), \
             patch.object(prep, "validate_control_state"), \
             patch.object(prep, "request_used", return_value=True), \
             patch.object(prep, "remote_head", side_effect=lambda repo, branch: self.refs[branch]), \
             patch.object(prep, "read_verified_census", return_value=({}, {}, {})) as read, \
             patch.object(prep, "prepare_packet", return_value={"status": "RESEARCH_WORKLIST"}) as prepare:
            self.read, self.prepare = read, prepare
            return prep.automatic_worklist(Path("."), self.commit)

    def test_ready_uses_live_authenticator(self):
        self.assertEqual(self.invoke(), {"status": "RESEARCH_WORKLIST"})
        self.read.assert_called_once_with(Path("."), self.commit, archive_only=False)
        self.prepare.assert_called_once_with({}, {}, {})

    def test_blocked_does_not_generate_packet(self):
        self.last["stage2_status"] = "BLOCKED"
        self.assertIsNone(self.invoke())
        self.read.assert_not_called()
        self.prepare.assert_not_called()

    def test_unverified_or_stale_state_is_not_treated_as_blocked(self):
        self.last["stage2_status"] = "BLOCKED"
        self.last["fresh_runner_verification"] = "PENDING"
        with self.assertRaisesRegex(prep.Stop, "AUTOMATIC_CENSUS_NOT_VERIFIED"):
            self.invoke()
        self.last["fresh_runner_verification"] = "PASS"
        self.refs["main"] = "d" * 40
        with self.assertRaisesRegex(prep.Stop, "LIVE_AUTHORITY_CHANGED"):
            self.invoke()

    def test_workflow_is_non_gating_and_uses_existing_diagnostic_upload(self):
        workflow = (ROOT / ".github/workflows/remote-implementation.yml").read_text()
        job = workflow.split("  fresh-stage2-census-verification:", 1)[1].split("  fresh-stage2-proposal-verification:", 1)[0]
        step = job.split("Prepare read-only Gate 1 research worklist when census is ready", 1)[1].split("      - name:", 1)[0]
        self.assertIn("continue-on-error: true", step)
        self.assertIn('--control-commit "$(git rev-parse HEAD)"', step)
        self.assertIn("--automatic-worklist", step)
        self.assertIn('if test -s "$tmp"', step)
        self.assertLess(job.index("remote_implementation_verify.py"), job.index("gate1_packet_preparation.py"))
        self.assertLess(job.index("gate1_packet_preparation.py"), job.index("remote_implementation_stage2_continuation.py"))
        self.assertIn("path: /tmp/remote-implementation-verification", job)



if __name__ == "__main__":
    unittest.main()
