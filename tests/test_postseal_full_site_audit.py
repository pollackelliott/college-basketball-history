"""Generated-history audit uses the permanent CSV resolver without mutating JSON."""
import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from audit_postseal_full_site import resolved_history_key, conference_records, same_conference_matchups

class GeneratedHistoryAuditTests(unittest.TestCase):
    def test_current_null_endpoint_and_historical_gap(self):
        rows = [
            {"conference_key":"metro","start_season":"1975-1976","end_season":"1984-1985"},
            {"conference_key":"metro","start_season":"1989-1990","end_season":"1994-1995"},
            {"conference_key":"american","start_season":"2014-2015","end_season":None},
        ]
        original = copy.deepcopy(rows)
        self.assertEqual(resolved_history_key(rows,"2025-2026"),"american")
        self.assertEqual(resolved_history_key(rows,"1990-1991"),"metro")
        self.assertIsNone(resolved_history_key(rows,"1986-1987"))
        self.assertEqual(rows, original)

    def test_records_and_reciprocal_current_membership(self):
        rows = [{"conference_key":"american","start_season":"2014-2015","end_season":None}]
        team = {"conference_history":rows,"games":[
            {"season_label":"2025-2026","opponent_key":"other","result":"W","game_type":"REGULAR_SEASON"}]}
        self.assertEqual(conference_records(team),{"american":{"W":1}})
        self.assertEqual(same_conference_matchups(team,{"other":{"conference_history":rows}}),
                         {"american":{"REGULAR_SEASON:W":1}})
