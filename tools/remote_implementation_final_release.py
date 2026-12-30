#!/usr/bin/env python3
"""Bind post-Gate-2 connector merge to one exact Production-proof request."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from remote_implementation_control import (
    request_used, sha256_bytes, validate_control_state, verify_request_predecessor,
)
from remote_implementation_io import Stop, git, git_show_bytes

FINAL_RELEASE_CONTINUATION_KIND = "RELEASE_GATE2_TO_PRODUCTION_V1"
MERGE_PACKET_KIND = "REMOTE_IMPLEMENTATION_GATE2_MERGE_PACKET"


def _require(condition: bool, code: str) -> None:
    if not condition:
        raise Stop(code)


def recovery_state_checkpoint(previous: str, *, repo: Path) -> str:
    """Allow only unaccepted inbox-only pushes after the recovery checkpoint.

    The current request still binds the immediate control predecessor. Walk
    back through single-parent inbox changes only, never past a state change.
    """
    state_path = ".remote-implementation/control-state.json"
    while True:
        parents = git("rev-list", "--parents", "-n", "1", previous,
                      cwd=repo).stdout.split()
        _require(len(parents) == 2 and parents[0] == previous,
                 "FINAL_RELEASE_RECOVERY_CONTROL_HISTORY_INVALID")
        parent = parents[1]
        paths = git("diff", "--name-only", "--no-renames", parent, previous,
                    cwd=repo).stdout.splitlines()
        if state_path in paths:
            return previous
        _require(paths == [".remote-implementation/request.json"],
                 "FINAL_RELEASE_RECOVERY_INTERVENING_CONTROL_MUTATION")
        _require(git_show_bytes(previous, state_path, cwd=repo)
                 == git_show_bytes(parent, state_path, cwd=repo),
                 "FINAL_RELEASE_RECOVERY_INTERVENING_STATE_CHANGE")
        previous = parent


def verify_recovered_production_request(
    request: dict[str, Any], control_head: str, production_id: str, *, repo: Path,
) -> None:
    """Trace replacement IDs to exact abandoned read-only Production attempts."""
    current = request
    seen = set()
    while current["request_id"] != production_id:
        retry_id = current["request_id"]
        _require(retry_id not in seen, "FINAL_RELEASE_RECOVERY_CYCLE")
        seen.add(retry_id)
        ref = current.get("production_recovery")
        _require(isinstance(ref, dict), "FINAL_RELEASE_PRODUCTION_REQUEST_ID_MISMATCH")
        previous = current["previous_control_state_commit"]
        _require(git("merge-base", "--is-ancestor", previous, control_head,
                     cwd=repo, check=False).returncode == 0,
                 "FINAL_RELEASE_RECOVERY_NOT_ANCESTOR")
        raw = git_show_bytes(previous, ".remote-implementation/control-state.json", cwd=repo)
        _require(sha256_bytes(raw) == current["previous_control_state_sha256"],
                 "FINAL_RELEASE_RECOVERY_STATE_HASH_MISMATCH")
        state = json.loads(raw)
        validate_control_state(state)
        last = state.get("last_operation") or {}
        recovered = ref.get("recovered_request_id")
        recovery_id = ref.get("recovery_request_id")
        _require(
            state["lifecycle_state"] == "IDLE"
            and state["transaction_state"] == "ABANDONED_NOT_ATTEMPTED"
            and last.get("operation") == "RECOVER"
            and last.get("recovered_request_id") == recovered
            and recovered in state["accepted_request_ids"]
            and recovered in state["abandoned_request_ids"]
            and recovery_id in state["consumed_request_ids"]
            and not request_used(state, retry_id),
            "FINAL_RELEASE_RECOVERY_NOT_EXPLICIT_ABANDONMENT",
        )
        recovery = last["recovery_manifest"]
        _require(
            recovery == {
                "schema_version": 1,
                "kind": "REMOTE_IMPLEMENTATION_RECOVERY",
                "request_id": recovery_id,
                "recovered_request_id": recovered,
                "lock_commit": None,
                "protected_main_sha": recovery.get("protected_main_sha"),
                "target_branch": None,
                "actual_target_sha": None,
                "mutation_classification": "NOT_ATTEMPTED",
            },
            "FINAL_RELEASE_RECOVERY_NOT_READ_ONLY",
        )
        path = (f".remote-implementation/recoveries/{current['school_key']}/"
                f"{recovery_id}/recovery-manifest.json")
        _require(json.loads(git_show_bytes(previous, path, cwd=repo)) == recovery,
                 "FINAL_RELEASE_RECOVERY_MANIFEST_MISMATCH")
        recovery_commit = recovery_state_checkpoint(previous, repo=repo)
        recovery_request = json.loads(git_show_bytes(
            recovery_commit, ".remote-implementation/request.json", cwd=repo))
        active_commit = recovery_request["previous_control_state_commit"]
        _require(
            recovery_request["operation"] == "RECOVER"
            and recovery_request["request_id"] == recovery_id
            and recovery_request["school_key"] == current["school_key"]
            and recovery_request["expected_protected_main_sha"] == recovery["protected_main_sha"]
            and git("rev-parse", recovery_commit + "^1^1", cwd=repo).stdout.strip() == active_commit,
            "FINAL_RELEASE_RECOVERY_ENVELOPE_MISMATCH",
        )
        active_raw = git_show_bytes(
            active_commit, ".remote-implementation/control-state.json", cwd=repo)
        active = json.loads(active_raw)
        verify_request_predecessor(
            active, active_raw, active_commit, recovery_request,
            recovery["protected_main_sha"], allow_active_recovery=True,
        )
        _require(
            active.get("active_operation") == "RELEASE_PRODUCTION_PROOF"
            and active.get("active_school_key") == current["school_key"]
            and active.get("active_target_branch") == current["target_branch"]
            and active.get("active_expected_main_sha") == recovery["protected_main_sha"]
            and active.get("active_writeahead_path") is None,
            "FINAL_RELEASE_RECOVERY_WRONG_ACTIVE_OPERATION",
        )
        original_raw = git_show_bytes(
            active_commit, f".remote-implementation/requests/{recovered}/request.json", cwd=repo)
        _require(sha256_bytes(original_raw) == active["active_request_sha256"],
                 "FINAL_RELEASE_RECOVERY_ORIGINAL_HASH_MISMATCH")
        original = json.loads(original_raw)
        _require(original.get("request_id") == recovered
                 and original.get("expected_protected_main_sha") == recovery["protected_main_sha"],
                 "FINAL_RELEASE_RECOVERY_ORIGINAL_IDENTITY_MISMATCH")
        for field in ("operation", "school_key", "target_branch", "target_sha", "pr_number",
                      "merge_sha", "owner_gate_2_checkpoint", "owner_gate_2_verification",
                      "authority"):
            _require(original.get(field) == current.get(field),
                     "FINAL_RELEASE_RECOVERY_AUTHORITY_MISMATCH:" + field)
        _require(original["operation"] == "RELEASE_PRODUCTION_PROOF",
                 "FINAL_RELEASE_RECOVERY_WRONG_OPERATION")
        current = original
        control_head = active_commit
    _require(current.get("production_recovery") is None,
             "FINAL_RELEASE_RECOVERY_ORIGINAL_PACKET_ID")


def verify_final_release_packet_binding(
    request: dict[str, Any],
    control_head: str,
    *,
    repo: Path,
) -> dict[str, Any] | None:
    """Authenticate the optional fresh-verified Gate-2 merge handoff."""

    checkpoint_ref = request["owner_gate_2_checkpoint"]
    checkpoint_path = checkpoint_ref["path"]
    checkpoint_bytes = git_show_bytes(control_head, checkpoint_path, cwd=repo)
    _require(
        sha256_bytes(checkpoint_bytes) == checkpoint_ref["sha256"],
        "FINAL_RELEASE_GATE2_CHECKPOINT_HASH_MISMATCH",
    )
    checkpoint = json.loads(checkpoint_bytes)
    production_id = checkpoint.get("production_request_id")
    if production_id is None:
        _require(request.get("production_recovery") is None,
                 "FINAL_RELEASE_RECOVERY_REQUIRES_PACKET")
        return None

    retry = request.get("request_id") != production_id
    if retry:
        verify_recovered_production_request(request, control_head, production_id, repo=repo)
    else:
        _require(request.get("production_recovery") is None,
                 "FINAL_RELEASE_RECOVERY_ORIGINAL_PACKET_ID")

    gate2_id = checkpoint["request_id"]
    verification_ref = request["owner_gate_2_verification"]
    expected_verification_path = (
        f".remote-implementation/verifications/{request['school_key']}/"
        f"{gate2_id}/gate2-approval-verification.json"
    )
    _require(
        verification_ref["path"] == expected_verification_path,
        "FINAL_RELEASE_GATE2_VERIFICATION_PATH_MISMATCH",
    )
    verification_bytes = git_show_bytes(
        control_head,
        verification_ref["path"],
        cwd=repo,
    )
    _require(
        sha256_bytes(verification_bytes) == verification_ref["sha256"],
        "FINAL_RELEASE_GATE2_VERIFICATION_HASH_MISMATCH",
    )
    verification = json.loads(verification_bytes)
    _require(
        verification.get("production_request_id") == production_id,
        "FINAL_RELEASE_VERIFICATION_PRODUCTION_ID_MISMATCH",
    )
    _require(
        verification.get("gate2_merge_packet_sha256")
        == checkpoint.get("gate2_merge_packet_sha256")
        and bool(checkpoint.get("gate2_merge_packet_sha256")),
        "FINAL_RELEASE_MERGE_PACKET_VERIFICATION_HASH_MISMATCH",
    )

    gate2_request_path = (
        Path(checkpoint_path).parent / "request.json"
    ).as_posix()
    gate2_request_bytes = git_show_bytes(
        control_head,
        gate2_request_path,
        cwd=repo,
    )
    _require(
        sha256_bytes(gate2_request_bytes) == checkpoint["request_sha256"],
        "FINAL_RELEASE_GATE2_REQUEST_HASH_MISMATCH",
    )
    gate2_request = json.loads(gate2_request_bytes)
    continuation = gate2_request.get("final_release_continuation")
    _require(
        isinstance(continuation, dict)
        and continuation.get("kind") == FINAL_RELEASE_CONTINUATION_KIND
        and continuation.get("production_request_id") == production_id,
        "FINAL_RELEASE_CONTINUATION_MISMATCH",
    )

    packet_path = (
        Path(checkpoint_path).parent / "gate2-merge-packet.json"
    ).as_posix()
    _require(
        checkpoint.get("gate2_merge_packet_path") == packet_path,
        "FINAL_RELEASE_MERGE_PACKET_PATH_MISMATCH",
    )
    packet_bytes = git_show_bytes(control_head, packet_path, cwd=repo)
    _require(
        sha256_bytes(packet_bytes) == checkpoint["gate2_merge_packet_sha256"],
        "FINAL_RELEASE_MERGE_PACKET_HASH_MISMATCH",
    )
    packet = json.loads(packet_bytes)

    expected = {
        "kind": MERGE_PACKET_KIND,
        "gate2_request_id": gate2_id,
        "production_request_id": production_id,
        "school_key": request["school_key"],
        "pr_number": request["pr_number"],
        "pr_head_sha": request["target_sha"],
        "target_branch": request["target_branch"],
        "base_branch": "main",
        "approved_main_sha": gate2_request["expected_protected_main_sha"],
        "merge_method": "merge",
        "owner_gate_2_approved": True,
        "merged": False,
        "production_proof": False,
    }
    for field, value in expected.items():
        _require(
            packet.get(field) == value,
            "FINAL_RELEASE_MERGE_PACKET_FIELD_MISMATCH:" + field,
        )

    return {**packet, "production_recovery_verified": True} if retry else packet
