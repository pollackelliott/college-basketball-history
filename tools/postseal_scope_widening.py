"""Pure, read-only package derivation for a complete-institutional scope widening.

This is not a transaction entry point. The caller must independently authenticate
the protected-main program row, sealed predecessor tree, authority manifests and
the owner/Control Center authorization before use. No refs, gates, files or
release state are modified here. Legacy scope narrowing stays on its existing
strict path.
"""
from __future__ import annotations

import csv
import hashlib
import io
import json
import re
import zipfile
from collections import Counter
from typing import Any

from remote_implementation_io import REQUIRED_PACKAGE_FILES, Stop
from remote_implementation_scope_supersession import (
    SPEC_KIND,
    parse_scope_intervals,
    season_in_scope,
)


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def id_digest(ids) -> str:
    return digest(("\n".join(sorted(ids)) + "\n").encode("utf-8"))


def require(condition, code: str) -> None:
    if not condition:
        raise Stop("POSTSEAL_WIDENING_" + code)


def load_object(data: bytes) -> dict[str, Any]:
    def unique(pairs):
        result = {}
        for key, value in pairs:
            require(key not in result, "DUPLICATE_JSON_KEY")
            result[key] = value
        return result
    try:
        value = json.loads(data, object_pairs_hook=unique)
    except (ValueError, UnicodeError) as exc:
        raise Stop("POSTSEAL_WIDENING_INVALID_JSON") from exc
    require(isinstance(value, dict), "JSON_NOT_OBJECT")
    return value


def read_rows(data: bytes) -> list[dict[str, str]]:
    reader = csv.DictReader(io.StringIO(data.decode("utf-8-sig"), newline=""))
    fields = reader.fieldnames or []
    require(bool(fields) and len(fields) == len(set(fields)), "CSV_HEADER")
    result = list(reader)
    require(all(None not in row and all(v is not None for v in row.values())
                for row in result), "CSV_SHAPE")
    return result


def source_index(data: bytes, school: str) -> dict[str, dict[str, str]]:
    result = {}
    for row in read_rows(data):
        key = row.get("source_game_id", "")
        require(bool(key) and key == key.strip() and key not in result,
                "SOURCE_ID_INVALID")
        require(row.get("source_program_key") == school, "SOURCE_SCHOOL")
        season = row.get("season_label", "")
        match = re.fullmatch(r"(\d{4})-(\d{4})", season)
        require(bool(match) and int(match[2]) == int(match[1]) + 1,
                "SOURCE_SEASON_INVALID")
        result[key] = row
    require(bool(result), "SOURCE_EMPTY")
    return result


def _merged(intervals):
    merged = []
    for start, end in intervals:
        if not merged:
            merged.append((start, end))
            continue
        low, high = merged[-1]
        if high is None:
            continue
        if start <= high + 1:
            merged[-1] = (low, None if end is None else max(high, end))
        else:
            merged.append((start, end))
    return merged


def strict_widening(old_scope: str, new_scope: str) -> bool:
    old = _merged(parse_scope_intervals(old_scope))
    new = _merged(parse_scope_intervals(new_scope))
    return old != new and all(any(
        nstart <= start and (nend is None or
                             (end is not None and end <= nend))
        for nstart, nend in new
    ) for start, end in old)


def _bind(spec, key, data: bytes):
    ref = spec.get(key)
    require(isinstance(ref, dict) and bool(ref.get("path"))
            and digest(data) == ref.get("sha256"), "AUTHORITY_HASH_" + key.upper())
    return load_object(data)


def _scope_declarations(members, spec, spec_hash):
    old, new = spec["old_scope"], spec["new_scope"]
    notes = members["notes.md"].decode("utf-8-sig")
    pattern = r"(?m)^- Accepted top-level/D-I scope: " + re.escape(old) + r"(?=\r?$)"
    notes, changed = re.subn(pattern, lambda _: "- Accepted top-level/D-I scope: " + new, notes)
    require(changed == 1, "NOTES_SCOPE_NOT_EXACT")
    source_notes = members["source-notes.md"].decode("utf-8-sig")
    matches = []
    for block in re.finditer(r"(?ms)^\x60\x60\x60json\s*\n(.*?)^\x60\x60\x60", source_notes):
        try:
            declaration = json.loads(block[1])
        except ValueError:
            continue
        if isinstance(declaration, dict) and declaration.get("kind") == "COMPLETE_INSTITUTIONAL_RESEARCH_SCOPE_V1":
            matches.append((block, declaration))
    require(len(matches) == 1, "STRUCTURED_SCOPE_NOT_EXACT")
    block, declaration = matches[0]
    require(declaration.get("school_key") == spec["school_key"]
            and declaration.get("top_level_scope") == old
            and declaration.get("publication_universe") == "INCEPTION_THROUGH_PRESENT",
            "STRUCTURED_SCOPE_AUTHORITY")
    start = spec["history_start_season"]
    compact = start[:5] + start[-2:]
    require(declaration.get("program_inception_season") in {start, compact}
            if new == "INCEPTION+" else True, "INCEPTION_MISMATCH")
    # Preserve all other declaration fields, every evidence block and the
    # original completed-season cutoffs. Only the accepted classification changes.
    payload = block[1]
    pat = r'("top_level_scope"\s*:\s*)' + re.escape(json.dumps(old))
    payload, changed = re.subn(pat, lambda match: match[1] + json.dumps(new), payload)
    require(changed == 1, "STRUCTURED_SCOPE_REPLACEMENT")
    source_notes = source_notes[:block.start(1)] + payload + source_notes[block.end(1):]
    audit = (
        "\n\n## Pre-publication scope supersession (candidate)\n\n"
        f"- Superseded scope: {old}\n"
        f"- Owner-authorized scope: {new}\n"
        f"- Exact supersession specification SHA-256: {spec_hash}\n"
        f"- Prior independently sealed plan: {spec['prior_approved_plan_hash']}\n"
        "- Original Research Freeze and prior seals remain immutable audit authority.\n"
        "- This candidate confers no release authority; fresh Stage 2 and seal are required.\n"
    )
    result = dict(members)
    for name, value in (("notes.md", notes + audit), ("source-notes.md", source_notes + audit)):
        original = members[name]
        # Preserve existing BOM/newline convention.
        if b"\r\n" in original:
            value = value.replace("\r\n", "\n").replace("\n", "\r\n")
        result[name] = (b"\xef\xbb\xbf" if original.startswith(b"\xef\xbb\xbf") else b"") + value.encode("utf-8")
    return result


def derive_postseal_widening_candidate(
    *, spec_bytes: bytes, expected_spec_sha256: str, original_zip: bytes,
    sealed_members: dict[str, bytes], phase0_bytes: bytes, phase0_verification_bytes: bytes,
    sealed_bytes: bytes, sealed_verification_bytes: bytes, preview_bytes: bytes,
    preview_verification_bytes: bytes, control_bytes: bytes,
    protected_main_sha: str, target_sha: str, target_tree_sha: str,
    main_program: dict[str, str], target_program: dict[str, str],
) -> tuple[dict[str, bytes], dict[str, Any]]:
    """Derive an audit-only candidate; never authorizes a live mutation.

    Hashes are expected from an authenticated external owner/Control Center
    grant, not derived from untrusted candidate inputs. This function does not
    replace Git ref/ancestry checks or exact-tree replay of the original seal.
    """
    require(digest(spec_bytes) == expected_spec_sha256, "SPEC_HASH")
    spec = load_object(spec_bytes)
    require(spec.get("schema_version") == 1 and spec.get("kind") == SPEC_KIND,
            "SPEC_KIND")
    school = spec.get("school_key")
    require(isinstance(school, str) and bool(re.fullmatch(r"[a-z0-9-]+", school)),
            "SCHOOL")
    require(spec.get("execution_authorized") is False, "DRAFT_MUST_NOT_AUTHORIZE")
    require(spec.get("protected_main_sha") == protected_main_sha
            and spec.get("target_sha") == target_sha
            and spec.get("target_tree_sha") == target_tree_sha
            and spec.get("target_branch") == f"data/{school}-onboarding", "PREDECESSOR")
    require(main_program.get("program_key") == school
            and main_program.get("public_page_enabled", "").lower() == "no"
            and target_program.get("program_key") == school
            and target_program.get("history_coverage_status") == "COMPLETE_INSTITUTIONAL",
            "PUBLISHED_OR_INCOMPLETE_TARGET")
    old, new = spec["old_scope"], spec["new_scope"]
    require(strict_widening(old, new), "NOT_STRICT_SUPERSET")
    require(spec.get("excluded_source_game_ids") == []
            and spec.get("drop_school_venue_keys") == []
            and type(spec.get("expected_source_game_count_before")) is int
            and spec["expected_source_game_count_before"] == spec.get("expected_source_game_count_after")
            and spec["expected_source_game_count_before"] > 0, "NOT_ZERO_DELETION")
    require(target_program.get("history_scope_intervals") == old
            and target_program.get("program_inception_season") == spec["history_start_season"]
            if new == "INCEPTION+" else target_program.get("history_scope_intervals") == old,
            "OLD_SCOPE_OR_INCEPTION")
    phase0 = _bind(spec, "superseded_phase0_successor", phase0_bytes)
    phase0v = _bind(spec, "superseded_phase0_verification", phase0_verification_bytes)
    seal = _bind(spec, "superseded_successor", sealed_bytes)
    sealv = _bind(spec, "superseded_successor_verification", sealed_verification_bytes)
    preview = _bind(spec, "prior_gate2_readiness_checkpoint", preview_bytes)
    previewv = _bind(spec, "prior_gate2_readiness_verification", preview_verification_bytes)
    checkpoint = spec["control_checkpoint"]
    require(digest(control_bytes) == checkpoint["control_state_sha256"], "CONTROL_HASH")
    control = load_object(control_bytes)
    last = control.get("last_operation") or {}
    require(control.get("current_sequence") == checkpoint["sequence"]
            and control.get("lifecycle_state") == "IDLE"
            and control.get("transaction_state") == "COMPLETE"
            and control.get("recovery_required") is False
            and control.get("active_request_id") is None
            and control.get("active_lock_commit") is None, "CONTROL_NOT_IDLE")
    require(last.get("checkpoint_manifest_sha256") == digest(preview_bytes)
            and last.get("gate2_status") == "OWNER_GATE_2_READY"
            and last.get("owner_gate_2_approved") is False
            and last.get("remote_release_preview_equivalence") == "PASS"
            and last.get("fresh_runner_verification") == "PASS"
            and last.get("target_sha") == target_sha, "STALE_GATE_BINDING")
    for record in (phase0, phase0v, seal, sealv, preview, previewv):
        require(record.get("school_key") == school, "AUTHORITY_SCHOOL")
    require(phase0.get("kind") == "REMOTE_IMPLEMENTATION_SUCCESSOR"
            and phase0.get("repository_validation") == "PASS"
            and phase0.get("final_transaction_state") == "COMPLETE"
            and phase0v.get("remote_phase0_equivalence") == "PASS"
            and phase0v.get("target_sha") == phase0.get("actual_published_target_sha"),
            "PHASE0_CHAIN")
    require(seal.get("kind") == "REMOTE_IMPLEMENTATION_STAGE2_SEALED_APPLY_SUCCESSOR"
            and seal.get("repository_validation") == "PASS"
            and seal.get("final_transaction_state") == "COMPLETE"
            and seal.get("actual_published_target_sha") == target_sha
            and seal.get("prepared_commit_sha") == target_sha
            and seal.get("prepared_tree_sha") == target_tree_sha
            and seal.get("protected_main_sha") == protected_main_sha
            and sealv.get("kind") == "REMOTE_IMPLEMENTATION_STAGE2_SEALED_APPLY_VERIFICATION"
            and sealv.get("remote_stage2_sealed_apply_equivalence") == "PASS"
            and sealv.get("target_sha") == target_sha
            and sealv.get("target_tree_sha") == target_tree_sha
            and sealv.get("fresh_replayed_tree_sha") == target_tree_sha
            and sealv.get("request_id") == seal.get("request_id"), "SEALED_CHAIN")
    for record in (phase0, seal):
        require(record.get("integration_freeze_sha256") == spec["superseded_integration_freeze_sha256"]
                and record.get("semantic_snapshot_sha256") == spec["superseded_semantic_snapshot_sha256"],
                "OLD_FREEZE_BINDING")
    for record in (seal, sealv, preview):
        require(record.get("approved_plan_hash") == spec["prior_approved_plan_hash"]
                and record.get("release_manifest_sha256") == spec["prior_release_manifest_sha256"],
                "OLD_RELEASE_BINDING")
    require(seal.get("approved_plan_sha256") == spec["prior_approved_plan_sha256"]
            and sealv.get("approved_plan_sha256") == spec["prior_approved_plan_sha256"],
            "OLD_PLAN_BINDING")
    require(preview.get("gate2_status") == "OWNER_GATE_2_READY"
            and preview.get("owner_gate_2_approved") is False
            and preview.get("merged") is False
            and preview.get("production_proof") is False
            and preview.get("pr_head_sha") == target_sha
            and preview.get("preview_deployment_sha") == target_sha
            and previewv.get("remote_release_preview_equivalence") == "PASS"
            and previewv.get("target_sha") == target_sha
            and previewv.get("checkpoint_manifest_sha256") == digest(preview_bytes)
            and previewv.get("owner_gate_2_approved") is False
            and previewv.get("merged") is False, "PREVIEW_CHAIN")
    freeze = spec["research_checkpoint"]
    require(digest(original_zip) == freeze["sha256"]
            and len(original_zip) == freeze["size_bytes"], "ORIGINAL_FREEZE")
    with zipfile.ZipFile(io.BytesIO(original_zip)) as archive:
        require(sorted(archive.namelist()) == sorted(REQUIRED_PACKAGE_FILES), "ORIGINAL_MEMBER_SET")
        original = {name: archive.read(name) for name in REQUIRED_PACKAGE_FILES}
    require({k: digest(v) for k, v in original.items()} == freeze["member_sha256"],
            "ORIGINAL_MEMBER_HASH")
    require(set(sealed_members) == set(REQUIRED_PACKAGE_FILES), "SEALED_MEMBER_SET")
    for name in ("source-games.csv", "conferences.csv"):
        expected = spec["sealed_predecessor_file_sha256"][f"schools/{school}/{name}"]
        require(digest(sealed_members[name]) == expected, "SEALED_MEMBER_HASH_" + name)
    original_rows = source_index(original["source-games.csv"], school)
    rows = source_index(sealed_members["source-games.csv"], school)
    require(set(rows) == set(original_rows) and len(rows) == spec["expected_source_game_count_before"],
            "SOURCE_POPULATION_DRIFT")
    require(all(row["season_label"] == original_rows[key]["season_label"]
                for key, row in rows.items()), "SOURCE_SEASON_DRIFT")
    require(id_digest(rows) == spec["all_source_game_ids_sha256"], "ALL_IDS_HASH")
    old_ids = {key for key, row in rows.items() if season_in_scope(row["season_label"], old)}
    new_ids = {key for key, row in rows.items() if season_in_scope(row["season_label"], new)}
    eligible = sorted(new_ids - old_ids)
    require(old_ids <= new_ids and bool(eligible)
            and eligible == spec["newly_eligible_source_game_ids"]
            and len(eligible) == spec["newly_eligible_source_game_count"]
            and id_digest(eligible) == spec["newly_eligible_source_game_ids_sha256"]
            and len(old_ids) == spec["old_top_level_source_count"]
            and len(new_ids) == spec["new_top_level_source_count"], "ELIGIBILITY_DELTA")
    types = dict(Counter(rows[key]["curated_game_type"] for key in eligible))
    require(types == spec["newly_eligible_source_game_types"], "TYPE_CENSUS")
    require(sealed_members["conferences.csv"] == original["conferences.csv"]
            and read_rows(original["conferences.csv"]) == spec["conference_authority"]["frozen_membership_rows"],
            "CONFERENCE_LINEAGE")
    candidate = _scope_declarations(sealed_members, spec, expected_spec_sha256)
    require(all(candidate[k] == sealed_members[k] for k in REQUIRED_PACKAGE_FILES
                if k not in {"notes.md", "source-notes.md"}), "PACKAGE_FACT_DRIFT")
    return candidate, {
        "kind": "POSTSEAL_SCOPE_WIDENING_CANDIDATE_V1",
        "status": "READ_ONLY_DERIVATION_PASS",
        "school_key": school,
        "spec_sha256": expected_spec_sha256,
        "original_freeze_sha256": freeze["sha256"],
        "predecessor_sha": target_sha,
        "predecessor_tree_sha": target_tree_sha,
        "source_game_count": len(rows),
        "source_game_ids_sha256": id_digest(rows),
        "newly_eligible_count": len(eligible),
        "newly_eligible_ids_sha256": id_digest(eligible),
        "newly_eligible_game_types": types,
        "source_game_bytes_unchanged": True,
        "conference_bytes_unchanged": True,
        "candidate_member_sha256": {k: digest(v) for k, v in sorted(candidate.items())},
        "prior_approved_plan_hash": spec["prior_approved_plan_hash"],
        "fresh_stage2_required": True,
        "fresh_seal_required": True,
        "fresh_gate2_required": True,
        "mutation_authorized": False,
    }


def build_widening_phase0_package(*, authority, current_main_venues):
    """Re-derive the exact authenticated package; rebase only provisional IDs.

    This stays a pure transform, and does not authorize use by a live runner.
    Scope widening may not delete any source, opponent, venue or membership row.
    """
    from remote_implementation_scope_supersession import _rebase_venues, _semantic_snapshot
    from integration_freeze_guard import semantic_snapshot_sha256
    candidate, proof = derive_postseal_widening_candidate(**authority)
    original_venues = read_rows(candidate["venues.csv"])
    retained = list(source_index(candidate["source-games.csv"], proof["school_key"]).values())
    rebased, venue_proof = _rebase_venues(
        candidate["venues.csv"], current_main_venues, retained, drop_keys=[]
    )
    rebased_rows = read_rows(rebased)
    require(len(original_venues) == len(rebased_rows) and
            all({k:v for k,v in before.items() if k not in {"venue_id","notes"}} ==
                {k:v for k,v in after.items() if k not in {"venue_id","notes"}}
                for before, after in zip(original_venues, rebased_rows)),
            "VENUE_RELATIONSHIP_DRIFT")
    candidate["venues.csv"] = rebased
    proof["venues"] = venue_proof
    proof["candidate_member_sha256"] = {k:digest(v) for k,v in sorted(candidate.items())}
    proof["candidate_semantic_sha256"] = semantic_snapshot_sha256(
        _semantic_snapshot(candidate["source-games.csv"]))
    spec = load_object(authority["spec_bytes"])
    proof.update({
        "schema_version":1, "workflow_kind":"PRE_PUBLICATION_SCOPE_SUPERSESSION",
        "old_scope":spec["old_scope"], "new_scope":spec["new_scope"],
        "source_game_count_before":len(retained), "source_game_count_after":len(retained),
        "excluded_source_game_count":0, "excluded_source_game_ids_sha256":id_digest([]),
        "retained_source_game_ids_sha256":id_digest(row["source_game_id"] for row in retained),
        "predecessor_retained_semantic_sha256":proof["candidate_semantic_sha256"],
        "retained_semantic_equivalence":"PASS",
        "package_member_sha256":proof["candidate_member_sha256"],
    })
    return candidate, proof
