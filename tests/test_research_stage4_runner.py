"""Runner transport verification must fail closed, without replacing acceptance."""
import io
import json
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

import research_stage4_runner as m


def raw(obj):
    return json.dumps(obj, sort_keys=True).encode()


def zip_bytes(files):
    stream = io.BytesIO()
    with zipfile.ZipFile(stream, "w") as z:
        for n, v in files.items():
            z.writestr(n, v)
    return stream.getvalue()


class RunnerTests(unittest.TestCase):
    def fixture(self, out):
        req = dict(validation_mode="STAGE4_AUTHOR_CANDIDATE_VALIDATION", school_key="sample",
                   protected_main_sha="a"*40, runtime_sha="b"*40, research_base_sha="c"*40,
                   checkpoint_commit="d"*40, manifest_blob_sha="e"*40,
                   checkpoint_path="research/sample/complete")
        data = {"stage3b-status.json": b'{"status":"COMPLETE"}'}
        manifest = dict(status="COMPLETE", stage3b_complete=True, school_key="sample",
                        research_base_sha="c"*40, workflow_kind="ALL_HISTORY_EXPANSION",
                        files={n:dict(sha256=m.digest(v),bytes=len(v)) for n,v in data.items()})
        parent = zip_bytes({**data,"checkpoint-manifest.json":raw(manifest)})
        req["checkpoint_sha256"] = m.digest(parent)
        transport = {k:req[k] for k in ("checkpoint_commit","checkpoint_path","manifest_blob_sha",
                                        "research_base_sha","school_key")}
        transport.update(status="PASS", manifest_sha256=m.digest(raw(manifest)),
                         checkpoint_zip_sha256=req["checkpoint_sha256"])
        (out/"request.json").write_bytes(raw(req))
        (out/"checkpoint-transport.json").write_bytes(raw(transport))
        (out/"stage3b-checkpoint.zip").write_bytes(parent)
        close = out/"stage4"/"closeout"
        close.mkdir(parents=True)
        files = {n: b"accepted\n" for n in m.PACKAGE}
        package = zip_bytes(files)
        (close/"stage4-research-package.zip").write_bytes(package)
        status = dict(status=m.COMPLETE,school_key="sample",protected_main_sha="a"*40,
                      research_base_sha="c"*40,source_stage3b_complete_checkpoint_sha256=req["checkpoint_sha256"],
                      six_file_package_sha256=m.digest(package), package_qa="PASS",
                      research_acceptance_contract_qa="PASS",owner_non_d1_scan_ready=True,
                      owner_non_d1_scan_approved=False,stage5_started=False,repository_mutations=0,
                      expansion_coverage_proof="PASS",source_games_rows=1,
                      non_d1_owner_scan_distinct_identities=1,non_d1_owner_scan_games=1)
        members = {**files,"stage4-status.json":raw(status),"stage3b-complete-checkpoint.zip":parent,
                   "stage4-research-package.zip":package}
        for n in ("non-d1-owner-scan.csv","non-d1-owner-scan.md","stage4-parent-sanity-check.json",
                  "stage4-research-check.json","stage4-package-qa.json"):
            members[n]=b"proof"
            (close/n).write_bytes(members[n])
        n="stage4-expansion-coverage-proof.json"
        members[n]=raw(dict(status="PASS",school_key="sample",research_base_sha="c"*40,
                            supplemental_game_count=1,publication_mutation=False))
        (close/n).write_bytes(members[n])
        cm=dict(status=m.COMPLETE,stage="STAGE_4",school_key="sample",protected_main_sha="a"*40,
                research_base_sha="c"*40,stage3b_parent_sha256=req["checkpoint_sha256"],
                six_file_package_sha256=m.digest(package),
                files=[dict(name=n,bytes=len(v),sha256=m.digest(v)) for n,v in members.items()])
        cp=zip_bytes({**members,"checkpoint-manifest.json":raw(cm)})
        (close/"sample-stage4-complete-checkpoint.zip").write_bytes(cp)
        status.update(checkpoint_sha256=m.digest(cp),checkpoint_path="unused")
        (close/"stage4-status.json").write_bytes(raw(status))
        (out/"stage4"/"stage4-status.json").write_bytes(raw(dict(status=m.COMPLETE,closeout=status,
                   stage3b_checkpoint_sha256=req["checkpoint_sha256"],school_key="sample",
                   research_base_sha="c"*40,repository_mutations=0)))
        (out/m.PROOF).write_bytes(raw(m.output_identity(req,out)))
        return req,close

    def test_scoped_stage4_requests_are_mode_school_runtime_and_input_bound(self):
        from research_stage4_runner import (
            STAGE4_CANDIDATE_REFS, REQUEST_PREFIX, stage4_candidate_ref, validate_stage4_ref,
        )
        req = {"school_key": "sample", "runtime_sha": "a"*40,
               "manifest_blob_sha": "b"*40, "checkpoint_sha256": "c"*64}
        for mode, legacy in STAGE4_CANDIDATE_REFS.items():
            req["validation_mode"] = mode
            ref = stage4_candidate_ref(req)
            validate_stage4_ref(req, ref)
            validate_stage4_ref(req, REQUEST_PREFIX + legacy)
            for wrong in (ref.replace("/sample/", "/other/"),
                          ref.replace("a"*40, "d"*40), ref + "x"):
                with self.assertRaises(ValueError):
                    validate_stage4_ref(req, wrong)
            for production in ("PROTECTED_MAIN", "STAGE4_AUTHOR"):
                with self.assertRaises(ValueError):
                    validate_stage4_ref({**req, "validation_mode": production}, ref)

    def test_stage4_main_guard_keeps_current_frozen_home_registry_fail_closed(self):
        from research_stage4_runner import require_stage4_main
        from unittest.mock import patch
        req = {"protected_main_sha": "a"*40, "school_key": "sample"}
        with patch("research_stage4_runner.git", return_value="true"):
            with self.assertRaisesRegex(ValueError, "full Git history"):
                require_stage4_main(None, req)
        with patch("research_stage4_runner.git", return_value="false"), \
             patch("research_stage7_runner.live_main", return_value="b"*40), \
             patch("research_stage7_runner.gittext", return_value="a"*40), \
             patch("research_stage7_runner.git", side_effect=[
                 b"", b"data/reference/frozen-home-venue-exceptions.csv\0"]):
            with self.assertRaisesRegex(ValueError, "unclassified/runtime/policy"):
                require_stage4_main(None, req)
        with patch("research_stage4_runner.git", return_value="false"), \
             patch("research_stage7_runner.live_main", return_value="b"*40), \
             patch("research_stage7_runner.gittext", return_value="a"*40), \
             patch("research_stage7_runner.git", side_effect=[
                 b"", b"schools/other/source-games.csv\0site/data/programs.json\0"]):
            self.assertEqual(require_stage4_main(None, req), "b"*40)

    def test_independent_artifact_verify(self):
        with tempfile.TemporaryDirectory() as d:
            out=Path(d); req,_=self.fixture(out)
            self.assertEqual(m.verify(req,out)["status"],"PASS")

    def test_changed_input_and_result_fail(self):
        for name in ("stage3b-checkpoint.zip","stage4/closeout/stage4-research-package.zip",
                     "stage4/closeout/sample-stage4-complete-checkpoint.zip",
                     "stage4/closeout/non-d1-owner-scan.csv"):
            with self.subTest(name=name), tempfile.TemporaryDirectory() as d:
                out=Path(d); req,_=self.fixture(out)
                p=out/name; p.write_bytes(p.read_bytes()+b"x")
                with self.assertRaises(ValueError): m.verify(req,out)

    def test_wrong_request_and_unapproved_boundary(self):
        with tempfile.TemporaryDirectory() as d:
            out=Path(d); req,close=self.fixture(out)
            with self.assertRaises(ValueError): m.verify({**req,"runtime_sha":"f"*40},out)
            p=close/"stage4-status.json"; s=json.loads(p.read_bytes()); s["stage5_started"]=True
            p.write_bytes(raw(s))
            with self.assertRaises(ValueError): m.verify(req,out)

    def test_wrong_git_checkout_cannot_execute(self):
        with tempfile.TemporaryDirectory() as d:
            out=Path(d); req,_=self.fixture(out)
            with patch.object(m,"git",return_value="f"*40), patch.object(m.subprocess,"run") as run:
                with self.assertRaises(ValueError): m.run(req,out,out)
                run.assert_not_called()

    def test_nonzero_permanent_exit_fails(self):
        with tempfile.TemporaryDirectory() as d:
            out=Path(d); req,_=self.fixture(out)
            with patch.object(m,"git",side_effect=["b"*40,"c"*40,"",""]), \
                 patch.object(m.subprocess,"run") as run:
                run.return_value.returncode=2
                with self.assertRaises(ValueError): m.run(req,out,out)
                self.assertEqual(run.call_count,2)
                self.assertIn("author",run.call_args.args[0])

    def test_exact_legacy_overtime_projection_and_independent_reconciliation(self):
        from research_stage4 import _project_overtime as author_overtime
        from research_stage4_closeout import _project_overtime as closeout_overtime
        for parser in (author_overtime, closeout_overtime):
            for token, count in (("ot-", "1"), ("2ot-", "2"), ("3ot-", "3"),
                                 ("OT", "1"), ("(2OT)", "2"), ("0", "0"), ("", "")):
                with self.subTest(parser=parser, token=token):
                    self.assertEqual(parser(token), count)
            for token in ("OT--", "OT-?", "OT-2", "maybe OT-", "2-OT"):
                self.assertEqual(parser(token), token)


    def test_legacy_dotted_date_and_literal_event_projection(self):
        from research_stage4 import _legacy_date_projection, _projection
        from research_stage4_closeout import expected_parent_values, compare_parent_semantics
        parent = dict(source_game_id="sample-1", research_game_id="sample-1",
                      season_label="1921-22", season="1921-22",
                      source_date_token="D.20", source_literal_line="D.20 Example W 30-13",
                      literal_source_line="D.20 Example W 30-13", source_event_context="EXAMPLE TOURNAMENT",
                      source_opponent_label="Example", canonical_opponent_key="example",
                      canonical_opponent_name="Example", result="W", team_score="30",
                      opponent_score="13", curated_site_type="UNKNOWN", game_type="REGULAR_SEASON")
        rows, defects = _projection([parent], [dict(canonical_opponent_key="example",
                                                   canonical_opponent_name="Example")], [], school_key="sample")
        row = rows[0]
        self.assertEqual(row["game_date"], "1921-12-20")
        self.assertEqual(row["raw_text"], parent["source_literal_line"])
        self.assertEqual(row["event_or_tournament"], parent["source_event_context"])
        for field in ("game_date", "raw_text", "event_or_tournament"):
            self.assertEqual(expected_parent_values(parent)[field], row[field])
            self.assertNotIn(field, {d.get("field") for d in defects})
            lost = {**row, field: ""}
            self.assertIn(field, {d["field"] for d in compare_parent_semantics(
                [parent], [lost], [], school_key="sample")})
        for token, season, iso in (("J.12", "1921-22", "1922-01-12"),
                                   ("F.29", "1923-24", "1924-02-29")):
            literal = token + " Example W 30-13"
            date, _, errors = _legacy_date_projection({**parent, "season_label":season,
                "source_date_token":token, "source_literal_line":literal,
                "literal_source_line":literal}, "sample-1")
            self.assertEqual(date, iso)
            self.assertFalse(errors)
        for bad in ({"source_date_token":"D.32"}, {"source_date_token":"D.21"},
                    {"literal_source_line":"D.21 Example W 30-13"}):
            self.assertTrue(_legacy_date_projection({**parent, **bad}, "sample-1")[2])
        self.assertEqual(_legacy_date_projection({**parent, "source_date_token":""}, "sample-1"),
                         ("", "", []))
