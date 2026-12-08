"""Read-only exact candidate rehearsal for a correction census serialization failure.

A pending independent census is not accepted authority for Gate 1. This route
authenticates the archived census only as a regression baseline; it writes no
controller or basketball state and cannot persist a live verification PASS.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

from remote_implementation_stage2_census import (
    add_existing_onboarding_worktree, run_stage2_census_tool,
    verify_phase0_authority, STAGE2_ARTIFACT_NAMES,
)
from stage2_candidate_runtime_rehearsal import candidate_changed_paths, validate_candidate_scope

FIELDS = {"site_type", "venue_id", "venue_key", "site_city", "site_state"}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args], text=True).strip()


def authenticate(control):
    state = json.loads((control / ".remote-implementation/control-state.json").read_bytes())
    last = state.get("last_operation") or {}
    require(state.get("lifecycle_state") == "IDLE"
            and state.get("transaction_state") == "COMPLETE"
            and state.get("recovery_required") is False
            and all(v is None for k, v in state.items() if k.startswith("active_")),
            "pending correction census requires idle completed control")
    require(last.get("operation") == "STAGE2_CENSUS"
            and last.get("stage2_status") == "CAPABILITY_CENSUS_READY"
            and last.get("fresh_runner_verification") == "PENDING"
            and last.get("remote_stage2_census_equivalence") == "PENDING",
            "not an independently pending ready census")
    school, rid = last.get("school_key", ""), last.get("request_id", "")
    require(all(re.fullmatch(r"[a-z0-9][a-z0-9-]*", v) for v in (school, rid)),
            "invalid correction school/request")
    require(rid in state.get("accepted_request_ids", [])
            and rid in state.get("consumed_request_ids", [])
            and rid not in state.get("abandoned_request_ids", []), "unbound census request")
    path = ".remote-implementation/checkpoints/" + school + "/" + rid + "/checkpoint-manifest.json"
    require(last.get("checkpoint_manifest_path") == path, "checkpoint path mismatch")
    raw = (control / path).read_bytes()
    require(digest(raw) == last.get("checkpoint_manifest_sha256"), "checkpoint hash mismatch")
    manifest = json.loads(raw)
    request = json.loads((control / ".remote-implementation/request.json").read_bytes())
    require(manifest.get("kind") == "REMOTE_IMPLEMENTATION_STAGE2_CENSUS_CHECKPOINT"
            and manifest.get("target_authority_kind") == "POST_PUBLICATION_CORRECTION"
            and manifest.get("command_exit_code") == 0
            and manifest.get("target_branch") == f"data/{school}-correction"
            and all(manifest.get(k) == last.get(k) for k in
                    ("request_id", "school_key", "target_branch", "target_sha",
                     "protected_main_sha", "stage2_status", "decision_universe_sha256",
                     "capability_census_sha256")), "checkpoint authority mismatch")
    require(request.get("kind") == "REMOTE_IMPLEMENTATION_REQUEST"
            and request.get("operation") == "STAGE2_CENSUS"
            and all(request.get(k) == last.get(k) for k in
                    ("school_key", "request_id", "target_branch", "target_sha"))
            and request.get("expected_protected_main_sha") == last.get("protected_main_sha")
            and all(request.get(k) == manifest.get(k) for k in
                    ("integration_freeze_sha256", "semantic_snapshot_sha256"))
            and request.get("authority", {}).get("stage2_census") is True
            and all(v is False for k,v in request["authority"].items() if k != "stage2_census"),
            "request authority mismatch")
    require(request.get("correction_integration_freeze") == {
        "path": manifest.get("correction_integration_freeze_path"),
        "sha256": manifest.get("correction_integration_freeze_sha256")},
        "correction Freeze reference mismatch")
    require(not request.get("historical_game_type_challenge"), "unsupported additional challenge")
    proof = manifest.get("tracked_mutation_proof") or {}
    require(proof.get("tracked_stage2_mutation") == "NONE"
            and proof.get("before_head_sha") == proof.get("after_head_sha") == last["target_sha"]
            and proof.get("before_tree_sha") == proof.get("after_tree_sha") == manifest.get("target_tree_sha")
            and proof.get("before_status") == proof.get("after_status") == "",
            "census was not read-only")
    preflight = manifest.get("preflight") or {}
    count = preflight.get("decision_count")
    require(isinstance(count, int) and count > 0
            and preflight.get("blocker_count") == 0
            and preflight.get("decision_categories") == {"correction_site_patch": count},
            "unsupported pending census topology")
    hashes = manifest.get("artifact_sha256") or {}
    require(set(hashes) == set(STAGE2_ARTIFACT_NAMES)
            and set(manifest.get("artifact_normalized_sha256") or {}) == set(hashes),
            "incomplete archived artifacts")
    for name, h in hashes.items():
        require(digest((control / path).with_name(name).read_bytes()) == h,
                "archived artifact hash mismatch: " + name)
    plan = json.loads((control / path).with_name("plan.json").read_bytes())
    require(len(plan.get("decisions") or []) == count, "plan count mismatch")
    for item in plan["decisions"]:
        require(item.get("category") == "correction_site_patch"
                and set(item.get("canonical_site_expected") or {}) == FIELDS,
                "unsupported correction plan shape")
    return path, manifest, request, plan


def comparable(plan):
    # Only wall-clock timestamp and JSON object key ordering are irrelevant.
    # No field, list member, value, evidence, or historical decision is dropped.
    return {k:v for k,v in plan.items() if k != "created_at"}


def validate_replay(manifest, archived, result, actual):
    require(result["stage2_status"] == manifest["stage2_status"]
            and result["status"]["preflight"] == manifest["preflight"]
            and result["tracked_mutation_proof"]["tracked_stage2_mutation"] == "NONE",
            "candidate changed census status, preflight, or tracked state")
    require(comparable(actual) == comparable(archived), "candidate changed complete plan semantics")
    require(all(list(d["canonical_site_expected"]) == sorted(FIELDS)
                for d in actual["decisions"]), "site fields remain nondeterministic")
    expected = manifest["artifact_normalized_sha256"]
    found = result["artifact_normalized_sha256"]
    require(set(found) == set(expected)
            and all(found[k] == expected[k] for k in expected if k != "plan.json"),
            "non-plan artifact equivalence failed")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--control", type=Path, required=True)
    p.add_argument("--candidate", type=Path, required=True)
    p.add_argument("--control-sha", required=True)
    p.add_argument("--candidate-sha", required=True)
    p.add_argument("--main-sha", required=True)
    p.add_argument("--checkpoint", required=True)
    p.add_argument("--diag", type=Path, required=True)
    a = p.parse_args()
    control, candidate = a.control.resolve(), a.candidate.resolve()
    require(git(control, "rev-parse", "HEAD") == a.control_sha
            and git(candidate, "rev-parse", "HEAD") == a.candidate_sha, "checkout changed")
    path, manifest, request, archived = authenticate(control)
    require(path == a.checkpoint and manifest["protected_main_sha"] == a.main_sha,
            "selected authority differs")
    changed, scoped_main = candidate_changed_paths(candidate, a.main_sha, a.candidate_sha)
    validate_candidate_scope(changed)
    require(scoped_main == a.main_sha, "current main differs from pending census")
    authority = verify_phase0_authority(request, a.control_sha, source_repo=control)
    require(authority["target_authority_kind"] == "POST_PUBLICATION_CORRECTION"
            and authority["phase0_target_sha"] == request["target_sha"],
            "correction authority changed")
    worktree = add_existing_onboarding_worktree(request["target_branch"],
        request["target_sha"], request["school_key"], source_repo=candidate)
    require(git(worktree, "rev-parse", "HEAD^{tree}") == manifest["target_tree_sha"],
            "target tree mismatch")
    out = a.diag.resolve()
    out.mkdir(parents=True, exist_ok=True)
    results = []
    try:
        for seed in ("1", "2"):
            os.environ["PYTHONHASHSEED"] = seed
            result = run_stage2_census_tool(worktree, request["school_key"],
                authority["freeze_bytes"], out / ("seed-" + seed), tool_repo=candidate)
            plan = json.loads((worktree / ".onboarding" / request["school_key"] / "plan.json").read_bytes())
            validate_replay(manifest, archived, result, plan)
            results.append(result["artifact_normalized_sha256"])
        require(results[0] == results[1], "candidate replay hashes differ across seeds")
        require(git(worktree, "rev-parse", "HEAD") == request["target_sha"]
                and not git(worktree, "status", "--porcelain", "--untracked-files=all"),
                "candidate mutated target")
    finally:
        git(candidate, "worktree", "remove", "--force", str(worktree))
        git(candidate, "branch", "-D", "remote-stage2-census/%s-%s" %
            (request["school_key"], request["target_sha"][:12]))
    require(git(candidate, "ls-remote", "origin", "refs/heads/" + request["target_branch"]).split()
            == [request["target_sha"], "refs/heads/" + request["target_branch"]],
            "live target changed")
    require(not git(control, "status", "--porcelain", "--untracked-files=all")
            and not git(candidate, "status", "--porcelain", "--untracked-files=all"),
            "checkout mutated")
    summary = {"kind": "PENDING_CORRECTION_CENSUS_CANDIDATE_REHEARSAL",
               "candidate_sha": a.candidate_sha, "control_commit": a.control_sha,
               "candidate_scope_main_sha": scoped_main, "target_branch": request["target_branch"],
               "target_sha": request["target_sha"], "decision_universe_sha256": manifest["decision_universe_sha256"],
               "normalized_artifact_sha256": results[0], "tracked_mutation": "NONE",
               "candidate_equivalence": "PASS", "live_verification_authority": False}
    (out / "pending-correction-census-summary.json").write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n")
    print(json.dumps(summary, sort_keys=True))


if __name__ == "__main__":
    main()
