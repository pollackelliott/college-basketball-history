"""Regression for accepted historical neutral locality without municipality."""
import unittest

import research_stage4 as author
import research_stage4_closeout as closeout


DETAIL = "Institutional tournament evidence establishes an island in Hawaii; municipality unknown."
BASIS = DETAIL + " | Bounded Stage 3A-3 research completed; remaining locality or modern building fact not established."


def parent_row():
    return {
        "research_game_id": "TEST-001", "season": "1991-92",
        "game_date": "1991-12-21", "source_opponent_label": "Test College",
        "opponent_key": "test-college", "result": "W", "team_score": "83",
        "opponent_score": "75", "game_type": "REGULAR_SEASON",
        "site_type": "NEUTRAL", "stage3a_population": "REGULAR_SEASON",
        "venue_state": "HI", "venue_country": "USA",
        "venue_resolution_status": "RESEARCHED_UNRESOLVED_HISTORICAL_LOCALITY",
        "venue_evidence_basis": DETAIL, "stage3a_final_venue_state": "HI",
        "stage3a_site_research_status": "RESEARCHED_UNRESOLVED",
        "stage3a_site_research_basis": BASIS,
    }


def project(row):
    return author._projection([row], [{"canonical_opponent_key": "test-college",
                                        "canonical_opponent_name": "Test College"}],
                              [], school_key="test")


class DocumentedNeutralPartialLocalityTests(unittest.TestCase):
    def test_accepted_state_and_evidence_preserved_without_city(self):
        for state in ("HI", "FL"):
            with self.subTest(state=state):
                row = dict(parent_row(), venue_state=state, stage3a_final_venue_state=state)
                self.assertEqual(closeout.accepted_documented_neutral_partial_locality(row),
                                 (state, BASIS, DETAIL))
                games, defects = project(row)
                self.assertEqual(defects, [])
                game = games[0]
                self.assertEqual((game["city"], game["state"], game["country"]), ("", "", "USA"))
                self.assertEqual(game["site_research_status"], "RESEARCHED_UNRESOLVED")
                self.assertEqual(game["site_research_basis"], BASIS)
                self.assertIn(f"state={state!r}", game["notes"])
                self.assertIn("municipality unresolved", game["notes"])
                self.assertIn(DETAIL, game["notes"])
                self.assertEqual(author._semantic_projection_defects(row, game), [])
                self.assertEqual(closeout.compare_parent_semantics([row], games, [], school_key="test"), [])

    def test_ineligible_shapes_do_not_gain_projection_exception(self):
        for field, value in (
            ("site_type", "SOURCE_PROGRAM_HOME"), ("site_type", "OPPONENT_HOME"),
            ("stage3b_site_type", "OPPONENT_HOME"), ("game_type", "NCAA_TOURNAMENT"),
            ("game_type", "NIT"), ("game_type", "CONFERENCE_TOURNAMENT"),
            ("game_type", "POSTSEASON"), ("stage3a_population", "POSTSEASON"),
            ("season", "1996-97"), ("venue_city", "Honolulu"),
            ("curated_venue_city", "Honolulu"), ("venue_name", "Test Gym"),
            ("venue_key", "test-gym"), ("accepted_venue_key", "test-gym"),
            ("stage3a_final_venue_state", "FL"), ("curated_venue_state", "CA"),
            ("venue_country", "CA"), ("country", "CA"),
            ("venue_evidence_basis", ""), ("stage3a_site_research_basis", "unsupported"),
            ("venue_resolution_status", "PENDING"), ("stage3a_site_research_status", "RESEARCHED_PARTIAL"),
            ("stage3b_site_research_status", "RESEARCHED_UNRESOLVED"),
        ):
            with self.subTest(field=field, value=value):
                row = dict(parent_row(), **{field: value})
                self.assertIsNone(closeout.accepted_documented_neutral_partial_locality(row))
                self.assertFalse(closeout._accepted_legacy_literal_enrichment_equivalent(
                    row, project(parent_row())[0][0], "state"))

    def test_unsupported_state_and_tampered_package_fail(self):
        row = parent_row()
        self.assertIsNone(closeout.accepted_documented_neutral_partial_locality(
            dict(row, venue_state="ZZ", stage3a_final_venue_state="ZZ")))
        game = project(row)[0][0]
        for field, value in (("notes", "state='HI'"), ("notes", game["notes"].replace("Hawaii", "Florida")),
                             ("city", "Honolulu"), ("state", "FL"),
                             ("curated_venue_name", "Test Gym"), ("curated_site_type", "SOURCE_PROGRAM_HOME"),
                             ("curated_game_type", "NIT"), ("site_research_status", "RESEARCHED_PARTIAL"),
                             ("site_research_basis", "other evidence"), ("country", "CA")):
            with self.subTest(field=field, value=value):
                changed = dict(game, **{field: value})
                self.assertTrue(closeout.compare_parent_semantics([row], [changed], [], school_key="test"))
        self.assertTrue(author._semantic_projection_defects(row, dict(game, notes="state='HI'")))


if __name__ == "__main__":
    unittest.main()
