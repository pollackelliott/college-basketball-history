"""Regression coverage for accepted source-school score and HOME research debt.

These cases exercise generic Stage 4 representation compatibility only.
No game result, venue conclusion, or research exception may be inferred.
"""

import unittest

import research_stage4 as author
import research_stage4_closeout as closeout


def source_row():
    return {
        "research_game_id": "T-2000-01-0001",
        "season": "2000-01",
        "source_opponent_literal": "Old College",
        "canonical_opponent_key": "old-college",
        "canonical_opponent_name": "Old College",
        "new_mexico_points": "66",
        "opponent_points": "62",
        "on_court_result": "W",
        "source_score_literal": "66-62",
        "source_result_literal": "W",
        "source_raw_text": "Old College W 66-62",
        "game_type": "REGULAR_SEASON",
        "site_type": "UNKNOWN",
    }


def opponents():
    return [{
        "source_program_key": "test",
        "source_opponent_label": "Old College",
        "canonical_opponent_key": "old-college",
        "canonical_opponent_name": "Old College",
        "current_d1": "No",
    }]


class Stage4AcceptedScoreAndHomeDebtTests(unittest.TestCase):
    def test_accepted_source_school_score_survives_projection_and_closeout(self):
        parent = source_row()
        games, defects = author._projection(
            [parent], opponents(), [], school_key="test"
        )
        self.assertEqual(defects, [])
        self.assertEqual(len(games), 1)
        self.assertEqual(
            (games[0]["team_score"], games[0]["opponent_score"]),
            ("66", "62"),
        )
        self.assertEqual(
            closeout.expected_parent_values(parent)["team_score"], "66"
        )
        self.assertEqual(
            closeout.compare_parent_semantics(
                [parent], games, [], school_key="test"
            ),
            [],
        )

    def test_closeout_still_rejects_real_score_mutation(self):
        parent = source_row()
        games, defects = author._projection(
            [parent], opponents(), [], school_key="test"
        )
        self.assertFalse(defects)
        altered = dict(games[0], team_score="67")
        mismatches = closeout.compare_parent_semantics(
            [parent], [altered], [], school_key="test"
        )
        self.assertTrue(any(
            issue["field"] == "team_score" for issue in mismatches
        ))

    def test_explicit_home_venue_exception_outweighs_generic_stage3a_debt(self):
        row = source_row()
        row.update({
            "site_type": "HOME",
            "stage3a_site_research_status": "RESEARCHED_UNRESOLVED",
            "stage3a_site_research_basis": "Generic ancient-site debt",
            "stage3a2_home_venue_status": "RESEARCHED_UNRESOLVED_HOME_VENUE",
            "site_research_status": "RESEARCHED_UNRESOLVED_HOME_VENUE",
            "site_research_basis": (
                "HOME and Albuquerque, NM established; physical building "
                "unrecoverable after institutional and reciprocal review."
            ),
        })
        self.assertEqual(author._research_accounting(row), (
            "RESEARCHED_UNRESOLVED_HOME_VENUE",
            row["site_research_basis"],
        ))

    def test_home_exception_is_not_inferred_from_single_unsupported_claim(self):
        row = source_row()
        row.update({
            "site_type": "HOME",
            "stage3a_site_research_status": "RESEARCHED_UNRESOLVED",
            "stage3a_site_research_basis": "Generic debt",
            "stage3a2_home_venue_status": "ACTIVE",
            "site_research_status": "RESEARCHED_UNRESOLVED_HOME_VENUE",
            "site_research_basis": "Uncorroborated exception claim",
        })
        self.assertEqual(
            author._research_accounting(row),
            ("RESEARCHED_UNRESOLVED", "Generic debt"),
        )

    def test_explicit_current_team_score_remains_primary(self):
        row = source_row()
        row["team_score"] = "66"
        self.assertEqual(
            author._legacy_score_projection(
                row, game_id=row["research_game_id"]
            )[:2],
            ("66", "62"),
        )
        self.assertEqual(
            closeout.expected_parent_values(row)["team_score"], "66"
        )


if __name__ == "__main__":
    unittest.main()
