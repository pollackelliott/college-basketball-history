"""Presentation-only regression checks for conference labels and team section order."""
import csv
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SITE = (ROOT / "site" / "index.html").read_text(encoding="utf-8")


def conference_label_overrides():
    match = re.search(
        r"const CONFERENCE_DISPLAY_ABBREVIATIONS = Object\.freeze\(\{(.*?)\}\);",
        SITE, re.DOTALL,
    )
    if not match:
        raise AssertionError("Missing website-only conference display override map")
    return dict(re.findall(r'"([^"]+)": "([^"]+)"', match.group(1)))


class SitePresentationTests(unittest.TestCase):
    def test_historical_conference_abbreviations_are_explicitly_keyed(self):
        expected = {
            "siaa": "SIAA",
            "eastern-intercollegiate-conference": "EIC",
            "eastern-collegiate-basketball-league": "ECBL",
            "aawu": "AAWU",
            "kiac": "KIAC",
            "midwestern-city": "MCC",
            "midwestern-collegiate": "MCC",
        }
        self.assertEqual(
            conference_label_overrides(),
            {**expected, "metropolitan-collegiate-conference": "Metropolitan"},
        )
        with (ROOT / "data" / "reference" / "conferences.csv").open(
            encoding="utf-8", newline=""
        ) as handle:
            registry = {row["conference_key"]: row for row in csv.DictReader(handle)}
        for key, abbreviation in expected.items():
            with self.subTest(conference=key):
                self.assertIn(key, registry)
                self.assertEqual(registry[key]["tournament_label"], abbreviation)
        # Historical conference identity and full-name provenance remain in data.
        self.assertEqual(
            registry["siaa"]["conference_name"],
            "Southern Intercollegiate Athletic Association",
        )

    def test_display_override_is_used_across_web_sections(self):
        self.assertIn(
            "return displayConferenceName(conference?.conference_key, conference?.conference_name);",
            SITE,
        )
        for part in (
            "function conferenceName(conference)",
            "function fullConferenceTournamentLabel(game, teamKey)",
            "function mobileConferenceTournamentLabel(game, teamKey)",
            "function conferenceTimelineDisplayName(key, membership)",
        ):
            self.assertIn(part, SITE)
        full = SITE.split("function fullConferenceTournamentLabel(", 1)[1].split(
            "\nfunction ", 1
        )[0]
        mobile = SITE.split("function mobileConferenceTournamentLabel(", 1)[1].split(
            "\nfunction ", 1
        )[0]
        timeline = SITE.split("function conferenceTimelineDisplayName(", 1)[1].split(
            "\nfunction ", 1
        )[0]
        for block in (full, mobile, timeline):
            self.assertIn("displayConferenceName(", block)

    def test_timeline_preserves_distinct_adjacent_renaming_eras(self):
        helper = SITE.split(
            "function conferenceTimelineDisplayNames(key, history) {", 1
        )[1].split("\nfunction ", 1)[0]
        for snippet in (
            "const candidateNames = history.map((membership) => (",
            "candidateNames[index - 1] === candidateNames[index]",
            "previousHistoricalName !== currentHistoricalName",
            "renderedNames[index - 1] = previousHistoricalName;",
            "renderedNames[index] = currentHistoricalName;",
        ):
            with self.subTest(snippet=snippet):
                self.assertIn(snippet, helper)

        timeline = SITE.split("function conferenceHistoryMarkup(key) {", 1)[1].split(
            "\nfunction ", 1
        )[0]
        self.assertIn(
            "const history = DB.conferenceHistory[key] || [];",
            timeline,
        )
        self.assertIn(
            "const displayHistory = conferenceTimelineDisplayHistory(history);",
            timeline,
        )
        self.assertIn(
            "const displayNames = conferenceTimelineDisplayNames(key, displayHistory);",
            timeline,
        )
        self.assertIn(
            "const desktop = groups.map(",
            timeline,
        )
        self.assertIn(
            "const mobile = groups.map(",
            timeline,
        )
        # The guarded display overlay consumes the existing distinct-era
        # names and cannot alter membership identity or collapse rows.
        self.assertEqual(timeline.count(
            "const cardRows = guardedConferenceCardPresentation(key, displayHistory, displayNames);"
        ), 1)
        self.assertEqual(timeline.count("const name = row.name;"), 2)
        self.assertEqual(timeline.count("esc(row.years)"), 2)
        self.assertIn("membership.conference_key === prior.conference_key", timeline)
        self.assertIn("membership.conference_name === prior.conference_name", timeline)
        self.assertIn("!active.some(year => year > priorEnd && year < start)", timeline)
        overlay = SITE.split(
            "function guardedConferenceCardPresentation(key, history, names) {", 1
        )[1].split("\nfunction ", 1)[0]
        self.assertIn("name: names[i], years: conferenceMembershipYearRange(membership)", overlay)
        self.assertIn('if (!Array.isArray(patches) || !patches.length) return base;', overlay)
        self.assertIn("const result = base.map(row => ({...row}));", overlay)

        expected_adjacent_eras = {
            "gonzaga": ("West Coast Athletic Conference", "WCC"),
            "long-island-university": ("ECAC Metro", "NEC"),
            "butler": (
                "Midwestern City Conference",
                "Midwestern Collegiate Conference",
            ),
            "xavier": (
                "Midwestern City Conference",
                "Midwestern Collegiate Conference",
            ),
        }
        for program_key, expected_pair in expected_adjacent_eras.items():
            with self.subTest(program=program_key):
                with (ROOT / "schools" / program_key / "conferences.csv").open(
                    encoding="utf-8", newline=""
                ) as handle:
                    rows = list(csv.DictReader(handle))
                adjacent_pairs = {
                    (rows[index - 1]["conference_name"], rows[index]["conference_name"])
                    for index in range(1, len(rows))
                }
                self.assertIn(expected_pair, adjacent_pairs)

        overrides = conference_label_overrides()
        self.assertEqual(overrides["midwestern-city"], "MCC")
        self.assertEqual(overrides["midwestern-collegiate"], "MCC")
        with (ROOT / "data" / "reference" / "conferences.csv").open(
            encoding="utf-8", newline=""
        ) as handle:
            registry = {row["conference_key"]: row for row in csv.DictReader(handle)}
        self.assertEqual(registry["wcc"]["conference_name"], "WCC")
        self.assertEqual(registry["nec"]["conference_name"], "NEC")

    def test_opponent_record_appears_before_complete_game_history(self):
        team = SITE.split("function teamView(key) {", 1)[1].split(
            "\nfunction toggleTeamFilters(", 1
        )[0]
        self.assertEqual(team.count('<div class="panel opponent-breakdown">'), 1)
        self.assertEqual(team.count('<div class="panel history-panel">'), 1)
        self.assertLess(
            team.index('<div class="panel opponent-breakdown">'),
            team.index('<div class="panel history-panel">'),
        )
        self.assertLess(
            team.index('id="opponentBreakdownBody"'),
            team.index('id="teamGamesTable"'),
        )
        self.assertIn("teamHistoryCardsMarkup(key)", team)
        wrapper = SITE.split("function teamHistoryCardsMarkup(key) {", 1)[1].split(
            "\nfunction ", 1
        )[0]
        self.assertIn("conferenceHistoryMarkup(key)", wrapper)
        self.assertIn("homeArenaHistoryMarkup(key)", wrapper)


if __name__ == "__main__":
    unittest.main()
