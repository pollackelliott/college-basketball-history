#!/usr/bin/env python3
"""Read-only Gate 1 preparation from a fresh-verified Stage 2 census.

Never choose a historical action, approve a map, seal a plan, or submit a
request. The optional researched map is interpreted by the permanent review
parser on a temporary copy. The existing proposal rehearsal still controls
OWNER_GATE_1_READY.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import re
import sys
import tempfile
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

from implementation_stage2 import _decision_universe_sha256
from onboarding_hardening import fill_review_from_map
from remote_implementation_control import (
    OP_STAGE2_CENSUS, remote_head, request_used, sha256_bytes, validate_control_state,
)
from remote_implementation_io import CONTROL_BRANCH, STATE_PATH, Stop, git_show_bytes

SHA40 = re.compile(r"[0-9a-f]{40}")
SHA64 = re.compile(r"[0-9a-f]{64}")
MAP_OBJECT_KEYS = {
    "identity", "decisions", "basis_by_decision", "defaults",
    "canonical_patch_by_decision", "source_patch_by_decision",
    "venue_relationship_patch_by_decision", "notes_by_decision",
}
MAP_KEYS = MAP_OBJECT_KEYS | {"site_gap_provenance"}
DRAFT_FIELDS = (
    "decision", "resolution_basis", "canonical_patch_json", "source_patch_json",
    "venue_relationship_patch_json", "site_gap_provenance_json", "notes",
)


def require(condition: bool, label: str) -> None:
    if not condition:
        raise Stop("GATE1_PREPARATION_" + label)


def unique_json(raw: bytes) -> Any:
    def pairs(items):
        result = {}
        for key, value in items:
            require(key not in result, "DUPLICATE_JSON_KEY:" + key)
            result[key] = value
        return result
    return json.loads(raw, object_pairs_hook=pairs)


def review_rows(raw: bytes) -> list[dict[str, str]]:
    reader = csv.DictReader(io.StringIO(raw.decode("utf-8-sig"), newline=""))
    fields = reader.fieldnames or []
    require(len(set(fields)) == len(fields) and
            {"decision_id", "category", "allowed_actions", "decision", "resolution_basis"} <= set(fields),
            "REVIEW_SCHEMA_INVALID")
    rows = list(reader)
    require(all(None not in row and all(v is not None for v in row.values()) for row in rows),
            "REVIEW_ROW_INVALID")
    return rows


def index_rows(rows):
    result = {}
    for row in rows:
        did = row.get("decision_id")
        require(isinstance(did, str) and bool(did.strip()) and did not in result,
                "DUPLICATE_OR_MISSING_DECISION_ID")
        result[did] = row
    return result


def read_verified_census(control_repo: Path, commit: str, *, archive_only: bool):
    require(bool(SHA40.fullmatch(commit)), "CONTROL_SHA_INVALID")

    def read(path):
        return git_show_bytes(commit, path, cwd=control_repo)

    state_bytes = read(STATE_PATH.as_posix())
    state = unique_json(state_bytes)
    validate_control_state(state)
    last = state.get("last_operation") or {}
    require(state.get("lifecycle_state") == "IDLE" and
            state.get("transaction_state") == "COMPLETE" and
            state.get("recovery_required") is False and
            last.get("operation") == OP_STAGE2_CENSUS and
            last.get("fresh_runner_verification") == "PASS" and
            last.get("remote_stage2_census_equivalence") == "PASS" and
            last.get("stage2_status") == "CAPABILITY_CENSUS_READY" and
            request_used(state, last["request_id"]), "CENSUS_NOT_READY")
    school, rid = last["school_key"], last["request_id"]
    directory = f".remote-implementation/checkpoints/{school}/{rid}"
    path = directory + "/checkpoint-manifest.json"
    require(last.get("checkpoint_manifest_path") == path, "CHECKPOINT_PATH_MISMATCH")
    raw = read(path)
    require(sha256_bytes(raw) == last.get("checkpoint_manifest_sha256"),
            "CHECKPOINT_HASH_MISMATCH")
    manifest = unique_json(raw)
    for key in ("request_id", "school_key", "protected_main_sha", "target_branch",
                "target_sha", "stage2_status", "decision_universe_sha256", "capability_census_sha256"):
        require(manifest.get(key) == last.get(key), "CHECKPOINT_MISMATCH:" + key)
    require(manifest.get("kind") == "REMOTE_IMPLEMENTATION_STAGE2_CENSUS_CHECKPOINT"
            and manifest.get("capability_census_status") == "CENSUS_CAPTURED"
            and manifest.get("preflight", {}).get("blocker_count") == 0
            and manifest.get("command_exit_code") == 0, "CHECKPOINT_NOT_READY")
    verification_path = (f".remote-implementation/verifications/{school}/{rid}/"
                         "stage2-census-verification.json")
    verification_bytes = read(verification_path)
    verification = unique_json(verification_bytes)
    for key in ("request_id", "school_key", "protected_main_sha", "target_branch",
                "target_sha", "target_tree_sha", "stage2_status", "decision_universe_sha256",
                "integration_freeze_sha256", "semantic_snapshot_sha256",
                "capability_census_status", "artifact_normalized_sha256"):
        require(verification.get(key) == manifest.get(key),
                "VERIFICATION_MISMATCH:" + key)
    require(verification.get("kind") == "REMOTE_IMPLEMENTATION_STAGE2_CENSUS_VERIFICATION"
            and verification.get("remote_stage2_census_equivalence") == "PASS"
            and verification.get("tracked_stage2_mutation") == "NONE",
            "FRESH_VERIFICATION_INVALID")
    hashes = manifest.get("artifact_sha256") or {}
    artifact_names = {"plan.json", "review.csv", "review.md", "implementation-stage2-status.json",
                      "implementation-stage2-capability-census.json"}
    require(set(hashes) == artifact_names and
            set(manifest.get("artifact_normalized_sha256") or {}) == artifact_names,
            "CENSUS_ARTIFACT_SET_MISMATCH")
    artifacts = {}
    for name in sorted(artifact_names):
        value = read(directory + "/" + name)
        require(sha256_bytes(value) == hashes[name], "ARTIFACT_HASH_MISMATCH:" + name)
        artifacts[name] = value
    require(hashes["implementation-stage2-capability-census.json"] ==
            manifest["capability_census_sha256"], "CAPABILITY_CENSUS_HASH_MISMATCH")
    if not archive_only:
        require(remote_head(control_repo, CONTROL_BRANCH) == commit and
                remote_head(control_repo, "main") == last["protected_main_sha"] and
                remote_head(control_repo, last["target_branch"]) == last["target_sha"],
                "LIVE_AUTHORITY_CHANGED")
    return manifest, artifacts, {
        "control_commit": commit, "control_state_sha256": sha256_bytes(state_bytes),
        "checkpoint_manifest_path": path, "checkpoint_manifest_sha256": sha256_bytes(raw),
        "verification_path": verification_path,
        "verification_sha256": sha256_bytes(verification_bytes),
        "archive_only": archive_only,
    }


def prepare_packet(manifest, artifacts, provenance, *, map_bytes=None, map_sha=None):
    plan = unique_json(artifacts["plan.json"])
    require(plan.get("school_key") == manifest["school_key"] and
            plan.get("blockers") == [], "PLAN_NOT_READY")
    require(isinstance(plan.get("decisions"), list), "PLAN_DECISIONS_INVALID")
    decisions = index_rows(plan["decisions"])
    review = index_rows(review_rows(artifacts["review.csv"]))
    require(set(decisions) == set(review), "PLAN_REVIEW_ID_SET_MISMATCH")
    require(len(decisions) == manifest["preflight"]["decision_count"],
            "DECISION_COUNT_MISMATCH")
    require(_decision_universe_sha256(plan) == manifest["decision_universe_sha256"],
            "DECISION_UNIVERSE_HASH_MISMATCH")
    categories = Counter()
    suggestions = Counter()
    groups = defaultdict(list)
    for did, row in decisions.items():
        rr = review[did]
        require(row.get("decision") == "PENDING" and rr.get("decision") == "PENDING"
                and not rr.get("resolution_basis", "").strip(),
                "REVIEW_NOT_UNFILLED:" + did)
        actions = row.get("allowed_actions")
        require(isinstance(actions, list) and bool(actions) and
                all(isinstance(a, str) and a for a in actions) and
                len(set(actions)) == len(actions) and
                rr["allowed_actions"] == " | ".join(actions),
                "ALLOWED_ACTIONS_MISMATCH:" + did)
        for key in ("category", "source_game_id", "field_name", "relevant_evidence",
                    "recommended_action"):
            require(rr.get(key, "") == (row.get(key) or ""), "REVIEW_MISMATCH:" + did + ":" + key)
        categories[row["category"]] += 1
        suggestions[row["recommended_action"]] += 1
        if row.get("source_game_id"):
            group = "SOURCE:" + row["source_game_id"]
        elif row.get("canonical_game_id"):
            group = "CANONICAL:" + row["canonical_game_id"]
        else:
            group = "ADMINISTRATIVE:" + did
        groups[group].append({"decision_id": did, "original_plan_decision": row})

    require(dict(categories) == manifest["preflight"]["decision_categories"],
            "DECISION_CATEGORY_MISMATCH")
    draft = None
    if map_bytes is not None:
        require(isinstance(map_sha, str) and bool(SHA64.fullmatch(map_sha)) and
                sha256_bytes(map_bytes) == map_sha, "MAP_HASH_MISMATCH")
        mapping = unique_json(map_bytes)
        require(isinstance(mapping, dict) and set(mapping) <= MAP_KEYS, "MAP_KEYS_INVALID")
        for key in MAP_OBJECT_KEYS:
            value = mapping.get(key, {})
            require(isinstance(value, dict), "MAP_OBJECT_INVALID:" + key)
            if key == "defaults":
                continue
            allowed = set(decisions)
            if key == "identity":
                allowed = {did for did,row in decisions.items() if row["category"] == "identity"}
                allowed |= {row["source_game_id"] for row in decisions.values()
                            if row["category"] == "identity"}
            require(set(value) <= allowed, "MAP_UNKNOWN_DECISION:" + key)
        # No historical decisions are selected here; the unchanged permanent
        # parser expands the explicitly supplied researched map and its defaults.
        with tempfile.TemporaryDirectory(prefix="gate1-packet-") as tmp:
            review_path = Path(tmp) / "review.csv"
            map_path = Path(tmp) / "map.json"
            review_path.write_bytes(artifacts["review.csv"])
            map_path.write_bytes(map_bytes)
            counts = fill_review_from_map(review_path, map_path)
            filled_bytes = review_path.read_bytes()
            filled = index_rows(review_rows(filled_bytes))
        require(set(filled) == set(decisions) and sum(counts.values()) == len(decisions),
                "FILLED_REVIEW_POPULATION_MISMATCH")
        for group in groups.values():
            for item in group:
                did = item["decision_id"]
                row = filled[did]
                require(row["decision"] in decisions[did]["allowed_actions"] and
                        bool(row["resolution_basis"].strip()), "INVALID_DRAFT_ROW:" + did)
                item["research_map_draft"] = {key: row.get(key, "") for key in DRAFT_FIELDS}
        draft = {"recommendation_map_sha256": map_sha,
                 "filled_review_sha256": sha256_bytes(filled_bytes),
                 "action_counts": dict(sorted(counts.items())),
                 "map_defaults": mapping.get("defaults", {}),
                 "status": "DRAFT_REQUIRES_PERMANENT_PROPOSAL_REHEARSAL"}
    return {
        "schema_version": 1,
        "kind": "READ_ONLY_GATE1_PREPARATION",
        "status": "DRAFT_REQUIRES_PERMANENT_PROPOSAL_REHEARSAL" if draft else "RESEARCH_WORKLIST",
        "owner_approval": False, "live_mutation": "NONE",
        "school_key": manifest["school_key"],
        "protected_main_sha": manifest["protected_main_sha"],
        "target_sha": manifest["target_sha"],
        "integration_freeze_sha256": manifest["integration_freeze_sha256"],
        "semantic_snapshot_sha256": manifest["semantic_snapshot_sha256"],
        "decision_universe_sha256": manifest["decision_universe_sha256"],
        "artifact_sha256": manifest["artifact_sha256"],
        "provenance": provenance,
        "decision_count": len(decisions), "group_count": len(groups),
        "category_counts": dict(sorted(categories.items())),
        "machine_suggestion_counts_not_historical_authority": dict(sorted(suggestions.items())),
        "warnings": plan.get("warnings", []),
        "identity_collision_groups": plan.get("identity_collision_groups", []),
        "identity_cardinality_constraints": plan.get("identity_cardinality_constraints", []),
        "groups": [{"group_key": key, "decisions": sorted(rows, key=lambda x: x["decision_id"])}
                   for key, rows in sorted(groups.items())],
        "recommendation_draft": draft,
        "authority_statement": "Research/organization only. No new historical authority, owner approval, seal or publication.",
    }



def automatic_worklist(control_repo: Path, commit: str):
    """Generate a convenience artifact only at the verified census boundary.

    An honestly blocked verified census has no research-ready packet. Other
    states and stale identities are errors rather than silent skips.
    """
    require(bool(SHA40.fullmatch(commit)), "CONTROL_SHA_INVALID")
    state = unique_json(git_show_bytes(commit, STATE_PATH.as_posix(), cwd=control_repo))
    validate_control_state(state)
    last = state.get("last_operation") or {}
    require(state.get("lifecycle_state") == "IDLE" and
            state.get("transaction_state") == "COMPLETE" and
            state.get("recovery_required") is False and
            last.get("operation") == OP_STAGE2_CENSUS and
            last.get("fresh_runner_verification") == "PASS" and
            last.get("remote_stage2_census_equivalence") == "PASS" and
            request_used(state, last["request_id"]), "AUTOMATIC_CENSUS_NOT_VERIFIED")
    require(remote_head(control_repo, CONTROL_BRANCH) == commit and
            remote_head(control_repo, "main") == last["protected_main_sha"] and
            remote_head(control_repo, last["target_branch"]) == last["target_sha"],
            "LIVE_AUTHORITY_CHANGED")
    if last.get("stage2_status") == "BLOCKED":
        return None
    manifest, artifacts, provenance = read_verified_census(
        control_repo, commit, archive_only=False)
    return prepare_packet(manifest, artifacts, provenance)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--control-repo", type=Path, required=True)
    parser.add_argument("--control-commit", required=True)
    parser.add_argument("--archive-only", action="store_true")
    parser.add_argument("--automatic-worklist", action="store_true")
    parser.add_argument("--map", type=Path)
    parser.add_argument("--map-sha256")
    args = parser.parse_args()
    require(bool(args.map) == bool(args.map_sha256), "MAP_AND_SHA_REQUIRED_TOGETHER")
    if args.automatic_worklist:
        require(not args.archive_only and args.map is None, "AUTOMATIC_MODE_CONFLICT")
        packet = automatic_worklist(args.control_repo.resolve(), args.control_commit)
        if packet is None:
            print("GATE1_WORKLIST_NOT_APPLICABLE_BLOCKED_CENSUS", file=sys.stderr)
            return
        print(json.dumps(packet, sort_keys=True, ensure_ascii=False, indent=2))
        return
    manifest, artifacts, provenance = read_verified_census(
        args.control_repo.resolve(), args.control_commit, archive_only=args.archive_only)
    packet = prepare_packet(manifest, artifacts, provenance,
        map_bytes=args.map.read_bytes() if args.map else None, map_sha=args.map_sha256)
    print(json.dumps(packet, sort_keys=True, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
