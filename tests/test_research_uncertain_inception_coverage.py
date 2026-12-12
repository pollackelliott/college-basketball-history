"""Synthetic regressions for exact uncertain-inception composition authority."""
import copy
import csv
import hashlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import research_uncertain_inception_coverage as coverage
import research_stage1_early_accounting_closeout as accounting


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def jb(obj):
    return (json.dumps(obj, sort_keys=True) + "\n").encode()


def csvb(rows):
    s = io.StringIO(newline="")
    w = csv.DictWriter(s, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return s.getvalue().encode()


class UncertainInceptionCoverageTests(unittest.TestCase):
    def setUp(self):
        self.school = "synthetic-school"
        self.base = "a" * 40
        self.ledger = [{"research_game_id": "G1", "season_label": "1901-1902", "game_inclusion": "INCLUDED"}]
        self.census = [dict(season_label=s, active_status=state, candidate_games=count,
                            reported_games="", reported_record="") for s, state, count in (
            ("1900-1901", "UNRESOLVED", "0"), ("1901-1902", "ACTIVE", "1"),
            ("1902-1903", coverage.DORMANT, "0"))]
        queue = [{"season_label": "1900-1901", "finding": "activity not established"}]
        source = {"ledger.csv": csvb(self.ledger), "census.csv": csvb(self.census),
                  "queue.csv": csvb(queue), "approval.json": jb({"approved": True}),
                  "origin.txt": b"Organized a team in 1900; competitive inception unestablished."}
        source["manifest.json"] = jb({"research_base_sha": self.base,
                                       "members": {n: digest(b) for n,b in source.items()}})
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w") as z:
            for n, b in source.items():
                z.writestr(n, b)
        self.original = buf.getvalue()
        names = {"original_ledger_sha256": "ledger.csv", "original_census_sha256": "census.csv",
                 "original_queue_sha256": "queue.csv", "owner_approval_sha256": "approval.json"}
        owner = "https://github.com/example/example/commit/approved"
        self.payload = {"schema_version": 1, "school_key": self.school, "research_base_sha": self.base,
                        "original_checkpoint_sha256": digest(self.original),
                        **{k: digest(source[v]) for k,v in names.items()},
                        "owner_disposition": owner, "organizational_origin_season": "1900-1901",
                        "competitive_varsity_inception_season": None, "earliest_identified_competitive_season": "1901-1902",
                        "organization_evidence": {"source_member": "origin.txt", "member_sha256": digest(source["origin.txt"]),
                            "literal_excerpt": "Organized a team in 1900", "source_citation": "synthetic fixture"},
                        "season_positions": [dict(season_label=c["season_label"], activity_disposition=state,
                             competitive_game_count=total, observed_identified_game_ids=ids, source_census_row=c,
                             early_source_queue_row=q) for c,state,total,ids,q in zip(self.census,
                             [coverage.UNESTABLISHED, coverage.ACTIVE, coverage.DORMANT], [None,None,0],
                             [[],["G1"],[]], [queue[0],None,None])]}
        self.authority = {k:self.payload[k] for k in ("school_key", "research_base_sha", "original_checkpoint_sha256",
            *names, "owner_disposition", "organizational_origin_season", "earliest_identified_competitive_season")}
        self.authority.update(coverage_schema="UNCERTAIN_COMPETITIVE_INCEPTION_V1", coverage_payload_sha256=digest(jb(self.payload)),
            original_manifest_member="manifest.json", original_manifest_sha256=digest(source["manifest.json"]),
            original_source_members=names, supplemental_cutoff="1902-1903", unestablished_activity_seasons=["1900-1901"],
            established_dormant_seasons=["1902-1903"])

    def validate(self, payload=None, authority=None):
        return coverage.validate_coverage(jb(self.payload if payload is None else payload),
            authority=self.authority if authority is None else authority, school=self.school, base=self.base,
            ledger=self.ledger, census=self.census, original_checkpoint=self.original)

    def test_exact_coverage_and_semantic_rejections(self):
        result = self.validate()
        self.assertIsNone(result["competitive_varsity_inception_season"])
        self.assertEqual(result["activity_counts"], {coverage.UNESTABLISHED:1, coverage.ACTIVE:1, coverage.DORMANT:1})
        for change in (lambda p:p.update(competitive_varsity_inception_season="1900-1901"),
                       lambda p:p["season_positions"][0].update(competitive_game_count=0),
                       lambda p:p["season_positions"][0].update(activity_disposition=coverage.ACTIVE),
                       lambda p:p["season_positions"].pop(),
                       lambda p:p["season_positions"].append(p["season_positions"][0])):
            with self.subTest(change=change):
                p=copy.deepcopy(self.payload); change(p)
                auth={**self.authority,"coverage_payload_sha256":digest(jb(p))}
                with self.assertRaises(ValueError):
                    self.validate(p,auth)
        with self.assertRaises(ValueError):
            self.validate(authority={})

    def test_composed_partition_is_exact_and_owner_bound(self):
        evidence={"schema_version":1,"school_key":self.school,"research_base_sha":self.base,
                  "accounting_contradiction_seasons":[],"active_unquantified_seasons":[],"eligibility_exclusions":[]}
        residuals=[{"blocker_id":"U1","class":coverage.UNESTABLISHED,"season":"1900-1901"}]
        members={"structured-stage1-ledger.csv":csvb(self.ledger),"season-census.csv":csvb(self.census),
                 "blocking-residuals.json":jb(residuals),accounting.COMPOSED_EVIDENCE:jb(evidence),
                 "uncertain-inception-coverage.json":jb(self.payload),"uncertain-inception-original.zip":self.original}
        sha="b"*64
        case={"school_key":self.school,"research_base_sha":self.base,"input_schema":accounting.COMPOSED_SCHEMA,
              "parent_checkpoint_sha256":sha,"owner_disposition":self.authority["owner_disposition"],
              "aggregate_only_seasons":[],"identified_rows":1,"uncertain_inception_coverage":self.authority,
              "blocker_partition":{"aggregate":[],"accounting":[],"unquantified":[],"unknown_result":[],
                                   "eligibility_exclusion":[],"unestablished_activity":["U1"]},
              **{k:evidence[k] for k in ("accounting_contradiction_seasons","active_unquantified_seasons","eligibility_exclusions")}}
        for n,k in (("structured-stage1-ledger.csv","identified_ledger_sha256"),("season-census.csv","season_census_sha256"),
                    ("blocking-residuals.json","blocking_residuals_sha256"),(accounting.COMPOSED_EVIDENCE,"component_evidence_sha256")):
            case[k]=digest(members[n])
        with tempfile.TemporaryDirectory() as td:
            registry=Path(td)/"registry.json"
            def run(c, m=members, r=residuals):
                registry.write_bytes(jb({"schema_version":1,"authority_type":"OWNER_APPROVED_EARLY_HISTORY_ACCOUNTING_CLOSEOUT","cases":[c]}))
                return accounting.audit_composed_components(m,sha,self.school,self.base,r,registry)
            self.assertEqual(run(case)["status"],"PASS")
            noauth=dict(case);noauth.pop("uncertain_inception_coverage")
            self.assertEqual(run(noauth)["status"],"FAIL")
            self.assertEqual(run(case,r=[])["status"],"FAIL")
            self.assertEqual(run(case,r=residuals+residuals)["status"],"FAIL")
            self.assertEqual(run(case,r=[{**residuals[0],"research_game_id":"G1"}])["status"],"FAIL")
            self.assertEqual(run(case,m={**members,"uncertain-inception-original.zip":self.original+b" "})["status"],"FAIL")


    def test_downstream_authoring_and_freeze_accounting(self):
        from collections import Counter
        from research_authoring_capsule import carry_authoring_capsule
        from research_stage4 import _uncertain_inception_payload
        from all_history_expansion_freeze import _validate_season_accounting
        raw = jb(self.payload)
        proof = self.validate()
        self.assertEqual(coverage.extract_coverage_block(coverage.coverage_block(raw)), raw)
        with self.assertRaises(ValueError):
            coverage.extract_coverage_block(coverage.coverage_block(raw) * 2)
        member = "stage4-authoring/" + coverage.COVERAGE_BASENAME
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w") as z:
            z.writestr(member, raw)
        manifest = {"files": {member: {"sha256": digest(raw)}}}
        kw = dict(school_key=self.school, research_base_sha=self.base, ledger=self.ledger,
                  early_history={"uncertain_inception_coverage": proof}, institutional_scope=None)
        with zipfile.ZipFile(buf) as z, tempfile.TemporaryDirectory() as d:
            self.assertEqual(_uncertain_inception_payload(z, "", manifest, **kw)[0], raw)
            carry_authoring_capsule(z, Path(d))
            self.assertEqual((Path(d)/member).read_bytes(), raw)
            self.assertTrue(_uncertain_inception_payload(z, "", {"files":{}}, **kw)[1])
            self.assertTrue(_uncertain_inception_payload(z, "", manifest,
                **{**kw, "institutional_scope":{"program_inception_season":"1900-1901"}})[1])
            self.assertTrue(_uncertain_inception_payload(z, "", manifest, **{**kw,"ledger":[]})[1])
        positions = {r["season_label"]:r["activity_disposition"] for r in self.payload["season_positions"]}
        counts = Counter({"1901-1902":1})
        rows = [dict(season_label=s, activity_disposition=v, accounting_basis="approved evidence",
                     identified_competitive_game_count="" if v == coverage.UNESTABLISHED else str(counts[s]))
                for s,v in positions.items()]
        _validate_season_accounting(rows, list(positions), counts, coverage_positions=positions)
        with self.assertRaises(ValueError):
            _validate_season_accounting(rows, list(positions), counts)
        for field,value in (("identified_competitive_game_count","0"),("activity_disposition",coverage.DORMANT)):
            bad = copy.deepcopy(rows); bad[0][field] = value
            with self.assertRaises(ValueError):
                _validate_season_accounting(bad,list(positions),counts,coverage_positions=positions)

    def test_registered_coverage_exact_binding(self):
        case = {"school_key":self.school,"research_base_sha":self.base,"identified_rows":1,
                "input_schema":"COMPOSED_COVERAGE_V2","owner_disposition":self.authority["owner_disposition"],
                "parent_checkpoint_sha256":"b"*64,"uncertain_inception_coverage":self.authority}
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/coverage.AUTHORITY_PATH; path.parent.mkdir(parents=True)
            path.write_bytes(jb({"schema_version":1,"authority_type":"OWNER_APPROVED_EARLY_HISTORY_ACCOUNTING_CLOSEOUT","cases":[case]}))
            self.assertEqual(coverage.registered_coverage_case(d,self.school,self.base),case)
            result=coverage.validate_registered_coverage(jb(self.payload),case=case,school=self.school,base=self.base,
                identified_games=[("G1","1901-1902")])
            self.assertIsNone(result["competitive_varsity_inception_season"])
            with self.assertRaises(ValueError):
                coverage.registered_coverage_case(d,self.school,"c"*40)
            with self.assertRaises(ValueError):
                coverage.validate_registered_coverage(jb(self.payload)+b" ",case=case,school=self.school,base=self.base,
                    identified_games=[("G1","1901-1902")])
            with self.assertRaises(ValueError):
                coverage.validate_registered_coverage(jb(self.payload),case=case,school=self.school,base=self.base,
                    identified_games=[("G1","1900-1901")])

if __name__ == "__main__":
    unittest.main()
