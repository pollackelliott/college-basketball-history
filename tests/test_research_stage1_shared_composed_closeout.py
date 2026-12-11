"""Exact v2 composition regressions; synthetic fixtures are not school authority."""
import copy
import json
import tempfile
import unittest
from pathlib import Path

import research_stage1_aggregate_coverage as agg
import research_stage1_early_history_uncertainty as unc
import research_stage1_early_accounting_closeout as acc
import publish_historical_season_coverage as publish


class SharedCompositionTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.parent = self.root / "parent.zip"
        self.candidate = self.root / "candidate.zip"
        self.registry = self.root / "early-aggregate-coverage-authorities.json"
        self.accounting_registry = self.root / "early-history-accounting-authorities.json"
        self.base = "a" * 40
        self.school = "example"
        self.owner = "https://github.com/example/repo/issues/1"
        self.sources = {
            "evidence/heading.txt": b"Institutional heading: 3 wins, 1 loss, 1 tie, 5 games.",
            "evidence/yearly.txt": b"Historical annual assertion: 1 win, 0 losses, 1 tie, 2 games.",
            "evidence/varsity.txt": b"1944-45 varsity team played the intercollegiate contest.",
            "evidence/excluded.txt": b"Opponent X participated; varsity status unresolved.",
        }
        def source(name, authority="target institutional"):
            return {"source_member": name, "member_sha256": agg.digest(self.sources[name]),
                    "source_citation": name, "literal_excerpt": self.sources[name].decode(),
                    "authority": authority}
        self.official = {"wins":3,"losses":1,"ties":1,"games":5}
        self.identified = {"wins":1,"losses":0,"ties":1,"games":2}
        self.entry = {
            "season":"1920-21", "accounting_schema":acc.ACCOUNTING_SCHEMA,
            "institutional_record":self.official, "identified_record":self.identified,
            "mechanical_delta":{"wins":2,"losses":1,"ties":0,"games":3},
            "blocker_ids":["C1","C2"], "competing_assertions":[
                {**source("evidence/heading.txt"),"record":self.official},
                {**source("evidence/yearly.txt"),"record":self.identified}],
            "research_disposition":"BOUNDED_SYSTEMATIC_RESEARCH_EXHAUSTED",
            "remaining_actionable_leads":[], "limits":"All available systematic sources checked.",
            "source_note":"Conflicting printed and detailed records.",
            "inferred_game_rows_or_result_allocations":False,
            "evidence_members":["evidence/heading.txt","evidence/yearly.txt"],
        }
        self.active = {"season":"1944-45","blocker_id":"ACTIVE",
            "varsity_eligibility_established":True,"competitive_game_count_established":False,
            "varsity_evidence":[source("evidence/varsity.txt")]}
        self.exclusion = {**source("evidence/excluded.txt"),"season":"1944-45","blocker_id":"EX",
            "candidate_id":"EXCLUDED-1","disposition":"OWNER_APPROVED_NONADMISSION_UNRESOLVED_VARSITY_ELIGIBILITY",
            "competitive_eligibility_established":False,"claims_game_never_played":False,
            "remaining_actionable_leads":[],"historical_basis":"Distinct candidate; eligibility unestablished."}
        self.checked = [
            {"source":"Target record book","authority":"target institutional","finding":"Annual and detailed assertions differ."},
            {"source":"Reciprocal results","authority":"reciprocal institutional","finding":"No additional recoverable identities."},
            {"source":"Contemporary archive","authority":"primary contemporary","finding":"Bounded remaining sources exhausted."}]
        self.rows = [
            self.row("A","1919-20","W","41","30"),
            self.row("B","1919-20","L","30","41"),
            self.row("C","1920-21","W","42","40"),
            self.row("D","1920-21","T","30","30"),
            self.row("E","1944-45","W","51","40")]
        self.blockers = [
            {"blocker_id":"AGG","class":"FOUNDING_SEASON_PARTIAL_ROW_IDENTIFICATION","season":"1919-20",
             "research_state":"RESEARCH_EXHAUSTED_SOURCE_COVERAGE","research_evidence_summary":"Bounded sources checked",
             "detail":{"identified_game_rows":2,"unidentified_game_rows":2}},
            {"blocker_id":"C1","class":acc.ACCOUNTING_BLOCKER,"season":"1920-21"},
            {"blocker_id":"C2","class":acc.ACCOUNTING_BLOCKER,"season":"1920-21"},
            {"blocker_id":"ACTIVE","class":acc.ACTIVE_BLOCKER,"season":"1944-45"},
            {"blocker_id":"EX","class":acc.EXCLUSION_BLOCKER,"season":"1944-45","research_game_id":"EXCLUDED-1"}]
        self.census = [
            self.census_row("1919-20",2,2,4,0,2,1,1,0),
            self.census_row("1920-21",3,1,5,1,2,1,0,1),
            self.census_row("1944-45","","","","",1,1,0,0)]
        self.class_a = [{"season":"1944-45","program_inception_season":"1918-19",
            "founding_era_end_season":"1920-21","active_season_scope":"OWNER_APPROVED_ACTIVE_VARSITY_V1",
            "varsity_eligibility_established":True,"varsity_evidence":self.active["varsity_evidence"],
            "source_state":"RECORD_UNAVAILABLE","source_note":"No annual record recovered.",
            "explicit_missing_game_count":None,"zero_competitive_games_established":False,
            "competitive_game_count_established":False,"research_exhausted":True,
            "systematic_evidence_checked":self.checked,"observed_identified_game_ids":["E"]}]

    @staticmethod
    def row(gid, season, result, team, opponent):
        return {"research_game_id":gid,"season_label":season,"opponent_literal":"Opponent "+gid,
                "game_type":"REGULAR_SEASON","game_inclusion":"INCLUDED","played_result":result,
                "team_score":team,"opponent_score":opponent,"raw_source_row":"Literal result",
                "source_citation":"Contemporary report"}
    @staticmethod
    def census_row(season, ow, ol, og, ot, n, w, l, t):
        return {"season_label":season,"source_aggregate_wins":str(ow),"source_aggregate_losses":str(ol),
                "source_aggregate_games":str(og),"source_aggregate_ties":str(ot),
                "accepted_or_identified_rows":str(n),"observed_games":str(n),
                "known_played_wins":str(w),"known_played_losses":str(l),"known_played_ties":str(t),
                "identified_unknown_results":"0"}

    def archive(self, docs, path):
        docs = dict(docs)
        docs["stage1-manifest.json"] = agg.json_bytes({
            "game_rows":len(self.rows),"research_base_sha":self.base,
            "blocking_residuals":len(self.blockers),
            "members":{n:{"size":len(b),"sha256":agg.digest(b)} for n,b in docs.items()}})
        return agg.serialize_zip(docs,path)

    def prepare(self, *, mutate=None, accounting_only=False):
        rows, census, blockers = self.rows, copy.deepcopy(self.census), copy.deepcopy(self.blockers)
        if accounting_only:
            blockers = [b for b in blockers if b["blocker_id"] != "AGG"]
            census[0].update(source_aggregate_wins="1",source_aggregate_losses="1",source_aggregate_games="2")
        self.blockers = blockers
        partition = {"aggregate": [] if accounting_only else ["AGG"], "accounting":["C1","C2"],
                     "unquantified":["ACTIVE"] if self.active else [],"unknown_result":[],
                     "eligibility_exclusion":["EX"] if self.exclusion else []}
        component = {"schema_version":1,"school_key":self.school,"research_base_sha":self.base,
                     "accounting_contradiction_seasons":[self.entry],
                     "active_unquantified_seasons":[self.active] if self.active else [],
                     "eligibility_exclusions":[self.exclusion] if self.exclusion else []}
        docs = {**self.sources,
            "structured-stage1-ledger.csv":agg.csv_bytes(rows),
            "season-census.csv":agg.csv_bytes(census),
            "blocking-residuals.json":agg.json_bytes(blockers),
            "stage1-status.json":agg.json_bytes({"school_key":self.school,"research_base_sha":self.base,
                "status":"RESEARCH_BLOCKED_SOURCE_COVERAGE","stage1_complete":False,
                "stage2_authorized":False,"total_candidate_game_rows":len(rows),
                "blocking_residual_count":len(blockers)}),
            acc.COMPOSED_EVIDENCE:agg.json_bytes(component),
            agg.SOURCE_MEMBER:agg.json_bytes({"school_key":self.school,"season":"1919-20",
                "policy_result":"RESEARCH_EXHAUSTED_IDENTITIES_UNRESOLVED","identified_game_rows":2,
                "unidentified_game_rows":2,"rows_added":0,"accepted_game_rows_before":len(rows),
                "accepted_game_rows_after":len(rows),"anonymous_placeholder_rows":0,
                "rows_added_from_aggregate_inference":0,"institutional_record":{"wins":2,"losses":2,"games":4},
                "systematic_evidence_checked":self.checked})}
        parent_sha = self.archive(docs,self.parent)
        docs[unc.COMPOSITION_PARENT] = self.parent.read_bytes()
        docs[unc.COMPOSITION] = agg.json_bytes({"schema_version":2,"school_key":self.school,
            "research_base_sha":self.base,"predecessor_sha256":parent_sha,
            "aggregate_blocker_ids":partition["aggregate"],"blocker_partition":partition})
        docs[unc.METADATA] = agg.json_bytes({"schema_version":1,"school_key":self.school,
            "research_base_sha":self.base,"parent_checkpoint_sha256":parent_sha,
            "identified_game_count":5,"known_result_game_count":5,"known_result_wins":3,
            "known_result_losses":1,"known_result_ties":1,"class_a":self.class_a,"class_b":[]})
        if mutate:
            mutate(docs)
        self.sha = self.archive(docs,self.candidate)
        self.docs = docs
        case = {"school_key":self.school,"season":"1919-20","research_base_sha":self.base,
                "parent_checkpoint_sha256":self.sha,"owner_disposition":self.owner,
                "maximum_eligible_season_start_year":1930,"identified_ledger_sha256":agg.digest(docs["structured-stage1-ledger.csv"]),
                "identified_rows":len(rows),"institutional_record":{"wins":2,"losses":2,"games":4},
                "identified_record":{"wins":1,"losses":1,"games":2},
                "unidentified_record":{"wins":1,"losses":1,"games":2}}
        self.registry.write_bytes(agg.json_bytes({"schema_version":1,"authority_type":"OWNER_APPROVED_EARLY_AGGREGATE_COVERAGE",
                                                "cases":[] if accounting_only else [case]}))
        authority = {**component,"input_schema":acc.COMPOSED_SCHEMA,"owner_disposition":self.owner,
                     "parent_checkpoint_sha256":self.sha,"identified_rows":len(rows),
                     "identified_ledger_sha256":agg.digest(docs["structured-stage1-ledger.csv"]),
                     "season_census_sha256":agg.digest(docs["season-census.csv"]),
                     "blocking_residuals_sha256":agg.digest(docs["blocking-residuals.json"]),
                     "component_evidence_sha256":agg.digest(docs[acc.COMPOSED_EVIDENCE]),
                     "blocker_partition":partition,"aggregate_only_seasons":[]}
        self.accounting_registry.write_bytes(agg.json_bytes({"schema_version":1,
            "authority_type":"OWNER_APPROVED_EARLY_HISTORY_ACCOUNTING_CLOSEOUT","cases":[authority]}))
    def audit(self):
        return agg.audit_checkpoint(self.candidate,expected_parent_sha256=self.sha,registry=self.registry)
    def verify(self, report):
        self.assertEqual(report["status"],agg.ELIGIBLE,report.get("defects"))
        self.assertFalse(report["stage1_complete"])
        audit=self.root/"audit.json"
        audit.write_bytes(agg.json_bytes(report))
        successor=self.root/"successor.zip"
        digest=agg.digest(audit.read_bytes())
        created=agg.closeout(self.candidate,audit,successor,parent_sha=self.sha,audit_sha=digest,registry=self.registry)
        self.assertFalse(created["stage1_complete"])
        verified=agg.verify_closeout(self.candidate,successor,audit,parent_sha=self.sha,
            successor_sha=created["closeout_sha256"],audit_sha=digest,registry=self.registry)
        self.assertEqual(verified["status"],agg.VERIFIED,verified.get("defects"))
        members,_=agg.read_zip(successor,created["closeout_sha256"])
        for name in ("structured-stage1-ledger.csv","season-census.csv",unc.COMPOSITION_PARENT,acc.COMPOSED_EVIDENCE,*self.sources):
            self.assertEqual(members[name],self.docs[name])
        return json.loads(members[agg.AUTHORING_MEMBER])
    def test_mixed_exact_replay(self):
        self.prepare()
        payload=self.verify(self.audit())
        self.assertEqual(len(payload["coverage"]),1)
        record=payload["accounting_contradictions"][0]
        self.assertEqual(record["identified_record"]["ties"],1)
        self.assertNotIn("unidentified_record",record)
        self.assertEqual(record["blocker_ids"],["C1","C2"])
    def test_accounting_only_replay_no_fake_aggregate(self):
        self.prepare(accounting_only=True)
        payload=self.verify(self.audit())
        self.assertEqual(payload["coverage"],[])
        self.assertEqual(len(payload["accounting_contradictions"]),1)
    def test_pure_accounting_only_replay(self):
        self.active = None
        self.exclusion = None
        self.class_a = []
        self.blockers = [r for r in self.blockers if r["blocker_id"] not in {"ACTIVE","EX"}]
        self.census[-1].update(source_aggregate_wins="1",source_aggregate_losses="0",
                               source_aggregate_games="1",source_aggregate_ties="0")
        self.prepare(accounting_only=True)
        payload=self.verify(self.audit())
        self.assertEqual(payload["coverage"],[])
        self.assertEqual(len(payload["accounting_contradictions"]),1)
    def test_publish_diagnostic_ties_and_assertions(self):
        self.prepare()
        payload=self.verify(self.audit())
        entry=payload["accounting_contradictions"][0]
        authority={**self.entry,"owner_disposition":self.owner,
            "parent_checkpoint_sha256":self.sha,"research_base_sha":self.base}
        row=publish._accounting_row(entry,authority)
        self.assertEqual((row["official_wins"],row["official_losses"],row["official_games"]),("3","1","5"))
        self.assertEqual((row["documented_wins"],row["documented_losses"],row["documented_games"]),("1","0","2"))
        self.assertNotIn("unidentified_games",row)
        authority["competing_assertions"]=[]
        with self.assertRaises(ValueError):
            publish._accounting_row(entry,authority)
    def test_positive_deficit_requires_competing_assertion(self):
        self.entry["competing_assertions"].pop()
        self.prepare()
        self.assertIn("POSITIVE_DEFICIT_WITHOUT_COMPETING_ASSERTION",str(self.audit()["defects"]))
    def _individual_claims(self):
        # Synthetic source literals exercise the UNT 0013 topology, not new
        # UNT historical assertions. Preserve the official record unchanged.
        self.entry["competing_assertions"] = self.entry["competing_assertions"][:1]
        for i in range(4):
            name = f"evidence/disputed-{i}.txt"
            literal = f"Disputed contemporary claim: Example defeated Rival {i}."
            self.sources[name] = literal.encode()
            self.entry["evidence_members"].append(name)
            self.entry["competing_assertions"].append({
                "assertion_kind": "INDIVIDUAL_GAME", "assertion_id": f"claim-{i}",
                "season": self.entry["season"], "blocker_id": "C1" if i < 2 else "C2",
                "opponent_literal": f"Rival {i}", "asserted_result": "W",
                "reconciliation_status": "UNRESOLVED_COMPETING_ASSERTION",
                "accounting_conflict": "Competing game assertions cannot safely be reconciled to the institutional record.",
                "source_member": name, "member_sha256": agg.digest(self.sources[name]),
                "source_citation": name, "literal_excerpt": literal, "authority": "contemporary report"})
    def test_individual_game_assertions_positive_deficit_replay(self):
        self._individual_claims()
        self.prepare(accounting_only=True)
        payload = self.verify(self.audit())
        entry = payload["accounting_contradictions"][0]
        self.assertEqual(entry["competing_assertions"], self.entry["competing_assertions"])
        self.assertEqual(entry["mechanical_delta"], self.entry["mechanical_delta"])
        self.assertNotIn("unidentified_record", entry)
        self.assertTrue(all("record" not in c for c in entry["competing_assertions"][1:]))
    def test_individual_game_assertions_require_exact_conflict_and_blocker(self):
        for key, value in (("blocker_id", "unrelated"), ("season", "1921-22"),
                           ("accounting_conflict", ""), ("reconciliation_status", "ADMITTED"),
                           ("asserted_result", ""), ("record", {"wins":8,"losses":3,"games":11})):
            with self.subTest(key=key):
                self._individual_claims()
                self.entry["competing_assertions"][1][key] = value
                self.prepare()
                self.assertEqual(self.audit()["status"], "FAIL")
    def test_individual_game_assertion_source_drift_rejected(self):
        self._individual_claims()
        self.prepare(mutate=lambda d: d.update({"evidence/disputed-0.txt": b"Changed"}))
        self.assertEqual(self.audit()["status"], "FAIL")
    def test_active_scope_requires_established_varsity(self):
        self.active["varsity_eligibility_established"]=False
        self.prepare()
        self.assertEqual(self.audit()["status"],"FAIL")
    def test_exclusion_may_not_be_included(self):
        self.exclusion["candidate_id"]="E"
        self.blockers[-1]["research_game_id"]="E"
        self.prepare()
        self.assertEqual(self.audit()["status"],"FAIL")
    def test_exact_blocker_ids_required(self):
        self.entry["blocker_ids"]=["C1"]
        self.prepare()
        self.assertEqual(self.audit()["status"],"FAIL")
    def test_literal_source_drift_rejected(self):
        self.prepare(mutate=lambda d:d.update({"evidence/heading.txt":b"altered"}))
        self.assertEqual(self.audit()["status"],"FAIL")
    def test_no_approved_partial_score_override(self):
        self.rows[2]["opponent_score"]=""
        self.prepare()
        self.assertEqual(self.audit()["status"],"FAIL")


class BoiseEquivalentTests(unittest.TestCase):
    def test_exact_table_and_scope(self):
        table=(Path(__file__).parent/"fixtures"/"boise-mw-0028-season-matrix.csv").read_bytes()
        seasons={f"{y}-{(y+1)%100:02d}" for y in range(1933,1968)}-{"1937-38","1938-39"}
        authority={"source_equivalence":agg.BOISE_EQUIVALENT,"source_table_member":"evidence/table.csv",
            "source_table_sha256":agg.digest(table),"maximum_eligible_season_start_year":1967,
            "research_base_sha":"1c3bb7f1d3231c604c413ed75a4afc17b0388089",
            "source_description":agg.BOISE_SOURCE_DESCRIPTION}
        members={"evidence/table.csv":table}
        record={"wins":6,"losses":2,"games":8}
        agg.validate_boise_equivalent(authority,members,"1933-34","boise-state",record,seasons)
        for school, season, population in [("example","1933-34",seasons),
                    ("boise-state","1968-69",seasons),("boise-state","1933-34",{"1933-34"})]:
            with self.assertRaises(ValueError):
                agg.validate_boise_equivalent(authority,members,season,school,record,population)
        with self.assertRaises(ValueError):
            agg.validate_boise_equivalent(authority,members,"1933-34","boise-state",{"wins":5,"losses":3,"games":8},seasons)
        with self.assertRaises(ValueError):
            agg.validate_boise_equivalent(authority,{"evidence/table.csv":table+b"\n"},"1933-34","boise-state",record,seasons)
