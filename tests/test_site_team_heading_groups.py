"""Regression coverage for the shared school-page heading groups."""
from __future__ import annotations

import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = (ROOT / "site/index.html").read_text(encoding="utf-8")


def function_source(name):
    start = SITE.index(f"function {name}(")
    end = SITE.index("\nfunction ", start + 1)
    return SITE[start:end]


class TeamHeadingTests(unittest.TestCase):
    def test_shared_renderer_and_responsive_hooks(self):
        self.assertIn('${teamLogo(key)}<div class="team-heading">', SITE)
        self.assertIn("flex-wrap:wrap", SITE.split(".team-heading h1,.team-heading .team-meta{", 1)[1].split("}", 1)[0])
        self.assertIn("max-width:100%;overflow-wrap:anywhere", SITE.split(".team-heading-part{", 1)[1].split("}", 1)[0])
        self.assertIn(".team-meta.is-wrapped .team-meta-dates::before{visibility:hidden}", SITE)
        self.assertEqual(SITE.count("fitTeamHeaderGroups();"), 3)

    @unittest.skipUnless(shutil.which("node"), "Node.js unavailable")
    def test_actual_heading_renderer_and_separator(self):
        js = "\n".join(function_source(name) for name in (
            "esc", "formatSinceSeason", "teamHistoryLabel",
            "fitTeamHeaderGroups",
        ))
        heading = SITE.split('class="team-head">${teamLogo(key)}', 1)[1].split('</div></section><div class="metrics">', 1)[0]
        js += "\nfunction teamHeadingMarkup(team) { return `" + heading + "`; }\n"
        js += """
const assert = require("node:assert/strict");
const teams = JSON.parse(process.argv[1]);
for (const team of teams) {
  const html = teamHeadingMarkup(team);
  assert(html.includes('<span class="team-heading-part">' + esc(team.name) + '</span>'));
  if (team.nickname) {
    assert(html.includes(' <span class="team-heading-part">' + esc(team.nickname) + '</span>'));
  }
  assert(html.includes('team-meta-location">' + esc(team.conference) + ' • ' + esc(team.location || "Location not listed") + '</span>'));
  assert(html.includes('team-meta-dates">' + esc(teamHistoryLabel(team)) + '</span>'));
}
let wrapped, dateTop = 10;
const meta = {
  querySelector(selector) {
    return {getBoundingClientRect: () => ({top: selector === ".team-meta-location" ? 10 : dateTop})};
  },
  classList: {toggle(name, value) { assert.equal(name, "is-wrapped"); wrapped = value; }}
};
global.document = {querySelector: () => meta};
fitTeamHeaderGroups();
assert.equal(wrapped, false);
dateTop = 30;
fitTeamHeaderGroups();
assert.equal(wrapped, true);
dateTop = 10;
fitTeamHeaderGroups();
assert.equal(wrapped, false);
global.document = {querySelector: () => null};
fitTeamHeaderGroups();
"""
        programs = json.loads((ROOT / "site/data/programs.json").read_text(encoding="utf-8"))["programs"]
        teams = [{
            "name": p["display_name"] or p["program_name"],
            "nickname": p.get("nickname") or "",
            "conference": (p.get("current_conference") or {}).get("conference_name") or "Independent",
            "location": ", ".join(filter(None, (p.get("city"), p.get("state")))),
            "primary": p.get("primary_hex") or "#334155",
            "publishedHistoryStartSeason": p.get("published_history_start_season") or p.get("history_start_season") or "",
            "d1SinceSeason": p.get("d1_since_season") or "",
            "historyCoverageStatus": p.get("history_coverage_status") or "",
        } for p in programs]
        teams.append({"name": "A & B", "nickname": "", "conference": "Independent", "location": "", "primary": "#123456", "publishedHistoryStartSeason": "1950-1951", "historyCoverageStatus": "LEGACY_TOP_LEVEL_ONLY"})
        subprocess.run(["node", "-e", js, json.dumps(teams)], check=True,
                       capture_output=True, text=True, timeout=20)


if __name__ == "__main__":
    unittest.main()
