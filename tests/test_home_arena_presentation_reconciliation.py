"""Regression suite for checkpoint 0005 Home Arena History presentation correction.

This test never changes historical source, canonical, global, or H/A/N data.
"""
from __future__ import annotations

import csv
import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from primary_home_history import (  # noqa: E402
    build_payload,
    EXACT_DATED_PRINCIPAL_ADDITIONS,
    CONCURRENT_HOME_EXCEPTIONS,
)

SITE = (ROOT / "site" / "index.html").read_text(encoding="utf-8")
HELPERS = "// Presentation-only prototype:" + SITE.split(
    "// Presentation-only prototype:", 1
)[1].split("\nfunction teamView(key) {", 1)[0]

EXPECTED = {
    "chicago-state": {"VEN-000936": ("PRIMARY_HOME_WITH_EXACT_DATE_EXCEPTIONS", "1972", "2007")},
    "duquesne": {
        "VEN-000241": ("PRIMARY_HOME_WITH_PER_GAME_ACCEPTED_EXCEPTIONS", "1964-1965", "1987-1988"),
        "VEN-000437": ("PRIMARY_HOME_WITH_PER_GAME_ACCEPTED_EXCEPTIONS", "1956-1957", "1963-1964"),
        "VEN-001061": ("PRIMARY_HOME_WITH_PER_GAME_ACCEPTED_EXCEPTIONS", "1948-1949", "1955-1956"),
    },
    "grand-canyon": {"VEN-001152": ("PRIMARY_HOME_WITH_EXCEPTION", "1994-12-22", "2011-02-21")},
    "hawai-i": {
        "VEN-000149": ("PRIMARY_HOME_WITH_EXCEPTIONS", "1967-68", "1993-94"),
        "VEN-001124": ("PRIMARY_HOME_WITH_EXCEPTIONS", "1958-01-31", "1966-67"),
    },
    "la-salle": {
        "VEN-000159": ("PRIMARY_HOME_WITH_PER_GAME_EXCEPTIONS", "1955-56", "1988-89"),
        "VEN-000209": ("PRIMARY_HOME_WITH_PER_GAME_EXCEPTIONS", "1996-97", "1997-98"),
    },
    "long-island-university": {
        "VEN-000953": ("PRIMARY_HOME_WITH_MARKED_NEUTRAL_EXCEPTIONS", "1931-32", "1950-51"),
    },
    "nc-state": {"VEN-000174": ("PRIMARY_HOME_WITH_LATER_EXCEPTIONS", "1949-12-02", "1999-03-15")},
    "providence": {"VEN-000838": ("PRIMARY_HOME_WITH_DATED_EXCEPTIONS", "1955-1956", "1971-1972")},
    "richmond": {"VEN-000175": ("PRIMARY_HOME_WITH_EXACT_HOME_EXCEPTION", "1971-12-02", "1972-02-19")},
}
HELD = {
    "california": {"VEN-000412"},
    "duquesne": {"VEN-000863"},
    "la-salle": {"VEN-000563", "VEN-000864"},
    "marquette": {"VEN-000224"},
    "miami": {"VEN-000721", "VEN-000722"},
    "nevada": {"VEN-001167"},
    "saint-louis": {"VEN-001015", "VEN-001020"},
    "st-john-s": {"VEN-000841"},
    "syracuse": {"VEN-000750"},
    "vcu": {"VEN-000175"},
}


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as source:
        return list(csv.DictReader(source))


def payload():
    keys = sorted(path.stem for path in (ROOT / "site/data/teams").glob("*.json"))
    return build_payload(ROOT, keys)["teams"]


class ReconciledHomeArenaTests(unittest.TestCase):
    def test_exact_thirteen_dated_principal_rows_and_three_concurrent_schools(self):
        self.assertEqual(EXACT_DATED_PRINCIPAL_ADDITIONS, EXPECTED)
        self.assertEqual(sum(map(len, EXPECTED.values())), 13)
        index = payload()
        for school, ids in EXPECTED.items():
            ledger = rows(ROOT / "schools" / school / "venues.csv")
            for venue_id, (kind, start, end) in ids.items():
                with self.subTest(school=school, venue_id=venue_id):
                    accepted = [
                        row for row in ledger
                        if row["venue_id"] == venue_id
                        and row["relationship_type"].strip().upper() == kind
                        and row["relationship_start"].strip() == start
                        and row["relationship_end"].strip() == end
                    ]
                    self.assertEqual(len(accepted), 1)
                    candidates = [r for r in index[school] if r["venue_id"] == venue_id
                                  and r["display_role"] == "primary"]
                    self.assertEqual(len(candidates), 1)
                    self.assertEqual(
                        (candidates[0]["relationship_start"], candidates[0]["relationship_end"]),
                        (start, end),
                    )
        concurrent = {k for k, v in index.items() if any(r["display_role"] == "concurrent" for r in v)}
        self.assertEqual(concurrent, set(CONCURRENT_HOME_EXCEPTIONS))

    def test_thirteen_held_candidates_not_automatically_promoted(self):
        index = payload()
        for school, ids in HELD.items():
            self.assertTrue(ids.isdisjoint({r["venue_id"] for r in index.get(school, [])}), school)

    def test_concise_formerly_and_no_identity_merge(self):
        index = payload()
        centre = next(r for r in index["saint-louis"] if r["venue_id"] == "VEN-000060")
        self.assertEqual(centre["former_names"], ["Kiel Center", "Savvis Center"])
        self.assertNotIn("(same physical building", str(index["saint-louis"]))
        self.assertNotIn("depaul", index)
        registry = rows(ROOT / "data/reference/venues.csv")
        keys = {r["venue_id"]: r["venue_key"] for r in registry}
        self.assertEqual(keys["VEN-000006"], "alumni-hall-depaul")
        self.assertEqual(keys["VEN-001028"], "depaul-alumni-hall")
        self.assertEqual(keys["VEN-000800"], "alumni-gym-chicago")
        self.assertEqual(len({keys[x] for x in ("VEN-000006", "VEN-001028", "VEN-000800")}), 3)

    def test_accepted_loyola_1984_85_assignments_unchanged(self):
        venues = rows(ROOT / "schools/loyola-chicago/venues.csv")
        hall = next(v for v in venues if v["venue_id"] == "VEN-001028")
        accepted_ids = hall["accepted_home_game_ids"].split(";")
        self.assertEqual(len(accepted_ids), 10)
        self.assertEqual(len(set(accepted_ids)), 10)
        self.assertEqual(hall["first_assigned_game"], "1984-12-01")
        self.assertEqual(hall["last_assigned_game"], "1985-02-25")
        by_id = {r["source_game_id"]: r for r in rows(ROOT / "schools/loyola-chicago/source-games.csv")}
        for game_id in accepted_ids:
            game = by_id[game_id]
            self.assertEqual(game["season_label"], "1984-1985")
            self.assertEqual(game["curated_site_type"], "SOURCE_PROGRAM_HOME")
            self.assertEqual(game["curated_venue_name"], "DePaul Alumni Hall")

    @unittest.skipUnless(shutil.which("node"), "Node.js required for browser helper tests")
    def test_stints_are_separate_and_depaul_tenure_is_bounded(self):
        fixture = r"""
const DB={
 referenceSeason:"2026-2027",
 teams:{a:{primary:"#123"},b:{primary:"#123"},depaul:{primary:"#123"},loyola:{primary:"#123"}},
 primaryHomeHistory:{},venueNamePeriods:{},seasons:{},
 games:{}};
const g=(season,id,name)=>({season,venueId:id,venueCanonical:name,site:"HOME",gameType:"REGULAR_SEASON"});
const pair=(season,id,name)=>[g(season,id,name),g(season,id,name)];
DB.games.a=[...pair("2019-2020","VEN-TEST","Gym"),...pair("2021-2022","VEN-TEST","Gym")];
DB.games.b=[...pair("2019-2020","VEN-1","First"),...pair("2020-2021","VEN-2","Second"),...pair("2021-2022","VEN-1","First")];
DB.games.depaul=[...pair("1960-1961","VEN-000006","Alumni Hall"),...pair("1999-2000","VEN-000006","Alumni Hall"),
 ...pair("2025-2026","VEN-000231","Wintrust Arena")];
DB.games.loyola=[...pair("1983-1984","VEN-000800","Alumni Gym"),
 ...pair("1984-1985","VEN-001028","DePaul Alumni Hall")];
function aggregateVenueLabel(game){return game.venueCanonical;}
function esc(text){return String(text);}
""" + HELPERS + r"""
const a=inferredHomeArenaEras("a"), b=inferredHomeArenaEras("b");
const alumni=homeArenaEras("depaul").filter(e=>e.venueId==="VEN-000006");
const loyola=homeArenaEras("loyola");
process.stdout.write(JSON.stringify({
 stints:a[0]?.stints, grouped:a.length, genuinelyDifferent:b.length,
 gapMarkup:homeArenaHistoryMarkup("a").includes("2019–2020; 2021–2022"),
 depaul:alumni, loyolaIds:loyola.map(e=>e.venueId).sort(),
 depaulLateYearsUnpublishedAsPrincipal:!homeArenaHistoryMarkup("depaul").includes("1999–2000"),
}));
"""
        run = subprocess.run(["node", "-"], input=fixture, text=True, capture_output=True, timeout=20)
        self.assertEqual(run.returncode, 0, run.stderr)
        facts = json.loads(run.stdout)
        self.assertEqual(facts["grouped"], 1)
        self.assertEqual(facts["stints"], [{"start": 2019, "end": 2019}, {"start": 2021, "end": 2021}])
        self.assertEqual(facts["genuinelyDifferent"], 3)
        self.assertTrue(facts["gapMarkup"])
        self.assertEqual(len(facts["depaul"]), 1)
        self.assertEqual(facts["depaul"][0]["displayYears"], "1956–1980")
        self.assertTrue(facts["depaulLateYearsUnpublishedAsPrincipal"])
        self.assertEqual(facts["loyolaIds"], ["VEN-000800", "VEN-001028"])


if __name__ == "__main__":
    unittest.main()
