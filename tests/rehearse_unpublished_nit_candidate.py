#!/usr/bin/env python3
"""Read-only exact unpublished NIT correction witness. No ref publication or seal authority."""
from __future__ import annotations
import argparse
import csv
import hashlib
import io
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from contextlib import contextmanager

RUNTIME = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RUNTIME / "tools"))
from remote_implementation_io import git_show_bytes, sha256_bytes
from remote_implementation_stage2_census import tracked_worktree_state
from remote_implementation_release_readiness import verify_release_readiness_authority
from remote_implementation_stage2_proposal import verify_stage2_proposal_authority, run_stage2_proposal_tool
from remote_implementation_stage2_census import run_stage2_census_tool
from stage2_candidate_runtime_rehearsal import candidate_changed_paths, validate_candidate_scope
from postseason_classification_review import row_fingerprint, literal_nit_evidence
from onboarding_hardening import fill_review_from_map, TECHNICAL_PREVIEW_APPROVED_BY, TECHNICAL_PREVIEW_APPROVED_AT
from onboarding_plan import approve_plan
from game_assertion_store import read_game_assertions, read_game_assertions_at_git
import onboard_school


def require(ok, reason):
    if not ok:
        raise RuntimeError("UNPUBLISHED_NIT_CANDIDATE:" + reason)


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args], text=True).strip()


@contextmanager
def isolated_preapply_worktree(repo, target, predecessor):
    """Local-only named branch at the authenticated predecessor, never the live ref."""
    branch = "unpublished-nit-rehearsal/" + target.parent.name
    git(repo, "worktree", "add", "-b", branch, str(target), predecessor)
    try:
        state = tracked_worktree_state(target)
        require(state["head_sha"] == predecessor and not state["status"]
                and git(target, "branch", "--show-current") == branch,
                "PREAPPLY_WORKTREE_AUTHORITY")
        onboard_school.ensure_package_checkpoint(target)
        yield target
    finally:
        git(repo, "worktree", "remove", "--force", str(target))
        git(repo, "branch", "-D", branch)


def remote_sha(repo, branch):
    ref = "refs/heads/" + branch
    parts = git(repo, "ls-remote", "origin", ref).split()
    require(len(parts) == 2 and parts[1] == ref, "REMOTE_REF_INVALID")
    return parts[0]


def doc(repo, commit, path, expected=None):
    raw = git_show_bytes(commit, path, cwd=repo)
    require(expected is None or sha256_bytes(raw) == expected, "HASH_MISMATCH:" + path)
    return json.loads(raw)


def csv_at(repo, commit, path):
    return list(csv.DictReader(io.StringIO(git_show_bytes(commit, path, cwd=repo).decode("utf-8-sig"))))


def keyed(rows, key):
    values = {key(row): row for row in rows}
    require(len(values) == len(rows), "DUPLICATE_ROW_KEY")
    return values


def normalized_row(row, digest):
    # The seal identifier embedded in an audit note changes on a new seal.
    # Remove only that exact identifier, not any historical field or other note.
    return {k: (v.replace(digest, "<SEAL>").replace(digest[:12], "<SEAL12>")
                if k in {"notes", "reconciliation_notes", "resolution_basis"} and isinstance(v, str)
                else v) for k, v in row.items()}


def prove_rows(old_rows, new_rows, key, expected, field, old_hash, new_hash):
    old = keyed(old_rows, key)
    new = keyed(new_rows, key)
    require(old.keys() == new.keys(), "ROW_IDENTITY_SET_CHANGED:" + field)
    changed = set()
    for identity, row in old.items():
        before = normalized_row(row, old_hash)
        after = normalized_row(new[identity], new_hash)
        if before == after:
            continue
        require(identity in expected and before.get(field) == "POSTSEASON"
                and after.get(field) == "NIT"
                and {k: v for k, v in before.items() if k != field} ==
                    {k: v for k, v in after.items() if k != field},
                "UNAUTHORIZED_ROW_DELTA:" + str(identity) + ":" +
                ",".join(sorted(k for k in before.keys() | after.keys() if before.get(k) != after.get(k))))
        changed.add(identity)
    require(changed == expected, "EXACT_NIT_POPULATION_MISMATCH:" + field)
    return len(changed)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--control", type=Path, required=True)
    parser.add_argument("--candidate-sha", required=True)
    parser.add_argument("--control-commit", required=True)
    parser.add_argument("--packet-reference", required=True)
    parser.add_argument("--diag", type=Path, required=True)
    args = parser.parse_args()
    control = args.control.resolve()
    diag = args.diag.resolve()
    diag.mkdir(parents=True, exist_ok=True)
    match = re.fullmatch(r"([0-9a-f]{40}):(transport/[a-zA-Z0-9_./-]+\.json):([0-9a-f]{64})", args.packet_reference)
    require(match is not None and ".." not in Path(match[2]).parts, "PACKET_REFERENCE_INVALID")
    packet = doc(control, match[1], match[2], match[3])
    require(packet["kind"] == "NEW_MEXICO_FINAL_PREVIEW_CORRECTIVE_SCOPE_RECOVERY", "PACKET_KIND_INVALID")
    school = packet["exclusive_implementation_owner"]
    main_sha, g, p = (packet[k] for k in ("protected_main_sha", "sealed_apply_successor", "preapply_predecessor"))
    branch = "data/" + school + "-onboarding"
    state = doc(control, args.control_commit, ".remote-implementation/control-state.json")
    require(git(control, "rev-parse", "HEAD") == args.control_commit == packet["control_commit"]
            and state["current_sequence"] == packet["controller_sequence"]
            and state["lifecycle_state"] == "IDLE" and not state["recovery_required"]
            and state["transaction_state"] == "ABANDONED_NOT_ATTEMPTED"
            and state["last_operation"]["recovered_request_id"] == packet["preview"]["failed_request"]
            and git(RUNTIME, "rev-parse", "HEAD") == args.candidate_sha
            and remote_sha(control, branch) == g and remote_sha(control, "main") == main_sha,
            "LIVE_AUTHORITY_CHANGED")
    paths, scope_main = candidate_changed_paths(RUNTIME, main_sha, args.candidate_sha)
    validate_candidate_scope(paths)
    require(scope_main == main_sha, "CANDIDATE_BASE_CHANGED")
    git(control, "fetch", "--no-tags", "origin", "refs/heads/" + branch)
    require(git(control, "rev-parse", g + "^") == p, "SEALED_PARENT_CHANGED")
    # Use the original fully guarded readiness proof, not the transport packet
    # alone, to authenticate the old sealed tree and all durable sidecars.
    ready_request_path = ".remote-implementation/requests/" + school + "-release-readiness-0001/request.json"
    ready_request = doc(control, args.control_commit, ready_request_path)
    require(ready_request["target_sha"] == g and ready_request["approved_plan_hash"] == packet["approved_plan_hash"],
            "SEALED_READINESS_BINDING")
    release = verify_release_readiness_authority(ready_request, args.control_commit, source_repo=control)
    require(release["manifest"]["base_commit"] == p, "SEALED_RELEASE_BASE")
    proposal_dir = ".remote-implementation/checkpoints/" + school + "/" + school + "-stage2-proposal-0002/"
    manifest = doc(control, args.control_commit, proposal_dir + "checkpoint-manifest.json")
    require(manifest["stage2_status"] == "OWNER_GATE_1_READY" and manifest["target_sha"] == p
            and manifest["recommendation_map_sha256"] == packet["recommendation_map_sha256"]
            and manifest["decision_universe_sha256"] == packet["decision_universe_sha256"]
            and manifest["integration_freeze_sha256"] == packet["integration_freeze_sha256"],
            "OLD_PROPOSAL_BINDING")
    proposal = doc(control, args.control_commit, proposal_dir + "request.json", manifest["request_sha256"])
    authority = verify_stage2_proposal_authority(proposal, args.control_commit, source_repo=control)
    old_plan = doc(control, args.control_commit, proposal_dir + "plan.json", manifest["artifact_sha256"]["plan.json"])
    old_map = doc(control, args.control_commit, proposal_dir + "recommendation-map.json", manifest["recommendation_map_sha256"])
    require(len(old_map["decisions"]) == len(old_plan["decisions"]) == 355, "OLD_DECISION_COUNT")
    source_path = "schools/" + school + "/source-games.csv"
    old_source = keyed(csv_at(control, p, source_path), lambda row: row["source_game_id"])
    corrections = packet["supplemental_proposed_decisions"]
    require(len(corrections) == 2 and len({row["source_game_id"] for row in corrections}) == 2,
            "CORRECTION_POPULATION")
    challenges = []
    for item in corrections:
        row = old_source[item["source_game_id"]]
        require(literal_nit_evidence(row) and row["raw_text"] == item["raw_text"]
                and row["game_date"] == item["date"] and row["normalized_opponent_key"] == item["opponent"]
                and item["source_patch"] == {"curated_game_type": "NIT"}
                and item["prior"] == "POSTSEASON" and item["proposed"] == "NIT",
                "FROZEN_LITERAL_EVIDENCE_CHANGED")
        challenges.append({"source_game_id": row["source_game_id"],
                           "source_row_sha256": row_fingerprint(row),
                           "challenge_type": "LITERAL_POSTSEASON_TO_NIT",
                           "expected_source_game_type": "POSTSEASON", "proposed_source_game_type": "NIT",
                           "evidence_basis": "Exact accepted corrective scope checkpoint: " + item["raw_text"]})
    challenge_path = diag / "historical-game-type-challenge.json"
    challenge_path.write_text(json.dumps({"schema_version": 1, "kind": "STAGE2_HISTORICAL_GAME_TYPE_CHALLENGES",
        "school_key": school, "authority_basis": "Explicit Control Center unpublished-seal correction scope; rehearsal only.",
        "challenges": challenges}, sort_keys=True, ensure_ascii=False, indent=2) + "\n")
    with tempfile.TemporaryDirectory(prefix="unpublished-nit-candidate-") as scratch:
        root = Path(scratch)
        target = root / "preapply"
        with isolated_preapply_worktree(control, target, p):
            before = tracked_worktree_state(target)
            census = run_stage2_census_tool(target, school, authority["freeze_bytes"], diag / "census",
                tool_repo=RUNTIME, historical_game_type_challenge_path=challenge_path,
                phase0_preview_bytes=authority.get("phase0_preview_bytes"))
            artifacts = target / ".onboarding" / school
            for name in ("implementation-stage2-status.json",
                         "implementation-stage2-capability-census.json", "plan.json"):
                if (artifacts / name).is_file():
                    shutil.copy2(artifacts / name, diag / "census" / name)
            require(census["stage2_status"] == "CAPABILITY_CENSUS_READY", "CENSUS_BLOCKED")
            plan_path = artifacts / "plan.json"
            plan = json.loads(plan_path.read_bytes())
            old = keyed(old_plan["decisions"], lambda row: row["decision_id"])
            new = keyed(plan["decisions"], lambda row: row["decision_id"])
            expected_ids = {row["decision_id"] for row in corrections}
            require(new.keys() - old.keys() == expected_ids and old.keys() <= new.keys(), "UNEXPECTED_DECISION_POPULATION")
            for identity, decision in old.items():
                require(decision == new[identity], "OLD_DECISION_CHANGED:" + identity)
            for item in corrections:
                identity = item["decision_id"]
                decision = new[identity]
                require(decision["literal_nit_challenge"] is True and decision["source_game_id"] == item["source_game_id"]
                        and decision["allowed_actions"] == ["APPLY_POSTSEASON_CLASSIFICATION_PATCH"]
                        and decision["source_value"] == "POSTSEASON" and decision["proposed_game_type"] == "NIT",
                        "NEW_DECISION_WIDENED")
                old_map["decisions"][identity] = "APPLY_POSTSEASON_CLASSIFICATION_PATCH"
                old_map["source_patch_by_decision"][identity] = {"curated_game_type": "NIT"}
                old_map["basis_by_decision"][identity] = "Exact Control Center correction scope: " + item["raw_text"]
            map_path = diag / "supplemental-recommendation-map.json"
            map_path.write_text(json.dumps(old_map, sort_keys=True, ensure_ascii=False, indent=2) + "\n")
            universe = census["status"]["preflight"]["decision_universe_sha256"]
            result = run_stage2_proposal_tool(target, school, authority["freeze_bytes"], map_path, universe, diag / "proposal",
                tool_repo=RUNTIME, historical_game_type_challenge_path=challenge_path,
                venue_reconciliation_bytes=authority.get("venue_reconciliation_bytes"),
                phase0_preview_bytes=authority.get("phase0_preview_bytes"))
            for name in ("plan.json", "review.csv", "review.md", "implementation-stage2-status.json",
                         "last-rehearsal-site-gate.json"):
                if (artifacts / name).is_file():
                    shutil.copy2(artifacts / name, diag / name)
            require(result["stage2_status"] == "OWNER_GATE_1_READY", "PERMANENT_PROPOSAL_BLOCKED")
            # Reuse the permanent review parser and transactional implementation
            # against a second disposable copy. This is a technical preview seal
            # hash only, not a durable owner seal or publication.
            filled = root / "review.csv"
            filled.write_bytes((artifacts / "review.csv").read_bytes())
            fill_review_from_map(filled, map_path)
            approved, preview_hash = approve_plan(target, plan_path, filled,
                TECHNICAL_PREVIEW_APPROVED_BY, approved_at=TECHNICAL_PREVIEW_APPROVED_AT)
            require(preview_hash == result["status"]["proposal_rehearsal"]["approved_plan_hash_preview"],
                    "PREVIEW_HASH_CHANGED")
            copy = root / "disposable-apply"
            onboard_school.copy_repository(target, copy, school_key=school)
            onboard_school.execute_approved_in_place(copy, approved)
            source_ids = {row["source_game_id"] for row in corrections}
            game_ids = {row["sealed_canonical_game_id"] for row in corrections}
            old_hash = packet["approved_plan_hash"]
            def csv_file(path):
                with (copy / path).open(encoding="utf-8-sig", newline="") as handle:
                    return list(csv.DictReader(handle))
            source_changes = prove_rows(csv_at(control, g, source_path), csv_file(source_path),
                lambda r: r["source_game_id"], source_ids, "curated_game_type", old_hash, preview_hash)
            canonical_path = "data/canonical/games.csv"
            canonical_changes = prove_rows(csv_at(control, g, canonical_path), csv_file(canonical_path),
                lambda r: r["canonical_game_id"], game_ids, "game_type", old_hash, preview_hash)
            # Compare the complete sharded assertion union. Use exact target
            # assertion identity; don't permit changes on reciprocal evidence.
            old_assertions = read_game_assertions_at_git(control, g, csv_at)
            _, new_assertions = read_game_assertions(copy)
            assertion_key = lambda r: (r["source_program_key"], r["source_game_id"], r["canonical_game_id"])
            expected_assertions = {(school, x["source_game_id"], x["sealed_canonical_game_id"]) for x in corrections}
            assertion_changes = prove_rows(old_assertions, new_assertions, assertion_key,
                expected_assertions, "curated_game_type", old_hash, preview_hash)
            team_path = "site/data/teams/" + school + ".json"
            old_team = doc(control, g, team_path)
            new_team = json.loads((copy / team_path).read_bytes())
            prove_rows(old_team["games"], new_team["games"], lambda r: r["canonical_game_id"],
                       game_ids, "game_type", old_hash, preview_hash)
            feed_path = "site/data/primary-home-history.json"
            old_feed = doc(control, g, feed_path)
            new_feed = json.loads((copy / feed_path).read_bytes())
            arena = packet["arena"]
            overlays = new_feed.get("annotation_overrides", {}).get(school, [])
            require(len(overlays) == 1 and overlays[0]["venue_id"] == arena["venue_id"]
                    and overlays[0]["former_names"] == arena["required_former_names"]
                    and overlays[0]["display_years"] == arena["required_display_years"],
                    "ARENA_ANNOTATION_MISMATCH")
            overlay = new_feed["annotation_overrides"].pop(school)
            require(old_feed == new_feed, "UNRELATED_CHRONOLOGY_CHANGED")
            require(tracked_worktree_state(target) == before, "PREAPPLY_WORKTREE_MUTATION")
            require(remote_sha(control, branch) == g and remote_sha(control, "main") == main_sha
                    and remote_sha(control, "control/remote-implementation") == args.control_commit,
                    "REMOTE_AUTHORITY_CHANGED_DURING_REHEARSAL")
            summary = {"kind": "UNPUBLISHED_NIT_CORRECTION_CANDIDATE_REHEARSAL",
                "candidate_sha": args.candidate_sha, "control_commit": args.control_commit,
                "protected_main_sha": main_sha, "sealed_successor": g, "preapply_predecessor": p,
                "preserved_old_decisions": 355, "supplemental_decisions": sorted(expected_ids),
                "decision_universe_sha256": universe, "recommendation_map_sha256": sha256_bytes(map_path.read_bytes()),
                "approved_plan_hash_preview": preview_hash, "stage2_status": "OWNER_GATE_1_READY",
                "exact_source_type_changes": source_changes, "exact_canonical_type_changes": canonical_changes,
                "exact_assertion_type_changes": assertion_changes, "arena_overlay": overlay,
                "tracked_mutation": "NONE", "owner_gate_1_supplemental_approved": False, "owner_gate_2": False}
            (diag / "unpublished-nit-candidate-summary.json").write_text(json.dumps(summary, sort_keys=True, indent=2) + "\n")
            print("EXACT_UNPUBLISHED_NIT_CORRECTION_CANDIDATE=PASS")


if __name__ == "__main__":
    main()
