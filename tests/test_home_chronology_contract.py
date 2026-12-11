import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

from home_chronology_contract import (
    bind_inherited_relationship,
    presentation_role,
    principal_chronology_report,
    project_primary_rows,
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


class PrincipalProjectionTests(unittest.TestCase):
    def principal(self, start="1950", end="1970", **changes):
        return row(start, end, **{"canonical_name": "Arena A", "site_rule": "principal tenure; documented exceptions only", **changes})

    def report(self, rows, expected=None, registered=False):
        if expected is None:
            expected = [relationship_identity(r) for r in rows]
        return principal_chronology_report("example", rows, expected_relationships=expected,
                                           require_registered=registered)

    def test_interrupted_tenure_keeps_two_physical_ids_three_intervals(self):
        rows = [self.principal(), self.principal("1970", "1980", venue_key="arena-b", venue_id="VEN-000002", canonical_name="Arena B"),
                self.principal("1980", "1990")]
        report = self.report(rows)
        self.assertEqual(report["status"], "MECHANICALLY_READY", report)
        self.assertEqual([p["display_years"] for p in report["projection"]], ["1950–1970", "1970–1980", "1980–1990"])
        self.assertEqual(len({p["venue_id"] for p in report["projection"]}), 2)

    def test_year_boundaries_do_not_follow_first_last_assigned_games(self):
        r = self.principal(first_assigned_game="1960-01-01", last_assigned_game="1961-02-02")
        self.assertEqual(self.report([r])["projection"][0]["display_years"], "1950–1970")

    def test_documented_temporary_principal_not_occasional_home(self):
        r = self.principal("1971", "1972", relationship_type="TEMPORARY_PRIMARY_HOME")
        occasional = self.principal("1973", "1974", relationship_type="TEMPORARY_HOME_PER_GAME_ACCEPTED")
        report = self.report([r, occasional], [relationship_identity(r)])
        self.assertEqual(report["projection"][0]["display_role"], "temporary")
        self.assertEqual(len(report["projection"]), 1)
        self.assertEqual(project_primary_rows("example", [r, occasional]), [])

    def test_explicit_mixed_use_principal_is_supported(self):
        r = self.principal(relationship_type="PRIMARY_HOME_WITH_DOCUMENTED_ALTERNATES_AND_POSTSEASON")
        self.assertEqual(self.report([r])["status"], "MECHANICALLY_READY")

    def test_unrecognized_declared_principal_is_blocked_not_silently_omitted(self):
        r = self.principal(relationship_type="PRIMARY_HOME_WITH_CUSTOM_EXCEPTION")
        report = self.report([r])
        self.assertEqual(report["status"], "BLOCKED")
        self.assertEqual(report["missing_relationships"], [relationship_identity(r)])

    def test_unsupported_overlap_rejected(self):
        r = self.principal("1960", "1980", venue_key="arena-b", venue_id="VEN-000002")
        self.assertEqual(self.report([self.principal(), r])["status"], "BLOCKED")

    def test_duplicate_bounds_with_different_precision_rejected(self):
        self.assertEqual(self.report([self.principal(), self.principal(relationship_date_precision="MIXED")])["status"], "BLOCKED")

    def test_unknown_bounds_do_not_become_present_or_assigned_dates(self):
        r = self.principal("UNKNOWN", "UNKNOWN", first_assigned_game="1960-01-01")
        report = self.report([r])
        self.assertEqual(report["status"], "MECHANICALLY_READY")
        self.assertEqual(report["projection"][0]["display_years"], "Dates not established")
        self.assertEqual(report["unknown_bound_relationships"], [relationship_identity(r)])

    def test_blank_bound_and_reverse_bound_rejected(self):
        for r in [self.principal("1950", ""), self.principal("1980", "1970")]:
            self.assertEqual(self.report([r])["status"], "BLOCKED")

    def test_explicit_month_does_not_become_season(self):
        m = self.principal("2000-01", "2000-02", relationship_date_precision="MONTH")
        s = self.principal("2000-01", "2000-01", relationship_date_precision="SEASON")
        self.assertEqual(self.report([m])["projection"][0]["display_years"], "2000–2000")
        self.assertEqual(self.report([s])["projection"][0]["display_years"], "2000–2001")
        ambiguous = self.principal("2000-01", "2001", relationship_date_precision="MIXED")
        self.assertEqual(self.report([ambiguous])["status"], "BLOCKED")

    def test_provisional_identity_ready_only_before_registration_boundary(self):
        r = self.principal(venue_id="")
        self.assertEqual(self.report([r])["status"], "MECHANICALLY_READY")
        self.assertEqual(self.report([r], registered=True)["status"], "BLOCKED")

    def test_key_id_conflict_rejected(self):
        r = self.principal("1980", "1990", venue_id="VEN-000002")
        self.assertEqual(self.report([self.principal(), r])["status"], "BLOCKED")

    def test_exact_predecessor_hash_uses_existing_canonical_encoding(self):
        from all_history_expansion_freeze import canonical_row_sha256
        r = self.principal()
        self.assertEqual(relationship_row_sha256(r), canonical_row_sha256(r))


class GonzagaAcceptedLegacyChronologyTests(unittest.TestCase):
    # Exact relationship identities, localities and precision from authenticated
    # checkpoint 0104, including its accepted inherited exception semantics.
    def setUp(self):
        self.cave = row("1907", "1954", source_program_key="gonzaga",
            venue_key="gonzaga-administration-building-gymnasium", venue_id="",
            canonical_name="Administration Building Gymnasium", city="Spokane", state="WA",
            aliases="The Cave; College Hall Gymnasium",
            site_rule="Principal HOME before transition; exact later exception 1956-01-13",
            first_assigned_game="1907-12-16", last_assigned_game="1956-01-13")
        self.coliseum = row("1954-1955", "1964-1965", source_program_key="gonzaga",
            venue_key="spokane-coliseum", venue_id="VEN-000640", canonical_name="Spokane Coliseum",
            city="Spokane", state="WA", relationship_type="source_program_home_with_exceptions",
            relationship_date_precision="season",
            site_rule="Principal tenure; inherited exact exceptions 1977-12-13 and 1979-12-05",
            first_assigned_game="1955-01-17", last_assigned_game="1958-02-14")

    def report(self, rows):
        return principal_chronology_report("gonzaga", rows,
            expected_relationships=[relationship_identity(r) for r in rows])

    def test_exact_accepted_handoff_and_legacy_role_without_mutation(self):
        rows = [self.cave, self.coliseum]
        before = [dict(r) for r in rows]
        for order in (rows, list(reversed(rows))):
            report = self.report(order)
            self.assertEqual(report["status"], "MECHANICALLY_READY", report)
            self.assertEqual(report["principal_relationship_count"], 2)
            self.assertEqual({p["canonical_name"]: p["display_years"] for p in report["projection"]},
                {"Administration Building Gymnasium": "1907–1954", "Spokane Coliseum": "1954–1965"})
        self.assertEqual(rows, before)
        self.assertIsNone(presentation_role("gonzaga", self.coliseum))
        self.assertEqual(project_primary_rows("gonzaga", rows, require_registered=False),
                         project_primary_rows("gonzaga", [self.cave], require_registered=False))

    def test_legacy_role_scope_is_exact(self):
        for changes in ({"venue_id": "VEN-000641"}, {"venue_key": "other-coliseum"},
                        {"relationship_start": "1953-1954"}, {"relationship_end": "1965-1966"},
                        {"relationship_date_precision": "year"}, {"canonical_name": "Other Arena"},
                        {"city": "Other City"}, {"state": "ID"}, {"source_program_key": "other"}):
            with self.subTest(changes=changes):
                r = dict(self.coliseum, **changes)
                self.assertEqual(self.report([self.cave, r])["status"], "BLOCKED")
        other = dict(self.coliseum, source_program_key="example")
        self.assertEqual(project_primary_rows("example", [other], strict=True), [])

    def test_true_or_unapproved_mixed_precision_overlap_still_blocks(self):
        for changes in ({"relationship_end": "1955"}, {"relationship_start": "1908"},
                        {"venue_key": "another-gymnasium"}, {"relationship_date_precision": "MIXED"}):
            with self.subTest(changes=changes):
                cave = dict(self.cave, **changes)
                report = self.report([cave, self.coliseum])
                self.assertEqual(report["status"], "BLOCKED", report)
        overlap = row("1953", "1956", source_program_key="gonzaga", venue_key="third-arena",
                      venue_id="VEN-000002", canonical_name="Third Arena", site_rule="principal")
        self.assertEqual(self.report([self.cave, self.coliseum, overlap])["status"], "BLOCKED")

    def test_registered_boundary_still_requires_physical_identity(self):
        report = principal_chronology_report("gonzaga", [self.cave, self.coliseum],
            expected_relationships=[relationship_identity(self.cave), relationship_identity(self.coliseum)],
            require_registered=True)
        self.assertEqual(report["status"], "BLOCKED")


if __name__ == "__main__":
    unittest.main()
