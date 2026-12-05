"""Local-only dual boundary for an explicitly approved unpublished NIT supersession.

This module neither authorizes historical changes nor publishes refs. Callers
must authenticate the owner packet, old remote apply chain, fresh corrected
permanent apply, and complete semantic delta before entering the guarded runner
transaction. The ordinary sealed-apply and release boundaries stay unchanged.
"""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

from remote_implementation_io import git, git_show_bytes, sha256_bytes, Stop
from remote_implementation_stage2_apply import verify_prepared_sealed_apply
from postseason_classification_review import literal_nit_evidence


def require(ok: bool, reason: str) -> None:
    if not ok:
        raise Stop("UNPUBLISHED_SEAL_SUPERSESSION:" + reason)


def decision_index(plan: dict[str, Any]) -> dict[str, dict[str, Any]]:
    rows = plan.get("decisions")
    require(isinstance(rows, list), "DECISION_LIST_REQUIRED")
    result = {}
    for row in rows:
        require(isinstance(row, dict), "DECISION_ROW_INVALID")
        key = row.get("decision_id")
        require(isinstance(key, str) and bool(key) and key not in result,
                "DECISION_ID_INVALID_OR_DUPLICATE")
        result[key] = row
    return result


def verify_supplemental_decisions(
    school_key: str,
    original_approved: dict[str, Any],
    corrected_approved: dict[str, Any],
    corrections: list[dict[str, Any]],
) -> dict[str, Any]:
    """Require exact carried sealed rows and only the explicitly approved literal NIT rows."""
    old_hash = original_approved.get("approved_plan_hash")
    new_hash = corrected_approved.get("approved_plan_hash")
    require(all(isinstance(x, str) and re.fullmatch(r"[0-9a-f]{64}", x)
                for x in (old_hash, new_hash)) and old_hash != new_hash,
            "DISTINCT_SEALS_REQUIRED")
    require(original_approved.get("school_key") == corrected_approved.get("school_key") == school_key,
            "SCHOOL_MISMATCH")
    require(original_approved.get("approval", {}).get("approved_by") ==
            corrected_approved.get("approval", {}).get("approved_by") == "project-owner",
            "OWNER_SEALS_REQUIRED")
    require(isinstance(corrections, list) and bool(corrections), "CORRECTIONS_REQUIRED")
    expected = decision_index({"decisions": corrections})
    source_ids = {x.get("source_game_id") for x in corrections}
    game_ids = {x.get("sealed_canonical_game_id") for x in corrections}
    require(len(source_ids) == len(game_ids) == len(expected)
            and all(isinstance(x, str) and x for x in source_ids)
            and all(isinstance(x, str) and re.fullmatch(r"CBBG-[0-9]+", x) for x in game_ids),
            "CORRECTION_IDENTITIES_INVALID")
    old = decision_index(original_approved)
    new = decision_index(corrected_approved)
    require(new.keys() - old.keys() == expected.keys() and old.keys() <= new.keys(),
            "DECISION_POPULATION_CHANGED")
    require(all(new[k] == v for k, v in old.items()), "ORIGINAL_DECISION_CHANGED")
    for key, spec in expected.items():
        row = new[key]
        frozen = row.get("frozen_source_row")
        require(
            spec.get("prior") == "POSTSEASON" and spec.get("proposed") == "NIT"
            and spec.get("action") == "APPLY_POSTSEASON_CLASSIFICATION_PATCH"
            and spec.get("source_patch") == {"curated_game_type": "NIT"}
            and key == "POSTSEASON-CLASSIFICATION-" + spec["source_game_id"]
            and row.get("category") == "postseason_classification"
            and row.get("source_game_id") == spec["source_game_id"]
            and row.get("source_value") == "POSTSEASON"
            and row.get("proposed_game_type") == "NIT"
            and row.get("literal_nit_challenge") is True
            and row.get("historical_game_type_challenge") is True
            and row.get("planned_identity_status") == "NEW_GAME"
            and row.get("allowed_actions") == ["APPLY_POSTSEASON_CLASSIFICATION_PATCH"]
            and row.get("decision") == spec["action"]
            and row.get("source_patch") == spec["source_patch"]
            and row.get("canonical_patch") == {}
            and row.get("venue_relationship_patch") == {}
            and isinstance(frozen, dict) and literal_nit_evidence(frozen)
            and frozen.get("source_game_id") == spec["source_game_id"]
            and frozen.get("source_program_key") == school_key
            and frozen.get("game_date") == spec.get("date")
            and frozen.get("normalized_opponent_key") == spec.get("opponent")
            and frozen.get("raw_text") == spec.get("raw_text"),
            "SUPPLEMENTAL_DECISION_WIDENED:" + key,
        )
    return {
        "original_approved_plan_hash": old_hash,
        "corrected_approved_plan_hash": new_hash,
        "preserved_decision_count": len(old),
        "supplemental_decision_ids": sorted(expected),
    }


def parents(repo: Path, sha: str) -> list[str]:
    require(isinstance(sha, str) and re.fullmatch(r"[0-9a-f]{40}", sha), "INVALID_COMMIT_SHA")
    row = git("rev-list", "--parents", "-n", "1", sha, cwd=repo).stdout.strip().split()
    require(bool(row) and row[0] == sha, "COMMIT_IDENTITY_MISMATCH")
    return row[1:]


def verify_apply_boundary(
    repo: Path,
    *,
    school_key: str,
    predecessor_sha: str,
    applied_sha: str,
    proof: dict[str, Any],
    approved_bytes: bytes,
) -> dict[str, Any]:
    """Verify the ordinary P->G or P->S apply without changing its manifest."""
    require(parents(repo, applied_sha) == [predecessor_sha], "APPLY_PARENT_MISMATCH")
    approved = json.loads(approved_bytes)
    seal = approved.get("approved_plan_hash")
    require(approved.get("school_key") == school_key and isinstance(seal, str)
            and re.fullmatch(r"[0-9a-f]{64}", seal), "ARCHIVE_SEAL_INVALID")
    manifest = proof.get("release_manifest", {})
    require(manifest.get("school_key") == school_key
            and manifest.get("approved_plan_hash") == seal
            and manifest.get("base_commit") == predecessor_sha
            and manifest.get("changed_paths") == proof.get("changed_paths")
            and proof.get("prepared_commit_sha") == applied_sha
            and proof.get("prepared_parent_sha") == predecessor_sha,
            "APPLY_MANIFEST_BINDING_MISMATCH")
    paths = proof["changed_paths"]
    require(isinstance(paths, list) and bool(paths) and len(set(paths)) == len(paths)
            and set(proof["changed_file_sha256"]) | set(proof["deleted_paths"]) == set(paths)
            and not set(proof["changed_file_sha256"]) & set(proof["deleted_paths"]),
            "APPLY_PATH_SCOPE_INVALID")
    archive = f"data/reconciliation/onboarding-decisions/{school_key}-{seal[:12]}.json"
    require(archive in proof["changed_file_sha256"]
            and git_show_bytes(applied_sha, archive, cwd=repo) == approved_bytes
            and proof["changed_file_sha256"][archive] == sha256_bytes(approved_bytes),
            "EXACT_SEALED_ARCHIVE_MISMATCH")
    boundary = verify_prepared_sealed_apply(
        repo, predecessor_sha=predecessor_sha, prepared_sha=applied_sha,
        changed_paths=paths, changed_file_sha256=proof["changed_file_sha256"],
        deleted_paths=proof["deleted_paths"],
    )
    require(boundary["prepared_tree_sha"] == proof["prepared_tree_sha"],
            "APPLY_TREE_MISMATCH")
    return {**boundary, "applied_sha": applied_sha, "archive_path": archive,
            "archive_sha256": sha256_bytes(approved_bytes), "approved_plan_hash": seal}


def verify_supersession_envelope(
    repo: Path,
    *,
    predecessor_sha: str,
    original: dict[str, Any],
    corrected: dict[str, Any],
    successor_sha: str,
) -> dict[str, Any]:
    """Prove the published candidate has exact corrected tree and retains both seals in ancestry."""
    g = original["applied_sha"]
    s = corrected["applied_sha"]
    require(g != s and original["approved_plan_hash"] != corrected["approved_plan_hash"],
            "DISTINCT_APPLIES_REQUIRED")
    require(parents(repo, g) == parents(repo, s) == [predecessor_sha],
            "APPLY_PARENT_MISMATCH")
    require(parents(repo, successor_sha) == [g, s], "SUPERSESSION_PARENT_MISMATCH")
    for proof in (original, corrected):
        require(git("rev-parse", proof["applied_sha"] + "^{tree}", cwd=repo).stdout.strip()
                == proof["prepared_tree_sha"], "APPLY_TREE_MISMATCH")
        require(sha256_bytes(git_show_bytes(proof["applied_sha"], proof["archive_path"], cwd=repo))
                == proof["archive_sha256"], "SEALED_ARCHIVE_MISMATCH")
    tree = git("rev-parse", successor_sha + "^{tree}", cwd=repo).stdout.strip()
    require(tree == corrected["prepared_tree_sha"], "SUCCESSOR_TREE_NOT_EXACT_CORRECTED_APPLY")
    require(sha256_bytes(git_show_bytes(successor_sha, corrected["archive_path"], cwd=repo))
            == corrected["archive_sha256"], "CORRECTED_ARCHIVE_MISMATCH")
    # The original archive is retained in G, not installed as a competing
    # active seal in C. The full immutable original commit is a direct parent.
    return {
        "kind": "UNPUBLISHED_SEAL_SUPERSESSION_DUAL_BOUNDARY_V1",
        "preapply_predecessor_sha": predecessor_sha,
        "original_sealed_sha": g,
        "original_sealed_tree_sha": original["prepared_tree_sha"],
        "original_approved_plan_hash": original["approved_plan_hash"],
        "original_archive_path": original["archive_path"],
        "original_archive_sha256": original["archive_sha256"],
        "corrected_apply_sha": s,
        "corrected_apply_tree_sha": corrected["prepared_tree_sha"],
        "corrected_approved_plan_hash": corrected["approved_plan_hash"],
        "corrected_archive_path": corrected["archive_path"],
        "corrected_archive_sha256": corrected["archive_sha256"],
        "successor_sha": successor_sha,
        "successor_tree_sha": tree,
        "successor_parents": [g, s],
        "release_changed_paths": corrected["changed_paths"],
        "original_retained_in_direct_ancestry": True,
        "exact_corrected_tree_equivalence": "PASS",
    }


def prepare_local_envelope(
    repo: Path,
    *,
    predecessor_sha: str,
    original: dict[str, Any],
    corrected: dict[str, Any],
) -> dict[str, Any]:
    """Create only a local Git object; no checkout, ref update, or publication."""
    g, s = original["applied_sha"], corrected["applied_sha"]
    require(g != s and parents(repo, g) == parents(repo, s) == [predecessor_sha],
            "APPLY_PARENT_MISMATCH")
    require(git("rev-parse", s + "^{tree}", cwd=repo).stdout.strip()
            == corrected["prepared_tree_sha"], "CORRECTED_TREE_MISMATCH")
    c = git("commit-tree", corrected["prepared_tree_sha"], "-p", g, "-p", s,
            "-m", "Supersede unpublished sealed application with exact corrected apply",
            cwd=repo).stdout.strip()
    return verify_supersession_envelope(
        repo, predecessor_sha=predecessor_sha, original=original,
        corrected=corrected, successor_sha=c,
    )
