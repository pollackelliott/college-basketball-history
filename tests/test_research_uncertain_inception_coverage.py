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

    def test_registered_inception_metadata_and_publication(self):
        from all_history_expansion_integration import metadata_projection
        from program_history import history_coverage_errors, publication_history_start, season_is_published_history
        from validate_data import generated_publication_scope_errors
        raw = jb(self.payload)
        case = {"school_key":self.school,"research_base_sha":self.base,"identified_rows":1,
                "input_schema":"COMPOSED_COVERAGE_V2","owner_disposition":self.authority["owner_disposition"],
                "parent_checkpoint_sha256":"b"*64,"uncertain_inception_coverage":self.authority,
                "accounting_contradiction_seasons":[],"active_unquantified_seasons":[],"eligibility_exclusions":[]}
        proof = coverage.validate_registered_coverage(raw, case=case, school=self.school,base=self.base,
            identified_games=[("G1","1901-1902")])
        program = {"program_key":self.school,"public_page_enabled":"Yes","history_coverage_status":"LEGACY_TOP_LEVEL_ONLY",
            "program_inception_season":"","history_start_season":"1903-1904","history_scope_status":"OWNER_CONFIRMED",
            "history_scope_basis":"FIRST_TOP_LEVEL_SEASON","history_scope_intervals":"","history_scope_notes":"synthetic"}
        baseline = {"program":program,"scope_row":{"top_level_scope":"1903-04+"}}
        report = {"researched_inception_season":"","uncertain_inception_coverage":proof}
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            path = root/coverage.AUTHORITY_PATH; path.parent.mkdir(parents=True)
            path.write_bytes(jb({"schema_version":1,"authority_type":"OWNER_APPROVED_EARLY_HISTORY_ACCOUNTING_CLOSEOUT","cases":[case]}))
            projected, scope, changed = metadata_projection(baseline,report,repo_root=root)
            self.assertEqual(projected,{**program,"history_coverage_status":"COMPLETE_INSTITUTIONAL"})
            self.assertEqual(scope,baseline["scope_row"])
            self.assertFalse(changed)
            self.assertEqual(history_coverage_errors(projected,True,repo_root=root),[])
            self.assertEqual(publication_history_start(projected,repo_root=root),"1901-1902")
            for season, expected in (("1899-1900",False),("1900-1901",False),("1901-1902",True),("1902-1903",False),("1903-1904",True)):
                self.assertEqual(season_is_published_history(season,projected,repo_root=root),expected)
            for bad in ({**report,"researched_inception_season":"1900-1901"},
                        {**report,"uncertain_inception_coverage":{**proof,"coverage_payload_sha256":"0"*64}}):
                with self.assertRaises(ValueError):
                    metadata_projection(baseline,bad,repo_root=root)
            self.assertTrue(history_coverage_errors({**projected,"program_inception_season":"1900-1901"},True,repo_root=root))
            package = root/"schools"/self.school; package.mkdir(parents=True)
            early = {"uncertain_inception_coverage":coverage.registered_coverage_summary(case),"school_key":self.school,
                "research_base_sha":self.base,"parent_checkpoint_sha256":"c"*64,"eligibility_exclusions":[],
                "class_a":[],"class_b":[],"composed_component_audit_sha256":"d"*64}
            companion = {"coverage":[],"accounting_contradictions":[],"eligibility_exclusions":[],
                         "composed_component_audit_sha256":"d"*64}
            fence = chr(96)*3
            notes = "## Early-history uncertainty\n\n"+fence+"json\n"+jb(early).decode()+fence+"\n\n"
            notes += "## Research-exhausted institutional aggregate coverage gap\n\n"+fence+"json\n"+jb(companion).decode()+fence+"\n"
            notes += coverage.coverage_block(raw)
            (package/"source-notes.md").write_text(notes)
            (package/"source-games.csv").write_text("source_game_id,season_label\nG1,1901-1902\nI1,1903-1904\n")
            published = coverage.verify_published_coverage(root,self.school,required=True)
            self.assertIsNone(published["competitive_varsity_inception_season"])
            self.assertIsNone(published["season_positions"][0]["competitive_game_count"])
            self.assertEqual(published["season_positions"][2]["competitive_game_count"],0)
            document={"program":{"history_start_season":"1903-1904"},"games":[{"season_label":"1901-1902"}],
                "seasons":[{"season_label":"1901-1902"}],"institutional_coverage_uncertainty":published}
            self.assertEqual(generated_publication_scope_errors(projected,document,repo_root=root),[])
            self.assertTrue(generated_publication_scope_errors(projected,{**document,"seasons":[{"season_label":"1900-1901"}]},repo_root=root))
            self.assertTrue(generated_publication_scope_errors(projected,{**document,"institutional_coverage_uncertainty":{}},repo_root=root))
            (package/"source-games.csv").write_text("source_game_id,season_label\nG1,1901-1902\nBAD,1900-1901\n")
            with self.assertRaises(ValueError):
                coverage.verify_published_coverage(root,self.school,required=True)
            path.unlink()
            self.assertTrue(history_coverage_errors(projected,True,repo_root=root))
            with self.assertRaises(ValueError):
                metadata_projection(baseline,report,repo_root=root)


    def test_exact_coverage_receipt_separates_admitted_games_from_evidence(self):
        from expansion_identity_dispositions import (
            RECEIPT_KIND, BLOCKED, DEFER, FROZEN_FIELDS, append_receipt,
            canonical_bytes, digest as row_digest,
        )
        from unittest.mock import patch
        # Retain the original registered activity proof for two claims, but
        # admit only one. The other row survives completely in the receipt.
        payload = copy.deepcopy(self.payload)
        payload["season_positions"][1]["observed_identified_game_ids"] = ["G1", "G2"]
        raw = jb(payload)
        authority = {**self.authority, "coverage_payload_sha256": digest(raw)}
        case = {"school_key": self.school, "research_base_sha": self.base,
                "identified_rows": 2, "input_schema": "COMPOSED_COVERAGE_V2",
                "owner_disposition": authority["owner_disposition"],
                "parent_checkpoint_sha256": "b"*64,
                "uncertain_inception_coverage": authority,
                "accounting_contradiction_seasons": [], "active_unquantified_seasons": [],
                "eligibility_exclusions": []}
        def row(sid, season):
            return {"source_game_id": sid, "source_program_key": self.school,
                    "season_label": season, "normalized_opponent_key": "other",
                    "normalized_opponent_name": "Old Name",
                    **{f: "" for f in FROZEN_FIELDS.values()}}
        one, two = (row(sid, "1901-1902") for sid in ("G1", "G2"))
        inherited = row("I1", "1903-1904")
        census = {"source_game_id": "G2", "classification": BLOCKED}
        evidence = {"source_game_id": "G2", "season": two["season_label"],
                    "opponent": "other", "disposition": DEFER,
                    "approved_canonical_game_id": None, "historical_field_changes": [],
                    "frozen": {k: two[f] for k, f in FROZEN_FIELDS.items()},
                    "verified_stage1_row": census}
        original_hash = row_digest(canonical_bytes([one, two]))
        receipt = {"schema_version": 1, "kind": RECEIPT_KIND, "school_key": self.school,
                   "owner_approved": True, "owner_gate_1_approval": False,
                   "owner_gate_2_approval": False, "tracked_mutation": "NONE",
                   "freeze_sha256": "a"*64, "artifact_sha256": "b"*64,
                   "approval_main_sha": "c"*40, "approval_checkpoint_commit": "d"*40,
                   "approval_checkpoint_git_blob": "e"*40,
                   "counts": {"approved_identity_only": 1, "deferred_claims": 1,
                              "original_supplemental_claims": 2,
                              "admitted_supplemental_claims": 1,
                              "inherited_source_games": 1,
                              "admitted_combined_source_games": 2},
                   "original_source_population_sha256": original_hash,
                   "effective_source_population_sha256": original_hash,
                   "admitted_source_population_sha256": row_digest(canonical_bytes([one])),
                   "identity_assignments": [{"source_game_id": "G1", "canonical_game_id": "C1",
                        "source_row_sha256": row_digest(canonical_bytes(one)),
                        "opponent_key": "other", "season_label": one["season_label"],
                        "reciprocal_source_game_id": "R1", "reciprocal_assertion_id": "A1"}],
                   "deferred_claims": [{"source_game_id": "G2", "frozen_source_ordinal": 1,
                        "immutable_frozen_source_row": two, "source_row_sha256": row_digest(canonical_bytes(two)),
                        "canonical_admission": False, "publication_count": False,
                        "approved_evidence": evidence, "original_identity_census_row": census}]}
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            registry = root / coverage.AUTHORITY_PATH
            registry.parent.mkdir(parents=True)
            registry.write_bytes(jb({"schema_version": 1, "authority_type": "OWNER_APPROVED_EARLY_HISTORY_ACCOUNTING_CLOSEOUT", "cases": [case]}))
            package = root / "schools" / self.school
            package.mkdir(parents=True)
            early = {"uncertain_inception_coverage": coverage.registered_coverage_summary(case),
                     "school_key": self.school, "research_base_sha": self.base,
                     "parent_checkpoint_sha256": "c"*64, "eligibility_exclusions": [],
                     "class_a": [], "class_b": [], "composed_component_audit_sha256": "d"*64}
            companion = {"coverage": [], "accounting_contradictions": [], "eligibility_exclusions": [],
                         "composed_component_audit_sha256": "d"*64}
            fence = chr(96)*3
            notes = ("## Early-history uncertainty\n\n"+fence+"json\n"+jb(early).decode()+fence+"\n\n"
                     +"## Research-exhausted institutional aggregate coverage gap\n\n"
                     +fence+"json\n"+jb(companion).decode()+fence+"\n"
                     +coverage.coverage_block(raw)).encode()
            source_raw = csvb([inherited, one])
            source_path = package / "source-games.csv"
            notes_path = package / "source-notes.md"
            manifest_path = root / ".onboarding" / self.school / "integration-freeze.json"
            manifest_path.parent.mkdir(parents=True)
            def install(rec=receipt, rows=source_raw):
                current = append_receipt(notes, rec)
                notes_path.write_bytes(current)
                source_path.write_bytes(rows)
                manifest = {"kind": "ALL_HISTORY_EXPANSION_INTEGRATION_FREEZE",
                            "status": "INTEGRATION_FROZEN", "release_authority": False,
                            "school_key": self.school, "research_freeze_zip_sha256": rec["freeze_sha256"],
                            "owner_preintegration_correction": rec,
                            "owner_preintegration_correction_sha256": rec["artifact_sha256"],
                            "package_member_sha256": {"source-notes.md": digest(current),
                                                      "source-games.csv": digest(rows)}}
                manifest_path.write_bytes(jb(manifest))
                return manifest
            def verify(assertions=()):
                return coverage.verify_published_coverage(root, self.school, required=True,
                                                          assertion_rows=list(assertions))
            manifest = install()
            proof = verify()
            self.assertEqual((proof["original_identified_game_count"], proof["identified_game_count"],
                              proof["deferred_evidence_claim_count"]), (2, 1, 1))
            self.assertEqual(proof["season_positions"][1]["activity_disposition"], coverage.ACTIVE)
            self.assertEqual(proof["season_positions"][1]["identified_game_count"], 1)
            self.assertIsNone(proof["competitive_varsity_inception_season"])
            self.assertEqual(proof["activity_counts"], coverage.registered_coverage_summary(case)["activity_counts"])
            self.assertEqual(proof["coverage_payload_sha256"], digest(raw))
            # Reject drift even if a proposed replacement receipt's internal
            # counts are consistent; its exact freeze/package binding matters.
            notes_path.write_bytes(notes)
            with self.assertRaises(ValueError):
                verify()
            for change in (
                lambda r: r["deferred_claims"].append(copy.deepcopy(r["deferred_claims"][0])),
                lambda r: r["deferred_claims"][0].update(publication_count=True),
                lambda r: r["deferred_claims"][0]["approved_evidence"].update(disposition="UNAPPROVED"),
                lambda r: r["deferred_claims"][0]["approved_evidence"].update(source_game_id="wrong"),
                lambda r: r["deferred_claims"][0].update(frozen_source_ordinal=0),
                lambda r: r["deferred_claims"][0]["immutable_frozen_source_row"].update(raw_text="changed"),
                lambda r: r["counts"].update(admitted_supplemental_claims=2),
            ):
                bad = copy.deepcopy(receipt)
                change(bad)
                install(bad)
                with self.subTest(change=change), self.assertRaises(ValueError):
                    verify()
            install(rows=csvb([inherited, one, two]))
            with self.assertRaises(ValueError):
                verify()
            manifest = install()
            with self.assertRaises(ValueError):
                verify([{"source_program_key": self.school, "source_game_id": "G2"}])
            # Pending Phase 0 accepts only the exact untouched predecessor
            # generated document. No claim is published by that acceptance.
            program = {"program_key": self.school, "history_coverage_status": "COMPLETE_INSTITUTIONAL"}
            document = {"program": {"history_coverage_status": "LEGACY_TOP_LEVEL_ONLY"}, "games": []}
            manifest.update(frozen_program_projection=program, scope_mutation_authorized=False,
                            protected_main_sha="a"*40)
            manifest_path.write_bytes(jb(manifest))
            public_path = root / "site" / "data" / "teams" / (self.school + ".json")
            public_path.parent.mkdir(parents=True)
            public_path.write_bytes(jb(document))
            from subprocess import CompletedProcess
            with patch("subprocess.run", return_value=CompletedProcess([], 0, stdout=jb(document))):
                pending = coverage.pending_coverage_projection_matches
                self.assertTrue(pending(root, self.school, program, document, proof, assertion_rows=[]))
                self.assertFalse(pending(root, self.school, program, document, proof,
                    assertion_rows=[{"source_program_key": self.school, "source_game_id": "G1"}]))
                self.assertFalse(pending(root, self.school, program, {**document, "games": ["wrong"]},
                                         proof, assertion_rows=[]))
            # Exact post-write/pre-build topology: all admitted supplemental
            # assertions and the reciprocal binding are present, but public JSON
            # is still byte-identical to the predecessor. Strict default rejects.
            admitted_assertion = {"source_program_key": self.school, "source_game_id": "G1",
                                  "canonical_game_id": "C1", "season_label": one["season_label"]}
            reciprocal = {"source_program_key": "other", "source_game_id": "R1",
                          "canonical_game_id": "C1", "assertion_id": "A1",
                          "season_label": one["season_label"], "normalized_opponent_key": self.school}
            full = [admitted_assertion, reciprocal]
            with patch("subprocess.run", return_value=CompletedProcess([], 0, stdout=jb(document))):
                self.assertFalse(pending(root, self.school, program, document, proof, assertion_rows=full))
                self.assertTrue(pending(root, self.school, program, document, proof,
                                        assertion_rows=full, post_ingestion=True))
                for bad in ([], [admitted_assertion], [reciprocal], full + [admitted_assertion],
                            full + [{**admitted_assertion, "source_game_id": "G2"}],
                            full + [{**admitted_assertion, "source_game_id": "extra"}],
                            [dict(admitted_assertion, canonical_game_id="wrong"), reciprocal],
                            [admitted_assertion, dict(reciprocal, assertion_id="wrong")],
                            [dict(admitted_assertion, season_label="1900-1901"), reciprocal]):
                    self.assertFalse(pending(root, self.school, program, document, proof,
                                             assertion_rows=bad, post_ingestion=True))
                self.assertFalse(pending(root, self.school, {**program, "history_coverage_status": "wrong"},
                                         document, proof, assertion_rows=full, post_ingestion=True))
                self.assertFalse(pending(root, self.school, program, {**document, "games": ["wrong"]},
                                         proof, assertion_rows=full, post_ingestion=True))
                public_path.write_bytes(jb({**document, "games": ["wrong"]}))
                self.assertFalse(pending(root, self.school, program, document, proof,
                                         assertion_rows=full, post_ingestion=True))
                public_path.write_bytes(jb(document))
            # A frozen full-ledger hash plus receipt reconstructs exact original
            # evidence after only the permanent historical display sync.
            import subprocess
            def git(*args):
                subprocess.run(["git", "-C", str(root), *args], check=True, capture_output=True)
            git("init")
            opponent_path = package / "opponents.csv"
            old_opponents = b"canonical_opponent_key,canonical_opponent_name\nother,Old Name\n"
            opponent_path.write_bytes(old_opponents)
            manifest["package_member_sha256"]["opponents.csv"] = digest(old_opponents)
            manifest_path.write_bytes(jb(manifest))
            git("add", str(source_path), str(opponent_path))
            git("-c", "user.name=Test", "-c", "user.email=test@example.com", "commit", "-m", "Frozen evidence")
            program_path = root / "data/reference/programs.csv"
            program_path.write_text("program_key\n")
            external = root / "schools" / "authority-school" / "opponents.csv"
            external.parent.mkdir(parents=True)
            external.write_text("canonical_opponent_key,canonical_opponent_name\nother,Preferred Name\n")
            opponent_path.write_text("canonical_opponent_key,canonical_opponent_name\nother,Preferred Name\n")
            normalized = [dict(r, normalized_opponent_name="Preferred Name") for r in (inherited, one)]
            source_path.write_bytes(csvb(normalized))
            self.assertEqual(verify(), proof)
            for changed in (
                [normalized[0], dict(normalized[1], raw_text="changed evidence")],
                [dict(normalized[0], normalized_opponent_name="Old Name"), normalized[1]],
                [normalized[0], dict(normalized[1], normalized_opponent_name="Unapproved Name")],
                [normalized[0], dict(normalized[1], normalized_opponent_key="unrelated")],
                [normalized[1], normalized[0]],
            ):
                source_path.write_bytes(csvb(changed))
                with self.assertRaises(ValueError):
                    verify()
            source_path.write_bytes(csvb(normalized))
            self.assertEqual(verify(), proof)
            source_path.write_bytes(source_raw)
            opponent_path.write_bytes(old_opponents)
            # Durable publication requires the actual existing target and
            # reciprocal assertions, not a receipt alone.
            manifest_path.unlink()
            with self.assertRaises(ValueError):
                verify()
            assertions = [{"source_program_key": self.school, "source_game_id": "G1",
                           "canonical_game_id": "C1", "season_label": one["season_label"]},
                          {"source_program_key": "other", "source_game_id": "R1",
                           "canonical_game_id": "C1", "assertion_id": "A1",
                           "season_label": one["season_label"], "normalized_opponent_key": self.school}]
            self.assertEqual(verify(assertions), proof)
            with self.assertRaises(ValueError):
                verify([assertions[0], {**assertions[1], "assertion_id": "wrong"}])
            # The published receipt must still rebind its original evidence
            # after display normalization, without creating assertion authority.
            opponent_path.write_text("canonical_opponent_key,canonical_opponent_name\nother,Preferred Name\n")
            source_path.write_bytes(csvb(normalized))
            self.assertEqual(verify(assertions), proof)
            with self.assertRaises(ValueError):
                verify()
            source_path.write_bytes(csvb([normalized[0], dict(normalized[1], raw_text="changed")]))
            with self.assertRaises(ValueError):
                verify(assertions)

    def test_uncertain_publication_count_census_is_strict_and_complete(self):
        from build_site_data import require_uncertain_publication_game_counts
        positions = [{"season_label": "1919-1920", "identified_game_count": 1},
                     {"season_label": "1920-1921", "identified_game_count": 1}]
        game = {"canonical_game_id": "C1", "opponent_key": "other", "result": "L"}
        extra = {"canonical_game_id": "C2", "opponent_key": "other", "result": "L"}
        rows = [{"source_program_key": self.school, "source_game_id": "G1",
                 "canonical_game_id": "C1", "season_label": "1919-1920"},
                {"source_program_key": "other", "source_game_id": "R2",
                 "assertion_id": "A2", "canonical_game_id": "C2", "season_label": "1919-1920"},
                {"source_program_key": self.school, "source_game_id": "G3",
                 "canonical_game_id": "C3", "season_label": "1920-1921"}]
        exact = {"1919-1920": [game], "1920-1921": [{"canonical_game_id": "C3"}]}
        require_uncertain_publication_game_counts(self.school, positions, exact, rows)
        with self.assertRaisesRegex(ValueError, "UNCERTAIN_INCEPTION_PUBLICATION_GAME_COUNT_MISMATCH:1919-1920") as caught:
            require_uncertain_publication_game_counts(
                self.school, positions, {"1919-1920": [game, extra]}, rows)
        report = json.loads(str(caught.exception).splitlines()[1])
        self.assertEqual(len(report), 2)
        self.assertEqual((report[0]["expected"], report[0]["actual"]), (1, 2))
        self.assertEqual(report[0]["unmatched_publication_games"][0]["assertions"],
                         [["other", "R2", "A2", "1919-1920"]])
        self.assertEqual(report[1]["target_ids_absent_from_publication"], ["C3"])


    def test_exact_owner_approved_reciprocal_publication_union(self):
        school = "texas-state"
        case = coverage.RECIPROCAL_PUBLICATION_AUTHORITY[school]
        counts = {"1919-1920": 1, "1921-1922": 14, "1928-1929": 17, "1930-1931": 17}
        proof = {k: case[k] for k in ("coverage_payload_sha256", "identity_disposition_receipt_sha256")}
        proof.update(identified_game_count=sum(counts.values()), deferred_evidence_claim_count=4,
                     season_positions=[{"season_label": s, "activity_disposition": coverage.ACTIVE,
                                        "identified_game_count": n, "competitive_game_count": None}
                                       for s, n in counts.items()])
        rows, seasons = [], {s: [] for s in counts}
        for season, n in counts.items():
            for i in range(n):
                gid = f"target-{season}-{i}"
                rows.append({"source_program_key": school, "source_game_id": gid,
                             "canonical_game_id": gid, "season_label": season})
                seasons[season].append({"canonical_game_id": gid})
        for season, gid, opponent, date, score, other_score, result, source, assertion in case["games"]:
            rows.append({"source_program_key": opponent, "source_game_id": source,
                         "assertion_id": assertion, "canonical_game_id": gid,
                         "season_label": season, "normalized_opponent_key": school})
            seasons[season].append({"canonical_game_id": gid, "opponent_key": opponent,
                                    "game_date": date, "team_score": score,
                                    "opponent_score": other_score, "result": result})
        projected = coverage.bind_reciprocal_publication_accounting(school, proof, rows)
        self.assertEqual((projected["identified_game_count"], projected["canonical_publication_game_count"],
                          projected["reciprocal_only_game_count"]), (49, 60, 11))
        self.assertEqual(projected["deferred_evidence_claim_count"], 4)
        self.assertEqual([p["canonical_publication_game_count"] for p in projected["season_positions"]],
                         [6, 17, 19, 18])
        check = coverage.require_uncertain_publication_game_counts
        check(school, projected["season_positions"], seasons, rows)
        for modified in (rows[:-1], rows + [rows[-1]], rows[:-1] + [dict(rows[-1], assertion_id="wrong")],
                         rows + [dict(rows[-1], source_program_key=school, source_game_id="deferred")]):
            with self.assertRaises(ValueError):
                coverage.bind_reciprocal_publication_accounting(school, proof, modified)
        for key in ("coverage_payload_sha256", "identity_disposition_receipt_sha256"):
            with self.assertRaises(ValueError):
                coverage.bind_reciprocal_publication_accounting(school, {**proof, key: "wrong"}, rows)
        for change in (
            lambda x: x["1919-1920"].pop(),
            lambda x: x["1919-1920"].append({"canonical_game_id": "unauthorized"}),
            lambda x: x["1919-1920"][-1].update(canonical_game_id="unauthorized"),
            lambda x: x["1919-1920"][-1].update(team_score=99),
            lambda x: x["1919-1920"].__setitem__(0, x["1919-1920"][-1]),
        ):
            bad = copy.deepcopy(seasons)
            change(bad)
            with self.assertRaises(ValueError):
                check(school, projected["season_positions"], bad, rows)
        with self.assertRaises(ValueError):
            check(school, projected["season_positions"], seasons, rows[1:])
        tampered = copy.deepcopy(projected["season_positions"])
        tampered[0]["canonical_publication_game_count"] += 1
        with self.assertRaises(ValueError):
            check(school, tampered, seasons, rows)
        self.assertEqual(coverage.bind_reciprocal_publication_accounting("unregistered", proof, rows), proof)


if __name__ == "__main__":
    unittest.main()
