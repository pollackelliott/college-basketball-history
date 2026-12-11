"""Direct active-school card correction: exact sealed data, Preview, G+C and CAS proof."""
from __future__ import annotations

import copy
import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from card_presentation import BEGIN, END, ASSET, direct_asset, make_card_asset, split_config, verify_delta
from remote_implementation_control import (
    RemoteImplementationError, canonical_json_bytes, initial_control_state,
    sha256_bytes, validate_request, verify_request_predecessor,
)
from remote_implementation_io import Stop
from remote_implementation_presentation_refresh import (
    PresentationRefreshStop, git, presentation_refresh_tree_plan, verify_presentation_successor,
)
from remote_implementation_presentation_transaction import prepare_presentation_successor
from remote_implementation_presentation_publish import writeahead_contents, validate_presentation_intent
from remote_implementation_presentation_release_boundary import verify_presentation_dual_release_boundary
from test_remote_implementation_presentation_admission import request as legacy_request

ORIGINAL_G = "f22441629b5f88cde16e5949602a4853babe299c"
SCHOOL = "rice"
PREVIEW = "rice-preview-before-card-0001"
PR = 790
DEPLOYMENT = 8445945020


def spec(entry):
    return {"owner_instruction": "Fixture: approved Rice arena presentation and conference label test",
            "preview_request_id": PREVIEW, "pr_number": PR,
            "preview_deployment_id": DEPLOYMENT, "entry": entry}


def sample_spec():
    return spec({"conference": [{"expected": ["american", "2023-2024", "",
                  "American Athletic Conference", "primary"], "name": "American (display test)"}]})


class DirectCardAdmissionTests(unittest.TestCase):
    def test_exact_unapproved_preview_binding(self):
        req = legacy_request()
        req["direct_card"] = sample_spec()
        state = initial_control_state()
        state["last_operation"] = {
            "operation": "RELEASE_PREVIEW_VERIFY",
            "fresh_runner_verification": "PASS", "remote_release_preview_equivalence": "PASS",
            "gate2_status": "OWNER_GATE_2_READY", "owner_gate_2_approved": False,
            "school_key": req["school_key"], "target_branch": req["target_branch"],
            "target_sha": req["target_sha"], "pr_head_sha": req["target_sha"],
            "protected_main_sha": req["expected_protected_main_sha"],
            "request_id": PREVIEW, "pr_number": PR, "preview_deployment_id": DEPLOYMENT,
        }
        def check(s, r):
            raw = canonical_json_bytes(s)
            r["previous_control_state_sha256"] = sha256_bytes(raw)
            verify_request_predecessor(s, raw, r["previous_control_state_commit"], r,
                                       r["expected_protected_main_sha"])
        check(state, req)
        for field, bad in (
            ("owner_gate_2_approved", True), ("fresh_runner_verification", "PENDING"),
            ("remote_release_preview_equivalence", "FAIL"),
            ("operation", "RELEASE_GATE2_APPROVAL"), ("pr_number", PR + 1),
            ("preview_deployment_id", DEPLOYMENT + 1), ("pr_head_sha", "9" * 40),
            ("school_key", "other"), ("protected_main_sha", "1" * 40),
        ):
            with self.subTest(field=field):
                other = copy.deepcopy(state)
                other["last_operation"][field] = bad
                with self.assertRaisesRegex(RemoteImplementationError, "DIRECT_CARD_PREVIEW_AUTHORITY"):
                    check(other, copy.deepcopy(req))
        for field, bad in (("owner_instruction", ""), ("entry", {"historical": []}),
                           ("pr_number", True), ("preview_deployment_id", "invalid")):
            altered = copy.deepcopy(req)
            altered["direct_card"][field] = bad
            with self.assertRaises(RemoteImplementationError):
                validate_request(altered)
        altered = copy.deepcopy(req)
        altered["operation"] = "RELEASE_READINESS"
        with self.assertRaises(RemoteImplementationError):
            validate_request(altered)


class DirectCardSealedDataTests(unittest.TestCase):
    def setUp(self):
        if subprocess.check_output(["git", "-C", str(ROOT), "rev-parse",
                                    "--is-shallow-repository"]).strip() == b"true":
            self.skipTest("exact immutable sealed fixture requires full Git history")
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name)
        git(self.repo, "init", "-b", "main")
        git(self.repo, "config", "user.name", "Fixture")
        git(self.repo, "config", "user.email", "fixture@example.invalid")
        def read(path):
            return subprocess.check_output(["git", "-C", str(ROOT), "show", ORIGINAL_G + ":" + path])
        raw = (ROOT / ASSET).read_bytes()
        before, after, config = split_config(raw)
        self.entry = copy.deepcopy(config["programs"].pop(SCHOOL))
        self.entry["conference"] = sample_spec()["entry"]["conference"]
        self.spec = spec(self.entry)
        self.original_asset = before + BEGIN + b"\n" + json.dumps(config, ensure_ascii=False, indent=2).encode() + b"\n    " + END + after
        self.write(ASSET, self.original_asset)
        self.write(".gitignore", b".onboarding/\n")
        self.write("data/canonical/games.csv", b"prior,0\n")
        self.main = self.commit("fixture protected renderer")
        git(self.repo, "checkout", "-b", "sealed")
        paths = ["site/data/teams/rice.json", "site/data/primary-home-history.json",
                 "site/data/venue-name-periods.json", "site/data/manifest.json"]
        for path in paths:
            self.write(path, read(path))
        self.write("data/canonical/games.csv", b"prior,0\nsealed,1\n")
        self.sealed = self.commit("fixture with actual immutable Rice public inputs")
        self.tree = git(self.repo, "rev-parse", self.sealed + "^{tree}")
        self.changed = sorted(paths + ["data/canonical/games.csv"])
        self.hashes = {path: hashlib.sha256((self.repo / path).read_bytes()).hexdigest()
                       for path in self.changed}
        self.asset, self.renderer = direct_asset(self.repo, self.sealed, self.main, SCHOOL, self.spec)
        self.blob = subprocess.check_output(["git", "-C", str(self.repo), "hash-object", "--stdin"],
                                            input=self.asset).decode().strip()

    def write(self, path, raw):
        dest = self.repo / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(raw)

    def commit(self, message):
        git(self.repo, "add", "--all")
        git(self.repo, "commit", "-m", message)
        return git(self.repo, "rev-parse", "HEAD")

    def plan(self, **kwargs):
        args = {"sealed_commit_sha": self.sealed, "repair_main_sha": self.main,
                "expected_sealed_tree_sha": self.tree, "expected_asset_blob_sha": self.blob,
                "direct_card": self.spec, "school_key": SCHOOL}
        args.update(kwargs)
        return presentation_refresh_tree_plan(self.repo, **args)

    def test_actual_sealed_renderer_one_asset_and_dual_boundary(self):
        self.assertEqual(self.renderer["games"], 2781)
        self.assertEqual(self.renderer["changed_cards"], ["home", "conference"])
        self.assertEqual(self.renderer["data_mutation"], "NONE")
        # The archived request is canonical sorted JSON; exact asset is stable.
        canonical_spec = json.loads(canonical_json_bytes(self.spec))
        self.assertEqual(make_card_asset(self.original_asset, SCHOOL, canonical_spec), self.asset)
        before = split_config(self.original_asset)[2]["programs"]
        after = split_config(self.asset)[2]["programs"]
        self.assertEqual({k:v for k,v in after.items() if k != SCHOOL}, before)
        plan = self.plan()
        self.assertEqual(plan["direct_card_renderer_proof"], self.renderer)
        self.assertEqual(plan["allowed_changed_paths"], [ASSET])
        successor = git(self.repo, "commit-tree", plan["candidate_tree_sha"],
                        "-p", self.sealed, "-m", "one guarded presentation child")
        proof = verify_presentation_successor(
            self.repo, sealed_commit_sha=self.sealed, successor_sha=successor,
            repair_main_sha=self.main, expected_sealed_tree_sha=self.tree,
            expected_asset_blob_sha=self.blob, direct_card=self.spec, school_key=SCHOOL)
        self.assertEqual(proof["fresh_tree_equivalence"], "PASS")
        self.assertEqual(verify_delta(self.repo, self.sealed, successor, SCHOOL)["status"], "PASS")
        self.assertEqual(git(self.repo, "rev-parse", "HEAD"), self.sealed)
        git(self.repo, "checkout", "--detach", successor)
        result = verify_presentation_dual_release_boundary(
            self.repo, school_key=SCHOOL,
            original_release_manifest={"school_key": SCHOOL, "base_commit": self.main,
                "approved_plan_hash": "f"*64, "changed_paths": self.changed},
            approved_plan_hash="f"*64, original_apply_base_sha=self.main,
            original_sealed_sha=self.sealed, original_sealed_tree_sha=self.tree,
            original_changed_paths=self.changed, original_changed_file_sha256=self.hashes,
            original_deleted_paths=[], presentation_successor_sha=successor,
            source_protected_main_sha=self.main, accepted_site_blob_sha=self.blob,
            direct_card=self.spec)
        self.assertEqual(result["presentation_tree_equivalence"], "PASS")
        self.assertEqual(result["direct_card_renderer_proof"], self.renderer)
        self.assertFalse(result["owner_gate_2_approved"])
        print("DIRECT_CARD_ACTUAL_SEALED_REHEARSAL=PASS 2781 games; both cards; exact G+C")

    def test_prepare_intent_and_tamper_refusal(self):
        req = legacy_request()
        req.update({"school_key": SCHOOL, "target_branch": "data/rice-onboarding",
                    "target_sha": self.sealed, "repair_main_sha": self.main,
                    "expected_protected_main_sha": self.main, "sealed_tree_sha": self.tree,
                    "accepted_asset_blob_sha": self.blob, "direct_card": self.spec})
        original = {"kind": "REMOTE_IMPLEMENTATION_STAGE2_SEALED_APPLY_SUCCESSOR",
                    "actual_published_target_sha": self.sealed, "prepared_tree_sha": self.tree,
                    "approved_plan_hash": req["approved_plan_hash"],
                    "release_manifest_sha256": req["release_manifest_sha256"]}
        raw = canonical_json_bytes(original)
        req["stage2_apply_successor"]["sha256"] = sha256_bytes(raw)
        from remote_implementation_io import git_show_bytes
        def read(commit, path, *, cwd):
            if path == req["stage2_apply_successor"]["path"]:
                return raw
            return git_show_bytes(commit, path, cwd=cwd)
        with patch("remote_implementation_presentation_transaction.verify_release_readiness_authority",
                   return_value={"target_sha": self.sealed, "sidecars":{"pr-body.md":b"Approved school"}}), \
             patch("remote_implementation_presentation_transaction.git_show_bytes", side_effect=read), \
             patch("remote_implementation_release_preview.check_pr_identity") as pr:
            prepared = prepare_presentation_successor(req, "a"*40, repo=self.repo)
        self.assertEqual(pr.call_args.kwargs["pr_number"], PR)
        self.assertEqual(pr.call_args.kwargs["target_sha"], self.sealed)
        self.assertEqual(prepared["direct_card_renderer_proof"], self.renderer)
        self.assertEqual(prepared["direct_card"], self.spec)
        self.assertEqual(git(self.repo, "rev-parse", "HEAD"), self.sealed)
        intent = writeahead_contents(request=req, request_bytes=canonical_json_bytes(req),
            prepared=prepared, global_lock_commit="a"*40, protected_main_sha=self.main,
            proof_sha256=sha256_bytes(canonical_json_bytes(prepared)))
        self.assertEqual(validate_presentation_intent(req, intent, repo=self.repo)["direct_card_renderer_proof"], self.renderer)
        corrupt = copy.deepcopy(intent)
        corrupt["direct_card"]["pr_number"] += 1
        with self.assertRaises(Stop):
            validate_presentation_intent(req, corrupt, repo=self.repo)
        corrupt = copy.deepcopy(req)
        corrupt["direct_card"]["entry"]["home"]["expected"][0][2] = "1900-01"
        with self.assertRaises(Stop):
            validate_presentation_intent(corrupt, intent, repo=self.repo)

    def test_fail_closed_wrong_blob_main_and_historical_guard(self):
        with self.assertRaisesRegex(PresentationRefreshStop, "SOURCE_BLOB_MISMATCH"):
            self.plan(expected_asset_blob_sha="0"*40)
        wrong = copy.deepcopy(self.spec)
        wrong["entry"]["home"]["expected"][0][2] = "1900-01"
        with self.assertRaisesRegex(PresentationRefreshStop, "home guard rejected"):
            self.plan(direct_card=wrong)
        wrong = copy.deepcopy(self.spec)
        wrong["entry"]["conference"][0]["expected"][1] = "1900-1901"
        with self.assertRaisesRegex(PresentationRefreshStop, "conference guard rejected"):
            self.plan(direct_card=wrong)
        plan = self.plan()
        successor = git(self.repo, "commit-tree", plan["candidate_tree_sha"], "-p", self.sealed, "-m", "candidate")
        with self.assertRaisesRegex(PresentationRefreshStop, "sealed presentation renderer differs"):
            self.plan(repair_main_sha=successor)
        self.write(ASSET, self.asset)
        self.write("data/canonical/games.csv", b"tampered\n")
        bad = self.commit("extra historical mutation")
        with self.assertRaises(PresentationRefreshStop):
            verify_presentation_successor(self.repo, sealed_commit_sha=self.sealed,
                successor_sha=bad, repair_main_sha=self.main, expected_sealed_tree_sha=self.tree,
                expected_asset_blob_sha=self.blob, direct_card=self.spec, school_key=SCHOOL)


if __name__ == "__main__":
    unittest.main()
