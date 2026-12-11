"""Exact sealed Rice chronology renderer regression; no historical data mutation."""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from remote_implementation_presentation_refresh import presentation_refresh_tree_plan

SEALED_G = "f22441629b5f88cde16e5949602a4853babe299c"
SEALED_TREE = "8b8fa06fc7a5acb9df819a525fbdbfcd6bd42f70"
FEED = "site/data/primary-home-history.json"
TEAM = "site/data/teams/rice.json"
FEED_BLOB = "5b3da5f71b682609aef0a04f22b832ac8b6ee4fb"
TEAM_BLOB = "126d506ed8a5a3a04be01d84923a4e1e04766264"
ASSET = "site/index.html"


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def source_function(html, name):
    marker = "function " + name + "("
    if html.count(marker) != 1:
        raise AssertionError("Nonunique browser function: " + name)
    return marker + html.split(marker, 1)[1].split("\nfunction ", 1)[0]


def browser(html, feed, team, *, changed=False):
    names = ["esc", "historySeasonStart", "homeRelationshipYear",
             "baseHomeArenaEras", "cardPresentationConfig", "cardPresentationHomeRow",
             "guardedHomeArenaDisplayPatches", "applyHomeArenaDisplayPatches",
             "homeArenaEras", "homeArenaHistoryMarkup"]
    sources = "\n".join(source_function(html, name) for name in names
                        if "function " + name + "(" in html)
    js = """
const input = JSON.parse(require("fs").readFileSync(0, "utf8"));
const DB = {primaryHomeHistory: input.feed.teams,
    annotationHomeHistory: input.feed.annotation_overrides || {},
    annotationHomeNotes: input.feed.annotation_notes || {},
    seasons: {rice: input.team.seasons}, venueNamePeriods: {},
    referenceSeason: input.team.reference_season,
    teams: {rice: {primary: "#10265c"}, northwestern: {primary: "#482683"}}};
if (input.changed) DB.primaryHomeHistory.rice[0].relationship_start = "1928-29";
const before = JSON.stringify(DB);
""" + sources + """
const rice = homeArenaEras("rice");
const markup = homeArenaHistoryMarkup("rice");
const northwestern = homeArenaHistoryMarkup("northwestern");
const rows = rice.map(e => [e.venueId, e.name, e.displayYears, e.ongoing, e.annotationRole || ""]);
process.stdout.write(JSON.stringify({rows, markup, northwestern,
    unchanged: before === JSON.stringify(DB)}));
"""
    result = subprocess.check_output(["node", "-e", js], cwd=ROOT,
        input=json.dumps({"feed": feed, "team": team, "changed": changed}).encode())
    return json.loads(result)


class RicePostSealPresentationTest(unittest.TestCase):
    def test_actual_sealed_data_and_exact_candidate_tree(self):
        # Full-history ordinary validation must have this immutable commit.
        # Other shallow checkout suites cannot perform the historical rehearsal.
        if git("rev-parse", "--is-shallow-repository").strip() == b"true":
            self.skipTest("Exact immutable Rice rehearsal requires full Git history")
        self.assertIsNotNone(shutil.which("node"))
        self.assertEqual(git("rev-parse", SEALED_G + "^{tree}").decode().strip(), SEALED_TREE)
        self.assertEqual(git("rev-parse", SEALED_G + ":" + FEED).decode().strip(), FEED_BLOB)
        self.assertEqual(git("rev-parse", SEALED_G + ":" + TEAM).decode().strip(), TEAM_BLOB)
        feed = json.loads(git("show", SEALED_G + ":" + FEED))
        team = json.loads(git("show", SEALED_G + ":" + TEAM))
        self.assertEqual(len(feed["teams"]["rice"]), 7)
        self.assertEqual(len(team["games"]), 2781)
        self.assertNotIn("rice", feed.get("annotation_overrides", {}))
        old = git("show", SEALED_G + ":" + ASSET).decode()
        fixed = (ROOT / ASSET).read_text(encoding="utf-8")
        baseline = browser(old, feed, team)
        actual = browser(fixed, feed, team)
        self.assertEqual(len(baseline["rows"]), 7)
        self.assertEqual(actual["rows"], [
            ["VEN-001205", "Houston City Auditorium", "1929–1939", False, "primary"],
            ["VEN-000584", "Sam Houston Coliseum", "1939–1948", False, "primary"],
            ["VEN-000554", "Autry Court", "1950–2007; 2008–Present", True, "primary"],
            ["VEN-001203", "Reliant Arena", "2007–2008", False, "temporary"],
        ])
        for css in ("conference-era current", "conference-era-mobile current"):
            self.assertEqual(actual["markup"].count('class="' + css + '"'), 1)
        self.assertEqual(actual["markup"].count("Temporary home"), 2)
        self.assertEqual(actual["northwestern"], baseline["northwestern"])
        self.assertTrue(actual["unchanged"])
        drifted = browser(fixed, feed, team, changed=True)
        self.assertEqual(len(drifted["rows"]), 7)
        self.assertTrue(drifted["unchanged"])
        candidate = git("rev-parse", "HEAD").decode().strip()
        asset_blob = git("rev-parse", "HEAD:" + ASSET).decode().strip()
        self.assertEqual(git("show", "HEAD:" + ASSET).decode(), fixed)
        plan = presentation_refresh_tree_plan(
            ROOT, sealed_commit_sha=SEALED_G, repair_main_sha=candidate,
            expected_sealed_tree_sha=SEALED_TREE,
            expected_asset_blob_sha=asset_blob,
        )
        tree = plan["candidate_tree_sha"]
        self.assertEqual(plan["allowed_changed_paths"], [ASSET])
        self.assertEqual(git("diff", "--name-only", SEALED_G, tree).decode().strip(), ASSET)
        self.assertEqual(git("rev-parse", tree + ":" + FEED).decode().strip(), FEED_BLOB)
        self.assertEqual(git("rev-parse", tree + ":" + TEAM).decode().strip(), TEAM_BLOB)
        print("EXACT_RICE_PRESENTATION_REHEARSAL=PASS", tree,
              "7 sealed relationships; 4 display entries; 2781 unchanged games")


if __name__ == "__main__":
    unittest.main()
