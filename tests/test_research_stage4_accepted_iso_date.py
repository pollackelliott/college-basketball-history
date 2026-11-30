import unittest

import research_stage4 as author
import research_stage4_closeout as closeout


def ledger(**overrides):
    row = {
        "season": "1999-00",
        "source_game_date": "2000-01-10",
        "source_date_token": "J10",
        "date_evidence_status": "EXACT_DATE_FROM_SOURCE_TOKEN",
        "research_game_id": "T-1999-00-0010",
    }
    row.update(overrides)
    return row


class AcceptedInstitutionalSourceDateTests(unittest.TestCase):
    def test_century_crossing_accepted_iso_date_preserved_exactly(self):
        parent = ledger()
        self.assertEqual(closeout.accepted_source_date_iso(parent), "2000-01-10")
        self.assertEqual(
            author._legacy_date_projection(parent, parent["research_game_id"]),
            ("2000-01-10", "", []),
        )
        self.assertEqual(closeout.expected_parent_values(parent)["game_date"], "2000-01-10")

    def test_early_historical_accepted_date(self):
        parent = ledger(
            season="1899-00",
            source_game_date="1900-02-02",
            source_date_token="F2",
            research_game_id="T-1899-00-0001",
        )
        self.assertEqual(closeout.accepted_source_date_iso(parent), "1900-02-02")

    def test_rejects_invalid_or_unsupported_accepted_date(self):
        for field, value in [
            ("source_game_date", "2000-01-11"),
            ("source_game_date", "2001-01-10"),
            ("source_game_date", "2000-13-10"),
            ("date_evidence_status", "UNRESEARCHED"),
            ("source_date_token", "F10"),
        ]:
            with self.subTest(field=field, value=value):
                parent = ledger(**{field: value})
                self.assertEqual(closeout.accepted_source_date_iso(parent), "")
                date, note, defects = author._legacy_date_projection(
                    parent, parent["research_game_id"]
                )
                self.assertEqual(date, "")
                self.assertEqual(len(defects), 1)
                self.assertEqual(
                    defects[0]["reason"], "ACCEPTED_SOURCE_GAME_DATE_INVALID"
                )

    def test_existing_current_game_date_remains_primary(self):
        parent = ledger(game_date="2000-01-10")
        self.assertEqual(
            author._legacy_date_projection(parent, parent["research_game_id"]),
            ("2000-01-10", "", []),
        )

    def test_original_mmddyy_source_date_behavior_preserved(self):
        parent = {"season_label": "2012-2013", "source_date": "1/5/13"}
        self.assertEqual(closeout.accepted_source_date_iso(parent), "2013-01-05")


if __name__ == "__main__":
    unittest.main()
