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

if __name__ == "__main__":
    unittest.main()
