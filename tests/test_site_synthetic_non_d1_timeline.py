"""Website-only synthetic Non-D1 display and exact sealed Hawai‘i rehearsal.

This test never changes historical memberships, canonical games or public JSON.
It constructs the G + one-site-file candidate inside a disposable Git index.
"""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SITE = (ROOT / "site/index.html").read_text(encoding="utf-8")
SEALED_G = "0730d706a3084cbcd4647584052ad61ace040eb2"
SEALED_TEAM_SHA256 = "c005a41b133be141c7a9116580304a37d6bfcb7a111c515acefd1ea27a268b67"

START = "function conferenceTimelineDisplayHistory(history) {"
DISPLAY_START = "function conferenceTimelineDisplayName(key, membership) {"
MARKUP_END = "\nfunction teamView(key) {"
PROJECT_START = "function projectCurrentConferenceHistory(history, team, referenceSeason) {"
PROJECT_END = "\nfunction normalizeProgram(program) {"
assert SITE.count(START) == SITE.count(DISPLAY_START) == SITE.count(MARKUP_END) == 1
assert SITE.count(PROJECT_START) == SITE.count(PROJECT_END) == 1
TIMELINE = SITE[SITE.index(START):SITE.index(MARKUP_END)]
PROJECTOR = SITE[SITE.index(PROJECT_START):SITE.index(PROJECT_END)]
NEW_LOOKUP = "  const displayHistory = conferenceTimelineDisplayHistory(history);"
OLD_LOOKUP = "  const history = DB.conferenceHistory[key] || [];"
assert SITE.count(NEW_LOOKUP) == 1

JS = (
    'const cases = JSON.parse(require("fs").readFileSync(0, "utf8"));\n'
    'const DB = {teams: {test: {primary: "#116644"}}, '
    'conferenceHistory: {}, conferenceNames: {}};\n'
    'function displayConferenceName(key, name) {return name || key || "Conference";}\n'
    'function esc(x) {return String(x ?? "");}\n'
    + PROJECTOR + "\n" + TIMELINE + "\n"
    + 'const output = cases.map(item => {\n'
    + '  const source = item.history;\n'
    + '  const original = JSON.stringify(source);\n'
    + '  const history = item.project ? projectCurrentConferenceHistory(source, '
      '{currentConferenceKey: "mountain-west", '
      'currentConferenceName: "Mountain West"}, "2026-2027") : source;\n'
    + '  DB.conferenceHistory.test = history;\n'
    + '  const displayed = conferenceTimelineDisplayHistory(history);\n'
    + '  const markup = conferenceHistoryMarkup("test");\n'
    + '  return {displayed, markup, unchanged: JSON.stringify(source) === original};\n'
    + '});\n'
    + 'process.stdout.write(JSON.stringify(output));\n'
)


def synthetic(start, end):
    return {
        "start_season": start, "end_season": end,
        "conference_key": "", "conference_name": "Non-D1",
        "membership_type": "classification",
        "classification": "NON_D1_CLASSIFICATION",
    }


def affiliated(key, name, start, end):
    return {
        "start_season": start, "end_season": end,
        "conference_key": key, "conference_name": name,
        "membership_type": "conference",
    }


def render(cases):
    result = subprocess.run(
        ["node", "-e", JS], input=json.dumps(cases), text=True,
        capture_output=True, check=True,
    )
    return json.loads(result.stdout)


def git(*args, input=None, env=None):
    return subprocess.run(
        ["git", "-C", str(ROOT), *args], input=input,
        capture_output=True, check=True, env=env,
    ).stdout


@unittest.skipUnless(shutil.which("node"), "Node.js is required to execute the real site JS")
class SyntheticNonD1TimelineTests(unittest.TestCase):
    def test_world_war_ii_hiatus_is_one_display_era_on_desktop_and_mobile(self):
        source = [
            synthetic("1921-1922", "1941-1942"),
            synthetic("1946-1947", "1969-1970"),
            affiliated("independent", "Independent", "1970-1971", "1978-1979"),
        ]
        result = render([{"history": source}])[0]
        self.assertTrue(result["unchanged"])
        self.assertEqual(source[0]["end_season"], "1941-1942")
        self.assertEqual(len(result["displayed"]), 2)
        self.assertEqual(result["displayed"][0]["start_season"], "1921-1922")
        self.assertEqual(result["displayed"][0]["end_season"], "1969-1970")
        self.assertEqual(
            result["markup"].count('<div class="conference-era-name">Non-D1</div>'), 1
        )
        self.assertEqual(
            result["markup"].count('<div class="conference-era-mobile-name">Non-D1</div>'), 1
        )
        for markup_class in ("conference-era-seasons", "conference-era-mobile-seasons"):
            self.assertIn(f'<div class="{markup_class}">1921-1970</div>', result["markup"])
        self.assertNotIn("1921-1942", result["markup"])
        self.assertNotIn("1946-1970", result["markup"])
        self.assertIn("Independent", result["markup"])

    def test_real_affiliations_and_renaming_boundaries_are_not_collapsed(self):
        prior = synthetic("1921-1922", "1941-1942")
        later = synthetic("1946-1947", "1969-1970")
        cases = [
            [prior, affiliated("independent", "Independent", "1942-1943", "1945-1946"), later],
            [prior, affiliated("wac", "WAC", "1942-1943", "1945-1946"), later],
            [prior, {**later, "classification": "OTHER_CLASSIFICATION"}],
            [prior, {**later, "membership_type": "conference"}],
            [prior, {**later, "conference_key": "some-real-conference"}],
            [prior, {**later, "conference_name": "Different historical category"}],
            [prior, {**later, "start_season": "1940-1941"}],
            [prior, {**later, "start_season": ""}],
            [
                affiliated("midwestern-city", "Midwestern City Conference",
                           "1980-1981", "1981-1982"),
                affiliated("midwestern-collegiate", "Midwestern Collegiate Conference",
                           "1982-1983", "1983-1984"),
            ],
        ]
        for case, result in zip(cases, render([{"history": x} for x in cases])):
            with self.subTest(history=case):
                self.assertTrue(result["unchanged"])
                self.assertEqual(result["displayed"], case)
        self.assertEqual(
            render([{"history": [prior, later]}])[0]["displayed"][0]["end_season"],
            "1969-1970",
        )

    def test_guarded_conference_card_text_preserves_distinct_eras_and_source(self):
        # Execute the actual markup, not just the patch-selection helper.
        # Inject only a synthetic test stanza; do not edit any public data.
        source = [
            affiliated("midwestern-city", "Midwestern City Conference",
                       "1980-1981", "1981-1982"),
            affiliated("midwestern-collegiate", "Midwestern Collegiate Conference",
                       "1982-1983", "1983-1984"),
        ]
        begin = "/* CARD_PRESENTATION_CONFIG_BEGIN */"
        end = "/* CARD_PRESENTATION_CONFIG_END */"
        self.assertEqual(JS.count(begin), 1)
        self.assertEqual(JS.count(end), 1)
        before, rest = JS.split(begin)
        raw, after = rest.split(end)
        config = json.loads(raw)
        config["programs"]["test"] = {"conference": [{
            "expected": ["midwestern-city", "1980-1981", "1981-1982",
                         "Midwestern City Conference", "conference"],
            "name": "Midwestern City (display)", "years": "1980–1982",
        }]}
        candidate = before + begin + json.dumps(config) + end + after
        def run(history):
            result = subprocess.run(
                ["node", "-e", candidate], input=json.dumps([{"history": history}]),
                text=True, capture_output=True, check=True,
            )
            return json.loads(result.stdout)[0]
        normal = run(source)
        self.assertTrue(normal["unchanged"])
        self.assertEqual(normal["displayed"], source)
        for cls in ("conference-era-name", "conference-era-mobile-name"):
            self.assertEqual(normal["markup"].count(
                f'<div class="{cls}">Midwestern City (display)</div>'), 1)
            self.assertEqual(normal["markup"].count(
                f'<div class="{cls}">Midwestern Collegiate Conference</div>'), 1)
        self.assertEqual(normal["markup"].count("1980–1982"), 2)
        # A mismatched accepted membership must fail closed to original markup.
        drift = [{**source[0], "end_season": "1980-1981"}, source[1]]
        rejected = run(drift)
        self.assertTrue(rejected["unchanged"])
        self.assertEqual(rejected["displayed"], drift)
        self.assertEqual(rejected["markup"], render([{"history": drift}])[0]["markup"])

    def test_exact_sealed_hawaii_public_json_and_one_file_successor_tree(self):
        # The exact sealed G is fetched by full-depth GitHub PR CI. Fail closed
        # if this immutable public JSON is missing rather than testing invented data.
        if subprocess.run(
            ["git", "-C", str(ROOT), "cat-file", "-e", f"{SEALED_G}^{{commit}}"],
            capture_output=True,
        ).returncode:
            self.skipTest("sealed Hawai‘i G object is not present in this isolated replay")
        raw = git("show", f"{SEALED_G}:site/data/teams/hawai-i.json")
        self.assertEqual(hashlib.sha256(raw).hexdigest(), SEALED_TEAM_SHA256)
        document = json.loads(raw)
        source = document["conference_history"]
        pre_d1 = [x for x in source if x.get("classification") == "NON_D1_CLASSIFICATION"]
        self.assertEqual(
            [(x["start_season"], x["end_season"]) for x in pre_d1],
            [("1921-1922", "1941-1942"), ("1946-1947", "1969-1970")],
        )
        rendered = render([{"history": source, "project": True}])[0]
        self.assertTrue(rendered["unchanged"])
        self.assertEqual(len(rendered["displayed"]), len(source))
        self.assertEqual(
            [(x["start_season"], x["end_season"]) for x in
             rendered["displayed"] if x.get("classification") == "NON_D1_CLASSIFICATION"],
            [("1921-1922", "1969-1970")],
        )
        for name_class in ("conference-era-name", "conference-era-mobile-name"):
            self.assertEqual(
                rendered["markup"].count(f'<div class="{name_class}">Non-D1</div>'), 1,
            )
        self.assertIn("1921-1970", rendered["markup"])
        for name in ("Independent", "Big West", "Mountain West"):
            self.assertIn(name, rendered["markup"])
        self.assertEqual(
            [row["conference_key"] for row in rendered["displayed"]
             if row.get("conference_key") == "wac"], ["wac"],
        )

        # Reconstruct G+C from actual G index/tree, no school-ref write,
        # and prove the changed path population is only site/index.html.
        original_site = git("show", f"{SEALED_G}:site/index.html").decode("utf-8")
        # Reverse the exact later grouping-only renderer delta before reversing
        # earlier presentation changes. No arbitrary function substitution:
        # every byte of the recognized grouping block must match.
        grouping_block = "  // Display-only grouping of consecutive stints of exactly the same primary\n  // membership, separated solely by seasons with no published team activity.\n  // Never bridge a gap in the data or merge different conference identities.\n  // Explicit per-row display patches retain their existing contract.\n  const groups = [];\n  const seasons = DB.seasons?.[key];\n  const patched = cardPresentationConfig().programs[key]?.conference;\n  const seasonStart = value => {\n    const match = String(value || \"\").match(/^(\\d{4})-(\\d{4})$/);\n    return match && Number(match[2]) === Number(match[1]) + 1 ? Number(match[1]) : null;\n  };\n  const active = Array.isArray(seasons) && seasons.length\n    ? seasons.map(row => seasonStart(row.season_label)) : [];\n  const compact = value => String(value).replace(/^(\\d{4})-\\d{2}(\\d{2})$/, \"$1-$2\");\n  const range = membership => `${compact(membership.start_season)}–${membership.end_season ? compact(membership.end_season) : \"Present\"}`;\n  for (let i = 0; i < displayHistory.length; i += 1) {\n    const membership = displayHistory[i];\n    const row = cardRows[i];\n    const group = groups[groups.length - 1];\n    const prior = group?.last;\n    const priorEnd = seasonStart(prior?.end_season);\n    const start = seasonStart(membership.start_season);\n    const canGroup = !patched?.length && prior && active.length && active.every(year => year !== null)\n      && membership.conference_key && membership.conference_key === prior.conference_key\n      && membership.membership_type === \"primary\" && prior.membership_type === \"primary\"\n      && !membership.classification && !prior.classification\n      && membership.conference_name === prior.conference_name && row.name === group.name\n      && priorEnd !== null && start !== null && start > priorEnd + 1\n      && active.includes(priorEnd) && active.includes(start)\n      && !active.some(year => year > priorEnd && year < start);\n    if (canGroup) {\n      group.ranges.push(range(membership));\n      group.years = group.ranges.join(\", \");\n      group.last = membership;\n      group.current = !membership.end_season;\n    } else {\n      groups.push({name: row.name, years: row.years, ranges: [range(membership)],\n        last: membership, current: !membership.end_season});\n    }\n  }\n  const desktop = groups.map(row => {\n    const current = row.current;\n    const name = row.name;\n    return `<div class=\"conference-era${current ? \" current\" : \"\"}\" style=\"--team:${team.primary}\"><div class=\"conference-era-name\">${esc(name)}</div><div class=\"conference-era-seasons\">${esc(row.years)}</div><div class=\"conference-era-dot\" aria-hidden=\"true\"></div></div>`;\n  }).join(\"\");\n\n  const mobile = groups.map(row => {\n    const current = row.current;\n    const name = row.name;\n    return `<div class=\"conference-era-mobile${current ? \" current\" : \"\"}\" style=\"--team:${team.primary}\"><div class=\"conference-era-mobile-name\">${esc(name)}</div><div class=\"conference-era-mobile-seasons\">${esc(row.years)}</div></div>`;\n  }).join(\"\");\n\n"
        pre_grouping_block = "  const desktop = displayHistory.map((membership, index) => {\n    const current = !membership.end_season;\n    const name = cardRows[index].name;\n    return `<div class=\"conference-era${current ? \" current\" : \"\"}\" style=\"--team:${team.primary}\"><div class=\"conference-era-name\">${esc(name)}</div><div class=\"conference-era-seasons\">${esc(cardRows[index].years)}</div><div class=\"conference-era-dot\" aria-hidden=\"true\"></div></div>`;\n  }).join(\"\");\n\n  const mobile = displayHistory.map((membership, index) => {\n    const current = !membership.end_season;\n    const name = cardRows[index].name;\n    return `<div class=\"conference-era-mobile${current ? \" current\" : \"\"}\" style=\"--team:${team.primary}\"><div class=\"conference-era-mobile-name\">${esc(name)}</div><div class=\"conference-era-mobile-seasons\">${esc(cardRows[index].years)}</div></div>`;\n  }).join(\"\");\n\n"
        self.assertEqual(SITE.count(grouping_block), 1)
        ungrouped = SITE.replace(grouping_block, pre_grouping_block, 1)
        merge_begin = SITE.index("// Consecutive synthetic Non-D1 blocks describe one classification era, even")
        merge_end = SITE.index(DISPLAY_START)
        insertion = SITE[merge_begin:merge_end]
        restored = ungrouped.replace(insertion, "", 1).replace(
            "  const displayHistory = conferenceTimelineDisplayHistory(history);\n", "", 1
        ).replace(
            "conferenceTimelineDisplayNames(key, displayHistory)",
            "conferenceTimelineDisplayNames(key, history)", 1
        ).replace(
            "const desktop = displayHistory.map(",
            "const desktop = history.map(", 1
        ).replace(
            "const mobile = displayHistory.map(",
            "const mobile = history.map(", 1
        )
        # Independently reverse ONLY the known declarative card hook, just
        # as above we reverse the earlier Non-D1 display patch. Preserve the
        # exact sealed G function comparison; unknown changes still fail.
        self.assertEqual(restored.count(
            "  const cardRows = guardedConferenceCardPresentation(key, displayHistory, displayNames);\n"
        ), 1)
        self.assertEqual(restored.count("    const name = cardRows[index].name;"), 2)
        self.assertEqual(restored.count("esc(cardRows[index].years)"), 2)
        restored = restored.replace(
            "  const cardRows = guardedConferenceCardPresentation(key, displayHistory, displayNames);\n",
            "", 1,
        ).replace(
            "    const name = cardRows[index].name;",
            "    const name = displayNames[index];", 2,
        ).replace(
            "esc(cardRows[index].years)",
            "esc(conferenceMembershipYearRange(membership))", 2,
        )
        # The sealed G comparison is limited to the exact original conference
        # display functions. Later website-only additions (such as arena and
        # head-to-head history cards) legitimately change other HTML/JS and
        # must not invalidate this historical sealed-source invariant.
        def original_function(page, name):
            marker = f"function {name}("
            first = page.index(marker)
            return page[first:page.index("\n}\n", first) + 2]

        for function_name in (
            "projectCurrentConferenceHistory",
            "conferenceTimelineDisplayName",
            "conferenceTimelineDisplayNames",
            "conferenceHistoryMarkup",
        ):
            self.assertEqual(
                original_function(restored, function_name),
                original_function(original_site, function_name),
                function_name,
            )

        with tempfile.TemporaryDirectory(prefix="hawaii-site-gc-") as tmp:
            env = dict(os.environ, GIT_INDEX_FILE=str(Path(tmp) / "candidate-index"))
            git("read-tree", SEALED_G, env=env)
            blob = git("hash-object", "-w", "--stdin",
                       input=SITE.encode("utf-8")).decode().strip()
            git("update-index", "--add", "--cacheinfo",
                f"100644,{blob},site/index.html", env=env)
            candidate_tree = git("write-tree", env=env).decode().strip()
            paths = git("diff-tree", "-r", "--name-only",
                        SEALED_G, candidate_tree).decode().splitlines()
            self.assertEqual(paths, ["site/index.html"])
            self.assertEqual(
                git("show", f"{candidate_tree}:site/data/teams/hawai-i.json"), raw,
            )


if __name__ == "__main__":
    unittest.main()
