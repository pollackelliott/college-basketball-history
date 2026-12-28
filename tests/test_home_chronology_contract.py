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


class ApprovedTulsaInterimChronologyTests(unittest.TestCase):
    def setUp(self):
        common = ("Tulsa 2026-27 media guide named home courts and exact season populations; "
                  "https://tulsahurricane.com/news/2021/3/15/tulsa-hurricane-on-this-date")
        osustats = ("; https://okstate.com/documents/download/2015/5/18/"
                    "http_www_okstate_com_photos_schools_okst_sports_m_baskbl_auto_pdf__gnotes_Tulsa_12-08-10.pdf#page=5")
        # The approved 0028 relationship identity and source evidence are literal,
        # independent fixtures, not values derived from the validator allowlist.
        specs = [
            ("tulsa-harwell-gym", "Harwell Gymnasium", "PRIMARY_HOME", "1921-01-14", "1934-03-02", common),
            ("tulsa-central-high-historic-gym", "Central High School Gymnasium", "SHARED_INTERIM_HOME", "1930-31", "1937-38", common + osustats),
            ("tulsa-coliseum", "Tulsa Coliseum", "SHARED_INTERIM_HOME", "1931-32", "1932-33", common),
            ("tulsa-coliseum", "Tulsa Coliseum", "SHARED_INTERIM_HOME", "1934-35", "1934-35", common),
            ("tulsa-coliseum", "Tulsa Coliseum", "SHARED_INTERIM_HOME", "1937-38", "1937-38", common),
            ("tulsa-cascia-hall-gym", "Cascia Hall Gymnasium", "SHARED_INTERIM_HOME", "1936-37", "1937-38", common),
            ("tulsa-newblock-fieldhouse", "Newblock Fieldhouse", "SHARED_INTERIM_HOME", "1938-39", "1940-41",
             common + osustats + "; https://texashistory.unt.edu/ark:/67531/metapth168201/m1/4/"),
            ("tulsa-webster-high-gym", "Webster High School Gymnasium", "SHARED_INTERIM_HOME", "1938-39", "1938-39", common),
            ("tulsa-rogers-high-gym", "Will Rogers High School Gymnasium", "INTERIM_HOME", "1940-41", "1946-47", common),
        ]
        self.rows = [row(start, end, source_program_key="tulsa", venue_key=key,
                         venue_id="", canonical_name=name, city="Tulsa", state="OK",
                         relationship_type=role, source_basis=evidence,
                         relationship_date_precision="EXACT" if i == 0 else "SEASON",
                         site_rule="SOURCE_PROGRAM_HOME")
                     for i, (key, name, role, start, end, evidence) in enumerate(specs)]
        self.expected = [relationship_identity(r) for r in self.rows]

    def report(self, rows=None, expected=None, school="tulsa", registered=False):
        return principal_chronology_report(
            school, self.rows if rows is None else rows,
            expected_relationships=self.expected if expected is None else expected,
            require_registered=registered)

    def test_exact_interim_overlap_population_and_distinct_roles(self):
        result = self.report()
        self.assertEqual(result["status"], "MECHANICALLY_READY", result["errors"])
        self.assertEqual(result["principal_relationship_count"], 9)
        roles = [r["display_role"] for r in result["projection"]]
        self.assertEqual(roles.count("primary"), 1)
        self.assertEqual(roles.count("shared_interim"), 7)
        self.assertEqual(roles.count("interim"), 1)
        self.assertEqual(result["unresolved_overlap_pairs"], [])
        self.assertEqual([r["display_years"] for r in result["projection"][2:5]],
                         ["1931–1933", "1934–1935", "1937–1938"])
        self.assertEqual(len(project_primary_rows("tulsa", self.rows, require_registered=False)), 1)
        for r in result["projection"]:
            if r["display_role"] != "primary":
                self.assertEqual(r["annotation_role"], r["display_role"])

    def test_registered_rebase_preserves_roles_and_evidence(self):
        keys = {k: "VEN-%06d" % (i + 1)
                for i, k in enumerate(sorted({r["venue_key"] for r in self.rows}))}
        registered = [dict(r, venue_id=keys[r["venue_key"]],
                           games_currently_assigned="12") for r in self.rows]
        self.assertEqual(self.report(registered, registered=True)["status"], "MECHANICALLY_READY")
        self.assertEqual(self.report(registered[:-1], registered=True)["status"], "BLOCKED")

    def test_changed_interim_authority_is_not_accepted(self):
        for field, value in [
            ("source_basis", "unreviewed evidence"), ("canonical_name", "another building"),
            ("city", "another city"), ("state", "TX"), ("site_rule", "NEUTRAL"),
            ("relationship_start", "1929-30"), ("relationship_end", "1938-39"),
            ("relationship_type", "INTERIM_HOME"), ("venue_key", "unapproved-key"),
        ]:
            with self.subTest(field=field):
                changed = [dict(r) for r in self.rows]
                changed[1][field] = value
                self.assertEqual(self.report(changed)["status"], "BLOCKED")
                # Even a newly self-declared population cannot grant approval.
                self.assertEqual(self.report(changed, [relationship_identity(r) for r in changed])["status"], "BLOCKED")

    def test_changed_primary_evidence_does_not_authorize_overlap(self):
        changed = [dict(r) for r in self.rows]
        changed[0]["source_basis"] = "changed primary evidence"
        report = self.report(changed)
        self.assertEqual(report["status"], "BLOCKED")
        self.assertTrue(any("unsupported principal tenure overlap" in e for e in report["errors"]))

    def test_unapproved_primary_overlap_still_fails(self):
        extra = dict(self.rows[0], venue_key="other-arena", canonical_name="Other arena",
                     relationship_start="1931", relationship_end="1933",
                     relationship_date_precision="YEAR")
        changed = self.rows + [extra]
        self.assertEqual(self.report(changed, [relationship_identity(r) for r in changed])["status"], "BLOCKED")

    def test_cannot_generalize_to_another_school_or_same_facility_overlap(self):
        other = [dict(r, source_program_key="other") for r in self.rows]
        self.assertEqual(self.report(other, [relationship_identity(r) for r in other], school="other")["status"], "BLOCKED")
        changed = self.rows + [dict(self.rows[2], relationship_end="1933-34")]
        self.assertEqual(self.report(changed, [relationship_identity(r) for r in changed])["status"], "BLOCKED")

    def test_duplicate_and_per_game_promotion_rejected(self):
        changed = self.rows + [dict(self.rows[2])]
        self.assertEqual(self.report(changed)["status"], "BLOCKED")
        occasional = dict(self.rows[2], relationship_type="PER_GAME_ACCEPTED_HOME_ASSIGNMENT")
        self.assertEqual(project_primary_rows("tulsa", [occasional], strict=True, require_registered=False), [])



class ApprovedWichitaDocumentedHomeTests(unittest.TestCase):
    """Exact 0055-derived chronology, not a newly inferred tenure population.

    Checkpoint ZIP SHA-256:
    f5dfabb8819ff44f279009f2d095674a19e0da94c2f4499d10eb7167e21af6ae
    Approved model and exact permanent preview are independently hash-bound
    below. Registration IDs in the renderer test are disposable test IDs.
    """
    def setUp(self):
        self.school = "wichita-state"
        self.base = "a2949c1b258b3a3fb3f59809c926265a90f90c30"
        approval = "Wichita State checkpoint 0052 (66d0d6670decebbfe4ac6272dfdcade12ae82ef2): "
        barn = (
            "https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/wichita.sidearmsports.com/documents/2017/10/19/2017_18_MBB_FACT_BOOK.pdf#page=90; "
            "https://specialcollections.wichita.edu/collections/local_history/tihen/pdf/People%26Places/Gymnasium_Fairmount_College.PDF; "
            "https://the-shocker.wichita.edu/story.php?eid=26&id=813")
        henrion = (
            "https://the-shocker.wichita.edu/story.php?eid=60&id=1630; "
            "https://goshockers.com/news/2023/1/12/mens-basketball-mbb-preview-tulsa-jan-14.aspx; "
            "https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/wichita.sidearmsports.com/documents/2023/11/1/2023-24_MBB_FactBook.pdf#page=64")
        forum = (
            "https://www.kansas.com/sports/college/wichita-state/article315968241.html; "
            "https://goshockers.com/news/2021/2/24/rh-athletics-played-role-in-universitys-mission-on-race.aspx?path=athletics; "
            "https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/wichita.sidearmsports.com/documents/2018/4/10/MBB_Guide_1979_80.pdf#page=7")
        koch = (
            "https://goshockers.com/sports/2015/4/29/Charles_Koch_Arena_Facility; "
            "https://goshockers.com/news/2026/2/10/mens-basketball-rh-wsu-climbs-into-american-conference-race-with-hot-streak")
        britt = (
            "https://www.sedgwickcounty.org/media/24308/reg07-16.pdf#page=24; "
            "https://www.wichita.edu/industry_and_defense/NIAR/Laboratories/astec/index.php; "
            "https://goshockers.com/news/2026/2/10/mens-basketball-rh-wsu-climbs-into-american-conference-race-with-hot-streak")
        specs = [
            ("fairmount-gymnasium", "Fairmount Gymnasium (The Barn)", "DOCUMENTED_HOME", "1909", "1920", "YEAR", barn, "Wichita", 35),
            ("henrion-gymnasium", "Henrion Gymnasium", "DOCUMENTED_HOME", "1921", "1955", "YEAR", henrion, "Wichita", 29),
            ("wichita-forum", "The Forum", "PRIMARY_HOME", "1951-1952", "1954-1955", "SEASON", forum, "Wichita", 52),
            ("charles-koch-arena", "Charles Koch Arena", "PRIMARY_HOME", "1955-1956", "2001-2002", "SEASON", koch, "Wichita", 665),
            ("britt-brown-arena", "Britt Brown Arena (Kansas Coliseum)", "TEMPORARY_PRIMARY_HOME", "2002-2003", "2002-2003", "SEASON", britt, "Park City", 16),
            ("charles-koch-arena", "Charles Koch Arena", "PRIMARY_HOME", "2003-2004", "PRESENT", "SEASON", koch, "Wichita", 354),
        ]
        self.rows = [row(start, end, source_program_key=self.school,
                         venue_key=key, venue_id="", canonical_name=name,
                         city=city, state="KS", relationship_type=role,
                         relationship_date_precision=precision, source_basis=approval + evidence,
                         site_rule="SOURCE_PROGRAM_HOME", games_currently_assigned=str(count))
                     for key, name, role, start, end, precision, evidence, city, count in specs]
        self.expected = [relationship_identity(r) for r in self.rows]
        model_specs = [
            ("fairmount-gymnasium", "Fairmount Gymnasium (The Barn)", "1909–1920", 1909, False, "documented", []),
            ("henrion-gymnasium", "Henrion Gymnasium", "1921–1955", 1921, False, "documented", ["Memorial Gymnasium"]),
            ("wichita-forum", "The Forum", "1951–1955", 1951, False, "primary", []),
            ("charles-koch-arena", "Charles Koch Arena", "1955–2002; 2003–Present", 1955, True, "primary", ["WU Fieldhouse", "WSU Fieldhouse", "Henry Levitt Arena"]),
            ("britt-brown-arena", "Britt Brown Arena (Kansas Coliseum)", "2002–2003", 2002, False, "temporary", []),
        ]
        self.model = {"note": "", "rows": [
            dict(venue_id=key, name=name, years=years, start_year=start,
                 current=current, role=role, former_names=former, alternate_names=[])
            for key, name, years, start, current, role, former in model_specs]}
        # Independent source-derived counts: 16 pre-1951 Forum exact games and
        # 13 occasional HOME games are outside the six principal/documented stints.
        self.assertEqual(sum(int(r["games_currently_assigned"]) for r in self.rows) + 16 + 13, 1180)

    def report(self, rows=None, expected=None, school=None, registered=False):
        return principal_chronology_report(
            school or self.school, self.rows if rows is None else rows,
            expected_relationships=self.expected if expected is None else expected,
            require_registered=registered)

    def test_exact_checkpoint_projection_and_approved_preview(self):
        import hashlib
        import json
        from home_arena_presentation import preview_text
        self.assertEqual(hashlib.sha256((json.dumps(self.model, ensure_ascii=False,
                            indent=2, sort_keys=True) + "\n").encode()).hexdigest(),
                         "2143e82879a6618e95b55ff455568b9fc90522e9b3bbb68f12e80da3955a1967")
        self.assertEqual(hashlib.sha256(preview_text(self.model).encode()).hexdigest(),
                         "40bb81b3a500ec21871ab67bd36bab7c4f209a1278b5e9f80a73b6ee169e5b06")
        before = [dict(r) for r in self.rows]
        report = self.report()
        self.assertEqual(report["status"], "MECHANICALLY_READY", report)
        self.assertEqual(report["principal_relationship_count"], 6)
        self.assertEqual([r["display_role"] for r in report["projection"]],
                         ["documented", "documented", "primary", "primary", "temporary", "primary"])
        self.assertEqual([r["display_years"] for r in report["projection"]],
                         ["1909–1920", "1921–1955", "1951–1955", "1955–2002", "2002–2003", "2003–Present"])
        self.assertEqual([r["annotation_role"] for r in report["projection"][:2]],
                         ["documented", "documented"])
        self.assertEqual(report["unresolved_overlap_pairs"], [])
        self.assertEqual(self.rows, before)
        self.assertEqual(project_primary_rows(self.school, self.rows[:2],
                                              require_registered=False), [])

    def test_exact_approved_rows_require_evidence_and_identity(self):
        for index in (0, 1):
            for field, value in (
                ("source_basis", "unapproved source"), ("site_rule", "NEUTRAL"),
                ("canonical_name", "Other building"), ("city", "Other city"),
                ("state", "MO"), ("venue_key", "other-key"),
                ("relationship_start", "1908"), ("relationship_end", "1956"),
                ("relationship_date_precision", "SEASON"), ("source_program_key", "other"),
            ):
                with self.subTest(index=index, field=field):
                    changed = [dict(r) for r in self.rows]
                    changed[index][field] = value
                    self.assertEqual(self.report(changed)["status"], "BLOCKED")
                    self.assertEqual(self.report(changed, [relationship_identity(r) for r in changed])["status"], "BLOCKED")
        other = [dict(self.rows[0], source_program_key="other")]
        self.assertEqual(self.report(other, [relationship_identity(r) for r in other], school="other")["status"], "BLOCKED")
        self.assertEqual(self.report(self.rows + [dict(self.rows[0])])["status"], "BLOCKED")
        self.assertEqual(self.report(self.rows[1:])["status"], "BLOCKED")

    def test_primary_overlap_not_waived(self):
        # Changing the approved Henrion role to exclusive primary must block
        # the real overlap with the Forum; declaring a different population
        # cannot authorize it.
        changed = [dict(r) for r in self.rows]
        changed[1]["relationship_type"] = "PRIMARY_HOME"
        self.assertEqual(self.report(changed, [relationship_identity(r) for r in changed])["status"], "BLOCKED")
        extra = dict(self.rows[2], venue_key="unauthorized-primary", canonical_name="Other arena",
                     relationship_start="1952-1953", relationship_end="1953-1954")
        changed = self.rows + [extra]
        self.assertEqual(self.report(changed, [relationship_identity(r) for r in changed])["status"], "BLOCKED")
        occasional = dict(self.rows[0], relationship_type="PER_GAME_ACCEPTED_HOME_ASSIGNMENT")
        self.assertEqual(project_primary_rows(self.school, [occasional], strict=True,
                                              require_registered=False), [])

    def test_exact_card_candidate_runtime_desktop_mobile(self):
        import json
        import subprocess
        from card_presentation import _function
        from home_arena_presentation import verify_rendered
        # Rebase only fixture physical IDs; this is not actual registry or
        # deployment proof. Use the real candidate HTML renderer functions.
        ids = {r["venue_id"]: "VEN-%06d" % (i+1) for i, r in enumerate(self.model["rows"])}
        rows = [dict(r, venue_id=ids[r["venue_key"]]) for r in self.rows]
        report = self.report(rows, registered=True)
        self.assertEqual(report["status"], "MECHANICALLY_READY", report)
        model = {"note": "", "rows": [dict(r, venue_id=ids[r["venue_id"]]) for r in self.model["rows"]]}
        model_by_id = {r["venue_id"]: r for r in model["rows"]}
        feed = [dict(r, display_contract="PRINCIPAL_HOME_CHRONOLOGY_ACCOUNTING_V1",
                     former_names=model_by_id[r["venue_id"]]["former_names"])
                for r in report["projection"]]
        fields = ["venue_id", "canonical_name", "relationship_start", "relationship_end",
                  "display_role", "display_years", "display_start_year", "annotation_role", "display_contract"]
        koch = model["rows"][3]
        config = {"source": "accounted", "expected": [[r.get(k, "") for k in fields] for r in feed],
                  "patches": [dict(venue_id=koch["venue_id"], display_years=koch["years"],
                                   start_year=koch["start_year"], role=koch["role"],
                                   former_names=koch["former_names"])]}
        html = (Path(__file__).resolve().parents[1] / "site/index.html").read_text(encoding="utf-8")
        functions = "\n".join(_function(html, name) for name in [
            "esc", "historySeasonStart", "aggregateVenueLabel", "inferredHomeArenaEras",
            "homeRelationshipYear", "baseHomeArenaEras", "cardPresentationHomeRow",
            "guardedHomeArenaDisplayPatches", "applyHomeArenaDisplayPatches",
            "homeArenaEras", "homeArenaHistoryMarkup"])
        script = r"""
const input=JSON.parse(require("fs").readFileSync(0,"utf8"));
const key="wichita-state";
const DB={referenceSeason:"2025-2026",primaryHomeHistory:{[key]:input.feed},
 annotationHomeHistory:{},annotationHomeNotes:{},venueNamePeriods:{},
 seasons:{[key]:[]},teams:{[key]:{primary:"#000000"}},games:{}};
function cardPresentationConfig(){return {programs:{[key]:{home:input.config}}};}
""" + functions + r"""
const original=JSON.stringify(DB);
const base=baseHomeArenaEras(key);
const guarded=guardedHomeArenaDisplayPatches(key,base);
if(JSON.stringify(guarded)!==JSON.stringify(input.config.patches)) throw Error("guarded grouping rejected");
const eras=homeArenaEras(key);
process.stdout.write(JSON.stringify({home:homeArenaHistoryMarkup(key),
 homeRows:eras.map((e,i)=>cardPresentationHomeRow(e,i,eras)),
 unchanged:original===JSON.stringify(DB)}));
"""
        result = subprocess.run(["node", "-e", script], input=json.dumps({"feed": feed, "config": config}),
                                text=True, capture_output=True, check=True, timeout=30)
        rendered = json.loads(result.stdout)
        verify_rendered(model, rendered)
        self.assertNotIn("Roundhouse", rendered["home"])



class ApprovedTulaneConcurrentHomeTests(unittest.TestCase):
    """Exact checkpoint 0057 concurrent evidence and historical topology."""
    def setUp(self):
        self.school = "tulane"
        self.dome = row("1975-1976", "1980-1981", source_program_key=self.school,
            venue_key="caesars-superdome", venue_id="VEN-000034",
            canonical_name="Caesars Superdome", city="New Orleans", state="LA",
            relationship_type="SECONDARY_HOME", relationship_date_precision="SEASON",
            site_rule="SOURCE_PROGRAM_HOME", games_currently_assigned="26",
            source_basis=("https://tulanegreenwave.com/facilities/avron-b.-fogelman-arena-in-the-devlin-fieldhouse/11 | Tulane 2026 MBB Record Book, SHA256 1fb763d68a41e9fdd52f1cb8b31f2559b5606e433c1c5e57768d3a71405d80db | https://tulanegreenwave.com/facilities/avron-b.-fogelman-arena-in-the-devlin-fieldhouse/11 | https://tulanegreenwave.com/sports/2016/6/13/sports-m-footbl-archive-superdome-html | https://tulanegreenwave.com/documents/download/2011/1/3/2010-11MBBmediaguide.pdf (printed p51, visually inspected) | https://tulanegreenwave.com/news/1999/11/1/Tulane_Men_s_Basketball_History | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/tulanegreenwave.com/documents/2023/11/29/History_Final.pdf (visually inspected exact Sugar Bowl series entries)"))
        self.downtown = row("1999-2000", "2002-2003", source_program_key=self.school,
            venue_key="smoothie-king-center", venue_id="VEN-000188",
            canonical_name="Smoothie King Center", city="New Orleans", state="LA",
            relationship_type="SECONDARY_HOME", relationship_date_precision="SEASON",
            site_rule="SOURCE_PROGRAM_HOME", games_currently_assigned="17",
            source_basis=("https://tulanegreenwave.com/news/1999/10/7/1999_2000_Men_s_Basketball_Schedule_Released | https://tulanegreenwave.com/news/1999/11/16/Men_s_Basketball_Game_Notes | https://tulanegreenwave.com/news/2003/3/7/tulane_hosts_southern_miss_on_saturday_for_senior_day | https://tulanegreenwave.com/news/2003/8/25/tulane_men_s_basketball_releases_schedule | Tulane 2026 MBB Record Book, SHA256 1fb763d68a41e9fdd52f1cb8b31f2559b5606e433c1c5e57768d3a71405d80db | https://tulanegreenwave.com/facilities/avron-b.-fogelman-arena-in-the-devlin-fieldhouse/11 | https://tulanegreenwave.com/news/1999/11/16/Men_s_Basketball_Game_Notes | https://tulanegreenwave.com/news/2015/1/24/Men_s_Basketball_Drops_Heartbreak_to_Memphis"))
        self.rows = [
            row(start, end, source_program_key=self.school, venue_key="devlin-fieldhouse",
                venue_id="VEN-000695", canonical_name="Devlin Fieldhouse",
                city="New Orleans", state="LA", site_rule="SOURCE_PROGRAM_HOME",
                relationship_date_precision=precision, games_currently_assigned=count)
            for start, end, precision, count in (
                ("1933-12-15", "1984-1985", "SEASON", "562"),
                ("1989-1990", "2004-2005", "SEASON", "219"),
                ("2005-12-27", "Present", "EXACT", "322"))]
        self.rows += [self.dome, self.downtown,
            row("2005-11-22", "2005-12-19", source_program_key=self.school,
                venue_key="reed-arena", venue_id="VEN-000171", canonical_name="Reed Arena",
                city="College Station", state="TX", site_rule="Temporary institutional home",
                relationship_type="TEMPORARY_PRIMARY_HOME", relationship_date_precision="EXACT")]
        self.expected = [relationship_identity(r) for r in self.rows]

    def report(self, rows=None):
        return principal_chronology_report(self.school, self.rows if rows is None else rows,
            expected_relationships=self.expected, require_registered=True)

    def test_exact_concurrent_intervals_preserve_interruptions(self):
        before = [dict(r) for r in self.rows]
        report = self.report()
        self.assertEqual(report["status"], "MECHANICALLY_READY", report)
        self.assertEqual(report["principal_relationship_count"], 6)
        self.assertEqual([r["display_role"] for r in report["projection"]],
            ["primary", "primary", "primary", "concurrent", "concurrent", "temporary"])
        self.assertEqual([r["display_years"] for r in report["projection"]],
            ["1933–1985", "1989–2005", "2005–Present", "1975–1981", "1999–2003", "2005–2005"])
        self.assertEqual(report["unresolved_overlap_pairs"], [])
        self.assertEqual(self.rows, before)
        self.assertEqual(sum(int(r["games_currently_assigned"]) for r in self.rows), 1146)
        self.assertEqual(project_primary_rows(self.school, [self.dome, self.downtown]), [])

    def test_drift_and_unrelated_rows_fail_closed(self):
        for index in (3, 4):
            for field, value in (("source_basis", "different evidence"), ("city", "Other"),
                    ("venue_id", "VEN-000001"), ("venue_key", "other"),
                    ("source_program_key", "example"), ("relationship_start", "1970-1971"),
                    ("relationship_end", "2010-2011"), ("relationship_date_precision", "YEAR"),
                    ("relationship_type", "PER_GAME_ACCEPTED_HOME_ASSIGNMENT")):
                with self.subTest(index=index, field=field):
                    rows = [dict(r) for r in self.rows]
                    rows[index][field] = value
                    self.assertEqual(self.report(rows)["status"], "BLOCKED")
        self.assertEqual(project_primary_rows("example", [dict(self.dome,
            source_program_key="example")], strict=True), [])
        overlap = dict(self.rows[0], venue_key="other", venue_id="VEN-000001")
        report = principal_chronology_report(self.school, self.rows + [overlap],
            expected_relationships=self.expected + [relationship_identity(overlap)])
        self.assertEqual(report["status"], "BLOCKED")

    def test_exact_owner_approved_preview_is_separate_from_history(self):
        import hashlib
        import json
        from home_arena_presentation import preview_text
        model = {"note": "", "rows": [
            dict(venue_id="devlin-fieldhouse", name="Avron B. Fogelman Arena in the Devlin Fieldhouse",
                years="1933–Present", start_year=1933, current=True, role="primary",
                former_names=["Tulane Gymnasium", "Fogelman Arena"], alternate_names=["Rose Bowl Gym"]),
            dict(venue_id="caesars-superdome", name="Louisiana Superdome", years="1975–1981",
                start_year=1975, current=False, role="concurrent", former_names=[], alternate_names=[]),
            dict(venue_id="smoothie-king-center", name="New Orleans Arena", years="1999–2003",
                start_year=1999, current=False, role="concurrent", former_names=[], alternate_names=[])]}
        self.assertEqual(hashlib.sha256((json.dumps(model, ensure_ascii=False, indent=2,
            sort_keys=True) + "\n").encode()).hexdigest(),
            "5f63810d174bbf90f732be004e109165b35cd107ec44369788a1c02028fc7222")
        self.assertEqual(hashlib.sha256(preview_text(model).encode()).hexdigest(),
            "7e4359832febec361c0d39b5b3de845d9c479940de496eb48f5b1aa690bbb8b6")
        self.assertEqual(self.report()["principal_relationship_count"], 6)


from home_chronology_contract import PHYSICAL_ONLY_ASSIGNMENT, select_physical_venue_relationship
from onboarding_hardening import refresh_venue_assignment_summaries
from stage_research_portfolio import refresh_local_venue_assignment_summaries


class PhysicalOnlyVenueTests(unittest.TestCase):
    def row(self, **changes):
        row = dict(source_program_key='test-school', venue_key='test-gym', venue_id='VEN-000001', canonical_name='Test Gym', aliases='', city='Test City', state='NC', venue_type='', known_opened='', known_closed='', venue_date_precision='', relationship_type=PHYSICAL_ONLY_ASSIGNMENT, relationship_start='1948-1949', relationship_end='1948-1949', relationship_date_precision='SEASON', site_rule='UNKNOWN', source_basis='Accepted exact-game venue evidence; H/A/N not established', games_currently_assigned='1', first_assigned_game='', last_assigned_game='')
        row.update(changes)
        return row

    def choose(self, rows, site='UNKNOWN', season='1948-49', date=''):
        return select_physical_venue_relationship(rows, game_date=date, site_type=site, season_label=season)

    def test_known_building_unknown_site_single_and_repeated(self):
        unknown = self.row()
        neutral = self.row(relationship_type='PER_GAME_NEUTRAL_ASSIGNMENT', site_rule='NEUTRAL')
        self.assertIs(self.choose([unknown]), unknown)
        self.assertIs(self.choose([neutral, unknown]), unknown)
        self.assertIs(self.choose([unknown, neutral], 'NEUTRAL'), neutral)
        self.assertEqual(project_primary_rows('test-school', [unknown], strict=True), [])
        day = self.row(relationship_start='1949-02-25', relationship_end='1949-02-25', relationship_date_precision='DAY')
        self.assertIs(self.choose([day], date='1949-02-25'), day)

    def test_unknown_site_does_not_relax_identity_or_relationship_checks(self):
        unknown = self.row()
        neutral = self.row(relationship_type='PER_GAME_NEUTRAL_ASSIGNMENT', site_rule='NEUTRAL')
        earlier = dict(neutral, relationship_start='1947-1948', relationship_end='1947-1948')
        cases = [([], 'UNKNOWN', '1948-49'), ([neutral, earlier], 'UNKNOWN', '1948-49'), ([unknown], 'NEUTRAL', '1948-49'), ([unknown, neutral], 'AWAY', '1948-49'), ([unknown], 'UNKNOWN', '1949-50'), ([dict(unknown, source_basis='')], 'UNKNOWN', '1948-49'), ([dict(unknown, city='')], 'UNKNOWN', '1948-49'), ([dict(unknown, site_rule='NEUTRAL')], 'NEUTRAL', '1948-49'), ([dict(unknown, relationship_end='PRESENT')], 'UNKNOWN', '1948-49'), ([unknown, dict(unknown)], 'UNKNOWN', '1948-49'), ([unknown, dict(neutral, city='Other City')], 'UNKNOWN', '1948-49'), ([unknown, dict(neutral, relationship_type='UNSUPPORTED', site_rule='UNKNOWN')], 'UNKNOWN', '1948-49')]
        for rows, site, season in cases:
            with self.subTest(rows=rows, site=site, season=season), self.assertRaises(ValueError):
                self.choose(rows, site, season)

    def test_assignment_summaries_partition_by_site_not_just_season(self):
        unknown = self.row(games_currently_assigned='0')
        neutral = self.row(relationship_type='PER_GAME_NEUTRAL_ASSIGNMENT', site_rule='NEUTRAL', games_currently_assigned='2')
        games = [dict(source_game_id=gid, curated_venue_name='Test Gym', city='Test City', state='NC', curated_site_type=site, season_label='1948-1949', game_date='') for gid, site in [('g1', 'UNKNOWN'), ('g2', 'NEUTRAL')]]
        updated, _ = refresh_venue_assignment_summaries(games, [unknown, neutral], accepted_venue_keys_by_game={'g1':'test-gym','g2':'test-gym'})
        self.assertEqual([r['games_currently_assigned'] for r in updated], ['1','1'])
        staged = [dict(unknown), dict(neutral)]
        refresh_local_venue_assignment_summaries(staged, games)
        self.assertEqual([r['games_currently_assigned'] for r in staged], ['1','1'])


if __name__ == "__main__":
    unittest.main()
