"""Explicit accounted-publication projection; legacy defaults stay unchanged."""
import csv
import json
import shutil
import subprocess
import copy
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from home_chronology_accounting import KIND
from home_chronology_contract import relationship_identity
from primary_home_history import build_payload, verify_accounted_team_projection


class PublicationProjectionTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.school = "sample"
        self.base = "a" * 40
        self.rows = [self.row("arena-a", "VEN-000001", "1950", "1960"),
                     self.row("arena-b", "VEN-000002", "1960", "1970"),
                     self.row("arena-a", "VEN-000001", "1970", "1980"),
                     self.row("arena-c", "VEN-000003", "1980", "1981", role="TEMPORARY_PRIMARY_HOME"),
                     self.row("arena-a", "VEN-000001", "1981", "Present"),
                     self.row("arena-d", "VEN-000004", "1995", "1995", role="OCCASIONAL_HOME")]
        self.registry = [{"venue_key": f"arena-{key}", "venue_id": f"VEN-{i:06d}"}
                         for i, key in enumerate("abcd", 1)]
        self.accounting = {"kind": KIND, "school_key": self.school, "research_base_sha": self.base,
                           "scope_basis": "institutional history", "source_classes_examined": ["facility archives"],
                           "principal_relationships": [{"identity": list(relationship_identity(r)), "evidence_basis": "accepted institutional records"}
                                                       for r in self.rows[:-1]], "residuals": []}

    def row(self, key, venue_id, start, end, *, role="PRIMARY_HOME"):
        return {"source_program_key": self.school, "venue_key": key, "venue_id": venue_id,
                "canonical_name": key.title(), "aliases": "", "relationship_type": role,
                "relationship_start": start, "relationship_end": end, "relationship_date_precision": "YEAR",
                "first_assigned_game": "", "last_assigned_game": "", "games_currently_assigned": "0",
                "source_basis": "facility archive", "site_rule": "institutional relationship"}

    def write(self, relative, rows, fields):
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)

    def materialize(self):
        self.write(f"schools/{self.school}/venues.csv", self.rows, list(self.row("a", "b", "1950", "1960")))
        self.write("data/reference/venues.csv", self.registry, ["venue_key", "venue_id"])

    def project(self):
        self.materialize()
        return build_payload(self.root, [self.school], authenticated_accounting={self.school: {
            "research_base_sha": self.base, "resolved_accounting": self.accounting}})

    def test_returning_tenures_temporary_and_zero_game_facility(self):
        payload = self.project()
        rows = payload["teams"][self.school]
        self.assertEqual([r["display_years"] for r in rows], ["1950–1960", "1960–1970", "1970–1980", "1980–1981", "1981–Present"])
        self.assertEqual([r["venue_id"] for r in rows], ["VEN-000001", "VEN-000002", "VEN-000001", "VEN-000003", "VEN-000001"])
        self.assertEqual(rows[3]["annotation_role"], "temporary")
        self.assertTrue(all(r["display_contract"] == KIND for r in rows))
        self.assertEqual(verify_accounted_team_projection(payload, self.school, rows)["principal_relationship_count"], 5)

    def test_legacy_projection_is_not_automatically_activated(self):
        self.materialize()
        payload = build_payload(self.root, [self.school])
        rows = payload["teams"][self.school]
        self.assertEqual(len(rows), 4)
        self.assertTrue(all("display_contract" not in row for row in rows))
        self.assertEqual(payload, build_payload(self.root, [self.school], authenticated_accounting={}))

    def test_declared_relationship_missing_is_blocked(self):
        self.rows.pop(0)
        with self.assertRaisesRegex(ValueError, "population differs"):
            self.project()

    def test_no_key_guessing_or_missing_registry_entry(self):
        self.rows[0]["venue_key"] = "provisional-a"
        with self.assertRaisesRegex(ValueError, "population differs"):
            self.project()
        self.rows[0]["venue_key"] = "arena-a"
        self.registry.pop(0)
        with self.assertRaisesRegex(ValueError, "exact registered physical identity"):
            self.project()

    def test_duplicate_registry_identity_is_blocked(self):
        self.registry.append(dict(self.registry[0], venue_key="other-key"))
        with self.assertRaisesRegex(ValueError, "exact registered physical identity"):
            self.project()

    def test_accounted_empty_never_omits_team(self):
        self.rows = self.rows[-1:]
        self.accounting["principal_relationships"] = []
        self.accounting["residuals"] = [{"period": "institutional history", "issue": "Principal chronology not established",
                                         "disposition": "NONBLOCKING_RESEARCHED", "evidence_basis": "accepted bounded research"}]
        payload = self.project()
        self.assertEqual(payload["teams"][self.school], [])
        self.assertEqual(verify_accounted_team_projection(payload, self.school, [])["status"], "PASS")
        with self.assertRaisesRegex(ValueError, "differs"):
            verify_accounted_team_projection({"schema_version": 1, "teams": {}}, self.school, [])

    def test_public_feed_verifier_rejects_altered_tenure_or_overlay(self):
        payload = self.project()
        expected = copy.deepcopy(payload["teams"][self.school])
        payload["teams"][self.school][0]["display_years"] = "1900–1960"
        with self.assertRaisesRegex(ValueError, "differs"):
            verify_accounted_team_projection(payload, self.school, expected)
        payload["teams"][self.school] = expected
        payload["annotation_overrides"] = {self.school: [{"venue_id": "VEN-000001", "display_years": "1900–Present"}]}
        with self.assertRaisesRegex(ValueError, "differs"):
            verify_accounted_team_projection(payload, self.school, expected)

    def test_uncertain_bound_is_not_inferred_from_assigned_game(self):
        self.rows = [self.row("arena-a", "VEN-000001", "UNKNOWN", "1960")]
        self.rows[0]["first_assigned_game"] = "1958-02-01"
        self.accounting["principal_relationships"] = [{"identity": list(relationship_identity(self.rows[0])), "evidence_basis": "accepted archive"}]
        self.accounting["residuals"] = [{"period": "before 1960", "issue": "unknown start", "disposition": "NONBLOCKING_RESEARCHED", "evidence_basis": "accepted archive"}]
        self.assertEqual(self.project()["teams"][self.school][0]["display_years"], "Unknown–1960")

    def test_existing_exact_owner_display_rule_cannot_be_overwritten(self):
        from unittest.mock import patch
        with patch("primary_home_history.PRIMARY_HOME_DISPLAY_OVERRIDES", {self.school: ()}):
            with self.assertRaisesRegex(ValueError, "owner-presentation compatibility proof"):
                self.project()

    def test_compatible_owner_names_and_distinct_returning_tenures(self):
        from unittest.mock import patch
        self.materialize()
        specification = {self.school: (
            ("VEN-000001", "Accepted Arena", "1950–1960; 1970–1980; 1981–Present", "Former Hall"),
        )}
        with patch("primary_home_history.PRIMARY_HOME_DISPLAY_OVERRIDES", specification):
            rows = self.project()["teams"][self.school]
        returns = [row for row in rows if row["venue_id"] == "VEN-000001"]
        self.assertEqual(len(returns), 3)
        self.assertTrue(all(row["canonical_name"] == "Accepted Arena" and
                            row["former_names"] == ["Former Hall"] for row in returns))
        with patch("primary_home_history.PRIMARY_HOME_DISPLAY_OVERRIDES",
                   {self.school: (("VEN-000001", "Accepted Arena", "1950–Present", ""),)}):
            with self.assertRaisesRegex(ValueError, "owner-presentation compatibility proof"):
                self.project()

    def test_order_and_supported_former_names(self):
        self.rows.reverse()
        self.materialize()
        authority = {self.school: {"research_base_sha": self.base, "resolved_accounting": self.accounting}}
        payload = build_payload(self.root, [self.school], authenticated_accounting=authority,
            naming_periods={"VEN-000001": [
                {"venue_name": "Old Hall", "valid_from": "1950-01-01", "valid_to": "1970-12-31"},
                {"venue_name": "Arena-A", "valid_from": "1971-01-01", "valid_to": "1999-12-31"},
                {"venue_name": "Later Name", "valid_from": "2000-01-01", "valid_to": ""},
            ]})
        rows = payload["teams"][self.school]
        self.assertEqual([row["display_years"] for row in rows],
                         ["1950–1960", "1960–1970", "1970–1980", "1980–1981", "1981–Present"])
        self.assertEqual(rows[0]["former_names"], ["Old Hall"])

    def test_unpublished_or_missing_accounted_ledger_is_rejected(self):
        authority = {self.school: {"research_base_sha": self.base, "resolved_accounting": self.accounting}}
        with self.assertRaisesRegex(ValueError, "unpublished school"):
            build_payload(self.root, [], authenticated_accounting=authority)
        with self.assertRaisesRegex(ValueError, "ledger absent"):
            build_payload(self.root, [self.school], authenticated_accounting=authority)

    def test_air_force_accepted_legacy_chronology_and_card(self):
        self.school = "air-force"
        self.rows = [
            dict(self.row("cadet-gymnasium-air-force", "VEN-001194", "1958-59", "1967-68"),
                 canonical_name="Cadet Gymnasium"),
            dict(self.row("clune-arena", "VEN-000497", "1968-11-30", "2025-26"),
                 canonical_name="Clune Arena", aliases="Cadet Field House"),
            self.row("alternate", "VEN-999999", "2005", "2005", role="OCCASIONAL_HOME"),
        ]
        self.materialize()
        payload = build_payload(self.root, ["air-force"])
        rows = payload["teams"]["air-force"]
        self.assertEqual(
            [(row["venue_id"], row["canonical_name"], row["display_years"], row["former_names"])
             for row in rows],
            [("VEN-001194", "Cadet Gymnasium", "1958–1968", []),
             ("VEN-000497", "Clune Arena", "1968–Present", ["Cadet Field House"])],
        )
        self.assertNotIn("air-force", payload.get("annotation_notes", {}))
        self.assertNotIn("air-force", payload.get("annotation_overrides", {}))
        if shutil.which("node"):
            site = (Path(__file__).resolve().parents[1] / "site/index.html").read_text(encoding="utf-8")
            helper = "function baseHomeArenaEras(key) {" + site.split(
                "function baseHomeArenaEras(key) {", 1)[1].split("\nfunction teamHistoryCardsMarkup(key) {", 1)[0]
            script = "const DB = " + json.dumps({
                "primaryHomeHistory": payload["teams"], "seasons": {}, "venueNamePeriods": {},
                "teams": {"air-force": {"primary": "#000"}},
            }) + ";\n" + """
function inferredHomeArenaEras(key) { throw Error("unexpected inferred chronology"); }
function historySeasonStart(label) { return null; }
function esc(value) { return value; }
""" + helper + '\nprocess.stdout.write(homeArenaHistoryMarkup("air-force"));'
            markup = subprocess.check_output(["node", "-e", script], text=True)
            for label in ("Cadet Gymnasium", "1958–1968", "Clune Arena", "1968–Present",
                          "Formerly Cadet Field House"):
                self.assertEqual(markup.count(label), 2)
            self.assertNotIn("1968–2026", markup)
            self.assertNotIn("home-arena-note", markup)
            self.assertNotIn("Alternate", markup)


@unittest.skipUnless(shutil.which("node"), "Node.js required for browser helper tests")
class BrowserProjectionTests(unittest.TestCase):
    def test_actual_browser_helper_preserves_explicit_chronology_and_legacy_semantics(self):
        site = (Path(__file__).resolve().parents[1] / "site/index.html").read_text(encoding="utf-8")
        helper = "function baseHomeArenaEras(key) {" + site.split(
            "function baseHomeArenaEras(key) {", 1)[1].split("\nfunction homeArenaEras(key) {", 1)[0]
        script = r"""
const DB = {primaryHomeHistory: {}, seasons: {}, venueNamePeriods: {
  "VEN-1": [{venue_name:"Gym"},{venue_name:"First Hall"},{venue_name:"Second Hall"},{venue_name:"Third Hall"}]
}};
function inferredHomeArenaEras(key) { return [{name:"INFERRED"}]; }
function historySeasonStart(label) { return null; }
function homeRelationshipYear(value) { return value ? Number(value.slice(0,4)) : null; }
const contract = "PRINCIPAL_HOME_CHRONOLOGY_ACCOUNTING_V1";
const row = {display_contract:contract, venue_id:"VEN-1", canonical_name:"Gym", display_role:"primary",
  relationship_start:"UNKNOWN", relationship_end:"1960", first_assigned_game:"1958-01-01",
  display_years:"Unknown–1960", display_start_year:0};
DB.primaryHomeHistory.empty=[];
DB.primaryHomeHistory.revised=[row,
  {...row, venue_id:"VEN-2", canonical_name:"Temporary", display_role:"temporary", annotation_role:"temporary",
    display_years:"1960–1962", display_start_year:1960},
  {...row, display_years:"1962–Present", display_start_year:1962}];
DB.primaryHomeHistory.curated=[{venue_id:"VEN-1",canonical_name:"Gym",display_years:"1950–1960",display_start_year:1950,former_names:["Owner name"]}];
DB.primaryHomeHistory.legacyExplicit=[{venue_id:"VEN-1",canonical_name:"Gym",display_years:"1950–1960",display_start_year:1950}];
DB.primaryHomeHistory.legacyInferred=[{venue_id:"VEN-1",canonical_name:"Gym",first_assigned_game:"1958-01-01",relationship_end:"1960"}];
""" + helper + r"""
const result = {empty:baseHomeArenaEras("empty"), missing:baseHomeArenaEras("missing"),
  revised:baseHomeArenaEras("revised"), curated:baseHomeArenaEras("curated"),
  legacyExplicit:baseHomeArenaEras("legacyExplicit"),legacyInferred:baseHomeArenaEras("legacyInferred")};
DB.primaryHomeHistory.malformed=[{...row,display_years:""}];
try { baseHomeArenaEras("malformed"); result.malformedRejected=false; } catch(e) { result.malformedRejected=true; }
process.stdout.write(JSON.stringify(result));
"""
        result = json.loads(subprocess.check_output(["node", "-e", script], text=True))
        self.assertEqual(result["empty"], [])
        self.assertEqual(result["missing"], [{"name": "INFERRED"}])
        revised = result["revised"]
        self.assertEqual([r["displayYears"] for r in revised], ["Unknown–1960", "1960–1962", "1962–Present"])
        self.assertEqual([r["venueId"] for r in revised], ["VEN-1", "VEN-2", "VEN-1"])
        self.assertEqual(revised[0]["formerNames"], ["First Hall", "Second Hall"])
        self.assertEqual(revised[1]["annotationRole"], "temporary")
        self.assertTrue(revised[2]["ongoing"])
        self.assertEqual(result["curated"][0]["formerNames"], ["Owner name"])
        self.assertEqual(result["legacyExplicit"][0]["formerNames"], [])
        self.assertEqual(result["legacyInferred"][0]["start"], 1958)
        self.assertTrue(result["malformedRejected"])


if __name__ == "__main__":
    unittest.main()
