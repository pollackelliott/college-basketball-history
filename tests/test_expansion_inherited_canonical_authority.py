"""Regression: completed sealed reciprocal corrections may be inherited, never invented."""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

from expansion_implementation_stage1 import (
    _completed_inherited_canonical_corrections,
    _sealed_canonical_decision,
    canonical_bytes, render_csv, sha256,
)
from remote_implementation_expansion_startup import require_stage1_control_authority
from remote_implementation_io import Stop


def git(repo, *args):
    return subprocess.run(
        ["git", "-C", str(repo), *args], check=True,
        capture_output=True, text=True,
    ).stdout.strip()


def row(game_id, **changes):
    result = {
        "canonical_game_id": game_id, "season_label": "2000-2001",
        "game_date": "2001-01-01", "team_a_key": "rival",
        "team_b_key": "sample", "team_a_score": "70", "team_b_score": "67",
        "result_winner_team_key": "rival", "overtime_periods": "",
        "site_type": "TEAM_A_HOME", "venue_key": "", "notes": "",
    }
    result.update(changes)
    return result


def decision(game_id, field, **changes):
    ot = field == "overtime_periods"
    action = "APPLY_LITERAL_OVERTIME_PATCH" if ot else "USE_SOURCE"
    result = {
        "decision_id": f"DEC-{game_id}", "source_game_id": f"SRC-{game_id}",
        "category": "literal_overtime_patch" if ot else "discrepancy",
        "canonical_game_id": game_id, "field_name": field,
        "decision": action, "allowed_actions": [action, "LEAVE_UNRESOLVED"],
        "resolution_basis": "Exact frozen institutional evidence.",
        "season_label": "2000-2001", "source_game_date": "2001-01-01",
        "canonical_game_date": "2001-01-01",
        "canonical_value": "70-67", "source_value": "60-57",
        "canonical_patch": {"overtime_periods": "1"} if ot else {},
        "source_patch": {"overtime_periods": "1"} if ot else {},
    }
    if ot:
        result.update({
            "literal_overtime_expected": "1",
            "literal_overtime_canonical_values": {game_id: ""},
            "literal_overtime_identity_review": False,
            "literal_overtime_frozen_raw": "Wot 70-67",
        })
    result.update(changes)
    return result


class SealedCanonicalDecisionTests(unittest.TestCase):
    def test_exact_score_and_literal_overtime(self):
        before = row("G-1")
        after = row("G-1", team_a_score="60", team_b_score="57", venue_key="gym")
        score = decision("G-1", "score")
        self.assertEqual(
            _sealed_canonical_decision(before, after, "rival", [score])["after_values"],
            {"team_a_score": "60", "team_b_score": "57"},
        )
        ot = decision("G-1", "overtime_periods")
        self.assertEqual(
            _sealed_canonical_decision(
                before, row("G-1", overtime_periods="1"), "rival", [ot]
            )["after_values"], {"overtime_periods": "1"},
        )

    def test_combined_neutral_home_literal_ot_and_exact_site_clear(self):
        before = row("G-1", site_type="NEUTRAL", designated_home_team_key="",
                     venue_key="old-arena", venue_id="V-1", site_city="City", site_state="ST")
        after = dict(before, site_type="TEAM_B_HOME", designated_home_team_key="sample",
                     overtime_periods="1", venue_key="", venue_id="", site_city="", site_state="")
        site = decision("G-1", "site_type", decision_id="DEC-SITE",
                        canonical_value="NEUTRAL", source_value="TEAM_B_HOME")
        ot = decision("G-1", "overtime_periods", decision_id="DEC-OT")
        receipt = _sealed_canonical_decision(before, after, "rival", [site, ot])
        self.assertEqual(receipt["field_name"], "site_type+overtime_periods")
        self.assertEqual(receipt["site_projection_before"]["venue_id"], "V-1")
        self.assertEqual(receipt["site_projection_after"]["venue_id"], "")
        for target, decisions in (
            (after, [site]), (after, [ot]), (after, [site, ot, ot]),
            (after, [site, dict(ot, source_game_id="OTHER")]),
            (after, [site, dict(ot, literal_overtime_expected="2")]),
            (dict(after, designated_home_team_key="rival"), [site, ot]),
            (dict(after, venue_id="V-2"), [site, ot]),
            (dict(after, site_city="Different"), [site, ot]),
            (dict(after, team_a_score="71"), [site, ot]),
        ):
            with self.subTest(target=target, decisions=decisions):
                self.assertIsNone(_sealed_canonical_decision(before, target, "rival", decisions))

    def test_unapproved_or_mismatched_decisions_fail_closed(self):
        before = row("G-1")
        after = row("G-1", team_a_score="60", team_b_score="57")
        score = decision("G-1", "score")
        cases = [
            (before, after, "other", [score]),
            (before, after, "rival", [dict(score, decision="KEEP_CANONICAL")]),
            (before, after, "rival", [dict(score, source_value="61-57")]),
            (before, after, "rival", [score, score]),
            (before, dict(after, site_type="NEUTRAL"), "rival", [score]),
            (before, dict(after, team_a_key="different"), "rival", [score]),
            (before, dict(after, team_a_score="50"), "rival", [score]),
            (before, dict(after, result_winner_team_key="sample"), "rival", [score]),
            (before, row("G-1", overtime_periods="2"), "rival",
             [decision("G-1", "overtime_periods")]),
            (row("G-1", overtime_periods="1"), row("G-1", overtime_periods="2"),
             "rival", [decision("G-1", "overtime_periods")]),
        ]
        for case in cases:
            with self.subTest(case=case):
                self.assertIsNone(_sealed_canonical_decision(*case))


    def test_exact_date_site_and_combined_score_site(self):
        before = row("G-1", date_precision="EXACT", designated_home_team_key="rival")
        day = decision("G-1", "game_date", source_game_date="2001-01-02",
                       canonical_value="2001-01-01", source_value="2001-01-02")
        site = decision("G-1", "site_type", decision_id="DEC-SITE",
                        canonical_value="TEAM_A_HOME", source_value="TEAM_B_HOME")
        score = decision("G-1", "score", decision_id="DEC-SCORE")
        shifted = dict(before, game_date="2001-01-02")
        moved = dict(before, site_type="TEAM_B_HOME", designated_home_team_key="sample")
        both = dict(moved, team_a_score="60", team_b_score="57")
        self.assertEqual(_sealed_canonical_decision(before, shifted, "rival", [day])["after_values"],
                         {"game_date": "2001-01-02"})
        self.assertEqual(_sealed_canonical_decision(before, moved, "rival", [site])["field_name"],
                         "site_type")
        receipt = _sealed_canonical_decision(before, both, "rival", [score, site])
        self.assertEqual(len(receipt["sealed_field_decisions"]), 2)
        self.assertEqual(set(receipt["historical_changed_fields"]),
                         {"team_a_score", "team_b_score", "site_type", "designated_home_team_key"})
        for after, decisions in (
            (shifted, [dict(day, source_value="2001-01-03")]),
            (shifted, [dict(day, source_game_date="2001-01-01")]),
            (shifted, [dict(day, decision="KEEP_CANONICAL")]),
            (moved, [dict(site, canonical_value="TEAM_B_HOME")]),
            (dict(moved, designated_home_team_key="rival"), [site]),
            (both, [score]), (both, [site]), (both, [score, site, site]),
            (both, [score, dict(site, source_game_id="OTHER")]),
            (dict(both, result_winner_team_key="sample"), [score, site]),
            (dict(shifted, overtime_periods="1"), [day]),
        ):
            with self.subTest(after=after, decisions=decisions):
                self.assertIsNone(_sealed_canonical_decision(before, after, "rival", decisions))


class CompletedInheritedCanonicalAuthorityTests(unittest.TestCase):
    def fixture(self, repo, *, proof="PASS", decision_mode="USE_SOURCE",
                later_drift=False, tampered_plan=False):
        git(repo, "init", "-b", "main")
        git(repo, "config", "user.email", "test@example.com")
        git(repo, "config", "user.name", "Test")
        canonical = repo / "data/canonical/games.csv"
        canonical.parent.mkdir(parents=True)
        before = {
            "G-1": row("G-1"), "G-2": row("G-2"),
            "G-3": row("G-3"),
        }
        after = {
            "G-1": row("G-1", team_a_score="60", team_b_score="57",
                       venue_key="gym"),
            "G-2": row("G-2", overtime_periods="1"),
            "G-3": row("G-3", team_a_score="71"),
        }
        fields = list(before["G-1"])

        def write_rows(rows):
            canonical.write_bytes(render_csv(fields, list(rows.values())))

        write_rows(before)
        git(repo, "add", "data/canonical/games.csv")
        git(repo, "commit", "-m", "frozen baseline")
        base = git(repo, "rev-parse", "HEAD")
        git(repo, "checkout", "-b", "school-lane")
        write_rows(after)
        plan = {
            "school_key": "rival", "blockers": [],
            "approval": {"approved_by": "project-owner", "approved_at": "2001-01-02"},
            "decisions": [
                decision("G-1", "score", decision=decision_mode),
                decision("G-2", "overtime_periods"),
            ],
        }
        seal = sha256(canonical_bytes(plan)[:-1])
        plan["approved_plan_hash"] = seal
        if tampered_plan:
            plan["approval"]["approved_at"] = "2001-01-03"
        plan_path = repo / f"data/reconciliation/onboarding-decisions/rival-{seal[:12]}.json"
        plan_path.parent.mkdir(parents=True)
        plan_path.write_bytes(canonical_bytes(plan))
        git(repo, "add", "data/canonical/games.csv", str(plan_path))
        git(repo, "commit", "-m", "sealed apply")
        target = git(repo, "rev-parse", "HEAD")
        git(repo, "checkout", "main")
        git(repo, "merge", "--no-ff", "school-lane", "-m", "published release")
        merge = git(repo, "rev-parse", "HEAD")
        if later_drift:
            after["G-1"] = dict(after["G-1"], team_a_score="61")
            write_rows(after)
            git(repo, "add", "data/canonical/games.csv")
            git(repo, "commit", "-m", "unproven later historical drift")
        main = git(repo, "rev-parse", "HEAD")
        if proof == "MISSING":
            return base, main, before, after
        git(repo, "checkout", "-b", "control")
        request_id = "rival-release-production-0001"
        state = {
            "accepted_request_ids": [request_id],
            "consumed_request_ids": [] if proof == "UNCONSUMED" else [request_id],
            "abandoned_request_ids": [request_id] if proof == "ABANDONED" else [],
        }
        request = {
            "kind": "REMOTE_IMPLEMENTATION_REQUEST",
            "request_id": request_id, "school_key": "rival",
            "operation": "RELEASE_PRODUCTION_PROOF",
            "target_branch": "data/rival-onboarding", "target_sha": target,
            "expected_protected_main_sha": merge, "merge_sha": merge, "pr_number": 12,
        }
        checkpoint = {
            "kind": "REMOTE_IMPLEMENTATION_EXACT_PRODUCTION_CHECKPOINT",
            "status": "PRODUCTION_PROOF_PASS", "request_id": request_id,
            "school_key": "rival", "request_sha256": sha256(canonical_bytes(request)),
            "merge_sha": merge, "protected_main_sha": merge,
            "merge_parent_main": target if proof == "WRONG_PARENT" else base,
            "merge_parent_onboarding": target,
            "pr_number": 12, "pr_head_sha": target, "production_deployment_id": 123,
            "merged": True, "production_proof": True,
            "owner_gate_2_approved": proof != "NO_GATE2",
        }
        verification = {
            "kind": "REMOTE_IMPLEMENTATION_EXACT_PRODUCTION_VERIFICATION",
            "status": "COMPLETE", "exact_production_equivalence": "PASS",
            "request_id": request_id, "school_key": "rival",
            "merge_sha": merge, "pr_number": 12, "pr_head_sha": target,
            "production_deployment_id": 123, "merged": True, "production_proof": True,
            "owner_gate_2_approved": True,
            "checkpoint_sha256": (
                "0" * 64 if proof == "WRONG_HASH" else sha256(canonical_bytes(checkpoint))
            ),
        }
        control = repo / ".remote-implementation"
        cp = control / "checkpoints/rival" / request_id
        vp = control / "verifications/rival" / request_id
        cp.mkdir(parents=True)
        vp.mkdir(parents=True)
        (control / "control-state.json").write_bytes(canonical_bytes(state))
        (cp / "request.json").write_bytes(canonical_bytes(request))
        (cp / "checkpoint-manifest.json").write_bytes(canonical_bytes(checkpoint))
        (vp / "production-verification.json").write_bytes(canonical_bytes(verification))
        git(repo, "add", ".remote-implementation")
        git(repo, "commit", "-m", "independent completed Production authority")
        git(repo, "update-ref", "refs/remotes/origin/remote-control",
            git(repo, "rev-parse", "HEAD"))
        git(repo, "checkout", "--detach", main)
        return base, main, before, after

    def run_fixture(self, **options):
        with tempfile.TemporaryDirectory() as directory:
            repo = Path(directory)
            base, main, before, after = self.fixture(repo, **options)
            return _completed_inherited_canonical_corrections(
                repo, base, main, before, after, sorted(before)
            )

    def test_exact_completed_release_inherits_only_sealed_historical_delta(self):
        receipts = self.run_fixture()
        self.assertEqual([r["canonical_game_id"] for r in receipts], ["G-1", "G-2"])
        self.assertEqual(receipts[0]["decision"], "USE_SOURCE")
        self.assertEqual(receipts[1]["decision"], "APPLY_LITERAL_OVERTIME_PATCH")
        self.assertEqual(len(receipts[0]["approved_plan_hash"]), 64)
        self.assertEqual(len(receipts[0]["current_main_row_sha256"]), 64)
        report = {"current_main_reconciliation": {
            "completed_canonical_corrections": receipts,
            "control_authority_sha": receipts[0]["control_authority_sha"],
        }}
        require_stage1_control_authority(report, receipts[0]["control_authority_sha"])
        with self.assertRaises(Stop):
            require_stage1_control_authority(report, "0" * 40)

    def test_unproven_or_tampered_release_never_inherits(self):
        for proof in ("MISSING", "WRONG_HASH", "WRONG_PARENT", "NO_GATE2",
                      "UNCONSUMED", "ABANDONED"):
            with self.subTest(proof=proof):
                self.assertEqual(self.run_fixture(proof=proof), [])
        self.assertEqual(self.run_fixture(tampered_plan=True), [])

    def test_current_values_must_match_the_exact_sealed_release(self):
        self.assertEqual(
            [r["canonical_game_id"] for r in self.run_fixture(later_drift=True)],
            ["G-2"],
        )
        self.assertEqual(
            [r["canonical_game_id"] for r in self.run_fixture(decision_mode="KEEP_CANONICAL")],
            ["G-2"],
        )


if __name__ == "__main__":
    unittest.main()
