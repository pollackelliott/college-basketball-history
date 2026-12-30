#!/usr/bin/env python3
"""Fresh-runner verification for a completed remote Phase 0 successor."""
from __future__ import annotations

import json
import os
import shutil
import sys
import tempfile
from pathlib import Path

from remote_implementation_control import (
    LIFECYCLE_IDLE,
    OP_PHASE0,
    OP_EXPANSION_PHASE0,
    OP_EXPANSION_REBOOTSTRAP_FROM_FREEZE,
    OP_PHASE0_SCOPE_SUPERSESSION,
    OP_RECOVER,
    OP_STAGE2_CENSUS,
    OP_STAGE2_CURRENT_MAIN_REFRESH,
    OP_STAGE2_OPPONENT_DISPLAY_NORMALIZE,
    OP_STAGE2_CURRENT_PROGRAM_KEY_REBASE,
    OP_STAGE2_PROPOSAL_REHEARSAL,
    OP_STAGE2_GATE1_FILL,
    OP_STAGE2_PRESEAL_REHEARSAL,
    OP_STAGE2_GATE1_SEAL,
    OP_STAGE2_SEALED_APPLY,
    OP_RELEASE_READINESS,
    OP_RELEASE_PRESENTATION_REFRESH,
    OP_UNPUBLISHED_SEAL_SUPERSESSION,
    OP_RELEASE_PREVIEW_VERIFY,
    OP_RELEASE_GATE2_APPROVAL,
    OP_RELEASE_PRODUCTION_PROOF,
    OP_STAGE2_RECONCILIATION_DIAGNOSTIC,
    OP_VENUE_IDENTITY_MAINTENANCE,
    RemoteImplementationError,
    sha256_bytes,
    sha256_file,
    validate_control_state,
    verify_sidecar_hashes,
)
from remote_implementation_io import (
    REQUIRED_PACKAGE_FILES,
    ROOT,
    STATE_PATH,
    Stop,
    add_exact_protected_main_runtime_worktree,
    commit_control,
    configure_git,
    fetch_operational_refs,
    git,
    git_show_bytes,
    git_show_json,
    materialize_payload,
    read_json,
    remote_head,
    run,
    write_json,
)
from remote_implementation_scope_supersession_transaction import (
    verify_scope_supersession_equivalence,
)
from remote_implementation_expansion_phase0 import (
    verify_expansion_phase0_equivalence,
)
from remote_implementation_expansion_rebootstrap import (
    verify_expansion_rebootstrap_equivalence,
)
from remote_implementation_stage2_census import (
    STAGE2_ARTIFACT_NAMES,
    add_existing_onboarding_worktree,
    run_stage2_census_tool,
    restore_integration_freeze,
    verify_phase0_authority,
)
from remote_implementation_stage2_refresh import (
    reconstruct_refresh_tree,
)
from remote_implementation_stage2_proposal import (
    run_stage2_proposal_tool,
    verify_stage2_proposal_authority,
)
from remote_implementation_stage2_gate1_fill import (
    run_stage2_gate1_fill_tool,
    verify_stage2_gate1_fill_authority,
)
from remote_implementation_stage2_preseal import (
    preseal_equivalence_sha256,
    run_stage2_preseal_rehearsal_tool,
    verify_stage2_preseal_authority,
)
from remote_implementation_stage2_seal import (
    verify_sealed_plan_bytes,
    verify_stage2_gate1_seal_authority,
)
from remote_implementation_stage2_apply import (
    add_detached_worktree,
    replay_current_main_preseal,
    run_sealed_apply_tool,
    verify_prepared_sealed_apply,
    verify_stage2_sealed_apply_authority,
)
from remote_implementation_stage2_diagnostic import (
    run_stage2_reconciliation_diagnostic_tool,
    verify_stage2_diagnostic_authority,
)
from remote_implementation_stage2_key_rebase import verify_key_rebase
from remote_implementation_io import verify_display_recovery_tooling_advance
from remote_implementation_stage2_opponent_display import (
    run_normalizer_dry_run,
    verify_census_and_freeze_authority,
    verify_prepared_commit_field_boundary,
)
from remote_implementation_venue_maintenance import (
    prepare_venue_maintenance,
)
from remote_implementation_production import (
    approve_exact_gate2,
    build_gate2_merge_packet,
    verify_gate2_approved_chain,
    run_permanent_production_proof,
)
from remote_implementation_final_release import (
    verify_final_release_packet_binding,
)
from remote_implementation_release_preview import (
    verify_release_preview_authority,
    verify_pr_checks_and_preview,
)
from remote_implementation_presentation_verify import (
    verify_presentation_refresh_equivalence,
)
from remote_implementation_release_readiness import (
    build_release_pr_packet,
    verify_release_readiness_authority,
    run_permanent_release_readiness,
)
from integration_freeze_guard import semantic_drift_report

DIAG = Path(
    os.environ.get(
        "REMOTE_IMPLEMENTATION_DIAG",
        "/tmp/remote-implementation-verification",
    )
)



def verify_stage2_proposal_rehearsal(
    live_main: str,
    control_head: str,
    state: dict,
) -> int:
    last = state.get("last_operation") or {}
    if last.get("fresh_runner_verification") == "PASS":
        print("REMOTE STAGE 2 PROPOSAL EQUIVALENCE: PASS (already verified)")
        return 0

    checkpoint_path = last["checkpoint_manifest_path"]
    checkpoint_bytes = git_show_bytes(control_head, checkpoint_path)
    if sha256_bytes(checkpoint_bytes) != last["checkpoint_manifest_sha256"]:
        raise Stop("STAGE2_PROPOSAL_FRESH_CHECKPOINT_HASH_MISMATCH")
    manifest = json.loads(checkpoint_bytes)
    if (
        manifest.get("kind")
        != "REMOTE_IMPLEMENTATION_STAGE2_PROPOSAL_REHEARSAL_CHECKPOINT"
    ):
        raise Stop("STAGE2_PROPOSAL_FRESH_CHECKPOINT_KIND_MISMATCH")
    if manifest.get("protected_main_sha") != live_main:
        raise Stop("STAGE2_PROPOSAL_FRESH_MAIN_CHANGED")
    if manifest.get("target_sha") != last.get("target_sha"):
        raise Stop("STAGE2_PROPOSAL_FRESH_TARGET_BINDING_MISMATCH")
    if (
        manifest.get("decision_universe_sha256")
        != last.get("decision_universe_sha256")
    ):
        raise Stop("STAGE2_PROPOSAL_FRESH_DECISION_BINDING_MISMATCH")
    if (
        manifest.get("recommendation_map_sha256")
        != last.get("recommendation_map_sha256")
    ):
        raise Stop("STAGE2_PROPOSAL_FRESH_MAP_BINDING_MISMATCH")

    directory = Path(checkpoint_path).parent
    request_bytes = git_show_bytes(
        control_head,
        (directory / "request.json").as_posix(),
    )
    if sha256_bytes(request_bytes) != manifest.get("request_sha256"):
        raise Stop("STAGE2_PROPOSAL_FRESH_REQUEST_HASH_MISMATCH")
    request = json.loads(request_bytes)
    if request.get("request_id") != manifest.get("request_id"):
        raise Stop("STAGE2_PROPOSAL_FRESH_REQUEST_ID_MISMATCH")
    challenge_ref = request.get("historical_game_type_challenge") or {}
    if (
        manifest.get("historical_game_type_challenge_path")
        != challenge_ref.get("path")
        or manifest.get("historical_game_type_challenge_sha256")
        != challenge_ref.get("sha256")
    ):
        raise Stop("STAGE2_PROPOSAL_FRESH_HISTORICAL_CHALLENGE_BINDING_MISMATCH")
    authority = verify_stage2_proposal_authority(request, control_head)

    map_bytes = git_show_bytes(
        control_head,
        manifest["recommendation_map_checkpoint_path"],
    )
    if sha256_bytes(map_bytes) != manifest["recommendation_map_sha256"]:
        raise Stop("STAGE2_PROPOSAL_FRESH_MAP_HASH_MISMATCH")
    map_dir = Path(tempfile.mkdtemp(prefix="remote-stage2-proposal-fresh-map-"))
    map_path = map_dir / "recommendation-map.json"
    map_path.write_bytes(map_bytes)
    challenge_path = None
    if challenge_ref:
        challenge_path = materialize_payload(
            control_head,
            challenge_ref,
            map_dir / "historical-game-type-challenge.json",
        )
        if challenge_path is None:
            raise Stop("STAGE2_PROPOSAL_FRESH_HISTORICAL_CHALLENGE_MISSING")

    target_branch = manifest["target_branch"]
    target_sha = remote_head(ROOT, target_branch)
    if target_sha != manifest["target_sha"]:
        raise Stop("STAGE2_PROPOSAL_FRESH_TARGET_REF_MISMATCH")
    worktree = add_existing_onboarding_worktree(
        target_branch,
        target_sha,
        manifest["school_key"],
    )
    tree = git("rev-parse", "HEAD^{tree}", cwd=worktree).stdout.strip()
    if tree != manifest["target_tree_sha"]:
        raise Stop("STAGE2_PROPOSAL_FRESH_TARGET_TREE_MISMATCH")
    if authority.get("target_tree_sha") and tree != authority["target_tree_sha"]:
        raise Stop("STAGE2_PROPOSAL_FRESH_AUTHORITY_TREE_MISMATCH")

    runtime_repo = add_exact_protected_main_runtime_worktree(live_main)
    result = run_stage2_proposal_tool(
        worktree,
        manifest["school_key"],
        authority["freeze_bytes"],
        map_path,
        manifest["decision_universe_sha256"],
        DIAG / "stage2-proposal",
        phase0_preview_bytes=authority.get("phase0_preview_bytes"),
        tool_repo=runtime_repo,
        historical_game_type_challenge_path=challenge_path,
        venue_reconciliation_bytes=authority.get("venue_reconciliation_bytes"),
    )
    if result["runtime_tool_sha256"] != manifest["runtime_tool_sha256"]:
        raise Stop("STAGE2_PROPOSAL_FRESH_RUNTIME_TOOL_MISMATCH")
    if result.get("runtime_tool_manifest_sha256") != manifest.get(
        "runtime_tool_manifest_sha256"
    ):
        raise Stop("STAGE2_PROPOSAL_FRESH_RUNTIME_MANIFEST_MISMATCH")
    if result["stage2_status"] != manifest["stage2_status"]:
        raise Stop("STAGE2_PROPOSAL_FRESH_STATUS_MISMATCH")
    runtime_decision_sha = result["status"].get("preflight", {}).get(
        "decision_universe_sha256"
    )
    if runtime_decision_sha != manifest.get("runtime_decision_universe_sha256"):
        raise Stop("STAGE2_PROPOSAL_FRESH_DECISION_UNIVERSE_MISMATCH")
    if (
        result.get("decision_universe_compatibility") or {}
    ) != (manifest.get("decision_universe_compatibility") or {}):
        raise Stop("STAGE2_PROPOSAL_FRESH_DECISION_COMPATIBILITY_MISMATCH")
    if (
        result["tracked_mutation_proof"].get("tracked_stage2_mutation")
        != "NONE"
    ):
        raise Stop("STAGE2_PROPOSAL_FRESH_TRACKED_MUTATION")

    status = result["status"]
    recommendation = status.get("recommendation_map") or {}
    rehearsal = status.get("proposal_rehearsal") or {}
    if manifest["stage2_status"] == "OWNER_GATE_1_READY":
        if recommendation.get("sha256") != manifest["recommendation_map_sha256"]:
            raise Stop("STAGE2_PROPOSAL_FRESH_PERMANENT_MAP_HASH_MISMATCH")
        if rehearsal != manifest.get("proposal_rehearsal", {}):
            raise Stop("STAGE2_PROPOSAL_FRESH_REHEARSAL_SUMMARY_MISMATCH")
        if (
            rehearsal.get("approved_plan_hash_preview")
            != manifest.get("approved_plan_hash_preview")
        ):
            raise Stop("STAGE2_PROPOSAL_FRESH_PLAN_HASH_MISMATCH")
    if (result.get("site_diagnostic") or {}) != (
        manifest.get("site_diagnostic") or {}
    ):
        raise Stop("STAGE2_PROPOSAL_FRESH_SITE_DIAGNOSTIC_MISMATCH")
    actual_census = result.get("capability_census") or {}
    if actual_census.get("status") != manifest.get("capability_census_status"):
        raise Stop("STAGE2_PROPOSAL_FRESH_CAPABILITY_STATUS_MISMATCH")
    if actual_census.get("topology_groups", []) != manifest.get(
        "capability_topology_groups", []
    ):
        raise Stop("STAGE2_PROPOSAL_FRESH_CAPABILITY_TOPOLOGY_MISMATCH")

    expected_raw = manifest.get("artifact_sha256") or {}
    expected_normalized = manifest.get("artifact_normalized_sha256") or {}
    actual_raw = result["artifact_sha256"]
    actual_normalized = result["artifact_normalized_sha256"]
    if set(expected_raw) != set(actual_raw):
        raise Stop("STAGE2_PROPOSAL_FRESH_ARTIFACT_SET_MISMATCH")
    normalized_equivalence: list[str] = []
    for name in sorted(expected_raw):
        if expected_raw[name] == actual_raw.get(name):
            continue
        if expected_normalized.get(name) != actual_normalized.get(name):
            raise Stop(
                "STAGE2_PROPOSAL_FRESH_ARTIFACT_HASH_MISMATCH:%s" % name
            )
        normalized_equivalence.append(name)

    verification = {
        "schema_version": 1,
        "kind": "REMOTE_IMPLEMENTATION_STAGE2_PROPOSAL_REHEARSAL_VERIFICATION",
        "request_id": manifest["request_id"],
        "school_key": manifest["school_key"],
        "protected_main_sha": live_main,
        "target_branch": target_branch,
        "target_sha": target_sha,
        "target_tree_sha": tree,
        "integration_freeze_sha256": manifest["integration_freeze_sha256"],
        "semantic_snapshot_sha256": manifest["semantic_snapshot_sha256"],
        "historical_game_type_challenge_path": manifest.get(
            "historical_game_type_challenge_path"
        ),
        "historical_game_type_challenge_sha256": manifest.get(
            "historical_game_type_challenge_sha256"
        ),
        "decision_universe_sha256": manifest["decision_universe_sha256"],
        "runtime_decision_universe_sha256": manifest.get(
            "runtime_decision_universe_sha256"
        ),
        "decision_universe_compatibility": manifest.get(
            "decision_universe_compatibility"
        ) or {},
        "recommendation_map_sha256": manifest["recommendation_map_sha256"],
        "stage2_status": result["stage2_status"],
        "approved_plan_hash_preview": manifest.get("approved_plan_hash_preview"),
        "capability_census_status": actual_census.get("status"),
        "artifact_sha256": actual_raw,
        "artifact_normalized_sha256": actual_normalized,
        "normalized_equivalence_artifacts": normalized_equivalence,
        "tracked_stage2_mutation": "NONE",
        "remote_stage2_proposal_equivalence": "PASS",
    }
    verify_dir = Path(
        ".remote-implementation/verifications/%s/%s"
        % (manifest["school_key"], manifest["request_id"])
    )
    write_json(
        verify_dir / "stage2-proposal-rehearsal-verification.json",
        verification,
    )

    local_state = read_json(STATE_PATH)
    validate_control_state(local_state)
    local_last = local_state.get("last_operation") or {}
    if (
        local_last.get("operation") != OP_STAGE2_PROPOSAL_REHEARSAL
        or local_last.get("request_id") != manifest["request_id"]
    ):
        raise Stop("STAGE2_PROPOSAL_FRESH_CONTROL_MOVED")
    local_last["fresh_runner_verification"] = "PASS"
    local_last["remote_stage2_proposal_equivalence"] = "PASS"
    local_state["last_operation"] = local_last
    write_json(STATE_PATH, local_state)
    commit = commit_control(
        control_head,
        "persist fresh Stage 2 proposal rehearsal verification %s"
        % manifest["request_id"],
        [STATE_PATH, verify_dir],
    )
    print(
        "REMOTE STAGE 2 PROPOSAL EQUIVALENCE: PASS verification_commit=%s"
        % commit
    )
    return 0



def verify_stage2_gate1_fill(
    live_main: str,
    control_head: str,
    state: dict,
) -> int:
    last = state.get("last_operation") or {}
    if last.get("fresh_runner_verification") == "PASS":
        print("REMOTE STAGE 2 GATE 1 FILL EQUIVALENCE: PASS (already verified)")
        return 0

    checkpoint_path = last["checkpoint_manifest_path"]
    checkpoint_bytes = git_show_bytes(control_head, checkpoint_path)
    if sha256_bytes(checkpoint_bytes) != last["checkpoint_manifest_sha256"]:
        raise Stop("STAGE2_GATE1_FILL_FRESH_CHECKPOINT_HASH_MISMATCH")
    manifest = json.loads(checkpoint_bytes)
    if manifest.get("kind") != "REMOTE_IMPLEMENTATION_STAGE2_GATE1_FILL_CHECKPOINT":
        raise Stop("STAGE2_GATE1_FILL_FRESH_CHECKPOINT_KIND_MISMATCH")
    if manifest.get("protected_main_sha") != live_main:
        raise Stop("STAGE2_GATE1_FILL_FRESH_MAIN_CHANGED")
    for field in (
        "target_sha",
        "decision_universe_sha256",
        "recommendation_map_sha256",
        "approved_plan_hash_preview",
        "owner_gate_1_approval_sha256",
        "filled_review_sha256",
        "decision_id_set_sha256",
    ):
        if manifest.get(field) != last.get(field):
            raise Stop("STAGE2_GATE1_FILL_FRESH_BINDING_MISMATCH:%s" % field)

    directory = Path(checkpoint_path).parent
    request_bytes = git_show_bytes(
        control_head,
        (directory / "request.json").as_posix(),
    )
    if sha256_bytes(request_bytes) != manifest.get("request_sha256"):
        raise Stop("STAGE2_GATE1_FILL_FRESH_REQUEST_HASH_MISMATCH")
    request = json.loads(request_bytes)
    if request.get("request_id") != manifest.get("request_id"):
        raise Stop("STAGE2_GATE1_FILL_FRESH_REQUEST_ID_MISMATCH")
    authority = verify_stage2_gate1_fill_authority(request, control_head)
    if (
        authority["owner_gate_1_approval_sha256"]
        != manifest["owner_gate_1_approval_sha256"]
    ):
        raise Stop("STAGE2_GATE1_FILL_FRESH_OWNER_APPROVAL_HASH_MISMATCH")

    target_branch = manifest["target_branch"]
    target_sha = remote_head(ROOT, target_branch)
    if target_sha != manifest["target_sha"]:
        raise Stop("STAGE2_GATE1_FILL_FRESH_TARGET_REF_MISMATCH")
    worktree = add_existing_onboarding_worktree(
        target_branch,
        target_sha,
        manifest["school_key"],
    )
    tree = git("rev-parse", "HEAD^{tree}", cwd=worktree).stdout.strip()
    if tree != manifest["target_tree_sha"]:
        raise Stop("STAGE2_GATE1_FILL_FRESH_TARGET_TREE_MISMATCH")
    if authority.get("target_tree_sha") and tree != authority["target_tree_sha"]:
        raise Stop("STAGE2_GATE1_FILL_FRESH_AUTHORITY_TREE_MISMATCH")

    result = run_stage2_gate1_fill_tool(
        worktree,
        manifest["school_key"],
        freeze_bytes=authority["freeze_bytes"],
        phase0_preview_bytes=authority.get("phase0_preview_bytes"),
        map_bytes=authority["map_bytes"],
        plan_bytes=authority["plan_bytes"],
        review_bytes=authority["review_bytes"],
        expected_action_counts=authority["expected_action_counts"],
        expected_decision_count=authority["expected_decision_count"],
        diag=DIAG / "stage2-gate1-fill",
    )
    if result["runtime_tool_sha256"] != manifest["runtime_tool_sha256"]:
        raise Stop("STAGE2_GATE1_FILL_FRESH_RUNTIME_TOOL_MISMATCH")
    for field in (
        "source_review_sha256",
        "filled_review_sha256",
        "plan_sha256",
        "recommendation_map_sha256",
        "decision_count",
        "action_counts",
        "decision_id_set_sha256",
    ):
        if result.get(field) != manifest.get(field):
            raise Stop("STAGE2_GATE1_FILL_FRESH_RESULT_MISMATCH:%s" % field)
    if (
        result["tracked_mutation_proof"].get("tracked_stage2_mutation")
        != "NONE"
    ):
        raise Stop("STAGE2_GATE1_FILL_FRESH_TRACKED_MUTATION")

    filled_checkpoint = git_show_bytes(
        control_head,
        manifest["filled_review_checkpoint_path"],
    )
    if sha256_bytes(filled_checkpoint) != result["filled_review_sha256"]:
        raise Stop("STAGE2_GATE1_FILL_FRESH_FILLED_REVIEW_HASH_MISMATCH")

    verification = {
        "schema_version": 1,
        "kind": "REMOTE_IMPLEMENTATION_STAGE2_GATE1_FILL_VERIFICATION",
        "request_id": manifest["request_id"],
        "school_key": manifest["school_key"],
        "protected_main_sha": live_main,
        "target_branch": target_branch,
        "target_sha": target_sha,
        "target_tree_sha": tree,
        "stage2_proposal_checkpoint_sha256": manifest[
            "stage2_proposal_checkpoint_sha256"
        ],
        "stage2_proposal_verification_sha256": manifest[
            "stage2_proposal_verification_sha256"
        ],
        "integration_freeze_sha256": manifest["integration_freeze_sha256"],
        "semantic_snapshot_sha256": manifest["semantic_snapshot_sha256"],
        "decision_universe_sha256": manifest["decision_universe_sha256"],
        "recommendation_map_sha256": manifest["recommendation_map_sha256"],
        "approved_plan_hash_preview": manifest["approved_plan_hash_preview"],
        "owner_gate_1_approval_sha256": manifest[
            "owner_gate_1_approval_sha256"
        ],
        "filled_review_sha256": result["filled_review_sha256"],
        "decision_id_set_sha256": result["decision_id_set_sha256"],
        "decision_count": result["decision_count"],
        "action_counts": result["action_counts"],
        "tracked_stage2_mutation": "NONE",
        "remote_stage2_gate1_fill_equivalence": "PASS",
    }
    verify_dir = Path(
        ".remote-implementation/verifications/%s/%s"
        % (manifest["school_key"], manifest["request_id"])
    )
    write_json(
        verify_dir / "stage2-gate1-fill-verification.json",
        verification,
    )

    local_state = read_json(STATE_PATH)
    validate_control_state(local_state)
    local_last = local_state.get("last_operation") or {}
    if (
        local_last.get("operation") != OP_STAGE2_GATE1_FILL
        or local_last.get("request_id") != manifest["request_id"]
    ):
        raise Stop("STAGE2_GATE1_FILL_FRESH_CONTROL_MOVED")
    local_last["fresh_runner_verification"] = "PASS"
    local_last["remote_stage2_gate1_fill_equivalence"] = "PASS"
    local_state["last_operation"] = local_last
    write_json(STATE_PATH, local_state)
    commit = commit_control(
        control_head,
        "persist fresh Stage 2 Gate 1 fill verification %s"
        % manifest["request_id"],
        [STATE_PATH, verify_dir],
    )
    print(
        "REMOTE STAGE 2 GATE 1 FILL EQUIVALENCE: PASS verification_commit=%s"
        % commit
    )
    return 0


def verify_stage2_preseal_rehearsal(
    live_main: str,
    control_head: str,
    state: dict,
) -> int:
    last = state.get("last_operation") or {}
    if last.get("fresh_runner_verification") == "PASS":
        print("REMOTE STAGE 2 PRE-SEAL EQUIVALENCE: PASS (already verified)")
        return 0

    checkpoint_path = last["checkpoint_manifest_path"]
    checkpoint_bytes = git_show_bytes(control_head, checkpoint_path)
    if sha256_bytes(checkpoint_bytes) != last["checkpoint_manifest_sha256"]:
        raise Stop("STAGE2_PRESEAL_FRESH_CHECKPOINT_HASH_MISMATCH")
    manifest = json.loads(checkpoint_bytes)
    if (
        manifest.get("kind")
        != "REMOTE_IMPLEMENTATION_STAGE2_PRESEAL_REHEARSAL_CHECKPOINT"
    ):
        raise Stop("STAGE2_PRESEAL_FRESH_CHECKPOINT_KIND_MISMATCH")
    if manifest.get("protected_main_sha") != live_main:
        raise Stop("STAGE2_PRESEAL_FRESH_MAIN_CHANGED")

    for field in (
        "target_sha",
        "owner_gate_1_approval_sha256",
        "decision_universe_sha256",
        "recommendation_map_sha256",
        "approved_plan_hash_preview",
        "filled_review_sha256",
        "decision_id_set_sha256",
        "preseal_status",
        "changed_path_count",
        "normalized_log_sha256",
        "site_gate_normalized_sha256",
        "equivalence_sha256",
    ):
        if manifest.get(field) != last.get(field):
            raise Stop("STAGE2_PRESEAL_FRESH_BINDING_MISMATCH:%s" % field)

    directory = Path(checkpoint_path).parent
    request_bytes = git_show_bytes(
        control_head,
        (directory / "request.json").as_posix(),
    )
    if sha256_bytes(request_bytes) != manifest.get("request_sha256"):
        raise Stop("STAGE2_PRESEAL_FRESH_REQUEST_HASH_MISMATCH")
    request = json.loads(request_bytes)
    if request.get("request_id") != manifest.get("request_id"):
        raise Stop("STAGE2_PRESEAL_FRESH_REQUEST_ID_MISMATCH")
    authority = verify_stage2_preseal_authority(request, control_head)
    if (
        authority["owner_gate_1_approval_sha256"]
        != manifest["owner_gate_1_approval_sha256"]
    ):
        raise Stop("STAGE2_PRESEAL_FRESH_OWNER_APPROVAL_HASH_MISMATCH")

    target_branch = manifest["target_branch"]
    target_sha = remote_head(ROOT, target_branch)
    if target_sha != manifest["target_sha"]:
        raise Stop("STAGE2_PRESEAL_FRESH_TARGET_REF_MISMATCH")
    worktree = add_existing_onboarding_worktree(
        target_branch,
        target_sha,
        manifest["school_key"],
    )
    tree = git("rev-parse", "HEAD^{tree}", cwd=worktree).stdout.strip()
    if tree != manifest["target_tree_sha"]:
        raise Stop("STAGE2_PRESEAL_FRESH_TARGET_TREE_MISMATCH")
    if authority.get("target_tree_sha") and tree != authority["target_tree_sha"]:
        raise Stop("STAGE2_PRESEAL_FRESH_AUTHORITY_TREE_MISMATCH")

    result = run_stage2_preseal_rehearsal_tool(
        worktree,
        manifest["school_key"],
        freeze_bytes=authority["freeze_bytes"],
        phase0_preview_bytes=authority.get("phase0_preview_bytes"),
        plan_bytes=authority["plan_bytes"],
        filled_review_bytes=authority["filled_review_bytes"],
        venue_reconciliation_bytes=authority.get(
            "venue_reconciliation_bytes"
        ),
        expected_approved_plan_hash_preview=manifest[
            "approved_plan_hash_preview"
        ],
        diag=DIAG / "stage2-preseal",
    )
    if result["runtime_tool_sha256"] != manifest["runtime_tool_sha256"]:
        raise Stop("STAGE2_PRESEAL_FRESH_RUNTIME_TOOL_MISMATCH")
    for field in (
        "preseal_status",
        "approved_plan_hash_preview",
        "changed_path_count",
        "site_gate_normalized_sha256",
    ):
        manifest_field = (
            "rehearsal_approved_plan_hash_preview"
            if field == "approved_plan_hash_preview"
            else field
        )
        if result.get(field) != manifest.get(manifest_field):
            raise Stop("STAGE2_PRESEAL_FRESH_RESULT_MISMATCH:%s" % field)
    if (
        result["tracked_mutation_proof"].get("tracked_stage2_mutation")
        != "NONE"
    ):
        raise Stop("STAGE2_PRESEAL_FRESH_TRACKED_MUTATION")

    expected_equivalence_sha256 = manifest.get("equivalence_sha256")
    if not expected_equivalence_sha256:
        # Backward-compatible recovery for checkpoints created before the
        # structured equivalence field existed. All inputs below were already
        # hash-bound in that durable checkpoint.
        expected_equivalence_sha256 = preseal_equivalence_sha256(
            preseal_status=manifest["preseal_status"],
            exit_code=manifest["command_exit_code"],
            approved_plan_hash_preview=manifest.get(
                "rehearsal_approved_plan_hash_preview"
            ),
            changed_path_count=manifest.get("changed_path_count"),
            site_gate_normalized_sha256=manifest.get(
                "site_gate_normalized_sha256"
            ),
            runtime_tool_sha256=manifest["runtime_tool_sha256"],
            target_tree_sha=manifest["target_tree_sha"],
            tracked_stage2_mutation=(
                manifest.get("tracked_mutation_proof") or {}
            ).get("tracked_stage2_mutation"),
        )
    if result["equivalence_sha256"] != expected_equivalence_sha256:
        raise Stop("STAGE2_PRESEAL_FRESH_EQUIVALENCE_MISMATCH")

    verification = {
        "schema_version": 1,
        "kind": "REMOTE_IMPLEMENTATION_STAGE2_PRESEAL_REHEARSAL_VERIFICATION",
        "request_id": manifest["request_id"],
        "school_key": manifest["school_key"],
        "protected_main_sha": live_main,
        "target_branch": target_branch,
        "target_sha": target_sha,
        "target_tree_sha": tree,
        "stage2_gate1_fill_checkpoint_sha256": manifest[
            "stage2_gate1_fill_checkpoint_sha256"
        ],
        "stage2_gate1_fill_verification_sha256": manifest[
            "stage2_gate1_fill_verification_sha256"
        ],
        "owner_gate_1_approval_sha256": manifest[
            "owner_gate_1_approval_sha256"
        ],
        "integration_freeze_sha256": manifest["integration_freeze_sha256"],
        "semantic_snapshot_sha256": manifest["semantic_snapshot_sha256"],
        "decision_universe_sha256": manifest["decision_universe_sha256"],
        "recommendation_map_sha256": manifest["recommendation_map_sha256"],
        "approved_plan_hash_preview": manifest[
            "approved_plan_hash_preview"
        ],
        "filled_review_sha256": manifest["filled_review_sha256"],
        "decision_id_set_sha256": manifest["decision_id_set_sha256"],
        "preseal_status": result["preseal_status"],
        "changed_path_count": result["changed_path_count"],
        "equivalence_sha256": expected_equivalence_sha256,
        "checkpoint_raw_log_sha256": manifest.get("raw_log_sha256"),
        "checkpoint_normalized_log_sha256": manifest.get(
            "normalized_log_sha256"
        ),
        "fresh_raw_log_sha256": result["raw_log_sha256"],
        "fresh_normalized_log_sha256": result["normalized_log_sha256"],
        "diagnostic_raw_log_match": (
            manifest.get("raw_log_sha256") == result["raw_log_sha256"]
            if manifest.get("raw_log_sha256")
            else None
        ),
        "diagnostic_normalized_log_match": (
            manifest.get("normalized_log_sha256")
            == result["normalized_log_sha256"]
        ),
        "site_gate_normalized_sha256": result[
            "site_gate_normalized_sha256"
        ],
        "tracked_stage2_mutation": "NONE",
        "remote_stage2_preseal_equivalence": "PASS",
    }
    verify_dir = Path(
        ".remote-implementation/verifications/%s/%s"
        % (manifest["school_key"], manifest["request_id"])
    )
    write_json(
        verify_dir / "stage2-preseal-rehearsal-verification.json",
        verification,
    )

    local_state = read_json(STATE_PATH)
    validate_control_state(local_state)
    local_last = local_state.get("last_operation") or {}
    if (
        local_last.get("operation") != OP_STAGE2_PRESEAL_REHEARSAL
        or local_last.get("request_id") != manifest["request_id"]
    ):
        raise Stop("STAGE2_PRESEAL_FRESH_CONTROL_MOVED")
    local_last["equivalence_sha256"] = expected_equivalence_sha256
    local_last["diagnostic_normalized_log_match"] = (
        manifest.get("normalized_log_sha256")
        == result["normalized_log_sha256"]
    )
    local_last["fresh_runner_verification"] = "PASS"
    local_last["remote_stage2_preseal_equivalence"] = "PASS"
    local_state["last_operation"] = local_last
    write_json(STATE_PATH, local_state)
    commit = commit_control(
        control_head,
        "persist fresh Stage 2 pre-seal verification %s"
        % manifest["request_id"],
        [STATE_PATH, verify_dir],
    )
    print(
        "REMOTE STAGE 2 PRE-SEAL EQUIVALENCE: PASS verification_commit=%s"
        % commit
    )
    return 0


def verify_stage2_gate1_seal(
    live_main: str,
    control_head: str,
    state: dict,
) -> int:
    last = state.get("last_operation") or {}
    if last.get("fresh_runner_verification") == "PASS":
        print("REMOTE STAGE 2 GATE 1 SEAL EQUIVALENCE: PASS (already verified)")
        return 0

    checkpoint_path = last["checkpoint_manifest_path"]
    checkpoint_bytes = git_show_bytes(control_head, checkpoint_path)
    if sha256_bytes(checkpoint_bytes) != last["checkpoint_manifest_sha256"]:
        raise Stop("STAGE2_GATE1_SEAL_FRESH_CHECKPOINT_HASH_MISMATCH")
    manifest = json.loads(checkpoint_bytes)
    if manifest.get("kind") != "REMOTE_IMPLEMENTATION_STAGE2_GATE1_SEAL_CHECKPOINT":
        raise Stop("STAGE2_GATE1_SEAL_FRESH_CHECKPOINT_KIND_MISMATCH")
    if manifest.get("protected_main_sha") != live_main:
        raise Stop("STAGE2_GATE1_SEAL_FRESH_MAIN_CHANGED")
    if manifest.get("seal_status") != "SEALED":
        raise Stop("STAGE2_GATE1_SEAL_FRESH_NOT_SEALED")

    for field in (
        "target_sha",
        "owner_gate_1_approval_sha256",
        "decision_universe_sha256",
        "recommendation_map_sha256",
        "approved_plan_hash_preview",
        "filled_review_sha256",
        "decision_id_set_sha256",
        "source_preseal_equivalence_sha256",
        "current_main_preseal_equivalence_sha256",
        "approved_plan_hash",
        "approved_plan_sha256",
        "approved_by",
        "approved_at",
        "seal_status",
    ):
        if manifest.get(field) != last.get(field):
            raise Stop("STAGE2_GATE1_SEAL_FRESH_BINDING_MISMATCH:%s" % field)

    directory = Path(checkpoint_path).parent
    request_bytes = git_show_bytes(
        control_head,
        (directory / "request.json").as_posix(),
    )
    if sha256_bytes(request_bytes) != manifest.get("request_sha256"):
        raise Stop("STAGE2_GATE1_SEAL_FRESH_REQUEST_HASH_MISMATCH")
    request = json.loads(request_bytes)
    if request.get("request_id") != manifest.get("request_id"):
        raise Stop("STAGE2_GATE1_SEAL_FRESH_REQUEST_ID_MISMATCH")
    authority = verify_stage2_gate1_seal_authority(request, control_head)

    target_branch = manifest["target_branch"]
    target_sha = remote_head(ROOT, target_branch)
    if target_sha != manifest["target_sha"]:
        raise Stop("STAGE2_GATE1_SEAL_FRESH_TARGET_REF_MISMATCH")
    worktree = add_existing_onboarding_worktree(
        target_branch,
        target_sha,
        manifest["school_key"],
    )
    tree = git("rev-parse", "HEAD^{tree}", cwd=worktree).stdout.strip()
    if tree != manifest["target_tree_sha"]:
        raise Stop("STAGE2_GATE1_SEAL_FRESH_TARGET_TREE_MISMATCH")
    if authority.get("target_tree_sha") and tree != authority["target_tree_sha"]:
        raise Stop("STAGE2_GATE1_SEAL_FRESH_AUTHORITY_TREE_MISMATCH")

    current_preseal = run_stage2_preseal_rehearsal_tool(
        worktree,
        manifest["school_key"],
        freeze_bytes=authority["freeze_bytes"],
        phase0_preview_bytes=authority.get("phase0_preview_bytes"),
        plan_bytes=authority["plan_bytes"],
        filled_review_bytes=authority["filled_review_bytes"],
        venue_reconciliation_bytes=authority.get(
            "venue_reconciliation_bytes"
        ),
        expected_approved_plan_hash_preview=manifest[
            "approved_plan_hash_preview"
        ],
        diag=DIAG / "stage2-gate1-seal-preseal",
    )
    if current_preseal["preseal_status"] != "READY_TO_SEAL":
        raise Stop("STAGE2_GATE1_SEAL_FRESH_PRESEAL_NOT_READY")
    comparisons = {
        "approved_plan_hash_preview": manifest[
            "current_main_preseal_approved_plan_hash_preview"
        ],
        "changed_path_count": manifest[
            "current_main_preseal_changed_path_count"
        ],
        "site_gate_normalized_sha256": manifest[
            "current_main_preseal_site_gate_normalized_sha256"
        ],
        "equivalence_sha256": manifest[
            "current_main_preseal_equivalence_sha256"
        ],
        "runtime_tool_sha256": manifest[
            "current_main_preseal_runtime_tool_sha256"
        ],
    }
    for field, expected in comparisons.items():
        if current_preseal.get(field) != expected:
            raise Stop("STAGE2_GATE1_SEAL_FRESH_PRESEAL_MISMATCH:%s" % field)
    if (
        current_preseal["tracked_mutation_proof"].get("tracked_stage2_mutation")
        != "NONE"
    ):
        raise Stop("STAGE2_GATE1_SEAL_FRESH_PRESEAL_MUTATION")

    expected_seal_runtime = {
        "tools/onboard_school.py": sha256_file(
            ROOT / "tools/onboard_school.py"
        ),
        "tools/onboarding_plan.py": sha256_file(
            ROOT / "tools/onboarding_plan.py"
        ),
    }
    if expected_seal_runtime != manifest["seal_runtime_tool_sha256"]:
        raise Stop("STAGE2_GATE1_SEAL_FRESH_RUNTIME_TOOL_MISMATCH")

    approved_plan_bytes = git_show_bytes(
        control_head,
        manifest["approved_plan_checkpoint_path"],
    )
    if sha256_bytes(approved_plan_bytes) != manifest["approved_plan_sha256"]:
        raise Stop("STAGE2_GATE1_SEAL_FRESH_APPROVED_PLAN_FILE_MISMATCH")
    approved_review_bytes = git_show_bytes(
        control_head,
        manifest["approved_review_checkpoint_path"],
    )
    if sha256_bytes(approved_review_bytes) != manifest["approved_review_sha256"]:
        raise Stop("STAGE2_GATE1_SEAL_FRESH_APPROVED_REVIEW_FILE_MISMATCH")

    seal_summary = verify_sealed_plan_bytes(
        worktree,
        plan_bytes=authority["plan_bytes"],
        filled_review_bytes=authority["filled_review_bytes"],
        approved_plan_bytes=approved_plan_bytes,
    )
    for field in (
        "approved_plan_hash",
        "approved_plan_sha256",
        "approved_by",
        "approved_at",
        "decision_count",
    ):
        if seal_summary.get(field) != manifest.get(field):
            raise Stop("STAGE2_GATE1_SEAL_FRESH_SEAL_MISMATCH:%s" % field)
    if (
        seal_summary["expected_approved_review_bytes"]
        != approved_review_bytes
        or seal_summary["expected_approved_review_sha256"]
        != manifest["approved_review_sha256"]
    ):
        raise Stop("STAGE2_GATE1_SEAL_FRESH_APPROVED_REVIEW_MISMATCH")

    verification = {
        "schema_version": 1,
        "kind": "REMOTE_IMPLEMENTATION_STAGE2_GATE1_SEAL_VERIFICATION",
        "request_id": manifest["request_id"],
        "school_key": manifest["school_key"],
        "protected_main_sha": live_main,
        "target_branch": target_branch,
        "target_sha": target_sha,
        "target_tree_sha": tree,
        "source_preseal_request_id": manifest["source_preseal_request_id"],
        "stage2_preseal_checkpoint_sha256": manifest[
            "stage2_preseal_checkpoint_sha256"
        ],
        "stage2_preseal_verification_sha256": manifest[
            "stage2_preseal_verification_sha256"
        ],
        "owner_gate_1_approval_sha256": manifest[
            "owner_gate_1_approval_sha256"
        ],
        "integration_freeze_sha256": manifest["integration_freeze_sha256"],
        "semantic_snapshot_sha256": manifest["semantic_snapshot_sha256"],
        "decision_universe_sha256": manifest["decision_universe_sha256"],
        "recommendation_map_sha256": manifest["recommendation_map_sha256"],
        "approved_plan_hash_preview": manifest["approved_plan_hash_preview"],
        "filled_review_sha256": manifest["filled_review_sha256"],
        "decision_id_set_sha256": manifest["decision_id_set_sha256"],
        "source_preseal_equivalence_sha256": manifest[
            "source_preseal_equivalence_sha256"
        ],
        "current_main_preseal_equivalence_sha256": current_preseal[
            "equivalence_sha256"
        ],
        "approved_plan_hash": seal_summary["approved_plan_hash"],
        "approved_plan_sha256": seal_summary["approved_plan_sha256"],
        "approved_review_sha256": manifest["approved_review_sha256"],
        "approved_by": seal_summary["approved_by"],
        "approved_at": seal_summary["approved_at"],
        "decision_count": seal_summary["decision_count"],
        "seal_status": "SEALED",
        "tracked_stage2_mutation": "NONE",
        "remote_stage2_gate1_seal_equivalence": "PASS",
    }
    verify_dir = Path(
        ".remote-implementation/verifications/%s/%s"
        % (manifest["school_key"], manifest["request_id"])
    )
    write_json(
        verify_dir / "stage2-gate1-seal-verification.json",
        verification,
    )

    local_state = read_json(STATE_PATH)
    validate_control_state(local_state)
    local_last = local_state.get("last_operation") or {}
    if (
        local_last.get("operation") != OP_STAGE2_GATE1_SEAL
        or local_last.get("request_id") != manifest["request_id"]
    ):
        raise Stop("STAGE2_GATE1_SEAL_FRESH_CONTROL_MOVED")
    local_last["fresh_runner_verification"] = "PASS"
    local_last["remote_stage2_gate1_seal_equivalence"] = "PASS"
    local_state["last_operation"] = local_last
    write_json(STATE_PATH, local_state)
    commit = commit_control(
        control_head,
        "persist fresh Stage 2 Gate 1 seal verification %s"
        % manifest["request_id"],
        [STATE_PATH, verify_dir],
    )
    print(
        "REMOTE STAGE 2 GATE 1 SEAL EQUIVALENCE: PASS verification_commit=%s"
        % commit
    )
    return 0


def verify_stage2_sealed_apply(
    live_main: str,
    control_head: str,
    state: dict,
) -> int:
    last = state.get("last_operation") or {}
    if last.get("fresh_runner_verification") == "PASS":
        print("REMOTE STAGE 2 SEALED APPLY EQUIVALENCE: PASS (already verified)")
        return 0

    successor_path = last["successor_manifest_path"]
    successor_bytes = git_show_bytes(control_head, successor_path)
    if sha256_bytes(successor_bytes) != last["successor_manifest_sha256"]:
        raise Stop("STAGE2_SEALED_APPLY_FRESH_SUCCESSOR_HASH_MISMATCH")
    successor = json.loads(successor_bytes)
    if successor.get("kind") != "REMOTE_IMPLEMENTATION_STAGE2_SEALED_APPLY_SUCCESSOR":
        raise Stop("STAGE2_SEALED_APPLY_FRESH_SUCCESSOR_KIND_MISMATCH")
    if successor.get("protected_main_sha") != live_main:
        raise Stop("STAGE2_SEALED_APPLY_FRESH_MAIN_CHANGED")
    if successor.get("final_transaction_state") != "COMPLETE":
        raise Stop("STAGE2_SEALED_APPLY_FRESH_SUCCESSOR_INCOMPLETE")

    for field in (
        "target_sha",
        "approved_plan_hash",
        "approved_plan_sha256",
        "release_manifest_sha256",
    ):
        expected = (
            successor.get("prepared_commit_sha")
            if field == "target_sha"
            else successor.get(field)
        )
        if last.get(field) != expected:
            raise Stop("STAGE2_SEALED_APPLY_FRESH_BINDING_MISMATCH:%s" % field)

    writeahead_path = successor["writeahead_manifest_path"]
    writeahead_bytes = git_show_bytes(control_head, writeahead_path)
    if sha256_bytes(writeahead_bytes) != successor["writeahead_manifest_sha256"]:
        raise Stop("STAGE2_SEALED_APPLY_FRESH_WRITEAHEAD_HASH_MISMATCH")
    writeahead = json.loads(writeahead_bytes)
    if writeahead.get("kind") != "REMOTE_IMPLEMENTATION_WRITEAHEAD":
        raise Stop("STAGE2_SEALED_APPLY_FRESH_WRITEAHEAD_KIND_MISMATCH")
    if writeahead.get("operation") != OP_STAGE2_SEALED_APPLY:
        raise Stop("STAGE2_SEALED_APPLY_FRESH_WRITEAHEAD_OPERATION_MISMATCH")

    writeahead_dir = Path(writeahead_path).parent
    with tempfile.TemporaryDirectory(prefix="sealed-apply-sidecars-") as temporary:
        sidecar_dir = Path(temporary)
        for name in (writeahead.get("sidecars") or {}):
            (sidecar_dir / name).write_bytes(
                git_show_bytes(
                    control_head,
                    (writeahead_dir / name).as_posix(),
                )
            )
        verify_sidecar_hashes(writeahead, sidecar_dir)

    request_path = (
        ".remote-implementation/requests/%s/request.json"
        % successor["request_id"]
    )
    request_bytes = git_show_bytes(control_head, request_path)
    if sha256_bytes(request_bytes) != successor["request_sha256"]:
        raise Stop("STAGE2_SEALED_APPLY_FRESH_REQUEST_HASH_MISMATCH")
    request = json.loads(request_bytes)
    authority = verify_stage2_sealed_apply_authority(request, control_head)

    target_branch = successor["target_branch"]
    prepared = successor["prepared_commit_sha"]
    predecessor = successor["expected_target_predecessor_sha"]
    if remote_head(ROOT, target_branch) != prepared:
        raise Stop("STAGE2_SEALED_APPLY_FRESH_TARGET_REF_MISMATCH")

    proof = verify_prepared_sealed_apply(
        ROOT,
        predecessor_sha=predecessor,
        prepared_sha=prepared,
        changed_paths=successor["changed_paths"],
        changed_file_sha256=successor["changed_file_sha256"],
        deleted_paths=successor.get("deleted_paths") or [],
    )
    if proof["prepared_tree_sha"] != successor["prepared_tree_sha"]:
        raise Stop("STAGE2_SEALED_APPLY_FRESH_PUBLISHED_TREE_MISMATCH")

    replay = add_detached_worktree(
        predecessor,
        successor["school_key"],
        prefix="remote-sealed-apply-fresh",
    )
    current_preseal = replay_current_main_preseal(
        replay,
        successor["school_key"],
        authority=authority,
        diag=DIAG / "sealed-apply-preseal",
    )
    expected_preseal = successor["current_main_preseal"]
    for field in (
        "preseal_status",
        "approved_plan_hash_preview",
        "changed_path_count",
        "site_gate_normalized_sha256",
        "equivalence_sha256",
        "runtime_tool_sha256",
        "tracked_stage2_mutation",
    ):
        actual = (
            "NONE"
            if field == "tracked_stage2_mutation"
            else current_preseal.get(field)
        )
        if actual != expected_preseal.get(field):
            raise Stop("STAGE2_SEALED_APPLY_FRESH_PRESEAL_MISMATCH:%s" % field)

    fresh = run_sealed_apply_tool(
        replay,
        successor["school_key"],
        predecessor,
        authority=authority,
        diag=DIAG / "sealed-apply",
        prepare_commit=False,
    )
    if fresh["runtime_tool_sha256"] != successor["apply_runtime_tool_sha256"]:
        raise Stop("STAGE2_SEALED_APPLY_FRESH_RUNTIME_TOOL_MISMATCH")
    if fresh["prepared_tree_sha"] != successor["prepared_tree_sha"]:
        raise Stop("STAGE2_SEALED_APPLY_FRESH_TREE_MISMATCH")
    if fresh["changed_paths"] != successor["changed_paths"]:
        raise Stop("STAGE2_SEALED_APPLY_FRESH_PATH_MISMATCH")
    if fresh["changed_file_sha256"] != successor["changed_file_sha256"]:
        raise Stop("STAGE2_SEALED_APPLY_FRESH_FILE_HASH_MISMATCH")
    if sorted(fresh.get("deleted_paths") or []) != sorted(
        successor.get("deleted_paths") or []
    ):
        raise Stop("STAGE2_SEALED_APPLY_FRESH_DELETION_MISMATCH")

    durable_release = json.loads(
        git_show_bytes(
            control_head,
            (writeahead_dir / "release-manifest.json").as_posix(),
        )
    )
    fresh_release = fresh["release_manifest"]
    durable_chronology = durable_release.get("execution", {}).get("principal_chronology_preservation")
    fresh_chronology = fresh_release.get("execution", {}).get("principal_chronology_preservation")
    if durable_chronology != fresh_chronology:
        raise Stop("STAGE2_SEALED_APPLY_FRESH_CHRONOLOGY_AUTHORITY_MISMATCH")
    for field in (
        "school_key",
        "approved_plan_hash",
        "base_commit",
        "changed_paths",
        "summary",
    ):
        if fresh_release.get(field) != durable_release.get(field):
            raise Stop("STAGE2_SEALED_APPLY_FRESH_RELEASE_MISMATCH:%s" % field)

    for name, data_key in (
        ("pr-body.md", "pr_body_bytes"),
        ("visual-qa.md", "visual_qa_bytes"),
    ):
        sidecars = writeahead.get("sidecars") or {}
        if name in sidecars:
            durable = git_show_bytes(
                control_head,
                (writeahead_dir / name).as_posix(),
            )
            if fresh[data_key] != durable:
                raise Stop("STAGE2_SEALED_APPLY_FRESH_SIDECAR_MISMATCH:%s" % name)

    verification = {
        "schema_version": 1,
        "kind": "REMOTE_IMPLEMENTATION_STAGE2_SEALED_APPLY_VERIFICATION",
        "request_id": successor["request_id"],
        "school_key": successor["school_key"],
        "protected_main_sha": live_main,
        "target_branch": target_branch,
        "target_predecessor_sha": predecessor,
        "target_sha": prepared,
        "target_tree_sha": successor["prepared_tree_sha"],
        "stage2_gate1_seal_checkpoint_sha256": successor[
            "stage2_gate1_seal_checkpoint_sha256"
        ],
        "stage2_gate1_seal_verification_sha256": successor[
            "stage2_gate1_seal_verification_sha256"
        ],
        "approved_plan_hash": successor["approved_plan_hash"],
        "approved_plan_sha256": successor["approved_plan_sha256"],
        "changed_paths": successor["changed_paths"],
        "changed_path_count": len(successor["changed_paths"]),
        "changed_file_sha256": successor["changed_file_sha256"],
        "deleted_paths": successor.get("deleted_paths") or [],
        "release_manifest_sha256": successor["release_manifest_sha256"],
        "fresh_replayed_tree_sha": fresh["prepared_tree_sha"],
        "tracked_stage2_mutation": "EXACT_SEALED_APPLY_SUCCESSOR",
        "remote_stage2_sealed_apply_equivalence": "PASS",
    }
    verify_dir = Path(
        ".remote-implementation/verifications/%s/%s"
        % (successor["school_key"], successor["request_id"])
    )
    write_json(
        verify_dir / "stage2-sealed-apply-verification.json",
        verification,
    )

    local_state = read_json(STATE_PATH)
    validate_control_state(local_state)
    local_last = local_state.get("last_operation") or {}
    if (
        local_last.get("operation") != OP_STAGE2_SEALED_APPLY
        or local_last.get("request_id") != successor["request_id"]
    ):
        raise Stop("STAGE2_SEALED_APPLY_FRESH_CONTROL_MOVED")
    local_last["fresh_runner_verification"] = "PASS"
    local_last["remote_stage2_sealed_apply_equivalence"] = "PASS"
    local_state["last_operation"] = local_last
    write_json(STATE_PATH, local_state)
    commit = commit_control(
        control_head,
        "persist fresh Stage 2 sealed apply verification %s"
        % successor["request_id"],
        [STATE_PATH, verify_dir],
    )
    print(
        "REMOTE STAGE 2 SEALED APPLY EQUIVALENCE: PASS verification_commit=%s"
        % commit
    )
    return 0


def verify_stage2_reconciliation_diagnostic(
    live_main: str,
    control_head: str,
    state: dict,
) -> int:
    last = state.get("last_operation") or {}
    if last.get("fresh_runner_verification") == "PASS":
        print(
            "REMOTE STAGE 2 RECONCILIATION DIAGNOSTIC EQUIVALENCE: "
            "PASS (already verified)"
        )
        return 0

    checkpoint_path = last["checkpoint_manifest_path"]
    checkpoint_bytes = git_show_bytes(control_head, checkpoint_path)
    if sha256_bytes(checkpoint_bytes) != last["checkpoint_manifest_sha256"]:
        raise Stop("STAGE2_DIAGNOSTIC_FRESH_CHECKPOINT_HASH_MISMATCH")
    manifest = json.loads(checkpoint_bytes)
    if (
        manifest.get("kind")
        != "REMOTE_IMPLEMENTATION_STAGE2_RECONCILIATION_DIAGNOSTIC_CHECKPOINT"
    ):
        raise Stop("STAGE2_DIAGNOSTIC_FRESH_CHECKPOINT_KIND_MISMATCH")
    if manifest.get("protected_main_sha") != live_main:
        raise Stop("STAGE2_DIAGNOSTIC_FRESH_MAIN_CHANGED")
    if manifest.get("target_sha") != last.get("target_sha"):
        raise Stop("STAGE2_DIAGNOSTIC_FRESH_TARGET_BINDING_MISMATCH")
    if manifest.get("canonical_game_id") != last.get("canonical_game_id"):
        raise Stop("STAGE2_DIAGNOSTIC_FRESH_GAME_BINDING_MISMATCH")
    if manifest.get("trace_sha256") != last.get("trace_sha256"):
        raise Stop("STAGE2_DIAGNOSTIC_FRESH_TRACE_BINDING_MISMATCH")

    directory = Path(checkpoint_path).parent
    request_bytes = git_show_bytes(
        control_head,
        (directory / "request.json").as_posix(),
    )
    if sha256_bytes(request_bytes) != manifest.get("request_sha256"):
        raise Stop("STAGE2_DIAGNOSTIC_FRESH_REQUEST_HASH_MISMATCH")
    request = json.loads(request_bytes)
    if request.get("request_id") != manifest.get("request_id"):
        raise Stop("STAGE2_DIAGNOSTIC_FRESH_REQUEST_ID_MISMATCH")
    authority = verify_stage2_diagnostic_authority(request, control_head)

    target_branch = manifest["target_branch"]
    target_sha = remote_head(ROOT, target_branch)
    if target_sha != manifest["target_sha"]:
        raise Stop("STAGE2_DIAGNOSTIC_FRESH_TARGET_REF_MISMATCH")
    worktree = add_existing_onboarding_worktree(
        target_branch,
        target_sha,
        manifest["school_key"],
    )
    tree = git("rev-parse", "HEAD^{tree}", cwd=worktree).stdout.strip()
    if tree != manifest["target_tree_sha"]:
        raise Stop("STAGE2_DIAGNOSTIC_FRESH_TARGET_TREE_MISMATCH")
    if authority.get("target_tree_sha") and tree != authority["target_tree_sha"]:
        raise Stop("STAGE2_DIAGNOSTIC_FRESH_AUTHORITY_TREE_MISMATCH")

    runtime_repo = add_exact_protected_main_runtime_worktree(live_main)
    result = run_stage2_reconciliation_diagnostic_tool(
        worktree,
        manifest["school_key"],
        freeze_bytes=authority["freeze_bytes"],
        phase0_preview_bytes=authority.get("phase0_preview_bytes"),
        map_bytes=authority["map_bytes"],
        plan_bytes=authority["plan_bytes"],
        review_bytes=authority["review_bytes"],
        canonical_game_id=manifest["canonical_game_id"],
        diag=DIAG / "stage2-reconciliation-diagnostic",
        tool_repo=runtime_repo,
    )
    if result["runtime_tool_sha256"] != manifest["runtime_tool_sha256"]:
        raise Stop("STAGE2_DIAGNOSTIC_FRESH_RUNTIME_TOOL_MISMATCH")
    if result.get("runtime_tool_manifest_sha256") != manifest.get(
        "runtime_tool_manifest_sha256"
    ):
        raise Stop("STAGE2_DIAGNOSTIC_FRESH_RUNTIME_MANIFEST_MISMATCH")
    if result["trace_sha256"] != manifest["trace_sha256"]:
        raise Stop("STAGE2_DIAGNOSTIC_FRESH_TRACE_HASH_MISMATCH")
    if (
        result["tracked_mutation_proof"].get("tracked_stage2_mutation")
        != "NONE"
    ):
        raise Stop("STAGE2_DIAGNOSTIC_FRESH_TRACKED_MUTATION")

    trace = result["trace"]
    for field in (
        "diagnostic_status",
        "execution_status",
        "execution_error",
        "partial_location_classification",
    ):
        if trace.get(field) != manifest.get(field):
            raise Stop(
                "STAGE2_DIAGNOSTIC_FRESH_TRACE_SUMMARY_MISMATCH:%s" % field
            )
    if (trace.get("integrity") or {}) != (manifest.get("integrity") or {}):
        raise Stop("STAGE2_DIAGNOSTIC_FRESH_INTEGRITY_MISMATCH")
    if len(trace.get("decision_order") or []) != manifest.get("decision_count"):
        raise Stop("STAGE2_DIAGNOSTIC_FRESH_DECISION_COUNT_MISMATCH")
    if len(trace.get("mutations") or []) != manifest.get("mutation_count"):
        raise Stop("STAGE2_DIAGNOSTIC_FRESH_MUTATION_COUNT_MISMATCH")
    if len(trace.get("site_sync_events") or []) != manifest.get("site_sync_count"):
        raise Stop("STAGE2_DIAGNOSTIC_FRESH_SITE_SYNC_COUNT_MISMATCH")

    verification = {
        "schema_version": 1,
        "kind": "REMOTE_IMPLEMENTATION_STAGE2_RECONCILIATION_DIAGNOSTIC_VERIFICATION",
        "request_id": manifest["request_id"],
        "school_key": manifest["school_key"],
        "protected_main_sha": live_main,
        "target_branch": target_branch,
        "target_sha": target_sha,
        "target_tree_sha": tree,
        "canonical_game_id": manifest["canonical_game_id"],
        "stage2_proposal_checkpoint_sha256": manifest[
            "stage2_proposal_checkpoint_sha256"
        ],
        "integration_freeze_sha256": manifest["integration_freeze_sha256"],
        "semantic_snapshot_sha256": manifest["semantic_snapshot_sha256"],
        "decision_universe_sha256": manifest["decision_universe_sha256"],
        "recommendation_map_sha256": manifest["recommendation_map_sha256"],
        "trace_sha256": result["trace_sha256"],
        "partial_location_classification": trace.get(
            "partial_location_classification"
        ),
        "tracked_stage2_mutation": "NONE",
        "remote_stage2_diagnostic_equivalence": "PASS",
    }
    verify_dir = Path(
        ".remote-implementation/verifications/%s/%s"
        % (manifest["school_key"], manifest["request_id"])
    )
    write_json(
        verify_dir / "stage2-reconciliation-diagnostic-verification.json",
        verification,
    )

    local_state = read_json(STATE_PATH)
    validate_control_state(local_state)
    local_last = local_state.get("last_operation") or {}
    if (
        local_last.get("operation") != OP_STAGE2_RECONCILIATION_DIAGNOSTIC
        or local_last.get("request_id") != manifest["request_id"]
    ):
        raise Stop("STAGE2_DIAGNOSTIC_FRESH_CONTROL_MOVED")
    local_last["fresh_runner_verification"] = "PASS"
    local_last["remote_stage2_diagnostic_equivalence"] = "PASS"
    local_state["last_operation"] = local_last
    write_json(STATE_PATH, local_state)
    commit = commit_control(
        control_head,
        "persist fresh Stage 2 reconciliation diagnostic verification %s"
        % manifest["request_id"],
        [STATE_PATH, verify_dir],
    )
    print(
        "REMOTE STAGE 2 RECONCILIATION DIAGNOSTIC EQUIVALENCE: PASS "
        "verification_commit=%s" % commit
    )
    return 0


def verify_stage2_census(
    live_main: str,
    control_head: str,
    state: dict,
) -> int:
    last = state.get("last_operation") or {}
    if last.get("fresh_runner_verification") == "PASS":
        print("REMOTE STAGE 2 CENSUS EQUIVALENCE: PASS (already verified)")
        return 0

    checkpoint_path = last["checkpoint_manifest_path"]
    checkpoint_bytes = git_show_bytes(control_head, checkpoint_path)
    if sha256_bytes(checkpoint_bytes) != last["checkpoint_manifest_sha256"]:
        raise Stop("STAGE2_FRESH_CHECKPOINT_HASH_MISMATCH")
    manifest = json.loads(checkpoint_bytes)
    if manifest.get("kind") != "REMOTE_IMPLEMENTATION_STAGE2_CENSUS_CHECKPOINT":
        raise Stop("STAGE2_FRESH_CHECKPOINT_KIND_MISMATCH")
    if manifest.get("protected_main_sha") != live_main:
        raise Stop("STAGE2_FRESH_MAIN_CHANGED")
    if manifest.get("target_sha") != last.get("target_sha"):
        raise Stop("STAGE2_FRESH_TARGET_BINDING_MISMATCH")

    directory = Path(checkpoint_path).parent
    request_bytes = git_show_bytes(
        control_head,
        (directory / "request.json").as_posix(),
    )
    request = json.loads(request_bytes)
    if request.get("request_id") != manifest.get("request_id"):
        raise Stop("STAGE2_FRESH_REQUEST_ID_MISMATCH")
    if request.get("target_sha") != manifest.get("target_sha"):
        raise Stop("STAGE2_FRESH_REQUEST_TARGET_MISMATCH")
    challenge_ref = request.get("historical_game_type_challenge") or {}
    if (
        manifest.get("historical_game_type_challenge_path")
        != challenge_ref.get("path")
        or manifest.get("historical_game_type_challenge_sha256")
        != challenge_ref.get("sha256")
    ):
        raise Stop("STAGE2_FRESH_HISTORICAL_CHALLENGE_BINDING_MISMATCH")

    phase0 = verify_phase0_authority(request, control_head)
    manifest_authority_kind = (
        manifest.get("target_authority_kind") or "PHASE0_SUCCESSOR"
    )
    if manifest_authority_kind != phase0["target_authority_kind"]:
        raise Stop("STAGE2_FRESH_TARGET_AUTHORITY_KIND_MISMATCH")
    correction_ref = request.get("correction_integration_freeze") or {}
    if (
        manifest.get("correction_integration_freeze_path")
        != correction_ref.get("path")
        or manifest.get("correction_integration_freeze_sha256")
        != correction_ref.get("sha256")
    ):
        raise Stop("STAGE2_FRESH_CORRECTION_AUTHORITY_BINDING_MISMATCH")
    display_ref = request.get("stage2_opponent_display_successor") or {}
    if (
        manifest.get("stage2_opponent_display_successor_path")
        != display_ref.get("path")
        or manifest.get("stage2_opponent_display_successor_sha256")
        != display_ref.get("sha256")
    ):
        raise Stop("STAGE2_FRESH_TARGET_AUTHORITY_BINDING_MISMATCH")
    display_authority = phase0.get("opponent_display_authority") or {}
    if (
        manifest.get("stage2_opponent_display_verification_path")
        != display_authority.get("verification_path")
    ):
        raise Stop("STAGE2_FRESH_TARGET_VERIFICATION_BINDING_MISMATCH")
    refresh_ref = request.get("stage2_current_main_refresh_successor") or {}
    if (
        manifest.get("stage2_current_main_refresh_successor_path")
        != refresh_ref.get("path")
        or manifest.get("stage2_current_main_refresh_successor_sha256")
        != refresh_ref.get("sha256")
    ):
        raise Stop("STAGE2_FRESH_REFRESH_AUTHORITY_BINDING_MISMATCH")
    refresh_authority = phase0.get("current_main_refresh_authority") or {}
    if (
        manifest.get("stage2_current_main_refresh_verification_path")
        != refresh_authority.get("verification_path")
    ):
        raise Stop("STAGE2_FRESH_REFRESH_VERIFICATION_BINDING_MISMATCH")
    target_branch = manifest["target_branch"]
    target_sha = remote_head(ROOT, target_branch)
    if target_sha != manifest["target_sha"]:
        raise Stop("STAGE2_FRESH_TARGET_REF_MISMATCH")

    challenge_path = None
    if challenge_ref:
        challenge_dir = Path(
            tempfile.mkdtemp(prefix="remote-stage2-fresh-historical-challenge-")
        )
        challenge_path = materialize_payload(
            control_head,
            challenge_ref,
            challenge_dir / "historical-game-type-challenge.json",
        )
        if challenge_path is None:
            raise Stop("STAGE2_FRESH_HISTORICAL_CHALLENGE_MISSING")

    worktree = add_existing_onboarding_worktree(
        target_branch,
        target_sha,
        manifest["school_key"],
    )
    result = run_stage2_census_tool(
        worktree,
        manifest["school_key"],
        phase0["freeze_bytes"],
        DIAG,
        phase0_preview_bytes=phase0.get("phase0_preview_bytes"),
        historical_game_type_challenge_path=challenge_path,
    )
    if result["stage2_status"] != manifest["stage2_status"]:
        raise Stop("STAGE2_FRESH_STATUS_MISMATCH")
    if (
        result["status"].get("preflight", {}).get("decision_universe_sha256")
        != manifest.get("decision_universe_sha256")
    ):
        raise Stop("STAGE2_FRESH_DECISION_UNIVERSE_MISMATCH")

    expected_raw = manifest.get("artifact_sha256") or {}
    expected_normalized = manifest.get("artifact_normalized_sha256") or {}
    actual_raw = result["artifact_sha256"]
    actual_normalized = result["artifact_normalized_sha256"]
    if set(actual_raw) != set(expected_raw):
        raise Stop("STAGE2_FRESH_ARTIFACT_SET_MISMATCH")
    normalized_equivalence: list[str] = []
    for name in sorted(expected_raw):
        if actual_raw.get(name) == expected_raw[name]:
            continue
        if actual_normalized.get(name) != expected_normalized.get(name):
            raise Stop("STAGE2_FRESH_ARTIFACT_HASH_MISMATCH:%s" % name)
        normalized_equivalence.append(name)

    census = result.get("capability_census") or {}
    if str(census.get("status") or "") != str(
        manifest.get("capability_census_status") or ""
    ):
        raise Stop("STAGE2_FRESH_CAPABILITY_STATUS_MISMATCH")
    if result["tracked_mutation_proof"].get("tracked_stage2_mutation") != "NONE":
        raise Stop("STAGE2_FRESH_TRACKED_MUTATION")

    verification = {
        "schema_version": 1,
        "kind": "REMOTE_IMPLEMENTATION_STAGE2_CENSUS_VERIFICATION",
        "request_id": manifest["request_id"],
        "school_key": manifest["school_key"],
        "protected_main_sha": live_main,
        "target_branch": target_branch,
        "target_sha": target_sha,
        "target_tree_sha": result["tracked_mutation_proof"]["after_tree_sha"],
        "integration_freeze_sha256": manifest[
            "integration_freeze_sha256"
        ],
        "semantic_snapshot_sha256": manifest[
            "semantic_snapshot_sha256"
        ],
        "historical_game_type_challenge_path": manifest.get(
            "historical_game_type_challenge_path"
        ),
        "historical_game_type_challenge_sha256": manifest.get(
            "historical_game_type_challenge_sha256"
        ),
        "stage2_status": result["stage2_status"],
        "decision_universe_sha256": manifest.get(
            "decision_universe_sha256"
        ),
        "capability_census_status": manifest.get(
            "capability_census_status"
        ),
        "artifact_sha256": actual_raw,
        "artifact_normalized_sha256": actual_normalized,
        "normalized_path_equivalence_artifacts": normalized_equivalence,
        "tracked_stage2_mutation": "NONE",
        "remote_stage2_census_equivalence": "PASS",
    }
    verify_dir = Path(
        ".remote-implementation/verifications/%s/%s"
        % (manifest["school_key"], manifest["request_id"])
    )
    write_json(
        verify_dir / "stage2-census-verification.json",
        verification,
    )

    local_state = read_json(STATE_PATH)
    validate_control_state(local_state)
    local_last = local_state.get("last_operation") or {}
    if (
        local_last.get("operation") != OP_STAGE2_CENSUS
        or local_last.get("request_id") != manifest["request_id"]
    ):
        raise Stop("STAGE2_FRESH_CONTROL_MOVED")
    local_last["fresh_runner_verification"] = "PASS"
    local_last["remote_stage2_census_equivalence"] = "PASS"
    local_state["last_operation"] = local_last
    write_json(STATE_PATH, local_state)
    commit = commit_control(
        control_head,
        "persist fresh Stage 2 census verification %s"
        % manifest["request_id"],
        [STATE_PATH, verify_dir],
    )
    print(
        "REMOTE STAGE 2 CENSUS EQUIVALENCE: PASS verification_commit=%s"
        % commit
    )
    return 0



def _stage2_refresh_verification_main(
    successor: dict,
    live_main: str,
) -> str:
    refresh_main = str(successor.get("protected_main_sha") or "")
    if not refresh_main:
        raise Stop("STAGE2_REFRESH_FRESH_BOUND_MAIN_MISSING")
    if git(
        "merge-base",
        "--is-ancestor",
        refresh_main,
        live_main,
        cwd=ROOT,
        check=False,
    ).returncode != 0:
        raise Stop("STAGE2_REFRESH_FRESH_MAIN_DIVERGED")
    return refresh_main


def verify_stage2_current_main_refresh(
    live_main: str,
    control_head: str,
    state: dict,
) -> int:
    last = state.get("last_operation") or {}
    if last.get("fresh_runner_verification") == "PASS":
        print("REMOTE STAGE 2 CURRENT-MAIN REFRESH EQUIVALENCE: PASS (already verified)")
        return 0

    successor_path = last["successor_manifest_path"]
    successor_bytes = git_show_bytes(control_head, successor_path)
    if sha256_bytes(successor_bytes) != last["successor_manifest_sha256"]:
        raise Stop("STAGE2_REFRESH_FRESH_SUCCESSOR_HASH_MISMATCH")
    successor = json.loads(successor_bytes)
    if (
        successor.get("kind")
        != "REMOTE_IMPLEMENTATION_STAGE2_CURRENT_MAIN_REFRESH_SUCCESSOR"
    ):
        raise Stop("STAGE2_REFRESH_FRESH_SUCCESSOR_KIND_MISMATCH")
    if successor.get("operation") != OP_STAGE2_CURRENT_MAIN_REFRESH:
        raise Stop("STAGE2_REFRESH_FRESH_OPERATION_MISMATCH")
    refresh_main = _stage2_refresh_verification_main(successor, live_main)
    if refresh_main != str(last.get("protected_main_sha") or ""):
        raise Stop("STAGE2_REFRESH_FRESH_CONTROL_MAIN_BINDING_MISMATCH")

    target_branch = successor["target_branch"]
    prepared = successor["prepared_commit_sha"]
    predecessor = successor["expected_target_predecessor_sha"]
    if remote_head(ROOT, target_branch) != prepared:
        raise Stop("STAGE2_REFRESH_FRESH_TARGET_REF_MISMATCH")
    git(
        "fetch",
        "--no-tags",
        "origin",
        f"+refs/heads/{target_branch}:refs/remotes/origin/remote-stage2-refresh-fresh",
    )

    request_path = (
        ".remote-implementation/requests/%s/request.json"
        % successor["request_id"]
    )
    request_bytes = git_show_bytes(control_head, request_path)
    if sha256_bytes(request_bytes) != successor["request_sha256"]:
        raise Stop("STAGE2_REFRESH_FRESH_REQUEST_HASH_MISMATCH")
    request = json.loads(request_bytes)
    prior = verify_phase0_authority(
        request,
        control_head,
    )
    if prior.get("target_authority_kind") != successor.get(
        "predecessor_authority_kind"
    ):
        raise Stop("STAGE2_REFRESH_FRESH_PRIOR_AUTHORITY_MISMATCH")

    writeahead_path = successor["writeahead_manifest_path"]
    writeahead_bytes = git_show_bytes(control_head, writeahead_path)
    if sha256_bytes(writeahead_bytes) != successor["writeahead_manifest_sha256"]:
        raise Stop("STAGE2_REFRESH_FRESH_WRITEAHEAD_HASH_MISMATCH")
    manifest = json.loads(writeahead_bytes)
    if manifest.get("operation") != OP_STAGE2_CURRENT_MAIN_REFRESH:
        raise Stop("STAGE2_REFRESH_FRESH_WRITEAHEAD_OPERATION_MISMATCH")
    if manifest.get("expected_target_predecessor_sha") != predecessor:
        raise Stop("STAGE2_REFRESH_FRESH_PREDECESSOR_MISMATCH")
    if manifest.get("prepared_commit_sha") != prepared:
        raise Stop("STAGE2_REFRESH_FRESH_PREPARED_MISMATCH")
    if manifest.get("protected_main_sha") != refresh_main:
        raise Stop("STAGE2_REFRESH_FRESH_WRITEAHEAD_MAIN_MISMATCH")

    prefix = Path(writeahead_path).parent
    proof_bytes = git_show_bytes(
        control_head,
        (prefix / "refresh-proof.json").as_posix(),
    )
    if sha256_bytes(proof_bytes) != manifest["refresh_proof_sha256"]:
        raise Stop("STAGE2_REFRESH_FRESH_PROOF_HASH_MISMATCH")
    proof = json.loads(proof_bytes)
    if proof.get("overlap_paths") != []:
        raise Stop("STAGE2_REFRESH_FRESH_OVERLAP_PROOF_INVALID")

    parents = git(
        "show", "-s", "--format=%P", prepared
    ).stdout.strip().split()
    if parents != [predecessor, refresh_main]:
        raise Stop("STAGE2_REFRESH_FRESH_PARENTS_MISMATCH")
    tree = git("rev-parse", prepared + "^{tree}").stdout.strip()
    if tree != manifest["prepared_tree_sha"]:
        raise Stop("STAGE2_REFRESH_FRESH_TREE_MISMATCH")
    changed = sorted(
        line.strip()
        for line in git(
            "diff", "--name-only", predecessor, prepared
        ).stdout.splitlines()
        if line.strip()
    )
    if changed != sorted(manifest["changed_paths"]):
        raise Stop("STAGE2_REFRESH_FRESH_CHANGED_PATH_MISMATCH")
    for path, expected in (manifest.get("changed_file_sha256") or {}).items():
        if sha256_bytes(git_show_bytes(prepared, path)) != expected:
            raise Stop("STAGE2_REFRESH_FRESH_CHANGED_FILE_HASH_MISMATCH:" + path)

    rebuilt_tree = reconstruct_refresh_tree(
        predecessor_sha=predecessor,
        protected_main_sha=refresh_main,
        school_key=successor["school_key"],
        source_repo=ROOT,
    )
    if rebuilt_tree != tree:
        raise Stop("STAGE2_REFRESH_FRESH_RECONSTRUCTED_TREE_MISMATCH")

    worktree = add_existing_onboarding_worktree(
        target_branch,
        prepared,
        successor["school_key"],
    )
    freeze_bytes = git_show_bytes(
        control_head,
        (prefix / "integration-freeze.json").as_posix(),
    )
    if sha256_bytes(freeze_bytes) != manifest["integration_freeze_sha256"]:
        raise Stop("STAGE2_REFRESH_FRESH_FREEZE_HASH_MISMATCH")
    if freeze_bytes != prior["freeze_bytes"]:
        raise Stop("STAGE2_REFRESH_FRESH_FREEZE_AUTHORITY_MISMATCH")
    restore_integration_freeze(
        worktree,
        successor["school_key"],
        freeze_bytes,
        phase0_preview_bytes=prior.get("phase0_preview_bytes"),
    )
    drift = semantic_drift_report(worktree, successor["school_key"])
    if drift.get("status") != "PASS" or drift.get("changes"):
        raise Stop("STAGE2_REFRESH_FRESH_SEMANTIC_DRIFT")

    validation = run(
        [sys.executable, "tools/validate_data.py"],
        cwd=worktree,
        check=False,
    )
    if validation.returncode != 0:
        raise Stop("STAGE2_REFRESH_FRESH_REPOSITORY_VALIDATION_FAILED")

    package_hashes = successor.get("package_member_sha256") or {}
    for name in REQUIRED_PACKAGE_FILES:
        actual = sha256_bytes(
            git_show_bytes(
                prepared,
                f"schools/{successor['school_key']}/{name}",
            )
        )
        if package_hashes.get(name) != actual:
            raise Stop("STAGE2_REFRESH_FRESH_PACKAGE_HASH_MISMATCH:" + name)

    verification = {
        "schema_version": 1,
        "kind": "REMOTE_IMPLEMENTATION_STAGE2_CURRENT_MAIN_REFRESH_VERIFICATION",
        "request_id": successor["request_id"],
        "school_key": successor["school_key"],
        "protected_main_sha": refresh_main,
        "observed_live_main_sha": live_main,
        "target_branch": target_branch,
        "target_predecessor_sha": predecessor,
        "target_sha": prepared,
        "target_tree_sha": tree,
        "prepared_parents": [predecessor, refresh_main],
        "merge_base_sha": manifest["merge_base_sha"],
        "changed_paths": manifest["changed_paths"],
        "changed_file_sha256": manifest["changed_file_sha256"],
        "deleted_paths": manifest.get("deleted_paths") or [],
        "package_member_sha256": package_hashes,
        "integration_freeze_sha256": manifest["integration_freeze_sha256"],
        "semantic_snapshot_sha256": manifest["semantic_snapshot_sha256"],
        "semantic_drift": "PASS",
        "repository_validation": "PASS",
        "tracked_stage2_mutation": "EXACT_CURRENT_MAIN_REFRESH_SUCCESSOR",
        "remote_stage2_current_main_refresh_equivalence": "PASS",
    }
    verify_dir = Path(
        ".remote-implementation/verifications/%s/%s"
        % (successor["school_key"], successor["request_id"])
    )
    write_json(
        verify_dir / "stage2-current-main-refresh-verification.json",
        verification,
    )

    local_state = read_json(STATE_PATH)
    validate_control_state(local_state)
    local_last = local_state.get("last_operation") or {}
    if (
        local_last.get("operation") != OP_STAGE2_CURRENT_MAIN_REFRESH
        or local_last.get("request_id") != successor["request_id"]
    ):
        raise Stop("STAGE2_REFRESH_FRESH_CONTROL_MOVED")
    local_last["fresh_runner_verification"] = "PASS"
    local_last["remote_stage2_current_main_refresh_equivalence"] = "PASS"
    local_state["last_operation"] = local_last
    write_json(STATE_PATH, local_state)
    commit = commit_control(
        control_head,
        "persist fresh Stage 2 current-main refresh verification %s"
        % successor["request_id"],
        [STATE_PATH, verify_dir],
    )
    print(
        "REMOTE STAGE 2 CURRENT-MAIN REFRESH EQUIVALENCE: PASS verification_commit=%s"
        % commit
    )
    return 0


def verify_stage2_opponent_display_normalization(
    live_main: str,
    control_head: str,
    state: dict,
) -> int:
    last = state.get("last_operation") or {}
    if last.get("fresh_runner_verification") == "PASS":
        print(
            "REMOTE STAGE 2 OPPONENT DISPLAY EQUIVALENCE: PASS "
            "(already verified)"
        )
        return 0

    successor_path = last["successor_manifest_path"]
    successor_bytes = git_show_bytes(control_head, successor_path)
    if sha256_bytes(successor_bytes) != last["successor_manifest_sha256"]:
        raise Stop("OPPONENT_DISPLAY_FRESH_SUCCESSOR_HASH_MISMATCH")
    successor = json.loads(successor_bytes)
    if (
        successor.get("kind")
        != "REMOTE_IMPLEMENTATION_STAGE2_OPPONENT_DISPLAY_SUCCESSOR"
    ):
        raise Stop("OPPONENT_DISPLAY_FRESH_SUCCESSOR_KIND_MISMATCH")
    if successor.get("protected_main_sha") != live_main:
        raise Stop("OPPONENT_DISPLAY_FRESH_MAIN_CHANGED")
    if successor.get("operation") != OP_STAGE2_OPPONENT_DISPLAY_NORMALIZE:
        raise Stop("OPPONENT_DISPLAY_FRESH_OPERATION_MISMATCH")

    target_branch = successor["target_branch"]
    prepared = successor["prepared_commit_sha"]
    predecessor = successor["expected_target_predecessor_sha"]

    request_path = (
        ".remote-implementation/requests/%s/request.json"
        % successor["request_id"]
    )
    request_bytes = git_show_bytes(control_head, request_path)
    if sha256_bytes(request_bytes) != successor["request_sha256"]:
        raise Stop("OPPONENT_DISPLAY_FRESH_REQUEST_HASH_MISMATCH")
    request = json.loads(request_bytes)
    authority = verify_census_and_freeze_authority(
        request,
        control_head,
    )
    if authority["blocker_keys"] != successor["expected_blocker_keys"]:
        raise Stop("OPPONENT_DISPLAY_FRESH_CENSUS_KEY_MISMATCH")
    if (
        request["stage2_census_checkpoint"]["path"]
        != successor["stage2_census_checkpoint_path"]
        or request["stage2_census_checkpoint"]["sha256"]
        != successor["stage2_census_checkpoint_sha256"]
    ):
        raise Stop("OPPONENT_DISPLAY_FRESH_CENSUS_BINDING_MISMATCH")

    if remote_head(ROOT, target_branch) != prepared:
        raise Stop("OPPONENT_DISPLAY_FRESH_TARGET_REF_MISMATCH")
    git(
        "fetch",
        "--no-tags",
        "origin",
        "+refs/heads/%s:refs/remotes/origin/remote-opponent-display-target"
        % target_branch,
    )

    writeahead_path = successor["writeahead_manifest_path"]
    writeahead_bytes = git_show_bytes(control_head, writeahead_path)
    if (
        sha256_bytes(writeahead_bytes)
        != successor["writeahead_manifest_sha256"]
    ):
        raise Stop("OPPONENT_DISPLAY_FRESH_WRITEAHEAD_HASH_MISMATCH")
    manifest = json.loads(writeahead_bytes)
    if manifest.get("operation") != OP_STAGE2_OPPONENT_DISPLAY_NORMALIZE:
        raise Stop("OPPONENT_DISPLAY_FRESH_WRITEAHEAD_OPERATION_MISMATCH")
    recovery_tooling_advance = successor.get("recovery_tooling_advance")
    if manifest.get("protected_main_sha") != live_main:
        if (
            successor.get("publication_cas") != "RECOVERY_ADOPTION_EXACT_MATCH"
            or successor.get("recovery_classification") != "PUBLISHED_NOT_FINALIZED"
            or not successor.get("recovery_request_id")
            or successor.get("transaction_protected_main_sha") != manifest.get("protected_main_sha")
            or request.get("expected_protected_main_sha") != manifest.get("protected_main_sha")
        ):
            raise Stop("OPPONENT_DISPLAY_FRESH_RECOVERY_MAIN_BINDING_MISMATCH")
        expected_advance = verify_display_recovery_tooling_advance(
            ROOT, manifest["protected_main_sha"], live_main,
        )
        if recovery_tooling_advance != expected_advance:
            raise Stop("OPPONENT_DISPLAY_FRESH_RECOVERY_ADVANCE_MISMATCH")
        recovery_path = (
            ".remote-implementation/recoveries/%s/%s/recovery-manifest.json"
            % (successor["school_key"], successor["recovery_request_id"])
        )
        recovery_manifest = json.loads(git_show_bytes(control_head, recovery_path))
        if (
            recovery_manifest.get("recovery_tooling_advance") != expected_advance
            or recovery_manifest.get("recovered_request_id") != successor["request_id"]
            or recovery_manifest.get("lock_commit") != successor["global_lock_commit"]
            or recovery_manifest.get("actual_target_sha") != prepared
            or recovery_manifest.get("mutation_classification") != "PUBLISHED_NOT_FINALIZED"
        ):
            raise Stop("OPPONENT_DISPLAY_FRESH_RECOVERY_MANIFEST_MISMATCH")
    elif recovery_tooling_advance is not None:
        raise Stop("OPPONENT_DISPLAY_FRESH_UNEXPECTED_RECOVERY_ADVANCE")
    if bool(manifest.get("sync_current_d1")) != bool(authority["sync_current_d1"]):
        raise Stop("OPPONENT_DISPLAY_FRESH_CURRENT_D1_MODE_MISMATCH")
    if manifest.get("expected_target_predecessor_sha") != predecessor:
        raise Stop("OPPONENT_DISPLAY_FRESH_PREDECESSOR_MISMATCH")
    if manifest.get("prepared_commit_sha") != prepared:
        raise Stop("OPPONENT_DISPLAY_FRESH_PREPARED_MISMATCH")

    prefix = Path(writeahead_path).parent
    bundle = Path(tempfile.mkdtemp(prefix="remote-opponent-display-fresh-"))
    for relative, expected in (manifest.get("sidecars") or {}).items():
        data = git_show_bytes(
            control_head,
            (prefix / relative).as_posix(),
        )
        target = bundle / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        if sha256_bytes(data) != expected:
            raise Stop(
                "OPPONENT_DISPLAY_FRESH_SIDECAR_HASH_MISMATCH:%s"
                % relative
            )

    parent = git("rev-parse", "%s^" % prepared).stdout.strip()
    tree = git("rev-parse", "%s^{tree}" % prepared).stdout.strip()
    if parent != manifest["prepared_parent_sha"] or parent != predecessor:
        raise Stop("OPPONENT_DISPLAY_FRESH_PARENT_MISMATCH")
    if tree != manifest["prepared_tree_sha"]:
        raise Stop("OPPONENT_DISPLAY_FRESH_TREE_MISMATCH")
    changed = sorted(
        line.strip()
        for line in git(
            "diff-tree",
            "--no-commit-id",
            "--name-only",
            "-r",
            prepared,
        ).stdout.splitlines()
        if line.strip()
    )
    if changed != sorted(manifest["changed_paths"]):
        raise Stop("OPPONENT_DISPLAY_FRESH_CHANGED_PATH_MISMATCH")
    for path, expected in manifest["changed_file_sha256"].items():
        if sha256_bytes(git_show_bytes(prepared, path)) != expected:
            raise Stop(
                "OPPONENT_DISPLAY_FRESH_CHANGED_FILE_HASH_MISMATCH:%s"
                % path
            )

    field_proof = verify_prepared_commit_field_boundary(
        ROOT,
        school_key=successor["school_key"],
        predecessor_sha=predecessor,
        prepared_sha=prepared,
        expected_blocker_keys=manifest["expected_blocker_keys"],
        sync_current_d1=bool(manifest.get("sync_current_d1")),
    )
    stored_field_proof = json.loads(
        (bundle / "field-level-proof.json").read_bytes()
    )
    if field_proof != stored_field_proof:
        raise Stop("OPPONENT_DISPLAY_FRESH_FIELD_PROOF_MISMATCH")

    predecessor_tree = Path(
        tempfile.mkdtemp(prefix="remote-opponent-display-predecessor-")
    )
    shutil.rmtree(predecessor_tree)
    git(
        "worktree",
        "add",
        "-b",
        "remote-opponent-display-verify/%s"
        % predecessor[:12],
        str(predecessor_tree),
        predecessor,
    )
    configure_git(predecessor_tree)
    freeze_bytes = (bundle / "integration-freeze.json").read_bytes()
    if sha256_bytes(freeze_bytes) != manifest["integration_freeze_sha256"]:
        raise Stop("OPPONENT_DISPLAY_FRESH_FREEZE_HASH_MISMATCH")
    if freeze_bytes != authority["freeze_bytes"]:
        raise Stop("OPPONENT_DISPLAY_FRESH_FREEZE_AUTHORITY_MISMATCH")
    dry = run_normalizer_dry_run(
        predecessor_tree,
        successor["school_key"],
        freeze_bytes,
        manifest["expected_blocker_keys"],
        DIAG / "opponent-display-dry-run",
        sync_current_d1=bool(manifest.get("sync_current_d1")),
        phase0_preview_bytes=authority.get("phase0_preview_bytes"),
    )
    if dry["report_sha256"] != manifest["normalization_report_sha256"]:
        raise Stop("OPPONENT_DISPLAY_FRESH_NORMALIZATION_REPORT_MISMATCH")

    prepared_tree = add_existing_onboarding_worktree(
        target_branch,
        prepared,
        successor["school_key"],
    )
    restore_integration_freeze(
        prepared_tree, successor["school_key"], freeze_bytes,
        phase0_preview_bytes=authority.get("phase0_preview_bytes"),
    )
    drift = semantic_drift_report(
        prepared_tree,
        successor["school_key"],
    )
    if drift.get("status") != "PASS" or drift.get("changes"):
        raise Stop("OPPONENT_DISPLAY_FRESH_SEMANTIC_DRIFT")

    result = run_stage2_census_tool(
        prepared_tree,
        successor["school_key"],
        freeze_bytes,
        DIAG / "opponent-display-stage2",
        phase0_preview_bytes=authority.get("phase0_preview_bytes"),
    )
    expected_stage2 = successor.get("post_repair_stage2") or {}
    actual_preflight = result.get("status", {}).get("preflight", {})
    actual_census = result.get("capability_census") or {}
    comparisons = {
        "stage2_status": result.get("stage2_status"),
        "blocker_count": int(actual_preflight.get("blocker_count", 0) or 0),
        "warning_count": int(actual_preflight.get("warning_count", 0) or 0),
        "decision_count": int(actual_preflight.get("decision_count", 0) or 0),
        "decision_universe_sha256": actual_preflight.get(
            "decision_universe_sha256"
        ),
        "capability_census_status": actual_census.get("status"),
    }
    for key, actual in comparisons.items():
        if actual != expected_stage2.get(key):
            raise Stop(
                "OPPONENT_DISPLAY_FRESH_STAGE2_MISMATCH:%s" % key
            )
    if (
        result["tracked_mutation_proof"].get("tracked_stage2_mutation")
        != "NONE"
    ):
        raise Stop("OPPONENT_DISPLAY_FRESH_STAGE2_TRACKED_MUTATION")

    expected_raw = expected_stage2.get("artifact_sha256") or {}
    expected_normalized = (
        expected_stage2.get("artifact_normalized_sha256") or {}
    )
    actual_raw = result["artifact_sha256"]
    actual_normalized = result["artifact_normalized_sha256"]
    if set(expected_raw) != set(actual_raw):
        raise Stop("OPPONENT_DISPLAY_FRESH_ARTIFACT_SET_MISMATCH")
    normalized_equivalence: list[str] = []
    for name in sorted(expected_raw):
        if expected_raw[name] == actual_raw.get(name):
            continue
        if expected_normalized.get(name) != actual_normalized.get(name):
            raise Stop(
                "OPPONENT_DISPLAY_FRESH_ARTIFACT_HASH_MISMATCH:%s"
                % name
            )
        normalized_equivalence.append(name)

    verification = {
        "schema_version": 1,
        "kind": "REMOTE_IMPLEMENTATION_STAGE2_OPPONENT_DISPLAY_VERIFICATION",
        "request_id": successor["request_id"],
        "school_key": successor["school_key"],
        "protected_main_sha": live_main,
        "target_branch": target_branch,
        "target_predecessor_sha": predecessor,
        "target_sha": prepared,
        "target_tree_sha": tree,
        "changed_paths": changed,
        "expected_blocker_keys": manifest["expected_blocker_keys"],
        "normalization_report_sha256": manifest[
            "normalization_report_sha256"
        ],
        "field_level_proof_sha256": manifest["field_level_proof_sha256"],
        "integration_freeze_sha256": manifest[
            "integration_freeze_sha256"
        ],
        "semantic_snapshot_sha256": manifest[
            "semantic_snapshot_sha256"
        ],
        "semantic_drift": "PASS",
        "stage2_status": result["stage2_status"],
        "decision_universe_sha256": comparisons[
            "decision_universe_sha256"
        ],
        "capability_census_status": comparisons[
            "capability_census_status"
        ],
        "artifact_sha256": actual_raw,
        "artifact_normalized_sha256": actual_normalized,
        "normalized_equivalence_artifacts": normalized_equivalence,
        "tracked_stage2_mutation": "NONE",
        "remote_stage2_opponent_display_equivalence": "PASS",
    }
    if recovery_tooling_advance is not None:
        verification["transaction_protected_main_sha"] = manifest["protected_main_sha"]
        verification["recovery_tooling_advance"] = recovery_tooling_advance
    verify_dir = Path(
        ".remote-implementation/verifications/%s/%s"
        % (successor["school_key"], successor["request_id"])
    )
    write_json(
        verify_dir / "stage2-opponent-display-verification.json",
        verification,
    )

    local_state = read_json(STATE_PATH)
    validate_control_state(local_state)
    local_last = local_state.get("last_operation") or {}
    if (
        local_last.get("operation")
        != OP_STAGE2_OPPONENT_DISPLAY_NORMALIZE
        or local_last.get("request_id") != successor["request_id"]
    ):
        raise Stop("OPPONENT_DISPLAY_FRESH_CONTROL_MOVED")
    local_last["fresh_runner_verification"] = "PASS"
    local_last[
        "remote_stage2_opponent_display_equivalence"
    ] = "PASS"
    local_state["last_operation"] = local_last
    write_json(STATE_PATH, local_state)
    commit = commit_control(
        control_head,
        "persist fresh Stage 2 opponent-display verification %s"
        % successor["request_id"],
        [STATE_PATH, verify_dir],
    )
    print(
        "REMOTE STAGE 2 OPPONENT DISPLAY EQUIVALENCE: PASS "
        "verification_commit=%s" % commit
    )
    return 0


def verify_venue_identity_maintenance(
    live_main: str,
    control_head: str,
    state: dict,
) -> int:
    last = state.get("last_operation") or {}
    if last.get("fresh_runner_verification") == "PASS":
        print("REMOTE VENUE MAINTENANCE EQUIVALENCE: PASS (already verified)")
        return 0

    successor_path = last["successor_manifest_path"]
    successor_bytes = git_show_bytes(control_head, successor_path)
    if sha256_bytes(successor_bytes) != last["successor_manifest_sha256"]:
        raise Stop("VENUE_MAINTENANCE_FRESH_SUCCESSOR_HASH_MISMATCH")
    successor = json.loads(successor_bytes)
    if (
        successor.get("kind")
        != "REMOTE_IMPLEMENTATION_VENUE_IDENTITY_MAINTENANCE_SUCCESSOR"
    ):
        raise Stop("VENUE_MAINTENANCE_FRESH_SUCCESSOR_KIND_MISMATCH")
    if successor.get("operation") != OP_VENUE_IDENTITY_MAINTENANCE:
        raise Stop("VENUE_MAINTENANCE_FRESH_OPERATION_MISMATCH")
    if successor.get("protected_main_sha") != live_main:
        raise Stop("VENUE_MAINTENANCE_FRESH_MAIN_CHANGED")

    target_branch = successor["target_branch"]
    prepared = successor["prepared_commit_sha"]
    predecessor = successor["expected_target_predecessor_sha"]
    if remote_head(ROOT, target_branch) != prepared:
        raise Stop("VENUE_MAINTENANCE_FRESH_TARGET_REF_MISMATCH")
    git(
        "fetch",
        "--no-tags",
        "origin",
        "+refs/heads/%s:refs/remotes/origin/remote-venue-maintenance-target"
        % target_branch,
    )

    request_path = (
        ".remote-implementation/requests/%s/request.json"
        % successor["request_id"]
    )
    request_bytes = git_show_bytes(control_head, request_path)
    if sha256_bytes(request_bytes) != successor["request_sha256"]:
        raise Stop("VENUE_MAINTENANCE_FRESH_REQUEST_HASH_MISMATCH")
    request = json.loads(request_bytes)

    writeahead_path = successor["writeahead_manifest_path"]
    writeahead_bytes = git_show_bytes(control_head, writeahead_path)
    if (
        sha256_bytes(writeahead_bytes)
        != successor["writeahead_manifest_sha256"]
    ):
        raise Stop("VENUE_MAINTENANCE_FRESH_WRITEAHEAD_HASH_MISMATCH")
    manifest = json.loads(writeahead_bytes)
    if manifest.get("operation") != OP_VENUE_IDENTITY_MAINTENANCE:
        raise Stop("VENUE_MAINTENANCE_FRESH_WRITEAHEAD_OPERATION_MISMATCH")
    if manifest.get("prepared_commit_sha") != prepared:
        raise Stop("VENUE_MAINTENANCE_FRESH_PREPARED_MISMATCH")
    if manifest.get("expected_target_predecessor_sha") != predecessor:
        raise Stop("VENUE_MAINTENANCE_FRESH_PREDECESSOR_MISMATCH")

    prefix = Path(writeahead_path).parent
    bundle = Path(tempfile.mkdtemp(prefix="remote-venue-maintenance-fresh-"))
    for relative, expected in (manifest.get("sidecars") or {}).items():
        data = git_show_bytes(
            control_head,
            (prefix / relative).as_posix(),
        )
        target = bundle / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        if sha256_bytes(data) != expected:
            raise Stop(
                "VENUE_MAINTENANCE_FRESH_SIDECAR_HASH_MISMATCH:%s"
                % relative
            )

    parent = git("rev-parse", "%s^" % prepared).stdout.strip()
    tree = git("rev-parse", "%s^{tree}" % prepared).stdout.strip()
    if parent != live_main or parent != manifest["prepared_parent_sha"]:
        raise Stop("VENUE_MAINTENANCE_FRESH_PARENT_MISMATCH")
    if tree != manifest["prepared_tree_sha"]:
        raise Stop("VENUE_MAINTENANCE_FRESH_TREE_MISMATCH")
    changed = sorted(
        line.strip()
        for line in git(
            "diff-tree",
            "--no-commit-id",
            "--name-only",
            "-r",
            prepared,
        ).stdout.splitlines()
        if line.strip()
    )
    if changed != sorted(manifest["changed_paths"]):
        raise Stop("VENUE_MAINTENANCE_FRESH_CHANGED_PATH_MISMATCH")
    for path, expected in manifest["changed_file_sha256"].items():
        if sha256_bytes(git_show_bytes(prepared, path)) != expected:
            raise Stop(
                "VENUE_MAINTENANCE_FRESH_CHANGED_FILE_HASH_MISMATCH:%s"
                % path
            )

    spec_bytes = (bundle / "venue-maintenance-spec.json").read_bytes()
    if sha256_bytes(spec_bytes) != request["venue_maintenance_spec"]["sha256"]:
        raise Stop("VENUE_MAINTENANCE_FRESH_SPEC_HASH_MISMATCH")
    if sha256_bytes(spec_bytes) != manifest["repository_spec_sha256"]:
        raise Stop("VENUE_MAINTENANCE_FRESH_WRITEAHEAD_SPEC_MISMATCH")

    replay = prepare_venue_maintenance(
        repo=ROOT,
        base_sha=live_main,
        request_id=request["request_id"],
        school_key=request["school_key"],
        spec_bytes=spec_bytes,
        repository_spec_path=request["repository_spec_path"],
        expected_plan_sha256=request["expected_plan_sha256"],
        diag=DIAG / "venue-maintenance-fresh",
        label="fresh",
    )
    if replay["plan_bytes"] != (bundle / "transaction-plan.json").read_bytes():
        raise Stop("VENUE_MAINTENANCE_FRESH_PLAN_BYTES_MISMATCH")
    if replay["prepared_tree_sha"] != tree:
        raise Stop("VENUE_MAINTENANCE_FRESH_REPLAY_TREE_MISMATCH")
    if replay["changed_paths"] != changed:
        raise Stop("VENUE_MAINTENANCE_FRESH_REPLAY_PATH_MISMATCH")
    if replay["deleted_paths"] != (manifest.get("deleted_paths") or []):
        raise Stop("VENUE_MAINTENANCE_FRESH_REPLAY_DELETION_MISMATCH")
    if replay["changed_file_sha256"] != manifest["changed_file_sha256"]:
        raise Stop("VENUE_MAINTENANCE_FRESH_REPLAY_HASH_MISMATCH")
    if replay["apply_result"] != manifest["apply_result"]:
        raise Stop("VENUE_MAINTENANCE_FRESH_APPLY_RESULT_MISMATCH")

    assert_main = fetch_operational_refs(target_branch)[0]
    if assert_main != live_main:
        raise Stop("VENUE_MAINTENANCE_FRESH_MAIN_MOVED_DURING_REPLAY")
    if remote_head(ROOT, target_branch) != prepared:
        raise Stop("VENUE_MAINTENANCE_FRESH_TARGET_MOVED_DURING_REPLAY")

    verification = {
        "schema_version": 1,
        "kind": "REMOTE_IMPLEMENTATION_VENUE_IDENTITY_MAINTENANCE_VERIFICATION",
        "request_id": successor["request_id"],
        "school_key": successor["school_key"],
        "protected_main_sha": live_main,
        "target_branch": target_branch,
        "target_predecessor_sha": predecessor,
        "target_sha": prepared,
        "target_tree_sha": tree,
        "changed_paths": changed,
        "plan_sha256": manifest["plan_sha256"],
        "repository_spec_sha256": manifest["repository_spec_sha256"],
        "repository_validation": "PASS",
        "site_data_freshness": "PASS",
        "exact_replay_tree": "PASS",
        "remote_venue_maintenance_equivalence": "PASS",
    }
    verify_dir = Path(
        ".remote-implementation/verifications/%s/%s"
        % (successor["school_key"], successor["request_id"])
    )
    write_json(
        verify_dir / "venue-maintenance-verification.json",
        verification,
    )

    local_state = read_json(STATE_PATH)
    validate_control_state(local_state)
    local_last = local_state.get("last_operation") or {}
    if (
        local_last.get("operation") != OP_VENUE_IDENTITY_MAINTENANCE
        or local_last.get("request_id") != successor["request_id"]
    ):
        raise Stop("VENUE_MAINTENANCE_FRESH_CONTROL_MOVED")
    local_last["fresh_runner_verification"] = "PASS"
    local_last["remote_venue_maintenance_equivalence"] = "PASS"
    local_state["last_operation"] = local_last
    write_json(STATE_PATH, local_state)
    commit = commit_control(
        control_head,
        "persist fresh venue maintenance verification %s"
        % successor["request_id"],
        [STATE_PATH, verify_dir],
    )
    print(
        "REMOTE VENUE MAINTENANCE EQUIVALENCE: PASS "
        "verification_commit=%s" % commit
    )
    return 0


def verify_release_readiness(
    live_main: str,
    control_head: str,
    state: dict,
) -> int:
    """Fresh independent exact-authority/final-gate replay: no PR or Preview."""
    last = state.get("last_operation") or {}
    if last.get("fresh_runner_verification") == "PASS":
        print("REMOTE RELEASE READINESS: PASS (already verified)")
        return 0
    checkpoint_path = last["checkpoint_manifest_path"]
    checkpoint_bytes = git_show_bytes(control_head, checkpoint_path)
    if sha256_bytes(checkpoint_bytes) != last["checkpoint_manifest_sha256"]:
        raise Stop("RELEASE_READINESS_FRESH_CHECKPOINT_HASH_MISMATCH")
    manifest = json.loads(checkpoint_bytes)
    if manifest.get("kind") != "REMOTE_IMPLEMENTATION_RELEASE_READINESS_CHECKPOINT":
        raise Stop("RELEASE_READINESS_FRESH_CHECKPOINT_KIND_MISMATCH")
    if (manifest.get("readiness_status") != "RELEASE_READINESS_PASS"
        or manifest.get("protected_main_sha") != live_main
        or manifest.get("target_sha") != last.get("target_sha")):
        raise Stop("RELEASE_READINESS_FRESH_CHECKPOINT_AUTHORITY_MISMATCH")
    directory = Path(checkpoint_path).parent
    request_bytes = git_show_bytes(control_head, (directory / "request.json").as_posix())
    if sha256_bytes(request_bytes) != manifest.get("request_sha256"):
        raise Stop("RELEASE_READINESS_FRESH_REQUEST_HASH_MISMATCH")
    request = json.loads(request_bytes)
    if (request.get("operation") != OP_RELEASE_READINESS
        or request.get("request_id") != manifest.get("request_id")):
        raise Stop("RELEASE_READINESS_FRESH_REQUEST_MISMATCH")
    proof_bytes = git_show_bytes(
        control_head, (directory / "readiness-proof.json").as_posix()
    )
    if sha256_bytes(proof_bytes) != manifest["readiness_proof_sha256"]:
        raise Stop("RELEASE_READINESS_FRESH_PROOF_HASH_MISMATCH")
    saved = json.loads(proof_bytes)
    authority = verify_release_readiness_authority(
        request, control_head, source_repo=ROOT
    )
    worktree = add_existing_onboarding_worktree(
        request["target_branch"], request["target_sha"], request["school_key"]
    )
    fresh = run_permanent_release_readiness(
        authority,
        worktree=worktree,
        artifact_dir=worktree / ".onboarding" / request["school_key"],
    )
    if fresh != saved:
        raise Stop("RELEASE_READINESS_FRESH_STRUCTURED_EQUIVALENCE_MISMATCH")
    for field, expected in (
        ("approved_plan_hash", fresh["approved_plan_hash"]),
        ("release_manifest_sha256", fresh["release_manifest_sha256"]),
        ("changed_path_count", fresh["changed_path_count"]),
        ("readiness_status", fresh["status"]),
    ):
        if manifest.get(field) != expected:
            raise Stop("RELEASE_READINESS_FRESH_MANIFEST_MISMATCH:" + field)
    continuation = request.get("release_phase_continuation")
    if continuation is not None:
        body_path = (directory / "pr-body.md").as_posix()
        body_bytes = git_show_bytes(control_head, body_path)
        if body_bytes != authority["sidecars"]["pr-body.md"]:
            raise Stop("RELEASE_READINESS_FRESH_PR_BODY_MISMATCH")
        if sha256_bytes(body_bytes) != manifest.get("pr_body_sha256"):
            raise Stop("RELEASE_READINESS_FRESH_PR_BODY_HASH_MISMATCH")
        if manifest.get("pr_body_checkpoint_path") != body_path:
            raise Stop("RELEASE_READINESS_FRESH_PR_BODY_PATH_MISMATCH")

        packet_path = (directory / "release-pr-packet.json").as_posix()
        packet_bytes = git_show_bytes(control_head, packet_path)
        if sha256_bytes(packet_bytes) != manifest.get("release_pr_packet_sha256"):
            raise Stop("RELEASE_READINESS_FRESH_PR_PACKET_HASH_MISMATCH")
        packet = json.loads(packet_bytes)
        expected_packet = build_release_pr_packet(
            authority,
            worktree,
            readiness_request_id=request["request_id"],
            preview_request_id=continuation["preview_request_id"],
            body_checkpoint_path=body_path,
        )
        if packet != expected_packet:
            raise Stop("RELEASE_READINESS_FRESH_PR_PACKET_MISMATCH")
        if manifest.get("release_pr_packet_path") != packet_path:
            raise Stop("RELEASE_READINESS_FRESH_PR_PACKET_PATH_MISMATCH")
        if manifest.get("preview_request_id") != continuation["preview_request_id"]:
            raise Stop("RELEASE_READINESS_FRESH_PREVIEW_REQUEST_ID_MISMATCH")
        if manifest.get("release_phase_continuation") != continuation:
            raise Stop("RELEASE_READINESS_FRESH_CONTINUATION_MISMATCH")
    else:
        for field in (
            "release_phase_continuation",
            "release_pr_packet_path",
            "release_pr_packet_sha256",
            "pr_body_checkpoint_path",
            "pr_body_sha256",
            "preview_request_id",
        ):
            if manifest.get(field) is not None:
                raise Stop("RELEASE_READINESS_FRESH_UNEXPECTED_PR_PACKET:" + field)

    if manifest.get("pr_created") is not False or manifest.get("owner_gate_2") is not False:
        raise Stop("RELEASE_READINESS_FRESH_AUTHORITY_LEAK")
    if remote_head(ROOT, request["target_branch"]) != request["target_sha"]:
        raise Stop("RELEASE_READINESS_FRESH_TARGET_DRIFT")
    verification = {
        "schema_version": 1,
        "kind": "REMOTE_IMPLEMENTATION_RELEASE_READINESS_VERIFICATION",
        "request_id": request["request_id"],
        "school_key": request["school_key"],
        "protected_main_sha": live_main,
        "target_branch": request["target_branch"],
        "target_sha": request["target_sha"],
        "checkpoint_manifest_sha256": last["checkpoint_manifest_sha256"],
        "readiness_proof_sha256": manifest["readiness_proof_sha256"],
        "remote_release_readiness_equivalence": "PASS",
        "release_pr_packet_sha256": manifest.get("release_pr_packet_sha256"),
        "pr_body_sha256": manifest.get("pr_body_sha256"),
        "preview_request_id": manifest.get("preview_request_id"),
        "tracked_mutation": "NONE",
        "pr_created": False,
        "preview_verified": False,
        "owner_gate_2": False,
    }
    verify_dir = Path(
        ".remote-implementation/verifications/%s/%s"
        % (request["school_key"], request["request_id"])
    )
    write_json(verify_dir / "release-readiness-verification.json", verification)
    local_state = read_json(STATE_PATH)
    validate_control_state(local_state)
    local_last = local_state.get("last_operation") or {}
    if (local_last.get("operation") != OP_RELEASE_READINESS
        or local_last.get("request_id") != request["request_id"]):
        raise Stop("RELEASE_READINESS_FRESH_CONTROL_MOVED")
    local_last["fresh_runner_verification"] = "PASS"
    local_last["remote_release_readiness_equivalence"] = "PASS"
    local_last["release_pr_packet_sha256"] = manifest.get("release_pr_packet_sha256")
    local_last["preview_request_id"] = manifest.get("preview_request_id")
    local_state["last_operation"] = local_last
    write_json(STATE_PATH, local_state)
    commit = commit_control(
        control_head,
        "persist fresh release readiness verification %s" % request["request_id"],
        [STATE_PATH, verify_dir],
    )
    print("REMOTE RELEASE READINESS EQUIVALENCE: PASS commit=%s" % commit)
    return 0


def verify_release_preview(
    live_main: str, control_head: str, state: dict,
) -> int:
    """Independent exact PR+Preview recheck, preserving absent Gate 2 authority."""
    last = state.get("last_operation") or {}
    if last.get("fresh_runner_verification") == "PASS":
        print("REMOTE PR/PREVIEW: PASS (already fresh-verified)")
        return 0
    checkpoint_bytes = git_show_bytes(control_head, last["checkpoint_manifest_path"])
    if sha256_bytes(checkpoint_bytes) != last["checkpoint_manifest_sha256"]:
        raise Stop("PREVIEW_FRESH_CHECKPOINT_HASH_MISMATCH")
    manifest = json.loads(checkpoint_bytes)
    if manifest.get("kind") != "REMOTE_IMPLEMENTATION_OWNER_GATE_2_READY_CHECKPOINT":
        raise Stop("PREVIEW_FRESH_CHECKPOINT_KIND_MISMATCH")
    if (manifest.get("gate2_status") != "OWNER_GATE_2_READY"
        or manifest.get("protected_main_sha") != live_main
        or manifest.get("owner_gate_2_approved") is not False
        or manifest.get("merged") is not False):
        raise Stop("PREVIEW_FRESH_OWNER_GATE_BOUNDARY_MISMATCH")
    directory = Path(last["checkpoint_manifest_path"]).parent
    request_bytes = git_show_bytes(control_head, (directory / "request.json").as_posix())
    if sha256_bytes(request_bytes) != manifest["request_sha256"]:
        raise Stop("PREVIEW_FRESH_REQUEST_HASH_MISMATCH")
    request = json.loads(request_bytes)
    if (request.get("operation") != OP_RELEASE_PREVIEW_VERIFY
        or request.get("request_id") != manifest["request_id"]):
        raise Stop("PREVIEW_FRESH_REQUEST_INVALID")
    proof_bytes = git_show_bytes(control_head, (directory / "preview-proof.json").as_posix())
    if sha256_bytes(proof_bytes) != manifest["preview_proof_sha256"]:
        raise Stop("PREVIEW_FRESH_PROOF_HASH_MISMATCH")
    saved = json.loads(proof_bytes)
    authority = verify_release_preview_authority(
        request, control_head, source_repo=ROOT
    )
    worktree = add_existing_onboarding_worktree(
        request["target_branch"], request["target_sha"], request["school_key"]
    )
    fresh = verify_pr_checks_and_preview(
        worktree,
        pr_number=request["pr_number"],
        target_branch=authority["target_branch"],
        target_sha=authority["target_sha"],
        exact_pr_body_sha256=authority["pr_body_sha256"],
        school_key=request["school_key"],
    )
    fresh.update({
        "school_key": request["school_key"],
        "protected_main_sha": live_main,
        "readiness_request_id": authority["readiness_request_id"],
        "readiness_checkpoint_sha256": authority["readiness_checkpoint_sha256"],
        "readiness_verification_sha256": authority["readiness_verification_sha256"],
        "approved_plan_hash": request["approved_plan_hash"],
        "release_manifest_sha256": request["release_manifest_sha256"],
    })
    if fresh != saved:
        raise Stop("PREVIEW_FRESH_STRUCTURED_EQUIVALENCE_MISMATCH")
    for key, expected in (
        ("pr_number", fresh["pr_number"]),
        ("pr_head_sha", fresh["target_sha"]),
        ("pr_body_sha256", fresh["pr_body_sha256"]),
        ("preview_url", fresh["preview_url"]),
        ("preview_deployment_id", fresh["preview_deployment_id"]),
        ("preview_deployment_sha", fresh["preview_deployment_sha"]),
    ):
        if manifest.get(key) != expected:
            raise Stop("PREVIEW_FRESH_MANIFEST_MISMATCH:" + key)
    if remote_head(ROOT, request["target_branch"]) != request["target_sha"]:
        raise Stop("PREVIEW_FRESH_TARGET_MOVED")
    verification = {
        "schema_version": 1,
        "kind": "REMOTE_IMPLEMENTATION_OWNER_GATE_2_READY_VERIFICATION",
        "request_id": request["request_id"],
        "school_key": request["school_key"],
        "protected_main_sha": live_main,
        "target_branch": request["target_branch"],
        "target_sha": request["target_sha"],
        "checkpoint_manifest_sha256": last["checkpoint_manifest_sha256"],
        "pr_number": fresh["pr_number"],
        "pr_head_sha": fresh["target_sha"],
        "preview_deployment_id": fresh["preview_deployment_id"],
        "preview_deployment_sha": fresh["preview_deployment_sha"],
        "preview_url": fresh["preview_url"],
        "remote_release_preview_equivalence": "PASS",
        "owner_gate_2_approved": False,
        "merged": False,
    }
    verification_dir = Path(
        ".remote-implementation/verifications/%s/%s"
        % (request["school_key"], request["request_id"])
    )
    write_json(
        verification_dir / "release-preview-verification.json", verification
    )
    local_state = read_json(STATE_PATH)
    validate_control_state(local_state)
    local_last = local_state.get("last_operation") or {}
    if (local_last.get("operation") != OP_RELEASE_PREVIEW_VERIFY
        or local_last.get("request_id") != request["request_id"]):
        raise Stop("PREVIEW_FRESH_CONTROL_MOVED")
    local_last["fresh_runner_verification"] = "PASS"
    local_last["remote_release_preview_equivalence"] = "PASS"
    if "approved_home_arena_presentation" in fresh:
        status = fresh["approved_home_arena_presentation"]["status"]
        if manifest.get("approved_home_arena_presentation") != status:
            raise Stop("PREVIEW_FRESH_APPROVED_ARENA_STATUS_MISMATCH")
        local_last["approved_home_arena_presentation"] = status
    local_state["last_operation"] = local_last
    write_json(STATE_PATH, local_state)
    commit = commit_control(
        control_head,
        "persist exact PR-head Preview verification %s" % request["request_id"],
        [STATE_PATH, verification_dir],
    )
    print("REMOTE PR/PREVIEW EQUIVALENCE: PASS commit=%s" % commit)
    return 0


def verify_gate2_approval(live_main: str, control_head: str, state: dict) -> int:
    """Fresh, independent exact approved Preview recheck; no merge."""
    last = state.get("last_operation") or {}
    if last.get("fresh_runner_verification") == "PASS":
        print("OWNER GATE 2: PASS (previously verified)")
        return 0
    checkpoint_bytes = git_show_bytes(control_head, last["checkpoint_manifest_path"])
    if sha256_bytes(checkpoint_bytes) != last["checkpoint_manifest_sha256"]:
        raise Stop("GATE2_FRESH_CHECKPOINT_HASH_MISMATCH")
    manifest = json.loads(checkpoint_bytes)
    if (
        manifest.get("kind") != "REMOTE_IMPLEMENTATION_OWNER_GATE_2_APPROVED_CHECKPOINT"
        or manifest.get("protected_main_sha") != live_main
        or manifest.get("status") != "OWNER_GATE_2_APPROVED"
        or manifest.get("owner_gate_2_approved") is not True
        or manifest.get("merged") is not False
    ):
        raise Stop("GATE2_FRESH_CHECKPOINT_STATE_INVALID")
    path = Path(last["checkpoint_manifest_path"]).parent
    request_bytes = git_show_bytes(control_head, (path / "request.json").as_posix())
    if sha256_bytes(request_bytes) != manifest["request_sha256"]:
        raise Stop("GATE2_FRESH_REQUEST_HASH_MISMATCH")
    request = json.loads(request_bytes)
    if (
        request.get("operation") != OP_RELEASE_GATE2_APPROVAL
        or request.get("request_id") != manifest["request_id"]
    ):
        raise Stop("GATE2_FRESH_REQUEST_INVALID")
    recorded_bytes = git_show_bytes(
        control_head, (path / "gate2-approval-proof.json").as_posix()
    )
    if sha256_bytes(recorded_bytes) != manifest["approval_proof_sha256"]:
        raise Stop("GATE2_FRESH_PROOF_HASH_MISMATCH")
    recorded = json.loads(recorded_bytes)
    fresh = approve_exact_gate2(request, control_head, repo=ROOT)
    if recorded != fresh:
        raise Stop("GATE2_FRESH_STRUCTURED_EQUIVALENCE_MISMATCH")
    for field, expected in (
        ("pr_number", fresh["pr_number"]),
        ("pr_head_sha", fresh["target_sha"]),
        ("preview_deployment_id", fresh["preview_deployment_id"]),
        ("preview_url", fresh["preview_url"]),
        ("preview_checkpoint_sha256", fresh["preview_checkpoint_sha256"]),
    ):
        if manifest.get(field) != expected:
            raise Stop("GATE2_FRESH_MANIFEST_MISMATCH:" + field)
    continuation = request.get("final_release_continuation")
    if continuation is not None:
        packet_path = (path / "gate2-merge-packet.json").as_posix()
        packet_bytes = git_show_bytes(control_head, packet_path)
        if sha256_bytes(packet_bytes) != manifest.get("gate2_merge_packet_sha256"):
            raise Stop("GATE2_FRESH_MERGE_PACKET_HASH_MISMATCH")
        packet = json.loads(packet_bytes)
        expected_packet = build_gate2_merge_packet(
            request,
            fresh,
            production_request_id=continuation["production_request_id"],
        )
        if packet != expected_packet:
            raise Stop("GATE2_FRESH_MERGE_PACKET_MISMATCH")
        if manifest.get("gate2_merge_packet_path") != packet_path:
            raise Stop("GATE2_FRESH_MERGE_PACKET_PATH_MISMATCH")
        if manifest.get("production_request_id") != continuation["production_request_id"]:
            raise Stop("GATE2_FRESH_PRODUCTION_REQUEST_ID_MISMATCH")
        if manifest.get("final_release_continuation") != continuation:
            raise Stop("GATE2_FRESH_CONTINUATION_MISMATCH")
    else:
        for field in (
            "final_release_continuation",
            "gate2_merge_packet_path",
            "gate2_merge_packet_sha256",
            "production_request_id",
        ):
            if manifest.get(field) is not None:
                raise Stop("GATE2_FRESH_UNEXPECTED_MERGE_PACKET:" + field)

    if remote_head(ROOT, request["target_branch"]) != request["target_sha"]:
        raise Stop("GATE2_FRESH_TARGET_REF_MOVED")
    verification = {
        "schema_version": 1,
        "kind": "REMOTE_IMPLEMENTATION_OWNER_GATE_2_APPROVAL_VERIFICATION",
        "status": "PASS",
        "request_id": request["request_id"],
        "school_key": request["school_key"],
        "checkpoint_sha256": last["checkpoint_manifest_sha256"],
        "pr_number": fresh["pr_number"],
        "pr_head_sha": fresh["target_sha"],
        "preview_deployment_id": fresh["preview_deployment_id"],
        "preview_url": fresh["preview_url"],
        "owner_gate_2_approved": True,
        "merged": False,
        "gate2_merge_packet_sha256": manifest.get("gate2_merge_packet_sha256"),
        "production_request_id": manifest.get("production_request_id"),
        "remote_gate2_approval_equivalence": "PASS",
    }
    folder = Path(
        ".remote-implementation/verifications/%s/%s"
        % (request["school_key"], request["request_id"])
    )
    write_json(folder / "gate2-approval-verification.json", verification)
    local = read_json(STATE_PATH)
    validate_control_state(local)
    current = local.get("last_operation") or {}
    if (
        current.get("operation") != OP_RELEASE_GATE2_APPROVAL
        or current.get("request_id") != request["request_id"]
    ):
        raise Stop("GATE2_FRESH_CONTROL_MOVED")
    current["fresh_runner_verification"] = "PASS"
    current["remote_gate2_approval_equivalence"] = "PASS"
    current["gate2_merge_packet_sha256"] = manifest.get("gate2_merge_packet_sha256")
    current["production_request_id"] = manifest.get("production_request_id")
    local["last_operation"] = current
    write_json(STATE_PATH, local)
    commit = commit_control(
        control_head,
        "persist exact Owner Gate 2 fresh verification %s" % request["request_id"],
        [STATE_PATH, folder],
    )
    print("OWNER GATE 2 EQUIVALENCE PASS commit=%s" % commit)
    return 0


def verify_exact_production(live_main: str, control_head: str, state: dict) -> int:
    """Fresh-replay permanent Production gates + exact merged SHA/JSON."""
    last = state.get("last_operation") or {}
    if last.get("fresh_runner_verification") == "PASS":
        print("REMOTE PRODUCTION: PASS (previously verified)")
        return 0
    checkpoint_bytes = git_show_bytes(control_head, last["checkpoint_manifest_path"])
    if sha256_bytes(checkpoint_bytes) != last["checkpoint_manifest_sha256"]:
        raise Stop("PRODUCTION_FRESH_CHECKPOINT_HASH_MISMATCH")
    manifest = json.loads(checkpoint_bytes)
    if (
        manifest.get("kind") != "REMOTE_IMPLEMENTATION_EXACT_PRODUCTION_CHECKPOINT"
        or manifest.get("status") != "PRODUCTION_PROOF_PASS"
        or manifest.get("protected_main_sha") != live_main
        or manifest.get("owner_gate_2_approved") is not True
        or manifest.get("merged") is not True
        or manifest.get("production_proof") is not True
    ):
        raise Stop("PRODUCTION_FRESH_CHECKPOINT_STATE_INVALID")
    directory = Path(last["checkpoint_manifest_path"]).parent
    request_bytes = git_show_bytes(control_head, (directory / "request.json").as_posix())
    if sha256_bytes(request_bytes) != manifest["request_sha256"]:
        raise Stop("PRODUCTION_FRESH_REQUEST_HASH_MISMATCH")
    request = json.loads(request_bytes)
    if (
        request.get("operation") != OP_RELEASE_PRODUCTION_PROOF
        or request.get("expected_protected_main_sha") != live_main
        or request.get("merge_sha") != manifest.get("merge_sha")
        or request.get("request_id") != manifest["request_id"]
    ):
        raise Stop("PRODUCTION_FRESH_REQUEST_INVALID")
    proof_bytes = git_show_bytes(
        control_head, (directory / "production-proof.json").as_posix()
    )
    if sha256_bytes(proof_bytes) != manifest["production_proof_sha256"]:
        raise Stop("PRODUCTION_FRESH_PROOF_HASH_MISMATCH")
    recorded = json.loads(proof_bytes)
    packet = verify_final_release_packet_binding(
        request,
        control_head,
        repo=ROOT,
    )
    authority = verify_gate2_approved_chain(request, control_head, repo=ROOT)
    if packet and packet.get("production_recovery_verified") is True:
        authority["production_recovery_verified"] = True
    fresh = run_permanent_production_proof(request, authority, repo=ROOT)
    if fresh != recorded:
        raise Stop("PRODUCTION_FRESH_STRUCTURED_EQUIVALENCE_MISMATCH")
    for field, expected in (
        ("pr_number", fresh["pr_number"]),
        ("pr_head_sha", fresh["pr_head_sha"]),
        ("merge_sha", fresh["merge_sha"]),
        ("merge_parent_main", fresh["merge_parent_main"]),
        ("merge_parent_onboarding", fresh["merge_parent_onboarding"]),
        ("production_deployment_id", fresh["production_deployment_id"]),
        ("production_json_checked_count", fresh["production_json_checked_count"]),
    ):
        if manifest.get(field) != expected:
            raise Stop("PRODUCTION_FRESH_MANIFEST_MISMATCH:" + field)
    if remote_head(ROOT, request["target_branch"]) != request["target_sha"]:
        raise Stop("PRODUCTION_FRESH_TARGET_REF_MOVED")
    verification = {
        "schema_version": 1,
        "kind": "REMOTE_IMPLEMENTATION_EXACT_PRODUCTION_VERIFICATION",
        "status": "COMPLETE",
        "request_id": request["request_id"],
        "school_key": request["school_key"],
        "checkpoint_sha256": last["checkpoint_manifest_sha256"],
        "pr_number": request["pr_number"],
        "pr_head_sha": request["target_sha"],
        "merge_sha": request["merge_sha"],
        "protected_main_sha": live_main,
        "production_deployment_sha": fresh["production_deployment_sha"],
        "production_deployment_id": fresh["production_deployment_id"],
        "production_json_checked_count": fresh["production_json_checked_count"],
        "exact_production_equivalence": "PASS",
        "owner_gate_2_approved": True,
        "merged": True,
        "production_proof": True,
    }
    folder = Path(
        ".remote-implementation/verifications/%s/%s"
        % (request["school_key"], request["request_id"])
    )
    write_json(folder / "production-verification.json", verification)
    local = read_json(STATE_PATH)
    validate_control_state(local)
    current = local.get("last_operation") or {}
    if (
        current.get("operation") != OP_RELEASE_PRODUCTION_PROOF
        or current.get("request_id") != request["request_id"]
    ):
        raise Stop("PRODUCTION_FRESH_CONTROL_MOVED")
    current["fresh_runner_verification"] = "PASS"
    current["remote_production_proof_equivalence"] = "PASS"
    local["last_operation"] = current
    write_json(STATE_PATH, local)
    commit = commit_control(
        control_head,
        "persist independent exact Production proof %s" % request["request_id"],
        [STATE_PATH, folder],
    )
    print("REMOTE EXACT PRODUCTION PROOF EQUIVALENCE PASS commit=%s" % commit)
    return 0


def main() -> int:
    DIAG.mkdir(parents=True, exist_ok=True)
    try:
        configure_git()
        live_main, control_head = fetch_operational_refs()
        state = git_show_json(control_head, STATE_PATH.as_posix())
        validate_control_state(state)
        if state.get("lifecycle_state") != LIFECYCLE_IDLE:
            raise Stop("FRESH_VERIFY_CONTROL_NOT_IDLE")
        last = state.get("last_operation") or {}
        if last.get("operation") == OP_EXPANSION_REBOOTSTRAP_FROM_FREEZE:
            return verify_expansion_rebootstrap_equivalence(
                live_main=live_main,
                control_head=control_head,
                state=state,
                diag=DIAG,
            )
        if last.get("operation") == OP_EXPANSION_PHASE0:
            return verify_expansion_phase0_equivalence(
                live_main=live_main,
                control_head=control_head,
                state=state,
                diag=DIAG,
            )
        if last.get("operation") == OP_PHASE0_SCOPE_SUPERSESSION:
            return verify_scope_supersession_equivalence(
                live_main=live_main,
                control_head=control_head,
                state=state,
                diag=DIAG,
            )
        if last.get("operation") == OP_RELEASE_GATE2_APPROVAL:
            return verify_gate2_approval(live_main, control_head, state)
        if last.get("operation") == OP_RELEASE_PRODUCTION_PROOF:
            return verify_exact_production(live_main, control_head, state)
        if last.get("operation") == OP_RELEASE_PREVIEW_VERIFY:
            return verify_release_preview(live_main, control_head, state)
        if last.get("operation") == OP_UNPUBLISHED_SEAL_SUPERSESSION:
            from remote_implementation_unpublished_seal_transaction import fresh_verify
            return fresh_verify(live_main, control_head, state, diag=DIAG / "unpublished-seal")
        if last.get("operation") == OP_RELEASE_PRESENTATION_REFRESH:
            return verify_presentation_refresh_equivalence(
                live_main, control_head, state,
            )
        if last.get("operation") == OP_RELEASE_READINESS:
            return verify_release_readiness(live_main, control_head, state)
        if last.get("operation") == OP_STAGE2_CENSUS:
            return verify_stage2_census(
                live_main,
                control_head,
                state,
            )
        if last.get("operation") == OP_STAGE2_PROPOSAL_REHEARSAL:
            return verify_stage2_proposal_rehearsal(
                live_main,
                control_head,
                state,
            )
        if last.get("operation") == OP_STAGE2_GATE1_FILL:
            return verify_stage2_gate1_fill(
                live_main,
                control_head,
                state,
            )
        if last.get("operation") == OP_STAGE2_PRESEAL_REHEARSAL:
            return verify_stage2_preseal_rehearsal(
                live_main,
                control_head,
                state,
            )
        if last.get("operation") == OP_STAGE2_GATE1_SEAL:
            return verify_stage2_gate1_seal(
                live_main,
                control_head,
                state,
            )
        if last.get("operation") == OP_STAGE2_SEALED_APPLY:
            return verify_stage2_sealed_apply(
                live_main,
                control_head,
                state,
            )
        if last.get("operation") == OP_STAGE2_RECONCILIATION_DIAGNOSTIC:
            return verify_stage2_reconciliation_diagnostic(
                live_main,
                control_head,
                state,
            )
        if last.get("operation") == OP_STAGE2_CURRENT_MAIN_REFRESH:
            return verify_stage2_current_main_refresh(
                live_main,
                control_head,
                state,
            )
        if last.get("operation") == OP_STAGE2_CURRENT_PROGRAM_KEY_REBASE:
            return verify_key_rebase(live_main, control_head, state)
        if last.get("operation") == OP_STAGE2_OPPONENT_DISPLAY_NORMALIZE:
            return verify_stage2_opponent_display_normalization(
                live_main,
                control_head,
                state,
            )
        if last.get("operation") == OP_VENUE_IDENTITY_MAINTENANCE:
            return verify_venue_identity_maintenance(
                live_main,
                control_head,
                state,
            )
        if last.get("operation") != OP_PHASE0:
            if last.get("operation") == OP_RECOVER:
                print("REMOTE PHASE 0 VERIFICATION: NOT APPLICABLE AFTER ABANDONED RECOVERY")
                return 0
            raise Stop("FRESH_VERIFY_NO_PHASE0_SUCCESSOR")
        if last.get("fresh_runner_verification") == "PASS":
            print("REMOTE PHASE 0 EQUIVALENCE: PASS (already verified)")
            return 0

        successor_path = last["successor_manifest_path"]
        successor_bytes = git_show_bytes(control_head, successor_path)
        if sha256_bytes(successor_bytes) != last["successor_manifest_sha256"]:
            raise Stop("FRESH_VERIFY_SUCCESSOR_HASH_MISMATCH")
        successor = json.loads(successor_bytes)
        if successor.get("protected_main_sha") != live_main:
            raise Stop("FRESH_VERIFY_MAIN_CHANGED")
        target_branch = successor["target_branch"]
        target_sha = remote_head(ROOT, target_branch)
        if target_sha != successor["prepared_commit_sha"]:
            raise Stop("FRESH_VERIFY_TARGET_REF_MISMATCH")
        git(
            "fetch",
            "--no-tags",
            "origin",
            "+refs/heads/%s:refs/remotes/origin/remote-target" % target_branch,
        )
        fetched_target = git(
            "rev-parse",
            "refs/remotes/origin/remote-target",
        ).stdout.strip()
        if fetched_target != target_sha:
            raise Stop("FRESH_VERIFY_TARGET_FETCH_MISMATCH")

        writeahead_path = successor["writeahead_manifest_path"]
        writeahead_bytes = git_show_bytes(control_head, writeahead_path)
        if (
            sha256_bytes(writeahead_bytes)
            != successor["writeahead_manifest_sha256"]
        ):
            raise Stop("FRESH_VERIFY_WRITEAHEAD_HASH_MISMATCH")
        manifest = json.loads(writeahead_bytes)
        prefix = Path(writeahead_path).parent
        bundle = Path(tempfile.mkdtemp(prefix="remote-fresh-writeahead-"))
        for relative, expected in manifest["sidecars"].items():
            data = git_show_bytes(
                control_head,
                (prefix / relative).as_posix(),
            )
            target = bundle / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
            if sha256_bytes(data) != expected:
                raise Stop(
                    "FRESH_VERIFY_SIDECAR_HASH_MISMATCH:%s" % relative
                )

        prepared = manifest["prepared_commit_sha"]
        parent = git("rev-parse", "%s^" % prepared).stdout.strip()
        tree = git("rev-parse", "%s^{tree}" % prepared).stdout.strip()
        if parent != manifest["prepared_parent_sha"]:
            raise Stop("FRESH_VERIFY_PARENT_MISMATCH")
        if tree != manifest["prepared_tree_sha"]:
            raise Stop("FRESH_VERIFY_TREE_MISMATCH")
        changed = sorted(
            line.strip()
            for line in git(
                "diff-tree",
                "--no-commit-id",
                "--name-only",
                "-r",
                prepared,
            ).stdout.splitlines()
            if line.strip()
        )
        if changed != sorted(manifest["changed_paths"]):
            raise Stop("FRESH_VERIFY_CHANGED_PATH_MISMATCH")
        for path, expected in manifest["changed_file_sha256"].items():
            if sha256_bytes(git_show_bytes(prepared, path)) != expected:
                raise Stop(
                    "FRESH_VERIFY_CHANGED_FILE_HASH_MISMATCH:%s" % path
                )

        freeze_bytes = (bundle / "integration-freeze.json").read_bytes()
        if (
            sha256_bytes(freeze_bytes)
            != manifest["integration_freeze_sha256"]
        ):
            raise Stop("FRESH_VERIFY_INTEGRATION_FREEZE_HASH_MISMATCH")
        integration = json.loads(freeze_bytes)
        if (
            integration.get("integration_base_sha") != live_main
            or integration.get("origin_main_sha") != live_main
        ):
            raise Stop("FRESH_VERIFY_INTEGRATION_BASE_MISMATCH")

        verify_tree = Path(
            tempfile.mkdtemp(prefix="remote-phase0-verify-")
        )
        shutil.rmtree(verify_tree)
        git("worktree", "add", "--detach", str(verify_tree), prepared)
        validation = run(
            [sys.executable, "tools/validate_data.py"],
            cwd=verify_tree,
            check=False,
        )
        (DIAG / "validate-data.log").write_text(
            validation.stdout,
            encoding="utf-8",
        )
        if validation.returncode != 0:
            raise Stop("FRESH_VERIFY_REPOSITORY_VALIDATION_FAILED")

        for name in REQUIRED_PACKAGE_FILES:
            data = (
                verify_tree
                / "schools"
                / successor["school_key"]
                / name
            ).read_bytes()
            if (
                sha256_bytes(data)
                != manifest["package_member_sha256"].get(name)
            ):
                raise Stop(
                    "FRESH_VERIFY_PACKAGE_MEMBER_HASH_MISMATCH:%s" % name
                )

        sem_script = (
            "import json,sys\n"
            "from pathlib import Path\n"
            "root=Path(sys.argv[1]); school=sys.argv[2]\n"
            "sys.path.insert(0,str(root/'tools'))\n"
            "from integration_freeze_guard import build_source_game_semantic_snapshot, semantic_snapshot_sha256\n"
            "snap=build_source_game_semantic_snapshot(root/'schools'/school/'source-games.csv')\n"
            "print(json.dumps({'hash':semantic_snapshot_sha256(snap)},sort_keys=True))\n"
        )
        sem = run(
            [
                sys.executable,
                "-c",
                sem_script,
                str(verify_tree),
                successor["school_key"],
            ],
            check=True,
        )
        semantic_hash = json.loads(sem.stdout)["hash"]
        if semantic_hash != manifest["semantic_snapshot_sha256"]:
            raise Stop("FRESH_VERIFY_SEMANTIC_SNAPSHOT_MISMATCH")

        verification = {
            "schema_version": 1,
            "kind": "REMOTE_IMPLEMENTATION_FRESH_VERIFICATION",
            "request_id": successor["request_id"],
            "school_key": successor["school_key"],
            "protected_main_sha": live_main,
            "target_branch": target_branch,
            "target_sha": target_sha,
            "prepared_commit_sha": prepared,
            "prepared_tree_sha": tree,
            "prepared_parent_sha": parent,
            "integration_freeze_sha256": manifest[
                "integration_freeze_sha256"
            ],
            "semantic_snapshot_sha256": semantic_hash,
            "repository_validation": "PASS",
            "exact_sidecars_verified": True,
            "package_member_hashes_verified": True,
            "remote_phase0_equivalence": "PASS",
        }
        directory = Path(
            ".remote-implementation/verifications/%s/%s"
            % (successor["school_key"], successor["request_id"])
        )
        write_json(directory / "fresh-verification.json", verification)

        local_state = read_json(STATE_PATH)
        validate_control_state(local_state)
        local_last = local_state.get("last_operation") or {}
        if local_last.get("request_id") != successor["request_id"]:
            raise Stop("FRESH_VERIFY_CONTROL_MOVED")
        local_last["fresh_runner_verification"] = "PASS"
        local_last["remote_phase0_equivalence"] = "PASS"
        local_state["last_operation"] = local_last
        write_json(STATE_PATH, local_state)
        commit = commit_control(
            control_head,
            "persist fresh Phase 0 verification %s"
            % successor["request_id"],
            [STATE_PATH, directory],
        )
        print(
            "REMOTE PHASE 0 EQUIVALENCE: PASS verification_commit=%s"
            % commit
        )
        return 0
    except (
        Stop,
        RemoteImplementationError,
        FileNotFoundError,
        ValueError,
    ) as exc:
        DIAG.mkdir(parents=True, exist_ok=True)
        (DIAG / "stop.txt").write_text(
            str(exc) + "\n",
            encoding="utf-8",
        )
        print("STOP: %s" % exc)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
