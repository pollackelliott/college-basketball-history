"""Actual browser rendering and exact sealed-tree proof for terminal accounting."""
from __future__ import annotations

import copy
import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from remote_implementation_presentation_refresh import presentation_refresh_tree_plan

SEALED_G = "4a94448e0103c0003646bf8edf2ff217452a5e67"
SEALED_TREE = "b0db51e60faff70d28e473dabc7ac9503152f322"
TEAM = "site/data/teams/fresno-state.json"
TEAM_BLOB = "19eb929b43b049512b8d4bcb5a14f6de360939a9"
ASSET = "site/index.html"


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def source_function(html, name):
    marker = "function " + name + "("
    if html.count(marker) != 1:
        raise AssertionError("Nonunique browser function: " + name)
    return marker + html.split(marker, 1)[1].split("\nfunction ", 1)[0]


def render(html, team):
    names = ["esc", "fmtNum", "fmtOptionalNum", "fmtOptionalYear",
             "fmtRecord", "formatSeason", "terminalSourceAccountingNotice",
             "teamView"]
    sources = "\n".join(source_function(html, name) for name in names
                        if "function " + name + "(" in html)
    # Execute the actual team-page renderer; unrelated cards, filters, and
    # logo renderers are isolated here, not the accounting or record markup.
    js = """
const input = JSON.parse(require("fs").readFileSync(0, "utf8"));
const DB = {teams: {test: {name: "Test", nickname: "", primary: "#123456"}},
    summaries: {test: input.summary}, seasons: {test: input.seasons},
    games: {test: input.games}};
const teamPageState = {};
const homeView = teamLogo = teamHistoryLabel = bestFinishLabel =
    teamHistoryCardsMarkup = opponentBreakdown = () => "";
const seasonsFor = venueOptionsForGames = locationOptionsForGames = () => [];
const before = JSON.stringify(DB);
""" + sources + """
const markup = teamView("test");
process.stdout.write(JSON.stringify({markup, unchanged: before === JSON.stringify(DB)}));
"""
    return json.loads(subprocess.check_output(
        ["node", "-e", js], cwd=ROOT, input=json.dumps(team).encode()))


def synthetic():
    return {"summary": {"wins": 3, "losses": 1, "ties": 0},
            "games": [], "seasons": [{"season_label": "1901-1902",
                "wins": 3, "losses": 1, "ties": 0, "games": 4,
                "terminal_source_accounting_uncertainty": {
                    "season_label": "1901-1902",
                    "terminal_classification": "OWNER_ACCEPTED_SOURCE_ACCOUNTING_UNCERTAINTY",
                    "reported_institutional_record": {"wins": 5, "losses": 3, "games": 8},
                    "identified_source_record": {"wins": 4, "losses": 2, "games": 6},
                    "unidentified_game_count_asserted": False,
                    "independent_additional_loss_possible": True,
                    "note": "Uncertain <source>; no unknown game is inferred."
                }}]}


class TerminalSourceAccountingPresentationTests(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(shutil.which("node"))
        self.html = (ROOT / ASSET).read_text(encoding="utf-8")

    def test_generic_distinct_records_and_escaped_note(self):
        result = render(self.html, synthetic())
        self.assertTrue(result["unchanged"])
        for label in ("Institutional reported record: 5–3 (8 games)",
                      "Individually identified source record: 4–2 (6 games)",
                      "Canonical game record: 3–1 (4 games)",
                      "Canonical On-Court Record", "Canonical Game History",
                      "Uncertain &lt;source&gt;; no unknown game is inferred."):
            self.assertIn(label, result["markup"])
        self.assertNotIn("Complete Game History", result["markup"])
        self.assertNotIn("Uncertain <source>", result["markup"])

    def test_absent_and_invalid_payloads_do_not_assert_records(self):
        base = synthetic()
        absent = copy.deepcopy(base)
        del absent["seasons"][0]["terminal_source_accounting_uncertainty"]
        result = render(self.html, absent)
        self.assertIn("Complete Game History", result["markup"])
        self.assertNotIn("Historical accounting uncertainty", result["markup"])
        for key, value in (
            ("terminal_classification", "UNAUTHORIZED"),
            ("unidentified_game_count_asserted", True),
            ("season_label", "1900-1901"),
            ("reported_institutional_record", {"wins": 4, "losses": 3, "games": 8}),
            ("identified_source_record", {"wins": None, "losses": 2, "games": 6}),
            ("note", ""),
        ):
            with self.subTest(key=key):
                data = copy.deepcopy(base)
                data["seasons"][0]["terminal_source_accounting_uncertainty"][key] = value
                result = render(self.html, data)
                self.assertTrue(result["unchanged"])
                self.assertIn("Source accounting details unavailable.", result["markup"])
                self.assertNotIn("Institutional reported record:", result["markup"])
                self.assertNotIn("Identified source record:", result["markup"])
                self.assertNotIn("Complete Game History", result["markup"])

    def test_one_closed_recordkeeping_box_for_all_notice_types(self):
        accounting = synthetic()
        coverage = copy.deepcopy(accounting)
        del coverage["seasons"][0]["terminal_source_accounting_uncertainty"]
        coverage["seasons"][0]["historical_coverage"] = {
            "official_record": {"wins": 5, "losses": 3},
            "documented_record": {"games": 4},
            "note": "Coverage <note> with full text.",
            "source_label": "Institutional & archive",
        }
        both = copy.deepcopy(accounting)
        both["seasons"].extend(copy.deepcopy(coverage["seasons"]))
        both["seasons"][-1]["season_label"] = "1902-1903"
        for data in (accounting, coverage, both):
            with self.subTest(data=data):
                result = render(self.html, data)
                markup = result["markup"]
                self.assertTrue(result["unchanged"])
                self.assertEqual(markup.count('<details class="historic-recordkeeping-notes">'), 1)
                self.assertEqual(markup.count("<summary>Historical Recordkeeping Notes</summary>"), 1)
                box = markup.split('<details class="historic-recordkeeping-notes">', 1)[1].split("</details>", 1)[0]
                self.assertEqual(box.count('class="historic-coverage-note"'), len(data["seasons"]))
                if data is not coverage:
                    self.assertIn("Institutional reported record: 5–3 (8 games)", box)
                    self.assertIn("Uncertain &lt;source&gt;; no unknown game is inferred.", box)
                if data is not accounting:
                    self.assertIn("Coverage &lt;note&gt; with full text.", box)
                    self.assertIn("Source: Institutional &amp; archive", box)
        absent = copy.deepcopy(coverage)
        del absent["seasons"][0]["historical_coverage"]
        self.assertNotIn("historic-recordkeeping-notes", render(self.html, absent)["markup"])
        self.assertIn(".historic-recordkeeping-notes[open] summary::after", self.html)

    def test_actual_sealed_data_and_exact_candidate_tree(self):
        if git("rev-parse", "--is-shallow-repository").strip() == b"true":
            self.skipTest("Exact immutable Fresno rehearsal requires full Git history")
        self.assertEqual(git("rev-parse", SEALED_G + "^{tree}").decode().strip(), SEALED_TREE)
        self.assertEqual(git("rev-parse", SEALED_G + ":" + TEAM).decode().strip(), TEAM_BLOB)
        team = json.loads(git("show", SEALED_G + ":" + TEAM))
        self.assertEqual(len(team["games"]), 2726)
        season_games = [g for g in team["games"] if g["season_label"] == "1965-1966"]
        self.assertEqual(len(season_games), 27)
        self.assertEqual(sum(g["result"] == "W" for g in season_games), 20)
        self.assertEqual(sum(g["result"] == "L" for g in season_games), 7)
        actual = render(self.html, team)
        old = render(git("show", SEALED_G + ":" + ASSET).decode(), team)
        self.assertNotIn("Historical accounting uncertainty", old["markup"])
        for expected in (
            "1965–66 · Historical accounting uncertainty",
            "Institutional reported record: 21–8 (29 games)",
            "Individually identified source record: 21–7 (28 games)",
            "Canonical game record: 20–7 (27 games)",
            "No unknown game is inferred.",
            "Canonical On-Court Record", "Canonical Game History",
            "1,461–1,265",
        ):
            self.assertIn(expected, actual["markup"])
        self.assertEqual(actual["markup"].count("Historical accounting uncertainty"), 1)
        self.assertNotIn("Complete Game History", actual["markup"])
        self.assertTrue(actual["unchanged"])
        candidate = git("rev-parse", "HEAD").decode().strip()
        blob = git("rev-parse", "HEAD:" + ASSET).decode().strip()
        self.assertEqual(git("show", "HEAD:" + ASSET).decode(), self.html)
        plan = presentation_refresh_tree_plan(
            ROOT, sealed_commit_sha=SEALED_G, repair_main_sha=candidate,
            expected_sealed_tree_sha=SEALED_TREE, expected_asset_blob_sha=blob,
        )
        tree = plan["candidate_tree_sha"]
        self.assertEqual(plan["allowed_changed_paths"], [ASSET])
        self.assertEqual(git("diff", "--name-only", SEALED_G, tree).decode().strip(), ASSET)
        self.assertEqual(git("rev-parse", tree + ":" + TEAM).decode().strip(), TEAM_BLOB)
        print("EXACT_FRESNO_TERMINAL_ACCOUNTING_REHEARSAL=PASS", tree,
              "29 institutional; 28 identified-source; 27 canonical; 2726 unchanged games")


if __name__ == "__main__":
    unittest.main()
