"""Keep accepted H/A/N research debt and literal evidence across Stage 4."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from research_stage4 import _projection, _semantic_projection_defects
from research_stage4_closeout import compare_parent_semantics


class AcceptedLedgerCompatibilityTest(unittest.TestCase):
    def setUp(self):
        self.opp = [dict(canonical_opponent_key="other", canonical_opponent_name="Other")]
        self.game = dict(research_game_id="g1", source_program_key="sample", season_label="1960-61",
                         game_date="", source_opponent_label="Other", canonical_opponent_key="other",
                         team_score="60", opponent_score="50", played_result="W", game_type="REGULAR_SEASON",
                         site_type="UNKNOWN", stage3a_site_research_status="RESEARCHED_UNRESOLVED_HAN",
                         stage3a_site_research_basis="Institutional and reciprocal evidence checked; no unique site.",
                         raw_source_row="  Other W 60-50\t", literal_source="  Other W 60-50\t",
                         source_page="10", source_locator="Guide | page 10 | line 1")

    def project(self, row):
        return _projection([row], self.opp, [], school_key="sample")

    def test_accepted_debt_literal_locator_and_unchanged_site(self):
        games, defects = self.project(self.game)
        self.assertEqual(defects, [])
        game = games[0]
        self.assertEqual(game["site_research_status"], "RESEARCHED_UNRESOLVED")
        self.assertEqual(game["site_research_basis"], self.game["stage3a_site_research_basis"])
        self.assertEqual(game["raw_text"], self.game["raw_source_row"])
        self.assertIn(repr(self.game["source_locator"]), game["notes"])
        self.assertEqual(game["curated_site_type"], "UNKNOWN")
        self.assertEqual(game["game_date"], "")
        self.assertEqual(compare_parent_semantics([self.game], games, [], school_key="sample"), [])
        for field in ("site_research_status", "site_research_basis", "raw_text", "notes"):
            with self.subTest(field=field):
                changed = dict(game, **{field: ""})
                self.assertTrue(_semantic_projection_defects(self.game, changed))
                self.assertTrue(compare_parent_semantics([self.game], [changed], [], school_key="sample"))
        changed = dict(game, notes=game["notes"].replace("line 1", "line 10"))
        self.assertTrue(_semantic_projection_defects(self.game, changed))
        self.assertTrue(compare_parent_semantics([self.game], [changed], [], school_key="sample"))

    def test_incompatible_debt_shapes_rejected(self):
        for delta in (dict(stage3a_site_research_basis=""), dict(site_type="HOME"),
                      dict(game_type="POSTSEASON"), dict(curated_venue_name="Known Gym"),
                      dict(accepted_venue_key="known-gym")):
            with self.subTest(delta=delta):
                row = dict(self.game, **delta)
                games, defects = self.project(row)
                self.assertIn("ACCEPTED_SITE_RESEARCH_ACCOUNTING_LOST", [x["reason"] for x in defects])
                self.assertEqual(games[0]["site_research_status"], "")

    def test_literal_event_without_reclassification(self):
        row = dict(self.game, game_type="POSTSEASON", site_type="NEUTRAL", event="NCAA Tournament",
                   stage3a_site_research_status="", stage3a_site_research_basis="")
        games, defects = self.project(row)
        self.assertEqual(defects, [])
        self.assertEqual(games[0]["curated_game_type"], "POSTSEASON")
        self.assertEqual(games[0]["event_or_tournament"], "NCAA Tournament")
        self.assertEqual(compare_parent_semantics([row], games, [], school_key="sample"), [])
        changed = dict(games[0], event_or_tournament="")
        self.assertTrue(_semantic_projection_defects(row, changed))
        self.assertTrue(compare_parent_semantics([row], [changed], [], school_key="sample"))

    def test_active_status_is_not_terminal_accounting(self):
        row = dict(self.game, stage3a_site_research_status="PENDING_HAN")
        games, defects = self.project(row)
        self.assertEqual(games[0]["site_research_status"], "")
        self.assertEqual(defects, [])


if __name__ == "__main__":
    unittest.main()
