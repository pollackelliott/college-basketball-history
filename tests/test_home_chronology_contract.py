import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

from home_chronology_contract import (
    bind_inherited_relationship,
    presentation_role,
    relationship_identity,
    relationship_row_sha256,
    require_distinct_relationships,
)


def row(start="1950", end="1970", **changes):
    return {"source_program_key": "example", "venue_key": "arena-a",
            "venue_id": "VEN-000001", "relationship_type": "PRIMARY_HOME",
            "relationship_start": start, "relationship_end": end,
            "relationship_date_precision": "YEAR", "source_basis": "facility history",
            "games_currently_assigned": "0", **changes}


class HomeChronologyContractTests(unittest.TestCase):
    def test_return_to_same_building_is_distinct_relationship(self):
        first, second = row(), row("1980", "1990")
        self.assertEqual(first["venue_id"], second["venue_id"])
        self.assertNotEqual(relationship_identity(first), relationship_identity(second))
        require_distinct_relationships([first, second])

    def test_notes_and_counts_cannot_manufacture_new_relationship(self):
        with self.assertRaisesRegex(ValueError, "duplicate"):
            require_distinct_relationships([row(), row(notes="extra evidence")])

    def test_equivalent_season_spellings_are_same_relationship(self):
        a = row("1950-51", "1970-71", relationship_date_precision="SEASON")
        b = row("1950-1951", "1970-1971", relationship_date_precision="season")
        self.assertEqual(relationship_identity(a), relationship_identity(b))

    def test_exact_predecessor_selects_one_of_multiple_tenures(self):
        first, second = row(), row("1980", "1990")
        self.assertEqual(bind_inherited_relationship(
            [first, second], school_key="example", venue_key="arena-a",
            predecessor_sha256=relationship_row_sha256(second)), second)

    def test_identical_duplicate_predecessor_rejected(self):
        a = row()
        with self.assertRaisesRegex(ValueError, "ambiguous"):
            bind_inherited_relationship([a, dict(a)], school_key="example",
                venue_key="arena-a", predecessor_sha256=relationship_row_sha256(a))

    def test_predecessor_rejects_changed_evidence(self):
        a = row()
        with self.assertRaisesRegex(ValueError, "absent"):
            bind_inherited_relationship([row(notes="changed")], school_key="example",
                venue_key="arena-a", predecessor_sha256=relationship_row_sha256(a))

    def test_principal_without_assigned_games_and_occasional_exclusion(self):
        self.assertEqual(presentation_role("example", row()), "primary")
        self.assertIsNone(presentation_role("example", row(relationship_type="PER_GAME_ACCEPTED_HOME_ASSIGNMENT")))

    def test_concurrent_exception_not_generalized(self):
        r = row(venue_id="VEN-000237", relationship_type="SECONDARY_HOME")
        self.assertEqual(presentation_role("villanova", r), "concurrent")
        self.assertIsNone(presentation_role("example", r))

    def test_provisional_identity_is_available_before_registration(self):
        self.assertEqual(relationship_identity(row(venue_id="")), relationship_identity(row()))


if __name__ == "__main__":
    unittest.main()
