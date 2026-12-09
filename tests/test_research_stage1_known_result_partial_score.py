"""Known-result partial scores require exact preserved independent outcome evidence."""
import json
import unittest

import research_stage1_early_history_uncertainty as mod


class PartialScoreTests(unittest.TestCase):
    def setUp(self):
        self.row = {"research_game_id": "G1", "season_label": "1919-20",
                    "game_inclusion": "INCLUDED", "played_result": "W",
                    "team_score": "", "opponent_score": "34",
                    "raw_source_row": "Example defeated Opponent; opponent scored 34",
                    "source_citation": "Contemporary newspaper p4"}
        self.evidence = {"schema_version": 1, "school_key": "example",
            "research_base_sha": "a" * 40, "games": [
                {"research_game_id": "G1", "season": "1919-20", "result": "W",
                 "team_score": "", "opponent_score": "34", "missing_field": "team_score",
                 "evidence_kind": "DIRECT_OUTCOME_STATEMENT", "competitive_inclusion": True,
                 "aggregate_result_allocation_used": False,
                 "literal_source_row": self.row["raw_source_row"],
                 "source_citation": self.row["source_citation"],
                 "direct_outcome_excerpt": "Example defeated Opponent",
                 "outcome_adjudication": "Explicit defeat establishes known outcome independently"}]}

    def audit(self):
        raw = json.dumps(self.evidence).encode()
        return mod._partial_score_evidence(
            {mod.PARTIAL_SCORES: raw},
            {"research_base_sha": "a"*40,
             "known_result_partial_score_evidence_sha256": mod.sha256_bytes(raw)},
            [self.row], "example")

    def test_direct_statement_preserves_known_result(self):
        accepted, defects = self.audit()
        self.assertEqual(accepted, {"G1"})
        self.assertFalse(defects)

    def test_score_fragment_is_not_independent_outcome(self):
        self.evidence["games"][0]["direct_outcome_excerpt"] = "34"
        accepted, defects = self.audit()
        self.assertFalse(accepted)
        self.assertIn("PARTIAL_SCORE_OUTCOME_EVIDENCE_INSUFFICIENT:G1", defects)

    def test_missing_result_cannot_be_inferred(self):
        self.row["played_result"] = ""
        accepted, defects = self.audit()
        self.assertFalse(accepted)
        self.assertTrue(defects)

    def test_evidence_must_match_preserved_literal_and_score(self):
        self.evidence["games"][0]["opponent_score"] = "35"
        self.assertTrue(self.audit()[1])
        self.evidence["games"][0]["opponent_score"] = "34"
        self.row["raw_source_row"] = "Example 34 Opponent C7"
        self.assertTrue(self.audit()[1])
