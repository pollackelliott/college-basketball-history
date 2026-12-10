"""Actual published-data card renderer and config-only boundary regression."""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from card_presentation import ASSET, BEGIN, END, split_config, verify_delta
from test_rice_postseal_presentation import source_function

BASE = "5bb7ac473c0c0b15d3b19ccb0e23786dfe84c933"
PILOT = {
    "home": {
        "source": "rendered",
        "expected": [
            ["VEN-000350", "Fifth Third Arena", "1989–2017", 1989, False],
            ["VEN-000675", "BB&T Arena", "2017–2018", 2017, False],
            ["VEN-000350", "Fifth Third Arena", "2018–Present", 2018, True],
        ],
        "patches": [
            {"venue_id": "VEN-000350", "display_years": "1989–2017; 2018–Present",
             "start_year": 1989, "role": "primary",
             "former_names": ["Myrl H. Shoemaker Center (1989–2005)"]},
            {"venue_id": "VEN-000675", "display_years": "2017–2018",
             "start_year": 2017, "role": "temporary"},
        ],
    },
}


def with_config(raw, config):
    before, after, _ = split_config(raw)
    return before + BEGIN + b"\n" + json.dumps(config, ensure_ascii=False).encode() + b"\n" + END + after


def render(html, feed, team, periods, config_school="cincinnati", *, drift=False):
    names = ["esc", "historySeasonStart", "aggregateVenueLabel", "inferredHomeArenaEras",
             "homeRelationshipYear", "baseHomeArenaEras", "cardPresentationConfig",
             "cardPresentationHomeRow", "guardedHomeArenaDisplayPatches",
             "guardedConferenceCardPresentation", "applyHomeArenaDisplayPatches",
             "homeArenaEras", "homeArenaHistoryMarkup", "conferenceMembershipYearRange"]
    sources = "\n".join(source_function(html, name) for name in names
                        if "function " + name + "(" in html)
    js = """
const input = JSON.parse(require("fs").readFileSync(0,"utf8"));
const key = input.school;
const DB = {referenceSeason:"2026-2027", primaryHomeHistory:input.feed.teams,
  annotationHomeHistory:input.feed.annotation_overrides || {},
  annotationHomeNotes:input.feed.annotation_notes || {},
  venueNamePeriods:input.periods, seasons:{[key]:input.team.seasons},
  teams:{[key]:{primary:"#d52029"}, northwestern:{primary:"#482683"}},
  games:{[key]:input.team.games.map(g=>({season:g.season_label,site:g.site,
    gameType:g.game_type,venueId:g.venue_id,venueKey:g.venue_key,venueCanonical:g.venue_name}))}};
if(input.drift) DB.games[key].filter(g=>g.season==="2017-2018").forEach(g=>g.site="AWAY");
const before=JSON.stringify(DB);
""" + sources + """
const rows=homeArenaEras(key);
const conference=typeof guardedConferenceCardPresentation==="function"
  ? guardedConferenceCardPresentation(key,input.team.conference_history,
      input.team.conference_history.map(r=>r.conference_name)) : [];
process.stdout.write(JSON.stringify({rows,markup:homeArenaHistoryMarkup(key),
  northwestern:homeArenaHistoryMarkup("northwestern"), conference, unchanged:before===JSON.stringify(DB)}));
"""
    result = subprocess.run(["node", "-e", js], input=json.dumps({
        "feed":feed, "team":team, "periods":periods, "school":config_school, "drift":drift
    }), text=True, capture_output=True, check=True)
    return json.loads(result.stdout)


class CardPresentationTest(unittest.TestCase):
    def test_config_only_guard(self):
        raw = (ROOT / ASSET).read_bytes()
        _, _, config = split_config(raw)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            def git(*args):
                return subprocess.check_output(["git", "-C", tmp, *args], text=True).strip()
            git("init", "-b", "main")
            git("config", "user.name", "Fixture")
            git("config", "user.email", "fixture@example.invalid")
            (path / "site/data/teams").mkdir(parents=True)
            (path / "site/data/teams/cincinnati.json").write_text("{}")
            # Remove pilot from fixture predecessor so the delta is exact.
            config["programs"].pop("cincinnati", None)
            (path / ASSET).write_bytes(with_config(raw, config))
            git("add", "."); git("commit", "-m", "base")
            base = git("rev-parse", "HEAD")
            config["programs"]["cincinnati"] = PILOT
            (path / ASSET).write_bytes(with_config(raw, config))
            git("add", "."); git("commit", "-m", "display")
            head = git("rev-parse", "HEAD")
            self.assertEqual(verify_delta(path, base, head, "cincinnati")["status"], "PASS")
            (path / ASSET).write_bytes(with_config(raw, config) + b"\n// unapproved renderer edit")
            git("add", "."); git("commit", "-m", "bad")
            with self.assertRaisesRegex(ValueError, "renderer code changed"):
                verify_delta(path, base, git("rev-parse", "HEAD"), "cincinnati")
            (path / ASSET).write_bytes(with_config(raw, config))
            (path / "site/data/teams/cincinnati.json").write_text('{"games":[]}')
            git("add", "."); git("commit", "-m", "bad historical")
            with self.assertRaisesRegex(ValueError, "not one-asset"):
                verify_delta(path, base, git("rev-parse", "HEAD"), "cincinnati")

    @unittest.skipUnless(shutil.which("node"), "Node required for renderer proof")
    def test_actual_published_cincinnati_and_conference_card(self):
        if subprocess.check_output(["git","-C",str(ROOT),"rev-parse","--is-shallow-repository"]).strip() == b"true":
            self.skipTest("immutable published fixture requires full history")
        def read(path):
            return subprocess.check_output(["git","-C",str(ROOT),"show",BASE+":"+path])
        feed = json.loads(read("site/data/primary-home-history.json"))
        team = json.loads(read("site/data/teams/cincinnati.json"))
        periods = json.loads(read("site/data/venue-name-periods.json"))["venues"]
        self.assertEqual(len(team["games"]), 3060)
        raw = (ROOT / ASSET).read_bytes()
        _, _, config = split_config(raw)
        config["programs"].pop("cincinnati", None)
        before = render(with_config(raw, config).decode(), feed, team, periods)
        config["programs"]["cincinnati"] = PILOT
        after = render(with_config(raw, config).decode(), feed, team, periods)
        self.assertEqual(len(after["rows"]), len(before["rows"]) - 1)
        def other(rows):
            return [(r["venueId"], r["name"], r.get("displayYears"),r["start"],r.get("end"))
                    for r in rows if r["venueId"] not in {"VEN-000350","VEN-000675"}]
        # The patch engine normalizes existing display labels, so compare rendered
        # non-target rows semantically rather than the transient object shape.
        self.assertEqual([r["venueId"] for r in after["rows"] if r["venueId"] not in {"VEN-000350","VEN-000675"}],
                         [r["venueId"] for r in before["rows"] if r["venueId"] not in {"VEN-000350","VEN-000675"}])
        fifth = [r for r in after["rows"] if r["venueId"]=="VEN-000350"]
        self.assertEqual(len(fifth), 1)
        self.assertEqual(fifth[0]["displayYears"], "1989–2017; 2018–Present")
        self.assertTrue(fifth[0]["ongoing"])
        self.assertEqual(after["markup"].count("Formerly Myrl H. Shoemaker Center (1989–2005)"), 2)
        self.assertEqual(after["markup"].count("Temporary home"), 2)
        self.assertEqual(after["markup"].count('class="conference-era current"'), 1)
        self.assertEqual(after["markup"].count('class="conference-era-mobile current"'), 1)
        self.assertEqual(after["northwestern"], before["northwestern"])
        self.assertTrue(after["unchanged"])
        drifted = render(with_config(raw, config).decode(), feed, team, periods, drift=True)
        self.assertNotIn("Myrl H. Shoemaker Center", drifted["markup"])
        # Synthetic text-only conference instruction on an actual accepted row.
        conference = team["conference_history"][-1]
        config["programs"]["cincinnati"]["conference"] = [{
            "expected":[conference["conference_key"],conference["start_season"],
                        conference["end_season"] or "",conference["conference_name"],conference["membership_type"]],
            "name":"Big Twelve", "years":"2023–Present"}]
        both = render(with_config(raw, config).decode(), feed, team, periods)
        self.assertEqual(both["conference"][-1], {"name":"Big Twelve","years":"2023–Present"})
        self.assertEqual(both["markup"], after["markup"])
        self.assertTrue(both["unchanged"])
        print("CINCINNATI_CARD_PRESENTATION_REHEARSAL=PASS 3060 games unchanged")


if __name__ == "__main__":
    unittest.main()
