"""Fail-closed projection of explicitly approved expansion identity dispositions.

This is a pure validator, not an authorization or ingestion entrypoint. Callers
must authenticate the owner reference and frozen ZIP independently, supply the
exact pre-disposition Stage 1 census and current/approval-main canonical data,
and preserve the complete receipt through Integration Freeze and downstream
sealed application. Deferred claims are evidence, not canonical games.
"""
from __future__ import annotations

import copy
import hashlib
import json
from collections import Counter, defaultdict
from typing import Any, Callable

KIND = "CONTROL_CENTER_OWNER_APPROVED_EXPANSION_IDENTITY_DISPOSITIONS_V1"
APPROVED = "APPROVED_IDENTITY_ONLY"
DEFER = "DEFER_CANONICAL_ADMISSION_AND_PUBLICATION_COUNT"
DEFERRED = "DEFERRED_IDENTITY_CLAIM"
BLOCKED = "IDENTITY_REVIEW_BLOCKER"
REUSE = "REUSE_CANONICAL"
NEW = "PROVISIONAL_NEW_CANONICAL"
FROZEN_FIELDS = {
    "date": "game_date", "team_score": "team_score",
    "opponent_score": "opponent_score", "result": "played_result",
    "site": "curated_site_type", "raw_text": "raw_text",
    "source_page": "source_page",
}


class IdentityDispositionStop(ValueError):
    pass


def require(condition: Any, reason: str) -> None:
    if not condition:
        raise IdentityDispositionStop("EXPANSION_IDENTITY_DISPOSITION:" + reason)


def canonical_bytes(value: Any) -> bytes:
    return (json.dumps(value, sort_keys=True, ensure_ascii=False,
                       separators=(",", ":")) + "\n").encode("utf-8")


def digest(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def unique_index(rows, key):
    result = {}
    for row in rows:
        value = row.get(key)
        require(isinstance(value, str) and bool(value) and value not in result,
                "NONUNIQUE_OR_BLANK:" + key)
        result[value] = row
    return result


def pair_population(rows, school, opponent, season):
    return {cid: row for cid, row in rows.items()
            if row.get("season_label") == season
            and {row.get("team_a_key"), row.get("team_b_key")} == {school, opponent}}


def project_dispositions(
    artifact_bytes: bytes, reference: dict, *,
    school: str, freeze_sha: str, approval_main_sha: str,
    inherited_count: int, frozen_rows: list[dict], effective_rows: list[dict],
    identity: dict, approval_canonical: list[dict], current_canonical: list[dict],
    current_assertions: list[dict], compare_fields: Callable,
) -> tuple[list[dict], dict, dict]:
    """Return admitted rows, complete identity census and evidence-only receipt.

    The separately authenticated reference supplies the exact permitted ID
    partition. An artifact cannot authorize itself. Ordinary unresolved rows
    outside that partition remain hard blockers. No row or canonical data is
    changed in place. This does not provide Owner Gate 1/2 authority.
    """
    require(reference.get("authority_kind") == KIND
            and reference.get("school_key") == school
            and reference.get("freeze_sha256") == freeze_sha
            and reference.get("approval_main_sha") == approval_main_sha
            and reference.get("sha256") == digest(artifact_bytes),
            "AUTHORITY_REFERENCE_MISMATCH")
    packet = json.loads(artifact_bytes)
    require(packet.get("kind") == KIND
            and packet.get("status") == "OWNER_APPROVED_NOT_EXECUTABLE_UNTIL_PERMANENT_VALIDATION"
            and packet.get("school_key") == school
            and packet.get("freeze_sha256") == freeze_sha
            and packet.get("observed_protected_main_sha") == approval_main_sha
            and packet.get("owner_gate_1_approval") is False
            and packet.get("owner_gate_2_approval") is False,
            "PACKET_BINDING_MISMATCH")
    declared = unique_index(packet["rows"], "source_game_id")
    approved = sorted(sid for sid, d in declared.items() if d.get("disposition") == APPROVED)
    deferred = sorted(sid for sid, d in declared.items() if d.get("disposition") == DEFER)
    require(bool(declared) and len(approved) + len(deferred) == len(declared)
            and reference.get("approved_identity_source_ids") == approved
            and reference.get("deferred_source_ids") == deferred,
            "EXACT_AUTHORIZED_PARTITION_MISMATCH")
    original = unique_index(frozen_rows, "source_game_id")
    effective = unique_index(effective_rows, "source_game_id")
    require(set(original) == set(effective), "FROZEN_EFFECTIVE_POPULATION_DRIFT")
    require(set(declared) <= set(original), "UNKNOWN_DISPOSITION_SOURCE")
    expected_counts = {
        "approved_identity_only": len(approved),
        "deferred_claims": len(deferred),
        "original_supplemental_claims": len(original),
        "inherited_source_games": inherited_count,
        "admitted_supplemental_claims": len(original) - len(deferred),
        "admitted_combined_source_games": inherited_count + len(original) - len(deferred),
    }
    require(packet.get("counts") == expected_counts
            and packet.get("source_population") == {
                "frozen": len(original), "inherited": inherited_count},
            "SOURCE_POPULATION_DRIFT")
    result = copy.deepcopy(identity)
    census = unique_index(result["game_rows"], "source_game_id")
    require(set(census) == set(original), "CENSUS_POPULATION_DRIFT")
    require(not result.get("duplicate_canonical_reuse")
            and not result.get("possible_duplicate_supplemental_rows"),
            "PREEXISTING_DUPLICATE")
    before = unique_index(approval_canonical, "canonical_game_id")
    current = unique_index(current_canonical, "canonical_game_id")
    assertions = defaultdict(list)
    for a in current_assertions:
        assertions[(a.get("source_program_key"), a.get("source_game_id"))].append(a)
    assignments = []
    claims = []
    for sid, d in declared.items():
        row, item = original[sid], census[sid]
        opponent, season = d["opponent"], d["season"]
        require(row == effective[sid], "DISPOSITION_SOURCE_DRIFT:" + sid)
        require(row.get("source_program_key") == school
                and row.get("normalized_opponent_key") == opponent
                and row.get("season_label") == season,
                "SOURCE_PAIR_SEASON_DRIFT:" + sid)
        require(d.get("historical_field_changes") == []
                and all(row.get(field, "") == d["frozen"].get(name, "")
                        for name, field in FROZEN_FIELDS.items())
                and set(d["frozen"]) == set(FROZEN_FIELDS),
                "FROZEN_ROW_OR_HISTORICAL_AUTHORITY_DRIFT:" + sid)
        require(item.get("classification") == BLOCKED
                and d.get("verified_stage1_row") == item,
                "NOT_EXACT_ORIGINAL_BLOCKER:" + sid)
        # Authenticate the entire pair/season, not just the chosen ID. Reject
        # new candidates, any changed canonical historical fields, or changed
        # anchored peer identities since the explicit approval.
        pair = pair_population(current, school, opponent, season)
        require(pair == pair_population(before, school, opponent, season),
                "CANONICAL_PAIR_SEASON_DRIFT:" + sid)
        candidates = unique_index(d["reciprocal_candidates"], "canonical_game_id")
        anchored = unique_index(d["anchored_peers"], "canonical_game_id")
        require(not (set(candidates) & set(anchored))
                and set(pair) == set(candidates) | set(anchored)
                and len(pair) == item.get("same_pair_season_candidate_count"),
                "CANDIDATE_POPULATION_DRIFT:" + sid)
        for cid, peer in anchored.items():
            peer_item = census.get(peer["source_game_id"], {})
            require(peer_item.get("classification") == REUSE
                    and peer_item.get("canonical_game_id") == cid
                    and peer_item.get("match_method") == peer["match_method"],
                    "ANCHOR_DRIFT:" + sid)
        if sid in approved:
            cid = d.get("approved_canonical_game_id")
            require(set(candidates) == {cid} and cid in current,
                    "APPROVED_TARGET_NOT_EXACT:" + sid)
            reciprocal = candidates[cid]
            source_id = reciprocal.get("reciprocal_source_game_id")
            require(isinstance(source_id, str) and bool(source_id),
                    "RECIPROCAL_SOURCE_MISSING:" + sid)
            hits = assertions[(opponent, source_id)]
            require(len(hits) == 1 and hits[0].get("canonical_game_id") == cid
                    and hits[0].get("normalized_opponent_key") == school
                    and hits[0].get("season_label") == season,
                    "RECIPROCAL_ASSERTION_DRIFT:" + sid)
            if reciprocal.get("assertion_id"):
                require(hits[0].get("assertion_id") == reciprocal["assertion_id"],
                        "ASSERTION_ID_DRIFT:" + sid)
            item.update(classification=REUSE, canonical_game_id=cid,
                        candidate_canonical_game_id="",
                        match_method="OWNER_APPROVED_EXPANSION_IDENTITY_ONLY",
                        field_disagreements=compare_fields(row, current[cid]))
            assignments.append({
                "source_game_id": sid, "canonical_game_id": cid,
                "reciprocal_source_game_id": source_id,
                "reciprocal_assertion_id": hits[0].get("assertion_id"),
                "canonical_row_sha256": digest(canonical_bytes(current[cid])),
                "source_row_sha256": digest(canonical_bytes(row)),
            })
        else:
            require(d.get("approved_canonical_game_id") is None,
                    "DEFERRED_CLAIM_HAS_CANONICAL_TARGET:" + sid)
            claims.append({
                "source_game_id": sid,
                "immutable_frozen_source_row": copy.deepcopy(row),
                "source_row_sha256": digest(canonical_bytes(row)),
                "original_identity_census_row": copy.deepcopy(item),
                "approved_evidence": copy.deepcopy(d),
                "canonical_admission": False,
                "publication_count": False,
            })
            item.update(classification=DEFERRED, canonical_game_id="",
                        candidate_canonical_game_id="",
                        match_method="OWNER_APPROVED_DEFERRED_IDENTITY_CLAIM")
    reused = defaultdict(list)
    for sid, item in census.items():
        if item.get("classification") == REUSE:
            cid = item.get("canonical_game_id")
            require(cid in current, "REUSE_TARGET_MISSING:" + sid)
            reused[cid].append(sid)
    require(all(len(sids) == 1 for sids in reused.values()), "DUPLICATE_CANONICAL_ASSIGNMENT")
    labels = Counter(r["classification"] for r in census.values())
    require(set(labels) <= {REUSE, NEW, BLOCKED, DEFERRED}
            and labels[DEFERRED] == len(deferred), "CENSUS_CLASSIFICATION_DRIFT")
    result["counts"] = {label: labels[label] for label in (REUSE, NEW, BLOCKED, DEFERRED)}
    result["duplicate_canonical_reuse"] = {}
    admitted = [copy.deepcopy(r) for r in effective_rows
                if r["source_game_id"] not in deferred]
    require(len(admitted) + len(claims) == len(original), "PARTITION_COUNT_DRIFT")
    receipt = {
        "schema_version": 1, "kind": "EXPANSION_IDENTITY_DISPOSITION_RECEIPT_V1",
        "owner_approved": True, "artifact_sha256": digest(artifact_bytes),
        "school_key": school, "freeze_sha256": freeze_sha,
        "approval_main_sha": approval_main_sha,
        "counts": expected_counts,
        "identity_assignments": sorted(assignments, key=lambda a: a["source_game_id"]),
        "deferred_claims": sorted(claims, key=lambda a: a["source_game_id"]),
        "original_source_population_sha256": digest(canonical_bytes(frozen_rows)),
        "admitted_source_population_sha256": digest(canonical_bytes(admitted)),
        "owner_gate_1_approval": False, "owner_gate_2_approval": False,
        "tracked_mutation": "NONE",
    }
    return admitted, result, receipt
