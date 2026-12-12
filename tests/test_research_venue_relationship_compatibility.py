"""Repeated physical venue keys must retain their distinct relationships."""
import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from home_chronology_contract import select_physical_venue_relationship
from onboarding_hardening import refresh_venue_assignment_summaries, WorkflowError
from research_stage4 import _projection
from research_stage4_closeout import _package_venue_matches_parent_key


class PhysicalVenueRelationshipsTest(unittest.TestCase):
    def setUp(self):
        self.primary = dict(source_program_key="sample", venue_key="gym", venue_id="",
                            canonical_name="Old Gym", aliases="Gym", city="Town", state="TX",
                            venue_type="gymnasium", known_opened="1950-12-01", known_closed="",
                            venue_date_precision="EXACT", relationship_type="PRIMARY_HOME",
                            relationship_start="1950-12-01", relationship_end="1972-73",
                            relationship_date_precision="SEASON", site_rule="SOURCE_PROGRAM_HOME",
                            source_basis="documented principal tenure")
        self.occasional = dict(self.primary, relationship_type="PER_GAME_ACCEPTED_HOME_ASSIGNMENT",
                               relationship_start="2008-11-14", relationship_end="2008-11-14",
                               relationship_date_precision="EXACT", source_basis="exact game record")
        self.venues = [self.primary, self.occasional]
        self.opponents = [dict(canonical_opponent_key="other", canonical_opponent_name="Other")]

    def game(self, game_id="g1", date="1960-12-01", season="1960-61", site="HOME"):
        return dict(research_game_id=game_id, source_program_key="sample", season=season,
                    game_date=date, source_opponent_label="Other", normalized_opponent_key="other",
                    team_score="60", opponent_score="50", played_result="W", site_type=site,
                    accepted_venue_key="gym", game_type="REGULAR_SEASON")

    def project(self, games, venues=None):
        return _projection(games, self.opponents, self.venues if venues is None else venues,
                           school_key="sample")

    def test_projection_closeout_and_summaries_preserve_both_relationships(self):
        parent = [self.game(), self.game("g2", "2008-11-14", "2008-09"),
                  self.game("g3", "", "1960-61")]
        games, defects = self.project(parent)
        self.assertEqual(defects, [])
        self.assertEqual([g["curated_venue_name"] for g in games], ["Old Gym"] * 3)
        self.assertEqual(games[2]["game_date"], "")
        original = copy.deepcopy(self.venues)
        for game in games:
            self.assertTrue(_package_venue_matches_parent_key(game, "gym", {"gym": self.venues}, self.venues))
        refreshed, report = refresh_venue_assignment_summaries(games, self.venues,
            accepted_venue_keys_by_game={g["source_game_id"]: "gym" for g in games})
        self.assertEqual(report["status"], "PASS")
        self.assertEqual([row["games_currently_assigned"] for row in refreshed], ["2", "1"])
        self.assertEqual(refreshed[1]["first_assigned_game"], "2008-11-14")
        self.assertEqual(self.venues, original)
        for a, b in zip(original, refreshed):
            self.assertEqual(a, {k: b[k] for k in a})
        reversed_games, defects = self.project(parent, list(reversed(self.venues)))
        self.assertEqual(defects, [])
        self.assertEqual(reversed_games, games)

    def test_conflicting_physical_identity_is_rejected(self):
        for field, value in [("venue_id", "VEN-999999"), ("city", "Other Town"),
                             ("canonical_name", "New Gym"), ("known_opened", "2008-01-01")]:
            with self.subTest(field=field):
                venues = [self.primary, dict(self.occasional, **{field: value})]
                _, defects = self.project([self.game()], venues)
                self.assertIn("ACCEPTED_VENUE_KEY_NOT_UNIQUE", [d["reason"] for d in defects])

    def test_duplicate_overlap_gap_wrong_site_and_uncertain_season_are_rejected(self):
        overlap = dict(self.occasional, relationship_start="1960-01-01", relationship_end="1961-12-31")
        partial_season = dict(self.occasional, relationship_start="1960-11-14", relationship_end="1960-11-14")
        cases = [([self.primary, dict(self.primary)], self.game()),
                 ([self.primary, overlap], self.game()),
                 (self.venues, self.game(date="1980-11-14", season="1980-81")),
                 (self.venues, self.game(site="AWAY")),
                 ([self.primary, partial_season], self.game(date="")),
                 (self.venues, self.game(date="", season="2008-09"))]
        for venues, game in cases:
            with self.subTest(game=game, venues=venues):
                _, defects = self.project([game], venues)
                self.assertIn("ACCEPTED_VENUE_KEY_NOT_UNIQUE", [d["reason"] for d in defects])
        projected, _ = self.project([self.game()])
        game = projected[0]
        self.assertFalse(_package_venue_matches_parent_key(game, "gym", {"gym": [self.primary, overlap]}, [self.primary, overlap]))
        with self.assertRaises(WorkflowError):
            refresh_venue_assignment_summaries(projected, [self.primary, overlap],
                                               accepted_venue_keys_by_game={"g1": "gym"})

    def test_legacy_single_row_unchanged(self):
        legacy = dict(venue_key="gym", canonical_name="Old Gym")
        self.assertIs(select_physical_venue_relationship([legacy], game_date="", site_type="UNKNOWN"), legacy)
        with self.assertRaises(ValueError):
            select_physical_venue_relationship([], game_date="", site_type="UNKNOWN")


if __name__ == "__main__":
    unittest.main()
