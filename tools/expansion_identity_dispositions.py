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
import re
from pathlib import Path
from collections import Counter, defaultdict
from typing import Any, Callable

KIND = "CONTROL_CENTER_OWNER_APPROVED_EXPANSION_IDENTITY_DISPOSITIONS_V1"
APPROVED = "APPROVED_IDENTITY_ONLY"
DEFER = "DEFER_CANONICAL_ADMISSION_AND_PUBLICATION_COUNT"
DEFERRED = "DEFERRED_IDENTITY_CLAIM"
BLOCKED = "IDENTITY_REVIEW_BLOCKER"
REUSE = "REUSE_CANONICAL"
NEW = "PROVISIONAL_NEW_CANONICAL"
RECEIPT_KIND = "EXPANSION_IDENTITY_DISPOSITION_RECEIPT_V1"
NOTES_MARKER = "EXPANSION_IDENTITY_DISPOSITION_RECEIPT_V1: "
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
    if "approval_checkpoint_git_blob" in reference:
        header = ("blob " + str(len(artifact_bytes)) + "\0").encode("ascii")
        require(hashlib.sha1(header + artifact_bytes).hexdigest() == reference["approval_checkpoint_git_blob"],
                "APPROVAL_GIT_BLOB_MISMATCH")
    packet = json.loads(artifact_bytes)
    require(packet.get("kind") == KIND
            and packet.get("status") == "OWNER_APPROVED_NOT_EXECUTABLE_UNTIL_PERMANENT_VALIDATION"
            and packet.get("school_key") == school
            and packet.get("freeze_sha256") == freeze_sha
            and packet.get("observed_protected_main_sha") == approval_main_sha
            and packet.get("owner_gate_1_approval") is False
            and packet.get("owner_gate_2_approval") is False,
            "PACKET_BINDING_MISMATCH")
    require(isinstance(packet.get("authorization"), str) and packet["authorization"].startswith("OWNER APPROVED:"),
            "EXPLICIT_OWNER_APPROVAL_MISSING")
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
    frozen_ordinals = {row["source_game_id"]: i for i, row in enumerate(frozen_rows)}
    ordinal_cohorts = defaultdict(set)
    for sid in approved:
        d = declared[sid]
        if d.get("category") == "AUTHENTICATED_EXISTING_ASSERTION_BINDING":
            require(len(d["reciprocal_candidates"]) == 1
                    and bool(d["reciprocal_candidates"][0].get("assertion_id")),
                    "ORDINAL_ASSERTION_AUTHORITY_MISSING:" + sid)
            ordinal_cohorts[(d["opponent"], d["season"])].add(d["approved_canonical_game_id"])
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
        sibling_assertions = (ordinal_cohorts[(opponent, season)]
                              if d.get("category") == "AUTHENTICATED_EXISTING_ASSERTION_BINDING"
                              else set())
        require(not (set(candidates) & set(anchored))
                and set(pair) == set(candidates) | set(anchored) | sibling_assertions
                and len(pair) == item.get("same_pair_season_candidate_count"),
                "CANDIDATE_POPULATION_DRIFT:" + sid)
        for cid, peer in anchored.items():
            peer_item = census.get(peer["source_game_id"], {})
            require(peer_item.get("classification") == REUSE
                    and peer_item.get("canonical_game_id") == cid
                    and peer_item.get("match_method") == peer["match_method"],
                    "ANCHOR_DRIFT:" + sid)
        require(not assertions[(school, sid)], "PREEXISTING_TARGET_ASSERTION:" + sid)
        if sid in approved:
            cid = d.get("approved_canonical_game_id")
            require(set(candidates) == {cid} and cid in current,
                    "APPROVED_TARGET_NOT_EXACT:" + sid)
            require(not any(a.get("source_program_key") == school
                            and a.get("canonical_game_id") == cid for a in current_assertions),
                    "CANONICAL_ALREADY_ASSIGNED_TO_TARGET:" + sid)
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
                "opponent_key": opponent, "season_label": season,
                "canonical_row_sha256": digest(canonical_bytes(current[cid])),
                "source_row_sha256": digest(canonical_bytes(row)),
            })
        else:
            require(d.get("approved_canonical_game_id") is None,
                    "DEFERRED_CLAIM_HAS_CANONICAL_TARGET:" + sid)
            claims.append({
                "source_game_id": sid,
                "frozen_source_ordinal": frozen_ordinals[sid],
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
        "schema_version": 1, "kind": RECEIPT_KIND,
        "owner_approved": True, "artifact_sha256": digest(artifact_bytes),
        "school_key": school, "freeze_sha256": freeze_sha,
        "approval_main_sha": approval_main_sha,
        "approval_checkpoint_commit": reference.get("approval_checkpoint_commit"),
        "approval_checkpoint_git_blob": reference.get("approval_checkpoint_git_blob"),
        "counts": expected_counts,
        "identity_assignments": sorted(assignments, key=lambda a: a["source_game_id"]),
        "deferred_claims": sorted(claims, key=lambda a: a["source_game_id"]),
        "original_source_population_sha256": digest(canonical_bytes(frozen_rows)),
        "effective_source_population_sha256": digest(canonical_bytes(effective_rows)),
        "admitted_source_population_sha256": digest(canonical_bytes(admitted)),
        "owner_gate_1_approval": False, "owner_gate_2_approval": False,
        "tracked_mutation": "NONE",
    }
    return admitted, result, receipt


def validate_disposition_reference(reference, *, school, freeze_sha):
    require(isinstance(reference, dict) and reference.get("authority_kind") == KIND,
            "INVALID_REFERENCE_KIND")
    require(reference.get("school_key") == school
            and reference.get("freeze_sha256") == freeze_sha,
            "REFERENCE_SCHOOL_OR_FREEZE")
    for key in ("sha256", "owner_checkpoint_sha256"):
        require(bool(re.fullmatch(r"[0-9a-f]{64}", str(reference.get(key, "")))),
                "INVALID_HASH:" + key)
    require(reference["sha256"] == reference["owner_checkpoint_sha256"],
            "CHECKPOINT_HASH_MISMATCH")
    require(bool(re.fullmatch(r"[0-9a-f]{40}", str(reference.get("approval_main_sha", "")))),
            "INVALID_APPROVAL_MAIN")
    for key in ("approval_checkpoint_commit", "approval_checkpoint_git_blob"):
        require(bool(re.fullmatch(r"[0-9a-f]{40}", str(reference.get(key, "")))),
                "INVALID_APPROVAL_LOCATOR:" + key)
    path = reference.get("path")
    require(isinstance(path, str) and path.startswith(".remote-implementation/")
            and ".." not in path and path.endswith(".json"), "INVALID_CONTROL_PATH")
    sets = []
    for key in ("approved_identity_source_ids", "deferred_source_ids"):
        ids = reference.get(key)
        require(isinstance(ids, list)
                and all(isinstance(x, str) and x.strip() for x in ids)
                and ids == sorted(set(ids)), "INVALID_ID_SET:" + key)
        sets.append(set(ids))
    require(bool(sets[0] | sets[1]) and not sets[0] & sets[1], "EMPTY_OR_OVERLAPPING_DISPOSITIONS")
    require(reference.get("approved_source_game_ids") == sorted(sets[0] | sets[1]),
            "REFERENCE_POPULATION_MISMATCH")


def append_receipt(notes: bytes, receipt: dict) -> bytes:
    require(NOTES_MARKER.encode() not in notes, "PREEXISTING_RECEIPT")
    return (notes + (b"" if notes.endswith(b"\n") else b"\n")
            + b"\n## Owner-approved identity claim dispositions\n\n"
            + b"Deferred claims below are preserved historical evidence; they are not "
            + b"independent canonical games or publication counts. Existing canonical "
            + b"games remain intact. Identity-only assignments do not resolve field conflicts.\n\n"
            + NOTES_MARKER.encode() + canonical_bytes(receipt))


def notes_receipt(notes: bytes):
    matches = [line[len(NOTES_MARKER):] for line in notes.decode("utf-8").splitlines()
               if line.startswith(NOTES_MARKER)]
    require(len(matches) <= 1, "MULTIPLE_DURABLE_RECEIPTS")
    return json.loads(matches[0]) if matches else None


def validate_receipt_population(receipt, school, sources, notes, *, exact=False):
    require(receipt.get("kind") == RECEIPT_KIND and receipt.get("school_key") == school
            and receipt.get("owner_approved") is True
            and receipt.get("owner_gate_1_approval") is False
            and receipt.get("owner_gate_2_approval") is False
            and receipt.get("tracked_mutation") == "NONE", "INVALID_RECEIPT")
    require(notes_receipt(notes) == receipt, "NOTES_RECEIPT_MISMATCH")
    counts = receipt["counts"]
    src = unique_index(sources, "source_game_id")
    admitted = unique_index(receipt["identity_assignments"], "source_game_id")
    deferred = unique_index(receipt["deferred_claims"], "source_game_id")
    require(set(admitted) <= set(src) and not (set(deferred) & set(src))
            and not (set(admitted) & set(deferred)), "RECEIPT_PARTITION_DRIFT")
    require(len({a["canonical_game_id"] for a in admitted.values()}) == len(admitted),
            "DUPLICATE_RECEIPT_TARGET")
    require(counts["approved_identity_only"] == len(admitted)
            and counts["deferred_claims"] == len(deferred)
            and counts["original_supplemental_claims"] ==
                counts["admitted_supplemental_claims"] + len(deferred)
            and counts["admitted_combined_source_games"] ==
                counts["inherited_source_games"] + counts["admitted_supplemental_claims"],
            "RECEIPT_COUNT_DRIFT")
    for sid, claim in deferred.items():
        row = claim["immutable_frozen_source_row"]
        require(row["source_game_id"] == sid and row["source_program_key"] == school
                and claim["source_row_sha256"] == digest(canonical_bytes(row))
                and claim["canonical_admission"] is False
                and claim["publication_count"] is False
                and claim["approved_evidence"]["disposition"] == DEFER,
                "DEFERRED_EVIDENCE_DRIFT:" + sid)
    if exact:
        require(len(sources) == counts["admitted_combined_source_games"],
                "ACTIVE_SOURCE_COUNT_DRIFT")
        supplemental = sources[counts["inherited_source_games"]:]
        require(digest(canonical_bytes(supplemental)) == receipt["admitted_source_population_sha256"],
                "ADMITTED_SOURCE_HASH_DRIFT")
        restored = list(supplemental)
        ordinals = [c["frozen_source_ordinal"] for c in deferred.values()]
        require(len(set(ordinals)) == len(ordinals)
                and all(type(i) is int and 0 <= i < counts["original_supplemental_claims"] for i in ordinals),
                "DEFERRED_ORDINAL_DRIFT")
        for claim in sorted(deferred.values(), key=lambda c: c["frozen_source_ordinal"]):
            restored.insert(claim["frozen_source_ordinal"], claim["immutable_frozen_source_row"])
        require(len(restored) == counts["original_supplemental_claims"]
                and digest(canonical_bytes(restored)) == receipt["effective_source_population_sha256"],
                "FROZEN_SOURCE_PARTITION_RECONSTRUCTION_DRIFT")
        for sid, binding in admitted.items():
            require(binding["source_row_sha256"] == digest(canonical_bytes(src[sid])),
                    "APPROVED_SOURCE_HASH_DRIFT:" + sid)
    return admitted, deferred


def load_frozen_identity_bindings(repo: Path, school: str, sources, canonical, assertions):
    """Use only receipt-bound identities; never select any historical field.

    The normal plan fingerprint and sealed apply still govern all field changes.
    Before a new assertion, require the exact frozen notes and unchanged canonical
    row. After publication the existing assertion is the durable identity link;
    the historical notes alone cannot authorize a new assertion.
    """
    notes_path = repo / "schools" / school / "source-notes.md"
    notes = notes_path.read_bytes() if notes_path.is_file() else b""
    receipt = notes_receipt(notes)
    manifest_path = repo / ".onboarding" / school / "integration-freeze.json"
    manifest = json.loads(manifest_path.read_bytes()) if manifest_path.is_file() else {}
    frozen = manifest.get("owner_preintegration_correction")
    if receipt is None:
        require(not isinstance(frozen, dict) or frozen.get("kind") != RECEIPT_KIND,
                "MISSING_DURABLE_RECEIPT")
        return {}
    admitted, deferred = validate_receipt_population(receipt, school, sources, notes)
    src = unique_index(sources, "source_game_id")
    canon = unique_index(canonical, "canonical_game_id")
    assertion_index = defaultdict(list)
    for row in assertions:
        assertion_index[(row.get("source_program_key"), row.get("source_game_id"))].append(row)
    for sid in deferred:
        require(not assertion_index[(school, sid)], "DEFERRED_CLAIM_ALREADY_ASSERTED:" + sid)
    for sid, binding in admitted.items():
        row, cid = src[sid], binding["canonical_game_id"]
        can = canon.get(cid)
        opp, season = binding["opponent_key"], binding["season_label"]
        require(can is not None and {can.get("team_a_key"), can.get("team_b_key")} == {school, opp}
                and can.get("season_label") == season
                and row.get("source_program_key") == school
                and row.get("normalized_opponent_key") == opp
                and row.get("season_label") == season, "BOUND_IDENTITY_DRIFT:" + sid)
        reciprocal = assertion_index[(opp, binding["reciprocal_source_game_id"])]
        require(len(reciprocal) == 1 and reciprocal[0].get("canonical_game_id") == cid
                and reciprocal[0].get("assertion_id") == binding["reciprocal_assertion_id"],
                "BOUND_RECIPROCAL_DRIFT:" + sid)
        require(not any(a.get("source_program_key") == school
                        and a.get("canonical_game_id") == cid
                        and a.get("source_game_id") != sid for a in assertions),
                "DUPLICATE_TARGET_CANONICAL_BINDING:" + sid)
        existing = assertion_index[(school, sid)]
        if existing:
            require(len(existing) == 1 and existing[0].get("canonical_game_id") == cid,
                    "BOUND_EXISTING_ASSERTION_DRIFT:" + sid)
        else:
            require(manifest.get("kind") == "ALL_HISTORY_EXPANSION_INTEGRATION_FREEZE"
                    and manifest.get("status") == "INTEGRATION_FROZEN"
                    and manifest.get("school_key") == school
                    and manifest.get("research_freeze_zip_sha256") == receipt["freeze_sha256"]
                    and frozen == receipt
                    and manifest.get("owner_preintegration_correction_sha256") == receipt["artifact_sha256"]
                    and manifest.get("package_member_sha256", {}).get("source-notes.md") == digest(notes),
                    "UNAUTHENTICATED_NEW_BINDING:" + sid)
            require(len(src) == receipt["counts"]["admitted_combined_source_games"],
                    "ACTIVE_SOURCE_COUNT_DRIFT")
            require(binding["canonical_row_sha256"] == digest(canonical_bytes(can)),
                    "BOUND_CANONICAL_ROW_DRIFT:" + sid)
    return {sid: binding["canonical_game_id"] for sid, binding in admitted.items()}
