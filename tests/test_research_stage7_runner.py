import io
import json
import subprocess
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

from research_stage7_runner import (
    bind_inputs, validate_request, sha, zip_members, independent_verify,
    REQ_KEYS, STATUS, CANDIDATE_REF, CANDIDATE_PATHS,
    VENUE_ROLE_COMPATIBILITY_PATHS, authenticate_runtime, candidate_ref,
    require_compatible_main, ACCOUNTING_REGISTRY,
)


def archive(files):
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w") as z:
        for name, data in files.items():
            z.writestr(name, data)
    return out.getvalue()


def j(value):
    return json.dumps(value, sort_keys=True).encode()


def fixture():
    req = {k: "a"*40 for k in REQ_KEYS}
    req.update(mode="STAGE7_FREEZE_CANDIDATE_VALIDATION", school_key="sample",
               researched_inception_season="1901-1902", stage6_checkpoint_sha256="b"*64,
               stage6_receipt_path="research/sample/stage6.json",
               owner_scan_path="research/sample/owner.json", input_path="research/sample/input.zip")
    game = b"source_game_id,source_program_key\nG1,sample\n"
    opp = b"source_program_key,source_opponent_label,canonical_opponent_key,canonical_opponent_name,current_d1\nsample,Test,test,Test,No\n"
    venue = b"source_program_key,venue_key,venue_id,canonical_name,city,state\n"
    package = archive({"source-games.csv": game, "opponents.csv": opp, "venues.csv": venue,
                       "notes.md": b"notes", "source-notes.md": b"source evidence",
                       "conferences.csv": b"header\n"})
    scan = b"canonical_opponent_key,game_count\ntest,1\n"
    status = j(dict(school_key="sample", research_base_sha="a"*40, status=STATUS,
              research_acceptance="PASS", owner_non_d1_scan_approved=True,
              owner_scan_approval_commit="a"*40, owner_scan_csv_sha256=sha(scan),
              six_file_package_sha256=sha(package), source_games_rows=1))
    man = j(dict(school_key="sample", research_base_sha="a"*40, stage="STAGE_6",
                 status=STATUS, six_file_package_sha256=sha(package),
                 files=[dict(name=k, sha256=sha(v), bytes=len(v)) for k,v in
                        {"stage6-status.json":status,"stage6-research-package.zip":package}.items()]))
    receipt = dict(school_key="sample", stage="STAGE_6", status=STATUS,
                   stage6_complete=True, permanent_acceptance=dict(status="PASS",games=1),
                   independent_readback=dict(status="PASS"), owner_scan_approval="a"*40,
                   terminal_checkpoint=dict(sha256="b"*64,manifest_sha256=sha(man),
                                            accepted_six_file_sha256=sha(package)))
    owner = dict(school_key="sample",stage="STAGE_5",
                 status="COMPLETE_OWNER_NON_D1_SANITY_SCAN_APPROVED",
                 owner_non_d1_scan_approved=True,owner_approval=dict(csv_sha256=sha(scan)))
    cand = json.dumps(dict(source_program_key="sample",source_opponent_label="Test",
                          canonical_opponent_key="test",canonical_opponent_name="Test",current_d1="No"))
    import csv
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(["source_opponent_label","canonical_opponent_key","support_action","candidate_row_json"])
    writer.writerow(["Test","test","NEW_SUPPLEMENTAL",cand])
    files = {"stage6-checkpoint-manifest.json": man, "stage6-status.json": status,
             "stage6-research-package.zip": package,"owner-scan.csv":scan,
             "expansion-opponents.csv":buf.getvalue().encode(),
             "expansion-venues.csv":b"venue_key,support_action,candidate_row_json\n",
             "expansion-non-d1-scan.csv":b"opponent_key,supplemental_game_count\ntest,1\n",
             "expansion-season-accounting.csv":b"header\n",
             "expansion-exclusions.csv":b"header\n","expansion-residuals.csv":b"header\n",
             "expansion-baseline-correction-questions.csv":b"header\n"}
    raw = archive(files)
    req["input_sha256"] = sha(raw)
    return req, files, receipt, owner


class Stage7RunnerTests(unittest.TestCase):
    def test_exact_stage6_projection(self):
        req, files, receipt, owner = fixture()
        validate_request(req)
        payload, digest = bind_inputs(req,archive(files),receipt,owner)
        self.assertEqual(payload["expansion-source-games.csv"], b"source_game_id,source_program_key\nG1,sample\n")
        self.assertEqual(payload["expansion-source-notes.md"],b"source evidence")
        self.assertTrue(payload["expansion-notes.md"].startswith(b"notes"))
        from all_history_expansion_freeze import _validate_notes
        _validate_notes(payload, req["research_base_sha"], req["researched_inception_season"])
        self.assertEqual(digest,receipt["terminal_checkpoint"]["accepted_six_file_sha256"])

    def test_freeze_notes_metadata_preserves_original_and_unknown_inception(self):
        from research_stage7_runner import expansion_notes
        from all_history_expansion_freeze import _validate_notes
        req, *_ = fixture()
        req["researched_inception_season"] = ""
        original = "Exact accepted note — retained.\n".encode("utf-8")
        notes = expansion_notes(original, req)
        self.assertEqual(notes[:len(original)], original)
        self.assertIn(b"Competitive varsity inception: unknown", notes)
        self.assertIn(req["research_base_sha"].encode(), notes)
        payload = {"expansion-notes.md": notes,
                   "expansion-source-notes.md": b"original evidence"}
        _validate_notes(payload, req["research_base_sha"], "")
        with self.assertRaises(ValueError):
            _validate_notes(payload, "f"*40, "")
        with self.assertRaises(ValueError):
            _validate_notes(payload, req["research_base_sha"], "1902-1903")

    def test_reject_tampering_even_with_new_outer_hash(self):
        for name,value in (
            ("stage6-research-package.zip",b"wrong package"),
            ("stage6-status.json",b"{}"),
            ("owner-scan.csv",b"canonical_opponent_key,game_count\ntest,2\n"),
            ("expansion-source-games.csv",b"rewritten games"),
            ("expansion-non-d1-scan.csv",b"opponent_key,supplemental_game_count\ntest,2\n"),
            ("expansion-opponents.csv",b"source_opponent_label,canonical_opponent_key\nOther,test\n"),
        ):
            with self.subTest(name=name):
                req, files, receipt, owner = fixture()
                files[name] = value
                raw = archive(files)
                req["input_sha256"] = sha(raw)
                with self.assertRaises(ValueError):
                    bind_inputs(req,raw,receipt,owner)

    def test_reject_nonterminal_and_invalid_paths(self):
        req, files, receipt, owner = fixture()
        receipt["stage6_complete"] = False
        with self.assertRaises(ValueError):
            bind_inputs(req,archive(files),receipt,owner)
        req["input_path"] = "research/../main"
        with self.assertRaises(ValueError):
            validate_request(req)
        with self.assertRaises(ValueError):
            zip_members(archive({"../unsafe":b"x"}))

    def test_reject_missing_owner_approval(self):
        req, files, receipt, owner = fixture()
        owner["owner_non_d1_scan_approved"] = False
        with self.assertRaises(ValueError):
            bind_inputs(req,archive(files),receipt,owner)

    def test_runtime_candidate_paths_and_stale_main(self):
        req, *_ = fixture()
        req["runtime_sha"] = "c"*40
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            paths = CANDIDATE_PATHS | VENUE_ROLE_COMPATIBILITY_PATHS | {
                "tools/all_history_expansion_freeze.py", "tools/expansion_venue_relationships.py"
            }
            changed = CANDIDATE_PATHS
            for path in paths:
                p = repo/path
                p.parent.mkdir(parents=True,exist_ok=True)
                p.write_bytes(b"exact")
            def fake(repo,*args):
                if args == ("rev-parse","--is-shallow-repository"): return "false"
                if args == ("show","-s","--format=%P","HEAD"): return "c"*40
                if args == ("show","-s","--format=%P","c"*40): return "a"*40
                if args == ("diff","--name-only","c"*40,"HEAD"):
                    return ".github/research-stage7-freeze-request.json"
                if args == ("diff","--name-only","a"*40,"c"*40):
                    return "\n".join(sorted(changed))
                raise AssertionError(args)
            with patch("research_stage7_runner.live_main",return_value="a"*40), \
                 patch("research_stage7_runner.gittext",side_effect=fake), \
                 patch("research_stage7_runner.git",return_value=b"exact"), \
                 patch("research_stage7_runner.subprocess.run"):
                authenticate_runtime(repo,req,CANDIDATE_REF)
                authenticate_runtime(repo,req,candidate_ref(req))
                with self.assertRaises(ValueError):
                    authenticate_runtime(repo,req,candidate_ref(req).replace('/sample/', '/other/'))
                changed = VENUE_ROLE_COMPATIBILITY_PATHS
                authenticate_runtime(repo,req,CANDIDATE_REF)
                changed = VENUE_ROLE_COMPATIBILITY_PATHS | {"schools/boise-state/venues.csv"}
                with self.assertRaisesRegex(ValueError, "candidate changed paths differ"):
                    authenticate_runtime(repo,req,CANDIDATE_REF)
                changed = VENUE_ROLE_COMPATIBILITY_PATHS - {"tests/test_expansion_venue_relationships.py"}
                with self.assertRaisesRegex(ValueError, "candidate changed paths differ"):
                    authenticate_runtime(repo,req,CANDIDATE_REF)
                changed = CANDIDATE_PATHS
                with self.assertRaises(ValueError):
                    authenticate_runtime(repo,req,CANDIDATE_REF+"-wrong")
                with patch("research_stage7_runner.require_compatible_main",side_effect=ValueError("incompatible main")):
                    with self.assertRaises(ValueError):
                        authenticate_runtime(repo,req,CANDIDATE_REF)

    def test_stage7_main_compatibility_real_git_history(self):
        req, *_ = fixture()
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            def g(*args):
                return subprocess.check_output(["git", "-C", tmp, *args], stderr=subprocess.DEVNULL).decode().strip()
            def write(path, value):
                dest = repo / path
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_text(value)
            def commit(message):
                g("add", ".")
                g("commit", "-m", message)
                return g("rev-parse", "HEAD")
            g("init", "-b", "main")
            g("config", "user.email", "test@example.invalid")
            g("config", "user.name", "test")
            g("remote", "add", "origin", tmp)
            registry = {"schema_version": 1,
                        "authority_type": "OWNER_APPROVED_EARLY_HISTORY_ACCOUNTING_CLOSEOUT",
                        "cases": [{"school_key": "sample", "owner_disposition": "original"}]}
            write(ACCOUNTING_REGISTRY, json.dumps(registry))
            write("data/reference/programs.csv", "program_key,name\nsample,Sample\nother,Other\n")
            write("tools/research_stage7_runner.py", "runtime")
            write("docs/research-portable-execution.md", "policy")
            bound = commit("bound")
            req["protected_main_sha"] = bound
            def check(observed):
                with patch("research_stage7_runner.live_main", return_value=observed):
                    return require_compatible_main(repo, req)
            self.assertEqual(check(bound), bound)
            write("schools/other/source-games.csv", "new data")
            write("data/canonical/games.csv", "new canonical")
            write("data/reference/programs.csv", "program_key,name\nsample,Sample\nother,Updated\n")
            write("site/data/programs.json", "{}")
            registry["cases"].append({"school_key": "other", "owner_disposition": "new"})
            write(ACCOUNTING_REGISTRY, json.dumps(registry))
            compatible = commit("unrelated integration")
            self.assertEqual(check(compatible), compatible)
            for path, value, reason in (
                ("schools/sample/source-games.csv", "bad", "target school package"),
                ("data/reference/programs.csv", "program_key,name\nsample,Changed\nother,Updated\n", "target reference authority"),
                (ACCOUNTING_REGISTRY, json.dumps({**registry, "cases": [{"school_key":"sample", "owner_disposition":"changed"}]}), "target accounting authority"),
                ("tools/research_stage7_runner.py", "new runtime", "unclassified/runtime/policy"),
                ("docs/research-portable-execution.md", "new policy", "unclassified/runtime/policy"),
                ("data/reference/unknown-authority.csv", "new", "unclassified/runtime/policy"),
            ):
                g("reset", "--hard", compatible)
                write(path, value)
                moved = commit("incompatible")
                with self.assertRaisesRegex(ValueError, reason):
                    check(moved)
            g("reset", "--hard", compatible)
            g("checkout", "-b", "side", bound)
            write("site/side.txt", "side")
            side = commit("side")
            g("checkout", "main")
            g("merge", "--no-ff", "side", "-m", "merge side")
            req["protected_main_sha"] = side
            with self.assertRaisesRegex(ValueError, "first-parent"):
                check(g("rev-parse", "HEAD"))

    def test_independent_rejects_substituted_payload_before_verifier(self):
        req, files, receipt, owner = fixture()
        payload,digest = bind_inputs(req,archive(files),receipt,owner)
        from research_stage7_runner import report_identity
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            (out/"author-receipt.json").write_bytes(j(report_identity(req,digest,
                dict(school_key="sample",research_base_sha="a"*40), "AUTHOR")))
            (out/"expansion-research-freeze.zip").write_bytes(archive(
                {**payload,"expansion-source-games.csv":b"wrong","expansion-freeze.json":b"{}"}))
            with patch("research_stage7_runner.verify_expansion") as verify:
                with self.assertRaises(ValueError):
                    independent_verify(out,req,payload,digest,out)
                verify.assert_not_called()


if __name__ == "__main__":
    unittest.main()
