#!/usr/bin/env python3
"""Generic durable control-plane primitives for serialized remote Implementation.

This module owns only control state, request validation, mutation classification,
hash binding, Git-ref CAS publication, and explicit recovery semantics. Basketball
history, reconciliation, Phase 0 staging, and validation remain owned by the
existing permanent repository tools.
"""
from __future__ import annotations

from expansion_preintegration_owner_corrections import validate_reference

import copy
import hashlib
import json
import re
import subprocess
from pathlib import Path
from typing import Any

CONTROL_KIND = "REMOTE_IMPLEMENTATION_GLOBAL_CONTROL"
REQUEST_KIND = "REMOTE_IMPLEMENTATION_REQUEST"
CONTROL_SCHEMA_VERSION = 1
REQUEST_SCHEMA_VERSION = 1

OP_STAGE1 = "STAGE1_INVENTORY"
OP_PHASE0 = "PHASE0"
OP_EXPANSION_PHASE0 = "EXPANSION_PHASE0"
OP_EXPANSION_REBOOTSTRAP_FROM_FREEZE = "EXPANSION_REBOOTSTRAP_FROM_FREEZE"
OP_PHASE0_SCOPE_SUPERSESSION = "PHASE0_SCOPE_SUPERSESSION"
OP_STAGE2_CENSUS = "STAGE2_CENSUS"
OP_STAGE2_CURRENT_MAIN_REFRESH = "STAGE2_CURRENT_MAIN_REFRESH"
OP_STAGE2_OPPONENT_DISPLAY_NORMALIZE = "STAGE2_OPPONENT_DISPLAY_NORMALIZE"
OP_STAGE2_CURRENT_PROGRAM_KEY_REBASE = "STAGE2_CURRENT_PROGRAM_KEY_REBASE"
OP_STAGE2_PROPOSAL_REHEARSAL = "STAGE2_PROPOSAL_REHEARSAL"
OP_STAGE2_GATE1_FILL = "STAGE2_GATE1_FILL"
OP_STAGE2_PRESEAL_REHEARSAL = "STAGE2_PRESEAL_REHEARSAL"
OP_STAGE2_GATE1_SEAL = "STAGE2_GATE1_SEAL"
OP_STAGE2_SEALED_APPLY = "STAGE2_SEALED_APPLY"
OP_RELEASE_READINESS = "RELEASE_READINESS"
OP_RELEASE_PRESENTATION_REFRESH = "RELEASE_PRESENTATION_REFRESH"
OP_UNPUBLISHED_SEAL_SUPERSESSION = "UNPUBLISHED_SEAL_SUPERSESSION"
OP_RELEASE_PREVIEW_VERIFY = "RELEASE_PREVIEW_VERIFY"
OP_RELEASE_GATE2_APPROVAL = "RELEASE_GATE2_APPROVAL"
OP_RELEASE_PRODUCTION_PROOF = "RELEASE_PRODUCTION_PROOF"
OP_STAGE2_RECONCILIATION_DIAGNOSTIC = "STAGE2_RECONCILIATION_DIAGNOSTIC"
OP_VENUE_IDENTITY_MAINTENANCE = "VENUE_IDENTITY_MAINTENANCE"
OP_RECOVER = "RECOVER"
SUPPORTED_OPERATIONS = {
    OP_STAGE1,
    OP_PHASE0,
    OP_EXPANSION_PHASE0,
    OP_EXPANSION_REBOOTSTRAP_FROM_FREEZE,
    OP_PHASE0_SCOPE_SUPERSESSION,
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
    OP_RECOVER,
}

LIFECYCLE_IDLE = "IDLE"
LIFECYCLE_READ_ONLY = "READ_ONLY_ACTIVE"
LIFECYCLE_ACTIVE = "ACTIVE"

TX_IDLE = "IDLE"
TX_STAGE1_RUNNING = "STAGE1_RUNNING"
TX_STAGE2_CENSUS_RUNNING = "STAGE2_CENSUS_RUNNING"
TX_STAGE2_PROPOSAL_RUNNING = "STAGE2_PROPOSAL_REHEARSAL_RUNNING"
TX_STAGE2_GATE1_FILL_RUNNING = "STAGE2_GATE1_FILL_RUNNING"
TX_STAGE2_PRESEAL_RUNNING = "STAGE2_PRESEAL_REHEARSAL_RUNNING"
TX_STAGE2_GATE1_SEAL_RUNNING = "STAGE2_GATE1_SEAL_RUNNING"
TX_STAGE2_DIAGNOSTIC_RUNNING = "STAGE2_RECONCILIATION_DIAGNOSTIC_RUNNING"
TX_RELEASE_READINESS_RUNNING = "RELEASE_READINESS_RUNNING"
TX_RELEASE_PREVIEW_RUNNING = "RELEASE_PREVIEW_RUNNING"
TX_RELEASE_GATE2_RUNNING = "RELEASE_GATE2_RUNNING"
TX_RELEASE_PRODUCTION_RUNNING = "RELEASE_PRODUCTION_RUNNING"
TX_LOCKED = "LOCKED"
TX_INPUTS_VERIFIED = "INPUTS_VERIFIED"
TX_PREPARED = "PREPARED_NOT_PUBLISHED"
TX_PUBLISHED = "PUBLISHED_NOT_FINALIZED"
TX_COMPLETE = "COMPLETE"
TX_DIVERGED = "DIVERGED_STOP"
TX_ABANDONED_NOT_ATTEMPTED = "ABANDONED_NOT_ATTEMPTED"
TX_ABANDONED_PREPARED = "ABANDONED_PREPARED_NOT_PUBLISHED"

MUTATION_NOT_ATTEMPTED = "NOT_ATTEMPTED"
MUTATION_PREPARED = "PREPARED_NOT_PUBLISHED"
MUTATION_PUBLISHED = "PUBLISHED_NOT_FINALIZED"
MUTATION_COMPLETE = "COMPLETE"
MUTATION_DIVERGED = "DIVERGED_STOP"

HEX40 = re.compile(r"^[0-9a-f]{40}$")
HEX64 = re.compile(r"^[0-9a-f]{64}$")
REQUEST_ID_RE = re.compile(r"^[a-z0-9][a-z0-9._-]{2,127}$")
SCHOOL_KEY_RE = re.compile(r"^[a-z0-9][a-z0-9-]{1,127}$")
CANONICAL_GAME_ID_RE = re.compile(r"^CBBG-[0-9]{1,12}$")
CANONICAL_SEASON_RE = re.compile(r"^(?P<start>[0-9]{4})-(?P<end>[0-9]{4})$")
POST_PUBLICATION_CORRECTION = "POST_PUBLICATION_CORRECTION"


def school_data_target_kind(school_key: str, target_branch: Any) -> str | None:
    """Classify the two repository-owned school data branch shapes."""
    value = str(target_branch or "").strip()
    if value == f"data/{school_key}-onboarding":
        return "ONBOARDING"
    if value == f"data/{school_key}-correction":
        return POST_PUBLICATION_CORRECTION
    return None


def _require_school_data_target_branch(
    request: dict[str, Any],
    school_key: str,
    code: str,
) -> str:
    kind = school_data_target_kind(school_key, request.get("target_branch"))
    _require(kind is not None, code)
    return kind



class RemoteImplementationError(RuntimeError):
    """Fail-closed control-plane error."""


def canonical_json_bytes(value: Any) -> bytes:
    return (
        json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
    ).encode("utf-8")


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def load_json_bytes(value: bytes) -> dict[str, Any]:
    try:
        doc = json.loads(value)
    except (TypeError, ValueError) as exc:
        raise RemoteImplementationError(f"invalid JSON: {exc}") from exc
    if not isinstance(doc, dict):
        raise RemoteImplementationError("JSON document must be an object")
    return doc


def initial_control_state() -> dict[str, Any]:
    return {
        "schema_version": CONTROL_SCHEMA_VERSION,
        "kind": CONTROL_KIND,
        "lifecycle_state": LIFECYCLE_IDLE,
        "transaction_state": TX_IDLE,
        "current_sequence": 0,
        "accepted_request_ids": [],
        "consumed_request_ids": [],
        "abandoned_request_ids": [],
        "active_request_id": None,
        "active_request_sha256": None,
        "active_school_key": None,
        "active_operation": None,
        "active_expected_main_sha": None,
        "active_lock_owner": None,
        "active_lock_commit": None,
        "active_writeahead_path": None,
        "active_writeahead_sha256": None,
        "active_writeahead_commit": None,
        "active_prepared_commit_sha": None,
        "active_prepared_tree_sha": None,
        "active_target_branch": None,
        "recovery_required": False,
        "last_operation": None,
        "authority_statement": (
            "Global serialized remote Implementation control authority. "
            "This state never supplies Owner Gate 1 or Owner Gate 2 approval."
        ),
    }


def _require(condition: bool, code: str) -> None:
    if not condition:
        raise RemoteImplementationError(code)


def _require_sha(value: Any, length: int, code: str) -> str:
    text = str(value or "").strip().lower()
    pattern = HEX40 if length == 40 else HEX64
    _require(bool(pattern.fullmatch(text)), code)
    return text


def _require_canonical_season(value: Any, code: str) -> str:
    text = str(value or "").strip()
    match = CANONICAL_SEASON_RE.fullmatch(text)
    _require(match is not None, code)
    _require(int(match.group("end")) == int(match.group("start")) + 1, code)
    return text


def validate_control_state(state: dict[str, Any]) -> None:
    _require(state.get("schema_version") == CONTROL_SCHEMA_VERSION, "CONTROL_SCHEMA_MISMATCH")
    _require(state.get("kind") == CONTROL_KIND, "CONTROL_KIND_MISMATCH")
    _require(
        state.get("lifecycle_state")
        in {LIFECYCLE_IDLE, LIFECYCLE_READ_ONLY, LIFECYCLE_ACTIVE},
        "CONTROL_LIFECYCLE_INVALID",
    )
    _require(
        state.get("transaction_state")
        in {
            TX_IDLE,
            TX_STAGE1_RUNNING,
            TX_STAGE2_CENSUS_RUNNING,
            TX_STAGE2_PROPOSAL_RUNNING,
            TX_STAGE2_GATE1_FILL_RUNNING,
            TX_STAGE2_PRESEAL_RUNNING,
            TX_STAGE2_GATE1_SEAL_RUNNING,
            TX_STAGE2_DIAGNOSTIC_RUNNING,
            TX_RELEASE_READINESS_RUNNING,
            TX_RELEASE_PREVIEW_RUNNING,
            TX_RELEASE_GATE2_RUNNING,
            TX_RELEASE_PRODUCTION_RUNNING,
            TX_LOCKED,
            TX_INPUTS_VERIFIED,
            TX_PREPARED,
            TX_PUBLISHED,
            TX_COMPLETE,
            TX_DIVERGED,
            TX_ABANDONED_NOT_ATTEMPTED,
            TX_ABANDONED_PREPARED,
        },
        "CONTROL_TRANSACTION_STATE_INVALID",
    )
    for key in ("accepted_request_ids", "consumed_request_ids", "abandoned_request_ids"):
        values = state.get(key)
        _require(isinstance(values, list), f"CONTROL_{key.upper()}_INVALID")
        _require(len(values) == len(set(values)), f"CONTROL_{key.upper()}_DUPLICATE")
    # Abandonment is a valid terminal transaction, but only with matching durable
    # RECOVER provenance. It is not an escape hatch for an active control lock.
    abandoned_classifications = {
        TX_ABANDONED_NOT_ATTEMPTED: MUTATION_NOT_ATTEMPTED,
        TX_ABANDONED_PREPARED: MUTATION_PREPARED,
    }
    classification = abandoned_classifications.get(state["transaction_state"])
    if classification is not None:
        _require(
            state["lifecycle_state"] == LIFECYCLE_IDLE,
            "ABANDONED_TRANSACTION_NOT_IDLE",
        )
        last = state.get("last_operation")
        _require(
            isinstance(last, dict)
            and last.get("operation") == OP_RECOVER
            and last.get("disposition") == state["transaction_state"],
            "ABANDONED_TRANSACTION_RECOVERY_DISPOSITION_INVALID",
        )
        recovered_id = last.get("recovered_request_id")
        _require(
            recovered_id in state["abandoned_request_ids"],
            "ABANDONED_TRANSACTION_REQUEST_NOT_RECORDED",
        )
        recovery_manifest = last.get("recovery_manifest")
        _require(
            isinstance(recovery_manifest, dict)
            and recovery_manifest.get("mutation_classification") == classification
            and recovery_manifest.get("recovered_request_id") == recovered_id
            and recovery_manifest.get("request_id") in state["consumed_request_ids"],
            "ABANDONED_TRANSACTION_MANIFEST_INVALID",
        )
    active = state.get("active_request_id")
    if state.get("lifecycle_state") == LIFECYCLE_IDLE:
        _require(active is None, "IDLE_CONTROL_HAS_ACTIVE_REQUEST")
        _require(state.get("active_lock_commit") is None, "IDLE_CONTROL_HAS_ACTIVE_LOCK")
        _require(state.get("recovery_required") is False, "IDLE_CONTROL_REQUIRES_RECOVERY")
    else:
        _require(isinstance(active, str) and bool(active), "ACTIVE_CONTROL_MISSING_REQUEST")


def request_used(state: dict[str, Any], request_id: str) -> bool:
    return (
        request_id == state.get("active_request_id")
        or request_id in set(state.get("accepted_request_ids") or [])
        or request_id in set(state.get("consumed_request_ids") or [])
        or request_id in set(state.get("abandoned_request_ids") or [])
    )


def _validate_transport(transport: Any) -> None:
    _require(isinstance(transport, dict), "REQUEST_TRANSPORT_MISSING")
    _require(
        transport.get("kind") in {"git_base64_parts", "git_gzip_base64_parts"},
        "REQUEST_TRANSPORT_KIND_UNSUPPORTED",
    )
    _require_sha(transport.get("commit_sha"), 40, "REQUEST_TRANSPORT_COMMIT_INVALID")
    prefix = str(transport.get("path_prefix") or "").strip()
    _require(bool(prefix) and not prefix.startswith("/"), "REQUEST_TRANSPORT_PREFIX_INVALID")
    part_count = transport.get("part_count")
    _require(isinstance(part_count, int) and part_count >= 1, "REQUEST_TRANSPORT_PART_COUNT_INVALID")


def _validate_payload_ref(value: Any, name: str, *, required: bool = False) -> None:
    if value is None:
        _require(not required, f"REQUEST_{name.upper()}_REQUIRED")
        return
    _require(isinstance(value, dict), f"REQUEST_{name.upper()}_INVALID")
    path = str(value.get("path") or "").strip()
    _require(bool(path) and not path.startswith("/"), f"REQUEST_{name.upper()}_PATH_INVALID")
    _require_sha(value.get("sha256"), 64, f"REQUEST_{name.upper()}_SHA_INVALID")


ORDINARY_STARTUP_CONTINUATION_KIND = "ORDINARY_STAGE1_TO_CENSUS_V1"
DISPLAY_CENSUS_CONTINUATION_KIND = "STAGE2_CENSUS_DISPLAY_RECENSUS_V1"
PHASE0_CENSUS_CONTINUATION_KIND = "PHASE0_TO_STAGE2_CENSUS_V1"
STAGE2_PHASE_CONTINUATION_KIND = "STAGE2_REFRESH_CENSUS_PROPOSAL_V1"
STAGE2_POST_GATE1_CONTINUATION_KIND = "STAGE2_GATE1_FILL_TO_APPLY_V1"
RELEASE_PHASE_CONTINUATION_KIND = "RELEASE_READINESS_TO_PREVIEW_V1"
FINAL_RELEASE_CONTINUATION_KIND = "RELEASE_GATE2_TO_PRODUCTION_V1"


def validate_stage2_phase_continuation(
    operation: str,
    parent_request_id: str,
    value: Any,
) -> None:
    """Validate narrow repository-owned Stage 2 continuation specifications."""

    if value is None:
        return
    _require(isinstance(value, dict), "REQUEST_STAGE2_PHASE_CONTINUATION_INVALID")
    kind = value.get("kind")

    if kind == DISPLAY_CENSUS_CONTINUATION_KIND:
        _require(operation in {OP_STAGE2_CENSUS, OP_STAGE2_OPPONENT_DISPLAY_NORMALIZE},
                 "DISPLAY_CONTINUATION_WRONG_OPERATION")
        _require(set(value) == {"kind", "initial_census_request_id",
                                "display_request_id", "recensus_request_id"},
                 "DISPLAY_CONTINUATION_FIELDS_INVALID")
        ids = [value[k] for k in ("initial_census_request_id",
                                  "display_request_id", "recensus_request_id")]
        _require(all(isinstance(i, str) and REQUEST_ID_RE.fullmatch(i) for i in ids),
                 "DISPLAY_CONTINUATION_ID_INVALID")
        _require(len(set(ids)) == 3, "DISPLAY_CONTINUATION_ID_COLLISION")
        _require(parent_request_id == ids[0 if operation == OP_STAGE2_CENSUS else 1],
                 "DISPLAY_CONTINUATION_PARENT_MISMATCH")
        return

    if kind == ORDINARY_STARTUP_CONTINUATION_KIND:
        _require(operation == OP_STAGE1, "ORDINARY_STARTUP_WRONG_OPERATION")
        base_fields = {"kind", "phase0_request_id", "census_request_id", "history_scope"}
        _require(set(value) in (base_fields, base_fields | {"display_continuation"}),
                 "ORDINARY_STARTUP_FIELDS_INVALID")
        ids = [value.get("phase0_request_id"), value.get("census_request_id")]
        _require(all(isinstance(i, str) and REQUEST_ID_RE.fullmatch(i) for i in ids),
                 "ORDINARY_STARTUP_CHILD_ID_INVALID")
        _require(len({parent_request_id, *ids}) == 3, "ORDINARY_STARTUP_ID_COLLISION")
        if "display_continuation" in value:
            nested = value["display_continuation"]
            _require(isinstance(nested, dict) and nested.get("kind") == DISPLAY_CENSUS_CONTINUATION_KIND,
                     "ORDINARY_STARTUP_DISPLAY_SPEC_INVALID")
            validate_stage2_phase_continuation(OP_STAGE2_CENSUS, ids[1], nested)
            _require(not {parent_request_id, ids[0]} & {nested["display_request_id"], nested["recensus_request_id"]},
                     "ORDINARY_STARTUP_DISPLAY_ID_COLLISION")
        scope = value.get("history_scope")
        _require(isinstance(scope, dict) and
                 set(scope) <= {"start_season", "basis", "notes", "intervals"},
                 "ORDINARY_STARTUP_SCOPE_INVALID")
        for key in ("start_season", "basis", "notes"):
            _require(isinstance(scope.get(key), str) and bool(scope[key].strip()),
                     "ORDINARY_STARTUP_SCOPE_" + key.upper() + "_MISSING")
        _require_canonical_season(scope["start_season"], "ORDINARY_STARTUP_SCOPE_SEASON_INVALID")
        if scope["basis"] == "TOP_LEVEL_INTERVALS":
            _require(isinstance(scope.get("intervals"), str) and bool(scope["intervals"].strip()),
                     "ORDINARY_STARTUP_SCOPE_INTERVALS_MISSING")
        return

    if kind == PHASE0_CENSUS_CONTINUATION_KIND:
        _require(operation == OP_PHASE0, "REQUEST_PHASE0_CENSUS_CONTINUATION_FORBIDDEN")
        base_fields = {"kind", "census_request_id"}
        _require(set(value) in (base_fields, base_fields | {"display_continuation"}),
                 "REQUEST_PHASE0_CENSUS_CONTINUATION_FIELDS_INVALID")
        census_id = str(value.get("census_request_id") or "")
        _require(bool(REQUEST_ID_RE.fullmatch(census_id)),
                 "REQUEST_PHASE0_CENSUS_CONTINUATION_ID_INVALID")
        _require(census_id != parent_request_id,
                 "REQUEST_PHASE0_CENSUS_CONTINUATION_PARENT_COLLISION")
        if "display_continuation" in value:
            nested = value["display_continuation"]
            _require(isinstance(nested, dict) and nested.get("kind") == DISPLAY_CENSUS_CONTINUATION_KIND,
                     "PHASE0_DISPLAY_SPEC_INVALID")
            validate_stage2_phase_continuation(OP_STAGE2_CENSUS, census_id, nested)
            _require(parent_request_id not in {nested["display_request_id"], nested["recensus_request_id"]},
                     "PHASE0_DISPLAY_ID_COLLISION")
        return

    if kind == STAGE2_PHASE_CONTINUATION_KIND:
        _require(
            operation in {OP_STAGE2_CURRENT_MAIN_REFRESH, OP_STAGE2_CENSUS},
            "REQUEST_STAGE2_PHASE_CONTINUATION_FORBIDDEN",
        )
        census_id = str(value.get("census_request_id") or "")
        proposal_id = str(value.get("proposal_request_id") or "")
        _require(
            bool(REQUEST_ID_RE.fullmatch(census_id)),
            "REQUEST_STAGE2_PHASE_CONTINUATION_CENSUS_ID_INVALID",
        )
        _require(
            bool(REQUEST_ID_RE.fullmatch(proposal_id)),
            "REQUEST_STAGE2_PHASE_CONTINUATION_PROPOSAL_ID_INVALID",
        )
        if operation == OP_STAGE2_CURRENT_MAIN_REFRESH:
            _require(
                len({parent_request_id, census_id, proposal_id}) == 3,
                "REQUEST_STAGE2_PHASE_CONTINUATION_REQUEST_IDS_NOT_DISTINCT",
            )
        else:
            _require(
                parent_request_id == census_id and proposal_id != census_id,
                "REQUEST_STAGE2_PHASE_CONTINUATION_CENSUS_PARENT_MISMATCH",
            )
        _require_sha(
            value.get("expected_decision_universe_sha256"),
            64,
            "REQUEST_STAGE2_PHASE_CONTINUATION_DECISION_UNIVERSE_INVALID",
        )
        _validate_payload_ref(
            value.get("recommendation_map"),
            "stage2_phase_continuation_recommendation_map",
            required=True,
        )
        if value.get("historical_game_type_challenge") is not None:
            _validate_payload_ref(
                value.get("historical_game_type_challenge"),
                "stage2_phase_continuation_historical_game_type_challenge",
                required=True,
            )
        return

    if kind == STAGE2_POST_GATE1_CONTINUATION_KIND:
        _require(
            operation in {
                OP_STAGE2_GATE1_FILL,
                OP_STAGE2_PRESEAL_REHEARSAL,
                OP_STAGE2_GATE1_SEAL,
            },
            "REQUEST_STAGE2_POST_GATE1_CONTINUATION_FORBIDDEN",
        )
        preseal_id = str(value.get("preseal_request_id") or "")
        seal_id = str(value.get("seal_request_id") or "")
        apply_id = str(value.get("apply_request_id") or "")
        for request_id, code in (
            (preseal_id, "PRESEAL"),
            (seal_id, "SEAL"),
            (apply_id, "APPLY"),
        ):
            _require(
                bool(REQUEST_ID_RE.fullmatch(request_id)),
                f"REQUEST_STAGE2_POST_GATE1_CONTINUATION_{code}_ID_INVALID",
            )
        _require(
            len({preseal_id, seal_id, apply_id}) == 3,
            "REQUEST_STAGE2_POST_GATE1_CONTINUATION_CHILD_IDS_NOT_DISTINCT",
        )
        if operation == OP_STAGE2_GATE1_FILL:
            _require(
                parent_request_id not in {preseal_id, seal_id, apply_id},
                "REQUEST_STAGE2_POST_GATE1_CONTINUATION_FILL_PARENT_COLLISION",
            )
        elif operation == OP_STAGE2_PRESEAL_REHEARSAL:
            _require(
                parent_request_id == preseal_id,
                "REQUEST_STAGE2_POST_GATE1_CONTINUATION_PRESEAL_PARENT_MISMATCH",
            )
        else:
            _require(
                parent_request_id == seal_id,
                "REQUEST_STAGE2_POST_GATE1_CONTINUATION_SEAL_PARENT_MISMATCH",
            )
        return

    _require(False, "REQUEST_STAGE2_PHASE_CONTINUATION_KIND_INVALID")


def validate_release_phase_continuation(
    operation: str,
    parent_request_id: str,
    value: Any,
) -> None:
    """Validate one connector-owned release-preparation continuation packet."""

    if value is None:
        return
    _require(
        operation == OP_RELEASE_READINESS,
        "REQUEST_RELEASE_PHASE_CONTINUATION_FORBIDDEN",
    )
    _require(
        isinstance(value, dict),
        "REQUEST_RELEASE_PHASE_CONTINUATION_INVALID",
    )
    _require(
        value.get("kind") == RELEASE_PHASE_CONTINUATION_KIND,
        "REQUEST_RELEASE_PHASE_CONTINUATION_KIND_INVALID",
    )
    preview_id = str(value.get("preview_request_id") or "")
    _require(
        bool(REQUEST_ID_RE.fullmatch(preview_id)),
        "REQUEST_RELEASE_PHASE_CONTINUATION_PREVIEW_ID_INVALID",
    )
    _require(
        preview_id != parent_request_id,
        "REQUEST_RELEASE_PHASE_CONTINUATION_REQUEST_ID_COLLISION",
    )


def validate_final_release_continuation(
    operation: str,
    parent_request_id: str,
    value: Any,
) -> None:
    """Validate the connector-owned Gate 2 -> Production continuation."""

    if value is None:
        return
    _require(
        operation == OP_RELEASE_GATE2_APPROVAL,
        "REQUEST_FINAL_RELEASE_CONTINUATION_FORBIDDEN",
    )
    _require(
        isinstance(value, dict),
        "REQUEST_FINAL_RELEASE_CONTINUATION_INVALID",
    )
    _require(
        value.get("kind") == FINAL_RELEASE_CONTINUATION_KIND,
        "REQUEST_FINAL_RELEASE_CONTINUATION_KIND_INVALID",
    )
    production_id = str(value.get("production_request_id") or "")
    _require(
        bool(REQUEST_ID_RE.fullmatch(production_id)),
        "REQUEST_FINAL_RELEASE_CONTINUATION_PRODUCTION_ID_INVALID",
    )
    _require(
        production_id != parent_request_id,
        "REQUEST_FINAL_RELEASE_CONTINUATION_REQUEST_ID_COLLISION",
    )


def validate_request(request: dict[str, Any]) -> None:
    _require(request.get("schema_version") == REQUEST_SCHEMA_VERSION, "REQUEST_SCHEMA_MISMATCH")
    _require(request.get("kind") == REQUEST_KIND, "REQUEST_KIND_MISMATCH")
    request_id = str(request.get("request_id") or "")
    school_key = str(request.get("school_key") or "")
    operation = request.get("operation")
    _require(bool(REQUEST_ID_RE.fullmatch(request_id)), "REQUEST_ID_INVALID")
    _require(bool(SCHOOL_KEY_RE.fullmatch(school_key)), "REQUEST_SCHOOL_KEY_INVALID")
    _require(operation in SUPPORTED_OPERATIONS, "REQUEST_OPERATION_UNSUPPORTED")
    _require_sha(
        request.get("previous_control_state_commit"),
        40,
        "REQUEST_PREDECESSOR_COMMIT_INVALID",
    )
    _require_sha(
        request.get("previous_control_state_sha256"),
        64,
        "REQUEST_PREDECESSOR_STATE_HASH_INVALID",
    )
    _require_sha(
        request.get("expected_protected_main_sha"),
        40,
        "REQUEST_EXPECTED_MAIN_INVALID",
    )

    provenance = request.get("creation_provenance")
    _require(isinstance(provenance, dict), "REQUEST_PROVENANCE_MISSING")
    _require(bool(str(provenance.get("origin") or "").strip()), "REQUEST_PROVENANCE_ORIGIN_MISSING")
    _require(
        bool(str(provenance.get("authorization") or "").strip()),
        "REQUEST_PROVENANCE_AUTHORIZATION_MISSING",
    )

    authority = request.get("authority")
    _require(isinstance(authority, dict), "REQUEST_AUTHORITY_MISSING")
    widening = request.get("postseal_scope_widening")
    if widening is not None:
        _require(operation == OP_PHASE0_SCOPE_SUPERSESSION,
                 "POSTSEAL_WIDENING_WRONG_OPERATION")
        _require(isinstance(widening, dict)
                 and set(widening) == {
                     "kind", "live_execution_approved", "spec_sha256",
                     "approved_runtime_main_sha", "authorization_reference",
                     "owner_scope_ruling", "release_hold_url", "fresh_stage2_required",
                 }, "POSTSEAL_WIDENING_AUTHORIZATION_SHAPE")
        _require(widening["kind"] == "POSTSEAL_SCOPE_WIDENING_V1"
                 and widening["live_execution_approved"] is True
                 and widening["fresh_stage2_required"] is True,
                 "POSTSEAL_WIDENING_LIVE_AUTHORIZATION_REQUIRED")
        _require_sha(widening["spec_sha256"], 64, "POSTSEAL_WIDENING_SPEC_SHA")
        _require(widening["approved_runtime_main_sha"] == request["expected_protected_main_sha"],
                 "POSTSEAL_WIDENING_RUNTIME_BINDING")
        for key in ("authorization_reference", "owner_scope_ruling", "release_hold_url"):
            _require(isinstance(widening[key], str) and bool(widening[key].strip()),
                     "POSTSEAL_WIDENING_AUTHORIZATION_FIELD:" + key)
        _require(widening["authorization_reference"] != widening["release_hold_url"],
                 "POSTSEAL_WIDENING_HOLD_IS_NOT_EXECUTION_APPROVAL")
        _require(authority.get("phase0_scope_supersession") is True
                 and all(value is False for key, value in authority.items()
                         if key != "phase0_scope_supersession"),
                 "POSTSEAL_WIDENING_OTHER_AUTHORITY_FORBIDDEN")
        _require(all(request.get(key) is None for key in (
                    "phase_continuation", "release_phase_continuation",
                    "final_release_continuation")),
                 "POSTSEAL_WIDENING_CONTINUATION_FORBIDDEN")

    if operation == OP_STAGE2_CURRENT_PROGRAM_KEY_REBASE:
        _require(
            authority.get("stage2_current_program_key_rebase") is True,
            "REGISTERED_KEY_REBASE_REQUEST_AUTHORITY_REQUIRED",
        )
    else:
        _require(
            authority.get("stage2_current_program_key_rebase") is not True,
            "REGISTERED_KEY_REBASE_AUTHORITY_FORBIDDEN",
        )
    if operation == OP_UNPUBLISHED_SEAL_SUPERSESSION:
        _require(
            authority == {
                "unpublished_seal_supersession": True,
                "supplemental_owner_gate_1": True,
                "phase0": False, "recovery": False,
                "owner_gate_1": False, "owner_gate_2": False, "release": False,
            },
            "UNPUBLISHED_SEAL_SUPERSESSION_AUTHORITY_INVALID",
        )
        _require(school_key == "new-mexico" and request.get("target_branch") ==
                 "data/new-mexico-onboarding", "UNPUBLISHED_SEAL_SUPERSESSION_TARGET_INVALID")
        for field in ("target_sha", "preapply_predecessor_sha"):
            _require_sha(request.get(field), 40, "UNPUBLISHED_SEAL_" + field.upper())
        _require(request["target_sha"] != request["preapply_predecessor_sha"],
                 "UNPUBLISHED_SEAL_PREDECESSORS_MUST_DIFFER")
        _require_sha(request.get("owner_approval_sha256"), 64, "UNPUBLISHED_SEAL_APPROVAL_SHA_INVALID")
        _require(re.fullmatch(
            r"[0-9a-f]{40}:transport/new-mexico-stage2-recommendations/"
            r"0017-supplemental-owner-gate1-approval\.json:[0-9a-f]{40}",
            str(request.get("approval_reference") or ""),
        ) is not None, "UNPUBLISHED_SEAL_APPROVAL_REFERENCE_INVALID")
        _require(request.get("pr_number") == 763, "UNPUBLISHED_SEAL_PR_BINDING_INVALID")
    else:
        _require(authority.get("unpublished_seal_supersession") is not True
                 and authority.get("supplemental_owner_gate_1") is not True,
                 "UNPUBLISHED_SEAL_AUTHORITY_ON_WRONG_OPERATION")
    validate_stage2_phase_continuation(
        operation,
        request_id,
        request.get("phase_continuation"),
    )
    validate_release_phase_continuation(
        operation,
        request_id,
        request.get("release_phase_continuation"),
    )
    validate_final_release_continuation(
        operation,
        request_id,
        request.get("final_release_continuation"),
    )
    if operation in {OP_STAGE2_CENSUS, OP_STAGE2_PROPOSAL_REHEARSAL}:
        if request.get("historical_game_type_challenge") is not None:
            _validate_payload_ref(
                request.get("historical_game_type_challenge"),
                "historical_game_type_challenge",
                required=True,
            )
    else:
        _require(
            request.get("historical_game_type_challenge") is None,
            "REQUEST_HISTORICAL_GAME_TYPE_CHALLENGE_FORBIDDEN",
        )
    if operation == OP_STAGE2_GATE1_FILL:
        _require(
            authority.get("owner_gate_1") is True,
            "STAGE2_GATE1_FILL_OWNER_GATE1_AUTHORITY_REQUIRED",
        )
        _require(
            authority.get("stage2_gate1_fill") is True,
            "STAGE2_GATE1_FILL_REQUEST_AUTHORITY_REQUIRED",
        )
    else:
        _require(
            authority.get("owner_gate_1") is False,
            "REQUEST_GATE1_AUTHORITY_FORBIDDEN",
        )
        _require(
            authority.get("stage2_gate1_fill") is not True,
            "REQUEST_GATE1_FILL_AUTHORITY_FORBIDDEN",
        )
    if operation == OP_STAGE2_PRESEAL_REHEARSAL:
        _require(
            authority.get("stage2_preseal_rehearsal") is True,
            "STAGE2_PRESEAL_REQUEST_AUTHORITY_REQUIRED",
        )
    else:
        _require(
            authority.get("stage2_preseal_rehearsal") is not True,
            "REQUEST_PRESEAL_AUTHORITY_FORBIDDEN",
        )
    if operation == OP_STAGE2_GATE1_SEAL:
        _require(
            authority.get("stage2_gate1_seal") is True,
            "STAGE2_GATE1_SEAL_REQUEST_AUTHORITY_REQUIRED",
        )
    else:
        _require(
            authority.get("stage2_gate1_seal") is not True,
            "REQUEST_GATE1_SEAL_AUTHORITY_FORBIDDEN",
        )
    if operation == OP_STAGE2_SEALED_APPLY:
        _require(
            authority.get("stage2_sealed_apply") is True,
            "STAGE2_SEALED_APPLY_REQUEST_AUTHORITY_REQUIRED",
        )
    else:
        _require(
            authority.get("stage2_sealed_apply") is not True,
            "REQUEST_SEALED_APPLY_AUTHORITY_FORBIDDEN",
        )
    if operation == OP_RELEASE_GATE2_APPROVAL:
        _require(
            authority.get("owner_gate_2") is True,
            "REQUEST_GATE2_APPROVAL_AUTHORITY_REQUIRED",
        )
    else:
        _require(authority.get("owner_gate_2") is False, "REQUEST_GATE2_AUTHORITY_FORBIDDEN")
    if operation == OP_PHASE0_SCOPE_SUPERSESSION:
        _require(
            authority.get("phase0_scope_supersession") is True,
            "SCOPE_SUPERSESSION_REQUEST_AUTHORITY_REQUIRED",
        )
    else:
        _require(
            authority.get("phase0_scope_supersession") is not True,
            "REQUEST_SCOPE_SUPERSESSION_AUTHORITY_FORBIDDEN",
        )

    if operation == OP_EXPANSION_REBOOTSTRAP_FROM_FREEZE:
        _require(
            authority.get("expansion_rebootstrap_from_freeze") is True,
            "EXPANSION_REBOOTSTRAP_REQUEST_AUTHORITY_REQUIRED",
        )
    else:
        _require(
            authority.get("expansion_rebootstrap_from_freeze") is not True,
            "REQUEST_EXPANSION_REBOOTSTRAP_AUTHORITY_FORBIDDEN",
        )

    if operation == OP_STAGE2_CURRENT_MAIN_REFRESH:
        _require(
            authority.get("stage2_current_main_refresh") is True,
            "STAGE2_REFRESH_REQUEST_AUTHORITY_REQUIRED",
        )
    else:
        _require(
            authority.get("stage2_current_main_refresh") is not True,
            "REQUEST_STAGE2_REFRESH_AUTHORITY_FORBIDDEN",
        )

    if operation == OP_VENUE_IDENTITY_MAINTENANCE:
        _require(
            authority.get("venue_identity_maintenance") is True,
            "VENUE_MAINTENANCE_REQUEST_AUTHORITY_REQUIRED",
        )
    else:
        _require(
            authority.get("venue_identity_maintenance") is not True,
            "REQUEST_VENUE_MAINTENANCE_AUTHORITY_FORBIDDEN",
        )

    # A post-seal presentation refresh is a guarded tracked operation and
    # grants no additional historical authority or Owner Gate 2 approval.
    if "direct_card" in request:
        _require(operation == OP_RELEASE_PRESENTATION_REFRESH,
                 "DIRECT_CARD_WRONG_OPERATION")
        from card_presentation import validate_direct_request
        try:
            validate_direct_request(school_key, request["direct_card"])
        except (ValueError, TypeError, KeyError) as exc:
            raise RemoteImplementationError("DIRECT_CARD_REQUEST_INVALID:" + str(exc)) from exc
    if operation == OP_RELEASE_PRESENTATION_REFRESH:
        _require(
            authority.get("release_presentation_refresh") is True,
            "PRESENTATION_REFRESH_AUTHORITY_REQUIRED",
        )
        for key in (
            "phase0", "phase0_scope_supersession", "recovery",
            "stage2_census", "stage2_current_main_refresh",
            "stage2_opponent_display_normalize", "stage2_proposal_rehearsal",
            "stage2_gate1_fill", "stage2_preseal_rehearsal",
            "stage2_gate1_seal", "stage2_sealed_apply",
            "stage2_reconciliation_diagnostic", "release_readiness",
            "release_preview_verify", "release_gate2_approval",
            "release_production_proof", "venue_identity_maintenance",
        ):
            _require(
                authority.get(key) is not True,
                "PRESENTATION_REFRESH_OTHER_AUTHORITY_FORBIDDEN:" + key,
            )
        _require(
            authority.get("owner_gate_1") is False
            and authority.get("owner_gate_2") is False,
            "PRESENTATION_REFRESH_OWNER_GATES_FORBIDDEN",
        )
        _require_school_data_target_branch(
            request, school_key, "PRESENTATION_REFRESH_TARGET_BRANCH_INVALID",
        )
        for field in (
            "target_sha", "sealed_tree_sha", "repair_main_sha",
            "accepted_asset_blob_sha",
        ):
            _require_sha(
                request.get(field), 40,
                "PRESENTATION_REFRESH_" + field.upper() + "_INVALID",
            )
        _require(
            request["repair_main_sha"] == request["expected_protected_main_sha"],
            "PRESENTATION_REFRESH_SOURCE_NOT_EXACT_MAIN",
        )
        for field in ("stage2_apply_successor", "stage2_apply_verification"):
            _validate_payload_ref(request.get(field), field, required=True)
        for field in ("approved_plan_hash", "release_manifest_sha256"):
            _require_sha(
                request.get(field), 64,
                "PRESENTATION_REFRESH_" + field.upper() + "_INVALID",
            )
    else:
        _require(
            authority.get("release_presentation_refresh") is not True,
            "PRESENTATION_REFRESH_AUTHORITY_ON_WRONG_OPERATION",
        )

    # RELEASE_READINESS is inspection and final-gate rehearsal only. No PR,
    # Preview, Owner Gate 2, or merge authority can be supplied by a request.
    _require(authority.get("release") is False, "REQUEST_RELEASE_AUTHORITY_FORBIDDEN")
    if operation == OP_RELEASE_READINESS:
        _require(
            authority.get("release_readiness") is True,
            "RELEASE_READINESS_AUTHORITY_REQUIRED",
        )
    else:
        _require(
            authority.get("release_readiness") is not True,
            "REQUEST_RELEASE_READINESS_AUTHORITY_FORBIDDEN",
        )
    if operation == OP_RELEASE_PREVIEW_VERIFY:
        _require(
            authority.get("release_preview_verify") is True,
            "RELEASE_PREVIEW_VERIFY_AUTHORITY_REQUIRED",
        )
    else:
        _require(
            authority.get("release_preview_verify") is not True,
            "REQUEST_RELEASE_PREVIEW_AUTHORITY_FORBIDDEN",
        )

    if operation in {OP_RELEASE_GATE2_APPROVAL, OP_RELEASE_PRODUCTION_PROOF}:
        flag = (
            "release_gate2_approval"
            if operation == OP_RELEASE_GATE2_APPROVAL
            else "release_production_proof"
        )
        for key in (
            "phase0", "recovery", "stage2_census", "stage2_opponent_display_normalize",
            "stage2_proposal_rehearsal", "stage2_gate1_fill",
            "stage2_preseal_rehearsal", "stage2_gate1_seal", "stage2_sealed_apply",
            "stage2_reconciliation_diagnostic", "release_readiness",
            "release_preview_verify", "release",
        ):
            _require(
                authority.get(key) is False,
                "RELEASE_GATE2_OTHER_AUTHORITY_FORBIDDEN:" + key,
            )
        _require(
            authority.get(flag) is True,
            "RELEASE_GATE2_OPERATION_AUTHORITY_REQUIRED:" + flag,
        )
        other = (
            "release_production_proof"
            if operation == OP_RELEASE_GATE2_APPROVAL
            else "release_gate2_approval"
        )
        _require(
            authority.get(other) is not True,
            "RELEASE_GATE2_CROSS_OPERATION_AUTHORITY_FORBIDDEN",
        )
        _require_school_data_target_branch(
            request, school_key, "RELEASE_GATE2_TARGET_BRANCH_INVALID"
        )
        _require_sha(request.get("target_sha"), 40, "RELEASE_GATE2_TARGET_SHA_INVALID")
        pr_number = request.get("pr_number")
        _require(
            type(pr_number) is int and 0 < pr_number <= 2147483647,
            "RELEASE_GATE2_PR_NUMBER_INVALID",
        )
        if operation == OP_RELEASE_GATE2_APPROVAL:
            for field in ("approved_plan_hash", "release_manifest_sha256"):
                _require_sha(
                    request.get(field), 64,
                    "RELEASE_GATE2_%s_INVALID" % field.upper(),
                )
            for field in ("release_preview_checkpoint", "release_preview_verification"):
                _validate_payload_ref(request.get(field), field, required=True)
            approval = request.get("owner_gate_2_approval")
            _require(
                isinstance(approval, dict) and approval.get("approved") is True,
                "RELEASE_GATE2_EXPLICIT_OWNER_APPROVAL_REQUIRED",
            )
            _require(
                bool(str(approval.get("approval_basis") or "").strip()),
                "RELEASE_GATE2_OWNER_APPROVAL_BASIS_REQUIRED",
            )
            _require(
                type(request.get("preview_deployment_id")) is int
                and request["preview_deployment_id"] > 0,
                "RELEASE_GATE2_PREVIEW_DEPLOYMENT_INVALID",
            )
            _require(
                str(request.get("preview_url") or "").startswith("https://"),
                "RELEASE_GATE2_PREVIEW_URL_INVALID",
            )
            for key in (
                "preview_checkpoint_sha256", "preview_verification_sha256",
            ):
                _require_sha(approval.get(key), 64, "RELEASE_GATE2_APPROVAL_SHA_INVALID")
            for key in (
                "pr_number", "pr_head_sha", "preview_deployment_id", "preview_url",
            ):
                _require(
                    approval.get(key) == request.get(
                        "target_sha" if key == "pr_head_sha" else key
                    ),
                    "RELEASE_GATE2_APPROVAL_SCOPE_MISMATCH:" + key,
                )
            _require(
                approval.get("preview_checkpoint_sha256")
                == request["release_preview_checkpoint"]["sha256"]
                and approval.get("preview_verification_sha256")
                == request["release_preview_verification"]["sha256"],
                "RELEASE_GATE2_APPROVAL_CHECKPOINT_SCOPE_MISMATCH",
            )
        else:
            _require_sha(
                request.get("merge_sha"), 40,
                "RELEASE_PRODUCTION_EXACT_MERGE_SHA_INVALID",
            )
            for field in ("owner_gate_2_checkpoint", "owner_gate_2_verification"):
                _validate_payload_ref(request.get(field), field, required=True)

    if "production_recovery" in request:
        ref = request["production_recovery"]
        _require(
            operation == OP_RELEASE_PRODUCTION_PROOF
            and isinstance(ref, dict)
            and set(ref) == {"recovered_request_id", "recovery_request_id"}
            and all(isinstance(value, str) and REQUEST_ID_RE.fullmatch(value)
                    for value in ref.values())
            and len({request_id, *ref.values()}) == 3,
            "PRODUCTION_RECOVERY_REFERENCE_INVALID",
        )

    if operation == OP_VENUE_IDENTITY_MAINTENANCE:
        for key in (
            "phase0", "recovery", "stage2_census",
            "stage2_opponent_display_normalize", "stage2_proposal_rehearsal",
            "stage2_gate1_fill", "stage2_preseal_rehearsal",
            "stage2_gate1_seal", "stage2_sealed_apply",
            "stage2_reconciliation_diagnostic", "release_readiness",
            "release_preview_verify", "release_gate2_approval",
            "release_production_proof", "release",
        ):
            _require(
                authority.get(key) is not True,
                "VENUE_MAINTENANCE_OTHER_AUTHORITY_FORBIDDEN:" + key,
            )
        target_branch = str(request.get("target_branch") or "").strip()
        _require(
            target_branch.startswith(
                "maintenance/%s-" % school_key
            )
            and ".." not in target_branch
            and not target_branch.endswith("/"),
            "VENUE_MAINTENANCE_TARGET_BRANCH_INVALID",
        )
        _validate_payload_ref(
            request.get("venue_maintenance_spec"),
            "venue_maintenance_spec",
            required=True,
        )
        repository_spec_path = str(
            request.get("repository_spec_path") or ""
        ).strip()
        _require(
            repository_spec_path.startswith(
                "data/reconciliation/venue-identity-maintenance/%s"
                % school_key
            )
            and repository_spec_path.endswith(".json")
            and ".." not in repository_spec_path,
            "VENUE_MAINTENANCE_REPOSITORY_SPEC_PATH_INVALID",
        )
        _require_sha(
            request.get("expected_plan_sha256"),
            64,
            "VENUE_MAINTENANCE_PLAN_SHA_INVALID",
        )
        authorization = request.get("maintenance_authorization")
        _require(
            isinstance(authorization, dict)
            and authorization.get("approved") is True,
            "VENUE_MAINTENANCE_CONTROL_CENTER_APPROVAL_REQUIRED",
        )
        _require(
            authorization.get("authority_kind")
            == "CONTROL_CENTER_EXPLICIT",
            "VENUE_MAINTENANCE_AUTHORITY_KIND_INVALID",
        )
        _require(
            bool(str(
                authorization.get("authorization_basis") or ""
            ).strip()),
            "VENUE_MAINTENANCE_AUTHORIZATION_BASIS_REQUIRED",
        )
        _require(
            authorization.get("spec_sha256")
            == request["venue_maintenance_spec"]["sha256"],
            "VENUE_MAINTENANCE_AUTHORIZATION_SPEC_MISMATCH",
        )

    if operation in {OP_STAGE1, OP_PHASE0, OP_PHASE0_SCOPE_SUPERSESSION}:
        checkpoint = request.get("research_checkpoint")
        _require(isinstance(checkpoint, dict), "REQUEST_RESEARCH_CHECKPOINT_MISSING")
        _require_sha(
            checkpoint.get("sha256"),
            64,
            "REQUEST_RESEARCH_CHECKPOINT_SHA_INVALID",
        )
        _require_sha(
            checkpoint.get("research_base_sha"),
            40,
            "REQUEST_RESEARCH_BASE_INVALID",
        )
        _validate_transport(checkpoint.get("transport"))
        _validate_payload_ref(request.get("venue_reconciliation"), "venue_reconciliation")
        _validate_payload_ref(
            request.get("conference_reconciliation"),
            "conference_reconciliation",
        )

    if operation == OP_STAGE1:
        _require(authority.get("phase0") is False, "STAGE1_REQUEST_PHASE0_AUTHORITY_FORBIDDEN")
        _require(
            authority.get("stage2_census") is not True,
            "STAGE1_REQUEST_STAGE2_CENSUS_AUTHORITY_FORBIDDEN",
        )
        _require(
            authority.get("stage2_opponent_display_normalize") is not True,
            "STAGE1_REQUEST_STAGE2_OPPONENT_DISPLAY_AUTHORITY_FORBIDDEN",
        )
        _require(
            authority.get("stage2_proposal_rehearsal") is not True,
            "STAGE1_REQUEST_STAGE2_PROPOSAL_AUTHORITY_FORBIDDEN",
        )
        _require(
            authority.get("stage2_reconciliation_diagnostic") is not True,
            "STAGE1_REQUEST_STAGE2_DIAGNOSTIC_AUTHORITY_FORBIDDEN",
        )

    if operation == OP_EXPANSION_REBOOTSTRAP_FROM_FREEZE:
        for key in (
            "phase0", "expansion_phase0", "phase0_scope_supersession",
            "recovery", "stage2_census", "stage2_current_main_refresh",
            "stage2_opponent_display_normalize", "stage2_proposal_rehearsal",
            "stage2_gate1_fill", "stage2_preseal_rehearsal",
            "stage2_gate1_seal", "stage2_sealed_apply",
            "stage2_reconciliation_diagnostic", "release_readiness",
            "release_preview_verify", "release_gate2_approval",
            "release_production_proof", "venue_identity_maintenance",
            "release", "release_presentation_refresh",
        ):
            _require(
                authority.get(key) is not True,
                "EXPANSION_REBOOTSTRAP_OTHER_AUTHORITY_FORBIDDEN:" + key,
            )
        _require(
            request.get("target_branch") == f"data/{school_key}-onboarding",
            "EXPANSION_REBOOTSTRAP_TARGET_BRANCH_INVALID",
        )
        _require_sha(
            request.get("target_sha"),
            40,
            "EXPANSION_REBOOTSTRAP_TARGET_SHA_INVALID",
        )
        checkpoint = request.get("expansion_research_checkpoint")
        _require(
            isinstance(checkpoint, dict),
            "EXPANSION_REBOOTSTRAP_RESEARCH_CHECKPOINT_MISSING",
        )
        _require_sha(
            checkpoint.get("sha256"),
            64,
            "EXPANSION_REBOOTSTRAP_RESEARCH_CHECKPOINT_SHA_INVALID",
        )
        _require_sha(
            checkpoint.get("research_base_sha"),
            40,
            "EXPANSION_REBOOTSTRAP_RESEARCH_BASE_INVALID",
        )
        _validate_transport(checkpoint.get("transport"))
        _require_sha(
            request.get("research_freeze_sha256"),
            64,
            "EXPANSION_REBOOTSTRAP_RESEARCH_FREEZE_SHA_INVALID",
        )
        _require(
            request.get("research_freeze_sha256") == checkpoint.get("sha256"),
            "EXPANSION_REBOOTSTRAP_RESEARCH_FREEZE_BINDING_MISMATCH",
        )
        for field in (
            "superseded_phase0_successor",
            "superseded_successor",
            "superseded_successor_verification",
        ):
            _validate_payload_ref(request.get(field), field, required=True)
        _require_sha(
            request.get("superseded_integration_freeze_sha256"),
            64,
            "EXPANSION_REBOOTSTRAP_OLD_FREEZE_SHA_INVALID",
        )
        _require_sha(
            request.get("superseded_semantic_snapshot_sha256"),
            64,
            "EXPANSION_REBOOTSTRAP_OLD_SEMANTIC_SHA_INVALID",
        )
        authorization = request.get("expansion_rebootstrap_authorization")
        _require(
            isinstance(authorization, dict)
            and authorization.get("approved") is True,
            "EXPANSION_REBOOTSTRAP_CONTROL_CENTER_APPROVAL_REQUIRED",
        )
        _require(
            authorization.get("authority_kind") == "CONTROL_CENTER_EXPLICIT",
            "EXPANSION_REBOOTSTRAP_AUTHORITY_KIND_INVALID",
        )
        _require(
            bool(str(authorization.get("authorization_basis") or "").strip()),
            "EXPANSION_REBOOTSTRAP_AUTHORIZATION_BASIS_REQUIRED",
        )
        for field, expected in (
            ("target_sha", request["target_sha"]),
            ("protected_main_sha", request["expected_protected_main_sha"]),
            ("research_freeze_sha256", request["research_freeze_sha256"]),
        ):
            _require(
                authorization.get(field) == expected,
                "EXPANSION_REBOOTSTRAP_AUTHORIZATION_SCOPE_MISMATCH:" + field,
            )

    if operation == OP_EXPANSION_PHASE0:
        _require(
            authority.get("expansion_phase0") is True,
            "EXPANSION_PHASE0_REQUEST_AUTHORITY_REQUIRED",
        )
        _require(
            authority.get("phase0") is False,
            "EXPANSION_PHASE0_ORDINARY_PHASE0_AUTHORITY_FORBIDDEN",
        )
        expected_target = f"data/{school_key}-onboarding"
        _require(
            request.get("target_branch") == expected_target,
            "EXPANSION_PHASE0_TARGET_BRANCH_INVALID",
        )
        _require_sha(
            request.get("target_sha"),
            40,
            "EXPANSION_PHASE0_TARGET_SHA_INVALID",
        )
        checkpoint = request.get("expansion_research_checkpoint")
        _require(
            isinstance(checkpoint, dict),
            "EXPANSION_PHASE0_RESEARCH_CHECKPOINT_MISSING",
        )
        _require_sha(
            checkpoint.get("sha256"),
            64,
            "EXPANSION_PHASE0_RESEARCH_CHECKPOINT_SHA_INVALID",
        )
        _require_sha(
            checkpoint.get("research_base_sha"),
            40,
            "EXPANSION_PHASE0_RESEARCH_BASE_INVALID",
        )
        _validate_transport(checkpoint.get("transport"))
        _validate_payload_ref(
            request.get("stage1_independent_proof"),
            "stage1_independent_proof",
            required=True,
        )
        _require_sha(
            request.get("stage1_control_authority_sha"),
            40,
            "EXPANSION_PHASE0_STAGE1_CONTROL_AUTHORITY_INVALID",
        )
        _validate_payload_ref(
            request.get("venue_reconciliation"),
            "venue_reconciliation",
        )
        owner_correction = request.get("owner_correction")
        if owner_correction is not None:
            _validate_payload_ref(
                owner_correction, "owner_correction", required=True,
            )
            validate_reference(
                owner_correction,
                school=school_key,
                freeze_sha=checkpoint["sha256"],
            )
        _require_sha(
            request.get("integration_freeze_sha256"),
            64,
            "EXPANSION_PHASE0_INTEGRATION_FREEZE_SHA_INVALID",
        )
        _require(
            request.get("research_freeze_sha256") == checkpoint.get("sha256"),
            "EXPANSION_PHASE0_RESEARCH_FREEZE_BINDING_MISMATCH",
        )
        _require(
            request.get("stage1_independent_proof_sha256")
            == (request.get("stage1_independent_proof") or {}).get("sha256"),
            "EXPANSION_PHASE0_STAGE1_PROOF_BINDING_MISMATCH",
        )
        for key in (
            "recovery", "stage2_census", "stage2_current_main_refresh",
            "stage2_opponent_display_normalize", "stage2_proposal_rehearsal",
            "stage2_gate1_fill", "stage2_preseal_rehearsal",
            "stage2_gate1_seal", "stage2_sealed_apply",
            "stage2_reconciliation_diagnostic", "release_readiness",
            "release_preview_verify", "release_gate2_approval",
            "release_production_proof", "venue_identity_maintenance", "release",
            "owner_gate_1", "owner_gate_2",
        ):
            _require(
                authority.get(key) is not True,
                "EXPANSION_PHASE0_OTHER_AUTHORITY_FORBIDDEN:" + key,
            )
    else:
        _require(
            authority.get("expansion_phase0") is not True,
            "REQUEST_EXPANSION_PHASE0_AUTHORITY_FORBIDDEN",
        )

    if operation == OP_PHASE0:
        _require(authority.get("phase0") is True, "PHASE0_REQUEST_AUTHORITY_REQUIRED")
        expected_target = f"data/{school_key}-onboarding"
        _require(request.get("target_branch") == expected_target, "PHASE0_TARGET_BRANCH_INVALID")
        _validate_payload_ref(request.get("stage1_checkpoint"), "stage1_checkpoint", required=True)
        scope = request.get("history_scope")
        _require(isinstance(scope, dict), "REQUEST_HISTORY_SCOPE_MISSING")
        for key in ("start_season", "basis", "notes"):
            _require(
                bool(str(scope.get(key) or "").strip()),
                f"REQUEST_HISTORY_SCOPE_{key.upper()}_MISSING",
            )
        _require_canonical_season(
            scope.get("start_season"),
            "REQUEST_HISTORY_SCOPE_START_SEASON_INVALID",
        )
        if str(scope.get("basis") or "").strip() == "TOP_LEVEL_INTERVALS":
            _require(
                bool(str(scope.get("intervals") or "").strip()),
                "REQUEST_HISTORY_SCOPE_INTERVALS_MISSING",
            )
        _require(
            authority.get("stage2_census") is not True,
            "PHASE0_REQUEST_STAGE2_CENSUS_AUTHORITY_FORBIDDEN",
        )
        _require(
            authority.get("stage2_opponent_display_normalize") is not True,
            "PHASE0_REQUEST_STAGE2_OPPONENT_DISPLAY_AUTHORITY_FORBIDDEN",
        )
        _require(
            authority.get("stage2_proposal_rehearsal") is not True,
            "PHASE0_REQUEST_STAGE2_PROPOSAL_AUTHORITY_FORBIDDEN",
        )
        _require(
            authority.get("stage2_reconciliation_diagnostic") is not True,
            "PHASE0_REQUEST_STAGE2_DIAGNOSTIC_AUTHORITY_FORBIDDEN",
        )

    if operation == OP_PHASE0_SCOPE_SUPERSESSION:
        for key in (
            "phase0", "recovery", "stage2_census",
            "stage2_opponent_display_normalize", "stage2_proposal_rehearsal",
            "stage2_gate1_fill", "stage2_preseal_rehearsal",
            "stage2_gate1_seal", "stage2_sealed_apply",
            "stage2_reconciliation_diagnostic", "release_readiness",
            "release_preview_verify", "release_gate2_approval",
            "release_production_proof", "venue_identity_maintenance", "release",
        ):
            _require(
                authority.get(key) is not True,
                "SCOPE_SUPERSESSION_OTHER_AUTHORITY_FORBIDDEN:" + key,
            )
        expected_target = f"data/{school_key}-onboarding"
        _require(
            request.get("target_branch") == expected_target,
            "SCOPE_SUPERSESSION_TARGET_BRANCH_INVALID",
        )
        _require_sha(
            request.get("target_sha"),
            40,
            "SCOPE_SUPERSESSION_TARGET_SHA_INVALID",
        )
        _validate_payload_ref(
            request.get("scope_supersession_spec"),
            "scope_supersession_spec",
            required=True,
        )
        if widening is not None:
            _require(widening["spec_sha256"] == request["scope_supersession_spec"]["sha256"],
                     "POSTSEAL_WIDENING_AUTHORIZATION_SPEC_MISMATCH")
        _validate_payload_ref(
            request.get("superseded_phase0_successor"),
            "superseded_phase0_successor",
            required=True,
        )
        _validate_payload_ref(
            request.get("superseded_successor"),
            "superseded_successor",
            required=True,
        )
        _validate_payload_ref(
            request.get("superseded_successor_verification"),
            "superseded_successor_verification",
            required=True,
        )
        _require_sha(
            request.get("superseded_integration_freeze_sha256"),
            64,
            "SCOPE_SUPERSESSION_OLD_FREEZE_SHA_INVALID",
        )
        _require_sha(
            request.get("superseded_semantic_snapshot_sha256"),
            64,
            "SCOPE_SUPERSESSION_OLD_SEMANTIC_SHA_INVALID",
        )
        scope = request.get("history_scope")
        _require(isinstance(scope, dict), "REQUEST_HISTORY_SCOPE_MISSING")
        for key in ("start_season", "basis", "notes"):
            _require(
                bool(str(scope.get(key) or "").strip()),
                f"REQUEST_HISTORY_SCOPE_{key.upper()}_MISSING",
            )
        _require_canonical_season(
            scope.get("start_season"),
            "REQUEST_HISTORY_SCOPE_START_SEASON_INVALID",
        )
        if str(scope.get("basis") or "").strip() == "TOP_LEVEL_INTERVALS":
            _require(
                bool(str(scope.get("intervals") or "").strip()),
                "REQUEST_HISTORY_SCOPE_INTERVALS_MISSING",
            )
        authorization = request.get("scope_supersession_authorization")
        _require(
            isinstance(authorization, dict)
            and authorization.get("approved") is True,
            "SCOPE_SUPERSESSION_CONTROL_CENTER_APPROVAL_REQUIRED",
        )
        _require(
            authorization.get("authority_kind") == "CONTROL_CENTER_EXPLICIT",
            "SCOPE_SUPERSESSION_AUTHORITY_KIND_INVALID",
        )
        _require(
            bool(str(authorization.get("authorization_basis") or "").strip()),
            "SCOPE_SUPERSESSION_AUTHORIZATION_BASIS_REQUIRED",
        )
        _require(
            authorization.get("spec_sha256")
            == request["scope_supersession_spec"]["sha256"],
            "SCOPE_SUPERSESSION_AUTHORIZATION_SPEC_MISMATCH",
        )
        _require(
            request.get("venue_reconciliation") is None
            and request.get("conference_reconciliation") is None,
            "SCOPE_SUPERSESSION_RECONCILIATION_PAYLOAD_FORBIDDEN",
        )

    if operation == OP_STAGE2_CENSUS:
        _require(
            authority.get("stage2_census") is True,
            "STAGE2_CENSUS_REQUEST_AUTHORITY_REQUIRED",
        )
        _require(
            authority.get("phase0") is False,
            "STAGE2_CENSUS_PHASE0_AUTHORITY_FORBIDDEN",
        )
        _require(
            authority.get("recovery") is False,
            "STAGE2_CENSUS_RECOVERY_AUTHORITY_FORBIDDEN",
        )
        _require(
            authority.get("stage2_opponent_display_normalize") is not True,
            "STAGE2_CENSUS_OPPONENT_DISPLAY_AUTHORITY_FORBIDDEN",
        )
        _require(
            authority.get("stage2_proposal_rehearsal") is not True,
            "STAGE2_CENSUS_PROPOSAL_AUTHORITY_FORBIDDEN",
        )
        _require(
            authority.get("stage2_reconciliation_diagnostic") is not True,
            "STAGE2_CENSUS_DIAGNOSTIC_AUTHORITY_FORBIDDEN",
        )
        target_kind = _require_school_data_target_branch(
            request, school_key, "STAGE2_CENSUS_TARGET_BRANCH_INVALID"
        )
        _require_sha(
            request.get("target_sha"),
            40,
            "STAGE2_CENSUS_TARGET_SHA_INVALID",
        )
        if target_kind == POST_PUBLICATION_CORRECTION:
            _require(
                request.get("phase0_successor") is None,
                "STAGE2_CENSUS_CORRECTION_PHASE0_SUCCESSOR_FORBIDDEN",
            )
            _require(
                request.get("stage2_opponent_display_successor") is None,
                "STAGE2_CENSUS_CORRECTION_DISPLAY_SUCCESSOR_FORBIDDEN",
            )
            _validate_payload_ref(
                request.get("correction_integration_freeze"),
                "correction_integration_freeze",
                required=True,
            )
        else:
            _require(
                request.get("correction_integration_freeze") is None,
                "STAGE2_CENSUS_ONBOARDING_CORRECTION_FREEZE_FORBIDDEN",
            )
            _validate_payload_ref(
                request.get("phase0_successor"),
                "phase0_successor",
                required=True,
            )
            if request.get("stage2_opponent_display_successor") is not None:
                _validate_payload_ref(
                    request.get("stage2_opponent_display_successor"),
                    "stage2_opponent_display_successor",
                    required=True,
                )
            if request.get("stage2_current_program_key_rebase_successor") is not None:
                _validate_payload_ref(
                    request.get("stage2_current_program_key_rebase_successor"),
                    "stage2_current_program_key_rebase_successor",
                    required=True,
                )
            if request.get("stage2_current_main_refresh_successor") is not None:
                _validate_payload_ref(
                    request.get("stage2_current_main_refresh_successor"),
                    "stage2_current_main_refresh_successor",
                    required=True,
                )
        _require_sha(
            request.get("integration_freeze_sha256"),
            64,
            "STAGE2_CENSUS_INTEGRATION_FREEZE_SHA_INVALID",
        )
        _require_sha(
            request.get("semantic_snapshot_sha256"),
            64,
            "STAGE2_CENSUS_SEMANTIC_SNAPSHOT_SHA_INVALID",
        )

    if operation == OP_STAGE2_CURRENT_MAIN_REFRESH:
        for key in (
            "phase0", "recovery", "stage2_census",
            "stage2_opponent_display_normalize", "stage2_proposal_rehearsal",
            "stage2_gate1_fill", "stage2_preseal_rehearsal",
            "stage2_gate1_seal", "stage2_sealed_apply",
            "stage2_reconciliation_diagnostic", "release_readiness",
            "release_preview_verify", "release_gate2_approval",
            "release_production_proof", "venue_identity_maintenance",
        ):
            _require(
                authority.get(key) is not True,
                "STAGE2_REFRESH_OTHER_AUTHORITY_FORBIDDEN:" + key,
            )
        _require(
            request.get("target_branch") == f"data/{school_key}-onboarding",
            "STAGE2_REFRESH_TARGET_BRANCH_INVALID",
        )
        _require_sha(
            request.get("target_sha"), 40, "STAGE2_REFRESH_TARGET_SHA_INVALID"
        )
        _validate_payload_ref(
            request.get("phase0_successor"),
            "phase0_successor",
            required=True,
        )
        if request.get("stage2_opponent_display_successor") is not None:
            _validate_payload_ref(
                request.get("stage2_opponent_display_successor"),
                "stage2_opponent_display_successor",
                required=True,
            )
        if request.get("stage2_current_main_refresh_successor") is not None:
            _validate_payload_ref(
                request.get("stage2_current_main_refresh_successor"),
                "stage2_current_main_refresh_successor",
                required=True,
            )
        _require_sha(
            request.get("integration_freeze_sha256"),
            64,
            "STAGE2_REFRESH_INTEGRATION_FREEZE_SHA_INVALID",
        )
        _require_sha(
            request.get("semantic_snapshot_sha256"),
            64,
            "STAGE2_REFRESH_SEMANTIC_SNAPSHOT_SHA_INVALID",
        )
        authorization = request.get("current_main_refresh_authorization")
        _require(
            isinstance(authorization, dict)
            and authorization.get("approved") is True,
            "STAGE2_REFRESH_CONTROL_CENTER_APPROVAL_REQUIRED",
        )
        _require(
            authorization.get("authority_kind")
            in {
                "CONTROL_CENTER_EXPLICIT",
                "SCHOOL_STAGE2_DISJOINT_DELEGATED",
            },
            "STAGE2_REFRESH_AUTHORITY_KIND_INVALID",
        )
        _require(
            bool(str(authorization.get("authorization_basis") or "").strip()),
            "STAGE2_REFRESH_AUTHORIZATION_BASIS_REQUIRED",
        )

    if operation == OP_STAGE2_CURRENT_PROGRAM_KEY_REBASE:
        _require(
            school_key == "grand-canyon",
            "REGISTERED_KEY_REBASE_SCHOOL_FORBIDDEN",
        )
        _require(
            request.get("target_branch") == "data/grand-canyon-onboarding",
            "REGISTERED_KEY_REBASE_TARGET_BRANCH_FORBIDDEN",
        )
        _require_sha(
            request.get("target_sha"), 40,
            "REGISTERED_KEY_REBASE_TARGET_SHA_INVALID",
        )
        _validate_payload_ref(
            request.get("stage2_census_checkpoint"),
            "stage2_census_checkpoint", required=True,
        )
        _require(
            request["stage2_census_checkpoint"]["sha256"]
            == "30a16fae7319d0c4015dc4e7b2f791313627517e6d54d64dc07a7429efa2d037",
            "REGISTERED_KEY_REBASE_CENSUS_NOT_APPROVED",
        )
        _require(
            request.get("case") == "grand-canyon-1989-90-035",
            "REGISTERED_KEY_REBASE_CASE_NOT_APPROVED",
        )
        _require(
            request.get("ruling_url") ==
            "https://github.com/pollackelliott/college-basketball-history/issues/736#issuecomment-7243473979",
            "REGISTERED_KEY_REBASE_RULING_MISMATCH",
        )
        for key in (
            "phase0", "recovery", "stage2_census", "stage2_current_main_refresh",
            "stage2_opponent_display_normalize", "stage2_proposal_rehearsal",
            "stage2_gate1_fill", "stage2_preseal_rehearsal",
            "stage2_gate1_seal", "stage2_sealed_apply",
            "stage2_reconciliation_diagnostic", "venue_identity_maintenance",
            "release_readiness", "release_preview_verify",
            "release_gate2_approval", "release_production_proof", "release",
        ):
            _require(
                authority.get(key) is not True,
                "REGISTERED_KEY_REBASE_OTHER_AUTHORITY_FORBIDDEN:" + key,
            )
        _require_sha(
            request.get("integration_freeze_sha256"), 64,
            "REGISTERED_KEY_REBASE_FREEZE_SHA_INVALID",
        )
        _require_sha(
            request.get("semantic_snapshot_sha256"), 64,
            "REGISTERED_KEY_REBASE_SEMANTIC_SHA_INVALID",
        )

    if operation == OP_STAGE2_OPPONENT_DISPLAY_NORMALIZE:
        _require(
            authority.get("stage2_opponent_display_normalize") is True,
            "STAGE2_OPPONENT_DISPLAY_REQUEST_AUTHORITY_REQUIRED",
        )
        _require(
            authority.get("phase0") is False,
            "STAGE2_OPPONENT_DISPLAY_PHASE0_AUTHORITY_FORBIDDEN",
        )
        _require(
            authority.get("recovery") is False,
            "STAGE2_OPPONENT_DISPLAY_RECOVERY_AUTHORITY_FORBIDDEN",
        )
        _require(
            authority.get("stage2_census") is False,
            "STAGE2_OPPONENT_DISPLAY_CENSUS_AUTHORITY_FORBIDDEN",
        )
        _require(
            authority.get("stage2_proposal_rehearsal") is not True,
            "STAGE2_OPPONENT_DISPLAY_PROPOSAL_AUTHORITY_FORBIDDEN",
        )
        _require(
            authority.get("stage2_reconciliation_diagnostic") is not True,
            "STAGE2_OPPONENT_DISPLAY_DIAGNOSTIC_AUTHORITY_FORBIDDEN",
        )
        expected_target = f"data/{school_key}-onboarding"
        _require(
            request.get("target_branch") == expected_target,
            "STAGE2_OPPONENT_DISPLAY_TARGET_BRANCH_INVALID",
        )
        _require_sha(
            request.get("target_sha"),
            40,
            "STAGE2_OPPONENT_DISPLAY_TARGET_SHA_INVALID",
        )
        _validate_payload_ref(
            request.get("stage2_census_checkpoint"),
            "stage2_census_checkpoint",
            required=True,
        )
        _require_sha(
            request.get("integration_freeze_sha256"),
            64,
            "STAGE2_OPPONENT_DISPLAY_INTEGRATION_FREEZE_SHA_INVALID",
        )
        _require_sha(
            request.get("semantic_snapshot_sha256"),
            64,
            "STAGE2_OPPONENT_DISPLAY_SEMANTIC_SNAPSHOT_SHA_INVALID",
        )

    if operation == OP_STAGE2_PROPOSAL_REHEARSAL:
        _require(
            authority.get("stage2_proposal_rehearsal") is True,
            "STAGE2_PROPOSAL_REQUEST_AUTHORITY_REQUIRED",
        )
        _require(
            authority.get("phase0") is False,
            "STAGE2_PROPOSAL_PHASE0_AUTHORITY_FORBIDDEN",
        )
        _require(
            authority.get("recovery") is False,
            "STAGE2_PROPOSAL_RECOVERY_AUTHORITY_FORBIDDEN",
        )
        _require(
            authority.get("stage2_census") is False,
            "STAGE2_PROPOSAL_CENSUS_AUTHORITY_FORBIDDEN",
        )
        _require(
            authority.get("stage2_opponent_display_normalize") is False,
            "STAGE2_PROPOSAL_OPPONENT_DISPLAY_AUTHORITY_FORBIDDEN",
        )
        _require(
            authority.get("stage2_reconciliation_diagnostic") is not True,
            "STAGE2_PROPOSAL_DIAGNOSTIC_AUTHORITY_FORBIDDEN",
        )
        _require_school_data_target_branch(
            request, school_key, "STAGE2_PROPOSAL_TARGET_BRANCH_INVALID"
        )
        _require_sha(
            request.get("target_sha"),
            40,
            "STAGE2_PROPOSAL_TARGET_SHA_INVALID",
        )
        _validate_payload_ref(
            request.get("stage2_authority"),
            "stage2_authority",
            required=True,
        )
        _validate_payload_ref(
            request.get("recommendation_map"),
            "recommendation_map",
            required=True,
        )
        _require_sha(
            request.get("integration_freeze_sha256"),
            64,
            "STAGE2_PROPOSAL_INTEGRATION_FREEZE_SHA_INVALID",
        )
        _require_sha(
            request.get("semantic_snapshot_sha256"),
            64,
            "STAGE2_PROPOSAL_SEMANTIC_SNAPSHOT_SHA_INVALID",
        )
        _require_sha(
            request.get("decision_universe_sha256"),
            64,
            "STAGE2_PROPOSAL_DECISION_UNIVERSE_SHA_INVALID",
        )


    if operation == OP_STAGE2_GATE1_FILL:
        _require(
            authority.get("phase0") is False,
            "STAGE2_GATE1_FILL_PHASE0_AUTHORITY_FORBIDDEN",
        )
        _require(
            authority.get("recovery") is False,
            "STAGE2_GATE1_FILL_RECOVERY_AUTHORITY_FORBIDDEN",
        )
        _require(
            authority.get("stage2_census") is False,
            "STAGE2_GATE1_FILL_CENSUS_AUTHORITY_FORBIDDEN",
        )
        _require(
            authority.get("stage2_opponent_display_normalize") is False,
            "STAGE2_GATE1_FILL_OPPONENT_DISPLAY_AUTHORITY_FORBIDDEN",
        )
        _require(
            authority.get("stage2_proposal_rehearsal") is False,
            "STAGE2_GATE1_FILL_PROPOSAL_AUTHORITY_FORBIDDEN",
        )
        _require(
            authority.get("stage2_reconciliation_diagnostic") is False,
            "STAGE2_GATE1_FILL_DIAGNOSTIC_AUTHORITY_FORBIDDEN",
        )
        _require_school_data_target_branch(
            request, school_key, "STAGE2_GATE1_FILL_TARGET_BRANCH_INVALID"
        )
        _require_sha(
            request.get("target_sha"),
            40,
            "STAGE2_GATE1_FILL_TARGET_SHA_INVALID",
        )
        _validate_payload_ref(
            request.get("stage2_proposal_checkpoint"),
            "stage2_proposal_checkpoint",
            required=True,
        )
        _validate_payload_ref(
            request.get("stage2_proposal_verification"),
            "stage2_proposal_verification",
            required=True,
        )
        for field, code in (
            ("integration_freeze_sha256", "INTEGRATION_FREEZE"),
            ("semantic_snapshot_sha256", "SEMANTIC_SNAPSHOT"),
            ("decision_universe_sha256", "DECISION_UNIVERSE"),
            ("recommendation_map_sha256", "RECOMMENDATION_MAP"),
            ("approved_plan_hash_preview", "APPROVED_PLAN_PREVIEW"),
        ):
            _require_sha(
                request.get(field),
                64,
                f"STAGE2_GATE1_FILL_{code}_SHA_INVALID",
            )
        approval = request.get("owner_gate_1_approval")
        _require(
            isinstance(approval, dict),
            "STAGE2_GATE1_FILL_OWNER_APPROVAL_MISSING",
        )
        _require(
            approval.get("approved") is True,
            "STAGE2_GATE1_FILL_OWNER_APPROVAL_REQUIRED",
        )
        _require(
            bool(str(approval.get("approval_basis") or "").strip()),
            "STAGE2_GATE1_FILL_OWNER_APPROVAL_BASIS_MISSING",
        )
        expected_approval_bindings = {
            "proposal_checkpoint_sha256": request["stage2_proposal_checkpoint"]["sha256"],
            "decision_universe_sha256": request["decision_universe_sha256"],
            "recommendation_map_sha256": request["recommendation_map_sha256"],
            "approved_plan_hash_preview": request["approved_plan_hash_preview"],
        }
        for field, expected in expected_approval_bindings.items():
            _require(
                approval.get(field) == expected,
                f"STAGE2_GATE1_FILL_OWNER_APPROVAL_BINDING_MISMATCH:{field}",
            )


    if operation == OP_STAGE2_PRESEAL_REHEARSAL:
        _require(
            authority.get("phase0") is False,
            "STAGE2_PRESEAL_PHASE0_AUTHORITY_FORBIDDEN",
        )
        _require(
            authority.get("recovery") is False,
            "STAGE2_PRESEAL_RECOVERY_AUTHORITY_FORBIDDEN",
        )
        _require(
            authority.get("stage2_census") is False,
            "STAGE2_PRESEAL_CENSUS_AUTHORITY_FORBIDDEN",
        )
        _require(
            authority.get("stage2_opponent_display_normalize") is False,
            "STAGE2_PRESEAL_OPPONENT_DISPLAY_AUTHORITY_FORBIDDEN",
        )
        _require(
            authority.get("stage2_proposal_rehearsal") is False,
            "STAGE2_PRESEAL_PROPOSAL_AUTHORITY_FORBIDDEN",
        )
        _require(
            authority.get("stage2_gate1_fill") is False,
            "STAGE2_PRESEAL_GATE1_FILL_AUTHORITY_FORBIDDEN",
        )
        _require(
            authority.get("stage2_reconciliation_diagnostic") is False,
            "STAGE2_PRESEAL_DIAGNOSTIC_AUTHORITY_FORBIDDEN",
        )
        _require_school_data_target_branch(
            request, school_key, "STAGE2_PRESEAL_TARGET_BRANCH_INVALID"
        )
        _require_sha(
            request.get("target_sha"),
            40,
            "STAGE2_PRESEAL_TARGET_SHA_INVALID",
        )
        _validate_payload_ref(
            request.get("stage2_gate1_fill_checkpoint"),
            "stage2_gate1_fill_checkpoint",
            required=True,
        )
        _validate_payload_ref(
            request.get("stage2_gate1_fill_verification"),
            "stage2_gate1_fill_verification",
            required=True,
        )
        for field, code in (
            ("integration_freeze_sha256", "INTEGRATION_FREEZE"),
            ("semantic_snapshot_sha256", "SEMANTIC_SNAPSHOT"),
            ("decision_universe_sha256", "DECISION_UNIVERSE"),
            ("recommendation_map_sha256", "RECOMMENDATION_MAP"),
            ("approved_plan_hash_preview", "APPROVED_PLAN_PREVIEW"),
            ("filled_review_sha256", "FILLED_REVIEW"),
            ("decision_id_set_sha256", "DECISION_ID_SET"),
        ):
            _require_sha(
                request.get(field),
                64,
                f"STAGE2_PRESEAL_{code}_SHA_INVALID",
            )


    if operation == OP_STAGE2_GATE1_SEAL:
        for key, code in (
            ("phase0", "PHASE0"),
            ("recovery", "RECOVERY"),
            ("stage2_census", "CENSUS"),
            ("stage2_opponent_display_normalize", "OPPONENT_DISPLAY"),
            ("stage2_proposal_rehearsal", "PROPOSAL"),
            ("stage2_gate1_fill", "GATE1_FILL"),
            ("stage2_preseal_rehearsal", "PRESEAL"),
            ("stage2_reconciliation_diagnostic", "DIAGNOSTIC"),
        ):
            _require(
                authority.get(key) is False,
                f"STAGE2_GATE1_SEAL_{code}_AUTHORITY_FORBIDDEN",
            )
        _require_school_data_target_branch(
            request, school_key, "STAGE2_GATE1_SEAL_TARGET_BRANCH_INVALID"
        )
        _require_sha(
            request.get("target_sha"),
            40,
            "STAGE2_GATE1_SEAL_TARGET_SHA_INVALID",
        )
        _validate_payload_ref(
            request.get("stage2_preseal_checkpoint"),
            "stage2_preseal_checkpoint",
            required=True,
        )
        _validate_payload_ref(
            request.get("stage2_preseal_verification"),
            "stage2_preseal_verification",
            required=True,
        )
        for field, code in (
            ("integration_freeze_sha256", "INTEGRATION_FREEZE"),
            ("semantic_snapshot_sha256", "SEMANTIC_SNAPSHOT"),
            ("decision_universe_sha256", "DECISION_UNIVERSE"),
            ("recommendation_map_sha256", "RECOMMENDATION_MAP"),
            ("approved_plan_hash_preview", "APPROVED_PLAN_PREVIEW"),
            ("filled_review_sha256", "FILLED_REVIEW"),
            ("decision_id_set_sha256", "DECISION_ID_SET"),
            ("owner_gate_1_approval_sha256", "OWNER_APPROVAL"),
            ("equivalence_sha256", "PRESEAL_EQUIVALENCE"),
        ):
            _require_sha(
                request.get(field),
                64,
                f"STAGE2_GATE1_SEAL_{code}_SHA_INVALID",
            )


    if operation == OP_STAGE2_SEALED_APPLY:
        for key, code in (
            ("phase0", "PHASE0"),
            ("recovery", "RECOVERY"),
            ("stage2_census", "CENSUS"),
            ("stage2_opponent_display_normalize", "OPPONENT_DISPLAY"),
            ("stage2_proposal_rehearsal", "PROPOSAL"),
            ("stage2_gate1_fill", "GATE1_FILL"),
            ("stage2_preseal_rehearsal", "PRESEAL"),
            ("stage2_gate1_seal", "GATE1_SEAL"),
            ("stage2_reconciliation_diagnostic", "DIAGNOSTIC"),
        ):
            _require(
                authority.get(key) is False,
                f"STAGE2_SEALED_APPLY_{code}_AUTHORITY_FORBIDDEN",
            )
        _require_school_data_target_branch(
            request, school_key, "STAGE2_SEALED_APPLY_TARGET_BRANCH_INVALID"
        )
        _require_sha(
            request.get("target_sha"),
            40,
            "STAGE2_SEALED_APPLY_TARGET_SHA_INVALID",
        )
        _validate_payload_ref(
            request.get("stage2_gate1_seal_checkpoint"),
            "stage2_gate1_seal_checkpoint",
            required=True,
        )
        _validate_payload_ref(
            request.get("stage2_gate1_seal_verification"),
            "stage2_gate1_seal_verification",
            required=True,
        )
        for field, code in (
            ("approved_plan_hash", "APPROVED_PLAN"),
            ("approved_plan_sha256", "APPROVED_PLAN_FILE"),
            ("owner_gate_1_approval_sha256", "OWNER_APPROVAL"),
            ("integration_freeze_sha256", "INTEGRATION_FREEZE"),
            ("semantic_snapshot_sha256", "SEMANTIC_SNAPSHOT"),
            ("decision_universe_sha256", "DECISION_UNIVERSE"),
            ("recommendation_map_sha256", "RECOMMENDATION_MAP"),
            ("filled_review_sha256", "FILLED_REVIEW"),
            ("decision_id_set_sha256", "DECISION_ID_SET"),
        ):
            _require_sha(
                request.get(field),
                64,
                f"STAGE2_SEALED_APPLY_{code}_SHA_INVALID",
            )


    if operation == OP_RELEASE_READINESS:
        for key in (
            "phase0", "recovery", "stage2_census",
            "stage2_opponent_display_normalize", "stage2_proposal_rehearsal",
            "stage2_gate1_fill", "stage2_preseal_rehearsal",
            "stage2_gate1_seal", "stage2_sealed_apply",
            "stage2_reconciliation_diagnostic",
        ):
            _require(
                authority.get(key) is False,
                "RELEASE_READINESS_OTHER_AUTHORITY_FORBIDDEN:" + key,
            )
        _require_school_data_target_branch(
            request, school_key, "RELEASE_READINESS_TARGET_BRANCH_INVALID"
        )
        _require_sha(
            request.get("target_sha"), 40, "RELEASE_READINESS_TARGET_SHA_INVALID"
        )
        _validate_payload_ref(
            request.get("stage2_apply_successor"),
            "stage2_apply_successor",
            required=True,
        )
        _validate_payload_ref(
            request.get("stage2_apply_verification"),
            "stage2_apply_verification",
            required=True,
        )
        for key in ("approved_plan_hash", "release_manifest_sha256"):
            _require_sha(
                request.get(key), 64,
                "RELEASE_READINESS_%s_INVALID" % key.upper(),
            )
        # C presentation successor and independent fresh proof are optional
        # only for the original G-only request. Both are mandatory together.
        presented = request.get("presentation_refresh_successor")
        verified = request.get("presentation_refresh_verification")
        _require(
            (presented is None) == (verified is None),
            "RELEASE_READINESS_PRESENTATION_REFS_NOT_PAIRED",
        )
        if presented is not None:
            _validate_payload_ref(
                presented, "presentation_refresh_successor", required=True,
            )
            _validate_payload_ref(
                verified, "presentation_refresh_verification", required=True,
            )
    elif (
        request.get("presentation_refresh_successor") is not None
        or request.get("presentation_refresh_verification") is not None
    ):
        _require(False, "RELEASE_PRESENTATION_REFS_WRONG_OPERATION")

    if operation == OP_RELEASE_PREVIEW_VERIFY:
        for key in (
            "phase0", "recovery", "stage2_census",
            "stage2_opponent_display_normalize", "stage2_proposal_rehearsal",
            "stage2_gate1_fill", "stage2_preseal_rehearsal",
            "stage2_gate1_seal", "stage2_sealed_apply",
            "stage2_reconciliation_diagnostic", "release_readiness",
        ):
            _require(
                authority.get(key) is False,
                "RELEASE_PREVIEW_OTHER_AUTHORITY_FORBIDDEN:" + key,
            )
        _require_school_data_target_branch(
            request, school_key, "RELEASE_PREVIEW_TARGET_BRANCH_INVALID"
        )
        _require_sha(request.get("target_sha"), 40, "RELEASE_PREVIEW_TARGET_SHA_INVALID")
        _validate_payload_ref(
            request.get("release_readiness_checkpoint"),
            "release_readiness_checkpoint", required=True,
        )
        _validate_payload_ref(
            request.get("release_readiness_verification"),
            "release_readiness_verification", required=True,
        )
        for key in ("approved_plan_hash", "release_manifest_sha256"):
            _require_sha(
                request.get(key), 64,
                "RELEASE_PREVIEW_%s_INVALID" % key.upper(),
            )
        pr_number = request.get("pr_number")
        _require(
            isinstance(pr_number, int) and 1 <= pr_number <= 2147483647,
            "RELEASE_PREVIEW_PR_NUMBER_INVALID",
        )

    if operation == OP_STAGE2_RECONCILIATION_DIAGNOSTIC:
        _require(
            authority.get("stage2_reconciliation_diagnostic") is True,
            "STAGE2_DIAGNOSTIC_REQUEST_AUTHORITY_REQUIRED",
        )
        _require(
            authority.get("phase0") is False,
            "STAGE2_DIAGNOSTIC_PHASE0_AUTHORITY_FORBIDDEN",
        )
        _require(
            authority.get("recovery") is False,
            "STAGE2_DIAGNOSTIC_RECOVERY_AUTHORITY_FORBIDDEN",
        )
        _require(
            authority.get("stage2_census") is False,
            "STAGE2_DIAGNOSTIC_CENSUS_AUTHORITY_FORBIDDEN",
        )
        _require(
            authority.get("stage2_opponent_display_normalize") is False,
            "STAGE2_DIAGNOSTIC_OPPONENT_DISPLAY_AUTHORITY_FORBIDDEN",
        )
        _require(
            authority.get("stage2_proposal_rehearsal") is False,
            "STAGE2_DIAGNOSTIC_PROPOSAL_AUTHORITY_FORBIDDEN",
        )
        _require_school_data_target_branch(
            request, school_key, "STAGE2_DIAGNOSTIC_TARGET_BRANCH_INVALID"
        )
        _require_sha(
            request.get("target_sha"),
            40,
            "STAGE2_DIAGNOSTIC_TARGET_SHA_INVALID",
        )
        _validate_payload_ref(
            request.get("stage2_proposal_checkpoint"),
            "stage2_proposal_checkpoint",
            required=True,
        )
        _require_sha(
            request.get("integration_freeze_sha256"),
            64,
            "STAGE2_DIAGNOSTIC_INTEGRATION_FREEZE_SHA_INVALID",
        )
        _require_sha(
            request.get("semantic_snapshot_sha256"),
            64,
            "STAGE2_DIAGNOSTIC_SEMANTIC_SNAPSHOT_SHA_INVALID",
        )
        _require_sha(
            request.get("decision_universe_sha256"),
            64,
            "STAGE2_DIAGNOSTIC_DECISION_UNIVERSE_SHA_INVALID",
        )
        _require_sha(
            request.get("recommendation_map_sha256"),
            64,
            "STAGE2_DIAGNOSTIC_RECOMMENDATION_MAP_SHA_INVALID",
        )
        _require(
            bool(
                CANONICAL_GAME_ID_RE.fullmatch(
                    str(request.get("canonical_game_id") or "")
                )
            ),
            "STAGE2_DIAGNOSTIC_CANONICAL_GAME_ID_INVALID",
        )

    if operation == OP_RECOVER:
        _require(authority.get("recovery") is True, "RECOVERY_REQUEST_AUTHORITY_REQUIRED")
        recovery = request.get("recovery")
        _require(isinstance(recovery, dict), "RECOVERY_REQUEST_DETAILS_MISSING")
        _require(
            bool(REQUEST_ID_RE.fullmatch(str(recovery.get("abandoned_request_id") or ""))),
            "RECOVERY_REQUEST_ABANDONED_ID_INVALID",
        )
        lock_commit = recovery.get("lock_commit")
        if lock_commit is not None:
            _require_sha(lock_commit, 40, "RECOVERY_REQUEST_LOCK_COMMIT_INVALID")
        target = recovery.get("target_branch")
        if target is not None:
            target_text = str(target)
            _require(
                school_data_target_kind(school_key, target_text) is not None
                or (
                    target_text.startswith(f"maintenance/{school_key}-")
                    and ".." not in target_text
                    and not target_text.endswith("/")
                ),
                "RECOVERY_TARGET_BRANCH_INVALID",
            )


def verify_request_predecessor(
    state: dict[str, Any],
    state_bytes: bytes,
    state_commit: str,
    request: dict[str, Any],
    live_main_sha: str,
    *,
    allow_active_recovery: bool = False,
) -> None:
    validate_control_state(state)
    validate_request(request)
    _require(
        request["previous_control_state_commit"] == state_commit,
        "STALE_CONTROL_PREDECESSOR",
    )
    _require(
        request["previous_control_state_sha256"] == sha256_bytes(state_bytes),
        "STALE_CONTROL_STATE_HASH",
    )
    _require(
        request["expected_protected_main_sha"] == live_main_sha,
        "CHANGED_PROTECTED_MAIN",
    )
    request_id = request["request_id"]
    _require(not request_used(state, request_id), "REQUEST_REPLAY_REFUSED")
    if "direct_card" in request:
        spec = request["direct_card"]
        last = state.get("last_operation") or {}
        _require(
            last.get("operation") == OP_RELEASE_PREVIEW_VERIFY
            and last.get("fresh_runner_verification") == "PASS"
            and last.get("remote_release_preview_equivalence") == "PASS"
            and last.get("gate2_status") == "OWNER_GATE_2_READY"
            and last.get("owner_gate_2_approved") is False
            and last.get("school_key") == request["school_key"]
            and last.get("target_branch") == request["target_branch"]
            and last.get("target_sha") == request["target_sha"] == last.get("pr_head_sha")
            and last.get("protected_main_sha") == live_main_sha
            and last.get("request_id") == spec["preview_request_id"]
            and last.get("pr_number") == spec["pr_number"]
            and last.get("preview_deployment_id") == spec["preview_deployment_id"],
            "DIRECT_CARD_PREVIEW_AUTHORITY_MISMATCH",
        )
    if request["operation"] == OP_RECOVER and allow_active_recovery:
        _require(
            state.get("lifecycle_state") in {LIFECYCLE_ACTIVE, LIFECYCLE_READ_ONLY},
            "STALE_RECOVERY_NO_ACTIVE_REQUEST",
        )
        recovery = request["recovery"]
        _require(
            state.get("active_request_id") == recovery["abandoned_request_id"],
            "STALE_RECOVERY_REQUEST_MISMATCH",
        )
        _require(
            state.get("active_lock_commit") == recovery.get("lock_commit"),
            "STALE_RECOVERY_LOCK_MISMATCH",
        )
        if state.get("active_operation") == OP_VENUE_IDENTITY_MAINTENANCE:
            _require(
                recovery.get("target_branch")
                == state.get("active_target_branch"),
                "STALE_RECOVERY_TARGET_MISMATCH",
            )
        elif state.get("active_operation") in {
            OP_PHASE0,
            OP_EXPANSION_PHASE0,
            OP_EXPANSION_REBOOTSTRAP_FROM_FREEZE,
            OP_PHASE0_SCOPE_SUPERSESSION,
            OP_STAGE2_OPPONENT_DISPLAY_NORMALIZE,
            OP_STAGE2_CURRENT_PROGRAM_KEY_REBASE,
        }:
            _require(
                recovery.get("target_branch")
                == f"data/{state.get('active_school_key')}-onboarding",
                "STALE_RECOVERY_TARGET_MISMATCH",
            )
        elif state.get("active_operation") in {
            OP_STAGE2_SEALED_APPLY,
            OP_STAGE2_CURRENT_MAIN_REFRESH,
            OP_RELEASE_PRESENTATION_REFRESH,
            OP_UNPUBLISHED_SEAL_SUPERSESSION,
        }:
            _require(
                recovery.get("target_branch") == state.get("active_target_branch"),
                "STALE_RECOVERY_TARGET_MISMATCH",
            )
        elif state.get("active_operation") in {
            OP_STAGE1,
            OP_STAGE2_CENSUS,
            OP_STAGE2_PROPOSAL_REHEARSAL,
            OP_STAGE2_GATE1_FILL,
            OP_STAGE2_PRESEAL_REHEARSAL,
            OP_STAGE2_GATE1_SEAL,
            OP_STAGE2_RECONCILIATION_DIAGNOSTIC,
            OP_RELEASE_READINESS,
            OP_RELEASE_PREVIEW_VERIFY,
            OP_RELEASE_GATE2_APPROVAL,
            OP_RELEASE_PRODUCTION_PROOF,
        }:
            _require(
                recovery.get("target_branch") is None
                and recovery.get("lock_commit") is None,
                "STALE_READ_ONLY_RECOVERY_BOUNDARY_MISMATCH",
            )
        _require(state.get("recovery_required") is True, "STALE_RECOVERY_NOT_REQUIRED")
    else:
        _require(state.get("lifecycle_state") == LIFECYCLE_IDLE, "GLOBAL_IMPLEMENTATION_LOCK_OCCUPIED")


def begin_request(
    state: dict[str, Any],
    request: dict[str, Any],
    request_sha256: str,
    *,
    run_id: str,
    run_attempt: str,
    request_commit: str,
) -> dict[str, Any]:
    validate_control_state(state)
    _require(state["lifecycle_state"] == LIFECYCLE_IDLE, "GLOBAL_IMPLEMENTATION_LOCK_OCCUPIED")
    _require(not request_used(state, request["request_id"]), "REQUEST_REPLAY_REFUSED")
    result = copy.deepcopy(state)
    result["accepted_request_ids"].append(request["request_id"])
    result["active_request_id"] = request["request_id"]
    result["active_request_sha256"] = request_sha256
    result["active_school_key"] = request["school_key"]
    result["active_operation"] = request["operation"]
    result["active_expected_main_sha"] = request["expected_protected_main_sha"]
    result["lock_acquired_run_id"] = str(run_id)
    result["lock_acquired_run_attempt"] = str(run_attempt)
    result["lock_acquisition_request_commit"] = request_commit
    if request["operation"] in {
        OP_STAGE1,
        OP_STAGE2_CENSUS,
        OP_STAGE2_PROPOSAL_REHEARSAL,
        OP_STAGE2_GATE1_FILL,
        OP_STAGE2_PRESEAL_REHEARSAL,
        OP_STAGE2_GATE1_SEAL,
        OP_STAGE2_RECONCILIATION_DIAGNOSTIC,
        OP_RELEASE_READINESS,
        OP_RELEASE_PREVIEW_VERIFY,
        OP_RELEASE_GATE2_APPROVAL,
        OP_RELEASE_PRODUCTION_PROOF,
    }:
        result["lifecycle_state"] = LIFECYCLE_READ_ONLY
        if request["operation"] == OP_STAGE1:
            result["transaction_state"] = TX_STAGE1_RUNNING
        elif request["operation"] == OP_STAGE2_CENSUS:
            result["transaction_state"] = TX_STAGE2_CENSUS_RUNNING
        elif request["operation"] == OP_STAGE2_PROPOSAL_REHEARSAL:
            result["transaction_state"] = TX_STAGE2_PROPOSAL_RUNNING
        elif request["operation"] == OP_STAGE2_GATE1_FILL:
            result["transaction_state"] = TX_STAGE2_GATE1_FILL_RUNNING
        elif request["operation"] == OP_STAGE2_PRESEAL_REHEARSAL:
            result["transaction_state"] = TX_STAGE2_PRESEAL_RUNNING
        elif request["operation"] == OP_STAGE2_GATE1_SEAL:
            result["transaction_state"] = TX_STAGE2_GATE1_SEAL_RUNNING
        elif request["operation"] == OP_RELEASE_READINESS:
            result["transaction_state"] = TX_RELEASE_READINESS_RUNNING
        elif request["operation"] == OP_RELEASE_PREVIEW_VERIFY:
            result["transaction_state"] = TX_RELEASE_PREVIEW_RUNNING
        elif request["operation"] == OP_RELEASE_GATE2_APPROVAL:
            result["transaction_state"] = TX_RELEASE_GATE2_RUNNING
        elif request["operation"] == OP_RELEASE_PRODUCTION_PROOF:
            result["transaction_state"] = TX_RELEASE_PRODUCTION_RUNNING
        else:
            result["transaction_state"] = TX_STAGE2_DIAGNOSTIC_RUNNING
        result["active_lock_owner"] = None
        result["active_target_branch"] = request.get("target_branch")
        result["recovery_required"] = True
    else:
        result["lifecycle_state"] = LIFECYCLE_ACTIVE
        result["transaction_state"] = TX_LOCKED
        result["active_lock_owner"] = f"github-actions:{run_id}:{run_attempt}"
        result["active_target_branch"] = request.get("target_branch")
        result["recovery_required"] = True
    return result


def bind_lock_commit(state: dict[str, Any], lock_commit: str) -> dict[str, Any]:
    result = copy.deepcopy(state)
    _require(result.get("lifecycle_state") == LIFECYCLE_ACTIVE, "LOCK_BIND_WITHOUT_ACTIVE_MUTATION")
    result["active_lock_commit"] = _require_sha(lock_commit, 40, "LOCK_COMMIT_INVALID")
    return result


def clear_active(state: dict[str, Any]) -> dict[str, Any]:
    result = copy.deepcopy(state)
    for key in (
        "active_request_id",
        "active_request_sha256",
        "active_school_key",
        "active_operation",
        "active_expected_main_sha",
        "active_lock_owner",
        "active_lock_commit",
        "active_writeahead_path",
        "active_writeahead_sha256",
        "active_writeahead_commit",
        "active_prepared_commit_sha",
        "active_prepared_tree_sha",
        "active_target_branch",
    ):
        result[key] = None
    for key in (
        "lock_acquired_run_id",
        "lock_acquired_run_attempt",
        "lock_acquisition_request_commit",
    ):
        result.pop(key, None)
    result["lifecycle_state"] = LIFECYCLE_IDLE
    result["recovery_required"] = False
    return result


def finalize_success(
    state: dict[str, Any],
    *,
    request_id: str,
    last_operation: dict[str, Any],
    transaction_state: str = TX_COMPLETE,
) -> dict[str, Any]:
    result = copy.deepcopy(state)
    _require(result.get("active_request_id") == request_id, "FINALIZE_REQUEST_MISMATCH")
    if request_id not in result["consumed_request_ids"]:
        result["consumed_request_ids"].append(request_id)
    result["current_sequence"] = int(result.get("current_sequence", 0)) + 1
    result["last_operation"] = copy.deepcopy(last_operation)
    result = clear_active(result)
    result["transaction_state"] = transaction_state
    return result


def abandon_active(
    state: dict[str, Any],
    *,
    recovery_request_id: str,
    disposition: str,
    recovery_manifest: dict[str, Any],
) -> dict[str, Any]:
    result = copy.deepcopy(state)
    active = result.get("active_request_id")
    _require(bool(active), "RECOVERY_NO_ACTIVE_REQUEST")
    if active not in result["abandoned_request_ids"]:
        result["abandoned_request_ids"].append(active)
    if recovery_request_id not in result["consumed_request_ids"]:
        result["consumed_request_ids"].append(recovery_request_id)
    result["current_sequence"] = int(result.get("current_sequence", 0)) + 1
    result["last_operation"] = {
        "operation": OP_RECOVER,
        "recovered_request_id": active,
        "disposition": disposition,
        "recovery_manifest": recovery_manifest,
    }
    result = clear_active(result)
    result["transaction_state"] = disposition
    validate_control_state(result)
    return result


def verify_sidecar_hashes(manifest: dict[str, Any], bundle_dir: Path) -> None:
    sidecars = manifest.get("sidecars")
    _require(isinstance(sidecars, dict) and bool(sidecars), "WRITEAHEAD_SIDECARS_MISSING")
    for relative, expected in sidecars.items():
        _require_sha(expected, 64, "WRITEAHEAD_SIDECAR_SHA_INVALID")
        path = bundle_dir / relative
        _require(path.is_file(), f"WRITEAHEAD_SIDECAR_MISSING:{relative}")
        _require(sha256_file(path) == expected, f"WRITEAHEAD_SIDECAR_HASH_MISMATCH:{relative}")


def recovery_expected_predecessor(
    manifest: dict[str, Any] | None,
    original_request: dict[str, Any] | None,
    target_branch: str | None,
) -> str | None:
    """Recover an exact existing-target predecessor before write-ahead exists."""

    if manifest:
        value = manifest.get("expected_target_predecessor_sha")
        return value if isinstance(value, str) and HEX40.fullmatch(value) else None
    if not isinstance(original_request, dict) or not target_branch:
        return None
    if original_request.get("target_branch") != target_branch:
        return None
    value = original_request.get("target_sha")
    return value if isinstance(value, str) and HEX40.fullmatch(value) else None


def classify_mutation(
    expected_predecessor: str | None,
    actual_target: str | None,
    *,
    manifest: dict[str, Any] | None = None,
    successor: dict[str, Any] | None = None,
) -> str:
    if manifest is None:
        if actual_target == expected_predecessor:
            return MUTATION_NOT_ATTEMPTED
        return MUTATION_DIVERGED

    _require(
        manifest.get("expected_target_predecessor_sha") == expected_predecessor,
        "WRITEAHEAD_PREDECESSOR_MISMATCH",
    )
    prepared = _require_sha(
        manifest.get("prepared_commit_sha"),
        40,
        "WRITEAHEAD_PREPARED_COMMIT_INVALID",
    )
    if actual_target == expected_predecessor:
        return MUTATION_PREPARED
    if actual_target == prepared:
        if successor is not None:
            if (
                successor.get("prepared_commit_sha") == prepared
                and successor.get("actual_published_target_sha") == actual_target
                and successor.get("final_transaction_state") == TX_COMPLETE
            ):
                return MUTATION_COMPLETE
        return MUTATION_PUBLISHED
    return MUTATION_DIVERGED


def classify_publication_precondition(
    *,
    expected_predecessor: str | None,
    actual_target: str | None,
    prepared_commit: str,
) -> str:
    _require_sha(prepared_commit, 40, "PREPARED_COMMIT_INVALID")
    if actual_target == expected_predecessor:
        return "PUBLICATION_ALLOWED"
    if actual_target == prepared_commit:
        return "ALREADY_PUBLISHED_EXACT"
    return MUTATION_DIVERGED


def _run_git(repo: Path, *args: str, check: bool = True) -> subprocess.CompletedProcess[str]:
    cp = subprocess.run(
        ["git", *args],
        cwd=repo,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
    )
    if check and cp.returncode != 0:
        raise RemoteImplementationError(
            "GIT_COMMAND_FAILED: " + " ".join(args) + "\n" + cp.stdout
        )
    return cp


def remote_head(repo: Path, branch: str, *, remote: str = "origin") -> str | None:
    cp = _run_git(
        repo,
        "ls-remote",
        "--heads",
        remote,
        f"refs/heads/{branch}",
        check=True,
    )
    line = cp.stdout.strip()
    return line.split()[0] if line else None


def _safe_publication_push_output(output: str, *, max_chars: int = 2048) -> str:
    """Retain bounded Git failure detail without echoing remote auth material."""
    detail = str(output or "")
    detail = re.sub(r"\x1b\[[0-?]*[ -/]*[@-~]", "", detail)
    detail = re.sub(
        r"(?i)(?:\b(?:https?|ssh|git)://[^\s<>\"']+|\bgit@[^\s:]+:[^\s<>\"']+)",
        "[REDACTED_URL]",
        detail,
    )
    detail = re.sub(
        r"(?i)\b[\w.-]+:[^\s@]+@[\w.-]+(?:/[^\s]*)?",
        "[REDACTED_AUTHORITY]",
        detail,
    )
    detail = re.sub(
        r"(?i)\b(?:github_pat_|gh[pousr]_|glpat-|xox[baprs]-|sk-)[a-z0-9_-]+",
        "[REDACTED_TOKEN]",
        detail,
    )
    detail = re.sub(
        r"(?i)\b(?:authorization\s*:\s*)?(?:basic|bearer)\s+[^\s]+",
        "[REDACTED_AUTH]",
        detail,
    )
    detail = re.sub(
        r"(?i)(\b(?:gh_token|github_token|access_token|token|secret|password|passwd|api[_-]?key|credential|client_secret|authorization)\s*[:=]\s*)(?:\"[^\"]*\"|'[^']*'|[^\s]+)",
        r"\1[REDACTED]",
        detail,
    )
    detail = re.sub(r"\b[A-Za-z0-9_+/=-]{32,}\b", "[REDACTED_LONG_VALUE]", detail)
    detail = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]", "", detail)
    detail = detail.strip()
    return detail[-max_chars:] if detail else "[no Git output]"


def publish_ref_cas(
    repo: Path,
    *,
    branch: str,
    prepared_commit: str,
    expected_predecessor: str | None,
    remote: str = "origin",
) -> None:
    prepared_commit = _require_sha(prepared_commit, 40, "PREPARED_COMMIT_INVALID")
    if expected_predecessor is not None:
        expected_predecessor = _require_sha(
            expected_predecessor,
            40,
            "TARGET_PREDECESSOR_INVALID",
        )
    actual = remote_head(repo, branch, remote=remote)
    status = classify_publication_precondition(
        expected_predecessor=expected_predecessor,
        actual_target=actual,
        prepared_commit=prepared_commit,
    )
    _require(status == "PUBLICATION_ALLOWED", "TARGET_PUBLICATION_CAS_PRECONDITION_FAILED")
    expected = expected_predecessor or ""
    cp = _run_git(
        repo,
        "push",
        f"--force-with-lease=refs/heads/{branch}:{expected}",
        remote,
        f"{prepared_commit}:refs/heads/{branch}",
        check=False,
    )
    if cp.returncode != 0:
        raise RemoteImplementationError(
            "TARGET_PUBLICATION_CAS_FAILED returncode=%s\n%s"
            % (cp.returncode, _safe_publication_push_output(cp.stdout))
        )
    _require(
        remote_head(repo, branch, remote=remote) == prepared_commit,
        "TARGET_PUBLICATION_VERIFY_FAILED",
    )
