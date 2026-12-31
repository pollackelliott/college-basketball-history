#!/usr/bin/env python3
"""Replay one durable blocked Stage-2 proposal against candidate tooling.

This is a read-only pre-merge repair gate. It authenticates the exact blocked
proposal/checkpoint on the remote control branch, recreates the exact onboarding
worktree and Integration Freeze, then runs the candidate runtime's permanent
implementation_stage2.py against the preserved recommendation map.

The tool never updates protected main, the onboarding branch, or remote control.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import tempfile
from pathlib import Path
from typing import Any

from remote_implementation_io import Stop, git_show_bytes, sha256_bytes
from remote_implementation_stage2_census import (
    add_existing_onboarding_worktree,
    run_stage2_census_tool,
)
from remote_implementation_stage2_proposal import (
    run_stage2_proposal_tool,
    verify_stage2_proposal_authority,
)
from remote_implementation_stage2_preseal import (
    run_stage2_preseal_rehearsal_tool,
    verify_stage2_preseal_authority,
)


ALLOWED_CANDIDATE_PATHS = (
    "tools/",
    "tests/",
    "docs/",
    ".github/workflows/",
)
ALLOWED_CANDIDATE_FILES = {"AGENTS.md"}
STAGE2_STATUS = "implementation-stage2-status.json"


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
        raise Stop("CANDIDATE_REHEARSAL_GIT_FAILED:" + " ".join(args) + "\n" + cp.stdout)
    return cp


def candidate_changed_paths(
    candidate_repo: Path,
    base_sha: str,
    candidate_sha: str,
) -> tuple[list[str], str]:
    """Compare actual tooling delta against authenticated *current* protected main.

    The blocked Stage 2 request retains an immutable historical main SHA; later
    merged repository changes are not candidate PR changes. Both SHA histories
    must be anchored, and current main must be an ancestor of the candidate.
    """
    if _run_git(
        candidate_repo, "merge-base", "--is-ancestor", base_sha, candidate_sha,
        check=False,
    ).returncode != 0:
        raise Stop("CANDIDATE_REHEARSAL_BASE_NOT_ANCESTOR")

    live_ref = _run_git(
        candidate_repo, "ls-remote", "origin", "refs/heads/main",
    ).stdout.strip().splitlines()
    if len(live_ref) != 1:
        raise Stop("CANDIDATE_REHEARSAL_MAIN_REF_MISSING")
    fields = live_ref[0].split()
    if len(fields) != 2 or fields[1] != "refs/heads/main":
        raise Stop("CANDIDATE_REHEARSAL_MAIN_REF_INVALID")
    current_main_sha = fields[0]
    if len(current_main_sha) != 40 or any(c not in "0123456789abcdef" for c in current_main_sha):
        raise Stop("CANDIDATE_REHEARSAL_MAIN_SHA_INVALID")
    local_main_sha = _run_git(
        candidate_repo, "rev-parse", "refs/remotes/origin/main",
    ).stdout.strip()
    if local_main_sha != current_main_sha:
        raise Stop("CANDIDATE_REHEARSAL_STALE_MAIN_FETCH")

    if _run_git(
        candidate_repo, "merge-base", "--is-ancestor", base_sha, current_main_sha,
        check=False,
    ).returncode != 0:
        raise Stop("CANDIDATE_REHEARSAL_AUTHORITY_BASE_NOT_MAIN_ANCESTOR")
    if _run_git(
        candidate_repo, "merge-base", "--is-ancestor", current_main_sha, candidate_sha,
        check=False,
    ).returncode != 0:
        raise Stop("CANDIDATE_REHEARSAL_CANDIDATE_NOT_BASED_ON_CURRENT_MAIN")

    cp = _run_git(
        candidate_repo, "diff", "--name-only", f"{current_main_sha}..{candidate_sha}",
    )
    return [line.strip() for line in cp.stdout.splitlines() if line.strip()], current_main_sha


def validate_candidate_scope(paths: list[str]) -> None:
    disallowed = [
        path
        for path in paths
        if path not in ALLOWED_CANDIDATE_FILES
        and not any(path.startswith(prefix) for prefix in ALLOWED_CANDIDATE_PATHS)
    ]
    if disallowed:
        raise Stop(
            "CANDIDATE_REHEARSAL_NON_TOOLING_PATHS:"
            + ",".join(sorted(disallowed))
        )


def candidate_pr_idle_route(state: dict[str, Any]) -> bool:
    """True only for a read-only Stage 1 checkpoint; other routes still need
    their existing operation-specific Stage 2 or recovery authority checks."""
    from remote_implementation_control import validate_control_state

    validate_control_state(state)
    if (
        state.get("lifecycle_state") != "IDLE"
        or state.get("recovery_required") is not False
        or any(value is not None for key, value in state.items() if key.startswith("active_"))
    ):
        raise Stop("CANDIDATE_RUNTIME_CONTROL_NOT_SAFELY_IDLE")
    last = state.get("last_operation") or {}
    tx = state.get("transaction_state")
    if tx == "IDLE" and last.get("operation") == "STAGE1_INVENTORY":
        return True
    if tx == "COMPLETE" or (
        tx in {"ABANDONED_PREPARED_NOT_PUBLISHED", "ABANDONED_NOT_ATTEMPTED"}
        and last.get("operation") == "RECOVER"
    ):
        return False
    raise Stop("CANDIDATE_RUNTIME_UNSUPPORTED_IDLE_TRANSACTION")



def authenticate_absent_maintenance_recovery(state: dict[str, Any], control: Path,
                                             candidate_repo: Path, *, phase0=False) -> bool:
    """Authenticate a consumed, unpublished maintenance or ordinary Phase 0 abandonment.

    Never infer absence from the manifest alone: query the exact remote ref.
    All other recovered-IDLE topologies retain their existing checks.
    """
    from remote_implementation_control import validate_control_state, validate_request

    operation = "PHASE0" if phase0 else "VENUE_IDENTITY_MAINTENANCE"
    authority_key = "phase0" if phase0 else "venue_identity_maintenance"

    def require(ok, reason):
        if not ok:
            raise Stop(("CANDIDATE_PHASE0_RECOVERY_" if phase0 else
                        "CANDIDATE_MAINTENANCE_RECOVERY_") + reason)

    def sha(value):
        return isinstance(value, str) and bool(re.fullmatch(r"[0-9a-f]{40}", value))

    require(not candidate_pr_idle_route(state), "NOT_RECOVERED_IDLE")
    last = state.get("last_operation") or {}
    manifest = last.get("recovery_manifest") or {}
    rid, original = manifest.get("request_id"), manifest.get("recovered_request_id")
    require(all(isinstance(v, str) and re.fullmatch(r"[a-z0-9][a-z0-9-]*", v)
                for v in (rid, original)), "INVALID_REQUEST_IDS")
    require(state.get("transaction_state") == last.get("disposition") == "ABANDONED_NOT_ATTEMPTED"
            and last.get("operation") == "RECOVER"
            and manifest.get("schema_version") == 1
            and manifest.get("kind") == "REMOTE_IMPLEMENTATION_RECOVERY"
            and manifest.get("mutation_classification") == "NOT_ATTEMPTED"
            and manifest.get("actual_target_sha") is None
            and last.get("recovered_request_id") == original
            and sha(manifest.get("protected_main_sha"))
            and sha(manifest.get("lock_commit")), "INVALID_MANIFEST")
    require(rid in state["consumed_request_ids"] and rid not in state["abandoned_request_ids"]
            and original in state["accepted_request_ids"] and original in state["abandoned_request_ids"]
            and original not in state["consumed_request_ids"], "REQUEST_DISPOSITION_MISMATCH")

    inbox = ".remote-implementation/request.json"
    recovery = json.loads((control / inbox).read_bytes())
    validate_request(recovery)
    school = recovery.get("school_key")
    require(isinstance(school, str) and re.fullmatch(r"[a-z0-9][a-z0-9-]*", school),
            "INVALID_SCHOOL")
    target = manifest.get("target_branch")
    require(isinstance(target, str) and (
                target == f"data/{school}-onboarding" if phase0 else
                re.fullmatch(r"maintenance/" + re.escape(school) + r"-[a-z0-9][a-z0-9._-]*", target)
                and ".." not in target), "INVALID_MAINTENANCE_TARGET")
    require(recovery.get("operation") == "RECOVER" and recovery.get("request_id") == rid
            and recovery.get("expected_protected_main_sha") == manifest["protected_main_sha"]
            and recovery.get("authority", {}).get("recovery") is True
            and recovery.get("recovery") == {"abandoned_request_id": original,
                "lock_commit": manifest["lock_commit"], "target_branch": target},
            "RECOVERY_REQUEST_MISMATCH")
    saved = control / f".remote-implementation/recoveries/{school}/{rid}/recovery-manifest.json"
    require(json.loads(saved.read_bytes()) == manifest, "DURABLE_MANIFEST_MISMATCH")
    predecessor = recovery["previous_control_state_commit"]
    require(sha(predecessor)
            and _run_git(control, "merge-base", "--is-ancestor", predecessor, "HEAD",
                         check=False).returncode == 0
            and _run_git(control, "merge-base", "--is-ancestor", manifest["lock_commit"], predecessor,
                         check=False).returncode == 0, "LOCK_ANCESTRY_MISMATCH")
    old_bytes = git_show_bytes(predecessor, ".remote-implementation/control-state.json", cwd=control)
    require(sha256_bytes(old_bytes) == recovery["previous_control_state_sha256"],
            "PREDECESSOR_HASH_MISMATCH")
    locked = json.loads(old_bytes)
    validate_control_state(locked)
    require(locked.get("lifecycle_state") == "ACTIVE"
            and locked.get("transaction_state") in ({"LOCKED", "INPUTS_VERIFIED"} if phase0 else {"LOCKED"})
            and locked.get("recovery_required") is True
            and locked.get("active_operation") == operation
            and locked.get("active_request_id") == original
            and locked.get("active_school_key") == school
            and locked.get("active_lock_commit") == manifest["lock_commit"]
            and locked.get("active_expected_main_sha") == manifest["protected_main_sha"]
            and locked.get("active_target_branch") == target
            and all(locked.get(key) is None for key in (
                "active_prepared_commit_sha", "active_prepared_tree_sha",
                "active_writeahead_commit", "active_writeahead_path", "active_writeahead_sha256")),
            "LOCK_AUTHORITY_MISMATCH")
    archived = (control / f".remote-implementation/requests/{original}/request.json").read_bytes()
    require(sha256_bytes(archived) == locked.get("active_request_sha256")
            and archived == git_show_bytes(predecessor, inbox, cwd=control),
            "ORIGINAL_REQUEST_HASH_MISMATCH")
    request = json.loads(archived)
    validate_request(request)
    require(request.get("operation") == operation
            and request.get("request_id") == original and request.get("school_key") == school
            and request.get("target_branch") == target
            and request.get("expected_protected_main_sha") == manifest["protected_main_sha"]
            and request.get("authority", {}).get(authority_key) is True,
            "ORIGINAL_REQUEST_AUTHORITY_MISMATCH")
    # A successful ls-remote with empty output proves absence; transport
    # errors fail closed through _run_git, not as an empty result.
    require(not _run_git(candidate_repo, "ls-remote", "origin",
                         "refs/heads/" + target).stdout.strip(), "TARGET_REF_PRESENT")
    return True


def authenticate_stage1_candidate_route(
    state: dict[str, Any], control: Path, candidate_repo: Path,
    candidate_sha: str, pr_base_sha: str,
) -> tuple[str, str]:
    """Bind a consumed read-only Stage 1 request and exact current tooling delta."""
    import re

    def require(condition: bool, reason: str) -> None:
        if not condition:
            raise Stop("CANDIDATE_STAGE1_" + reason)

    def sha(value: Any, length: int) -> bool:
        return isinstance(value, str) and bool(re.fullmatch(r"[0-9a-f]{%d}" % length, value))

    require(candidate_pr_idle_route(state), "NOT_READ_ONLY_STAGE1")
    last = state["last_operation"]
    school, rid = last.get("school_key"), last.get("request_id")
    require(all(isinstance(x, str) and re.fullmatch(r"[a-z0-9][a-z0-9-]*", x)
                for x in (school, rid)), "INVALID_REQUEST_IDENTITY")
    require(rid in state["accepted_request_ids"] and rid in state["consumed_request_ids"]
            and rid not in state["abandoned_request_ids"], "REQUEST_NOT_CONSUMED")
    checkpoint = f".remote-implementation/checkpoints/{school}/{rid}/checkpoint-manifest.json"
    require(last.get("checkpoint_manifest_path") == checkpoint, "CHECKPOINT_PATH_MISMATCH")
    raw = (control / checkpoint).read_bytes()
    require(sha256_bytes(raw) == last.get("checkpoint_manifest_sha256"), "CHECKPOINT_HASH_MISMATCH")
    manifest = json.loads(raw)
    base = last.get("protected_main_sha")
    status = last.get("stage1_status")
    count = manifest.get("stage1_blocker_count")
    require(
        manifest.get("schema_version") == 1
        and manifest.get("kind") == "REMOTE_IMPLEMENTATION_STAGE1_CHECKPOINT"
        and manifest.get("school_key") == school and manifest.get("request_id") == rid
        and sha(base, 40) and manifest.get("protected_main_sha") == base
        and status in {"PASS", "BLOCKED", "MAINTENANCE_REQUIRED"}
        and manifest.get("stage1_status") == status
        and type(count) is int and (count == 0 if status == "PASS" else count > 0)
        and sha(manifest.get("research_base_sha"), 40)
        and sha(manifest.get("research_checkpoint_sha256"), 64),
        "CHECKPOINT_AUTHORITY_MISMATCH",
    )
    sidecars = manifest.get("sidecars")
    require(isinstance(sidecars, dict)
            and {"request.json", "stage1-reconciliation.json"} <= sidecars.keys()
            and sidecars["stage1-reconciliation.json"] == last.get("stage1_reconciliation_sha256"),
            "SIDECAR_AUTHORITY_MISMATCH")
    directory = (control / checkpoint).parent
    for name, digest in sidecars.items():
        require(name in {"request.json", "stage1-reconciliation.json",
                         "venue-reconciliation.json", "conference-reconciliation.json"}
                and sha(digest, 64), "SIDECAR_INVALID")
        require(sha256_bytes((directory / name).read_bytes()) == digest, "SIDECAR_HASH_MISMATCH")
    request_raw = (directory / "request.json").read_bytes()
    request = json.loads(request_raw)
    live_request = control / ".remote-implementation/request.json"
    require(live_request.is_file() and live_request.read_bytes() == request_raw,
            "LIVE_REQUEST_CHANGED")
    authority = request.get("authority")
    research = request.get("research_checkpoint") or {}
    require(
        request.get("kind") == "REMOTE_IMPLEMENTATION_REQUEST"
        and request.get("schema_version") == 1
        and request.get("operation") == "STAGE1_INVENTORY"
        and request.get("request_id") == rid and request.get("school_key") == school
        and request.get("expected_protected_main_sha") == base
        and research.get("sha256") == manifest.get("research_checkpoint_sha256")
        and research.get("research_base_sha") == manifest.get("research_base_sha")
        and isinstance(authority, dict) and bool(authority)
        and all(value is False for value in authority.values()),
        "REQUEST_AUTHORITY_MISMATCH",
    )
    report = json.loads((directory / "stage1-reconciliation.json").read_bytes())
    require(report.get("school_key") == school and report.get("status") == status
            and report.get("blocker_count") == count
            and report.get("research_zip_sha256") == research.get("sha256")
            and report.get("research_base_sha") == research.get("research_base_sha"),
            "RECONCILIATION_MISMATCH")
    require(sha(candidate_sha, 40) and sha(pr_base_sha, 40), "INVALID_PR_SHA")
    paths, current_main = candidate_changed_paths(candidate_repo, base, candidate_sha)
    require(current_main == pr_base_sha and bool(paths), "PR_BASE_OR_SCOPE_MISMATCH")
    validate_candidate_scope(paths)
    # Include both sides of a rename in the scope census.
    exact_paths = _run_git(candidate_repo, "diff", "--no-renames", "--name-only",
                           f"{current_main}..{candidate_sha}").stdout.splitlines()
    validate_candidate_scope(exact_paths)
    return checkpoint, current_main


SITE_BLOCKER_KEYS = (
    "strict_home_gap_rows",
    "strict_ncaa_gap_rows",
    "target_source_information_loss",
    "reciprocal_unpropagated",
    "unaccounted_public_gap_rows",
    "invalid_home_venue_exception_marker_rows",
)


def _site_blocker_signature(site_diagnostic: Any) -> dict[str, Any] | None:
    """Return the structured publication-blocker population for one site diagnostic."""

    if not isinstance(site_diagnostic, dict):
        return None
    counts = site_diagnostic.get("counts")
    examples = site_diagnostic.get("examples")
    if not isinstance(counts, dict) or not isinstance(examples, dict):
        return None

    signature: dict[str, Any] = {}
    for key in SITE_BLOCKER_KEYS:
        raw_count = counts.get(key, 0)
        try:
            count = int(raw_count or 0)
        except (TypeError, ValueError):
            return None
        raw_examples = examples.get(key, [])
        if raw_examples is None:
            raw_examples = []
        if not isinstance(raw_examples, list):
            return None
        normalized_examples = sorted(
            str(value).strip()
            for value in raw_examples
            if str(value).strip()
        )
        if count or normalized_examples:
            signature[key] = {
                "count": count,
                "examples": normalized_examples,
            }
    return signature


def classify_candidate_result(
    baseline_status: dict[str, Any],
    candidate_result: dict[str, Any],
) -> str:
    candidate_status = str(candidate_result.get("stage2_status") or "")
    if candidate_status == "OWNER_GATE_1_READY":
        return "RESOLVED_TO_GATE1"
    if candidate_status != "BLOCKED":
        raise Stop("CANDIDATE_REHEARSAL_UNSUPPORTED_STAGE2_STATUS:" + candidate_status)

    baseline_error = str(baseline_status.get("last_error") or "").strip()
    candidate_error = str((candidate_result.get("status") or {}).get("last_error") or "").strip()
    if baseline_error and candidate_error == baseline_error:
        baseline_site = _site_blocker_signature(
            baseline_status.get("site_diagnostic")
        )
        candidate_site = _site_blocker_signature(
            candidate_result.get("site_diagnostic")
        )
        if (
            baseline_site is not None
            and candidate_site is not None
            and baseline_site != candidate_site
        ):
            return "ADVANCED_TO_DIFFERENT_BLOCKER"
        return "NO_PROGRESS_SAME_BLOCKER"
    return "ADVANCED_TO_DIFFERENT_BLOCKER"


def candidate_census_decision_universe(
    candidate_result: dict[str, Any],
) -> str:
    """Return the candidate census decision-universe fingerprint or fail closed."""
    status = candidate_result.get("status") or {}
    preflight = status.get("preflight") or {}
    value = str(preflight.get("decision_universe_sha256") or "").strip()
    if len(value) != 64:
        raise Stop("CANDIDATE_REHEARSAL_DECISION_UNIVERSE_MISSING")
    return value


def retain_candidate_census_artifacts(
    target: Path, school_key: str, candidate_result: dict[str, Any], diag: Path,
) -> dict[str, str]:
    """Retain authenticated ignored census output for exact map rebinding.

    This is diagnostic evidence only; it grants no proposal or merge authority.
    """
    hashes = candidate_result.get("artifact_sha256") or {}
    names = ("plan.json", "implementation-stage2-status.json",
             "implementation-stage2-capability-census.json")
    payloads = {}
    for name in names:
        path = target / ".onboarding" / school_key / name
        if not path.is_file() or name not in hashes:
            raise Stop("CANDIDATE_REHEARSAL_CENSUS_ARTIFACT_MISSING:" + name)
        raw = path.read_bytes()
        if sha256_bytes(raw) != hashes[name]:
            raise Stop("CANDIDATE_REHEARSAL_CENSUS_ARTIFACT_HASH_MISMATCH:" + name)
        payloads[name] = raw
    diag.mkdir(parents=True, exist_ok=True)
    for name, raw in payloads.items():
        (diag / name).write_bytes(raw)
    return {name: hashes[name] for name in names}


def _load_json_at(
    source_repo: Path,
    commit: str,
    path: str,
) -> tuple[dict[str, Any], bytes]:
    data = git_show_bytes(commit, path, cwd=source_repo)
    try:
        obj = json.loads(data)
    except json.JSONDecodeError as exc:
        raise Stop("CANDIDATE_REHEARSAL_JSON_INVALID:" + path) from exc
    if not isinstance(obj, dict):
        raise Stop("CANDIDATE_REHEARSAL_JSON_OBJECT_REQUIRED:" + path)
    return obj, data


def _materialize(
    source_repo: Path,
    commit: str,
    path: str,
    expected_sha256: str,
    destination: Path,
) -> Path:
    data = git_show_bytes(commit, path, cwd=source_repo)
    if sha256_bytes(data) != expected_sha256:
        raise Stop("CANDIDATE_REHEARSAL_PAYLOAD_HASH_MISMATCH:" + path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(data)
    return destination


def _rebound_decision_universe(plan: dict[str, Any]) -> str:
    return sha256_bytes(json.dumps(
        sorted(plan["decisions"], key=lambda row: row["decision_id"]),
        ensure_ascii=False, sort_keys=True, separators=(",", ":"),
    ).encode("utf-8"))


def validate_literal_overtime_shard_rebound(
    old_plan: dict[str, Any], new_plan: dict[str, Any],
    old_map: dict[str, Any], packet: dict[str, Any],
) -> dict[str, Any]:
    """Exact, narrow proposal rebinding; no approval or tracked mutation authority.

    This route admits only newly visible reciprocal evidence on an existing
    discrepancy and new literal-overtime review rows. Other eligibility or
    historical changes still stop and require a separate supported authority.
    """
    def stop(reason):
        raise Stop("CANDIDATE_REBOUND_" + reason)

    if packet.get("kind") != "STAGE2_LITERAL_OVERTIME_SHARD_REBOUND_MAP_V1" or packet.get("schema_version") != 1:
        stop("KIND_INVALID")
    if (_rebound_decision_universe(old_plan) != packet.get("baseline_decision_universe_sha256")
            or _rebound_decision_universe(new_plan) != packet.get("candidate_decision_universe_sha256")):
        stop("UNIVERSE_MISMATCH")
    old = {row["decision_id"]: row for row in old_plan["decisions"]}
    new = {row["decision_id"]: row for row in new_plan["decisions"]}
    if (len(old) != len(old_plan["decisions"]) or len(new) != len(new_plan["decisions"])
            or not set(old) <= set(new)):
        stop("EXISTING_DECISION_REMOVED_OR_DUPLICATED")
    changed = set()
    for key, row in old.items():
        after = new[key]
        if row == after:
            continue
        if (row.get("category") != "discrepancy"
                or row.get("relevant_evidence") != "No reciprocal assertion is yet available."
                or not after.get("relevant_evidence")
                or after.get("relevant_evidence") == row["relevant_evidence"]
                or {k: v for k, v in row.items() if k not in {"relevant_evidence", "recommended_action"}}
                != {k: v for k, v in after.items() if k not in {"relevant_evidence", "recommended_action"}}):
            stop("UNSUPPORTED_EXISTING_DECISION_CHANGE:" + key)
        changed.add(key)
    if sorted(changed) != packet.get("reassessed_decision_ids"):
        stop("REASSESSED_POPULATION_MISMATCH")
    added = set(new) - set(old)
    if not added and not changed:
        stop("NO_CHANGED_UNIVERSE")
    if any(new[key].get("category") != "literal_overtime_patch"
           or new[key].get("field_name") != "overtime_periods" for key in added):
        stop("UNSUPPORTED_NEW_DECISION")
    rebound = packet.get("recommendation_map")
    fields = {"decisions", "basis_by_decision", "source_patch_by_decision",
              "canonical_patch_by_decision"}
    if (not isinstance(rebound, dict) or set(rebound) != fields
            or set(old_map) != fields
            or any(not isinstance(rebound[k], dict) or not isinstance(old_map[k], dict)
                   for k in fields)):
        stop("MAP_SCHEMA")
    if (set(rebound["decisions"]) != set(new)
            or set(rebound["basis_by_decision"]) != set(new)
            or set(old_map["decisions"]) != set(old)
            or set(old_map["basis_by_decision"]) != set(old)):
        stop("MAP_POPULATION")
    # Explicit site metadata on a reassessed site discrepancy may repair
    # a newly reachable completeness failure without changing the sealed H/A/N
    # recommendation. Only a full registered venue/locality pair is admitted;
    # the permanent proposal remains responsible for registry and site validation.
    physical_site_patch_ids = set()
    for key in changed:
        source = rebound["source_patch_by_decision"].get(key, {})
        canonical = rebound["canonical_patch_by_decision"].get(key, {})
        if (source == old_map["source_patch_by_decision"].get(key, {})
                and canonical == old_map["canonical_patch_by_decision"].get(key, {})):
            continue
        action = rebound["decisions"][key]
        if (new[key].get("field_name") != "site_type"
                or action != old_map["decisions"][key]
                or action not in {"NORMALIZE_SOURCE_TO_CANONICAL", "LEAVE_UNRESOLVED"}
                or old_map["source_patch_by_decision"].get(key)
                or old_map["canonical_patch_by_decision"].get(key)
                or not isinstance(canonical, dict)
                or set(canonical) != {"venue_key", "venue_id", "site_city", "site_state"}
                or not all(isinstance(v, str) and v.strip() for v in canonical.values())):
            stop("UNSUPPORTED_SITE_METADATA_PATCH:" + key)
        if action == "LEAVE_UNRESOLVED":
            if source:
                stop("UNRESOLVED_SITE_SOURCE_PATCH:" + key)
        elif (not isinstance(source, dict)
                or set(source) != {"curated_venue_name", "city", "state"}
                or not all(isinstance(v, str) and v.strip() for v in source.values())
                or source["city"] != canonical["site_city"]
                or source["state"] != canonical["site_state"]):
            stop("SITE_METADATA_PAIR_MISMATCH:" + key)
        physical_site_patch_ids.add(key)

    for key in old:
        for field in fields:
            before = old_map[field].get(key)
            after = rebound[field].get(key)
            if key in changed and field == "basis_by_decision":
                if not isinstance(before, str) or not isinstance(after, str) or not after.startswith(before + " | "):
                    stop("ORIGINAL_RECOMMENDATION_EVIDENCE_NOT_PRESERVED:" + key)
            elif key in changed and field == "decisions":
                if after not in new[key]["allowed_actions"]:
                    stop("REASSESSED_ACTION_NOT_ALLOWED:" + key)
            elif key in physical_site_patch_ids and field in {
                "source_patch_by_decision", "canonical_patch_by_decision"
            }:
                # All fields and unchanged historical actions validated above.
                continue
            elif before != after:
                stop("UNAUTHORIZED_BASELINE_MAP_CHANGE:" + key)
    for field in ("source_patch_by_decision", "canonical_patch_by_decision"):
        if not set(rebound[field]) <= set(new):
            stop("PATCH_POPULATION")
    for key in added:
        action = rebound["decisions"][key]
        expected = str(new[key].get("literal_overtime_expected", ""))
        if (action not in new[key]["allowed_actions"]
                or not isinstance(rebound["basis_by_decision"][key], str)
                or not rebound["basis_by_decision"][key].strip()):
            stop("NEW_REVIEW_INVALID:" + key)
        source = rebound["source_patch_by_decision"].get(key, {})
        canonical = rebound["canonical_patch_by_decision"].get(key, {})
        if action == "APPLY_LITERAL_OVERTIME_PATCH":
            if (not re.fullmatch(r"(?:[1-9]|10)", expected)
                    or source != {"overtime_periods": expected}
                    or canonical != {"overtime_periods": expected}):
                stop("LITERAL_PATCH_INVALID:" + key)
        elif action != "LEAVE_UNRESOLVED" or source or canonical:
            stop("UNRESOLVED_PATCH_INVALID:" + key)
    return rebound


def run_candidate_rehearsal(
    *,
    source_repo: Path,
    candidate_runtime: Path,
    candidate_sha: str,
    control_commit: str,
    proposal_checkpoint_path: str,
    diag: Path,
    rebound_map_reference: str = "",
) -> dict[str, Any]:
    actual_candidate = _run_git(candidate_runtime, "rev-parse", "HEAD").stdout.strip()
    if actual_candidate != candidate_sha:
        raise Stop(
            "CANDIDATE_REHEARSAL_HEAD_MISMATCH:"
            f"expected={candidate_sha}:actual={actual_candidate}"
        )

    manifest, _ = _load_json_at(source_repo, control_commit, proposal_checkpoint_path)
    if manifest.get("kind") != "REMOTE_IMPLEMENTATION_STAGE2_PROPOSAL_REHEARSAL_CHECKPOINT":
        raise Stop("CANDIDATE_REHEARSAL_CHECKPOINT_KIND_MISMATCH")
    if manifest.get("stage2_status") != "BLOCKED":
        raise Stop("CANDIDATE_REHEARSAL_SOURCE_CHECKPOINT_NOT_BLOCKED")

    directory = Path(proposal_checkpoint_path).parent
    request_path = (directory / "request.json").as_posix()
    request, request_bytes = _load_json_at(source_repo, control_commit, request_path)
    if request.get("request_id") != manifest.get("request_id"):
        raise Stop("CANDIDATE_REHEARSAL_REQUEST_ID_MISMATCH")
    expected_request_sha = str(manifest.get("request_sha256") or "")
    if expected_request_sha and sha256_bytes(request_bytes) != expected_request_sha:
        raise Stop("CANDIDATE_REHEARSAL_REQUEST_HASH_MISMATCH")

    base_sha = str(request.get("expected_protected_main_sha") or "")
    if len(base_sha) != 40:
        raise Stop("CANDIDATE_REHEARSAL_BASE_SHA_INVALID")
    changed_paths, scope_main_sha = candidate_changed_paths(candidate_runtime, base_sha, candidate_sha)
    validate_candidate_scope(changed_paths)

    authority = verify_stage2_proposal_authority(
        request,
        control_commit,
        source_repo=source_repo,
    )

    baseline_status_path = (directory / STAGE2_STATUS).as_posix()
    baseline_status, _ = _load_json_at(
        source_repo,
        control_commit,
        baseline_status_path,
    )

    scratch = Path(tempfile.mkdtemp(prefix="stage2-candidate-rehearsal-"))
    map_ref = str(manifest.get("recommendation_map_checkpoint_path") or "")
    map_sha = str(manifest.get("recommendation_map_sha256") or "")
    if not map_ref or len(map_sha) != 64:
        raise Stop("CANDIDATE_REHEARSAL_MAP_REFERENCE_MISSING")
    map_path = _materialize(
        source_repo,
        control_commit,
        map_ref,
        map_sha,
        scratch / "recommendation-map.json",
    )

    challenge_path = None
    challenge_ref = authority.get("historical_game_type_challenge")
    if challenge_ref:
        challenge_path = _materialize(
            source_repo,
            control_commit,
            str(challenge_ref["path"]),
            str(challenge_ref["sha256"]),
            scratch / "historical-game-type-challenge.json",
        )

    target = add_existing_onboarding_worktree(
        str(request["target_branch"]),
        str(request["target_sha"]),
        str(request["school_key"]),
        source_repo=source_repo,
    )

    candidate_census = run_stage2_census_tool(
        target,
        str(request["school_key"]),
        authority["freeze_bytes"],
        diag / "candidate-census",
        phase0_preview_bytes=authority.get("phase0_preview_bytes"),
        tool_repo=candidate_runtime,
        historical_game_type_challenge_path=challenge_path,
    )
    expected_universe = str(request["decision_universe_sha256"])
    candidate_universe = candidate_census_decision_universe(candidate_census)

    retained_census_artifacts = {}
    rebound_proof = None
    effective_universe = expected_universe
    if rebound_map_reference and candidate_universe == expected_universe:
        raise Stop("CANDIDATE_REBOUND_REQUIRES_CHANGED_UNIVERSE")
    if candidate_universe != expected_universe:
        if candidate_census["stage2_status"] == "CAPABILITY_CENSUS_READY":
            retained_census_artifacts = retain_candidate_census_artifacts(
                target, str(request["school_key"]), candidate_census,
                diag / "changed-universe-census",
            )
        result = candidate_census
        classification = "ADVANCED_TO_CHANGED_DECISION_UNIVERSE"
        decision_universe_compatibility = {
            "status": "CHANGED",
            "kind": "MECHANICAL_PLANNER_ELIGIBILITY_RECOMPUTE",
            "authority_decision_universe_sha256": expected_universe,
            "runtime_decision_universe_sha256": candidate_universe,
        }
    if rebound_map_reference:
        # The PR reference transports recommendations only. The blocked
        # checkpoint, exact target, both freeze bindings and fresh census
        # remain authoritative. Never evaluate shell text from the reference.
        match = re.fullmatch(
            r"([0-9a-f]{40}):(transport/[a-zA-Z0-9_./-]+\.json):([0-9a-f]{64})",
            rebound_map_reference,
        )
        if (not match or ".." in Path(match.group(2)).parts
                or candidate_census["stage2_status"] != "CAPABILITY_CENSUS_READY"):
            raise Stop("CANDIDATE_REBOUND_REFERENCE_OR_CENSUS_INVALID")
        transport_commit, transport_path, transport_hash = match.groups()
        packet, packet_bytes = _load_json_at(source_repo, transport_commit, transport_path)
        if sha256_bytes(packet_bytes) != transport_hash:
            raise Stop("CANDIDATE_REBOUND_PACKET_HASH_MISMATCH")
        bindings = {
            "school_key": request["school_key"],
            "request_id": request["request_id"],
            "target_sha": request["target_sha"],
            "control_commit": control_commit,
            "baseline_decision_universe_sha256": expected_universe,
            "baseline_map_sha256": map_sha,
            "candidate_decision_universe_sha256": candidate_universe,
        }
        if any(packet.get(key) != value for key, value in bindings.items()):
            raise Stop("CANDIDATE_REBOUND_AUTHORITY_MISMATCH")
        baseline_plan, baseline_bytes = _load_json_at(
            source_repo, control_commit, (directory / "plan.json").as_posix(),
        )
        if sha256_bytes(baseline_bytes) != (manifest.get("artifact_sha256") or {}).get("plan.json"):
            raise Stop("CANDIDATE_REBOUND_BASELINE_PLAN_HASH_MISMATCH")
        new_plan = json.loads((diag / "changed-universe-census" / "plan.json").read_bytes())
        old_map = json.loads(map_path.read_bytes())
        rebound = validate_literal_overtime_shard_rebound(
            baseline_plan, new_plan, old_map, packet,
        )
        map_path = scratch / "rebound-recommendation-map.json"
        map_path.write_bytes((json.dumps(
            rebound, ensure_ascii=False, sort_keys=True, indent=2,
        ) + "\n").encode("utf-8"))
        effective_universe = candidate_universe
        rebound_proof = {
            "kind": packet["kind"], "transport_commit": transport_commit,
            "transport_path": transport_path, "transport_sha256": transport_hash,
            "baseline_universe_sha256": expected_universe,
            "candidate_universe_sha256": candidate_universe,
            "recommendation_map_sha256": sha256_bytes(map_path.read_bytes()),
            "reassessed_decision_ids": packet["reassessed_decision_ids"],
            "preserved_baseline_decision_count": len(baseline_plan["decisions"]),
            "rebound_decision_count": len(new_plan["decisions"]),
        }
        (diag / "rebound-recommendation-map.json").write_bytes(map_path.read_bytes())
    if candidate_universe == expected_universe or rebound_proof is not None:
        result = run_stage2_proposal_tool(
            target,
            str(request["school_key"]),
            authority["freeze_bytes"],
            map_path,
            effective_universe,
            diag,
            phase0_preview_bytes=authority.get("phase0_preview_bytes"),
            tool_repo=candidate_runtime,
            historical_game_type_challenge_path=challenge_path,
            venue_reconciliation_bytes=authority.get("venue_reconciliation_bytes"),
        )
        classification = classify_candidate_result(baseline_status, result)
        decision_universe_compatibility = result.get(
            "decision_universe_compatibility"
        )

    summary = {
        "schema_version": 1,
        "kind": "STAGE2_CANDIDATE_RUNTIME_REHEARSAL",
        "school_key": request["school_key"],
        "candidate_sha": candidate_sha,
        "base_protected_main_sha": base_sha,
        "candidate_scope_main_sha": scope_main_sha,
        "control_commit": control_commit,
        "proposal_checkpoint_path": proposal_checkpoint_path,
        "proposal_checkpoint_sha256": manifest.get("checkpoint_manifest_sha256"),
        "request_id": request.get("request_id"),
        "target_branch": request.get("target_branch"),
        "target_sha": request.get("target_sha"),
        "recommendation_map_sha256": map_sha,
        "decision_universe_sha256": request.get("decision_universe_sha256"),
        "candidate_decision_universe_sha256": candidate_universe,
        "retained_candidate_census_artifact_sha256": retained_census_artifacts,
        "rebound_map_proof": rebound_proof,
        "changed_paths": changed_paths,
        "baseline_error": baseline_status.get("last_error"),
        "candidate_stage2_status": result.get("stage2_status"),
        "candidate_error": (result.get("status") or {}).get("last_error"),
        "decision_universe_compatibility": decision_universe_compatibility,
        "tracked_mutation_proof": result.get("tracked_mutation_proof"),
        "classification": classification,
    }
    diag.mkdir(parents=True, exist_ok=True)
    (diag / "candidate-rehearsal-summary.json").write_text(
        json.dumps(summary, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )

    if classification == "NO_PROGRESS_SAME_BLOCKER":
        raise Stop("CANDIDATE_REHEARSAL_NO_PROGRESS_SAME_BLOCKER")
    return summary



def run_candidate_preseal_rehearsal(
    *,
    source_repo: Path,
    candidate_runtime: Path,
    candidate_sha: str,
    control_commit: str,
    preseal_checkpoint_path: str,
    diag: Path,
) -> dict[str, Any]:
    """Replay one independently verified blocked pre-seal checkpoint with candidate tooling."""

    actual_candidate = _run_git(candidate_runtime, "rev-parse", "HEAD").stdout.strip()
    if actual_candidate != candidate_sha:
        raise Stop(
            "CANDIDATE_REHEARSAL_HEAD_MISMATCH:"
            f"expected={candidate_sha}:actual={actual_candidate}"
        )

    manifest, _ = _load_json_at(
        source_repo,
        control_commit,
        preseal_checkpoint_path,
    )
    if (
        manifest.get("kind")
        != "REMOTE_IMPLEMENTATION_STAGE2_PRESEAL_REHEARSAL_CHECKPOINT"
    ):
        raise Stop("CANDIDATE_PRESEAL_CHECKPOINT_KIND_MISMATCH")
    if manifest.get("preseal_status") != "BLOCKED":
        raise Stop("CANDIDATE_PRESEAL_SOURCE_CHECKPOINT_NOT_BLOCKED")
    proof = manifest.get("tracked_mutation_proof") or {}
    if proof.get("tracked_stage2_mutation") != "NONE":
        raise Stop("CANDIDATE_PRESEAL_SOURCE_TRACKED_MUTATION")

    directory = Path(preseal_checkpoint_path).parent
    request_path = (directory / "request.json").as_posix()
    request, request_bytes = _load_json_at(
        source_repo,
        control_commit,
        request_path,
    )
    if request.get("request_id") != manifest.get("request_id"):
        raise Stop("CANDIDATE_PRESEAL_REQUEST_ID_MISMATCH")
    expected_request_sha = str(manifest.get("request_sha256") or "")
    if sha256_bytes(request_bytes) != expected_request_sha:
        raise Stop("CANDIDATE_PRESEAL_REQUEST_HASH_MISMATCH")
    if request.get("operation") != "STAGE2_PRESEAL_REHEARSAL":
        raise Stop("CANDIDATE_PRESEAL_REQUEST_OPERATION_MISMATCH")
    for field in (
        "school_key",
        "target_branch",
        "target_sha",
        "decision_universe_sha256",
        "recommendation_map_sha256",
        "approved_plan_hash_preview",
        "filled_review_sha256",
    ):
        if manifest.get(field) != request.get(field):
            raise Stop("CANDIDATE_PRESEAL_%s_MISMATCH" % field.upper())

    base_sha = str(request.get("expected_protected_main_sha") or "")
    if len(base_sha) != 40:
        raise Stop("CANDIDATE_REHEARSAL_BASE_SHA_INVALID")
    changed_paths, scope_main_sha = candidate_changed_paths(
        candidate_runtime,
        base_sha,
        candidate_sha,
    )
    validate_candidate_scope(changed_paths)

    authority = verify_stage2_preseal_authority(
        request,
        control_commit,
        source_repo=source_repo,
    )
    if (
        authority.get("owner_gate_1_approval_sha256")
        != manifest.get("owner_gate_1_approval_sha256")
    ):
        raise Stop("CANDIDATE_PRESEAL_OWNER_APPROVAL_MISMATCH")

    target = add_existing_onboarding_worktree(
        str(request["target_branch"]),
        str(request["target_sha"]),
        str(request["school_key"]),
        source_repo=source_repo,
    )
    target_tree = _run_git(target, "rev-parse", "HEAD^{tree}").stdout.strip()
    expected_tree = str(authority.get("target_tree_sha") or "")
    if expected_tree and target_tree != expected_tree:
        raise Stop("CANDIDATE_PRESEAL_AUTHORITY_TREE_MISMATCH")

    result = run_stage2_preseal_rehearsal_tool(
        target,
        str(request["school_key"]),
        freeze_bytes=authority["freeze_bytes"],
        phase0_preview_bytes=authority.get("phase0_preview_bytes"),
        plan_bytes=authority["plan_bytes"],
        filled_review_bytes=authority["filled_review_bytes"],
        venue_reconciliation_bytes=authority.get("venue_reconciliation_bytes"),
        expected_approved_plan_hash_preview=str(
            request["approved_plan_hash_preview"]
        ),
        diag=diag / "candidate-preseal",
        tool_repo=candidate_runtime,
    )
    if result.get("preseal_status") != "READY_TO_SEAL":
        raise Stop(
            "CANDIDATE_PRESEAL_NOT_READY:"
            + str(result.get("preseal_status") or "")
        )
    if (
        result.get("approved_plan_hash_preview")
        != request["approved_plan_hash_preview"]
    ):
        raise Stop("CANDIDATE_PRESEAL_APPROVED_PLAN_PREVIEW_MISMATCH")
    result_proof = result.get("tracked_mutation_proof") or {}
    if result_proof.get("tracked_stage2_mutation") != "NONE":
        raise Stop("CANDIDATE_PRESEAL_TRACKED_MUTATION")

    venue_bytes = authority.get("venue_reconciliation_bytes")
    summary = {
        "schema_version": 1,
        "kind": "STAGE2_CANDIDATE_PRESEAL_REHEARSAL",
        "school_key": request["school_key"],
        "candidate_sha": candidate_sha,
        "base_protected_main_sha": base_sha,
        "candidate_scope_main_sha": scope_main_sha,
        "control_commit": control_commit,
        "preseal_checkpoint_path": preseal_checkpoint_path,
        "request_id": request.get("request_id"),
        "target_branch": request.get("target_branch"),
        "target_sha": request.get("target_sha"),
        "target_tree_sha": target_tree,
        "integration_freeze_sha256": manifest.get(
            "integration_freeze_sha256"
        ),
        "decision_universe_sha256": request.get(
            "decision_universe_sha256"
        ),
        "recommendation_map_sha256": request.get(
            "recommendation_map_sha256"
        ),
        "filled_review_sha256": request.get("filled_review_sha256"),
        "owner_gate_1_approval_sha256": manifest.get(
            "owner_gate_1_approval_sha256"
        ),
        "venue_reconciliation_sha256": (
            sha256_bytes(venue_bytes) if venue_bytes is not None else None
        ),
        "changed_paths": changed_paths,
        "baseline_preseal_status": manifest.get("preseal_status"),
        "candidate_preseal_status": result.get("preseal_status"),
        "approved_plan_hash_preview": result.get(
            "approved_plan_hash_preview"
        ),
        "tracked_mutation_proof": result_proof,
        "classification": "RESOLVED_TO_READY_TO_SEAL",
    }
    diag.mkdir(parents=True, exist_ok=True)
    (diag / "candidate-preseal-summary.json").write_text(
        json.dumps(summary, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    return summary

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Replay exact blocked Stage-2 authority against candidate tooling."
    )
    parser.add_argument("--source-repo", type=Path, required=True)
    parser.add_argument("--candidate-runtime", type=Path, required=True)
    parser.add_argument("--candidate-sha", required=True)
    parser.add_argument("--control-commit", required=True)
    checkpoint = parser.add_mutually_exclusive_group(required=True)
    checkpoint.add_argument("--proposal-checkpoint-path")
    checkpoint.add_argument("--preseal-checkpoint-path")
    parser.add_argument("--rebound-map-reference", default="")
    parser.add_argument(
        "--diag",
        type=Path,
        default=Path("/tmp/stage2-candidate-runtime-rehearsal"),
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        if args.preseal_checkpoint_path:
            if args.rebound_map_reference:
                raise Stop("CANDIDATE_REBOUND_FORBIDDEN_AFTER_GATE1")
            summary = run_candidate_preseal_rehearsal(
                source_repo=args.source_repo.resolve(),
                candidate_runtime=args.candidate_runtime.resolve(),
                candidate_sha=args.candidate_sha,
                control_commit=args.control_commit,
                preseal_checkpoint_path=args.preseal_checkpoint_path,
                diag=args.diag.resolve(),
            )
        else:
            summary = run_candidate_rehearsal(
                source_repo=args.source_repo.resolve(),
                candidate_runtime=args.candidate_runtime.resolve(),
                candidate_sha=args.candidate_sha,
                control_commit=args.control_commit,
                proposal_checkpoint_path=args.proposal_checkpoint_path,
                diag=args.diag.resolve(),
                rebound_map_reference=args.rebound_map_reference,
            )
    except Stop as exc:
        print(f"FAIL: {exc}")
        return 1

    if args.preseal_checkpoint_path:
        print(
            "STAGE2 CANDIDATE PRESEAL REHEARSAL: "
            f"{summary['classification']} "
            f"candidate_status={summary['candidate_preseal_status']}"
        )
        print(
            "summary="
            + str((args.diag / "candidate-preseal-summary.json").resolve())
        )
    else:
        print(
            "STAGE2 CANDIDATE RUNTIME REHEARSAL: "
            f"{summary['classification']} "
            f"candidate_status={summary['candidate_stage2_status']}"
        )
        if summary.get("candidate_error"):
            print("candidate_error=" + str(summary["candidate_error"]))
        print(
            "summary="
            + str((args.diag / "candidate-rehearsal-summary.json").resolve())
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
