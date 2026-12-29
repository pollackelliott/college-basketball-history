import hashlib
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"
sys.path.insert(0, str(TOOLS))

from implementation_stage1_inventory import stage_transport_input_if_needed  # noqa: E402
from onboarding_plan import WorkflowError  # noqa: E402
from stage_research_portfolio import (  # noqa: E402
    build_stage1_reconciliation_inventory,
    program_alias_inventory,
    venue_reconciliation_inventory,
)


def global_venue(
    venue_id: str,
    venue_key: str,
    name: str,
    city: str,
    state: str,
    *,
    notes: str = "",
    identity_status: str = "TEST",
):
    return {
        "venue_id": venue_id,
        "venue_key": venue_key,
        "display_name": name,
        "city": city,
        "state": state,
        "opened": "",
        "closed": "",
        "date_precision": "",
        "identity_status": identity_status,
        "source_basis": "test",
        "notes": notes,
    }


def venue_name(
    venue_id: str,
    name: str,
    name_type: str = "HISTORICAL_OR_ALIAS",
):
    normalized = "".join(ch.lower() for ch in name if ch.isalnum())
    return {
        "venue_id": venue_id,
        "venue_name": name,
        "normalized_name": normalized,
        "name_type": name_type,
        "valid_from": "",
        "valid_to": "",
        "date_precision": "",
        "source_basis": "test",
        "notes": "",
    }


def local_venue(
    key: str,
    name: str,
    *,
    aliases: str = "",
    city: str = "",
    state: str = "",
    notes: str = "",
):
    return {
        "source_program_key": "test-school",
        "venue_key": key,
        "venue_id": "",
        "canonical_name": name,
        "aliases": aliases,
        "city": city,
        "state": state,
        "venue_type": "",
        "known_opened": "",
        "known_closed": "",
        "venue_date_precision": "unknown",
        "games_currently_assigned": "1",
        "first_assigned_game": "",
        "last_assigned_game": "",
        "relationship_type": "",
        "relationship_start": "",
        "relationship_end": "",
        "relationship_date_precision": "",
        "site_rule": "",
        "source_basis": "test",
        "notes": notes,
    }


class Stage1VenueInventoryTests(unittest.TestCase):
    def test_safe_reuse_reports_geography_normalization_without_mutation(self):
        local = local_venue(
            "hp-field-house",
            "HP Field House",
            city="Lake Buena Vista",
            state="FL",
            notes=(
                "Research physical identity: DEFINITE_RESEARCH_BASE_REUSE; "
                "historical/local label maps to research-base key=hp-field-house; "
                "research-base venue_id=VEN-000084."
            ),
        )
        global_row = global_venue(
            "VEN-000084",
            "hp-field-house",
            "HP Field House",
            "Orlando",
            "FL",
        )
        report = venue_reconciliation_inventory(
            [local],
            [global_row],
            [venue_name("VEN-000084", "HP Field House", "PROJECT_DISPLAY")],
        )

        self.assertEqual(report["blocker_count"], 0)
        row = report["rows"][0]
        self.assertEqual(row["classification"], "SAFE_REPRESENTATION_REUSE")
        self.assertEqual(row["resolution"], "REUSE_RESEARCH_BASE_IDENTITY")
        self.assertEqual(row["target_venue_id"], "VEN-000084")
        self.assertIn("CANONICAL_GEOGRAPHY_NORMALIZATION", row["issues"])
        self.assertEqual(local["city"], "Lake Buena Vista")


    def test_foreign_country_and_subdivision_exact_venue_reuse_is_safe(self):
        local = local_venue(
            "puerto-vallarta-international-convention-center",
            "Puerto Vallarta International Convention Center",
            city="Puerto Vallarta",
            state="Jalisco",
        )
        global_row = global_venue(
            "VEN-000358",
            "puerto-vallarta-international-convention-center",
            "Puerto Vallarta International Convention Center",
            "Puerto Vallarta",
            "MX",
        )
        report = venue_reconciliation_inventory([local], [global_row], [])
        self.assertEqual(report["blocker_count"], 0)
        row = report["rows"][0]
        self.assertEqual(row["classification"], "SAFE_REPRESENTATION_REUSE")
        self.assertEqual(row["resolution"], "REUSE_EXACT_KEY")
        self.assertEqual(row["target_venue_id"], "VEN-000358")
        self.assertIn("CANONICAL_GEOGRAPHY_NORMALIZATION", row["issues"])
        self.assertEqual(local["state"], "Jalisco")

    def test_foreign_country_subdivision_requires_exact_key_and_city(self):
        valid = local_venue(
            "puerto-vallarta-international-convention-center",
            "Puerto Vallarta International Convention Center",
            city="Puerto Vallarta",
            state="Jalisco",
        )
        global_row = global_venue(
            "VEN-000358",
            "puerto-vallarta-international-convention-center",
            "Puerto Vallarta International Convention Center",
            "Puerto Vallarta",
            "MX",
        )
        cases = (
            {**valid, "city": "Guadalajara"},
            {**valid, "venue_key": "different-puerto-vallarta-building"},
            {**valid, "state": "Oaxaca"},
        )
        for local in cases:
            with self.subTest(local=local["venue_key"], state=local["state"], city=local["city"]):
                report = venue_reconciliation_inventory([local], [global_row], [])
                self.assertNotEqual(report["rows"][0]["classification"], "SAFE_REPRESENTATION_REUSE")

    def test_research_deferred_exact_key_is_one_shared_maintenance_blocker(self):
        local = local_venue(
            "the-pit",
            "The Pit",
            aliases="Bob King Court",
            city="Albuquerque",
            state="NM",
            notes=(
                "Research-base registry contains multiple University Arena/The Pit "
                "physical IDs for the same Albuquerque building; Research resolves "
                "one physical building and defers authoritative ID reconciliation "
                "to Implementation."
            ),
        )
        report = venue_reconciliation_inventory(
            [local],
            [
                global_venue(
                    "VEN-000208",
                    "the-pit",
                    "The Pit",
                    "Albuquerque",
                    "NM",
                )
            ],
            [venue_name("VEN-000208", "The Pit", "PROJECT_DISPLAY")],
        )

        self.assertEqual(report["blocker_count"], 1)
        row = report["blockers"][0]
        self.assertEqual(row["classification"], "SHARED_GLOBAL_MAINTENANCE")
        self.assertIn(
            "RESEARCH_SETTLED_GLOBAL_RECONCILIATION_PENDING",
            row["issues"],
        )

    def test_registration_only_pending_phrasings_are_safe_new_identities(self):
        note_variants = (
            "Research-resolved historical identity; global venue registration "
            "pending current-main rebase.",
            "Research-resolved historical identity; global registration "
            "pending current-main rebase.",
            "Accepted historical identity; global registration "
            "pending current-main rebase.",
        )
        for notes in note_variants:
            with self.subTest(notes=notes):
                local = local_venue(
                    "legacy-pending-venue",
                    "Legacy Pending Venue",
                    city="Pittsburgh",
                    state="PA",
                    notes=notes,
                )
                report = venue_reconciliation_inventory([local], [], [])

                self.assertEqual(report["blocker_count"], 0)
                row = report["rows"][0]
                self.assertEqual(row["classification"], "NEW_GLOBAL_IDENTITY")
                self.assertEqual(row["resolution"], "NEW_GLOBAL_IDENTITY")
                self.assertIn(
                    "SETTLED_PENDING_REGISTRATION_READY_FOR_PHASE0",
                    row["issues"],
                )
                self.assertEqual(local["venue_id"], "")

    def test_documented_physical_only_registration_preserves_unknown_site(self):
        # The exposed topology includes both a repeated venue key with earlier
        # classified assignments and a single physical-only venue key.
        def physical(key, name, city, game_id, season, date):
            row = local_venue(
                key, name, city=city, state="NC",
                notes=(f"Accepted exact physical venue for {game_id}; H/A/N remains UNKNOWN. "
                       "Physical-only assignment, not classified relationship. "
                       "Global venue registration pending current-main rebase."),
            )
            row.update(
                relationship_type="PER_GAME_PHYSICAL_VENUE_ASSIGNMENT",
                relationship_start=season, relationship_end=season,
                relationship_date_precision="SEASON", site_rule="UNKNOWN",
                first_assigned_game=date, last_assigned_game=date,
                source_basis=f"Accepted archival evidence ledger.json#{game_id}.",
            )
            return row

        repeated = physical("historic-gym", "Historic Gym", "Elkin",
                            "TEST-1948-49-019", "1948-1949", "1949-02-25")
        neutral = dict(repeated, relationship_type="PER_GAME_NEUTRAL_ASSIGNMENT",
                       site_rule="NEUTRAL", notes="Exact accepted neutral assignment.",
                       first_assigned_game="1949-02-24", last_assigned_game="1949-02-24")
        single = physical("other-gym", "Other Gym", "Gastonia",
                          "TEST-1961-62-027", "1961-1962", "1962-03-02")
        original = [dict(row) for row in (neutral, repeated, single)]
        report = venue_reconciliation_inventory([neutral, repeated, single], [], [])
        self.assertEqual(report["blocker_count"], 0)
        self.assertEqual(report["classification_counts"], {"NEW_GLOBAL_IDENTITY": 3})
        self.assertEqual([neutral, repeated, single], original)
        for row in report["rows"][1:]:
            self.assertIn("SETTLED_PENDING_REGISTRATION_READY_FOR_PHASE0", row["issues"])

        for changes in (
            {"site_rule": "HOME"},
            {"source_basis": "Unbound evidence"},
            {"source_basis": "ledger.json#TEST-1961-62-027-other"},
            {"games_currently_assigned": "0"},
            {"last_assigned_game": "1962-03-03"},
            {"first_assigned_game": "1963-03-02", "last_assigned_game": "1963-03-02"},
            {"relationship_end": "1962-1963"},
            {"notes": single["notes"] + " Reuse decision remains."},
            {"notes": "Global venue registration pending current-main rebase."},
        ):
            with self.subTest(changes=changes):
                invalid = dict(single, **changes)
                blocked = venue_reconciliation_inventory([invalid], [], [])
                self.assertEqual(blocked["blocker_count"], 1)
                self.assertEqual(blocked["blockers"][0]["classification"],
                                 "SHARED_GLOBAL_MAINTENANCE")

        registered = global_venue("VEN-000101", "other-gym", "Other Gym", "Gastonia", "NC")
        reused = venue_reconciliation_inventory([single], [registered], [])
        self.assertEqual(reused["blocker_count"], 0)
        self.assertEqual(reused["rows"][0]["classification"], "SAFE_REPRESENTATION_REUSE")
        conflict = global_venue("VEN-000102", "different-gym", "Different Gym", "Gastonia", "NC")
        blocked = venue_reconciliation_inventory(
            [dict(single, aliases="Different Gym")], [registered, conflict],
            [venue_name("VEN-000102", "Different Gym")],
        )
        self.assertEqual(blocked["blocker_count"], 1)
        self.assertIn("CONFLICTING_REGISTERED_NAME_IDENTITIES", blocked["blockers"][0]["issues"])

    def test_marquette_settled_registration_handoff_spelling_is_safe(self):
        cases = (
            (
                "al-mcguire-center",
                "Al McGuire Center",
                "Milwaukee",
                "WI",
                "Historical identity resolved. No matching physical venue row exists "
                "in protected-main registry; global registration pending current-main rebase.",
            ),
            (
                "resch-center",
                "Resch Center",
                "Green Bay",
                "WI",
                "Historical identity resolved from target source; no matching protected-main "
                "venue row. Global registration: PENDING_CURRENT_MAIN_REBASE.",
            ),
        )
        for key, name, city, state, notes in cases:
            with self.subTest(venue_key=key):
                report = venue_reconciliation_inventory(
                    [local_venue(key, name, city=city, state=state, notes=notes)],
                    [],
                    [],
                )
                self.assertEqual(report["blocker_count"], 0)
                self.assertEqual(
                    report["rows"][0]["classification"], "NEW_GLOBAL_IDENTITY"
                )
                self.assertIn(
                    "SETTLED_PENDING_REGISTRATION_READY_FOR_PHASE0",
                    report["rows"][0]["issues"],
                )

    def test_settled_wording_never_waives_unresolved_reuse(self):
        report = venue_reconciliation_inventory(
            [local_venue(
                "disputed-venue",
                "Disputed Venue",
                city="Omaha",
                state="NE",
                notes=(
                    "Historical identity resolved; global registration pending "
                    "current-main rebase. Research did not establish one authoritative "
                    "shared venue identity; reuse decision remains."
                ),
            )],
            [],
            [],
        )
        self.assertEqual(report["blocker_count"], 1)
        self.assertEqual(
            report["blockers"][0]["classification"],
            "SHARED_GLOBAL_MAINTENANCE",
        )

    def test_accepted_registration_handoff_preserves_conflict_checks(self):
        notes = "Accepted historical identity; global registration pending current-main rebase."
        first = local_venue("event-center", "Event Center", city="Frisco", state="TX", notes=notes)
        second = local_venue("regional-center", "Regional Center", aliases="Special Events Center",
                             city="Murray", state="KY", notes=notes)
        for row in (first, second):
            row["relationship_type"] = "GAME_SITE"
        report = venue_reconciliation_inventory([first, second], [], [])
        self.assertEqual(report["blocker_count"], 0)
        self.assertEqual(report["classification_counts"], {"NEW_GLOBAL_IDENTITY": 2})
        self.assertEqual([first["venue_id"], second["venue_id"]], ["", ""])
        unresolved = dict(second, notes=notes + " Multiple physical identities; reuse decision remains.")
        report = venue_reconciliation_inventory([first, unresolved], [], [])
        self.assertEqual(report["blocker_count"], 1)
        self.assertEqual(report["blockers"][0]["classification"], "SHARED_GLOBAL_MAINTENANCE")
        conflicting = dict(first, aliases="Other Arena")
        registry = [global_venue("VEN-000101", "event-center", "Event Center", "Frisco", "TX"),
                    global_venue("VEN-000102", "other-arena", "Other Arena", "Frisco", "TX")]
        report = venue_reconciliation_inventory([conflicting], registry, [
            venue_name("VEN-000101", "Event Center", "PROJECT_DISPLAY"),
            venue_name("VEN-000102", "Other Arena", "PROJECT_DISPLAY"),
        ])
        self.assertEqual(report["blocker_count"], 1)
        self.assertIn("CONFLICTING_REGISTERED_NAME_IDENTITIES", report["blockers"][0]["issues"])

    def test_unresolved_history_note_does_not_waive_global_registration_review(self):
        local = local_venue(
            "unconfirmed-gym",
            "Unconfirmed Gym",
            city="Omaha",
            state="NE",
            notes="Global registration: PENDING_CURRENT_MAIN_REBASE.",
        )
        report = venue_reconciliation_inventory([local], [], [])
        self.assertEqual(report["blocker_count"], 1)
        self.assertEqual(
            report["blockers"][0]["classification"],
            "SHARED_GLOBAL_MAINTENANCE",
        )

    def test_registration_only_pending_exact_key_reuses_current_global_id(self):
        local = local_venue(
            "raider-arena",
            "Raider Arena",
            city="Niceville",
            state="FL",
            notes=(
                "Historical physical identity: RESOLVED. "
                "Global registration: PENDING_CURRENT_MAIN_REBASE."
            ),
        )
        global_row = global_venue(
            "VEN-000271", "raider-arena", "Raider Arena", "Niceville", "FL",
        )
        report = venue_reconciliation_inventory(
            [local],
            [global_row],
            [venue_name("VEN-000271", "Raider Arena", "PROJECT_DISPLAY")],
        )
        self.assertEqual(report["blocker_count"], 0)
        row = report["rows"][0]
        self.assertEqual(row["classification"], "SAFE_REPRESENTATION_REUSE")
        self.assertEqual(row["target_venue_id"], "VEN-000271")
        self.assertEqual(row["resolution"], "REUSE_EXACT_KEY")
        self.assertIn(
            "SETTLED_PENDING_REGISTRATION_RESOLVED_BY_EXACT_REUSE",
            row["issues"],
        )

    def test_pending_registration_with_conflicting_current_alias_still_blocks(self):
        local = local_venue(
            "venue-one",
            "Venue One",
            aliases="Venue Two",
            city="Omaha",
            state="NE",
            notes=(
                "Historical identity: RESOLVED. "
                "Global registration: PENDING_CURRENT_MAIN_REBASE."
            ),
        )
        globals_ = [
            global_venue("VEN-000101", "venue-one", "Venue One", "Omaha", "NE"),
            global_venue("VEN-000102", "venue-two", "Venue Two", "Omaha", "NE"),
        ]
        report = venue_reconciliation_inventory(
            [local],
            globals_,
            [
                venue_name("VEN-000101", "Venue One", "PROJECT_DISPLAY"),
                venue_name("VEN-000102", "Venue Two", "PROJECT_DISPLAY"),
            ],
        )
        self.assertEqual(report["blocker_count"], 1)
        self.assertEqual(
            report["blockers"][0]["classification"],
            "SHARED_GLOBAL_MAINTENANCE",
        )
        self.assertIn(
            "CONFLICTING_REGISTERED_NAME_IDENTITIES",
            report["blockers"][0]["issues"],
        )

    def test_reconciled_survivor_note_closes_research_deferred_exact_key(self):
        local = local_venue(
            "the-pit",
            "The Pit",
            aliases="Bob King Court",
            city="Albuquerque",
            state="NM",
            notes=(
                "Research resolves one physical building and defers authoritative "
                "ID reconciliation to Implementation."
            ),
        )
        survivor = global_venue(
            "VEN-000208",
            "the-pit",
            "The Pit",
            "Albuquerque",
            "NM",
            notes=(
                "VEN-000427 retired during shared-reference reconciliation after "
                "determining University Arena (The Pit) and The Pit are the same venue."
            ),
        )
        report = venue_reconciliation_inventory(
            [local],
            [survivor],
            [venue_name("VEN-000208", "The Pit", "PROJECT_DISPLAY")],
        )

        self.assertEqual(report["blocker_count"], 0)
        self.assertEqual(
            report["rows"][0]["classification"],
            "SAFE_REPRESENTATION_REUSE",
        )

    def test_registered_shared_reference_note_closes_research_deferred_exact_key(self):
        local = local_venue(
            "curb-event-center",
            "Curb Event Center",
            city="Nashville",
            state="TN",
            notes=(
                "Historical identity: RESOLVED. "
                "Global registration: PENDING_CURRENT_MAIN_REBASE."
            ),
        )
        registered = global_venue(
            "VEN-000688",
            "curb-event-center",
            "Curb Event Center",
            "Nashville",
            "TN",
            notes=(
                "Registered during shared-reference reconciliation for a serialized "
                "Implementation Stage 1 maintenance batch."
            ),
        )
        report = venue_reconciliation_inventory(
            [local],
            [registered],
            [venue_name("VEN-000688", "Curb Event Center", "PROJECT_DISPLAY")],
        )

        self.assertEqual(report["blocker_count"], 0)
        self.assertEqual(
            report["rows"][0]["classification"],
            "SAFE_REPRESENTATION_REUSE",
        )
        self.assertEqual(
            report["rows"][0]["resolution"],
            "REUSE_EXACT_KEY",
        )

    def test_conflicting_registered_name_identity_is_collected_not_raised(self):
        local = local_venue(
            "rocket-arena",
            "Rocket Arena",
            aliases="Rocket Mortgage FieldHouse",
            city="Cleveland",
            state="OH",
            notes=(
                "Research resolves the building as one physical identity and defers "
                "authoritative ID reconciliation to Implementation."
            ),
        )
        globals_ = [
            global_venue(
                "VEN-000179",
                "rocket-arena",
                "Rocket Arena",
                "Cleveland",
                "OH",
            ),
            global_venue(
                "VEN-000420",
                "rocket-mortgage-fieldhouse",
                "Rocket Mortgage FieldHouse",
                "Cleveland",
                "OH",
            ),
        ]
        names = [
            venue_name("VEN-000179", "Rocket Arena", "PROJECT_DISPLAY"),
            venue_name(
                "VEN-000420",
                "Rocket Mortgage FieldHouse",
                "PROJECT_DISPLAY",
            ),
        ]

        report = venue_reconciliation_inventory([local], globals_, names)

        self.assertEqual(report["blocker_count"], 1)
        self.assertEqual(
            report["blockers"][0]["classification"],
            "SHARED_GLOBAL_MAINTENANCE",
        )
        self.assertEqual(
            report["blockers"][0]["candidate_venue_ids"],
            ["VEN-000179", "VEN-000420"],
        )

    def test_resolved_history_without_registered_current_name_is_maintenance(self):
        local = local_venue(
            "birmingham-city-auditorium-birmingham",
            "Municipal Auditorium (Birmingham)",
            aliases="Municipal Auditorium",
            city="Birmingham",
            state="AL",
            notes=(
                "Historical physical identity: RESOLVED. Research-base exact/unique "
                "alias reconciliation did not establish one authoritative shared venue "
                "identity. Global registration/current-main reuse decision remains for "
                "serialized Implementation."
            ),
        )
        global_row = global_venue(
            "VEN-000515",
            "birmingham-city-auditorium",
            "Birmingham City Auditorium",
            "Birmingham",
            "AL",
        )

        report = venue_reconciliation_inventory(
            [local],
            [global_row],
            [venue_name("VEN-000515", "Birmingham City Auditorium", "PROJECT_DISPLAY")],
        )

        self.assertEqual(report["blocker_count"], 1)
        row = report["blockers"][0]
        self.assertEqual(row["classification"], "SHARED_GLOBAL_MAINTENANCE")
        self.assertEqual(row["candidate_venue_ids"], [])
        self.assertIn(
            "RESEARCH_SETTLED_GLOBAL_RECONCILIATION_PENDING",
            row["issues"],
        )

    def test_registered_alias_closes_resolved_history_name_gap(self):
        local = local_venue(
            "birmingham-city-auditorium-birmingham",
            "Municipal Auditorium (Birmingham)",
            aliases="Municipal Auditorium",
            city="Birmingham",
            state="AL",
            notes=(
                "Historical physical identity: RESOLVED. Global registration/current-main "
                "reuse decision remains for serialized Implementation."
            ),
        )
        global_row = global_venue(
            "VEN-000515",
            "birmingham-city-auditorium",
            "Birmingham City Auditorium",
            "Birmingham",
            "AL",
        )
        names = [
            venue_name("VEN-000515", "Birmingham City Auditorium", "PROJECT_DISPLAY"),
            venue_name(
                "VEN-000515",
                "Municipal Auditorium (Birmingham)",
                "HISTORICAL_OR_ALIAS",
            ),
            venue_name(
                "VEN-000515",
                "Municipal Auditorium",
                "HISTORICAL_OR_ALIAS",
            ),
        ]

        report = venue_reconciliation_inventory([local], [global_row], names)

        self.assertEqual(report["blocker_count"], 0)
        row = report["rows"][0]
        self.assertEqual(row["classification"], "SAFE_REPRESENTATION_REUSE")
        self.assertEqual(row["resolution"], "REUSE_REGISTERED_ALIAS")
        self.assertEqual(row["target_venue_id"], "VEN-000515")

    def test_inventory_collects_multiple_blockers_in_one_pass(self):
        deferred = local_venue(
            "the-pit",
            "The Pit",
            city="Albuquerque",
            state="NM",
            notes=(
                "Research resolves one physical building and defers authoritative "
                "ID reconciliation to Implementation."
            ),
        )
        ambiguous = local_venue(
            "local-arena",
            "Shared Arena",
            city="Test City",
            state="TX",
        )
        globals_ = [
            global_venue(
                "VEN-000208",
                "the-pit",
                "The Pit",
                "Albuquerque",
                "NM",
            ),
            global_venue(
                "VEN-000300",
                "shared-arena-a",
                "Shared Arena",
                "Test City",
                "TX",
            ),
            global_venue(
                "VEN-000301",
                "shared-arena-b",
                "Shared Arena",
                "Test City",
                "TX",
            ),
        ]
        names = [
            venue_name("VEN-000208", "The Pit", "PROJECT_DISPLAY"),
            venue_name("VEN-000300", "Shared Arena", "PROJECT_DISPLAY"),
            venue_name("VEN-000301", "Shared Arena", "PROJECT_DISPLAY"),
        ]

        report = venue_reconciliation_inventory(
            [deferred, ambiguous],
            globals_,
            names,
        )

        self.assertEqual(report["blocker_count"], 2)
        self.assertEqual(
            report["classification_counts"]["SHARED_GLOBAL_MAINTENANCE"],
            1,
        )
        self.assertEqual(
            report["classification_counts"]["STOP_AMBIGUOUS"],
            1,
        )


    def test_exact_key_researched_split_ignores_generic_name_overlap(self):
        local = local_venue(
            "arena-1968",
            "Shared Arena IV",
            aliases="Shared Arena",
            city="New York",
            state="NY",
        )
        globals_ = [
            global_venue(
                "VEN-000100",
                "arena-1925",
                "Shared Arena",
                "New York",
                "NY",
                identity_status="RESEARCHED_SPLIT",
            ),
            global_venue(
                "VEN-000101",
                "arena-1968",
                "Shared Arena",
                "New York",
                "NY",
                identity_status="RESEARCHED_SPLIT",
            ),
        ]
        names = [
            venue_name("VEN-000100", "Shared Arena", "PROJECT_DISPLAY"),
            venue_name("VEN-000101", "Shared Arena", "PROJECT_DISPLAY"),
            venue_name("VEN-000101", "Shared Arena IV", "HISTORICAL_OR_ALIAS"),
        ]

        report = venue_reconciliation_inventory([local], globals_, names)

        self.assertEqual(report["blocker_count"], 0)
        row = report["rows"][0]
        self.assertEqual(row["classification"], "SAFE_REPRESENTATION_REUSE")
        self.assertEqual(row["target_venue_id"], "VEN-000101")
        self.assertIn("INTENTIONAL_RESEARCHED_SPLIT_NAME_OVERLAP", row["issues"])

    def test_exact_key_non_split_duplicate_name_remains_blocked(self):
        local = local_venue(
            "memorial-coliseum-kentucky",
            "Memorial Coliseum",
            city="Lexington",
            state="KY",
        )
        globals_ = [
            global_venue(
                "VEN-000129",
                "memorial-coliseum-kentucky",
                "Memorial Coliseum",
                "Lexington",
                "KY",
            ),
            global_venue(
                "VEN-000407",
                "memorial-coliseum-lexington",
                "Memorial Coliseum (Lexington)",
                "Lexington",
                "KY",
            ),
        ]
        names = [
            venue_name("VEN-000129", "Memorial Coliseum", "PROJECT_DISPLAY"),
            venue_name("VEN-000407", "Memorial Coliseum (Lexington)", "PROJECT_DISPLAY"),
            venue_name("VEN-000407", "Memorial Coliseum", "HISTORICAL_OR_ALIAS"),
        ]

        report = venue_reconciliation_inventory([local], globals_, names)

        self.assertEqual(report["blocker_count"], 1)
        self.assertEqual(
            report["blockers"][0]["issues"],
            ["CONFLICTING_REGISTERED_NAME_IDENTITIES"],
        )

    def test_us_virgin_islands_jurisdiction_normalizes_to_vi(self):
        local = local_venue(
            "sports-and-fitness-center",
            "Sports and Fitness Center",
            city="St. Thomas",
            state="U.S. Virgin Islands",
        )
        global_row = global_venue(
            "VEN-000191",
            "sports-and-fitness-center",
            "Sports and Fitness Center",
            "St. Thomas",
            "VI",
        )
        report = venue_reconciliation_inventory(
            [local],
            [global_row],
            [venue_name("VEN-000191", "Sports and Fitness Center", "PROJECT_DISPLAY")],
        )

        self.assertEqual(report["blocker_count"], 0)
        row = report["rows"][0]
        self.assertEqual(row["classification"], "SAFE_REPRESENTATION_REUSE")
        self.assertEqual(row["target_venue_id"], "VEN-000191")
        self.assertIn("CANONICAL_GEOGRAPHY_NORMALIZATION", row["issues"])


class Stage1ProgramInventoryTests(unittest.TestCase):
    def test_program_alias_inventory_collects_ambiguous_verified_alias(self):
        programs = [
            {"program_key": "a"},
            {"program_key": "b"},
        ]
        aliases = [
            {
                "program_key": "a",
                "alias_name": "Old College",
                "verification_status": "VERIFIED",
                "effective_start_season": "",
                "effective_end_season": "",
            },
            {
                "program_key": "b",
                "alias_name": "Old College",
                "verification_status": "VERIFIED",
                "effective_start_season": "",
                "effective_end_season": "",
            },
        ]
        opponents = [
            {
                "source_opponent_label": "Old College",
                "canonical_opponent_key": "old-college",
                "canonical_opponent_name": "Old College",
                "first_season": "1950-1951",
                "last_season": "1950-1951",
            }
        ]

        report = program_alias_inventory(programs, aliases, opponents)

        self.assertEqual(report["blocker_count"], 1)
        self.assertEqual(
            report["rows"][0]["classification"],
            "STOP_AMBIGUOUS",
        )
        self.assertEqual(
            report["rows"][0]["candidate_program_keys"],
            ["a", "b"],
        )

    def test_full_inventory_status_prefers_maintenance_over_ambiguity(self):
        local = local_venue(
            "the-pit",
            "The Pit",
            city="Albuquerque",
            state="NM",
            notes=(
                "Research resolves one physical building and defers authoritative "
                "ID reconciliation to Implementation."
            ),
        )
        report = build_stage1_reconciliation_inventory(
            "test-school",
            [local],
            [
                global_venue(
                    "VEN-000208",
                    "the-pit",
                    "The Pit",
                    "Albuquerque",
                    "NM",
                )
            ],
            [venue_name("VEN-000208", "The Pit", "PROJECT_DISPLAY")],
            [{"program_key": "a"}],
            [],
            [],
        )

        self.assertEqual(report["status"], "MAINTENANCE_REQUIRED")
        self.assertEqual(report["maintenance_required_count"], 1)


class Stage1TransportInputTests(unittest.TestCase):
    def _git_repo(self, root: Path) -> Path:
        repo = root / "repo"
        repo.mkdir()
        subprocess.run(
            ["git", "init", str(repo)],
            check=True,
            capture_output=True,
            text=True,
        )
        return repo

    def test_root_browser_upload_moves_to_temp_before_cleanliness_checks(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            repo = self._git_repo(root)
            package = repo / "school-research-frozen-package.zip"
            package.write_bytes(b"research package")
            digest = hashlib.sha256(package.read_bytes()).hexdigest()

            staged, staged_from = stage_transport_input_if_needed(
                package,
                repo,
                "test-school",
                digest,
                temp_root=root / "tmp",
            )

            self.assertEqual(staged_from, package.resolve())
            self.assertFalse(package.exists())
            self.assertTrue(staged.exists())
            self.assertEqual(
                hashlib.sha256(staged.read_bytes()).hexdigest(),
                digest,
            )
            self.assertIn("cbh-implementation-inputs", staged.parts)

    def test_tracked_root_zip_is_never_relocated(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            repo = self._git_repo(root)
            package = repo / "tracked.zip"
            package.write_bytes(b"tracked package")
            subprocess.run(
                ["git", "-C", str(repo), "add", package.name],
                check=True,
                capture_output=True,
                text=True,
            )
            digest = hashlib.sha256(package.read_bytes()).hexdigest()

            with self.assertRaisesRegex(
                WorkflowError,
                "tracked repository content",
            ):
                stage_transport_input_if_needed(
                    package,
                    repo,
                    "test-school",
                    digest,
                    temp_root=root / "tmp",
                )

            self.assertTrue(package.exists())

    def test_external_package_path_is_left_unchanged(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            repo = self._git_repo(root)
            package = root / "external.zip"
            package.write_bytes(b"external package")
            digest = hashlib.sha256(package.read_bytes()).hexdigest()

            staged, staged_from = stage_transport_input_if_needed(
                package,
                repo,
                "test-school",
                digest,
                temp_root=root / "tmp",
            )

            self.assertEqual(staged, package.resolve())
            self.assertIsNone(staged_from)
            self.assertTrue(package.exists())


if __name__ == "__main__":
    unittest.main()
