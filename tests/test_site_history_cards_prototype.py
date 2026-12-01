"""Presentation-only history-card regressions; no basketball data mutations."""
import json
import shutil
import subprocess
import unittest
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from primary_home_history import (build_payload, CONCURRENT_HOME_EXCEPTIONS)

SITE = (Path(__file__).resolve().parents[1] / "site" / "index.html").read_text(encoding="utf-8")
HELPERS = "// Presentation-only prototype:" + SITE.split("// Presentation-only prototype:", 1)[1].split("\nfunction teamView(key) {", 1)[0]


def published_keys():
    return sorted(p.stem for p in (ROOT / "site" / "data" / "teams").glob("*.json"))


class HistoryCardTests(unittest.TestCase):
    def test_authoritative_primary_home_index_preserves_full_school_eras(self):
        index = build_payload(ROOT, published_keys())["teams"]
        alabama = index["alabama"]
        missouri = index["missouri"]
        self.assertEqual(
            {row["canonical_name"] for row in alabama},
            {"Clark Hall", "Little Hall", "Foster Auditorium", "Coleman Coliseum"},
        )
        self.assertEqual(len(alabama), 4)
        little = next(row for row in alabama if row["canonical_name"] == "Little Hall")
        self.assertEqual((little["relationship_start"], little["relationship_end"]),
                         ("1915-1916", "1938-1939"))
        self.assertEqual(len(missouri), 4)
        self.assertEqual(
            next(row for row in missouri if row["canonical_name"] == "Mizzou Arena")["relationship_end"].lower(),
            "present",
        )

    def test_wiring_and_mobile_layout(self):
        self.assertIn("Home Arena History", SITE)
        self.assertNotIn('home-era-note', SITE)
        self.assertNotIn('sourceNote', SITE)
        self.assertIn("Shared Conference History", SITE)
        self.assertIn("teamHistoryCardsMarkup(key)", SITE)
        self.assertIn("sharedConferenceHistoryMarkup(teamA, teamB, games)", SITE)
        self.assertIn("record during shared membership", SITE)
        self.assertIn(".history-cards{display:grid;grid-template-columns:repeat(2", SITE)
        self.assertIn("@media(max-width:850px){.history-cards{grid-template-columns:1fr}}", SITE)

    def test_only_three_owner_exception_schools_have_concurrent_home_venues(self):
        indexed = build_payload(ROOT, published_keys())["teams"]
        self.assertEqual(
            set(CONCURRENT_HOME_EXCEPTIONS),
            {"st-john-s", "villanova", "uconn"},
        )
        concurrent_schools = {
            school for school, rows in indexed.items()
            if any(row["display_role"] == "concurrent" for row in rows)
        }
        self.assertEqual(concurrent_schools, set(CONCURRENT_HOME_EXCEPTIONS))
        self.assertEqual(
            {row["venue_id"] for row in indexed["st-john-s"]
             if row["display_role"] == "concurrent"},
            {"VEN-000123", "VEN-000124"},
        )
        self.assertEqual(
            {row["venue_id"] for row in indexed["villanova"]
             if row["display_role"] == "concurrent"},
            {"VEN-000237"},
        )
        self.assertEqual(
            {row["venue_id"] for row in indexed["uconn"]
             if row["display_role"] == "concurrent"},
            {"VEN-000257"},
        )
        # St John's transitional temporary gym and scattered per-game venues
        # are excluded, despite sharing its broad 'primary with exceptions' label.
        self.assertNotIn(
            "Martin Van Buren High School",
            {row["canonical_name"] for row in indexed["st-john-s"]},
        )
        # Oklahoma retains the exact end of its primary McCasland era; late
        # special-game use is not evidence of renewed principal residence.
        mccasland = next(
            row for row in indexed["oklahoma"]
            if row["canonical_name"] == "McCasland Field House"
        )
        self.assertEqual(mccasland["display_role"], "primary")
        self.assertEqual(mccasland["relationship_end"], "1975-11-30")
        self.assertEqual(
            {row["canonical_name"] for row in indexed["oklahoma"]},
            {"OU Gymnasium", "R.O.T.C. Armory", "McCasland Field House", "Lloyd Noble Center"},
        )

    def test_owner_display_eras_are_exact_without_shared_history_mutation(self):
        teams = build_payload(ROOT, published_keys())["teams"]
        expected = {
            "california": [
                ("VEN-000635", "1908–1933"),
                ("VEN-000393", "1933–1997; 1999–Present"),
                ("VEN-000153", "1997–1999"),
            ],
            "utah": [
                ("VEN-000595", "1910–1939"),
                ("VEN-000582", "1940–1969"),
                ("VEN-000097", "1969–Present"),
            ],
            "saint-louis": [
                ("VEN-001022", "1914–1919"),
                ("VEN-001016", "1920–1925"),
                ("VEN-001026", "1925–1945"),
                ("VEN-000500", "1945–1968; 1973–1978; 1982–1991"),
                ("VEN-000193", "1968–1973; 1978–1982; 1991–1994"),
                ("VEN-000060", "1994–2008"),
                ("VEN-001014", "2008–Present"),
            ],
            "miami": [
                ("VEN-000539", "1985–1988"),
                ("VEN-000134", "1988–2003"),
                ("VEN-000457", "2003–Present"),
            ],
            "ucf": [
                ("VEN-000691", "1976–1991"),
                ("VEN-000694", "1991–2007"),
                ("VEN-000038", "2007–Present"),
            ],
            "fordham": [("VEN-000748", "1925–Present")],
            "tennessee": [
                ("VEN-000223", "1908–1912"),
                ("VEN-000106", "1912–1922"),
                ("VEN-000092", "1922–1932"),
                ("VEN-000007", "1932–1958"),
                ("VEN-000199", "1958–1987"),
                ("VEN-000211", "1987–Present"),
            ],
        }
        for key, specification in expected.items():
            self.assertEqual(
                [(r["venue_id"], r["display_years"]) for r in teams[key]],
                specification,
                key,
            )
            self.assertEqual(
                len({r["venue_id"] for r in teams[key]}),
                len(teams[key]),
                key,
            )
        self.assertIn("Men’s Gym", " ".join(teams["california"][1]["former_names"]))
        self.assertIn("Harmon Gym", " ".join(teams["california"][1]["former_names"]))
        self.assertEqual(
            {r["venue_id"] for r in teams["miami"]},
            {"VEN-000539", "VEN-000134", "VEN-000457"},
        )
        self.assertNotIn(
            "VEN-000412",
            {r["venue_id"] for r in teams["california"]},
        )
        self.assertEqual(
            {r["venue_id"] for r in teams["tennessee"] if r["venue_id"] == "VEN-000199"},
            {"VEN-000199"},
        )
        self.assertNotIn("home-era-note", SITE)

    @unittest.skipUnless(shutil.which("node"), "Requires Node to execute browser helpers")
    def test_primary_sites_and_shared_membership_WL(self):
        fixture = r"""
const DB = {
 referenceSeason:"2026-2027",
 teams:{a:{name:"Alpha",primary:"#123456"},b:{name:"Beta",primary:"#234567"}},
 venueNamePeriods:{"VEN-1":[{venue_name:"Old Fieldhouse"}]},
 games:{a:[]},
 conferenceHistory:{
  a:[{conference_key:"independent",start_season:"1970-1971",end_season:"1979-1980",membership_type:"primary"},
     {conference_key:"old",conference_name:"Old League",start_season:"1980-1981",end_season:"1984-1985",membership_type:"primary"},
     {conference_key:"new",conference_name:"New League",start_season:"1985-1986",end_season:"1989-1990",membership_type:"primary"}],
  b:[{conference_key:"independent",start_season:"1970-1971",end_season:"1979-1980",membership_type:"primary"},
     {conference_key:"old",conference_name:"Old League",start_season:"1982-1983",end_season:"1986-1987",membership_type:"primary"},
     {conference_key:"new",conference_name:"New League",start_season:"1985-1986",end_season:"1989-1990",membership_type:"primary"}]
 }};
function aggregateVenueLabel(g){return g.venueCanonical;}
function conferenceTimelineDisplayName(_k,m){return m.conference_name;}
function esc(x){return String(x);}
function fmtNum(x){return String(x);}
const home=(year,id,label,site="HOME")=>({season:year,site,gameType:"REGULAR_SEASON",venueId:id,venueKey:id,venueCanonical:label});
DB.games.a=[
 home("2019-2020","VEN-1","Arena A"),home("2019-2020","VEN-1","Arena A"),
 home("2019-2020","VEN-1","Arena A"),home("2019-2020","VEN-2","Alternate"),
 home("2020-2021","VEN-1","Arena A"),home("2020-2021","VEN-1","Arena A"),
 home("2021-2022","VEN-2","Alternate"),home("2021-2022","VEN-2","Alternate"),
 home("2021-2022","VEN-1","Arena A"),home("2022-2023","VEN-1","Arena A")];
""" + HELPERS + r"""
const history=homeArenaEras("a"), overlap=sharedConferenceEras("a","b");
const inferredAliasMarkup = homeArenaHistoryMarkup("a");
const leagueCard=sharedConferenceHistoryMarkup("a","b",[
 {season:"1975-1976",results:{a:"W"}},
 {season:"1982-1983",results:{a:"W"}},
 {season:"1984-1985",results:{a:"L"}},
 {season:"1985-1986",results:{a:"W"}},
 {season:"1990-1991",results:{a:"W"}}]);
DB.primaryHomeHistory={a:[
 {venue_id:"VEN-C",canonical_name:"Clark Hall",relationship_start:"1914-1915",relationship_end:"1914-1915"},
 {venue_id:"VEN-L",canonical_name:"Little Hall",relationship_start:"1915-1916",relationship_end:"1938-1939"},
 {venue_id:"VEN-F",canonical_name:"Foster Auditorium",relationship_start:"1939-1940",relationship_end:"1968-01-30"},
 {venue_id:"VEN-X",canonical_name:"Coleman Coliseum",relationship_start:"1968-01-30",relationship_end:""}
]};
const authoritative=homeArenaEras("a"), authorityMarkup=homeArenaHistoryMarkup("a");
DB.conferenceHistory.a.push({conference_key:"sec",conference_name:"SEC",start_season:"2012-2013",end_season:null,membership_type:"primary"});
DB.conferenceHistory.b.push({conference_key:"sec",conference_name:"SEC",start_season:"2024-2025",end_season:null,membership_type:"primary"});
const currentLeague=sharedConferenceHistoryMarkup("a","b",[]);
process.stdout.write(JSON.stringify({
 authoritative:authoritative.map(x=>[x.name,x.start,x.end,x.ongoing]),
 authorityPresent:authorityMarkup.includes("1968–Present"),
 authorityHistorical:authorityMarkup.includes("1915–1939") && authorityMarkup.includes("1939–1968"),
 leaguePresent:currentLeague.includes("2024–Present"),
 leagueSeasonCount:currentLeague.includes(">11</strong>"),
 history:history.map(x=>[x.start,x.end,x.name]),
 overlap:overlap.map(x=>[x.start,x.end,x.name]),
 WL:leagueCard.includes("2–1"), noIndependent:!leagueCard.includes("Independent"),
 noCard:sharedConferenceHistoryMarkup("a","absent",[])==="",
 alias:inferredAliasMarkup.includes("Formerly Old Fieldhouse")
}));
"""
        run = subprocess.run(["node", "-"], input=fixture, text=True, capture_output=True, timeout=20)
        self.assertEqual(run.returncode, 0, run.stderr)
        facts = json.loads(run.stdout)
        self.assertEqual(facts["history"], [[2019, 2020, "Arena A"], [2021, 2021, "Alternate"]])
        self.assertEqual(facts["overlap"], [[1982, 1984, "Old League"], [1985, 1989, "New League"]])
        self.assertEqual(facts["authoritative"], [
            ["Clark Hall", 1914, 1915, False],
            ["Little Hall", 1915, 1939, False],
            ["Foster Auditorium", 1939, 1968, False],
            ["Coleman Coliseum", 1968, None, True],
        ])
        for property_name in (
            "WL", "noIndependent", "noCard", "alias", "authorityPresent",
            "leaguePresent", "leagueSeasonCount", "authorityHistorical",
        ):
            self.assertTrue(facts[property_name], property_name)


if __name__ == "__main__":
    unittest.main()
