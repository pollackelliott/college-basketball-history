"""Exact immutable SDSU baseline + sealed expansion renderer regression."""
import copy
import os
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from card_presentation import direct_asset, git, render_card_state, split_config
from remote_implementation_presentation_refresh import presentation_refresh_tree_plan, verify_presentation_successor

BASE = "d5dc032ad8033290068bab350b3e4f97c492b942"
SEALED = "a626b17c0448894ca764517a9a30b35d9557e0a0"
SCHOOL = "san-diego-state"
SUPPLEMENTAL = [
    ["VEN-001211", "Aztec Gym", "1933–1961", 1933, False],
    ["VEN-000995", "Peterson Gym", "1961–1970", 1961, False],
]
INHERITED = [
    ["VEN-000995", "Peterson Gym", "1970–1971", 1970, False],
    ["VEN-000182", "San Diego Sports Arena", "1971–1973", 1971, False],
    ["VEN-000995", "Peterson Gym", "1973–1977", 1973, False],
    ["VEN-000182", "San Diego Sports Arena", "1977–1992", 1977, False],
    ["VEN-000995", "Peterson Gym", "1992–1995", 1992, False],
    ["VEN-000182", "San Diego Sports Arena", "1995–1997", 1995, False],
    ["VEN-000226", "Viejas Arena", "1997–Present", 1997, True],
]
PATCHES = [
    {"venue_id":"VEN-001211", "display_years":"1933–1961", "start_year":1933, "role":"primary"},
    {"venue_id":"VEN-000995", "display_years":"1961–1971; 1973–1977; 1992–1995", "start_year":1961, "role":"primary"},
    {"venue_id":"VEN-000182", "display_years":"1971–1973; 1977–1992; 1995–1997", "start_year":1971, "role":"primary"},
    {"venue_id":"VEN-000226", "display_years":"1997–Present", "start_year":1997, "role":"primary", "former_names":["Cox Arena"]},
]
SPEC = {"owner_instruction":"Owner-approved four-entry chronology, checkpoint 0957, Control Center authorization",
        "preview_request_id":"san-diego-state-expansion-release-preview-0001",
        "pr_number":797,"preview_deployment_id":8474542072,
        "entry":{"home":{"source":"rendered", "expected":SUPPLEMENTAL+INHERITED,
                         "patches":PATCHES, "inherited_projection":{"baseline_sha":BASE,
                         "rows":INHERITED, "supplemental_rows":SUPPLEMENTAL}}}}

class InheritedExpansionCardTest(unittest.TestCase):
    def test_exact_sdsu_guarded_successor(self):
        if git(ROOT, "rev-parse", "--is-shallow-repository").strip() == b"true":
            self.skipTest("immutable Git fixture requires full history")
        raw = git(ROOT, "show", SEALED+":site/index.html")
        candidate, proof = direct_asset(ROOT, SEALED, BASE, SCHOOL, SPEC)
        self.assertEqual(proof["games"], 2799)
        self.assertEqual(proof["inherited_projection"]["baseline_games"], 1711)
        self.assertEqual(proof["inherited_projection"]["inherited_rows"], 7)
        self.assertEqual(proof["changed_cards"], ["home"])
        self.assertEqual(proof["data_mutation"], "NONE")
        self.assertEqual(len(proof["final_home_rows"]), 4)
        self.assertEqual(proof["final_home_rows"][-1][-1], True)
        state = render_card_state(ROOT, SEALED, SCHOOL, candidate, SPEC["entry"])
        self.assertIn("Formerly Cox Arena", state["home"])
        self.assertEqual(state["home"].count("conference-era-mobile-name"), 4)
        self.assertEqual(state["home"].count("conference-era-mobile current"), 1)
        before = split_config(raw)[2]["programs"]
        after = split_config(candidate)[2]["programs"]
        self.assertEqual({k:v for k,v in after.items() if k!=SCHOOL}, before)
        for key in ("cincinnati", "northwestern", "rice"):
            old = render_card_state(ROOT, SEALED, key, raw, {})
            new = render_card_state(ROOT, SEALED, key, candidate, {})
            self.assertEqual((old["home"], old["conference"]), (new["home"], new["conference"]))
        oid = subprocess.check_output(["git", "-C", str(ROOT), "hash-object", "--stdin"],input=candidate).decode().strip()
        tree = git(ROOT, "rev-parse", SEALED+"^{tree}").decode().strip()
        plan = presentation_refresh_tree_plan(ROOT, sealed_commit_sha=SEALED,
            repair_main_sha=BASE, expected_sealed_tree_sha=tree, expected_asset_blob_sha=oid,
            direct_card=SPEC, school_key=SCHOOL)
        self.assertEqual(plan["allowed_changed_paths"], ["site/index.html"])
        env = {"GIT_AUTHOR_NAME":"Candidate", "GIT_AUTHOR_EMAIL":"candidate@example.invalid",
               "GIT_COMMITTER_NAME":"Candidate", "GIT_COMMITTER_EMAIL":"candidate@example.invalid"}
        child = subprocess.check_output(["git","-C",str(ROOT),"commit-tree",plan["candidate_tree_sha"],"-p",SEALED,"-m","unreferenced rehearsal"],
                       env={**os.environ,**env}).decode().strip()
        self.assertEqual(verify_presentation_successor(ROOT, sealed_commit_sha=SEALED,
            successor_sha=child,repair_main_sha=BASE,expected_sealed_tree_sha=tree,
            expected_asset_blob_sha=oid,direct_card=SPEC,school_key=SCHOOL)["fresh_tree_equivalence"],"PASS")
        print("SDSU_INHERITED_CARD_EXACT_TREE=PASS; 1711 inherited, 2799 sealed, four entries; blob="+oid)
        for field in ("rows","supplemental_rows"):
            bad=copy.deepcopy(SPEC)
            bad["entry"]["home"]["inherited_projection"][field][0][2]="1900–1901"
            with self.assertRaisesRegex(ValueError,"renderer mismatch"):
                direct_asset(ROOT,SEALED,BASE,SCHOOL,bad)

GONZAGA_BASE = "48b09fb01543638f66e898663d2b114b140a4d6b"
GONZAGA_SEALED = "16d13f886843e72c771e884a572be368c1276248"
GONZAGA_SUPPLEMENTAL = [
    ["VEN-001215", "Administration Building Gymnasium", "1907–1954", 1907, False],
    ["VEN-000640", "Spokane Coliseum", "1954–1965", 1954, False],
]
GONZAGA_INHERITED = [
    ["VEN-000640", "Spokane Coliseum", "1958–1965", 1958, False],
    ["VEN-000982", "Charlotte Y. Martin Centre", "1965–2004", 1965, False],
    ["VEN-000983", "McCarthey Athletic Center", "2004–Present", 2004, True],
]
GONZAGA_FINAL = GONZAGA_SUPPLEMENTAL + GONZAGA_INHERITED[1:]
GONZAGA_SPEC = {
    "owner_instruction": "Control Center and owner approved complete four-arena chronology, sequence 1001.",
    "preview_request_id": "gonzaga-expansion-release-preview-0001",
    "pr_number": 820, "preview_deployment_id": 8515317063,
    "entry": {"home": {"source": "rendered",
        "expected": sorted(GONZAGA_SUPPLEMENTAL + GONZAGA_INHERITED, key=lambda row: row[3]),
        "patches": [{"venue_id": row[0], "display_years": row[2],
                     "start_year": row[3], "role": "primary"} for row in GONZAGA_FINAL],
        "inherited_projection": {"baseline_sha": GONZAGA_BASE,
            "rows": GONZAGA_INHERITED, "supplemental_rows": GONZAGA_SUPPLEMENTAL}}}
}


class GonzagaInheritedOverlapTest(unittest.TestCase):
    def test_boundary_rejects_conflicts_and_unproved_extensions(self):
        from inherited_card_projection import validate_scope_boundary
        validate_scope_boundary(GONZAGA_INHERITED, GONZAGA_SUPPLEMENTAL, 1958)
        for field, value in ((0, "VEN-000999"), (1, "Different arena"),
                             (2, "1954–1966"), (2, "1954–1960"),
                             (2, "1954–1956; 1957–1965"), (4, True)):
            bad = copy.deepcopy(GONZAGA_SUPPLEMENTAL)
            bad[1][field] = value
            with self.subTest(field=field, value=value), self.assertRaises(ValueError):
                validate_scope_boundary(GONZAGA_INHERITED, bad, 1958)
        conflicting = copy.deepcopy(GONZAGA_INHERITED)
        conflicting.insert(1, ["VEN-000999", "Other", "1960–1962", 1960, False])
        with self.assertRaises(ValueError):
            validate_scope_boundary(conflicting, GONZAGA_SUPPLEMENTAL, 1958)

    def test_exact_gonzaga_complete_card_and_sealed_tree(self):
        import csv
        import io
        if git(ROOT, "rev-parse", "--is-shallow-repository").strip() == b"true":
            self.skipTest("immutable Git fixture requires full history")
        raw = git(ROOT, "show", GONZAGA_SEALED + ":site/index.html")
        candidate, proof = direct_asset(ROOT, GONZAGA_SEALED, GONZAGA_BASE, "gonzaga", GONZAGA_SPEC)
        self.assertEqual(proof["games"], 2622)
        self.assertEqual(proof["inherited_projection"]["baseline_games"], 2053)
        self.assertEqual(proof["final_home_rows"], GONZAGA_FINAL)
        self.assertEqual(proof["data_mutation"], "NONE")
        self.assertEqual(proof["changed_cards"], ["home"])
        # Independently bind the owner-requested complete chronology to the
        # actual sealed school package, not just the generated feed.
        venue_rows = list(csv.DictReader(io.StringIO(git(ROOT, "show",
            GONZAGA_SEALED + ":schools/gonzaga/venues.csv").decode())))
        expected_tenures = {
            "VEN-001215": ("1907", "1954"),
            "VEN-000640": ("1954-1955", "1964-1965"),
            "VEN-000982": ("1965-1966", "2003-2004"),
            "VEN-000983": ("2004-2005", ""),
        }
        for row in GONZAGA_FINAL:
            matches = [v for v in venue_rows if v["venue_id"] == row[0]
                       and (v["relationship_start"], v["relationship_end"]) == expected_tenures[row[0]]]
            self.assertEqual(len(matches), 1)
            self.assertEqual(matches[0]["canonical_name"], row[1])
        state = render_card_state(ROOT, GONZAGA_SEALED, "gonzaga", candidate, GONZAGA_SPEC["entry"])
        self.assertEqual(state["home"].count("conference-era-mobile-name"), 4)
        self.assertEqual(state["home"].count("conference-era-mobile current"), 1)
        for row in GONZAGA_FINAL:
            self.assertIn(row[1], state["home"])
            self.assertIn(row[2], state["home"])
        self.assertEqual(state["homeRows"], GONZAGA_FINAL)
        self.assertTrue(state["unchanged"])
        before = split_config(raw)[2]["programs"]
        after = split_config(candidate)[2]["programs"]
        self.assertEqual({k:v for k,v in after.items() if k!="gonzaga"}, before)
        for key in ("san-diego-state", "rice"):
            old = render_card_state(ROOT, GONZAGA_SEALED, key, raw, {})
            new = render_card_state(ROOT, GONZAGA_SEALED, key, candidate, {})
            self.assertEqual((old["home"], old["conference"]), (new["home"], new["conference"]))
        for field in ("rows", "supplemental_rows"):
            bad = copy.deepcopy(GONZAGA_SPEC)
            bad["entry"]["home"]["inherited_projection"][field].pop()
            with self.assertRaisesRegex(ValueError, "renderer mismatch"):
                direct_asset(ROOT, GONZAGA_SEALED, GONZAGA_BASE, "gonzaga", bad)
        bad = copy.deepcopy(GONZAGA_SPEC)
        bad["entry"]["home"]["patches"].pop()
        with self.assertRaisesRegex(ValueError, "every displayed identity"):
            direct_asset(ROOT, GONZAGA_SEALED, GONZAGA_BASE, "gonzaga", bad)
        oid = subprocess.check_output(["git", "-C", str(ROOT), "hash-object", "--stdin"],
                                      input=candidate).decode().strip()
        tree = git(ROOT, "rev-parse", GONZAGA_SEALED + "^{tree}").decode().strip()
        plan = presentation_refresh_tree_plan(ROOT, sealed_commit_sha=GONZAGA_SEALED,
            repair_main_sha=GONZAGA_BASE, expected_sealed_tree_sha=tree, expected_asset_blob_sha=oid,
            direct_card=GONZAGA_SPEC, school_key="gonzaga")
        self.assertEqual(plan["allowed_changed_paths"], ["site/index.html"])
        env = {"GIT_AUTHOR_NAME":"Candidate", "GIT_AUTHOR_EMAIL":"candidate@example.invalid",
               "GIT_COMMITTER_NAME":"Candidate", "GIT_COMMITTER_EMAIL":"candidate@example.invalid"}
        child = subprocess.check_output(["git","-C",str(ROOT),"commit-tree",
            plan["candidate_tree_sha"],"-p",GONZAGA_SEALED,"-m","unreferenced rehearsal"],
            env={**os.environ,**env}).decode().strip()
        self.assertEqual(verify_presentation_successor(ROOT, sealed_commit_sha=GONZAGA_SEALED,
            successor_sha=child, repair_main_sha=GONZAGA_BASE, expected_sealed_tree_sha=tree,
            expected_asset_blob_sha=oid, direct_card=GONZAGA_SPEC, school_key="gonzaga")
            ["fresh_tree_equivalence"], "PASS")
        print("GONZAGA_INHERITED_CARD_EXACT_TREE=PASS; 2053 inherited, 2622 sealed, four entries; blob="+oid)


if __name__ == "__main__":
    unittest.main()
