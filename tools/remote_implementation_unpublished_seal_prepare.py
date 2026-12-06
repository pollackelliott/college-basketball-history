#!/usr/bin/env python3
"""Owner-approved unpublished NIT preparation candidate; no remote publication."""
from __future__ import annotations
import argparse
import csv
from collections import Counter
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
from remote_implementation_io import git_show_bytes, sha256_bytes, Stop
from remote_implementation_stage2_census import tracked_worktree_state
from remote_implementation_release_readiness import verify_release_readiness_authority
from remote_implementation_stage2_proposal import verify_stage2_proposal_authority, run_stage2_proposal_tool
from remote_implementation_stage2_census import run_stage2_census_tool
from stage2_candidate_runtime_rehearsal import candidate_changed_paths, validate_candidate_scope
from postseason_classification_review import row_fingerprint, literal_nit_evidence
from game_assertion_store import read_game_assertions_at_git, assertion_relative_paths_at_git
from remote_implementation_stage2_gate1_fill import run_stage2_gate1_fill_tool
from remote_implementation_stage2_preseal import run_stage2_preseal_rehearsal_tool
from remote_implementation_stage2_seal import run_stage2_gate1_seal_tool, verify_sealed_plan_bytes
from remote_implementation_stage2_apply import run_sealed_apply_tool, add_detached_worktree
from remote_implementation_unpublished_seal_boundary import verify_supplemental_decisions, verify_apply_boundary, prepare_local_envelope
from remote_implementation_control import validate_control_state
import onboard_school


def require(ok, reason):
    if not ok:
        raise Stop("UNPUBLISHED_NIT_CANDIDATE:" + reason)


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args], text=True).strip()


@contextmanager
def isolated_preapply_worktree(repo, target, predecessor):
    """Local-only named branch at the authenticated predecessor, never the live ref."""
    branch = "unpublished-nit-rehearsal/" + target.parent.name
    git(repo, "worktree", "add", "-b", branch, str(target), predecessor)
    from remote_implementation_io import configure_git
    configure_git(target)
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
    parser.add_argument("--approval-reference", required=True)
    parser.add_argument("--expected-main", required=True)
    parser.add_argument("--diag", type=Path, required=True)
    args = parser.parse_args()
    prepare(args)


def prepare(args):
    """Prepare local Git objects; caller owns the independently checked control lock."""
    control = args.control.resolve()
    diag = args.diag.resolve()
    diag.mkdir(parents=True, exist_ok=True)
    match = re.fullmatch(r"([0-9a-f]{40}):(transport/new-mexico-stage2-recommendations/0017-supplemental-owner-gate1-approval\.json):([0-9a-f]{40})", args.approval_reference)
    require(match is not None, "APPROVAL_REFERENCE_INVALID")
    git(control, "fetch", "--no-tags", "origin", "refs/heads/transport/new-mexico-stage2-recommendations-20261202")
    git(control, "merge-base", "--is-ancestor", match[1], "FETCH_HEAD")
    require(git(control, "rev-parse", match[1] + ":" + match[2]) == match[3], "APPROVAL_BLOB_CHANGED")
    approval = doc(control, match[1], match[2])
    owner, binding, validation = approval["owner_approval"], approval["authority"], approval["validation"]
    require(approval["kind"] == "NEW_MEXICO_SUPPLEMENTAL_OWNER_GATE_1_APPROVAL_RECOVERY"
            and approval["status"] == "SUPPLEMENTAL_HISTORICAL_AUTHORITY_APPROVED_GUARDED_SUPERSESSION_NOT_YET_AVAILABLE"
            and approval["school_key"] == binding["exclusive_implementation_owner"] == "new-mexico"
            and owner["verbatim"] == "Approved. Proceed"
            and approval["live_publication"] is False and approval["live_gate1_seal_created"] is False
            and approval["owner_gate_2"] is False and approval["release_pr"] == 763
            and validation["technical_preview_not_owner_seal"] is True
            and validation["tracked_mutation"] == "NONE", "APPROVAL_NOT_EXACT")
    prefix = str(Path(match[2]).parent) + "/"
    packet = doc(control, binding["scope_checkpoint_commit"], prefix + "0016-final-preview-corrective-scope.json",
                 binding["scope_checkpoint_sha256"])
    require(packet["kind"] == "NEW_MEXICO_FINAL_PREVIEW_CORRECTIVE_SCOPE_RECOVERY"
            and owner["decisions"] == packet["supplemental_proposed_decisions"]
            and packet["arena"] == validation["arena_overlay"]
            and binding["controller_sha"] == packet["control_commit"]
            and binding["original_sealed_successor"] == packet["sealed_apply_successor"]
            and binding["preapply_predecessor"] == packet["preapply_predecessor"]
            and binding["original_seal_sha256"] == packet["approved_plan_hash"]
            and binding["integration_freeze_sha256"] == packet["integration_freeze_sha256"]
            and binding["research_freeze_commit"] == packet["research_freeze_commit"]
            and binding["protected_main_sha"] == validation["merge_sha"],
            "APPROVED_SCOPE_BINDING_CHANGED")
    approved_map_bytes = git_show_bytes(match[1], prefix + "0017-supplemental-recommendation-map.json", cwd=control)
    approved_challenge_bytes = git_show_bytes(match[1], prefix + "0017-historical-game-type-challenge.json", cwd=control)
    require(sha256_bytes(approved_map_bytes) == validation["recommendation_map_sha256"]
            and sha256_bytes(approved_challenge_bytes) == validation["challenge_sha256"],
            "APPROVED_INPUT_BYTES_CHANGED")
    school = packet["exclusive_implementation_owner"]
    main_sha, g, p = args.expected_main, packet["sealed_apply_successor"], packet["preapply_predecessor"]
    git(control, "merge-base", "--is-ancestor", packet["protected_main_sha"], main_sha)
    branch = "data/" + school + "-onboarding"
    authority_control = binding["controller_sha"]
    predecessor_control = getattr(args, "predecessor_control", args.control_commit)
    git(control, "merge-base", "--is-ancestor", authority_control, predecessor_control)
    git(control, "merge-base", "--is-ancestor", predecessor_control, args.control_commit)
    git(control, "merge-base", "--is-ancestor", binding["protected_main_sha"], main_sha)
    validate_candidate_scope(git(control, "diff", "--name-only", binding["protected_main_sha"], main_sha).splitlines())
    state = doc(control, authority_control, ".remote-implementation/control-state.json")
    require(doc(control, predecessor_control, ".remote-implementation/control-state.json") == state,
            "PREDECESSOR_CONTROLLER_STATE_CHANGED")
    require(getattr(args, "expected_target", g) == g
            and getattr(args, "expected_preapply", p) == p, "REQUEST_TARGET_BINDING_CHANGED")
    validate_control_state(state)
    require(git(control, "rev-parse", "HEAD") == args.control_commit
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
    ready_request = doc(control, authority_control, ready_request_path)
    require(ready_request["target_sha"] == g and ready_request["approved_plan_hash"] == packet["approved_plan_hash"],
            "SEALED_READINESS_BINDING")
    release = verify_release_readiness_authority(ready_request, authority_control, source_repo=control)
    require(release["manifest"]["base_commit"] == p, "SEALED_RELEASE_BASE")
    original_proof = doc(control, authority_control, ready_request["stage2_apply_successor"]["path"], ready_request["stage2_apply_successor"]["sha256"])
    original_proof["release_manifest"] = release["manifest"]
    original = verify_apply_boundary(control, school_key=school, predecessor_sha=p, applied_sha=g, proof=original_proof, approved_bytes=release["sidecars"]["approved-plan.json"])
    proposal_dir = ".remote-implementation/checkpoints/" + school + "/" + school + "-stage2-proposal-0002/"
    manifest = doc(control, authority_control, proposal_dir + "checkpoint-manifest.json")
    require(manifest["stage2_status"] == "OWNER_GATE_1_READY" and manifest["target_sha"] == p
            and manifest["recommendation_map_sha256"] == packet["recommendation_map_sha256"]
            and manifest["decision_universe_sha256"] == packet["decision_universe_sha256"]
            and manifest["integration_freeze_sha256"] == packet["integration_freeze_sha256"],
            "OLD_PROPOSAL_BINDING")
    proposal = doc(control, authority_control, proposal_dir + "request.json", manifest["request_sha256"])
    authority = verify_stage2_proposal_authority(proposal, authority_control, source_repo=control)
    old_plan = doc(control, authority_control, proposal_dir + "plan.json", manifest["artifact_sha256"]["plan.json"])
    old_map = doc(control, authority_control, proposal_dir + "recommendation-map.json", manifest["recommendation_map_sha256"])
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
    require(challenge_path.read_bytes() == approved_challenge_bytes, "APPROVED_CHALLENGE_CHANGED")
    require(sha256_bytes(authority["freeze_bytes"]) == binding["integration_freeze_sha256"], "FREEZE_CHANGED")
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
            require(map_path.read_bytes() == approved_map_bytes and universe == validation["decision_universe_sha256"], "APPROVED_MAP_OR_UNIVERSE_CHANGED")
            result = run_stage2_proposal_tool(target, school, authority["freeze_bytes"], map_path, universe, diag / "proposal",
                tool_repo=RUNTIME, historical_game_type_challenge_path=challenge_path,
                venue_reconciliation_bytes=authority.get("venue_reconciliation_bytes"),
                phase0_preview_bytes=authority.get("phase0_preview_bytes"))
            for name in ("plan.json", "review.csv", "review.md", "implementation-stage2-status.json",
                         "last-rehearsal-site-gate.json"):
                if (artifacts / name).is_file():
                    shutil.copy2(artifacts / name, diag / name)
            require(result["stage2_status"] == "OWNER_GATE_1_READY", "PERMANENT_PROPOSAL_BLOCKED")
            # The owner has approved precisely the supplemental packet. Use
            # the permanent fill, readiness, owner seal and transactional apply
            # in an isolated worktree. Never publish this candidate seal.
            plan_bytes, review_bytes = plan_path.read_bytes(), (artifacts / "review.csv").read_bytes()
            summary = result["status"]["proposal_rehearsal"]
            preview_hash = summary["approved_plan_hash_preview"]
            require(preview_hash == validation["technical_preview_plan_hash"], "APPROVED_PREVIEW_CHANGED")
            common = dict(freeze_bytes=authority["freeze_bytes"],
                          phase0_preview_bytes=authority.get("phase0_preview_bytes"), tool_repo=RUNTIME)
            venue = dict(venue_reconciliation_bytes=authority.get("venue_reconciliation_bytes"))
            fill_args = dict(map_bytes=approved_map_bytes, plan_bytes=plan_bytes, review_bytes=review_bytes,
                             expected_action_counts=dict(Counter(old_map["decisions"].values())),
                             expected_decision_count=len(old_map["decisions"]))
            filled = run_stage2_gate1_fill_tool(target, school, diag=diag / "fill", **common, **fill_args)
            preseal_args = dict(plan_bytes=plan_bytes, filled_review_bytes=filled["filled_review_bytes"],
                                expected_approved_plan_hash_preview=preview_hash)
            preseal = run_stage2_preseal_rehearsal_tool(target, school, diag=diag / "preseal", **common, **venue, **preseal_args)
            require(preseal["preseal_status"] == "READY_TO_SEAL"
                    and preseal["changed_path_count"] == summary["changed_path_count"],
                    "PRESEAL_NOT_EXACT_READY")
            seal = run_stage2_gate1_seal_tool(target, school, diag=diag / "seal", **common, **venue,
                       plan_bytes=plan_bytes, filled_review_bytes=filled["filled_review_bytes"])
            new_hash = seal["approved_plan_hash"]
            require(new_hash != preview_hash, "TECHNICAL_PREVIEW_REUSED_AS_OWNER_SEAL")
            approved_bytes = seal["approved_plan_bytes"]
            decision_proof = verify_supplemental_decisions(school, release["approved"], json.loads(approved_bytes), corrections)
            apply_authority = {**preseal_args, **venue,
                "freeze_bytes": authority["freeze_bytes"], "phase0_preview_bytes": authority.get("phase0_preview_bytes"),
                "approved_plan_bytes": approved_bytes, "seal_manifest": {"approved_plan_hash": new_hash},
                "expected_changed_path_count": preseal["changed_path_count"]}
            for name, raw in (("plan.json", plan_bytes), ("review.csv", review_bytes),
                              ("filled-review.csv", filled["filled_review_bytes"]), ("approved-plan.json", approved_bytes),
                              ("integration-freeze.json", authority["freeze_bytes"])):
                (diag / name).write_bytes(raw)
            applied = run_sealed_apply_tool(target, school, p, authority=apply_authority,
                                           diag=diag / "apply", tool_repo=RUNTIME)
            corrected = verify_apply_boundary(control, school_key=school, predecessor_sha=p,
                applied_sha=applied["prepared_commit_sha"], proof=applied, approved_bytes=approved_bytes)
            # Fresh isolated predecessor; reconstruct filled review and exact
            # seal bytes, re-run permanent readiness and compare apply trees.
            fresh = add_detached_worktree(p, school, source_repo=control, prefix="unpublished-seal-fresh")
            fresh_branch = git(fresh, "branch", "--show-current")
            try:
                repeated_fill = run_stage2_gate1_fill_tool(fresh, school, diag=diag / "fresh-fill", **common, **fill_args)
                require(repeated_fill["filled_review_bytes"] == filled["filled_review_bytes"], "FRESH_FILL_CHANGED")
                repeated_preseal = run_stage2_preseal_rehearsal_tool(fresh, school, diag=diag / "fresh-preseal",
                                               **common, **venue, **preseal_args)
                for key in ("preseal_status", "approved_plan_hash_preview", "changed_path_count", "site_gate_normalized_sha256"):
                    require(repeated_preseal[key] == preseal[key], "FRESH_PRESEAL_CHANGED:" + key)
                repeated_seal = verify_sealed_plan_bytes(fresh, plan_bytes=plan_bytes,
                    filled_review_bytes=filled["filled_review_bytes"], approved_plan_bytes=approved_bytes)
                require(repeated_seal["approved_plan_hash"] == new_hash, "FRESH_SEAL_CHANGED")
                repeated_apply = run_sealed_apply_tool(fresh, school, p, authority=apply_authority,
                    diag=diag / "fresh-apply", tool_repo=RUNTIME, prepare_commit=False)
                for key in ("prepared_tree_sha", "changed_paths", "changed_file_sha256", "deleted_paths"):
                    require(repeated_apply[key] == applied[key], "FRESH_APPLY_CHANGED:" + key)
            finally:
                git(control, "worktree", "remove", "--force", str(fresh))
                git(control, "branch", "-D", fresh_branch)
            copy = target
            source_ids = {row["source_game_id"] for row in corrections}
            game_ids = {row["sealed_canonical_game_id"] for row in corrections}
            old_hash = packet["approved_plan_hash"]
            def csv_file(path):
                with (copy / path).open(encoding="utf-8-sig", newline="") as handle:
                    return list(csv.DictReader(handle))
            source_changes = prove_rows(csv_at(control, g, source_path), csv_file(source_path),
                lambda r: r["source_game_id"], source_ids, "curated_game_type", old_hash, new_hash)
            canonical_path = "data/canonical/games.csv"
            canonical_changes = prove_rows(csv_at(control, g, canonical_path), csv_file(canonical_path),
                lambda r: r["canonical_game_id"], game_ids, "game_type", old_hash, new_hash)
            # Compare the complete sharded assertion union. Use exact target
            # assertion identity; don't permit changes on reciprocal evidence.
            old_assertions = read_game_assertions_at_git(control, g, csv_at)
            new_assertions = read_game_assertions_at_git(control, applied["prepared_commit_sha"], csv_at)
            assertion_key = lambda r: (r["source_program_key"], r["source_game_id"], r["canonical_game_id"])
            expected_assertions = {(school, x["source_game_id"], x["sealed_canonical_game_id"]) for x in corrections}
            assertion_changes = prove_rows(old_assertions, new_assertions, assertion_key,
                expected_assertions, "curated_game_type", old_hash, new_hash)
            team_path = "site/data/teams/" + school + ".json"
            old_team = doc(control, g, team_path)
            new_team = json.loads((copy / team_path).read_bytes())
            prove_rows(old_team["games"], new_team["games"], lambda r: r["canonical_game_id"],
                       game_ids, "game_type", old_hash, new_hash)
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
            # Compare the complete original and corrected apply file boundary.
            require(set(corrected["changed_paths"]) == (set(original["changed_paths"]) - {original["archive_path"]})
                    | {corrected["archive_path"]} and corrected["deleted_paths"] == original["deleted_paths"],
                    "APPLY_PATH_POPULATION_CHANGED")
            s = applied["prepared_commit_sha"]
            changed = set(git(control, "diff", "--no-renames", "--name-only", g, s).splitlines())
            shards = set(assertion_relative_paths_at_git(control, g))
            require(shards == set(assertion_relative_paths_at_git(control, s)), "ASSERTION_SHARDS_CHANGED")
            required = {source_path, canonical_path, team_path, feed_path, original["archive_path"], corrected["archive_path"]}
            audit_paths = {"data/reconciliation/discrepancies.csv", "data/reference/programs.csv",
                           "data/reference/program-accomplishments.csv"}
            (diag / "original-to-corrected-changed-paths.json").write_text(json.dumps(sorted(changed), indent=2) + "\n")
            require(required <= changed and bool(changed & shards)
                    and changed <= required | shards | audit_paths,
                    "UNCLASSIFIED_CHANGED_PATHS:" + ",".join(sorted(changed - required - shards - audit_paths)))
            for path in changed & audit_paths:
                require([normalized_row(row, old_hash) for row in csv_at(control, g, path)]
                        == [normalized_row(row, new_hash) for row in csv_at(control, s, path)],
                        "UNRELATED_AUDIT_DATA_CHANGED:" + path)
            require({k: v for k, v in old_team.items() if k != "games"}
                    == {k: v for k, v in new_team.items() if k != "games"}, "UNRELATED_TEAM_METADATA_CHANGED")
            require(tracked_worktree_state(target)["head_sha"] == s
                    and not tracked_worktree_state(target)["status"], "CORRECTED_WORKTREE_DIRTY")
            envelope = prepare_local_envelope(control, predecessor_sha=p, original=original, corrected=corrected)
            for name, key in (("release-manifest.json", "release_manifest_bytes"),
                              ("pr-body.md", "pr_body_bytes"), ("visual-qa.md", "visual_qa_bytes")):
                (diag / name).write_bytes(applied[key])
            proof = {"original_boundary": original, "corrected_boundary": corrected, "envelope": envelope,
                     "decision_proof": decision_proof, "fresh_apply_tree_equivalence": "PASS",
                     "changed_paths": sorted(changed), "live_publication": False}
            proof["preseal"] = {key: preseal[key] for key in (
                "preseal_status", "approved_plan_hash_preview", "changed_path_count",
                "site_gate_normalized_sha256")}
            proof["approval_reference"] = args.approval_reference
            proof["protected_main_sha"] = main_sha
            proof["control_commit"] = args.control_commit
            proof["historical_control_commit"] = authority_control
            proof["predecessor_control_commit"] = predecessor_control
            (diag / "owner-approval.json").write_bytes(git_show_bytes(match[1], match[2], cwd=control))
            (diag / "original-approved-plan.json").write_bytes(release["sidecars"]["approved-plan.json"])
            for name, key in (("phase0-preview.json", "phase0_preview_bytes"),
                              ("venue-reconciliation.json", "venue_reconciliation_bytes")):
                if authority.get(key) is not None:
                    (diag / name).write_bytes(authority[key])
            (diag / "prepared-proof.json").write_text(json.dumps(proof, sort_keys=True, indent=2) + "\n")
            require(remote_sha(control, branch) == g and remote_sha(control, "main") == main_sha
                    and remote_sha(control, "control/remote-implementation") == args.control_commit,
                    "REMOTE_AUTHORITY_CHANGED_DURING_REHEARSAL")
            summary = {"kind": "UNPUBLISHED_SEAL_APPROVED_PREPARATION_CANDIDATE",
                "approval_reference": args.approval_reference, "corrected_tree_sha": envelope["successor_tree_sha"],
                "fresh_apply_tree_equivalence": "PASS", "tracked_remote_mutation": "NONE",
                "live_publication": False, "candidate_seal_not_live_authority": True,
                "candidate_sha": args.candidate_sha, "control_commit": args.control_commit,
                "protected_main_sha": main_sha, "sealed_successor": g, "preapply_predecessor": p,
                "preserved_old_decisions": 355, "supplemental_decisions": sorted(expected_ids),
                "decision_universe_sha256": universe, "recommendation_map_sha256": sha256_bytes(map_path.read_bytes()),
                "approved_plan_hash_preview": preview_hash, "stage2_status": "OWNER_GATE_1_READY",
                "exact_source_type_changes": source_changes, "exact_canonical_type_changes": canonical_changes,
                "exact_assertion_type_changes": assertion_changes, "arena_overlay": overlay,
                "tracked_mutation": "NONE", "owner_gate_1_supplemental_approved": True, "owner_gate_2": False}
            (diag / "approved-preparation-summary.json").write_text(json.dumps(summary, sort_keys=True, indent=2) + "\n")
            from remote_implementation_unpublished_seal_intent import verify_prepared_bundle
            bundle = verify_prepared_bundle(control, diag, expected_main=main_sha,
                                            expected_target=g, expected_preapply=p,
                                            approval_reference=args.approval_reference)
            (diag / "prepared-bundle-verification.json").write_text(
                json.dumps(bundle, sort_keys=True, indent=2) + "\n")
            if args.candidate_sha != main_sha:
                from remote_implementation_unpublished_seal_transaction import rehearse_control_intent
                dry = rehearse_control_intent(control, diag, bundle, state, predecessor_control)
                (diag / "control-intent-rehearsal.json").write_text(
                    json.dumps(dry, sort_keys=True, indent=2) + "\n")
                sys.path.insert(0, str(RUNTIME / "tests"))
                from rehearse_unpublished_seal_local_transaction import rehearse
                local = rehearse(control, diag, bundle, state, predecessor_control)
                (diag / "local-transaction-release-rehearsal.json").write_text(
                    json.dumps(local, sort_keys=True, indent=2) + "\n")
            print("EXACT_UNPUBLISHED_SEAL_APPROVED_PREPARATION=PASS")
            return bundle


if __name__ == "__main__":
    main()
