"""Composition uses the existing permanent audit and exact successor verifier."""
import copy
import json
import unittest

import research_stage1_aggregate_coverage as agg
import research_stage1_early_history_uncertainty as unc
from test_research_stage1_aggregate_coverage import AggregateCoverageTests


class ComposedCoverageTests(AggregateCoverageTests):
    # Reuse original fixture, but do not inherit standalone tests under changed state.
    def setUp(self):
        super().setUp()
        rows = agg.as_csv(self.members["structured-stage1-ledger.csv"])
        rows[0]["played_result"] = ""
        self.members["structured-stage1-ledger.csv"] = agg.csv_bytes(rows)
        census = agg.as_csv(self.members["season-census.csv"])
        census[0]["known_played_wins"] = "0"
        census[0]["identified_unknown_results"] = "1"
        for row in census:
            row.setdefault("identified_unknown_results", "0")
            row["observed_games"] = row["accepted_or_identified_rows"]
        census.append({k: "" for k in census[0]})
        census[-1].update(season_label="1918-19", observed_games="0",
                          accepted_or_identified_rows="0", known_played_wins="0",
                          known_played_losses="0", identified_unknown_results="0")
        self.members["season-census.csv"] = agg.csv_bytes(census)
        blockers = json.loads(self.members["blocking-residuals.json"])
        blockers.extend([
            {"blocker_id": "A", "class": "FOUNDING_SEASON_COVERAGE_UNQUANTIFIED", "season": "1918-19"},
            {"blocker_id": "B", "class": "IDENTIFIED_GAME_RESULT_UNRESOLVED",
             "season": "1919-20", "research_game_id": "A"},
        ])
        self.members["blocking-residuals.json"] = agg.json_bytes(blockers)
        status = json.loads(self.members["stage1-status.json"])
        status.update(blocking_residual_count=3, stage2_authorized=False)
        self.members["stage1-status.json"] = agg.json_bytes(status)
        evidence = json.loads(self.members[agg.SOURCE_MEMBER])["systematic_evidence_checked"]
        self.metadata = {"schema_version":1, "school_key":"example", "research_base_sha":"a"*40,
             "identified_game_count":3, "known_result_game_count":2,
             "known_result_wins":1, "known_result_losses":1, "known_result_ties":0,
             "class_a":[{"season":"1918-19","program_inception_season":"1918-19",
                         "founding_era_end_season":"1919-20","source_state":"NO_RECORD",
                         "source_note":"No Record", "explicit_missing_game_count":None,
                         "zero_competitive_games_established":False,"competitive_game_count_established":False,
                         "research_exhausted":True,"systematic_evidence_checked":evidence,
                         "observed_identified_game_ids":[]}],
             "class_b":[{"research_game_id":"A","opponent_literal":"Alumni",
                         "competitive_inclusion":True,"game_type":"REGULAR_SEASON",
                         "direct_score_or_result_evidence_present":False,
                         "aggregate_result_allocation_used":False,"research_exhausted":True,
                         "systematic_evidence_checked":evidence}]}
        self.original = copy.deepcopy(self.members)
        self.prepare_composed()

    def write_parent(self):
        members = self.members.copy()
        members["stage1-manifest.json"] = agg.json_bytes({
            "game_rows":3,"research_base_sha":"a"*40,
            "blocking_residuals":len(json.loads(members["blocking-residuals.json"])),
            "members":{n:{"size":len(b),"sha256":agg.digest(b)} for n,b in members.items()}})
        self.parent_sha = agg.serialize_zip(members,self.parent)

    def prepare_composed(self, mutate=None):
        self.members = copy.deepcopy(self.original)
        self.write_parent()
        original_sha, original_raw = self.parent_sha, self.parent.read_bytes()
        self.metadata["parent_checkpoint_sha256"] = original_sha
        self.members[unc.COMPOSITION_PARENT] = original_raw
        self.members[unc.COMPOSITION] = agg.json_bytes({"schema_version":1,"school_key":"example",
            "research_base_sha":"a"*40,"predecessor_sha256":original_sha,
            "aggregate_blocker_ids":["BLOCK-1"]})
        self.members[unc.METADATA] = agg.json_bytes(self.metadata)
        if mutate:
            mutate(self.members)
        self.write_parent()
        self.write_authority()
        registry=json.loads(self.registry.read_bytes())
        self.case=registry["cases"][0]
        self.case.update({"identified_ledger_sha256":agg.digest(self.members["structured-stage1-ledger.csv"]),
            "identified_rows":3,"identified_record":{"wins":0,"losses":1,"games":2,"unknown_results":1},
            "unidentified_record":{"games":2},"coverage_schema":agg.OVERLAP_SCHEMA,
            "identified_unknown_result_ids":["A"],
            "known_result_remainder":{"wins":2,"losses":1,"games":3}})
        self.registry.write_bytes(agg.json_bytes(registry))

    def test_composed_exact_replay(self):
        report=self.audit()
        self.assertEqual(report["status"],agg.ELIGIBLE,report["defects"])
        self.assertFalse(report["stage1_complete"])
        self.assertEqual(report["season_coverage"]["unidentified_record"],{"games":2})
        self.assertEqual(report["season_coverage"]["known_result_remainder"]["games"],3)
        self.audit_file.write_bytes(agg.json_bytes(report))
        audit_sha=agg.digest(self.audit_file.read_bytes())
        self.assertFalse(agg.closeout(self.parent,self.audit_file,self.closeout_file,
            parent_sha=self.parent_sha,audit_sha=audit_sha,registry=self.registry)["stage1_complete"])
        sha=agg.digest(self.closeout_file.read_bytes())
        verified=agg.verify_closeout(self.parent,self.closeout_file,self.audit_file,
            parent_sha=self.parent_sha,successor_sha=sha,audit_sha=audit_sha,registry=self.registry)
        self.assertEqual(verified["status"],agg.VERIFIED,verified["defects"])
        members,_=agg.read_zip(self.closeout_file,sha)
        for name in ("structured-stage1-ledger.csv","season-census.csv","research-log.md",unc.COMPOSITION_PARENT):
            self.assertEqual(members[name],self.members[name])
        self.assertIn(unc.AUTHORING_METADATA,members)
        self.assertIn(agg.AUTHORING_MEMBER,members)

    def test_composed_wrong_count_fails(self):
        registry=json.loads(self.registry.read_bytes())
        registry["cases"][0]["unidentified_record"]={"wins":1,"losses":1,"games":2}
        self.registry.write_bytes(agg.json_bytes(registry))
        self.assertEqual(self.audit()["status"],"FAIL")

    def test_composed_source_drift_fails(self):
        self.prepare_composed(lambda docs:docs.update({"research-log.md":b"changed"}))
        self.assertIn("COMPOSITION_INVALID:COMPOSITION_PREDECESSOR_MEMBER_DRIFT:research-log.md",
                      self.audit()["defects"])

    def test_composed_missing_class_b_fails(self):
        self.metadata["class_b"]=[]
        self.prepare_composed()
        self.assertEqual(self.audit()["status"],"FAIL")

    def test_composed_exhaustion_required(self):
        self.metadata["class_a"][0]["research_exhausted"]=False
        self.prepare_composed()
        self.assertEqual(self.audit()["status"],"FAIL")


# The original standalone fixture's tests run in its own class, not in the
# composed fixture, whose expected authority shape and blocker count differ.
for _name in list(vars(AggregateCoverageTests)):
    if _name.startswith("test_"):
        setattr(ComposedCoverageTests,_name,None)
# unittest discovers names by callable attribute.
