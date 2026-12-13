#!/usr/bin/env python3
"""Read-only remote orchestration for exact Stage 2 proposal rehearsal.

This module authenticates durable Stage-2 authority and an exact recommendation-map
payload, invokes the unchanged permanent implementation_stage2.py coordinator with
--map against an exact onboarding worktree, and proves that the rehearsal leaves
tracked basketball state untouched. It never parses or interprets recommendation
actions itself.
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path
from typing import Any

from remote_implementation_control import sha256_bytes, sha256_file
from remote_implementation_io import (
    ROOT,
    Stop,
    git_show_bytes,
    run,
    runtime_tool_sha256_manifest,
)
from remote_implementation_stage2_census import (
    STAGE2_ARTIFACT_NAMES,
    STAGE2_CENSUS,
    STAGE2_STATUS,
    RUNTIME_ROOT,
    normalize_artifact_bytes,
    restore_integration_freeze,
    authenticated_chronology_preview_bytes,
    tracked_worktree_state,
)
from remote_implementation_stage2_opponent_display import (
    EXPANSION_FREEZE_KIND,
    EXPANSION_LEGACY_WARNING_RES,
)

SITE_DIAGNOSTIC = "last-rehearsal-site-gate.json"
PROPOSAL_ARTIFACT_NAMES = (*STAGE2_ARTIFACT_NAMES, SITE_DIAGNOSTIC)
PROPOSAL_ALLOWED_STATUSES = {"OWNER_GATE_1_READY", "BLOCKED"}
ACCOMPLISHMENT_PATCH_ACTION = "APPLY_ACCOMPLISHMENT_PATCH"


def _decision_universe_sha256(decisions: list[dict[str, Any]]) -> str:
    ordered = sorted(
        decisions,
        key=lambda row: str(row.get("decision_id", "")),
    )
    payload = json.dumps(
        ordered,
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8")
    return sha256_bytes(payload)


def accomplishment_action_compatibility(
    plan: dict[str, Any],
    expected_decision_universe_sha256: str,
    runtime_decision_universe_sha256: str,
) -> dict[str, str]:
    """Allow only the generic accomplishment action-vocabulary addition."""

    decisions = list(plan.get("decisions") or [])
    actual_runtime_sha = _decision_universe_sha256(decisions)
    if actual_runtime_sha != runtime_decision_universe_sha256:
        raise Stop("STAGE2_PROPOSAL_RUNTIME_PLAN_DECISION_UNIVERSE_MISMATCH")
    if runtime_decision_universe_sha256 == expected_decision_universe_sha256:
        return {
            "status": "EXACT",
            "kind": "EXACT_DECISION_UNIVERSE",
            "authority_decision_universe_sha256": expected_decision_universe_sha256,
            "runtime_decision_universe_sha256": runtime_decision_universe_sha256,
            "legacy_compatible_sha256": runtime_decision_universe_sha256,
        }

    legacy: list[dict[str, Any]] = []
    removed = 0
    for row in decisions:
        copy = dict(row)
        if copy.get("category") == "accomplishments":
            actions = list(copy.get("allowed_actions") or [])
            if ACCOMPLISHMENT_PATCH_ACTION in actions:
                copy["allowed_actions"] = [
                    action
                    for action in actions
                    if action != ACCOMPLISHMENT_PATCH_ACTION
                ]
                removed += 1
        legacy.append(copy)
    if removed != 1:
        raise Stop("STAGE2_PROPOSAL_DECISION_UNIVERSE_MISMATCH")
    legacy_sha = _decision_universe_sha256(legacy)
    if legacy_sha != expected_decision_universe_sha256:
        raise Stop("STAGE2_PROPOSAL_DECISION_UNIVERSE_MISMATCH")
    return {
        "status": "PASS",
        "kind": "ACCOMPLISHMENT_ACTION_VOCABULARY_ADDITION",
        "authority_decision_universe_sha256": expected_decision_universe_sha256,
        "runtime_decision_universe_sha256": runtime_decision_universe_sha256,
        "legacy_compatible_sha256": legacy_sha,
    }


def _bound_json(
    control_commit: str,
    ref: dict[str, Any],
    *,
    source_repo: Path = ROOT,
    mismatch_code: str,
) -> tuple[dict[str, Any], bytes]:
    data = git_show_bytes(control_commit, ref["path"], cwd=source_repo)
    if sha256_bytes(data) != ref["sha256"]:
        raise Stop(mismatch_code)
    try:
        return json.loads(data), data
    except (TypeError, ValueError) as exc:
        raise Stop(mismatch_code + "_JSON_INVALID") from exc


def _freeze_from_writeahead(
    *,
    control_commit: str,
    writeahead_path: str,
    writeahead_sha256: str,
    request: dict[str, Any],
    source_repo: Path,
) -> tuple[bytes, dict[str, Any]]:
    data = git_show_bytes(control_commit, writeahead_path, cwd=source_repo)
    if sha256_bytes(data) != writeahead_sha256:
        raise Stop("STAGE2_PROPOSAL_WRITEAHEAD_HASH_MISMATCH")
    writeahead = json.loads(data)
    if writeahead.get("kind") != "REMOTE_IMPLEMENTATION_WRITEAHEAD":
        raise Stop("STAGE2_PROPOSAL_WRITEAHEAD_KIND_MISMATCH")
    if writeahead.get("school_key") != request["school_key"]:
        raise Stop("STAGE2_PROPOSAL_WRITEAHEAD_SCHOOL_MISMATCH")
    if writeahead.get("target_branch") != request["target_branch"]:
        raise Stop("STAGE2_PROPOSAL_WRITEAHEAD_BRANCH_MISMATCH")
    if writeahead.get("integration_freeze_sha256") != request["integration_freeze_sha256"]:
        raise Stop("STAGE2_PROPOSAL_WRITEAHEAD_FREEZE_MISMATCH")
    if writeahead.get("semantic_snapshot_sha256") != request["semantic_snapshot_sha256"]:
        raise Stop("STAGE2_PROPOSAL_WRITEAHEAD_SEMANTIC_MISMATCH")

    freeze_path = (Path(writeahead_path).parent / "integration-freeze.json").as_posix()
    freeze_bytes = git_show_bytes(control_commit, freeze_path, cwd=source_repo)
    sidecar_sha = (writeahead.get("sidecars") or {}).get("integration-freeze.json")
    if sidecar_sha != request["integration_freeze_sha256"]:
        raise Stop("STAGE2_PROPOSAL_FREEZE_SIDECAR_MISMATCH")
    if sha256_bytes(freeze_bytes) != request["integration_freeze_sha256"]:
        raise Stop("STAGE2_PROPOSAL_FREEZE_BYTES_MISMATCH")
    freeze = json.loads(freeze_bytes)
    if freeze.get("status") != "INTEGRATION_FROZEN":
        raise Stop("STAGE2_PROPOSAL_FREEZE_STATUS_MISMATCH")
    if freeze.get("school_key") != request["school_key"]:
        raise Stop("STAGE2_PROPOSAL_FREEZE_SCHOOL_MISMATCH")
    semantic = (freeze.get("source_game_semantic_guard") or {}).get("snapshot_sha256")
    if semantic != request["semantic_snapshot_sha256"]:
        raise Stop("STAGE2_PROPOSAL_FREEZE_SEMANTIC_MISMATCH")
    return freeze_bytes, writeahead


def _accepted_correction_locality_warnings(
    *, kind: str, authority: dict[str, Any], authority_path: str,
    warning_count: int, freeze_bytes: bytes, control_commit: str,
    source_repo: Path,
) -> list[str]:
    """Accept only frozen locality-only assertion deltas awaiting sealed sync.

    The permanent preflight already compares each live assertion to the
    authenticated pre-correction snapshot. Preserve every warning and decision;
    do not treat this compatibility as application or owner approval.
    """
    from integration_freeze_guard import semantic_snapshot_sha256

    def require(condition):
        if not condition:
            raise Stop("STAGE2_PROPOSAL_AUTHORITY_WARNINGS_PRESENT")

    if warning_count == 0:
        return []
    require(warning_count > 0
            and kind == "REMOTE_IMPLEMENTATION_STAGE2_CENSUS_CHECKPOINT"
            and authority.get("target_authority_kind") == "POST_PUBLICATION_CORRECTION")
    freeze = json.loads(freeze_bytes)
    require(freeze.get("workflow_kind") == "POST_PUBLICATION_CORRECTION"
            and freeze.get("status") == "INTEGRATION_FROZEN"
            and freeze.get("correction_mode") == "SOURCE_GAME_DELTA"
            # SOURCE_GAME_DELTA forbids package-only member declarations.
            and freeze.get("correction_package_members") == []
            and freeze.get("school_key") == authority.get("school_key"))
    ids = freeze.get("correction_source_game_ids")
    require(isinstance(ids, list) and len(ids) == warning_count
            and all(isinstance(s, str) and s for s in ids)
            and len(set(ids)) == len(ids))
    guards = [freeze.get(k) or {} for k in (
        "pre_correction_source_semantic_guard", "source_game_semantic_guard")]
    snapshots = [g.get("snapshot") for g in guards]
    require(all(isinstance(s, dict) and semantic_snapshot_sha256(s) == g.get("snapshot_sha256")
                for s, g in zip(snapshots, guards)))
    pre, post = snapshots
    fields = pre.get("fields")
    require(isinstance(fields, list) and fields == post.get("fields")
            and {"city", "state", "curated_site_type"}.issubset(fields))
    before, after = pre.get("rows"), post.get("rows")
    require(isinstance(before, dict) and isinstance(after, dict)
            and set(before) == set(after)
            and {sid for sid in before if before[sid] != after[sid]} == set(ids))
    expected = []
    for sid in ids:
        old, new = before[sid], after[sid]
        require(isinstance(old, dict) and isinstance(new, dict)
                and set(old) == set(new) == set(fields))
        delta = {k for k in fields if old[k] != new[k]}
        require(bool(delta) and delta <= {"city", "state"}
                and all(old[k] == "" and isinstance(new[k], str) and new[k].strip()
                        for k in delta)
                and old["curated_site_type"] in {"TEAM_HOME", "OPPONENT_HOME", "NEUTRAL"})
        expected.append(f"{sid}: global assertion differs in {', '.join(sorted(delta))} "
                        "(authorized correction delta pending sealed reconciliation)")
    plan_path = (Path(authority_path).parent / "plan.json").as_posix()
    plan_bytes = git_show_bytes(control_commit, plan_path, cwd=source_repo)
    if sha256_bytes(plan_bytes) != (authority.get("artifact_sha256") or {}).get("plan.json"):
        raise Stop("STAGE2_PROPOSAL_AUTHORITY_PLAN_HASH_MISMATCH")
    plan = json.loads(plan_bytes)
    warnings = plan.get("warnings")
    require(isinstance(warnings, list) and all(isinstance(w, str) for w in warnings)
            and sorted(warnings) == sorted(expected)
            and not plan.get("blockers") and not (plan.get("package") or {}).get("warnings")
            and plan.get("school_key") == freeze["school_key"])
    decisions = plan.get("decisions")
    require(isinstance(decisions, list) and len(decisions) == len(ids)
            and all(d.get("category") == "correction_site_patch"
                    and d.get("allowed_actions") == ["APPLY_CANONICAL_PATCH"]
                    and d.get("decision") == "PENDING"
                    and d.get("source_game_id") in ids
                    and d.get("source_value") == after[d["source_game_id"]]["curated_site_type"]
                    for d in decisions)
            and {d["source_game_id"] for d in decisions} == set(ids)
            and len({d.get("canonical_game_id") for d in decisions}) == len(ids)
            and all(d.get("canonical_game_id") for d in decisions)
            and _decision_universe_sha256(decisions) == authority.get("decision_universe_sha256"))
    return warnings


# These are warning receipts for already accepted competitive-game inclusion,
# not new classifications or a general exhibition-warning waiver. The exact
# Integration Freeze binds the complete six-file package, accepted Research
# Freeze, and semantic snapshot; any other freeze must fail closed.
FROZEN_COMPETITIVE_WARNING_RECEIPTS = {
    "e0d028f9421f2baabf3a90630a39777db5804e4d71635b41b204f0481d5101d4": {
        "school_key": "gonzaga",
        "research_freeze_zip_sha256": "ab8e26d22f4fde8ade2d94db256fdb4ac0076669846bba6efd8688f40db9eb60",
        "source-games.csv": "72061573d123b083ddc11ab339eb7675a204f622ba7099c6313ebdfb27c6eab0",
        "source-notes.md": "e1b6bcb0ba0891f726bef760bc82464c2c73b35dc12ee6d5d43b29b6c9dad36b",
        "semantic_snapshot_sha256": "6d9a1583e10b13e67c003446b803082d108a617ee4b7d6c03eb1f7a72b37c983",
        # Accepted frozen game rows, including the separately owner-adjudicated
        # Whitworth and Geiger Field games. The practice-game phrase for Utah
        # does not supersede its established official season/series inclusion.
        "games": {
            "GONZAGA-EXP-EWU4145-004": ("40", "72", "L"),
            "GONZAGA-EXP-UTAH-193839-001": ("29", "50", "L"),
            "GONZAGA-EXP-MEXICO-193839-001": ("58", "40", "W"),
            "GONZAGA-EXP-PASCO-NAVAL-194243-001": ("", "", "L"),
            "GONZAGA-EXP-OWNER-194243-001": ("89", "69", "W"),
            "GONZAGA-EXP-OWNER-194243-004": ("101", "55", "W"),
        },
    },
}


def _accepted_frozen_competitive_warnings(
    *, kind, authority, freeze_bytes, freeze, plan, warnings,
) -> bool:
    """Accept only the complete registered, immutable inclusion-warning set."""
    receipt = FROZEN_COMPETITIVE_WARNING_RECEIPTS.get(sha256_bytes(freeze_bytes))
    if not receipt:
        return False
    package = freeze.get("package_member_sha256") or {}
    guard = freeze.get("source_game_semantic_guard") or {}
    rows = (guard.get("snapshot") or {}).get("rows") or {}
    games = receipt["games"]
    expected = {f"{sid}: exhibition-like wording requires manual confirmation"
                for sid in games}
    return (
        kind == "REMOTE_IMPLEMENTATION_STAGE2_CENSUS_CHECKPOINT"
        and authority.get("stage2_status") == "CAPABILITY_CENSUS_READY"
        and (authority.get("preflight") or {}).get("blocker_count") == 0
        and authority.get("school_key") == freeze.get("school_key") == receipt["school_key"]
        and freeze.get("status") == "INTEGRATION_FROZEN"
        and freeze.get("research_freeze_zip_sha256") == receipt["research_freeze_zip_sha256"]
        and authority.get("integration_freeze_sha256") == sha256_bytes(freeze_bytes)
        and authority.get("semantic_snapshot_sha256") == guard.get("snapshot_sha256")
            == receipt["semantic_snapshot_sha256"]
        and all(package.get(k) == receipt[k] for k in ("source-games.csv", "source-notes.md"))
        and not plan.get("blockers") and not (plan.get("package") or {}).get("errors")
        and all(isinstance(w, str) for w in warnings)
        and len(warnings) == len(expected) and set(warnings) == expected
        and all(rows.get(sid, {}).get("curated_game_type") == "REGULAR_SEASON"
                and tuple(rows.get(sid, {}).get(k) for k in
                          ("team_score", "opponent_score", "played_result")) == scores
                for sid, scores in games.items())
    )


def _accepted_expansion_legacy_warnings(
    *,
    kind: str,
    authority: dict[str, Any],
    authority_path: str,
    warning_count: int,
    freeze_bytes: bytes,
    control_commit: str,
    source_repo: Path,
) -> list[str]:
    """Authenticate the narrow expansion-only legacy warning compatibility."""

    if warning_count == 0:
        return []
    if warning_count < 0:
        raise Stop("STAGE2_PROPOSAL_AUTHORITY_WARNINGS_PRESENT")

    try:
        freeze = json.loads(freeze_bytes)
    except (TypeError, ValueError) as exc:
        raise Stop("STAGE2_PROPOSAL_FREEZE_JSON_INVALID") from exc
    if freeze.get("kind") != EXPANSION_FREEZE_KIND:
        raise Stop("STAGE2_PROPOSAL_AUTHORITY_WARNINGS_PRESENT")

    if kind == "REMOTE_IMPLEMENTATION_STAGE2_CENSUS_CHECKPOINT":
        expected_plan_sha = (authority.get("artifact_sha256") or {}).get("plan.json")
    elif kind == "REMOTE_IMPLEMENTATION_STAGE2_OPPONENT_DISPLAY_SUCCESSOR":
        expected_plan_sha = (
            (authority.get("post_repair_stage2") or {}).get("artifact_sha256") or {}
        ).get("plan.json")
    else:
        raise Stop("STAGE2_PROPOSAL_AUTHORITY_WARNINGS_PRESENT")

    plan_path = (Path(authority_path).parent / "plan.json").as_posix()
    plan_bytes = git_show_bytes(control_commit, plan_path, cwd=source_repo)
    if not expected_plan_sha or sha256_bytes(plan_bytes) != expected_plan_sha:
        raise Stop("STAGE2_PROPOSAL_AUTHORITY_PLAN_HASH_MISMATCH")
    try:
        plan = json.loads(plan_bytes)
    except (TypeError, ValueError) as exc:
        raise Stop("STAGE2_PROPOSAL_AUTHORITY_PLAN_JSON_INVALID") from exc

    warnings = list(plan.get("warnings") or [])
    package_warnings = list((plan.get("package") or {}).get("warnings") or [])
    if len(warnings) != warning_count or package_warnings != warnings:
        raise Stop("STAGE2_PROPOSAL_AUTHORITY_WARNING_SET_MISMATCH")
    if all(isinstance(warning, str) and any(
        pattern.fullmatch(warning) for pattern in EXPANSION_LEGACY_WARNING_RES
    ) for warning in warnings):
        return warnings
    if _accepted_frozen_competitive_warnings(
        kind=kind, authority=authority, freeze_bytes=freeze_bytes,
        freeze=freeze, plan=plan, warnings=warnings,
    ):
        return warnings
    raise Stop("STAGE2_PROPOSAL_AUTHORITY_WARNINGS_PRESENT")


def _expected_venue_reconciliation_sha256(freeze: dict[str, Any]) -> str | None:
    """Respect immutable Phase 0 venue-sidecar binding in both freeze schemas.

    Ordinary Integration Freeze schema 2 embeds the exact sidecar digest as
    venue_reconciliation.spec_sha256; expansion freezes may use the legacy
    top-level venue_reconciliation_sha256. Never manufacture a missing digest.
    """
    reconciliation = freeze.get("venue_reconciliation")
    top_level = str(freeze.get("venue_reconciliation_sha256") or "")
    if reconciliation is None:
        if top_level:
            raise Stop("STAGE2_PROPOSAL_UNEXPECTED_VENUE_RECONCILIATION_HASH")
        return None
    if not isinstance(reconciliation, dict):
        raise Stop("STAGE2_PROPOSAL_VENUE_RECONCILIATION_INVALID")
    embedded = str(reconciliation.get("spec_sha256") or "")
    if top_level and embedded and top_level != embedded:
        raise Stop("STAGE2_PROPOSAL_VENUE_RECONCILIATION_HASH_CONFLICT")
    expected = top_level or embedded
    if len(expected) != 64 or any(c not in "0123456789abcdef" for c in expected):
        raise Stop("STAGE2_PROPOSAL_VENUE_RECONCILIATION_HASH_INVALID")
    return expected


def _phase0_venue_reconciliation_bytes(
    *,
    control_commit: str,
    stage2_authority: dict[str, Any],
    request: dict[str, Any],
    freeze_bytes: bytes,
    source_repo: Path,
) -> bytes | None:
    """Recover the original exact Phase-0 venue authority through durable ancestry."""
    try:
        freeze = json.loads(freeze_bytes)
    except (TypeError, ValueError) as exc:
        raise Stop("STAGE2_PROPOSAL_FREEZE_JSON_INVALID") from exc
    expected = _expected_venue_reconciliation_sha256(freeze)
    if expected is None:
        return None
    is_expansion = freeze.get("kind") == EXPANSION_FREEZE_KIND

    authority_kind = stage2_authority.get("kind")
    if authority_kind == "REMOTE_IMPLEMENTATION_STAGE2_CENSUS_CHECKPOINT":
        census = stage2_authority
    elif authority_kind == "REMOTE_IMPLEMENTATION_STAGE2_OPPONENT_DISPLAY_SUCCESSOR":
        census_path = str(stage2_authority.get("stage2_census_checkpoint_path") or "")
        census_sha = str(stage2_authority.get("stage2_census_checkpoint_sha256") or "")
        if not census_path or not census_sha:
            raise Stop("STAGE2_PROPOSAL_DISPLAY_CENSUS_REFERENCE_MISSING")
        census_bytes = git_show_bytes(control_commit, census_path, cwd=source_repo)
        if sha256_bytes(census_bytes) != census_sha:
            raise Stop("STAGE2_PROPOSAL_DISPLAY_CENSUS_HASH_MISMATCH")
        census = json.loads(census_bytes)
        if (
            census.get("kind") != "REMOTE_IMPLEMENTATION_STAGE2_CENSUS_CHECKPOINT"
            or census.get("school_key") != request["school_key"]
            or census.get("target_branch") != request["target_branch"]
            or census.get("integration_freeze_sha256")
            != request["integration_freeze_sha256"]
        ):
            raise Stop("STAGE2_PROPOSAL_DISPLAY_CENSUS_AUTHORITY_MISMATCH")
    else:
        raise Stop("STAGE2_PROPOSAL_PHASE0_VENUE_AUTHORITY_UNAVAILABLE")

    phase0_path = str(census.get("phase0_successor_path") or "")
    phase0_sha = str(census.get("phase0_successor_sha256") or "")
    if not phase0_path or not phase0_sha:
        raise Stop("STAGE2_PROPOSAL_PHASE0_VENUE_SUCCESSOR_REFERENCE_MISSING")
    phase0_bytes = git_show_bytes(control_commit, phase0_path, cwd=source_repo)
    if sha256_bytes(phase0_bytes) != phase0_sha:
        raise Stop("STAGE2_PROPOSAL_PHASE0_VENUE_SUCCESSOR_HASH_MISMATCH")
    phase0 = json.loads(phase0_bytes)
    phase0_operation = phase0.get("operation")
    if (
        phase0.get("kind") != "REMOTE_IMPLEMENTATION_SUCCESSOR"
        or (
            phase0_operation != "EXPANSION_PHASE0"
            if is_expansion
            else phase0_operation not in (None, "PHASE0")
        )
        or phase0.get("school_key") != request["school_key"]
        or phase0.get("target_branch") != request["target_branch"]
        or phase0.get("integration_freeze_sha256")
        != request["integration_freeze_sha256"]
    ):
        raise Stop("STAGE2_PROPOSAL_PHASE0_VENUE_SUCCESSOR_MISMATCH")

    writeahead_path = str(phase0.get("writeahead_manifest_path") or "")
    writeahead_sha = str(phase0.get("writeahead_manifest_sha256") or "")
    if not writeahead_path or not writeahead_sha:
        raise Stop("STAGE2_PROPOSAL_PHASE0_VENUE_WRITEAHEAD_REFERENCE_MISSING")
    writeahead_bytes = git_show_bytes(
        control_commit, writeahead_path, cwd=source_repo
    )
    if sha256_bytes(writeahead_bytes) != writeahead_sha:
        raise Stop("STAGE2_PROPOSAL_PHASE0_VENUE_WRITEAHEAD_HASH_MISMATCH")
    writeahead = json.loads(writeahead_bytes)
    writeahead_operation = writeahead.get("operation")
    if (
        writeahead.get("kind") != "REMOTE_IMPLEMENTATION_WRITEAHEAD"
        or (
            writeahead_operation != "EXPANSION_PHASE0"
            if is_expansion
            else writeahead_operation not in (None, "PHASE0")
        )
        or writeahead.get("school_key") != request["school_key"]
        or writeahead.get("target_branch") != request["target_branch"]
        or writeahead.get("integration_freeze_sha256")
        != request["integration_freeze_sha256"]
        or phase0.get("request_id") != writeahead.get("request_id")
    ):
        raise Stop("STAGE2_PROPOSAL_PHASE0_VENUE_WRITEAHEAD_MISMATCH")
    if (writeahead.get("sidecars") or {}).get("venue-reconciliation.json") != expected:
        raise Stop("STAGE2_PROPOSAL_PHASE0_VENUE_SIDECAR_BINDING_MISMATCH")
    sidecar_path = (
        Path(writeahead_path).parent / "venue-reconciliation.json"
    ).as_posix()
    sidecar_bytes = git_show_bytes(control_commit, sidecar_path, cwd=source_repo)
    if sha256_bytes(sidecar_bytes) != expected:
        raise Stop("STAGE2_PROPOSAL_PHASE0_VENUE_SIDECAR_HASH_MISMATCH")
    return sidecar_bytes


def _freeze_from_correction_census(
    control_commit: str,
    authority: dict[str, Any],
    request: dict[str, Any],
    *,
    source_repo: Path,
) -> bytes:
    path = str(authority.get("correction_integration_freeze_path") or "")
    expected = str(authority.get("correction_integration_freeze_sha256") or "")
    if not path or not expected:
        raise Stop("STAGE2_PROPOSAL_CORRECTION_FREEZE_REFERENCE_MISSING")
    data = git_show_bytes(control_commit, path, cwd=source_repo)
    if sha256_bytes(data) != expected:
        raise Stop("STAGE2_PROPOSAL_CORRECTION_FREEZE_HASH_MISMATCH")
    if expected != request["integration_freeze_sha256"]:
        raise Stop("STAGE2_PROPOSAL_CORRECTION_FREEZE_BINDING_MISMATCH")
    try:
        freeze = json.loads(data)
    except (TypeError, ValueError) as exc:
        raise Stop("STAGE2_PROPOSAL_CORRECTION_FREEZE_JSON_INVALID") from exc
    if freeze.get("workflow_kind") != "POST_PUBLICATION_CORRECTION":
        raise Stop("STAGE2_PROPOSAL_CORRECTION_WORKFLOW_KIND_MISMATCH")
    if freeze.get("status") != "INTEGRATION_FROZEN":
        raise Stop("STAGE2_PROPOSAL_CORRECTION_FREEZE_STATUS_MISMATCH")
    if freeze.get("school_key") != request["school_key"]:
        raise Stop("STAGE2_PROPOSAL_CORRECTION_FREEZE_SCHOOL_MISMATCH")
    semantic = (freeze.get("source_game_semantic_guard") or {}).get("snapshot_sha256")
    if semantic != request["semantic_snapshot_sha256"]:
        raise Stop("STAGE2_PROPOSAL_CORRECTION_FREEZE_SEMANTIC_MISMATCH")
    return data


def verify_stage2_proposal_authority(
    request: dict[str, Any],
    control_commit: str,
    *,
    source_repo: Path = ROOT,
) -> dict[str, Any]:
    """Authenticate the exact blocker-free Stage-2 authority bound by the request."""

    authority, authority_bytes = _bound_json(
        control_commit,
        request["stage2_authority"],
        source_repo=source_repo,
        mismatch_code="STAGE2_PROPOSAL_AUTHORITY_HASH_MISMATCH",
    )
    kind = authority.get("kind")
    correction_freeze_bytes = None
    if kind == "REMOTE_IMPLEMENTATION_STAGE2_CENSUS_CHECKPOINT":
        stage2_status = authority.get("stage2_status")
        blocker_count = int((authority.get("preflight") or {}).get("blocker_count", -1))
        warning_count = int((authority.get("preflight") or {}).get("warning_count", -1))
        decision_sha = authority.get("decision_universe_sha256")
        target_sha = authority.get("target_sha")
        target_tree_sha = authority.get("target_tree_sha")
        integration_freeze_sha = authority.get("integration_freeze_sha256")
        semantic_sha = authority.get("semantic_snapshot_sha256")
        authority_challenge = {
            "path": authority.get("historical_game_type_challenge_path"),
            "sha256": authority.get("historical_game_type_challenge_sha256"),
        }
        if not any(authority_challenge.values()):
            authority_challenge = None
        writeahead_path = ""
        writeahead_sha = ""
        if authority.get("target_authority_kind") == "POST_PUBLICATION_CORRECTION":
            correction_freeze_bytes = _freeze_from_correction_census(
                control_commit,
                authority,
                request,
                source_repo=source_repo,
            )
        else:
            correction_freeze_bytes = None
            phase0_path = str(authority.get("phase0_successor_path") or "")
            phase0_sha = str(authority.get("phase0_successor_sha256") or "")
            if not phase0_path or not phase0_sha:
                raise Stop("STAGE2_PROPOSAL_PHASE0_REFERENCE_MISSING")
            phase0_bytes = git_show_bytes(control_commit, phase0_path, cwd=source_repo)
            if sha256_bytes(phase0_bytes) != phase0_sha:
                raise Stop("STAGE2_PROPOSAL_PHASE0_HASH_MISMATCH")
            phase0 = json.loads(phase0_bytes)
            writeahead_path = str(phase0.get("writeahead_manifest_path") or "")
            writeahead_sha = str(phase0.get("writeahead_manifest_sha256") or "")
    elif kind == "REMOTE_IMPLEMENTATION_STAGE2_OPPONENT_DISPLAY_SUCCESSOR":
        stage2 = authority.get("post_repair_stage2") or {}
        stage2_status = stage2.get("stage2_status")
        blocker_count = int(stage2.get("blocker_count", -1))
        warning_count = int(stage2.get("warning_count", -1))
        decision_sha = stage2.get("decision_universe_sha256")
        target_sha = authority.get("actual_published_target_sha")
        target_tree_sha = authority.get("prepared_tree_sha")
        integration_freeze_sha = authority.get("integration_freeze_sha256")
        semantic_sha = authority.get("semantic_snapshot_sha256")
        authority_challenge = None
        writeahead_path = str(authority.get("writeahead_manifest_path") or "")
        writeahead_sha = str(authority.get("writeahead_manifest_sha256") or "")
    else:
        raise Stop("STAGE2_PROPOSAL_AUTHORITY_KIND_UNSUPPORTED")

    if authority.get("school_key") != request["school_key"]:
        raise Stop("STAGE2_PROPOSAL_AUTHORITY_SCHOOL_MISMATCH")
    if authority.get("target_branch") != request["target_branch"]:
        raise Stop("STAGE2_PROPOSAL_AUTHORITY_BRANCH_MISMATCH")
    if target_sha != request["target_sha"]:
        raise Stop("STAGE2_PROPOSAL_AUTHORITY_TARGET_MISMATCH")
    if stage2_status != "CAPABILITY_CENSUS_READY":
        raise Stop("STAGE2_PROPOSAL_AUTHORITY_NOT_READY")
    if blocker_count != 0:
        raise Stop("STAGE2_PROPOSAL_AUTHORITY_BLOCKERS_PRESENT")
    if decision_sha != request["decision_universe_sha256"]:
        raise Stop("STAGE2_PROPOSAL_AUTHORITY_DECISION_UNIVERSE_MISMATCH")
    if integration_freeze_sha != request["integration_freeze_sha256"]:
        raise Stop("STAGE2_PROPOSAL_AUTHORITY_FREEZE_MISMATCH")
    if semantic_sha != request["semantic_snapshot_sha256"]:
        raise Stop("STAGE2_PROPOSAL_AUTHORITY_SEMANTIC_MISMATCH")
    request_challenge = request.get("historical_game_type_challenge")
    if request_challenge != authority_challenge:
        raise Stop("STAGE2_PROPOSAL_HISTORICAL_CHALLENGE_AUTHORITY_MISMATCH")
    if kind == "REMOTE_IMPLEMENTATION_STAGE2_CENSUS_CHECKPOINT" and (
        authority.get("target_authority_kind") == "POST_PUBLICATION_CORRECTION"
    ):
        freeze_bytes = correction_freeze_bytes
        writeahead = {}
    else:
        if not writeahead_path or not writeahead_sha:
            raise Stop("STAGE2_PROPOSAL_WRITEAHEAD_REFERENCE_MISSING")
        freeze_bytes, writeahead = _freeze_from_writeahead(
            control_commit=control_commit,
            writeahead_path=writeahead_path,
            writeahead_sha256=writeahead_sha,
            request=request,
            source_repo=source_repo,
        )
    accept_warnings = (
        _accepted_correction_locality_warnings
        if correction_freeze_bytes is not None
        else _accepted_expansion_legacy_warnings
    )
    accepted_legacy_warnings = accept_warnings(
        kind=kind,
        authority=authority,
        authority_path=request["stage2_authority"]["path"],
        warning_count=warning_count,
        freeze_bytes=freeze_bytes,
        control_commit=control_commit,
        source_repo=source_repo,
    )
    venue_reconciliation_bytes = (
        None
        if correction_freeze_bytes is not None
        else _phase0_venue_reconciliation_bytes(
            control_commit=control_commit,
            stage2_authority=authority,
            request=request,
            freeze_bytes=freeze_bytes,
            source_repo=source_repo,
        )
    )
    return {
        "authority": authority,
        "authority_bytes": authority_bytes,
        "authority_kind": kind,
        "target_tree_sha": target_tree_sha,
        "freeze_bytes": freeze_bytes,
        "phase0_preview_bytes": authenticated_chronology_preview_bytes(
            control_commit, writeahead_path, writeahead, freeze_bytes, source_repo=source_repo),
        "writeahead": writeahead,
        "venue_reconciliation_bytes": venue_reconciliation_bytes,
        "historical_game_type_challenge": authority_challenge,
        "accepted_legacy_warnings": accepted_legacy_warnings,
    }


def normalize_proposal_artifact_bytes(
    name: str,
    data: bytes,
    repo: Path,
    map_path: Path,
) -> bytes:
    result = normalize_artifact_bytes(name, data, repo)
    for value in {str(map_path), str(map_path.resolve())}:
        if value:
            result = result.replace(value.encode("utf-8"), b"<MAP>")
    if name == STAGE2_STATUS:
        doc = json.loads(result)
        recommendation = doc.get("recommendation_map")
        if isinstance(recommendation, dict) and recommendation.get("path"):
            recommendation["path"] = "<MAP>"
        result = (
            json.dumps(doc, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
        ).encode("utf-8")
    return result


def proposal_artifact_hashes(
    repo: Path,
    school_key: str,
    map_path: Path,
) -> tuple[dict[str, str], dict[str, str]]:
    directory = repo / ".onboarding" / school_key
    raw: dict[str, str] = {}
    normalized: dict[str, str] = {}
    for name in PROPOSAL_ARTIFACT_NAMES:
        path = directory / name
        if not path.is_file():
            continue
        data = path.read_bytes()
        raw[name] = sha256_bytes(data)
        normalized[name] = sha256_bytes(
            normalize_proposal_artifact_bytes(name, data, repo, map_path)
        )
    return raw, normalized


def run_stage2_proposal_tool(
    repo: Path,
    school_key: str,
    freeze_bytes: bytes,
    map_path: Path,
    expected_decision_universe_sha256: str,
    diag: Path,
    *,
    tool_repo: Path | None = None,
    historical_game_type_challenge_path: Path | None = None,
    venue_reconciliation_bytes: bytes | None = None,
    phase0_preview_bytes: bytes | None = None,
) -> dict[str, Any]:
    """Run the unchanged permanent Stage-2 coordinator with one exact map payload."""

    restore_integration_freeze(repo, school_key, freeze_bytes, phase0_preview_bytes=phase0_preview_bytes)
    if venue_reconciliation_bytes is not None:
        try:
            freeze = json.loads(freeze_bytes)
        except (TypeError, ValueError) as exc:
            raise Stop("STAGE2_PROPOSAL_VENUE_RECONCILIATION_FREEZE_INVALID") from exc
        reconciliation_sha = _expected_venue_reconciliation_sha256(freeze)
        if reconciliation_sha is None:
            raise Stop("STAGE2_PROPOSAL_UNEXPECTED_VENUE_RECONCILIATION_BYTES")
        if sha256_bytes(venue_reconciliation_bytes) != reconciliation_sha:
            raise Stop("STAGE2_PROPOSAL_VENUE_RECONCILIATION_BYTES_MISMATCH")
        sidecar = repo / ".onboarding" / school_key / "venue-reconciliation.json"
        sidecar.parent.mkdir(parents=True, exist_ok=True)
        sidecar.write_bytes(venue_reconciliation_bytes)
    before = tracked_worktree_state(repo)
    if before["status"]:
        raise Stop("STAGE2_PROPOSAL_TRACKED_STATE_DIRTY_BEFORE_RUN")

    runtime_repo = (tool_repo or RUNTIME_ROOT).resolve()
    tool_path = runtime_repo / "tools/implementation_stage2.py"
    if not tool_path.is_file():
        raise Stop("STAGE2_PROPOSAL_RUNTIME_TOOL_MISSING:%s" % tool_path)
    runtime_tool_sha256 = sha256_file(tool_path)
    runtime_tool_manifest_sha256 = runtime_tool_sha256_manifest(
        runtime_repo,
        extra_paths=("tools/implementation_stage2.py",),
    )
    cmd = [
        sys.executable,
        str(tool_path),
        school_key,
        "--repo",
        str(repo),
        "--map",
        str(map_path),
    ]
    if historical_game_type_challenge_path is not None:
        cmd.extend([
            "--historical-game-type-challenge",
            str(historical_game_type_challenge_path),
        ])
    validator_path = runtime_repo / "tools/validate_data.py"
    if not validator_path.is_file():
        raise Stop("STAGE2_PROPOSAL_RUNTIME_VALIDATOR_MISSING:%s" % validator_path)
    previous_validator_override = os.environ.get("CBB_VALIDATE_DATA_TOOL_OVERRIDE")
    os.environ["CBB_VALIDATE_DATA_TOOL_OVERRIDE"] = str(validator_path)
    try:
        cp = run(cmd, cwd=runtime_repo, check=False)
    finally:
        if previous_validator_override is None:
            os.environ.pop("CBB_VALIDATE_DATA_TOOL_OVERRIDE", None)
        else:
            os.environ["CBB_VALIDATE_DATA_TOOL_OVERRIDE"] = previous_validator_override
    diag.mkdir(parents=True, exist_ok=True)
    (diag / "stage2-proposal-rehearsal.log").write_text(cp.stdout, encoding="utf-8")

    after = tracked_worktree_state(repo)
    if (
        before["head_sha"] != after["head_sha"]
        or before["tree_sha"] != after["tree_sha"]
        or after["status"]
    ):
        raise Stop(
            "TRACKED_STAGE2_MUTATION_DETECTED before_head=%s after_head=%s "
            "before_tree=%s after_tree=%s status=%r"
            % (
                before["head_sha"],
                after["head_sha"],
                before["tree_sha"],
                after["tree_sha"],
                after["status"],
            )
        )

    status_path = repo / ".onboarding" / school_key / STAGE2_STATUS
    if not status_path.is_file():
        raise Stop("PERMANENT_STAGE2_PROPOSAL_STATUS_ARTIFACT_MISSING")
    status = json.loads(status_path.read_text(encoding="utf-8"))
    stage2_status = str(status.get("status") or "")
    if stage2_status not in PROPOSAL_ALLOWED_STATUSES:
        raise Stop("PERMANENT_STAGE2_PROPOSAL_STATUS_UNSUPPORTED:%s" % stage2_status)
    if stage2_status == "OWNER_GATE_1_READY" and cp.returncode != 0:
        raise Stop("PERMANENT_STAGE2_PROPOSAL_READY_EXIT_CODE_MISMATCH")
    if stage2_status == "BLOCKED" and cp.returncode == 0:
        raise Stop("PERMANENT_STAGE2_PROPOSAL_BLOCKED_EXIT_CODE_MISMATCH")

    preflight = status.get("preflight") or {}
    runtime_decision_universe_sha256 = str(
        preflight.get("decision_universe_sha256") or ""
    )
    plan_path = repo / ".onboarding" / school_key / "plan.json"
    if not plan_path.is_file():
        raise Stop("PERMANENT_STAGE2_PROPOSAL_PLAN_MISSING")
    plan = json.loads(plan_path.read_text(encoding="utf-8"))
    decision_universe_compatibility = accomplishment_action_compatibility(
        plan,
        expected_decision_universe_sha256,
        runtime_decision_universe_sha256,
    )

    raw_hashes, normalized_hashes = proposal_artifact_hashes(
        repo, school_key, map_path
    )
    for name in (STAGE2_STATUS, "plan.json", "review.csv", "review.md"):
        if name not in raw_hashes:
            raise Stop("PERMANENT_STAGE2_PROPOSAL_ARTIFACT_MISSING:%s" % name)
    capability = status.get("capability_census") or {}
    if capability.get("path") and STAGE2_CENSUS not in raw_hashes:
        raise Stop("PERMANENT_STAGE2_PROPOSAL_CAPABILITY_CENSUS_MISSING")
    if stage2_status == "OWNER_GATE_1_READY":
        recommendation = status.get("recommendation_map") or {}
        if recommendation.get("sha256") != sha256_file(map_path):
            raise Stop("PERMANENT_STAGE2_PROPOSAL_MAP_HASH_MISMATCH")
        if not status.get("proposal_rehearsal"):
            raise Stop("PERMANENT_STAGE2_PROPOSAL_SUMMARY_MISSING")

    census_doc = None
    census_path = repo / ".onboarding" / school_key / STAGE2_CENSUS
    if census_path.is_file():
        census_doc = json.loads(census_path.read_text(encoding="utf-8"))
    site_doc = None
    site_path = repo / ".onboarding" / school_key / SITE_DIAGNOSTIC
    if site_path.is_file():
        site_doc = json.loads(site_path.read_text(encoding="utf-8"))

    return {
        "command": (
            [
                "python",
                "tools/implementation_stage2.py",
                school_key,
                "--map",
                "<MAP>",
            ]
            + (
                ["--historical-game-type-challenge", "<HISTORICAL_CHALLENGE>"]
                if historical_game_type_challenge_path is not None
                else []
            )
        ),
        "exit_code": cp.returncode,
        "stage2_status": stage2_status,
        "status": status,
        "capability_census": census_doc,
        "site_diagnostic": site_doc,
        "artifact_sha256": raw_hashes,
        "artifact_normalized_sha256": normalized_hashes,
        "runtime_tool_sha256": runtime_tool_sha256,
        "runtime_tool_manifest_sha256": runtime_tool_manifest_sha256,
        "decision_universe_compatibility": decision_universe_compatibility,
        "tracked_mutation_proof": {
            "before_head_sha": before["head_sha"],
            "after_head_sha": after["head_sha"],
            "before_tree_sha": before["tree_sha"],
            "after_tree_sha": after["tree_sha"],
            "before_status": before["status"],
            "after_status": after["status"],
            "tracked_stage2_mutation": "NONE",
        },
    }
