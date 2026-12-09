"""Stage 4 source-acknowledged coverage is not an aggregate exception."""
import hashlib
import io
import json
import tempfile
import unittest
import zipfile
from pathlib import Path

import research_stage4 as stage4
from test_research_stage1_coverage_gap import make_checkpoint, csv_bytes
from research_stage1_coverage_gap import audit_checkpoint

def encode(value):
    return (json.dumps(value, sort_keys=True) + "\n").encode()

def digest(data):
    return hashlib.sha256(data).hexdigest()

class SourceAcknowledgedCoverageTests(unittest.TestCase):
    def fixture(self):
        def mutate(doc):
            ledger = stage4._csv_bytes(doc["structured-stage1-ledger.csv"])[1]
            ledger = [r for r in ledger if r["research_game_id"] != "G3"]
            doc["structured-stage1-ledger.csv"] = csv_bytes(ledger)
            evidence = json.loads(doc["missing-game-evidence.json"])
            evidence["seasons"] = evidence["seasons"][:1]
            ev = evidence["seasons"][0]["primary_source_state"]
            ev.update(heading="14-8 institutional aggregate includes administrative awards",
                      explicit_note="1 win, 2 losses vs. unknown teams. Forfeit wins vs. Riverside & Fullerton JC.",
                      listed_game_rows=5, listed_result_tally="3-2",
                      excluded_listed_rows=[
                          {"source_row_id": x, "opponent_literal": "noncompetitive", "exclusion_reason": "excluded"}
                          for x in ("X1", "X2", "X3")])
            evidence.update(accepted_game_rows_before=2, accepted_game_rows_after=2,
                            unknown_real_games_represented_by_blockers=3)
            doc["missing-game-evidence.json"] = encode(evidence)
            blockers = json.loads(doc["blocking-residuals.json"])[:1]
            blockers[0]["source_note"]["text"] = ev["explicit_note"]
            blockers[0]["detail"] = {"unidentified_games": 3, "unidentified_wins": 1, "unidentified_losses": 2}
            doc["blocking-residuals.json"] = encode(blockers)
            status = json.loads(doc["stage1-status.json"])
            status.update(total_candidate_game_rows=2, blocking_residual_count=1)
            doc["stage1-status.json"] = encode(status)
            doc["season-census.csv"] = csv_bytes(stage4._csv_bytes(doc["season-census.csv"])[1][:1])
        with tempfile.TemporaryDirectory() as d:
            p, h = make_checkpoint(Path(d), mutate)
            parent = p.read_bytes()
            audit = audit_checkpoint(p, evidence_member="missing-game-evidence.json", expected_sha256=h)
        self.assertEqual(audit["status"], "ELIGIBLE_FOR_SOURCE_ACKNOWLEDGED_COVERAGE_GAP")
        with zipfile.ZipFile(io.BytesIO(parent)) as z:
            ledger_raw = z.read("checkpoint/structured-stage1-ledger.csv")
        gap = audit["source_coverage_gaps"][0]
        payload = {"kind": stage4.SOURCE_ACKNOWLEDGED_KIND, "gaps": [{
            "season": gap["season"], "class": stage4.SOURCE_ACKNOWLEDGED_CLASS,
            "unidentified_games": 3, "unidentified_wins": 1, "unidentified_losses": 2,
            "identified_competitive_games": 2, "source_note": gap["source_note"],
            "official_aggregate": gap["source_heading"]}]}
        docs = {"structured-stage1-ledger.csv": ledger_raw,
                "source-acknowledged-coverage-gaps.json": encode(payload)}
        cm = {"stage1_complete": True, "members": {n: {"sha256": digest(v), "size": len(v)}
                                                     for n,v in docs.items()}}
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w") as z:
            for n,v in docs.items(): z.writestr("checkpoint/"+n,v)
            z.writestr("checkpoint/stage1-manifest.json", encode(cm))
        complete = buf.getvalue()
        close = {"stage1_complete": True, "status": "COMPLETE", "school_key": "sample",
                 "research_base_sha": "a"*40, "terminal_coverage_gap_class": stage4.SOURCE_ACKNOWLEDGED_CLASS,
                 "audited_parent_zip_sha256": h, "complete_checkpoint_zip_sha256": digest(complete),
                 "audit_report_sha256": digest(encode(audit)), "audit_status": audit["status"],
                 "game_rows_added_for_missing_games": 0, "anonymous_canonical_game_ids": 0,
                 "accepted_games": 2, "terminal_coverage_gap_seasons": 1}
        files = {"stage4-authoring/season-coverage.json": encode(payload),
                 "stage1-coverage-authority/audited-parent.zip": parent,
                 "stage1-coverage-authority/complete-checkpoint.zip": complete,
                 "stage1-coverage-authority/audit-report.json": encode(audit),
                 "stage1-coverage-authority/closeout-status.json": encode(close)}
        proof = {"kind": "SOURCE_ACKNOWLEDGED_COVERAGE_PROOF_V1", "school_key": "sample",
                 "research_base_sha": "a"*40, "evidence_member": "missing-game-evidence.json",
                 "audit_checkpoint_sha256": h, "complete_checkpoint_sha256": digest(complete),
                 "audit_report_sha256": digest(encode(audit)), "closeout_status_sha256": digest(encode(close)),
                 "coverage_sha256": digest(encode(payload))}
        files[stage4.SOURCE_ACKNOWLEDGED_PROOF] = encode(proof)
        return files, stage4._csv_bytes(ledger_raw)[1]

    def inspect(self, files, ledger):
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w") as z:
            for n,v in files.items(): z.writestr(n,v)
        with zipfile.ZipFile(buf) as z:
            return stage4._aggregate_coverage_payload(z, "", {"files": {n: {} for n in files}},
                        school_key="sample", research_base_sha="a"*40, ledger=ledger)

    def test_exact_source_explicit_gap_with_exclusions_and_forfeits(self):
        files, ledger = self.fixture()
        payload, defects, summary = self.inspect(files, ledger)
        self.assertEqual(defects, [])
        self.assertEqual(summary["unidentified_games"], 3)
        self.assertEqual(summary["classification"], stage4.SOURCE_ACKNOWLEDGED_CLASS)
        self.assertNotIn("coverage", payload)
        with zipfile.ZipFile(io.BytesIO(self.archive(files))) as z:
            notes = stage4._source_notes("sample", ledger, z, "", {
                "primary_source_historical_cutoff":"1916-1917",
                "required_completed_season_cutoff":"1916-1917"}, aggregate_coverage=payload)
        self.assertIn("Source-acknowledged unidentified game coverage gap", notes)
        self.assertNotIn("Research-exhausted institutional aggregate coverage gap", notes)

    def archive(self, files):
        buf=io.BytesIO()
        with zipfile.ZipFile(buf,"w") as z:
            for n,v in files.items(): z.writestr(n,v)
        return buf.getvalue()

    def test_missing_proof_fails(self):
        files, ledger = self.fixture()
        del files[stage4.SOURCE_ACKNOWLEDGED_PROOF]
        self.assertTrue(self.inspect(files, ledger)[1])

    def test_fake_outcome_split_even_with_rehashed_capsule_fails(self):
        files, ledger = self.fixture()
        name="stage4-authoring/season-coverage.json"
        payload=json.loads(files[name]); payload["gaps"][0].update(unidentified_wins=2,unidentified_losses=1)
        files[name]=encode(payload)
        proof=json.loads(files[stage4.SOURCE_ACKNOWLEDGED_PROOF]); proof["coverage_sha256"]=digest(files[name])
        files[stage4.SOURCE_ACKNOWLEDGED_PROOF]=encode(proof)
        self.assertTrue(self.inspect(files, ledger)[1])

    def test_changed_identified_population_fails(self):
        files, ledger = self.fixture()
        ledger[0]["research_game_id"]="invented"
        self.assertTrue(self.inspect(files, ledger)[1])

    def test_tampered_audit_and_wrong_school_fail(self):
        files, ledger = self.fixture()
        files["stage1-coverage-authority/audit-report.json"] += b" "
        self.assertTrue(self.inspect(files, ledger)[1])
