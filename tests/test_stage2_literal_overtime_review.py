"""Gate-1-only review for a literal overtime token with omitted structured value."""
import copy
import sys
import unittest
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from onboarding_plan import (
    WorkflowError, _literal_overtime_periods, _literal_overtime_review_decisions,
    _validate_literal_overtime_review, _apply_literal_overtime_review,
)
from frozen_venue_authority import (
    FrozenVenueSplitAuthorityError,
    sealed_pre_ingest_semantic_delta,
    sealed_post_reconciliation_semantic_delta,
)

class LiteralOvertimeReviewTests(unittest.TestCase):
    def fixture(self, identity=False, new=False):
        source = dict(source_game_id="S1", source_program_key="alpha",
                      season_label="2000-2001", game_date="2001-01-01",
                      normalized_opponent_key="beta", team_score="71",
                      opponent_score="70", played_result="W",
                      raw_text="J1 Beta W2ot 71-70", overtime_periods="")
        canonical = dict(canonical_game_id="G1", overtime_periods="0",
                         game_date="2001-01-01")
        if new:
            canonical.update(canonical_game_id="NEW", overtime_periods="")
        assertion = dict(source, canonical_game_id=canonical["canonical_game_id"])
        choices = ([dict(category="identity", source_game_id="S1",
                         allowed_actions=["MATCH_CANONICAL:G1", "FORCE_NEW"])]
                   if identity else [])
        confident = {} if identity or new else {"G1": [{"source_game_id": "S1"}]}
        candidates = {} if new else {"G1": canonical}
        decision, = _literal_overtime_review_decisions(
            "alpha", [source], choices, confident, candidates, {},
        )
        decision.update(decision="APPLY_LITERAL_OVERTIME_PATCH",
                        resolution_basis="Literal game result and score reviewed.",
                        source_patch={"overtime_periods": "2"},
                        canonical_patch={"overtime_periods": "2"})
        return decision, source, assertion, canonical

    def test_literal_score_binding_and_ambiguity(self):
        _, source, _, _ = self.fixture()
        self.assertEqual(_literal_overtime_periods(source), "2")
        for raw in ("W2ot 72-70", "L2ot 71-70", "W69ot 71-70",
                    "W2ot 71-70 Wot 71-70", "Beta W 71-70"):
            self.assertEqual(_literal_overtime_periods(dict(source, raw_text=raw)), "")

    def test_confident_and_conditional_and_new(self):
        for identity, new, choice in ((False, False, ""), (True, False, "MATCH_CANONICAL:G1"),
                                       (False, True, "")):
            item, source, assertion, canonical = self.fixture(identity, new)
            before = source["raw_text"]
            self.assertTrue(_apply_literal_overtime_review(item, source, assertion, canonical, choice))
            self.assertEqual([row["overtime_periods"] for row in (source, assertion, canonical)], ["2"] * 3)
            self.assertEqual(source["raw_text"], before)
            self.assertEqual(assertion["raw_text"], before)

    def test_force_new_and_reject_wrong_candidate(self):
        item, source, assertion, canonical = self.fixture(True)
        with self.assertRaises(WorkflowError):
            _apply_literal_overtime_review(item, source, assertion, canonical, "FORCE_NEW")
        canonical.update(canonical_game_id="NEW", overtime_periods="")
        assertion["canonical_game_id"] = "NEW"
        self.assertTrue(_apply_literal_overtime_review(item, source, assertion, canonical, "FORCE_NEW"))

    def test_rejects_wrong_value_raw_drift_canonical_drift_and_extra_patch(self):
        for defect in ("value", "raw", "canonical", "extra"):
            item, source, assertion, canonical = self.fixture()
            if defect == "value":
                item["source_patch"]["overtime_periods"] = "3"
            elif defect == "raw":
                source["raw_text"] += " altered"
            elif defect == "canonical":
                canonical["overtime_periods"] = "1"
            else:
                item["canonical_patch"]["game_date"] = "2001-02-01"
            with self.assertRaises(WorkflowError):
                _apply_literal_overtime_review(item, source, assertion, canonical, "")
            self.assertEqual(source["overtime_periods"], "")
            self.assertEqual(assertion["overtime_periods"], "")

    def test_unresolved_is_nonmutating(self):
        item, source, assertion, canonical = self.fixture()
        item.update(decision="LEAVE_UNRESOLVED", source_patch={}, canonical_patch={})
        before = copy.deepcopy((source, assertion, canonical))
        self.assertFalse(_apply_literal_overtime_review(item, source, assertion, canonical, ""))
        self.assertEqual((source, assertion, canonical), before)

    def test_final_semantic_projection_accepts_only_exact_late_overtime_delta(self):
        item, _, _, _ = self.fixture()
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            canonical = repo / "data/canonical/games.csv"
            canonical.parent.mkdir(parents=True)
            canonical.write_text("canonical_game_id,overtime_periods,game_type\nG1,2,NIT\n", encoding="utf-8")
            nit = dict(decision_id="NIT-S2", category="postseason_classification",
                       decision="APPLY_POSTSEASON_CLASSIFICATION_PATCH",
                       source_game_id="S2", source_patch={"curated_game_type": "NIT"})
            approved = dict(school_key="alpha", approved_plan_hash="a" * 64,
                            decisions=[item, nit])
            self.assertEqual(sealed_pre_ingest_semantic_delta(approved),
                             {"S2": {"curated_game_type": "NIT"}})
            self.assertEqual(sealed_post_reconciliation_semantic_delta(repo, "alpha", approved),
                             {"S1": {"overtime_periods": "2"}, "S2": {"curated_game_type": "NIT"}})
            unresolved = dict(item, decision="LEAVE_UNRESOLVED", source_patch={}, canonical_patch={})
            self.assertEqual(sealed_post_reconciliation_semantic_delta(
                repo, "alpha", dict(approved, decisions=[unresolved])), {})
            for changed in (
                dict(item, source_patch={"overtime_periods": "3"}),
                dict(item, canonical_patch={"overtime_periods": "3"}),
                dict(item, source_patch={"overtime_periods": "2", "raw_text": "altered"}),
                dict(item, canonical_patch={"overtime_periods": "2", "game_date": "2001-02-01"}),
                dict(item, venue_relationship_patch={"venue_id": "V1"}),
                dict(item, literal_overtime_frozen_raw="W3ot 71-70"),
                dict(item, literal_overtime_frozen_raw="W2ot 71-70 Wot 71-70"),
                dict(item, literal_overtime_expected="0"),
                dict(item, decision="LEAVE_UNRESOLVED"),
                dict(item, decision="USE_SOURCE"),
                dict(item, source_game_id=""),
            ):
                with self.subTest(changed=changed), self.assertRaises(FrozenVenueSplitAuthorityError):
                    sealed_post_reconciliation_semantic_delta(repo, "alpha", dict(approved, decisions=[changed]))
            with self.assertRaises(FrozenVenueSplitAuthorityError):
                sealed_post_reconciliation_semantic_delta(repo, "alpha", dict(approved, decisions=[item, item]))

if __name__ == "__main__":
    unittest.main()
