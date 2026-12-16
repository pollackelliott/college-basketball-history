"""Adverse and acceptance regression for expansion venue identity guard."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"tools"))

from all_history_expansion_venue_guard import census, require_clean, ExpansionVenueConflict


class ExpansionVenueGuardTest(unittest.TestCase):
    def setUp(self):
        self.registered=[
            {"venue_id":"VEN-000934","venue_key":"retriever-activities-center",
             "display_name":"Retriever Activities Center (RAC) Arena",
             "city":"Catonsville","state":"MD"},
            {"venue_id":"VEN-000933","venue_key":"towson-center",
             "display_name":"Towson Center","city":"Towson","state":"MD"}]
        self.aliases=[
            {"venue_id":"VEN-000934","venue_name":"UMBC Fieldhouse",
             "normalized_name":"umbcfieldhouse","name_type":"HISTORICAL_OR_ALIAS"},
            {"venue_id":"VEN-000933","venue_name":"Towson Center",
             "normalized_name":"towsoncenter","name_type":"PROJECT_DISPLAY"}]
        self.umbc={"venue_key":"umbc-fieldhouse","canonical_name":"UMBC Fieldhouse",
                   "aliases":"","city":"Baltimore","state":"MD"}
        self.towson={"venue_key":"towson-center","canonical_name":"Towson Center",
                     "aliases":"","city":"Towson","state":"MD"}
        self.umbc_reconciliation={
            "umbc-fieldhouse":{
                "action":"REUSE_CURRENT_IDENTITY",
                "local_venue_key":"umbc-fieldhouse",
                "local_venue_row_index":"",
                "expected_local_name":"UMBC Fieldhouse",
                "expected_local_city":"Baltimore",
                "expected_local_state":"MD",
                "resolution_basis":"Control Center accepted same physical venue.",
                "global_venue_id":"VEN-000934",
                "global_venue_key":"retriever-activities-center",
                "expected_global_city":"Catonsville",
                "expected_global_state":"MD",
                "allow_locality_variant":True,
                "locality_variant_basis":"UMBC campus is in Catonsville with Baltimore mailing locality.",
                "preserve_local_representation":False,
            }
        }

    def test_umbc_case_blocks_without_choosing_same_or_different_physical_identity(self):
        outcome=census([self.umbc],self.registered,self.aliases)
        self.assertEqual(outcome["status"],"BLOCKED_VENUE_IDENTITY_RECONCILIATION")
        self.assertEqual(outcome["blocker_count"],1)
        row=outcome["blockers"][0]
        self.assertEqual(row["class"],"VENUE_POTENTIAL_EXISTING_PHYSICAL_IDENTITY")
        self.assertEqual(row["global_venue_id"],"VEN-000934")
        self.assertEqual((row["local_city"],row["registered_city"]),
                         ("Baltimore","Catonsville"))
        self.assertIn("HISTORICAL_OR_ALIAS",row["registered_alias_types"])
        self.assertFalse(row["locality_agrees"])
        with self.assertRaisesRegex(ExpansionVenueConflict,"umbc-fieldhouse"):
            require_clean(outcome)

    def test_explicit_umbc_reuse_clears_only_exact_authenticated_collision(self):
        outcome=census(
            [self.umbc],self.registered,self.aliases,self.umbc_reconciliation
        )
        self.assertEqual(outcome["status"],"PASS")
        self.assertEqual(outcome["blocker_count"],0)
        self.assertEqual(outcome["rows"][0]["explicit_reuse_id"],"VEN-000934")
        self.assertEqual(require_clean(outcome)["new_support_count"],1)

    def test_stale_explicit_id_or_key_does_not_suppress_collision(self):
        for field,value in (
            ("global_venue_id","VEN-000933"),
            ("global_venue_key","wrong-key"),
        ):
            mapping={k:dict(v) for k,v in self.umbc_reconciliation.items()}
            mapping["umbc-fieldhouse"][field]=value
            with self.subTest(field=field):
                outcome=census([self.umbc],self.registered,self.aliases,mapping)
                self.assertEqual(outcome["blocker_count"],1)
                self.assertEqual(
                    outcome["blockers"][0]["class"],
                    "VENUE_POTENTIAL_EXISTING_PHYSICAL_IDENTITY",
                )

    def test_explicit_reuse_does_not_clear_unrelated_alias_collision(self):
        aliases=self.aliases+[{
            "venue_id":"VEN-000933","venue_name":"UMBC Fieldhouse",
            "normalized_name":"umbcfieldhouse","name_type":"HISTORICAL_OR_ALIAS",
        }]
        outcome=census(
            [self.umbc],self.registered,aliases,self.umbc_reconciliation
        )
        blockers=[
            row for row in outcome["blockers"]
            if row.get("class")=="VENUE_POTENTIAL_EXISTING_PHYSICAL_IDENTITY"
        ]
        self.assertEqual(len(blockers),1)
        self.assertEqual(blockers[0]["global_venue_id"],"VEN-000933")

    def test_registered_exact_key_and_locality_is_usable(self):
        outcome=census([self.towson],self.registered,self.aliases)
        self.assertEqual(outcome["status"],"PASS")
        self.assertEqual(require_clean(outcome)["rows"][0]["existing_key_reuse_id"],
                         "VEN-000933")

    def test_exact_frozen_id_key_locality_beats_unrelated_generic_name_alias(self):
        registered=self.registered+[
            {"venue_id":"VEN-000143","venue_key":"municipal-auditorium-kc",
             "display_name":"Municipal Auditorium","city":"Kansas City","state":"MO"},
            {"venue_id":"VEN-000274","venue_key":"atlanta-municipal-auditorium",
             "display_name":"Atlanta Municipal Auditorium","city":"Atlanta","state":"GA"},
        ]
        aliases=self.aliases+[
            {"venue_id":"VEN-000143","venue_name":"Municipal Auditorium",
             "normalized_name":"municipalauditorium","name_type":"PROJECT_DISPLAY"},
            {"venue_id":"VEN-000274","venue_name":"Municipal Auditorium",
             "normalized_name":"municipalauditorium","name_type":"HISTORICAL_OR_ALIAS"},
        ]
        venue={"venue_key":"municipal-auditorium-kc","venue_id":"VEN-000143",
               "canonical_name":"Municipal Auditorium","aliases":"",
               "city":"Kansas City","state":"MO"}
        outcome=census([venue],registered,aliases)
        self.assertEqual(outcome["status"],"PASS")
        self.assertEqual(outcome["blocker_count"],0)
        self.assertEqual(
            outcome["rows"][0]["existing_key_reuse_id"],"VEN-000143"
        )

    def test_exact_key_without_frozen_id_still_blocks_unrelated_generic_name_alias(self):
        registered=self.registered+[
            {"venue_id":"VEN-000143","venue_key":"municipal-auditorium-kc",
             "display_name":"Municipal Auditorium","city":"Kansas City","state":"MO"},
            {"venue_id":"VEN-000274","venue_key":"atlanta-municipal-auditorium",
             "display_name":"Atlanta Municipal Auditorium","city":"Atlanta","state":"GA"},
        ]
        aliases=self.aliases+[
            {"venue_id":"VEN-000143","venue_name":"Municipal Auditorium",
             "normalized_name":"municipalauditorium","name_type":"PROJECT_DISPLAY"},
            {"venue_id":"VEN-000274","venue_name":"Municipal Auditorium",
             "normalized_name":"municipalauditorium","name_type":"HISTORICAL_OR_ALIAS"},
        ]
        venue={"venue_key":"municipal-auditorium-kc","venue_id":"",
               "canonical_name":"Municipal Auditorium","aliases":"",
               "city":"Kansas City","state":"MO"}
        outcome=census([venue],registered,aliases)
        self.assertEqual(outcome["status"],"BLOCKED_VENUE_IDENTITY_RECONCILIATION")
        self.assertEqual(outcome["blocker_count"],1)
        self.assertEqual(outcome["blockers"][0]["global_venue_id"],"VEN-000274")

    def test_documented_exact_key_after_shared_consolidation_ignores_distant_homonyms(self):
        # Boise State's frozen supplemental support has no numeric ID. After
        # the authorized Tacoma duplicate merge, its exact key and locality
        # resolve to one survivor; unrelated Illinois/WV names remain global.
        registered = [
            {"venue_id": "VEN-001161", "venue_key": "memorial-fieldhouse-puget-sound",
             "display_name": "Memorial Fieldhouse", "city": "Tacoma", "state": "WA"},
            {"venue_id": "VEN-000597", "venue_key": "robertson-memorial-fieldhouse",
             "display_name": "Robertson Memorial Fieldhouse", "city": "Peoria", "state": "IL"},
            {"venue_id": "VEN-001107", "venue_key": "memorial-field-house-huntington",
             "display_name": "Memorial Field House", "city": "Huntington", "state": "WV"},
        ]
        names = [
            {"venue_id": "VEN-001161", "venue_name": "U.P.S. Fieldhouse",
             "name_type": "HISTORICAL_OR_ALIAS"},
            {"venue_id": "VEN-000597", "venue_name": "Memorial Field House",
             "name_type": "HISTORICAL_OR_ALIAS"},
        ]
        local = {"venue_key": "memorial-fieldhouse-puget-sound", "venue_id": "",
                 "canonical_name": "Memorial Fieldhouse",
                 "aliases": "UPS Fieldhouse;U.P.S. Fieldhouse;Memorial Fieldhouse - Pamplin Sports Center",
                 "city": "Tacoma", "state": "WA",
                 "source_basis": "Original 1970 regional program and university facility history",
                 "site_rule": "Accepted exact March 7 postseason game site"}
        outcome = census([local], registered, names)
        self.assertEqual(outcome["status"], "PASS", outcome["blockers"])
        self.assertEqual(outcome["rows"][0]["existing_key_reuse_id"], "VEN-001161")
        self.assertEqual(outcome["rows"][0]["disjoint_alias_global_ids"],
                         ["VEN-000597", "VEN-001107"])
        for change in ({"source_basis": ""}, {"site_rule": ""}, {"city": ""},
                       {"venue_id": "VEN-999999"},
                       {"canonical_name": "Different Building",
                        "aliases": "Memorial Fieldhouse;UPS Fieldhouse"}):
            with self.subTest(change=change):
                self.assertGreater(census([dict(local, **change)], registered, names)["blocker_count"], 0)
        for locality in ({"city": "Tacoma", "state": "WA"},
                         {"city": "Seattle", "state": "WA"},
                         {"city": "", "state": "IL"}, {"state": ""}):
            with self.subTest(locality=locality):
                competing = [dict(v) for v in registered]
                competing[1].update(locality)
                self.assertGreater(census([local], competing, names)["blocker_count"], 0)

    def test_known_new_distinct_local_venue_can_register(self):
        outcome=census([dict(self.umbc,venue_key="new-unique-gym",
                              canonical_name="Unique Town Gym")],
                       self.registered,self.aliases)
        self.assertEqual(outcome["status"],"PASS")
        self.assertEqual(outcome["blocker_count"],0)

    def test_same_locality_alias_under_other_key_does_not_silently_reuse(self):
        venue=dict(self.umbc,city="Catonsville")
        outcome=census([venue],self.registered,self.aliases)
        self.assertEqual(outcome["blocker_count"],1)
        self.assertTrue(outcome["blockers"][0]["locality_agrees"])

    def test_alias_in_secondary_local_names_triggers_conflict(self):
        venue=dict(self.umbc,canonical_name="Alternative Gym",aliases="UMBC Fieldhouse;Short Name")
        self.assertEqual(census([venue],self.registered,self.aliases)["blocker_count"],1)


    def test_remote_name_aliases_do_not_create_cross_city_physical_identity(self):
        # Reproduces all three UC Davis Phase 0 topology classes without
        # embedding any UC Davis school-specific exception in the guard.
        registered = [
            {"venue_id": "VEN-100001", "venue_key": "la-pe",
             "display_name": "Physical Education Building",
             "city": "Los Angeles", "state": "CA"},
            {"venue_id": "VEN-100002", "venue_key": "va-pe",
             "display_name": "Physical Education Building",
             "city": "Fairfax", "state": "VA"},
            {"venue_id": "VEN-100003", "venue_key": "indiana-fieldhouse",
             "display_name": "University Fieldhouse",
             "city": "South Bend", "state": "IN"},
            {"venue_id": "VEN-100004", "venue_key": "illinois-memorial",
             "display_name": "Robertson Memorial Fieldhouse",
             "city": "Peoria", "state": "IL"},
            {"venue_id": "VEN-100005", "venue_key": "wv-memorial",
             "display_name": "Memorial Field House",
             "city": "Huntington", "state": "WV"},
        ]
        names = [
            {"venue_id": "VEN-100003", "venue_name": "Fieldhouse",
             "normalized_name": "fieldhouse", "name_type": "HISTORICAL_OR_ALIAS"},
            {"venue_id": "VEN-100004", "venue_name": "Memorial Field House",
             "normalized_name": "memorialfieldhouse",
             "name_type": "HISTORICAL_OR_ALIAS"},
        ]
        source = {
            "source_basis": "https://example.edu/official-historical-gymnasium",
            "site_rule": "Independently researched exact-game site relationship",
        }
        local = [
            dict(source, venue_key="historic-local-gym", venue_id="",
                 canonical_name="Hickey Gymnasium",
                 aliases="Physical Education Building",
                 city="Davis", state="CA"),
            dict(source, venue_key="opponent-arena", venue_id="",
                 canonical_name="Ed & Bertha Fitzpatrick Arena",
                 aliases="Fieldhouse",
                 city="Turlock", state="CA"),
            dict(source, venue_key="puget-sound-memorial", venue_id="",
                 canonical_name="Memorial Fieldhouse",
                 aliases="", city="Tacoma", state="WA"),
        ]
        report = census(local, registered, names)
        self.assertEqual(report["blocker_count"], 0, report["blockers"])
        self.assertEqual(report["status"], "PASS")
        self.assertEqual([r["disjoint_alias_global_ids"] for r in report["rows"]], [
            ["VEN-100001", "VEN-100002"],
            ["VEN-100003"],
            ["VEN-100004", "VEN-100005"],
        ])
        self.assertTrue(all(r["registration_safe"] for r in report["rows"]))

        # A genuine same-city potential identity remains a blocker.
        colocated = [dict(v) for v in registered]
        colocated[0]["city"] = "Davis"
        self.assertEqual(census([local[0]], colocated, names)["blocker_count"], 1)

        # Incomplete or unsupported locality cannot be used as evidence
        # that two physical sites are different.
        for change in (
            {"city": ""},
            {"source_basis": ""},
            {"site_rule": ""},
            {"canonical_name": "Physical Education Building"},
        ):
            altered = dict(local[0], **change)
            with self.subTest(change=change):
                self.assertGreater(
                    census([altered], registered, names)["blocker_count"], 0
                )

        # A same-jurisdiction historical alias (rather than the other venue's
        # generic display name) may still refer to one site across nearby towns.
        global_alias = names + [{
            "venue_id": "VEN-100001", "venue_name": "Campus Gym",
            "normalized_name": "campusgym", "name_type": "HISTORICAL_OR_ALIAS",
        }]
        renamed = dict(local[0], aliases="Campus Gym")
        self.assertGreater(census([renamed], registered, global_alias)["blocker_count"], 0)

    def test_cross_city_historical_alias_still_blocks_without_bound_authority(self):
        local = {"venue_key": "historic-local-gym", "venue_id": "",
                 "canonical_name": "Old Town Gym", "aliases": "Campus Gym",
                 "city": "Baltimore", "state": "MD",
                 "source_basis": "Institutional local history",
                 "site_rule": "Accepted HOME games only"}
        aliases = self.aliases + [{
            "venue_id": "VEN-000934", "venue_name": "Campus Gym",
            "normalized_name": "campusgym", "name_type": "HISTORICAL_OR_ALIAS",
        }]
        self.assertEqual(census([local], self.registered, aliases)["blocker_count"], 1)

    def test_duplicate_new_key_blocks(self):
        venue=dict(self.umbc,venue_key="new-town-gym",canonical_name="Unique Town Gym")
        outcome=census([venue,dict(venue,city="Other")],self.registered,self.aliases)
        self.assertIn("VENUE_NEW_SUPPORT_DUPLICATE_KEY",
                      {x["class"] for x in outcome["blockers"]})

    def test_exact_key_locality_conflict_blocks(self):
        venue=dict(self.towson,city="Baltimore")
        outcome=census([venue],self.registered,self.aliases)
        self.assertIn("VENUE_EXACT_KEY_LOCALITY_CONFLICT",
                      {x["class"] for x in outcome["blockers"]})

    def test_duplicate_global_ids_block(self):
        venue=dict(self.umbc,venue_key="unknown",canonical_name="Unique Town Gym")
        outcome=census([venue],self.registered,self.aliases)
        self.assertEqual(outcome["status"],"PASS")
        r=census([self.umbc,self.towson],self.registered,self.aliases)
        self.assertEqual(r["blocker_count"],1)
        self.assertEqual(r["new_support_count"],2)
