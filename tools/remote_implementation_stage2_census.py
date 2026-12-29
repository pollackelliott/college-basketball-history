#!/usr/bin/env python3
"""Read-only orchestration helpers for remote Implementation Stage 2 census."""
from __future__ import annotations

import json
import shutil
import sys
import tempfile
from pathlib import Path
from typing import Any

from remote_implementation_control import sha256_bytes, sha256_file
from expansion_venue_phase0_contract import verify_relationship_preview_counts
from remote_implementation_io import (
    REQUIRED_PACKAGE_FILES,
    ROOT,
    Stop,
    configure_git,
    git,
    git_show_bytes,
    remote_head,
    run,
)

STAGE2_STATUS = "implementation-stage2-status.json"
STAGE2_CENSUS = "implementation-stage2-capability-census.json"
STAGE2_PLAN = "plan.json"
STAGE2_REVIEW = "review.csv"
STAGE2_REPORT = "review.md"
STAGE2_ARTIFACT_NAMES = (
    STAGE2_STATUS,
    STAGE2_CENSUS,
    STAGE2_PLAN,
    STAGE2_REVIEW,
    STAGE2_REPORT,
)
STAGE2_ALLOWED_STATUSES = {"CAPABILITY_CENSUS_READY", "BLOCKED"}
RUNTIME_ROOT = Path(__file__).resolve().parents[1]
OPPONENT_DISPLAY_PACKAGE_FILES = ("opponents.csv", "source-games.csv")



def normalize_artifact_bytes(
    name: str,
    data: bytes,
    repo: Path,
) -> bytes:
    """Normalize only documented non-semantic replay variance.

    The permanent preflight records a wall-clock ``created_at`` in plan.json and
    renders the same value as ``Generated:`` in review.md. Stage-2 status also
    records the ephemeral local worktree branch name. Those fields are diagnostic
    runner metadata, not decision-universe authority. Absolute runner repository
    paths may also vary. No other content is normalized.
    """
    result = data
    for value in {str(repo), str(repo.resolve())}:
        if value:
            result = result.replace(value.encode("utf-8"), b"<REPO>")
    if name == STAGE2_STATUS:
        doc = json.loads(result)
        if "branch" in doc:
            doc["branch"] = "<WORKTREE_BRANCH>"
        result = (
            json.dumps(
                doc,
                ensure_ascii=False,
                indent=2,
                sort_keys=True,
            )
            + "\n"
        ).encode("utf-8")
    elif name == STAGE2_PLAN:
        doc = json.loads(result)
        if "created_at" in doc:
            doc["created_at"] = "<GENERATED_AT>"
        result = (
            json.dumps(
                doc,
                ensure_ascii=False,
                indent=2,
                sort_keys=False,
            )
            + "\n"
        ).encode("utf-8")
    elif name == STAGE2_REPORT:
        text = result.decode("utf-8")
        lines = [
            "Generated: <GENERATED_AT>"
            if line.startswith("Generated: ")
            else line
            for line in text.splitlines()
        ]
        result = ("\n".join(lines) + ("\n" if text.endswith("\n") else "")).encode(
            "utf-8"
        )
    return result

def tracked_worktree_state(repo: Path) -> dict[str, str]:
    return {
        "head_sha": git("rev-parse", "HEAD", cwd=repo).stdout.strip(),
        "tree_sha": git("rev-parse", "HEAD^{tree}", cwd=repo).stdout.strip(),
        "status": git(
            "status",
            "--porcelain",
            "--untracked-files=all",
            cwd=repo,
        ).stdout,
    }


def add_existing_onboarding_worktree(
    target_branch: str,
    target_sha: str,
    school_key: str,
    *,
    source_repo: Path = ROOT,
) -> Path:
    actual = remote_head(source_repo, target_branch)
    if actual != target_sha:
        raise Stop(
            "STAGE2_ONBOARDING_HEAD_MISMATCH expected=%s actual=%s"
            % (target_sha, actual or "[missing]")
        )
    git(
        "fetch",
        "--no-tags",
        "origin",
        "+refs/heads/%s:refs/remotes/origin/remote-stage2-target"
        % target_branch,
        cwd=source_repo,
    )
    fetched = git(
        "rev-parse",
        "refs/remotes/origin/remote-stage2-target",
        cwd=source_repo,
    ).stdout.strip()
    if fetched != target_sha:
        raise Stop("STAGE2_ONBOARDING_FETCH_MISMATCH")
    path = Path(tempfile.mkdtemp(prefix="remote-stage2-%s-" % school_key))
    shutil.rmtree(path)
    local_branch = "remote-stage2-census/%s-%s" % (school_key, target_sha[:12])
    git(
        "worktree",
        "add",
        "-b",
        local_branch,
        str(path),
        target_sha,
        cwd=source_repo,
    )
    configure_git(path)
    state = tracked_worktree_state(path)
    if state["head_sha"] != target_sha:
        raise Stop("STAGE2_WORKTREE_HEAD_MISMATCH")
    if state["status"]:
        raise Stop("STAGE2_WORKTREE_NOT_CLEAN")
    return path


def _school_package_hash(
    commit_sha: str,
    school_key: str,
    name: str,
    *,
    source_repo: Path,
) -> str:
    return sha256_bytes(
        git_show_bytes(
            commit_sha,
            "schools/%s/%s" % (school_key, name),
            cwd=source_repo,
        )
    )


def _verify_opponent_display_target_authority(
    request: dict[str, Any],
    control_commit: str,
    *,
    phase0_target_sha: str,
    package_hashes: dict[str, str],
    phase0_successor: dict[str, Any],
    phase0_writeahead: dict[str, Any],
    integration: dict[str, Any],
    phase0_preview: dict[str, Any] | None,
    source_repo: Path,
) -> dict[str, Any]:
    ref = request.get("stage2_opponent_display_successor")
    if not isinstance(ref, dict):
        raise Stop("STAGE2_OPPONENT_DISPLAY_SUCCESSOR_REFERENCE_REQUIRED")

    successor_bytes = git_show_bytes(
        control_commit,
        str(ref.get("path") or ""),
        cwd=source_repo,
    )
    if sha256_bytes(successor_bytes) != ref.get("sha256"):
        raise Stop("STAGE2_OPPONENT_DISPLAY_SUCCESSOR_HASH_MISMATCH")
    successor = json.loads(successor_bytes)
    if successor.get("kind") != "REMOTE_IMPLEMENTATION_STAGE2_OPPONENT_DISPLAY_SUCCESSOR":
        raise Stop("STAGE2_OPPONENT_DISPLAY_SUCCESSOR_KIND_MISMATCH")
    if successor.get("operation") != "STAGE2_OPPONENT_DISPLAY_NORMALIZE":
        raise Stop("STAGE2_OPPONENT_DISPLAY_SUCCESSOR_OPERATION_MISMATCH")
    if successor.get("school_key") != request["school_key"]:
        raise Stop("STAGE2_OPPONENT_DISPLAY_SUCCESSOR_SCHOOL_MISMATCH")
    if successor.get("target_branch") != request["target_branch"]:
        raise Stop("STAGE2_OPPONENT_DISPLAY_SUCCESSOR_BRANCH_MISMATCH")
    if successor.get("expected_target_predecessor_sha") != phase0_target_sha:
        raise Stop("STAGE2_OPPONENT_DISPLAY_SUCCESSOR_PREDECESSOR_MISMATCH")
    if successor.get("prepared_parent_sha") != phase0_target_sha:
        raise Stop("STAGE2_OPPONENT_DISPLAY_PREPARED_PARENT_MISMATCH")
    if successor.get("actual_published_target_sha") != request["target_sha"]:
        raise Stop("STAGE2_OPPONENT_DISPLAY_SUCCESSOR_TARGET_MISMATCH")
    if successor.get("prepared_commit_sha") != request["target_sha"]:
        raise Stop("STAGE2_OPPONENT_DISPLAY_PREPARED_COMMIT_MISMATCH")
    recovered = (
        successor.get("publication_cas") == "RECOVERY_ADOPTION_EXACT_MATCH"
        and successor.get("recovery_classification") == "PUBLISHED_NOT_FINALIZED"
        and bool(successor.get("recovery_request_id"))
    )
    if successor.get("publication_cas") != "EXISTING_REF_CAS_PASS" and not recovered:
        raise Stop("STAGE2_OPPONENT_DISPLAY_PUBLICATION_CAS_MISMATCH")
    if successor.get("repository_validation") != "PASS":
        raise Stop("STAGE2_OPPONENT_DISPLAY_SUCCESSOR_NOT_VALIDATED")
    if successor.get("final_transaction_state") != "COMPLETE":
        raise Stop("STAGE2_OPPONENT_DISPLAY_SUCCESSOR_NOT_COMPLETE")
    if successor.get("integration_freeze_sha256") != request["integration_freeze_sha256"]:
        raise Stop("STAGE2_OPPONENT_DISPLAY_SUCCESSOR_FREEZE_MISMATCH")
    if successor.get("semantic_snapshot_sha256") != request["semantic_snapshot_sha256"]:
        raise Stop("STAGE2_OPPONENT_DISPLAY_SUCCESSOR_SEMANTIC_MISMATCH")

    for label in ("semantic_drift_before", "semantic_drift_after"):
        drift = successor.get(label) or {}
        if (
            drift.get("status") != "PASS"
            or list(drift.get("changes") or [])
            or drift.get("baseline_sha256") != request["semantic_snapshot_sha256"]
            or drift.get("current_sha256") != request["semantic_snapshot_sha256"]
        ):
            raise Stop(
                "STAGE2_OPPONENT_DISPLAY_SUCCESSOR_%s_MISMATCH"
                % label.upper()
            )

    allowed_paths = {
        "schools/%s/%s" % (request["school_key"], name)
        for name in OPPONENT_DISPLAY_PACKAGE_FILES
    }
    changed_paths = list(successor.get("changed_paths") or [])
    if not changed_paths or not set(changed_paths).issubset(allowed_paths):
        raise Stop("STAGE2_OPPONENT_DISPLAY_CHANGED_PATHS_INVALID")
    changed_hashes = successor.get("changed_file_sha256") or {}
    if set(changed_hashes) != set(changed_paths):
        raise Stop("STAGE2_OPPONENT_DISPLAY_CHANGED_HASH_SET_MISMATCH")

    parents = git(
        "show",
        "-s",
        "--format=%P",
        request["target_sha"],
        cwd=source_repo,
    ).stdout.strip().split()
    if parents != [phase0_target_sha]:
        raise Stop("STAGE2_OPPONENT_DISPLAY_GIT_PARENT_MISMATCH")
    actual_diff = sorted(
        line.strip()
        for line in git(
            "diff",
            "--name-only",
            phase0_target_sha,
            request["target_sha"],
            cwd=source_repo,
        ).stdout.splitlines()
        if line.strip()
    )
    if actual_diff != sorted(changed_paths):
        raise Stop("STAGE2_OPPONENT_DISPLAY_GIT_DIFF_MISMATCH")

    actual_tree = git(
        "rev-parse",
        request["target_sha"] + "^{tree}",
        cwd=source_repo,
    ).stdout.strip()
    if successor.get("prepared_tree_sha") != actual_tree:
        raise Stop("STAGE2_OPPONENT_DISPLAY_PREPARED_TREE_MISMATCH")

    writeahead_path = str(successor.get("writeahead_manifest_path") or "")
    writeahead_sha = str(successor.get("writeahead_manifest_sha256") or "")
    if not writeahead_path or not writeahead_sha:
        raise Stop("STAGE2_OPPONENT_DISPLAY_WRITEAHEAD_REFERENCE_MISSING")
    writeahead_bytes = git_show_bytes(
        control_commit,
        writeahead_path,
        cwd=source_repo,
    )
    if sha256_bytes(writeahead_bytes) != writeahead_sha:
        raise Stop("STAGE2_OPPONENT_DISPLAY_WRITEAHEAD_HASH_MISMATCH")
    writeahead = json.loads(writeahead_bytes)
    if writeahead.get("kind") != "REMOTE_IMPLEMENTATION_WRITEAHEAD":
        raise Stop("STAGE2_OPPONENT_DISPLAY_WRITEAHEAD_KIND_MISMATCH")
    if writeahead.get("operation") != "STAGE2_OPPONENT_DISPLAY_NORMALIZE":
        raise Stop("STAGE2_OPPONENT_DISPLAY_WRITEAHEAD_OPERATION_MISMATCH")
    if writeahead.get("school_key") != request["school_key"]:
        raise Stop("STAGE2_OPPONENT_DISPLAY_WRITEAHEAD_SCHOOL_MISMATCH")
    if writeahead.get("target_branch") != request["target_branch"]:
        raise Stop("STAGE2_OPPONENT_DISPLAY_WRITEAHEAD_BRANCH_MISMATCH")
    if writeahead.get("expected_target_predecessor_sha") != phase0_target_sha:
        raise Stop("STAGE2_OPPONENT_DISPLAY_WRITEAHEAD_PREDECESSOR_MISMATCH")
    if writeahead.get("prepared_parent_sha") != phase0_target_sha:
        raise Stop("STAGE2_OPPONENT_DISPLAY_WRITEAHEAD_PARENT_MISMATCH")
    if writeahead.get("prepared_commit_sha") != request["target_sha"]:
        raise Stop("STAGE2_OPPONENT_DISPLAY_WRITEAHEAD_TARGET_MISMATCH")
    if writeahead.get("prepared_tree_sha") != actual_tree:
        raise Stop("STAGE2_OPPONENT_DISPLAY_WRITEAHEAD_TREE_MISMATCH")
    if list(writeahead.get("changed_paths") or []) != changed_paths:
        raise Stop("STAGE2_OPPONENT_DISPLAY_WRITEAHEAD_PATH_MISMATCH")
    if (writeahead.get("changed_file_sha256") or {}) != changed_hashes:
        raise Stop("STAGE2_OPPONENT_DISPLAY_WRITEAHEAD_FILE_HASH_MISMATCH")
    if set(writeahead.get("allowed_paths") or []) != allowed_paths:
        raise Stop("STAGE2_OPPONENT_DISPLAY_WRITEAHEAD_ALLOWED_PATH_MISMATCH")
    if writeahead.get("integration_freeze_sha256") != request["integration_freeze_sha256"]:
        raise Stop("STAGE2_OPPONENT_DISPLAY_WRITEAHEAD_FREEZE_MISMATCH")
    if writeahead.get("semantic_snapshot_sha256") != request["semantic_snapshot_sha256"]:
        raise Stop("STAGE2_OPPONENT_DISPLAY_WRITEAHEAD_SEMANTIC_MISMATCH")

    proof_sha = str(successor.get("field_level_proof_sha256") or "")
    if not proof_sha or writeahead.get("field_level_proof_sha256") != proof_sha:
        raise Stop("STAGE2_OPPONENT_DISPLAY_FIELD_PROOF_BINDING_MISMATCH")
    proof_path = (Path(writeahead_path).parent / "field-level-proof.json").as_posix()
    proof_bytes = git_show_bytes(control_commit, proof_path, cwd=source_repo)
    if sha256_bytes(proof_bytes) != proof_sha:
        raise Stop("STAGE2_OPPONENT_DISPLAY_FIELD_PROOF_HASH_MISMATCH")
    if (writeahead.get("sidecars") or {}).get("field-level-proof.json") != proof_sha:
        raise Stop("STAGE2_OPPONENT_DISPLAY_FIELD_PROOF_SIDECAR_MISMATCH")
    proof = json.loads(proof_bytes)
    if proof.get("school_key") != request["school_key"]:
        raise Stop("STAGE2_OPPONENT_DISPLAY_FIELD_PROOF_SCHOOL_MISMATCH")
    if set(proof.get("allowed_paths") or []) != allowed_paths:
        raise Stop("STAGE2_OPPONENT_DISPLAY_FIELD_PROOF_ALLOWED_PATH_MISMATCH")
    for field in (
        "literal_evidence_changes",
        "opponent_key_changes",
        "source_game_non_name_field_changes",
    ):
        if int(proof.get(field, -1)) != 0:
            raise Stop(
                "STAGE2_OPPONENT_DISPLAY_FIELD_PROOF_NONREPRESENTATIONAL:%s"
                % field
            )
    blocker_keys = sorted(str(x) for x in successor.get("expected_blocker_keys") or [])
    if not blocker_keys:
        raise Stop("STAGE2_OPPONENT_DISPLAY_BLOCKER_KEYS_MISSING")
    if sorted(str(x) for x in proof.get("opponent_changed_keys") or []) != blocker_keys:
        raise Stop("STAGE2_OPPONENT_DISPLAY_FIELD_PROOF_OPPONENT_KEYS_MISMATCH")
    source_changed_keys = sorted(
        str(x) for x in proof.get("source_game_changed_keys") or []
    )
    unexpected_source_keys = sorted(set(source_changed_keys) - set(blocker_keys))
    if unexpected_source_keys:
        raise Stop("STAGE2_OPPONENT_DISPLAY_FIELD_PROOF_SOURCE_KEYS_MISMATCH")
    source_row_count = int(proof.get("source_game_normalized_name_row_count", -1))
    if source_row_count != int(
        successor.get("source_game_normalized_name_row_count", -2)
    ):
        raise Stop("STAGE2_OPPONENT_DISPLAY_FIELD_PROOF_ROW_COUNT_MISMATCH")
    if source_row_count == 0 and source_changed_keys:
        raise Stop("STAGE2_OPPONENT_DISPLAY_FIELD_PROOF_SOURCE_KEYS_WITH_ZERO_ROWS")
    if source_row_count > 0 and not source_changed_keys:
        raise Stop("STAGE2_OPPONENT_DISPLAY_FIELD_PROOF_SOURCE_KEYS_MISSING")

    verification_path = (
        ".remote-implementation/verifications/%s/%s/"
        "stage2-opponent-display-verification.json"
        % (request["school_key"], successor.get("request_id"))
    )
    verification_bytes = git_show_bytes(
        control_commit,
        verification_path,
        cwd=source_repo,
    )
    verification = json.loads(verification_bytes)
    if verification.get("kind") != "REMOTE_IMPLEMENTATION_STAGE2_OPPONENT_DISPLAY_VERIFICATION":
        raise Stop("STAGE2_OPPONENT_DISPLAY_VERIFICATION_KIND_MISMATCH")
    bindings = {
        "request_id": successor.get("request_id"),
        "school_key": request["school_key"],
        "target_branch": request["target_branch"],
        "target_predecessor_sha": phase0_target_sha,
        "target_sha": request["target_sha"],
        "target_tree_sha": actual_tree,
        "integration_freeze_sha256": request["integration_freeze_sha256"],
        "semantic_snapshot_sha256": request["semantic_snapshot_sha256"],
        "field_level_proof_sha256": proof_sha,
        "normalization_report_sha256": successor.get("normalization_report_sha256"),
        "protected_main_sha": successor.get("protected_main_sha"),
    }
    for field, expected in bindings.items():
        if verification.get(field) != expected:
            raise Stop(
                "STAGE2_OPPONENT_DISPLAY_VERIFICATION_BINDING_MISMATCH:%s"
                % field
            )
    if sorted(verification.get("changed_paths") or []) != sorted(changed_paths):
        raise Stop("STAGE2_OPPONENT_DISPLAY_VERIFICATION_PATH_MISMATCH")
    if sorted(verification.get("expected_blocker_keys") or []) != blocker_keys:
        raise Stop("STAGE2_OPPONENT_DISPLAY_VERIFICATION_BLOCKER_MISMATCH")
    if verification.get("semantic_drift") != "PASS":
        raise Stop("STAGE2_OPPONENT_DISPLAY_VERIFICATION_SEMANTIC_MISMATCH")
    if verification.get("tracked_stage2_mutation") != "NONE":
        raise Stop("STAGE2_OPPONENT_DISPLAY_VERIFICATION_MUTATION_MISMATCH")
    if verification.get("remote_stage2_opponent_display_equivalence") != "PASS":
        raise Stop("STAGE2_OPPONENT_DISPLAY_VERIFICATION_NOT_PASS")
    if recovered:
        recovery_path = (
            ".remote-implementation/recoveries/%s/%s/recovery-manifest.json"
            % (request["school_key"], successor["recovery_request_id"])
        )
        recovery = json.loads(git_show_bytes(control_commit, recovery_path, cwd=source_repo))
        for field, expected in {
            "recovered_request_id": successor["request_id"],
            "lock_commit": successor["global_lock_commit"],
            "actual_target_sha": request["target_sha"],
            "mutation_classification": "PUBLISHED_NOT_FINALIZED",
            "protected_main_sha": successor["protected_main_sha"],
        }.items():
            if recovery.get(field) != expected:
                raise Stop("STAGE2_OPPONENT_DISPLAY_RECOVERY_BINDING_MISMATCH:" + field)
        if successor.get("recovery_tooling_advance") is not None:
            from remote_implementation_io import verify_display_recovery_tooling_advance
            advance = verify_display_recovery_tooling_advance(
                source_repo, writeahead["protected_main_sha"], successor["protected_main_sha"],
            )
            if (
                successor["recovery_tooling_advance"] != advance
                or recovery.get("recovery_tooling_advance") != advance
                or verification.get("recovery_tooling_advance") != advance
                or successor.get("transaction_protected_main_sha") != writeahead["protected_main_sha"]
                or verification.get("transaction_protected_main_sha") != writeahead["protected_main_sha"]
            ):
                raise Stop("STAGE2_OPPONENT_DISPLAY_RECOVERY_ADVANCE_MISMATCH")

    for path, expected in changed_hashes.items():
        actual = sha256_bytes(
            git_show_bytes(request["target_sha"], path, cwd=source_repo)
        )
        if actual != expected:
            raise Stop(
                "STAGE2_OPPONENT_DISPLAY_CHANGED_FILE_HASH_MISMATCH:%s"
                % path
            )

    changed_names = {
        Path(path).name
        for path in changed_paths
        if path.startswith("schools/%s/" % request["school_key"])
    }
    for name in REQUIRED_PACKAGE_FILES:
        actual = _school_package_hash(
            request["target_sha"],
            request["school_key"],
            name,
            source_repo=source_repo,
        )
        if name in changed_names:
            expected = changed_hashes.get(
                "schools/%s/%s" % (request["school_key"], name)
            )
            if not expected or actual != expected:
                raise Stop(
                    "STAGE2_OPPONENT_DISPLAY_PACKAGE_HASH_MISMATCH:%s" % name
                )
            continue

        expected = package_hashes.get(name)
        try:
            _verify_phase0_package_member(
                name=name,
                expected=expected,
                actual=actual,
                school_key=request["school_key"],
                successor=phase0_successor,
                writeahead=phase0_writeahead,
                integration=integration,
                phase0_preview=phase0_preview,
            )
        except Stop as exc:
            message = str(exc)
            if message.startswith("STAGE2_PHASE0_"):
                raise Stop(
                    "STAGE2_OPPONENT_DISPLAY_" + message[len("STAGE2_PHASE0_"):]
                ) from exc
            raise

    return {
        "successor": successor,
        "successor_bytes": successor_bytes,
        "writeahead": writeahead,
        "writeahead_bytes": writeahead_bytes,
        "field_level_proof": proof,
        "field_level_proof_bytes": proof_bytes,
        "verification": verification,
        "verification_bytes": verification_bytes,
        "verification_path": verification_path,
    }



def _verify_post_publication_correction_authority(
    request: dict[str, Any],
    control_commit: str,
    *,
    source_repo: Path = ROOT,
) -> dict[str, Any]:
    """Authenticate a correction Integration Freeze instead of Phase 0 authority."""
    ref = request.get("correction_integration_freeze") or {}
    path = str(ref.get("path") or "")
    expected_sha = str(ref.get("sha256") or "")
    if not path or not expected_sha:
        raise Stop("STAGE2_CORRECTION_FREEZE_REFERENCE_MISSING")
    freeze_bytes = git_show_bytes(control_commit, path, cwd=source_repo)
    if sha256_bytes(freeze_bytes) != expected_sha:
        raise Stop("STAGE2_CORRECTION_FREEZE_HASH_MISMATCH")
    if expected_sha != request.get("integration_freeze_sha256"):
        raise Stop("STAGE2_CORRECTION_FREEZE_REQUEST_BINDING_MISMATCH")
    try:
        integration = json.loads(freeze_bytes)
    except (TypeError, ValueError) as exc:
        raise Stop("STAGE2_CORRECTION_FREEZE_JSON_INVALID") from exc

    school = request["school_key"]
    target_branch = request["target_branch"]
    target_sha = request["target_sha"]
    if target_branch != f"data/{school}-correction":
        raise Stop("STAGE2_CORRECTION_TARGET_BRANCH_INVALID")
    if integration.get("workflow_kind") != "POST_PUBLICATION_CORRECTION":
        raise Stop("STAGE2_CORRECTION_WORKFLOW_KIND_MISMATCH")
    if integration.get("status") != "INTEGRATION_FROZEN":
        raise Stop("STAGE2_CORRECTION_FREEZE_STATUS_MISMATCH")
    if integration.get("school_key") != school:
        raise Stop("STAGE2_CORRECTION_FREEZE_SCHOOL_MISMATCH")
    semantic = (integration.get("source_game_semantic_guard") or {}).get(
        "snapshot_sha256"
    )
    if semantic != request.get("semantic_snapshot_sha256"):
        raise Stop("STAGE2_CORRECTION_FREEZE_SEMANTIC_MISMATCH")
    pre_semantic = (integration.get("pre_correction_source_semantic_guard") or {}).get(
        "snapshot_sha256"
    )
    if not isinstance(pre_semantic, str) or len(pre_semantic) != 64:
        raise Stop("STAGE2_CORRECTION_PRE_SEMANTIC_MISSING")
    correction_ids = integration.get("correction_source_game_ids")
    if not isinstance(correction_ids, list):
        raise Stop("STAGE2_CORRECTION_SOURCE_IDS_MISSING")
    correction_mode = str(integration.get("correction_mode") or "")
    correction_members = integration.get("correction_package_members")
    package_only = correction_mode == "PACKAGE_ONLY_FIELD"
    if package_only:
        if correction_ids:
            raise Stop("STAGE2_PACKAGE_ONLY_SOURCE_IDS_PRESENT")
        if correction_members != ["conferences.csv"]:
            raise Stop("STAGE2_PACKAGE_ONLY_MEMBERS_INVALID")
        if pre_semantic != semantic:
            raise Stop("STAGE2_PACKAGE_ONLY_SEMANTIC_DRIFT")
    elif not correction_ids:
        raise Stop("STAGE2_CORRECTION_SOURCE_IDS_MISSING")

    origin_main = str(integration.get("origin_main_sha") or "")
    integration_base = str(integration.get("integration_base_sha") or "")
    if not origin_main or integration_base != origin_main:
        raise Stop("STAGE2_CORRECTION_INTEGRATION_BASE_MISMATCH")
    git(
        "fetch",
        "--no-tags",
        "origin",
        "+refs/heads/%s:refs/remotes/origin/remote-stage2-correction-authority"
        % target_branch,
        cwd=source_repo,
    )
    fetched_target = git(
        "rev-parse",
        "refs/remotes/origin/remote-stage2-correction-authority",
        cwd=source_repo,
    ).stdout.strip()
    if fetched_target != target_sha:
        raise Stop("STAGE2_CORRECTION_TARGET_FETCH_MISMATCH")

    current_main = request["expected_protected_main_sha"]
    if git(
        "merge-base", "--is-ancestor", origin_main, current_main,
        cwd=source_repo, check=False,
    ).returncode != 0:
        raise Stop("STAGE2_CORRECTION_CURRENT_MAIN_NOT_DESCENDANT")
    if git(
        "merge-base", "--is-ancestor", origin_main, target_sha,
        cwd=source_repo, check=False,
    ).returncode != 0:
        raise Stop("STAGE2_CORRECTION_TARGET_NOT_DESCENDANT_OF_BASE")

    package_hashes = integration.get("package_member_sha256") or {}
    for name in REQUIRED_PACKAGE_FILES:
        expected = package_hashes.get(name)
        actual = _school_package_hash(
            target_sha,
            school,
            name,
            source_repo=source_repo,
        )
        if not expected or actual != expected:
            raise Stop("STAGE2_CORRECTION_PACKAGE_HASH_MISMATCH:%s" % name)

    return {
        "freeze_bytes": freeze_bytes,
        "freeze_path": path,
        "phase0_target_sha": target_sha,
        "phase0_protected_main_sha": origin_main,
        "target_authority_kind": "POST_PUBLICATION_CORRECTION",
        "opponent_display_authority": None,
        "correction_integration_freeze_path": path,
        "correction_integration_freeze_sha256": expected_sha,
        "correction_origin_main_sha": origin_main,
    }



def _verify_current_main_refresh_target_authority(
    request: dict[str, Any],
    control_commit: str,
    *,
    source_repo: Path,
) -> dict[str, Any]:
    ref = request.get("stage2_current_main_refresh_successor")
    if not isinstance(ref, dict):
        raise Stop("STAGE2_REFRESH_SUCCESSOR_REFERENCE_REQUIRED")
    data = git_show_bytes(
        control_commit,
        str(ref.get("path") or ""),
        cwd=source_repo,
    )
    if sha256_bytes(data) != ref.get("sha256"):
        raise Stop("STAGE2_REFRESH_SUCCESSOR_HASH_MISMATCH")
    successor = json.loads(data)
    if (
        successor.get("kind")
        != "REMOTE_IMPLEMENTATION_STAGE2_CURRENT_MAIN_REFRESH_SUCCESSOR"
    ):
        raise Stop("STAGE2_REFRESH_SUCCESSOR_KIND_MISMATCH")
    if successor.get("operation") != "STAGE2_CURRENT_MAIN_REFRESH":
        raise Stop("STAGE2_REFRESH_SUCCESSOR_OPERATION_MISMATCH")
    if successor.get("school_key") != request["school_key"]:
        raise Stop("STAGE2_REFRESH_SUCCESSOR_SCHOOL_MISMATCH")
    if successor.get("target_branch") != request["target_branch"]:
        raise Stop("STAGE2_REFRESH_SUCCESSOR_BRANCH_MISMATCH")
    if successor.get("actual_published_target_sha") != request["target_sha"]:
        raise Stop("STAGE2_REFRESH_SUCCESSOR_TARGET_MISMATCH")
    if successor.get("prepared_commit_sha") != request["target_sha"]:
        raise Stop("STAGE2_REFRESH_SUCCESSOR_PREPARED_MISMATCH")
    if successor.get("integration_freeze_sha256") != request["integration_freeze_sha256"]:
        raise Stop("STAGE2_REFRESH_SUCCESSOR_FREEZE_MISMATCH")
    if successor.get("semantic_snapshot_sha256") != request["semantic_snapshot_sha256"]:
        raise Stop("STAGE2_REFRESH_SUCCESSOR_SEMANTIC_MISMATCH")
    if successor.get("repository_validation") != "PASS":
        raise Stop("STAGE2_REFRESH_SUCCESSOR_NOT_VALIDATED")
    if successor.get("final_transaction_state") != "COMPLETE":
        raise Stop("STAGE2_REFRESH_SUCCESSOR_NOT_COMPLETE")
    if successor.get("publication_cas") != "EXISTING_REF_CAS_PASS":
        raise Stop("STAGE2_REFRESH_PUBLICATION_CAS_MISMATCH")

    predecessor = str(successor.get("expected_target_predecessor_sha") or "")
    if not predecessor:
        raise Stop("STAGE2_REFRESH_SUCCESSOR_PREDECESSOR_MISSING")
    prior_request = dict(request)
    prior_request["target_sha"] = predecessor
    prior_path = str(successor.get("prior_refresh_successor_path") or "")
    prior_sha = str(successor.get("prior_refresh_successor_sha256") or "")
    if prior_path or prior_sha:
        if not prior_path or not prior_sha:
            raise Stop("STAGE2_REFRESH_PRIOR_REFRESH_REFERENCE_INCOMPLETE")
        prior_request["stage2_current_main_refresh_successor"] = {
            "path": prior_path,
            "sha256": prior_sha,
        }
    else:
        prior_request.pop("stage2_current_main_refresh_successor", None)
    prior = verify_phase0_authority(
        prior_request,
        control_commit,
        source_repo=source_repo,
    )
    if (
        successor.get("predecessor_authority_kind")
        != prior.get("target_authority_kind")
    ):
        raise Stop("STAGE2_REFRESH_PRIOR_AUTHORITY_KIND_MISMATCH")

    refresh_main = str(successor.get("protected_main_sha") or "")
    if git(
        "merge-base", "--is-ancestor", refresh_main,
        request["expected_protected_main_sha"],
        cwd=source_repo, check=False,
    ).returncode != 0:
        raise Stop("STAGE2_REFRESH_CURRENT_MAIN_NOT_DESCENDANT")

    git(
        "fetch",
        "--no-tags",
        "origin",
        request["target_sha"],
        cwd=source_repo,
    )
    parents = git(
        "show", "-s", "--format=%P", request["target_sha"],
        cwd=source_repo,
    ).stdout.strip().split()
    if parents != [predecessor, refresh_main]:
        raise Stop("STAGE2_REFRESH_SUCCESSOR_GIT_PARENTS_MISMATCH")
    actual_tree = git(
        "rev-parse", request["target_sha"] + "^{tree}",
        cwd=source_repo,
    ).stdout.strip()
    if successor.get("prepared_tree_sha") != actual_tree:
        raise Stop("STAGE2_REFRESH_SUCCESSOR_TREE_MISMATCH")

    verification_path = (
        ".remote-implementation/verifications/%s/%s/"
        "stage2-current-main-refresh-verification.json"
        % (request["school_key"], successor.get("request_id"))
    )
    verification_bytes = git_show_bytes(
        control_commit,
        verification_path,
        cwd=source_repo,
    )
    verification = json.loads(verification_bytes)
    if (
        verification.get("kind")
        != "REMOTE_IMPLEMENTATION_STAGE2_CURRENT_MAIN_REFRESH_VERIFICATION"
        or verification.get("request_id") != successor.get("request_id")
        or verification.get("target_sha") != request["target_sha"]
        or verification.get("target_branch") != request["target_branch"]
        or verification.get("remote_stage2_current_main_refresh_equivalence")
        != "PASS"
    ):
        raise Stop("STAGE2_REFRESH_VERIFICATION_NOT_PASS")

    package_hashes = successor.get("package_member_sha256") or {}
    for name in REQUIRED_PACKAGE_FILES:
        expected = package_hashes.get(name)
        actual = _school_package_hash(
            request["target_sha"],
            request["school_key"],
            name,
            source_repo=source_repo,
        )
        if not expected or actual != expected:
            raise Stop("STAGE2_REFRESH_PACKAGE_HASH_MISMATCH:%s" % name)

    result = dict(prior)
    result.update(
        {
            "phase0_target_sha": request["target_sha"],
            "phase0_protected_main_sha": refresh_main,
            "target_authority_kind": "STAGE2_CURRENT_MAIN_REFRESH_SUCCESSOR",
            "current_main_refresh_authority": {
                "successor": successor,
                "successor_bytes": data,
                "verification": verification,
                "verification_bytes": verification_bytes,
                "verification_path": verification_path,
            },
        }
    )
    return result


def _verify_safe_global_venue_reuse(
    *,
    school_key: str,
    actual: str,
    successor: dict[str, Any],
    integration: dict[str, Any],
    phase0_preview: dict[str, Any] | None,
) -> None:
    """Authenticate a Phase 0 venues.csv delta caused only by safe global reuse."""
    if not isinstance(phase0_preview, dict):
        raise Stop("STAGE2_PHASE0_VENUE_RECONCILIATION_BINDING_MISSING")

    if phase0_preview.get("kind") != "ALL_HISTORY_EXPANSION_PHASE0_DISPOSABLE_PREVIEW":
        raise Stop("STAGE2_PHASE0_SAFE_VENUE_REUSE_PREVIEW_KIND_MISMATCH")
    if phase0_preview.get("status") != "DISPOSABLE_ONLY_NOT_PUBLISHED":
        raise Stop("STAGE2_PHASE0_SAFE_VENUE_REUSE_PREVIEW_STATUS_MISMATCH")
    if phase0_preview.get("school_key") != school_key:
        raise Stop("STAGE2_PHASE0_SAFE_VENUE_REUSE_PREVIEW_SCHOOL_MISMATCH")
    if (
        phase0_preview.get("integration_freeze_sha256")
        != successor.get("integration_freeze_sha256")
    ):
        raise Stop("STAGE2_PHASE0_SAFE_VENUE_REUSE_PREVIEW_FREEZE_MISMATCH")
    if (
        phase0_preview.get("protected_main_sha")
        != successor.get("protected_main_sha")
    ):
        raise Stop("STAGE2_PHASE0_SAFE_VENUE_REUSE_PREVIEW_MAIN_MISMATCH")
    if str(phase0_preview.get("venue_reconciliation_sha256") or ""):
        raise Stop("STAGE2_PHASE0_SAFE_VENUE_REUSE_PREVIEW_RECONCILIATION_PRESENT")

    reconciliation = integration.get("global_venue_reconciliation")
    if not isinstance(reconciliation, dict):
        raise Stop("STAGE2_PHASE0_SAFE_VENUE_REUSE_AUTHORITY_MISSING")
    counts = reconciliation.get("counts")
    if not isinstance(counts, dict):
        counts = reconciliation

    reconciliation_census = integration.get("venue_reconciliation_census")
    if (
        not isinstance(reconciliation_census, dict)
        or int(reconciliation_census.get("blocker_count", -1)) != 0
    ):
        raise Stop("STAGE2_PHASE0_SAFE_VENUE_REUSE_AUTHORITY_MISSING")
    classification_counts = reconciliation_census.get("classification_counts")
    if not isinstance(classification_counts, dict):
        raise Stop("STAGE2_PHASE0_SAFE_VENUE_REUSE_COUNTS_INVALID")
    # Stage 1 global venue counts cover both inherited-support extensions
    # and NEW_SUPPLEMENTAL support.  Phase 0 rebases only the supplemental
    # rows.  Keep both populations accounted for rather than equating them.
    venue_support_actions = integration.get("venue_support_actions")
    if venue_support_actions is not None and not isinstance(venue_support_actions, dict):
        raise Stop("STAGE2_PHASE0_SAFE_VENUE_REUSE_COUNTS_INVALID")

    try:
        relationship_counts = verify_relationship_preview_counts(integration, phase0_preview)
        inherited_reuse_count = (
            sum(int(venue_support_actions.get(k, 0)) for k in (
                "REUSE_INHERITED", "EXTEND_INHERITED",
            ))
            if venue_support_actions is not None else 0
        )
        if relationship_counts is not None:
            inherited_reuse_count = relationship_counts["inherited_reuse_support_count"]
        expected_supplemental_count = (
            int(venue_support_actions.get("NEW_SUPPLEMENTAL", -1))
            if venue_support_actions is not None else None
        )
        reuse_count = int(counts.get("REUSE_REGISTERED_GLOBAL_VENUE", -1))
        new_count = int(counts.get("NEW_GLOBAL_VENUE_REGISTRATION_REQUIRED", -1))
        blocker_count = int(counts.get("GLOBAL_VENUE_IDENTITY_REVIEW_BLOCKER", -1))
        # Integration Freeze serializes a sparse Counter: an omitted class
        # means zero, not missing authority.  Nonzero classes remain
        # independently checked against global totals, supplemental support,
        # the exact census rows, and Phase 0 preview evidence below.
        classified_reuse_count = int(
            classification_counts.get("SAFE_REPRESENTATION_REUSE", 0)
        )
        classified_new_count = int(
            classification_counts.get("NEW_GLOBAL_IDENTITY", 0)
        )
        rebased_count = int(phase0_preview.get("rebased_venue_mapping_count", -1))
        supplemental_rebased = int(
            phase0_preview.get("supplemental_venue_rows_rebased", -1)
        )
        global_registration_count = int(
            phase0_preview.get("global_venue_registration_count", -1)
        )
    except (TypeError, ValueError) as exc:
        raise Stop("STAGE2_PHASE0_SAFE_VENUE_REUSE_COUNTS_INVALID") from exc

    total_count = classified_reuse_count + classified_new_count
    new_global = list(phase0_preview.get("new_global_venue_ids_and_keys") or [])
    if (
        reuse_count < 0
        or new_count < 0
        or inherited_reuse_count < 0
        or total_count <= 0
        or blocker_count != 0
        or reuse_count != classified_reuse_count + inherited_reuse_count
        or classified_new_count != new_count
        or (
            expected_supplemental_count is not None
            and expected_supplemental_count != total_count
        )
        or rebased_count != total_count
        or supplemental_rebased != total_count
        or global_registration_count != new_count
        or len(new_global) != new_count
    ):
        raise Stop("STAGE2_PHASE0_SAFE_VENUE_REUSE_COUNTS_MISMATCH")

    new_by_key: dict[str, str] = {}
    for item in new_global:
        if not isinstance(item, dict):
            raise Stop("STAGE2_PHASE0_SAFE_VENUE_REUSE_NEW_REGISTRATION_INVALID")
        venue_id = str(item.get("venue_id") or "")
        venue_key = str(item.get("venue_key") or "")
        if not venue_id or not venue_key or venue_key in new_by_key:
            raise Stop("STAGE2_PHASE0_SAFE_VENUE_REUSE_NEW_REGISTRATION_INVALID")
        new_by_key[venue_key] = venue_id

    census = phase0_preview.get("venue_identity_census")
    if (
        not isinstance(census, dict)
        or census.get("status") != "PASS"
        or int(census.get("blocker_count", -1)) != 0
        or int(census.get("new_support_count", -1)) != total_count
    ):
        raise Stop("STAGE2_PHASE0_SAFE_VENUE_REUSE_CENSUS_NOT_CLEAN")
    rows = census.get("rows")
    reconciliation_rows = reconciliation_census.get("rows")
    if (
        not isinstance(rows, list)
        or len(rows) != total_count
        or not isinstance(reconciliation_rows, list)
        or len(reconciliation_rows) != total_count
    ):
        raise Stop("STAGE2_PHASE0_SAFE_VENUE_REUSE_ROW_COUNT_MISMATCH")

    preview_by_key: dict[str, dict[str, Any]] = {}
    for row in rows:
        if not isinstance(row, dict) or row.get("registration_safe") is not True:
            raise Stop("STAGE2_PHASE0_SAFE_VENUE_REUSE_ROW_NOT_SAFE")
        venue_key = str(row.get("venue_key") or "")
        if not venue_key or venue_key in preview_by_key:
            raise Stop("STAGE2_PHASE0_SAFE_VENUE_REUSE_IDENTITY_MISMATCH")
        preview_by_key[venue_key] = row

    seen_new_keys: set[str] = set()
    seen_reuse = 0
    seen_new = 0
    for row in reconciliation_rows:
        if not isinstance(row, dict):
            raise Stop("STAGE2_PHASE0_SAFE_VENUE_REUSE_IDENTITY_MISMATCH")
        venue_key = str(row.get("venue_key") or "")
        preview_row = preview_by_key.get(venue_key)
        if preview_row is None:
            raise Stop("STAGE2_PHASE0_SAFE_VENUE_REUSE_IDENTITY_MISMATCH")
        classification = str(row.get("classification") or "")
        if classification == "SAFE_REPRESENTATION_REUSE":
            seen_reuse += 1
            reuse_id = str(row.get("target_venue_id") or "")
            target_key = str(row.get("target_venue_key") or "")
            preview_reuse_id = str(preview_row.get("existing_key_reuse_id") or "")
            candidates = [
                str(value)
                for value in preview_row.get("possible_existing_global_ids") or []
            ]
            if (
                not reuse_id
                or target_key != venue_key
                or preview_reuse_id != reuse_id
                or reuse_id not in candidates
                or venue_key in new_by_key
            ):
                raise Stop("STAGE2_PHASE0_SAFE_VENUE_REUSE_IDENTITY_MISMATCH")
        elif classification == "NEW_GLOBAL_IDENTITY":
            seen_new += 1
            if (
                str(preview_row.get("existing_key_reuse_id") or "")
                or venue_key not in new_by_key
            ):
                raise Stop("STAGE2_PHASE0_SAFE_VENUE_REUSE_IDENTITY_MISMATCH")
            seen_new_keys.add(venue_key)
        else:
            raise Stop("STAGE2_PHASE0_SAFE_VENUE_REUSE_IDENTITY_MISMATCH")

    if (
        seen_reuse != classified_reuse_count
        or seen_new != classified_new_count
        or seen_new_keys != set(new_by_key)
    ):
        raise Stop("STAGE2_PHASE0_SAFE_VENUE_REUSE_IDENTITY_MISMATCH")

    preview_hash = (
        phase0_preview.get("six_file_preview_sha256") or {}
    ).get("venues.csv")
    if preview_hash != actual:
        raise Stop("STAGE2_PHASE0_SAFE_VENUE_REUSE_FINAL_HASH_MISMATCH")


def _verify_phase0_package_member(
    *,
    name: str,
    expected: str,
    actual: str,
    school_key: str,
    successor: dict[str, Any],
    writeahead: dict[str, Any],
    integration: dict[str, Any],
    phase0_preview: dict[str, Any] | None = None,
) -> None:
    """Authenticate one Phase 0 school-package member.

    Ordinary Phase 0 requires the Integration Freeze member to remain byte-identical
    in the published successor. Expansion Phase 0 may legitimately canonicalize only
    venues.csv when an exact explicit venue reconciliation was already authenticated
    and carried through durable write-ahead/successor authority. In that one case,
    require both the original candidate member hash and the exact final school-file
    hash to be independently bound; never infer a representation change from content.
    """
    if not expected:
        raise Stop("STAGE2_PHASE0_PACKAGE_HASH_MISSING:%s" % name)
    if name == "venues.csv":
        try:
            relationship_counts = verify_relationship_preview_counts(integration, phase0_preview)
        except (ValueError, KeyError, TypeError) as exc:
            raise Stop(f"STAGE2_PHASE0_RELATIONSHIP_PREVIEW_INVALID:{exc}") from exc
        if relationship_counts is not None:
            if (successor.get("operation") != "EXPANSION_PHASE0"
                    or writeahead.get("operation") != "EXPANSION_PHASE0"
                    or phase0_preview.get("kind") != "ALL_HISTORY_EXPANSION_PHASE0_DISPOSABLE_PREVIEW"
                    or phase0_preview.get("status") != "DISPOSABLE_ONLY_NOT_PUBLISHED"
                    or phase0_preview.get("school_key") != school_key
                    or phase0_preview.get("integration_freeze_sha256") != successor.get("integration_freeze_sha256")
                    or phase0_preview.get("protected_main_sha") != successor.get("protected_main_sha")
                    or (phase0_preview.get("six_file_preview_sha256") or {}).get(name) != actual):
                raise Stop("STAGE2_PHASE0_RELATIONSHIP_PREVIEW_AUTHORITY_MISMATCH")
    if actual == expected:
        return
    if name != "venues.csv":
        raise Stop("STAGE2_PHASE0_PACKAGE_HASH_MISMATCH:%s" % name)
    if (
        successor.get("operation") != "EXPANSION_PHASE0"
        or writeahead.get("operation") != "EXPANSION_PHASE0"
    ):
        raise Stop("STAGE2_PHASE0_PACKAGE_HASH_MISMATCH:%s" % name)

    reconciliation_sha = str(integration.get("venue_reconciliation_sha256") or "")
    if reconciliation_sha:
        if (
            successor.get("venue_reconciliation_sha256") != reconciliation_sha
            or writeahead.get("venue_reconciliation_sha256") != reconciliation_sha
        ):
            raise Stop("STAGE2_PHASE0_VENUE_RECONCILIATION_BINDING_MISMATCH")
        census = integration.get("venue_reconciliation_census")
        if not isinstance(census, dict) or census.get("blocker_count") != 0:
            raise Stop("STAGE2_PHASE0_VENUE_RECONCILIATION_NOT_CLEAN")
    else:
        _verify_safe_global_venue_reuse(
            school_key=school_key,
            actual=actual,
            successor=successor,
            integration=integration,
            phase0_preview=phase0_preview,
        )
    if (
        (writeahead.get("package_member_sha256") or {}).get(name)
        != expected
    ):
        raise Stop("STAGE2_PHASE0_SOURCE_PACKAGE_HASH_MISMATCH:%s" % name)

    school_path = "schools/%s/%s" % (school_key, name)
    successor_changed = successor.get("changed_file_sha256") or {}
    writeahead_changed = writeahead.get("changed_file_sha256") or {}
    if (
        school_path not in set(successor.get("changed_paths") or [])
        or school_path not in set(writeahead.get("changed_paths") or [])
        or successor_changed.get(school_path) != actual
        or writeahead_changed.get(school_path) != actual
    ):
        raise Stop("STAGE2_PHASE0_RECONCILED_PACKAGE_HASH_MISMATCH:%s" % name)


def _verify_refresh_then_display_target_authority(
    request: dict[str, Any],
    control_commit: str,
    *,
    source_repo: Path,
) -> dict[str, Any]:
    display_ref = request.get("stage2_opponent_display_successor")
    if not isinstance(display_ref, dict):
        raise Stop("STAGE2_OPPONENT_DISPLAY_SUCCESSOR_REFERENCE_REQUIRED")

    display_bytes = git_show_bytes(
        control_commit,
        str(display_ref.get("path") or ""),
        cwd=source_repo,
    )
    if sha256_bytes(display_bytes) != display_ref.get("sha256"):
        raise Stop("STAGE2_OPPONENT_DISPLAY_SUCCESSOR_HASH_MISMATCH")
    display_successor = json.loads(display_bytes)
    display_predecessor = str(
        display_successor.get("expected_target_predecessor_sha") or ""
    )
    if not display_predecessor:
        raise Stop("STAGE2_OPPONENT_DISPLAY_SUCCESSOR_PREDECESSOR_MISSING")

    refresh_request = dict(request)
    refresh_request["target_sha"] = display_predecessor
    refresh_request.pop("stage2_opponent_display_successor", None)
    prior = _verify_current_main_refresh_target_authority(
        refresh_request,
        control_commit,
        source_repo=source_repo,
    )

    refresh_authority = prior.get("current_main_refresh_authority") or {}
    refresh_successor = refresh_authority.get("successor") or {}
    package_hashes = refresh_successor.get("package_member_sha256") or {}
    if any(not package_hashes.get(name) for name in REQUIRED_PACKAGE_FILES):
        raise Stop("STAGE2_REFRESH_PACKAGE_HASHES_MISSING")

    display_authority = _verify_opponent_display_target_authority(
        request,
        control_commit,
        phase0_target_sha=display_predecessor,
        package_hashes=package_hashes,
        phase0_successor=prior["successor"],
        phase0_writeahead=prior["writeahead"],
        integration=json.loads(prior["freeze_bytes"]),
        phase0_preview=prior.get("phase0_preview"),
        source_repo=source_repo,
    )
    result = dict(prior)
    result.update(
        {
            "phase0_target_sha": request["target_sha"],
            "phase0_protected_main_sha": (
                display_authority["successor"].get("protected_main_sha")
                or prior.get("phase0_protected_main_sha")
            ),
            "target_authority_kind": "STAGE2_OPPONENT_DISPLAY_SUCCESSOR",
            "opponent_display_authority": display_authority,
        }
    )
    return result


def _current_refresh_successor_targets_request(
    request: dict[str, Any],
    control_commit: str,
    *,
    source_repo: Path,
) -> bool:
    ref = request.get("stage2_current_main_refresh_successor")
    if not isinstance(ref, dict):
        raise Stop("STAGE2_REFRESH_SUCCESSOR_REFERENCE_REQUIRED")
    data = git_show_bytes(
        control_commit,
        str(ref.get("path") or ""),
        cwd=source_repo,
    )
    if sha256_bytes(data) != ref.get("sha256"):
        raise Stop("STAGE2_REFRESH_SUCCESSOR_HASH_MISMATCH")
    successor = json.loads(data)
    return (
        str(successor.get("actual_published_target_sha") or "")
        == str(request.get("target_sha") or "")
    )


def verify_phase0_authority(
    request: dict[str, Any],
    control_commit: str,
    *,
    source_repo: Path = ROOT,
) -> dict[str, Any]:
    if request.get("stage2_current_main_refresh_successor") is not None:
        if (
            request.get("stage2_opponent_display_successor") is not None
            and not _current_refresh_successor_targets_request(
                request,
                control_commit,
                source_repo=source_repo,
            )
        ):
            return _verify_refresh_then_display_target_authority(
                request,
                control_commit,
                source_repo=source_repo,
            )
        return _verify_current_main_refresh_target_authority(
            request,
            control_commit,
            source_repo=source_repo,
        )
    if request.get("correction_integration_freeze") is not None:
        return _verify_post_publication_correction_authority(
            request,
            control_commit,
            source_repo=source_repo,
        )

    successor_ref = request["phase0_successor"]
    successor_bytes = git_show_bytes(control_commit, successor_ref["path"], cwd=source_repo)
    if sha256_bytes(successor_bytes) != successor_ref["sha256"]:
        raise Stop("STAGE2_PHASE0_SUCCESSOR_HASH_MISMATCH")
    successor = json.loads(successor_bytes)
    if successor.get("kind") != "REMOTE_IMPLEMENTATION_SUCCESSOR":
        raise Stop("STAGE2_PHASE0_SUCCESSOR_KIND_MISMATCH")
    if successor.get("school_key") != request["school_key"]:
        raise Stop("STAGE2_PHASE0_SUCCESSOR_SCHOOL_MISMATCH")
    if successor.get("target_branch") != request["target_branch"]:
        raise Stop("STAGE2_PHASE0_SUCCESSOR_BRANCH_MISMATCH")
    phase0_target_sha = str(successor.get("actual_published_target_sha") or "")
    if not phase0_target_sha or successor.get("prepared_commit_sha") != phase0_target_sha:
        raise Stop("STAGE2_PHASE0_SUCCESSOR_TARGET_MISMATCH")
    if successor.get("integration_freeze_sha256") != request["integration_freeze_sha256"]:
        raise Stop("STAGE2_PHASE0_INTEGRATION_FREEZE_MISMATCH")
    if successor.get("semantic_snapshot_sha256") != request["semantic_snapshot_sha256"]:
        raise Stop("STAGE2_PHASE0_SEMANTIC_SNAPSHOT_MISMATCH")
    if successor.get("repository_validation") != "PASS":
        raise Stop("STAGE2_PHASE0_SUCCESSOR_NOT_VALIDATED")
    if successor.get("final_transaction_state") != "COMPLETE":
        raise Stop("STAGE2_PHASE0_SUCCESSOR_NOT_COMPLETE")

    writeahead_path = str(successor.get("writeahead_manifest_path") or "")
    writeahead_sha = str(successor.get("writeahead_manifest_sha256") or "")
    if not writeahead_path or not writeahead_sha:
        raise Stop("STAGE2_PHASE0_WRITEAHEAD_REFERENCE_MISSING")
    writeahead_bytes = git_show_bytes(control_commit, writeahead_path, cwd=source_repo)
    if sha256_bytes(writeahead_bytes) != writeahead_sha:
        raise Stop("STAGE2_PHASE0_WRITEAHEAD_HASH_MISMATCH")
    writeahead = json.loads(writeahead_bytes)
    if writeahead.get("kind") != "REMOTE_IMPLEMENTATION_WRITEAHEAD":
        raise Stop("STAGE2_PHASE0_WRITEAHEAD_KIND_MISMATCH")
    if writeahead.get("school_key") != request["school_key"]:
        raise Stop("STAGE2_PHASE0_WRITEAHEAD_SCHOOL_MISMATCH")
    if writeahead.get("target_branch") != request["target_branch"]:
        raise Stop("STAGE2_PHASE0_WRITEAHEAD_BRANCH_MISMATCH")
    if writeahead.get("prepared_commit_sha") != phase0_target_sha:
        raise Stop("STAGE2_PHASE0_WRITEAHEAD_TARGET_MISMATCH")
    if writeahead.get("integration_freeze_sha256") != request["integration_freeze_sha256"]:
        raise Stop("STAGE2_PHASE0_WRITEAHEAD_FREEZE_MISMATCH")
    if writeahead.get("semantic_snapshot_sha256") != request["semantic_snapshot_sha256"]:
        raise Stop("STAGE2_PHASE0_WRITEAHEAD_SEMANTIC_MISMATCH")

    freeze_path = (
        Path(writeahead_path).parent / "integration-freeze.json"
    ).as_posix()
    freeze_bytes = git_show_bytes(control_commit, freeze_path, cwd=source_repo)
    sidecar_hash = (writeahead.get("sidecars") or {}).get("integration-freeze.json")
    if sidecar_hash != request["integration_freeze_sha256"]:
        raise Stop("STAGE2_PHASE0_FREEZE_SIDECAR_BINDING_MISMATCH")
    if sha256_bytes(freeze_bytes) != request["integration_freeze_sha256"]:
        raise Stop("STAGE2_PHASE0_FREEZE_BYTES_MISMATCH")
    integration = json.loads(freeze_bytes)
    if integration.get("status") != "INTEGRATION_FROZEN":
        raise Stop("STAGE2_INTEGRATION_FREEZE_STATUS_MISMATCH")
    if integration.get("school_key") != request["school_key"]:
        raise Stop("STAGE2_INTEGRATION_FREEZE_SCHOOL_MISMATCH")
    semantic = (integration.get("source_game_semantic_guard") or {}).get(
        "snapshot_sha256"
    )
    if semantic != request["semantic_snapshot_sha256"]:
        raise Stop("STAGE2_INTEGRATION_FREEZE_SEMANTIC_MISMATCH")

    phase0_preview: dict[str, Any] | None = None
    preview_sha = str((writeahead.get("sidecars") or {}).get("phase0-preview.json") or "")
    if preview_sha:
        preview_path = (
            Path(writeahead_path).parent / "phase0-preview.json"
        ).as_posix()
        preview_bytes = git_show_bytes(
            control_commit,
            preview_path,
            cwd=source_repo,
        )
        if sha256_bytes(preview_bytes) != preview_sha:
            raise Stop("STAGE2_PHASE0_PREVIEW_SIDECAR_HASH_MISMATCH")
        try:
            phase0_preview = json.loads(preview_bytes)
        except (TypeError, ValueError) as exc:
            raise Stop("STAGE2_PHASE0_PREVIEW_SIDECAR_JSON_INVALID") from exc

    package_hashes = integration.get("package_member_sha256") or {}
    for name in REQUIRED_PACKAGE_FILES:
        expected = package_hashes.get(name)
        actual = _school_package_hash(
            phase0_target_sha,
            request["school_key"],
            name,
            source_repo=source_repo,
        )
        _verify_phase0_package_member(
            name=name,
            expected=expected,
            actual=actual,
            school_key=request["school_key"],
            successor=successor,
            writeahead=writeahead,
            integration=integration,
            phase0_preview=phase0_preview,
        )

    # Only the exact fresh-verified two-field registered-key exception may
    # interpose between the original Phase 0 successor and a display-only
    # successor. No generic key rebase or unverified school mutation is accepted.
    registered_key_rebase_authority: dict[str, Any] | None = None
    effective_predecessor_sha = phase0_target_sha
    if request.get("stage2_current_program_key_rebase_successor") is not None:
        from remote_implementation_stage2_key_rebase import (
            verify_registered_key_successor,
        )
        registered_key_rebase_authority = verify_registered_key_successor(
            request, control_commit, phase0_sha=phase0_target_sha,
            source_repo=source_repo,
        )
        effective_predecessor_sha = registered_key_rebase_authority["target_sha"]

    display_authority: dict[str, Any] | None = None
    if request["target_sha"] == effective_predecessor_sha:
        if request.get("stage2_opponent_display_successor") is not None:
            raise Stop("STAGE2_OPPONENT_DISPLAY_SUCCESSOR_NOT_APPLICABLE")
        target_authority_kind = (
            "STAGE2_REGISTERED_KEY_REBASE_SUCCESSOR"
            if registered_key_rebase_authority else "PHASE0_SUCCESSOR"
        )
    else:
        display_authority = _verify_opponent_display_target_authority(
            request,
            control_commit,
            phase0_target_sha=effective_predecessor_sha,
            package_hashes=package_hashes,
            phase0_successor=successor,
            phase0_writeahead=writeahead,
            integration=integration,
            phase0_preview=phase0_preview,
            source_repo=source_repo,
        )
        target_authority_kind = "STAGE2_OPPONENT_DISPLAY_SUCCESSOR"

    return {
        "successor": successor,
        "successor_bytes": successor_bytes,
        "writeahead": writeahead,
        "writeahead_bytes": writeahead_bytes,
        "freeze_bytes": freeze_bytes,
        "freeze_path": freeze_path,
        "phase0_preview": phase0_preview,
        "phase0_preview_bytes": authenticated_chronology_preview_bytes(
            control_commit, writeahead_path, writeahead, freeze_bytes, source_repo=source_repo),
        "phase0_target_sha": phase0_target_sha,
        "phase0_protected_main_sha": successor.get("protected_main_sha"),
        "target_authority_kind": target_authority_kind,
        "opponent_display_authority": display_authority,
        "registered_key_rebase_authority": registered_key_rebase_authority,
    }


def authenticated_chronology_preview_bytes(control_commit, writeahead_path, writeahead,
                                          freeze_bytes, *, source_repo=ROOT):
    """Read revised preview bytes from an already hash-authenticated write-ahead."""
    from home_chronology_publication_authority import validate_expansion_preview_binding
    freeze = json.loads(freeze_bytes)
    if "venue_relationship_contract" not in freeze:
        return None
    expected = (writeahead.get("sidecars") or {}).get("phase0-preview.json")
    if not isinstance(expected, str) or not expected:
        raise Stop("STAGE2_CHRONOLOGY_PREVIEW_SIDECAR_MISSING")
    path = (Path(writeahead_path).parent / "phase0-preview.json").as_posix()
    raw = git_show_bytes(control_commit, path, cwd=source_repo)
    if sha256_bytes(raw) != expected:
        raise Stop("STAGE2_CHRONOLOGY_PREVIEW_SIDECAR_HASH_MISMATCH")
    try:
        validate_expansion_preview_binding(freeze_bytes, raw, school_key=freeze["school_key"])
    except (ValueError, TypeError, KeyError, IndexError) as exc:
        raise Stop(f"STAGE2_CHRONOLOGY_PREVIEW_BINDING_INVALID:{exc}") from exc
    return raw


def restore_integration_freeze(
    repo: Path,
    school_key: str,
    freeze_bytes: bytes,
    *,
    phase0_preview_bytes: bytes | None = None,
) -> Path:
    path = repo / ".onboarding" / school_key / "integration-freeze.json"
    freeze = json.loads(freeze_bytes)
    if "venue_relationship_contract" in freeze:
        if phase0_preview_bytes is None:
            raise Stop("STAGE2_CHRONOLOGY_PREVIEW_TRANSPORT_MISSING")
        from home_chronology_publication_authority import expansion_seal_authority
        try:
            expansion_seal_authority(repo, school_key, freeze_bytes, phase0_preview_bytes)
        except (ValueError, TypeError, KeyError, IndexError, OSError) as exc:
            raise Stop(f"STAGE2_CHRONOLOGY_PREVIEW_TRANSPORT_INVALID:{exc}") from exc
    elif phase0_preview_bytes is not None:
        raise Stop("STAGE2_UNEXPECTED_CHRONOLOGY_PREVIEW_TRANSPORT")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(freeze_bytes)
    if phase0_preview_bytes is not None:
        path.with_name("phase0-preview.json").write_bytes(phase0_preview_bytes)
    return path


def stage2_artifact_hashes(
    repo: Path,
    school_key: str,
) -> tuple[dict[str, str], dict[str, str]]:
    directory = repo / ".onboarding" / school_key
    raw: dict[str, str] = {}
    normalized: dict[str, str] = {}
    for name in STAGE2_ARTIFACT_NAMES:
        path = directory / name
        if not path.is_file():
            continue
        data = path.read_bytes()
        raw[name] = sha256_bytes(data)
        normalized[name] = sha256_bytes(
            normalize_artifact_bytes(name, data, repo)
        )
    return raw, normalized


def run_stage2_census_tool(
    repo: Path,
    school_key: str,
    freeze_bytes: bytes,
    diag: Path,
    *,
    tool_repo: Path | None = None,
    historical_game_type_challenge_path: Path | None = None,
    phase0_preview_bytes: bytes | None = None,
) -> dict[str, Any]:
    restore_integration_freeze(repo, school_key, freeze_bytes, phase0_preview_bytes=phase0_preview_bytes)
    before = tracked_worktree_state(repo)
    if before["status"]:
        raise Stop("STAGE2_TRACKED_STATE_DIRTY_BEFORE_RUN")

    runtime_repo = (tool_repo or RUNTIME_ROOT).resolve()
    tool_path = runtime_repo / "tools/implementation_stage2.py"
    if not tool_path.is_file():
        raise Stop("STAGE2_RUNTIME_TOOL_MISSING:%s" % tool_path)
    cmd = [
        sys.executable,
        str(tool_path),
        school_key,
        "--repo",
        str(repo),
    ]
    if historical_game_type_challenge_path is not None:
        cmd.extend([
            "--historical-game-type-challenge",
            str(historical_game_type_challenge_path),
        ])
    cp = run(cmd, cwd=runtime_repo, check=False)
    diag.mkdir(parents=True, exist_ok=True)
    (diag / "stage2-census.log").write_text(cp.stdout, encoding="utf-8")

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

    status_path = (
        repo
        / ".onboarding"
        / school_key
        / STAGE2_STATUS
    )
    if not status_path.is_file():
        raise Stop("PERMANENT_STAGE2_STATUS_ARTIFACT_MISSING")
    status = json.loads(status_path.read_text(encoding="utf-8"))
    stage2_status = str(status.get("status") or "")
    if stage2_status not in STAGE2_ALLOWED_STATUSES:
        raise Stop("PERMANENT_STAGE2_STATUS_UNSUPPORTED:%s" % stage2_status)
    if stage2_status == "CAPABILITY_CENSUS_READY" and cp.returncode != 0:
        raise Stop("PERMANENT_STAGE2_READY_EXIT_CODE_MISMATCH")
    if stage2_status == "BLOCKED" and cp.returncode == 0:
        raise Stop("PERMANENT_STAGE2_BLOCKED_EXIT_CODE_MISMATCH")

    raw_hashes, normalized_hashes = stage2_artifact_hashes(repo, school_key)
    if STAGE2_STATUS not in raw_hashes:
        raise Stop("PERMANENT_STAGE2_STATUS_ARTIFACT_MISSING")
    capability = status.get("capability_census") or {}
    if capability.get("path") and STAGE2_CENSUS not in raw_hashes:
        raise Stop("PERMANENT_STAGE2_CAPABILITY_CENSUS_MISSING")
    if stage2_status == "CAPABILITY_CENSUS_READY":
        for name in STAGE2_ARTIFACT_NAMES:
            if name not in raw_hashes:
                raise Stop("PERMANENT_STAGE2_READY_ARTIFACT_MISSING:%s" % name)

    census_doc: dict[str, Any] | None = None
    census_path = repo / ".onboarding" / school_key / STAGE2_CENSUS
    if census_path.is_file():
        census_doc = json.loads(census_path.read_text(encoding="utf-8"))

    return {
        "command": (
            ["python", "tools/implementation_stage2.py", school_key]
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
        "artifact_sha256": raw_hashes,
        "artifact_normalized_sha256": normalized_hashes,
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
