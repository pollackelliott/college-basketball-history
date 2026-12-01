"""Presentation-only history-card regressions; no basketball data mutations."""
import json
import shutil
import subprocess
import unittest
from pathlib import Path

SITE = (Path(__file__).resolve().parents[1] / "site" / "index.html").read_text(encoding="utf-8")
HELPERS = SITE.split("// Presentation-only prototype:", 1)[1].split("\nfunction teamView(key) {", 1)[0]


class HistoryCardTests(unittest.TestCase):
    def test_wiring_and_mobile_layout(self):
        self.assertIn("Home Arena History", SITE)
        self.assertIn("Shared Conference History", SITE)
        self.assertIn("teamHistoryCardsMarkup(key)", SITE)
        self.assertIn("sharedConferenceHistoryMarkup(teamA, teamB, games)", SITE)
        self.assertIn("record during shared membership", SITE)
        self.assertIn(".history-cards{display:grid;grid-template-columns:repeat(2", SITE)
        self.assertIn("@media(max-width:850px){.history-cards{grid-template-columns:1fr}}", SITE)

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
const leagueCard=sharedConferenceHistoryMarkup("a","b",[
 {season:"1975-1976",results:{a:"W"}},
 {season:"1982-1983",results:{a:"W"}},
 {season:"1984-1985",results:{a:"L"}},
 {season:"1985-1986",results:{a:"W"}},
 {season:"1990-1991",results:{a:"W"}}]);
process.stdout.write(JSON.stringify({
 history:history.map(x=>[x.start,x.end,x.name]),
 overlap:overlap.map(x=>[x.start,x.end,x.name]),
 WL:leagueCard.includes("2–1"), noIndependent:!leagueCard.includes("Independent"),
 noCard:sharedConferenceHistoryMarkup("a","absent",[])==="",
 alias:homeArenaHistoryMarkup("a").includes("Formerly Old Fieldhouse")
}));
"""
        run = subprocess.run(["node", "-"], input=fixture, text=True, capture_output=True, timeout=20)
        self.assertEqual(run.returncode, 0, run.stderr)
        facts = json.loads(run.stdout)
        self.assertEqual(facts["history"], [[2019, 2020, "Arena A"], [2021, 2021, "Alternate"]])
        self.assertEqual(facts["overlap"], [[1982, 1984, "Old League"], [1985, 1989, "New League"]])
        for property_name in ("WL", "noIndependent", "noCard", "alias"):
            self.assertTrue(facts[property_name], property_name)


if __name__ == "__main__":
    unittest.main()
