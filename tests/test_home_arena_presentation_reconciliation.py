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

    def test_concise_formerly(self):
        index = payload()
        centre = next(r for r in index["saint-louis"] if r["venue_id"] == "VEN-000060")
        self.assertEqual(centre["former_names"], ["Kiel Center", "Savvis Center"])
        self.assertNotIn("(same physical building", str(index["saint-louis"]))
        self.assertNotIn("depaul", index)

    def registered_depaul_hall_id(self):
        """Validate exactly the two permitted registry states, not a loose ID fallback."""
        registry = rows(ROOT / "data/reference/venues.csv")
        keys = {r["venue_id"]: r["venue_key"] for r in registry}
        self.assertEqual(keys["VEN-000006"], "alumni-hall-depaul")
        self.assertEqual(keys["VEN-000800"], "alumni-gym-chicago")
        self.assertNotEqual(keys["VEN-000006"], keys["VEN-000800"])
        names = rows(ROOT / "data/reference/venue-names.csv")
        alumni = [r for r in names if r["venue_name"] == "Alumni Hall"
                  and r["venue_id"] == "VEN-000006"]
        self.assertTrue(any(r["name_type"] == "PROJECT_DISPLAY" for r in alumni))
        depaul_names = [r for r in names if r["venue_name"] == "DePaul Alumni Hall"]
        if "VEN-001028" in keys:
            self.assertEqual(keys["VEN-001028"], "depaul-alumni-hall")
            self.assertEqual(len({keys[x] for x in ("VEN-000006", "VEN-001028", "VEN-000800")}), 3)
            self.assertEqual({r["venue_id"] for r in depaul_names}, {"VEN-001028"})
            self.assertTrue(any(r["name_type"] == "PROJECT_DISPLAY" for r in depaul_names))
            return "VEN-001028"
        self.assertNotIn("depaul-alumni-hall", keys.values())
        self.assertFalse(any(r["venue_id"] == "VEN-001028" for r in names))
        self.assertEqual({r["venue_id"] for r in depaul_names}, {"VEN-000006"})
        self.assertTrue(any(r["name_type"] == "HISTORICAL_OR_ALIAS" for r in depaul_names))
        return "VEN-000006"

    def test_accepted_loyola_1984_85_assignments_unchanged(self):
        hall_id = self.registered_depaul_hall_id()
        venues = rows(ROOT / "schools/loyola-chicago/venues.csv")
        halls = [v for v in venues if v["venue_id"] == hall_id]
        self.assertEqual(len(halls), 1)
        hall = halls[0]
        self.assertEqual(hall["venue_key"], {"VEN-001028": "depaul-alumni-hall",
                                            "VEN-000006": "alumni-hall-depaul"}[hall_id])
        self.assertEqual(hall["canonical_name"], "DePaul Alumni Hall")
        self.assertEqual((hall["city"], hall["state"]), ("Chicago", "IL"))
        self.assertEqual(hall["relationship_type"], "ACCEPTED_EXACT_HOME_GAME_ASSIGNMENTS")
        self.assertEqual(hall["games_currently_assigned"], "10")
        if hall_id == "VEN-000006":
            self.assertFalse(any(v["venue_id"] == "VEN-001028" for v in venues))
        gym = [v for v in venues if v["venue_id"] == "VEN-000800"]
        self.assertEqual(len(gym), 1)
        self.assertEqual(gym[0]["venue_key"], "alumni-gym-chicago")
        self.assertEqual(gym[0]["canonical_name"], "Alumni Gym")
        expected = {
            "LOY-STG1-01447": "1984-12-01", "LOY-STG1-01450": "1984-12-13",
            "LOY-STG1-01452": "1984-12-18", "LOY-STG1-01459": "1985-01-19",
            "LOY-STG1-01460": "1985-01-21", "LOY-STG1-01463": "1985-02-02",
            "LOY-STG1-01464": "1985-02-04", "LOY-STG1-01465": "1985-02-09",
            "LOY-STG1-01469": "1985-02-23", "LOY-STG1-01470": "1985-02-25",
        }
        accepted_ids = hall["accepted_home_game_ids"].split(";")
        self.assertEqual(len(accepted_ids), 10)
        self.assertEqual(set(accepted_ids), set(expected))
        self.assertEqual(hall["accepted_home_game_dates"].split(";"), list(expected.values()))
        self.assertEqual(hall["first_assigned_game"], "1984-12-01")
        self.assertEqual(hall["last_assigned_game"], "1985-02-25")
        self.assertTrue(set(accepted_ids).isdisjoint(gym[0]["accepted_home_game_ids"].split(";")))
        by_id = {r["source_game_id"]: r for r in rows(ROOT / "schools/loyola-chicago/source-games.csv")}
        for game_id, date in expected.items():
            with self.subTest(game_id=game_id):
                game = by_id[game_id]
                self.assertEqual(game["game_date"], date)
                self.assertEqual(game["season_label"], "1984-1985")
                self.assertEqual(game["source_site_candidate"], "")
                self.assertEqual(game["source_venue_name"], "")
                self.assertEqual(game["curated_site_type"], "SOURCE_PROGRAM_HOME")
                self.assertEqual(game["curated_venue_name"], "DePaul Alumni Hall")
        # The ten exact dates must also remain competitive Loyola HOME games
        # at the registered identity, not just unchanged source-ledger rows.
        with (ROOT / "data/canonical/games.csv").open(encoding="utf-8-sig", newline="") as source:
            canonical = [r for r in csv.DictReader(source)
                         if r["designated_home_team_key"] == "loyola-chicago"
                         and r["game_date"] in expected.values()]
        self.assertEqual(len(canonical), 10)
        self.assertEqual({r["game_date"] for r in canonical}, set(expected.values()))
        for game in canonical:
            self.assertEqual(game["season_label"], "1984-1985")
            self.assertNotIn(game["site_type"], {"NEUTRAL", "UNKNOWN", ""})
            self.assertEqual(game["venue_id"], hall_id)

    def test_northwestern_temporary_depaul_relocation_preserved(self):
        from home_arena_annotation_overrides import build_annotation_overrides
        overrides = build_annotation_overrides(
            "northwestern", rows(ROOT / "schools/northwestern/venues.csv")
        )
        relocation = next(r for r in overrides if r["venue_id"] == "VEN-000006")
        self.assertEqual(relocation["role"], "temporary")
        self.assertEqual(relocation["display_years"], "1982–1983")
        self.assertEqual(relocation["name"], "Alumni Hall (DePaul)")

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
        for hall_id, hall_name in (("VEN-001028", "DePaul Alumni Hall"),
                                   ("VEN-000006", "Alumni Hall")):
            with self.subTest(hall_id=hall_id):
                candidate = fixture.replace(
                    'pair("1984-1985","VEN-001028","DePaul Alumni Hall")',
                    f'pair("1984-1985","{hall_id}","{hall_name}")',
                )
                run = subprocess.run(["node", "-"], input=candidate, text=True,
                                     capture_output=True, timeout=20)
                self.assertEqual(run.returncode, 0, run.stderr)
                facts = json.loads(run.stdout)
                self.assertEqual(facts["grouped"], 1)
                self.assertEqual(facts["stints"], [{"start": 2019, "end": 2019}, {"start": 2021, "end": 2021}])
                self.assertEqual(facts["genuinelyDifferent"], 3)
                self.assertTrue(facts["gapMarkup"])
                self.assertEqual(len(facts["depaul"]), 1)
                self.assertEqual(facts["depaul"][0]["displayYears"], "1956–1980")
                self.assertTrue(facts["depaulLateYearsUnpublishedAsPrincipal"])
                self.assertEqual(facts["loyolaIds"], sorted(["VEN-000800", hall_id]))


if __name__ == "__main__":
    unittest.main()
