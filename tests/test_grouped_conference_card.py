"""Actual renderer behavior: never rewrite conference membership or bridge active gaps."""
import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from audit_postseal_scope_publication import render

HTML = (ROOT / "site/index.html").read_text()
META = {"primary":"#006747", "publishedHistoryStartSeason":"1905-1906",
        "historyCoverageStatus":"COMPLETE_INSTITUTIONAL", "d1SinceSeason":"1905-1906"}
TEAM = {"program":{"program_key":"example-school"},
        "conference_names":{"historical-metro":"Metro", "another-metro":"Metro"},
        "seasons":[{"season_label":s,"games":10} for s in
                   ("1975-1976","1984-1985","1989-1990","1994-1995")]}

def membership(key, start, end, name="Metro", kind="primary"):
    return {"conference_key":key, "conference_name":name, "start_season":start,
            "end_season":end, "membership_type":kind}

HISTORY = [membership("historical-metro","1975-1976","1984-1985"),
           membership("historical-metro","1989-1990","1994-1995")]

class GroupedConferenceCardTests(unittest.TestCase):
    def test_same_identity_nonplaying_gap_groups_both_views(self):
        before = copy.deepcopy(HISTORY)
        result = render(HTML, TEAM, HISTORY, META)
        self.assertTrue(result["unchanged"])
        self.assertEqual(HISTORY, before)
        self.assertEqual(result["title"], "SINCE 1905-06")
        self.assertEqual(result["markup"].count(">Metro</div>"), 2)
        self.assertEqual(result["markup"].count("1975-76–1984-85, 1989-90–1994-95"), 2)

    def test_active_gap_blocks_grouping(self):
        active = TEAM["seasons"] + [{"season_label":"1986-1987","games":1}]
        result = render(HTML, TEAM, HISTORY, META, seasons=active)
        self.assertEqual(result["markup"].count(">Metro</div>"), 4)
        self.assertTrue(result["unchanged"])

    def test_same_display_name_different_key_remains_distinct(self):
        history = copy.deepcopy(HISTORY)
        history[1]["conference_key"] = "another-metro"
        result = render(HTML, TEAM, history, META)
        self.assertEqual(result["markup"].count(">Metro</div>"), 4)

    def test_same_key_different_historical_name_remains_distinct(self):
        history = copy.deepcopy(HISTORY)
        history[1]["conference_name"] = "Renamed Metro"
        result = render(HTML, TEAM, history, META)
        self.assertEqual(result["markup"].count(">Metro</div>"), 2)
        self.assertEqual(result["markup"].count(">Renamed Metro</div>"), 2)

    def test_missing_season_evidence_does_not_group(self):
        result = render(HTML, TEAM, HISTORY, META, seasons=[])
        self.assertEqual(result["markup"].count(">Metro</div>"), 4)

    def test_intervening_membership_does_not_group(self):
        history = [HISTORY[0], membership("independent","1985-1986","1988-1989",
                                        name="Independent",kind="independent"), HISTORY[1]]
        result = render(HTML, TEAM, history, META)
        self.assertEqual(result["markup"].count(">Metro</div>"), 4)
        self.assertEqual(result["markup"].count(">Independent</div>"), 2)
