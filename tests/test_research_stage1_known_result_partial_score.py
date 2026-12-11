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


class AgreeingScoreAssertionsTests(PartialScoreTests):
    def setUp(self):
        self.school = "north-texas"
        self.row = {"research_game_id": "UNT-1974-75-026", "season_label": "1974-75",
                    "game_inclusion": "INCLUDED", "played_result": "L",
                    "opponent_literal": "Louisville", "team_score": "", "opponent_score": "92",
                    "raw_source_row": "Louisville 92, North Texas State 83; March 1 1975",
                    "source_citation": "Preserved assertion A"}
        # 0013 reports both 92-83 and 92-73; the second literal below is a
        # regression fixture, not a newly authenticated historical quotation.
        self.sources = {"evidence/a.txt": self.row["raw_source_row"].encode(),
                        "evidence/b.txt": b"North Texas State 73, Louisville 92"}
        self.claims = []
        for path, citation, score, order, excerpt in (
            ("evidence/a.txt", "Preserved assertion A", 83, ["opponent","team"],
             "Louisville 92, North Texas State 83"),
            ("evidence/b.txt", "Preserved assertion B", 73, ["team","opponent"],
             "North Texas State 73, Louisville 92")):
            self.claims.append({
                "research_game_id": self.row["research_game_id"], "season": "1974-75",
                "source_member": path, "member_sha256": mod.sha256_bytes(self.sources[path]),
                "source_citation": citation, "literal_excerpt": self.sources[path].decode(),
                "score_excerpt": excerpt, "team_label": "North Texas State", "opponent_label": "Louisville",
                "score_order": order, "team_score": score, "opponent_score": 92})
        self.evidence = {"schema_version": 1, "school_key": self.school,
            "research_base_sha": "a"*40, "games": [{
                "research_game_id": self.row["research_game_id"], "season": "1974-75",
                "result": "L", "team_score": "", "opponent_score": "92", "missing_field": "team_score",
                "evidence_kind": "SCORE_ASSERTIONS_AGREE", "competitive_inclusion": True,
                "aggregate_result_allocation_used": False,
                "literal_source_row": self.row["raw_source_row"], "source_citation": self.row["source_citation"],
                "score_assertions": self.claims,
                "outcome_adjudication": "Both independent score claims establish the loss; team score unresolved."}]}
    def audit(self):
        raw = json.dumps(self.evidence).encode()
        return mod._partial_score_evidence(
            {**self.sources, mod.PARTIAL_SCORES: raw},
            {"research_base_sha": "a"*40, "known_result_partial_score_evidence_sha256": mod.sha256_bytes(raw)},
            [self.row], self.school)
    def test_disputed_score_agreed_outcome(self):
        original = dict(self.row)
        accepted, defects = self.audit()
        self.assertEqual(accepted, {self.row["research_game_id"]})
        self.assertEqual(defects, [])
        self.assertEqual(self.row, original)
    def test_ordered_score_pair_requires_literal_orientation(self):
        claim = self.claims[1]
        self.sources["evidence/b.txt"] = b"Louisville / North Texas State; 92-73"
        claim.update(member_sha256=mod.sha256_bytes(self.sources["evidence/b.txt"]),
                     literal_excerpt=self.sources["evidence/b.txt"].decode(),
                     score_excerpt="92-73", score_order=["opponent","team"],
                     orientation_excerpt="Louisville / North Texas State")
        self.assertFalse(self.audit()[1])
        claim["orientation_excerpt"] = "North Texas State / Louisville"
        self.assertTrue(self.audit()[1])
    def test_reject_disagreeing_outcome_and_ambiguous_digits(self):
        claim = self.claims[1]
        for score in ("93", "C7"):
            with self.subTest(score=score):
                literal = f"North Texas State {score}, Louisville 92"
                self.sources["evidence/b.txt"] = literal.encode()
                claim.update(member_sha256=mod.sha256_bytes(literal.encode()),
                             literal_excerpt=literal, score_excerpt=literal,
                             team_score=93 if score == "93" else 67)
                self.assertTrue(self.audit()[1])
    def test_reject_single_claim_or_duplicate_citation(self):
        self.claims[1]["source_citation"] = self.claims[0]["source_citation"]
        self.assertTrue(self.audit()[1])
        self.claims.pop()
        self.assertTrue(self.audit()[1])
    def test_reject_unbound_source_or_wrong_game_or_known_score(self):
        claim = self.claims[1]
        for key, value in (("member_sha256", "0"*64), ("research_game_id","different"),
                           ("opponent_score",91), ("score_order",["opponent","team"])):
            old = claim[key]
            claim[key] = value
            self.assertTrue(self.audit()[1])
            claim[key] = old
    def test_coi_ambiguous_original_is_not_a_complete_score_claim(self):
        self.school = "boise-state"
        self.row.update(research_game_id="BOISE-EXP-S1-WEST-0007-003", season_label="1950-51",
                        opponent_literal="College of Idaho", team_score="59", opponent_score="",
                        raw_source_row="College of Idaho C7, Boise JC 59", source_citation="Oregon Statesman")
        self.evidence["school_key"] = self.school
        entry = self.evidence["games"][0]
        entry.update(research_game_id=self.row["research_game_id"], season="1950-51",
                     team_score="59", opponent_score="", missing_field="opponent_score",
                     literal_source_row=self.row["raw_source_row"], source_citation=self.row["source_citation"])
        for i, claim in enumerate(self.claims):
            literal = "College of Idaho C7, Boise JC 59" if i == 0 else "College of Idaho 67, Boise JC 59"
            name = claim["source_member"]
            self.sources[name] = literal.encode()
            claim.update(research_game_id=self.row["research_game_id"], season="1950-51",
                         source_citation="Oregon Statesman" if i == 0 else "Reciprocal candidate",
                         member_sha256=mod.sha256_bytes(literal.encode()), literal_excerpt=literal,
                         score_excerpt=literal, team_label="Boise JC", opponent_label="College of Idaho",
                         score_order=["opponent","team"], team_score=59, opponent_score=67)
        self.row["source_team_label"] = "Boise JC"
        self.assertFalse(self.audit()[0])
        self.assertTrue(self.audit()[1])


# Do not rerun the inherited direct-statement tests against different fixtures.
for _name in vars(PartialScoreTests):
    if _name.startswith("test_"):
        setattr(AgreeingScoreAssertionsTests, _name, None)
