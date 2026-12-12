#!/usr/bin/env python3
"""Plan, seal, and apply owner-reviewed school-onboarding decisions.

This module is intentionally repository-specific.  It turns the existing safe
ingestion primitives into a human-reviewable plan without weakening any of the
project's historical stop rules.

The public CLI is ``tools/onboard_school.py``.  Keeping the plan mechanics here
makes the date-reporting and approval contract directly unit-testable.
"""

from __future__ import annotations

import csv
import datetime as dt
import hashlib
import io
import json
import re
import subprocess
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Iterable

import ingest_school
from partial_score_authority import source_score_authority
from expansion_identity_dispositions import RECEIPT_KIND, load_frozen_identity_bindings
from game_assertion_store import assertion_paths, read_game_assertions, rewrite_game_assertions
from frozen_venue_authority import (
    FrozenVenueSplitAuthorityError,
    load_frozen_venue_split_authority as load_shared_frozen_venue_split_authority,
)
from administrative_status import administrative_status_errors
from build_site_data import historical_opponent_display_conflicts
from conference_reference import history_errors, registry_by_key
from location_safety import (
    SOURCE_ASSERTION_SYNC_FIELDS,
    atomic_location_enrichments,
    append_note,
    assertion_drift,
    location_pair_status,
    parse_registry_fallback_markers,
    registry_fallback_marker,
    retire_registry_fallbacks,
    retire_site_mismatched_registry_fallbacks,
    source_location_preflight,
    source_site_agrees_with_canonical,
    venue_names_for_city_contamination,
)
from ncaa_safety import canonical_ncaa_errors
from postseason_classification_review import (
    HISTORICAL_CHALLENGE_CANONICAL_IDENTITY_FIELDS,
    HISTORICAL_CHALLENGE_LEGACY_TYPE,
    HISTORICAL_CHALLENGE_LITERAL_NIT_TYPE,
    historical_challenge_type_pair,
    HISTORICAL_CHALLENGE_NONAPPEARANCE_TYPE,
    HISTORICAL_CHALLENGE_SOURCE_TYPE,
    HISTORICAL_CHALLENGE_TARGET_TYPE,
    REVIEW_ACTIONS as POSTSEASON_CLASSIFICATION_ACTIONS,
    REVIEW_TYPES as POSTSEASON_CLASSIFICATION_TYPES,
    NCAA_ROUNDS as POSTSEASON_REVIEW_NCAA_ROUNDS,
    REVIEW_SITES as POSTSEASON_REVIEW_SITES,
    build_historical_game_type_challenge_review,
    build_review_rows as build_postseason_classification_reviews,
    mismatch_is_reviewable as postseason_mismatch_is_reviewable,
    nonappearance_qualifier_mismatch_is_reviewable,
    row_fingerprint as postseason_row_fingerprint,
    validate_historical_game_type_challenges,
)
from program_history import (
    BEST_FINISH_RANK,
    NCAA_NON_APPEARANCE_QUALIFIER_MARKER,
    derive_top_level_ncaa_accomplishments,
    history_scope_errors,
    ncaa_game_counts_as_appearance,
    normalize_scope_season,
    partition_stage2_source_rows,
    season_is_in_scope,
    valid_season_label,
)
from plan_home_chronology_remediation import (
    _dedupe_relationships,
    _home_relationships,
    _registry_identity,
    clean as chronology_clean,
    parse_boundary,
    parse_game_date,
    relationship_covers,
    valid_home_exception_shape,
)
from site_completeness import (
    ALLOWED_SITE_RESEARCH_STATUSES,
    _row_gap_categories,
    has_supported_foreign_locality,
    researched_unresolved_home_venue,
)
from venue_reference import (
    load_global_venue_reference,
    normalized_venue_name,
    registered_opponent_home_venue,
)
from zero_delta_expansion_stage2 import (
    ZeroDeltaExpansionError,
    apply_zero_delta_projection,
    authenticate_zero_delta_expansion,
)
from remediate_source_scoped_opponent_identity import canonical_view as correction_canonical_view


WORKFLOW_VERSION = 1
PLAN_SCHEMA_VERSION = 1
EXPANSION_INTEGRATION_FREEZE_KIND = "ALL_HISTORY_EXPANSION_INTEGRATION_FREEZE"
REQUIRED_PACKAGE_FILES = (
    "source-games.csv",
    "opponents.csv",
    "venues.csv",
    "conferences.csv",
    "notes.md",
    "source-notes.md",
)

REVIEW_COLUMNS = (
    "decision_id",
    "category",
    "source_game_id",
    "season_label",
    "source_game_date",
    "canonical_game_date",
    "matchup",
    "field_name",
    "source_value",
    "canonical_value",
    "relevant_evidence",
    "recommended_action",
    "allowed_actions",
    "decision",
    "resolution_basis",
    "canonical_patch_json",
    "source_patch_json",
    "venue_relationship_patch_json",
    "site_gap_provenance_json",
    "notes",
)

DISCREPANCY_ACTIONS = {
    "KEEP_CANONICAL",
    "USE_SOURCE",
    "NORMALIZE_SOURCE_TO_CANONICAL",
    "LEAVE_UNRESOLVED",
}
ACCOMPLISHMENT_ADMIN_DIFFERENCE_ACTIONS = {
    "VERIFY_EXPLAINED_ADMIN_DIFFERENCE",
    "APPLY_ACCOMPLISHMENT_PATCH_WITH_ADMIN_DIFFERENCE",
}
ACCOMPLISHMENT_ACTIONS = {
    "VERIFY_REFERENCE_VALUES",
    "KEEP_UNDER_REVIEW",
    "APPLY_ACCOMPLISHMENT_PATCH",
    *ACCOMPLISHMENT_ADMIN_DIFFERENCE_ACTIONS,
}
ACCOMPLISHMENT_PATCH_FIELDS = {
    "conference_regular_season_championships",
    "conference_tournament_championships",
    "ncaa_tournament_appearances",
    "final_four_appearances",
    "national_championships",
    "best_finish_key",
    "best_finish_year",
}
ACCOMPLISHMENT_COUNT_PATCH_FIELDS = {
    "conference_regular_season_championships",
    "conference_tournament_championships",
    "ncaa_tournament_appearances",
    "final_four_appearances",
    "national_championships",
}
PUBLICATION_ACTIONS = {"ENABLE_PUBLIC_PAGE", "KEEP_DISABLED"}
CANONICAL_SITE_PATCH_ACTIONS = {"APPLY_CANONICAL_PATCH", "LEAVE_UNRESOLVED"}
CANONICAL_SITE_PATCH_FIELDS = {"venue_key", "venue_id", "site_city", "site_state"}
# Only the verified post-publication correction path may patch established H/A/N.
CORRECTION_SITE_PATCH_FIELDS = {"site_type", "venue_key", "venue_id", "site_city", "site_state"}
CORRECTION_IDENTITY_ACTION = "APPLY_CORRECTION_IDENTITY_PATCH"
CORRECTION_IDENTITY_FIELDS = (
    "season_label", "team_a_key", "team_b_key", "team_a_score",
    "team_b_score", "result_winner_team_key", "site_type",
    "designated_home_team_key",
)
NCAA_ROUND_PATCH_ACTIONS = {"APPLY_NCAA_ROUND_PATCH", "LEAVE_UNRESOLVED"}
NCAA_ROUND_PATCH_VALUES = {
    "Play-in",
    "R64",
    "R32",
    "Sweet Sixteen",
    "Elite Eight",
    "Final Four",
    "Championship",
}
NEW_GAME_SITE_PATCH_ACTIONS = {"APPLY_SOURCE_SITE_PATCH"}
NEW_GAME_SITE_PATCH_VALUES = {
    "SOURCE_PROGRAM_HOME",
    "OPPONENT_HOME",
    "NEUTRAL",
}
NEW_GAME_DATE_PATCH_ACTIONS = {"APPLY_SOURCE_DATE_PATCH"}
PATCH_CAPABLE_DECISION_CATEGORIES = {
    "identity",
    "discrepancy",
    "conditional_discrepancy",
    "canonical_site_patch",
    "correction_site_patch",
    "ncaa_round_patch",
    "new_game_site_patch",
    "new_game_date_patch",
    "source_consistency",
    "literal_overtime_patch",
    "postseason_classification",
    "accomplishments",
}
OWNER_FINAL_DIRECTIVE_RE = re.compile(
    r"^- Owner-final Implementation reconciliation directive [—-] "
    r"(?P<source_game_id>[A-Za-z0-9._-]+) [—-] "
    r"(?P<kind>[A-Z_]+): (?P<body>.*)$"
)
OWNER_FINAL_EXACT_DATE_RE = re.compile(r"\bgame_date=(?P<game_date>\d{4}-\d{2}-\d{2})\b")
SOURCE_CONSISTENCY_ACTIONS = {"APPLY_SOURCE_CONSISTENCY_PATCH"}
SOURCE_CONSISTENCY_PATCH_FIELDS = {
    "team_score",
    "opponent_score",
    "played_result",
}
CROSS_SEASON_IDENTITY_PATCH_FIELDS = {"season_label", "game_date"}
CROSS_OPPONENT_IDENTITY_PATCH_FIELDS = {
    "normalized_opponent_key",
    "normalized_opponent_name",
}

SOURCE_ASSERTION_COPY_FIELDS = tuple(
    field
    for field in ingest_school.ASSERTION_FIELDS
    if field not in {"assertion_id", "canonical_game_id", "match_status", "match_method"}
)

CANONICAL_PATCH_FIELDS = {
    "game_date",
    "date_precision",
    "team_a_score",
    "team_b_score",
    "result_winner_team_key",
    "overtime_periods",
    "site_type",
    "designated_home_team_key",
    "venue_key",
    "venue_id",
    "site_city",
    "site_state",
    "game_type",
    "postseason_round",
    "administrative_status",
    "administrative_note",
    "canonical_status",
    "notes",
}
VENUE_RELATIONSHIP_PATCH_FIELDS = {"venue_id", "venue_key"}

SOURCE_RESEARCH_PATCH_FIELDS = (
    "site_research_status",
    "site_research_basis",
)
SOURCE_PATCH_FIELDS = (
    set(SOURCE_ASSERTION_COPY_FIELDS)
    - {
        "source_program_key",
        "source_game_id",
        "raw_text",
    }
) | set(SOURCE_RESEARCH_PATCH_FIELDS)


class WorkflowError(RuntimeError):
    """A safe, user-correctable onboarding stop."""


COMPLETE_INSTITUTIONAL_SCOPE_HEADING = "## Complete institutional Research scope"
COMPLETE_INSTITUTIONAL_SCOPE_KIND = "COMPLETE_INSTITUTIONAL_RESEARCH_SCOPE_V1"
COMPLETE_INSTITUTIONAL_PUBLICATION_UNIVERSE = "INCEPTION_THROUGH_PRESENT"
COMPLETE_INSTITUTIONAL_PRESERVATION_RULE = (
    "PRESERVE_ACCEPTED_PARENT_WORK_EXCEPT_GENUINE_CONTRADICTION"
)
COMPLETE_INSTITUTIONAL_TRANSITION_MODES = {
    "NEW_LANE",
    "IN_PROGRESS_RETROFIT",
    "FROZEN_SUCCESSOR",
}


def frozen_complete_institutional_scope_authority(
    repo: Path,
    school_key: str,
) -> dict[str, Any] | None:
    """Return hash-authenticated complete-institutional Research scope authority.

    Stage 4 serializes this structured payload into source-notes.md. The
    Integration Freeze authenticates those exact bytes, so Stage 2 may consume
    the payload mechanically without reopening Research or inferring inception
    from top-level scope.
    """

    source_notes_path = repo / "schools" / school_key / "source-notes.md"
    if not source_notes_path.is_file():
        return None
    source_notes = source_notes_path.read_text(encoding="utf-8")
    if COMPLETE_INSTITUTIONAL_SCOPE_HEADING not in source_notes:
        return None

    manifest_path = repo / ".onboarding" / school_key / "integration-freeze.json"
    if not manifest_path.is_file():
        raise WorkflowError(
            "complete institutional scope authority requires the Integration Freeze manifest"
        )
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise WorkflowError(
            "cannot read Integration Freeze complete institutional scope authority"
        ) from exc
    if (
        manifest.get("status") != "INTEGRATION_FROZEN"
        or manifest.get("school_key") != school_key
    ):
        raise WorkflowError(
            "Integration Freeze complete institutional scope authority identity mismatch"
        )
    package_hashes = manifest.get("package_member_sha256")
    expected_notes_hash = (
        str(package_hashes.get("source-notes.md", "")).strip()
        if isinstance(package_hashes, dict)
        else ""
    )
    if (
        not re.fullmatch(r"[0-9a-f]{64}", expected_notes_hash)
        or sha256_file(source_notes_path) != expected_notes_hash
    ):
        raise WorkflowError(
            "complete institutional scope authority does not match frozen source-notes.md"
        )

    section = source_notes.split(COMPLETE_INSTITUTIONAL_SCOPE_HEADING, 1)[1]
    next_heading = re.search(r"\n##\s+", section)
    if next_heading is not None:
        section = section[: next_heading.start()]
    payload_blocks = re.findall(
        r"```json\s*(\{.*?\})\s*```",
        section,
        flags=re.DOTALL,
    )
    if len(payload_blocks) != 1:
        raise WorkflowError(
            "complete institutional scope authority requires exactly one structured JSON payload"
        )
    try:
        payload = json.loads(payload_blocks[0])
    except json.JSONDecodeError as exc:
        raise WorkflowError(
            "complete institutional scope authority contains invalid JSON"
        ) from exc
    if not isinstance(payload, dict):
        raise WorkflowError(
            "complete institutional scope authority must be a JSON object"
        )

    if (
        payload.get("schema_version") != 1
        or payload.get("kind") != COMPLETE_INSTITUTIONAL_SCOPE_KIND
    ):
        raise WorkflowError("complete institutional scope authority schema mismatch")
    if payload.get("school_key") != school_key:
        raise WorkflowError("complete institutional scope authority school mismatch")

    manifest_research_base = str(manifest.get("research_base_sha", "")).strip()
    payload_research_base = str(payload.get("research_base_sha", "")).strip()
    if (
        not re.fullmatch(r"[0-9a-f]{40}", manifest_research_base)
        or payload_research_base != manifest_research_base
    ):
        raise WorkflowError(
            "complete institutional scope authority research-base mismatch"
        )

    raw_inception = str(payload.get("program_inception_season", "")).strip()
    try:
        inception = normalize_scope_season(raw_inception)
    except ValueError as exc:
        raise WorkflowError(
            "complete institutional scope authority has invalid program inception season"
        ) from exc
    if not str(payload.get("top_level_scope", "")).strip():
        raise WorkflowError(
            "complete institutional scope authority lacks accepted top-level scope"
        )
    if payload.get("publication_universe") != COMPLETE_INSTITUTIONAL_PUBLICATION_UNIVERSE:
        raise WorkflowError(
            "complete institutional scope authority has invalid publication universe"
        )

    mode = str(payload.get("transition_mode", "")).strip()
    if mode not in COMPLETE_INSTITUTIONAL_TRANSITION_MODES:
        raise WorkflowError(
            "complete institutional scope authority has invalid transition mode"
        )
    if payload.get("preservation_rule") != COMPLETE_INSTITUTIONAL_PRESERVATION_RULE:
        raise WorkflowError(
            "complete institutional scope authority has invalid preservation rule"
        )
    parent_hash = str(payload.get("parent_artifact_sha256", "")).strip().lower()
    if mode in {"IN_PROGRESS_RETROFIT", "FROZEN_SUCCESSOR"}:
        if not re.fullmatch(r"[0-9a-f]{64}", parent_hash):
            raise WorkflowError(
                "complete institutional scope authority requires preserved parent hash"
            )
    elif parent_hash and not re.fullmatch(r"[0-9a-f]{64}", parent_hash):
        raise WorkflowError(
            "complete institutional scope authority has invalid parent hash"
        )
    # Normalize only the planning value; the frozen source-notes payload and
    # Integration Freeze hash remain immutable historical provenance.
    return {**payload, "program_inception_season": inception}


def accepted_top_level_scope_expression(program: dict[str, str]) -> str:
    """Render the settled program-row top-level authority in Research scope syntax."""

    intervals = program.get("history_scope_intervals", "").strip()
    if intervals:
        return intervals
    start = program.get("history_start_season", "").strip()
    if not valid_season_label(start):
        return ""
    if program.get("history_scope_basis", "").strip() == "ALWAYS_TOP_LEVEL_FROM_INCEPTION":
        return "INCEPTION+"
    return f"{start[:5]}{start[7:9]}+"


def stage2_program_for_planning(
    repo: Path,
    school_key: str,
    program: dict[str, str],
) -> dict[str, str]:
    """Project frozen complete-institutional coverage without mutating tracked state."""

    projected = dict(program)
    if projected.get("history_coverage_status", "").strip() != "UNMIGRATED":
        return projected

    authority = frozen_complete_institutional_scope_authority(repo, school_key)
    if authority is None:
        return projected
    if projected.get("public_page_enabled", "").strip() == "Yes":
        raise WorkflowError(
            "UNMIGRATED complete institutional authority cannot describe an enabled page"
        )
    if projected.get("history_scope_status", "").strip() != "OWNER_CONFIRMED":
        raise WorkflowError(
            "complete institutional planning requires owner-confirmed top-level scope"
        )

    frozen_top_level_scope = str(authority["top_level_scope"]).strip()
    accepted_top_level_scope = accepted_top_level_scope_expression(projected)
    if (
        not accepted_top_level_scope
        or frozen_top_level_scope != accepted_top_level_scope
    ):
        raise WorkflowError(
            "frozen complete institutional top-level scope conflicts with accepted program scope"
        )

    inception = str(authority["program_inception_season"]).strip()
    existing_inception = projected.get("program_inception_season", "").strip()
    if existing_inception and existing_inception != inception:
        raise WorkflowError(
            "UNMIGRATED program_inception_season conflicts with frozen complete institutional authority"
        )

    projected["program_inception_season"] = inception
    projected["history_coverage_status"] = "COMPLETE_INSTITUTIONAL"
    return projected


def prepare_publication_coverage_transition(
    program: dict[str, str],
    *,
    repo: Path | None = None,
    school_key: str | None = None,
) -> bool:
    """Migrate settled frozen coverage metadata at Gate 1 apply."""
    status = program.get("history_coverage_status", "").strip()
    if status != "UNMIGRATED":
        return False

    if repo is not None and school_key:
        projected = stage2_program_for_planning(repo, school_key, program)
        if projected.get("history_coverage_status", "").strip() == "COMPLETE_INSTITUTIONAL":
            program["program_inception_season"] = projected[
                "program_inception_season"
            ]
            program["history_coverage_status"] = "COMPLETE_INSTITUTIONAL"
            return True

    start = program.get("history_start_season", "").strip()
    basis = program.get("history_scope_basis", "").strip()
    intervals = program.get("history_scope_intervals", "").strip()
    scope_status = program.get("history_scope_status", "").strip()
    existing_inception = program.get("program_inception_season", "").strip()
    if (
        scope_status != "OWNER_CONFIRMED"
        or basis != "ALWAYS_TOP_LEVEL_FROM_INCEPTION"
        or intervals
        or not valid_season_label(start)
    ):
        raise WorkflowError(
            "cannot enable publication for UNMIGRATED program without settled "
            "ALWAYS_TOP_LEVEL_FROM_INCEPTION authority"
        )
    if existing_inception and existing_inception != start:
        raise WorkflowError(
            "UNMIGRATED program_inception_season conflicts with settled INCEPTION+ start"
        )

    program["program_inception_season"] = start
    program["history_coverage_status"] = "COMPLETE_INSTITUTIONAL"
    return True


def read_csv_table(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        return list(reader.fieldnames or []), list(reader)


def read_csv(path: Path) -> list[dict[str, str]]:
    return read_csv_table(path)[1]


def project_accomplishment_patch(
    repo: Path,
    school_key: str,
    patch: dict[str, Any],
) -> dict[str, str]:
    """Project and validate one decision-bound accomplishment value correction."""

    if not patch:
        raise WorkflowError(
            "APPLY_ACCOMPLISHMENT_PATCH requires a nonempty accomplishment patch"
        )
    unknown = sorted(set(patch) - ACCOMPLISHMENT_PATCH_FIELDS)
    if unknown:
        raise WorkflowError(
            "forbidden accomplishment patch fields: " + ", ".join(unknown)
        )

    rows = read_csv(repo / "data/reference/program-accomplishments.csv")
    current = next(
        (row for row in rows if row.get("program_key") == school_key),
        None,
    )
    if current is None:
        raise WorkflowError(
            f"{school_key}: accomplishment reference row is missing"
        )

    projected = dict(current)
    changed = False
    for field, value in patch.items():
        normalized = str(value).strip()
        if projected.get(field, "").strip() != normalized:
            changed = True
        projected[field] = normalized
    if not changed:
        raise WorkflowError(
            "APPLY_ACCOMPLISHMENT_PATCH must change at least one accomplishment value"
        )

    counts: dict[str, int] = {}
    for field in ACCOMPLISHMENT_COUNT_PATCH_FIELDS:
        raw = projected.get(field, "").strip()
        if not re.fullmatch(r"\d+", raw):
            raise WorkflowError(
                f"{field} must remain a nonnegative integer after accomplishment patch"
            )
        counts[field] = int(raw)

    appearances = counts["ncaa_tournament_appearances"]
    final_fours = counts["final_four_appearances"]
    championships = counts["national_championships"]
    if championships > final_fours or final_fours > appearances:
        raise WorkflowError(
            "accomplishment patch leaves championships/final fours/appearances inconsistent"
        )

    finish = projected.get("best_finish_key", "").strip()
    year = projected.get("best_finish_year", "").strip()
    if finish and finish not in BEST_FINISH_RANK:
        raise WorkflowError(f"unknown best_finish_key {finish!r}")
    if appearances == 0:
        if finish or year:
            raise WorkflowError(
                "zero NCAA appearances requires blank best_finish_key and best_finish_year"
            )
    else:
        if not finish or not re.fullmatch(r"\d{4}", year):
            raise WorkflowError(
                "positive NCAA appearances requires a valid best_finish_key and four-digit best_finish_year"
            )
    if championships and finish != "NATIONAL_CHAMPION":
        raise WorkflowError(
            "national championships require NATIONAL_CHAMPION best finish"
        )
    if finish == "NATIONAL_CHAMPION" and championships == 0:
        raise WorkflowError(
            "NATIONAL_CHAMPION best finish requires a national championship"
        )
    if (
        finish
        and BEST_FINISH_RANK.get(finish, 0) >= BEST_FINISH_RANK["FINAL_FOUR"]
        and final_fours == 0
    ):
        raise WorkflowError(
            "Final Four-or-better accomplishment patch requires a Final Four appearance"
        )
    return projected


def write_csv_preserving_format(
    path: Path,
    fieldnames: list[str] | tuple[str, ...],
    rows: Iterable[dict[str, str]],
) -> None:
    original = path.read_bytes() if path.exists() else b""
    has_bom = original.startswith(b"\xef\xbb\xbf")
    line_ending = "\r\n" if b"\r\n" in original else "\n"
    encoding = "utf-8-sig" if has_bom else "utf-8"
    temporary = path.with_suffix(path.suffix + ".tmp")
    with temporary.open("w", newline="", encoding=encoding) as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=list(fieldnames),
            lineterminator=line_ending,
        )
        writer.writeheader()
        for row in rows:
            writer.writerow({field: row.get(field, "") for field in fieldnames})
    temporary.replace(path)


def canonical_json(value: Any) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def sha256_text(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def frozen_venue_split_authority(
    repo: Path,
    school_key: str,
) -> dict[str, dict[str, str]]:
    """Recover trusted per-game split assignments from INTEGRATION_FROZEN.

    Planning and ingestion deliberately share one dependency-neutral authority
    loader so the disposable apply path cannot forget frozen per-game split
    assignments that preflight already authenticated.
    """

    try:
        return load_shared_frozen_venue_split_authority(repo, school_key)
    except FrozenVenueSplitAuthorityError as exc:
        raise WorkflowError(str(exc)) from exc


def frozen_owner_final_date_directives(
    repo: Path,
    school_key: str,
) -> dict[str, dict[str, str]]:
    """Recover exact-date directives already frozen as owner-final Research authority.

    The six-file Research package deliberately leaves these game fields unchanged
    until Implementation. Only an exact owner-final directive line in the
    hash-authenticated frozen source-notes.md may create this Stage 2 capability.
    """
    source_notes_path = repo / "schools" / school_key / "source-notes.md"
    if not source_notes_path.is_file():
        return {}

    parsed: dict[str, dict[str, str]] = {}
    for raw_line in source_notes_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        match = OWNER_FINAL_DIRECTIVE_RE.fullmatch(line)
        if match is None:
            continue
        kind = match.group("kind")
        if "GAME_DATE" not in kind:
            continue
        date_match = OWNER_FINAL_EXACT_DATE_RE.search(match.group("body"))
        if date_match is None:
            continue
        source_id = match.group("source_game_id")
        entry = {
            "game_date": date_match.group("game_date"),
            "directive_kind": kind,
            "directive_line": line,
            "directive_sha256": sha256_text(line),
        }
        prior = parsed.get(source_id)
        if prior is not None and prior != entry:
            raise WorkflowError(
                f"owner-final date authority conflicts for source game {source_id}"
            )
        parsed[source_id] = entry

    if not parsed:
        return {}

    manifest_path = repo / ".onboarding" / school_key / "integration-freeze.json"
    if not manifest_path.is_file():
        raise WorkflowError(
            "owner-final date authority requires the Integration Freeze manifest"
        )
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise WorkflowError(
            "cannot read Integration Freeze owner-final date authority"
        ) from exc
    if (
        manifest.get("status") != "INTEGRATION_FROZEN"
        or manifest.get("school_key") != school_key
    ):
        raise WorkflowError(
            "Integration Freeze owner-final date authority identity mismatch"
        )
    package_hashes = manifest.get("package_member_sha256")
    expected_notes_hash = (
        str(package_hashes.get("source-notes.md", "")).strip()
        if isinstance(package_hashes, dict)
        else ""
    )
    if (
        not re.fullmatch(r"[0-9a-f]{64}", expected_notes_hash)
        or sha256_file(source_notes_path) != expected_notes_hash
    ):
        raise WorkflowError(
            "owner-final date authority does not match frozen source-notes.md"
        )

    source_rows = {
        row.get("source_game_id", "").strip(): row
        for row in read_csv(repo / "schools" / school_key / "source-games.csv")
        if row.get("source_game_id", "").strip()
    }
    for source_id, directive in parsed.items():
        source = source_rows.get(source_id)
        if source is None or source.get("source_program_key", "").strip() != school_key:
            raise WorkflowError(
                f"owner-final date authority references unknown source game {source_id}"
            )
        original = source.get("game_date", "").strip()
        corrected = directive["game_date"]
        try:
            old_day = dt.date.fromisoformat(original)
            new_day = dt.date.fromisoformat(corrected)
        except ValueError as exc:
            raise WorkflowError(
                f"{source_id}: owner-final new-game date authority requires exact ISO dates"
            ) from exc
        if old_day == new_day:
            raise WorkflowError(
                f"{source_id}: owner-final date directive does not change the frozen date"
            )
        season = source.get("season_label", "").strip()
        season_match = re.fullmatch(r"(\d{4})-(\d{4})", season)
        if (
            season_match is None
            or int(season_match.group(2)) != int(season_match.group(1)) + 1
        ):
            raise WorkflowError(
                f"{source_id}: owner-final date directive requires a valid season"
            )
        expected_year = (
            int(season_match.group(1))
            if new_day.month >= 7
            else int(season_match.group(2))
        )
        if new_day.year != expected_year:
            raise WorkflowError(
                f"{source_id}: owner-final date directive cannot change the season"
            )

    return parsed


def plan_input_paths(repo: Path, school_key: str) -> list[Path]:
    school = repo / "schools" / school_key
    paths = [school / name for name in REQUIRED_PACKAGE_FILES]
    paths.extend(
        [
            repo / "data/canonical/games.csv",
            repo / "data/reconciliation/discrepancies.csv",
            repo / "data/reference/programs.csv",
            repo / "data/reference/program-names.csv",
            repo / "data/reference/program-accomplishments.csv",
            repo / "data/reference/conference-membership.csv",
            repo / "data/reference/conferences.csv",
            repo / "data/reference/venues.csv",
            repo / "data/reference/venue-names.csv",
            repo / "tools/administrative_status.py",
            repo / "tools/build_site_data.py",
            repo / "tools/conference_reference.py",
            repo / "tools/game_assertion_store.py",
            repo / "tools/ingest_school.py",
            repo / "tools/location_safety.py",
            repo / "tools/ncaa_safety.py",
            repo / "tools/onboard_school.py",
            repo / "tools/onboarding_plan.py",
            repo / "tools/program_history.py",
            repo / "tools/validate_data.py",
            repo / "tools/verify_program_accomplishments.py",
            # Chronology publication, acceptance, and exact successor proof
            # are transitive inputs to newly sealed plans, not mutable notes.
            repo / "tools/primary_home_history.py",
            repo / "tools/home_arena_annotation_overrides.py",
            repo / "tools/home_chronology_contract.py",
            repo / "tools/home_chronology_accounting.py",
            repo / "tools/home_chronology_applicability.py",
            repo / "tools/home_chronology_publication_authority.py",
            repo / "tools/expansion_venue_phase0_contract.py",
            repo / "tools/all_history_expansion_display_successor_guard.py",
            repo / "tools/integration_freeze_guard.py",
            repo / "tools/site_completeness.py",
            repo / "tools/plan_home_chronology_remediation.py",
            repo / "tools/apply_home_chronology_remediation.py",
            repo / "tools/venue_reference.py",
        ]
    )
    # Bind the complete assertion-store population, not only the historical
    # monolithic file. Preserve the legacy MISSING fingerprint for absent stores.
    legacy_assertions = repo / "data/evidence/game-assertions.csv"
    if legacy_assertions.is_file():
        paths.extend(repo / path.relative_to(repo.resolve()) for path in assertion_paths(repo))
    else:
        paths.append(legacy_assertions)
    # The revised expansion inverse is carried in the ignored Integration
    # Freeze, which is separately authenticated and copied by the guarded
    # runner. Bind those exact bytes in the new plan as well. Legacy manifests
    # retain their existing transport rules; never rewrite an archived seal.
    freeze_path = repo / ".onboarding" / school_key / "integration-freeze.json"
    if freeze_path.is_file():
        try:
            manifest = json.loads(freeze_path.read_bytes())
            if not isinstance(manifest, dict):
                raise ValueError("Integration Freeze must be an object")
            from expansion_venue_phase0_contract import validate_relationship_rebase_inputs
            if (validate_relationship_rebase_inputs(manifest) is not None
                    or "principal_chronology_identity_proof" in manifest):
                paths.append(freeze_path)
            if "venue_relationship_contract" in manifest:
                paths.append(freeze_path.with_name("phase0-preview.json"))
            receipt = manifest.get("owner_preintegration_correction") or {}
            if receipt.get("kind") == RECEIPT_KIND:
                if freeze_path not in paths:
                    paths.append(freeze_path)
                paths.append(repo / "tools/expansion_identity_dispositions.py")
        except (ValueError, KeyError, TypeError, IndexError) as exc:
            raise WorkflowError(f"invalid relationship authority for plan fingerprint: {exc}") from exc
    return paths


def input_fingerprint(repo: Path, school_key: str) -> dict[str, Any]:
    entries: dict[str, str] = {}
    for path in plan_input_paths(repo, school_key):
        relative = path.relative_to(repo).as_posix()
        entries[relative] = sha256_file(path) if path.is_file() else "MISSING"
    try:
        git_head = subprocess.check_output(
            ["git", "rev-parse", "HEAD"],
            cwd=repo,
            text=True,
            stderr=subprocess.DEVNULL,
        ).strip()
    except (OSError, subprocess.CalledProcessError):
        git_head = "[not-a-git-worktree]"
    digest = sha256_text(
        canonical_json(
            {
                "workflow_version": WORKFLOW_VERSION,
                "school_key": school_key,
                "git_head": git_head,
                "files": entries,
            }
        )
    )
    return {"sha256": digest, "git_head": git_head, "files": entries}


def _season_is_valid(value: str) -> bool:
    match = re.fullmatch(r"(\d{4})-(\d{4})", value)
    return bool(match and int(match.group(2)) == int(match.group(1)) + 1)


def _truthy_flag(value: str) -> bool:
    return (value or "").strip().lower() in {"true", "yes", "1", "y"}


def current_d1_opponent_key_errors(
    programs: list[dict[str, str]],
    opponents: list[dict[str, str]],
) -> list[str]:
    """Require package current-D1 metadata to agree with the global registry."""

    registry = {
        row.get("program_key", "").strip(): row
        for row in programs
        if row.get("program_key", "").strip()
    }
    current_d1 = {
        key
        for key, row in registry.items()
        if _truthy_flag(row.get("current_d1", ""))
    }

    errors: list[str] = []

    for line_number, row in enumerate(opponents, start=2):
        key = row.get("canonical_opponent_key", "").strip()
        stored_current = _truthy_flag(row.get("current_d1", ""))

        if stored_current and key not in registry:
            errors.append(
                f"opponents.csv line {line_number}: current-D1 opponent "
                f"key {key!r} is absent from programs.csv"
            )
            continue

        if stored_current and key not in current_d1:
            errors.append(
                f"opponents.csv line {line_number}: opponent key {key!r} "
                "is marked current D1 in the school package but is not "
                "current D1 in programs.csv"
            )
            continue

        if key in current_d1 and not stored_current:
            errors.append(
                f"opponents.csv line {line_number}: opponent key {key!r} "
                "is current D1 in programs.csv but the school package "
                "does not mark it current D1"
            )

    return errors


_EXHIBITION_WORD_RE = re.compile(r"\bexhib(?:ition|itions)?\b", re.IGNORECASE)
_EXHIBITION_NONGAME_PATTERNS = (
    re.compile(
        r"\b(?:preseason\s+)?exhibitions?\s+(?:were\s+)?excluded\b",
        re.IGNORECASE,
    ),
    re.compile(
        r"\bexcluding\s+(?:preseason\s+)?exhibitions?\b",
        re.IGNORECASE,
    ),
    re.compile(
        r"\b(?:sports\s+and\s+)?exhibition\s+(?:complex|center|centre|hall)\b",
        re.IGNORECASE,
    ),
    re.compile(
        r"\bexhibitions?\s+and\s+foreign-tour\s+games\s+are\s+excluded\b",
        re.IGNORECASE,
    ),
    re.compile(
        r"\bexhibition\s+vs\s+[^.;]+?\s+on\s+\d{4}-\d{2}-\d{2}\s+excluded\b",
        re.IGNORECASE,
    ),
    re.compile(
        r"\bno\s+explicit\s+non-exhibition\s+classification\b",
        re.IGNORECASE,
    ),
    re.compile(
        r"\bdoes\s+not\s+designate\s+(?:it|the\s+game)\s+as\s+an?\s+exhibition\b",
        re.IGNORECASE,
    ),
    re.compile(
        r"\bexhibition\s+evidence\s+is\s+comparator\s+only\b",
        re.IGNORECASE,
    ),
    re.compile(
        r"\bplus\s+one\s+exhibition\b",
        re.IGNORECASE,
    ),
)


def exhibition_warning_required(
    raw_text: str,
    event_or_tournament: str,
    notes: str,
) -> bool:
    """Return whether exhibition wording still describes the game after safe exclusions.

    The warning is intended to catch possible non-competitive exhibition rows, not venue
    proper names such as "Sports and Exhibition Complex" or explicit provenance notes
    stating that preseason exhibitions were excluded from the competitive universe.
    """

    audit_text = " ".join(
        [raw_text or "", event_or_tournament or "", notes or ""]
    )
    for pattern in _EXHIBITION_NONGAME_PATTERNS:
        audit_text = pattern.sub(" ", audit_text)
    return _EXHIBITION_WORD_RE.search(audit_text) is not None


def score_result_consistency_issue(row: dict[str, str]) -> dict[str, str] | None:
    """Return a structured score/result contradiction, if one exists."""

    team_score = row.get("team_score", "").strip()
    opponent_score = row.get("opponent_score", "").strip()
    played_result = row.get("played_result", "").strip().upper()
    if not team_score or not opponent_score or not played_result:
        return None
    try:
        team_number = int(team_score)
        opponent_number = int(opponent_score)
    except ValueError:
        return None
    expected_result = (
        "W"
        if team_number > opponent_number
        else "L"
        if opponent_number > team_number
        else "T"
    )
    if played_result == expected_result:
        return None
    return {
        "source_game_id": row.get("source_game_id", "").strip(),
        "team_score": team_score,
        "opponent_score": opponent_score,
        "played_result": played_result,
        "score_implied_result": expected_result,
    }


CORRECTION_WORKFLOW_KIND = "POST_PUBLICATION_CORRECTION"
PACKAGE_ONLY_CORRECTION_MODE = "PACKAGE_ONLY_FIELD"
PACKAGE_ONLY_CORRECTION_KIND = "PACKAGE_ONLY_FIELD_CORRECTION"
PACKAGE_ONLY_CORRECTION_MEMBERS = frozenset({"conferences.csv"})


def _package_only_correction_context(
    repo: Path,
    school_key: str,
) -> dict[str, Any] | None:
    """Authenticate one staged package-only correction without source-game authority."""

    manifest_path = repo / ".onboarding" / school_key / "integration-freeze.json"
    if not manifest_path.is_file():
        return None
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("workflow_kind") != CORRECTION_WORKFLOW_KIND:
        return None
    if manifest.get("correction_mode") != PACKAGE_ONLY_CORRECTION_MODE:
        return None
    if (
        manifest.get("status") != "INTEGRATION_FROZEN"
        or manifest.get("school_key") != school_key
    ):
        raise WorkflowError("invalid package-only correction Integration Freeze")
    ids = manifest.get("correction_source_game_ids")
    members = manifest.get("correction_package_members")
    if ids != [] or members != ["conferences.csv"]:
        raise WorkflowError(
            "package-only correction must have zero source IDs and exactly "
            "conferences.csv authority"
        )
    research_base_sha = str(manifest.get("research_base_sha", "")).strip()
    if not re.fullmatch(r"[0-9a-f]{40}", research_base_sha):
        raise WorkflowError("invalid package-only correction research_base_sha")
    guards: list[dict[str, Any]] = []
    for key in (
        "pre_correction_source_semantic_guard",
        "source_game_semantic_guard",
    ):
        guard = manifest.get(key)
        if (
            not isinstance(guard, dict)
            or guard.get("schema_version") != 1
            or not isinstance(guard.get("snapshot"), dict)
        ):
            raise WorkflowError(
                f"invalid package-only correction {key}"
            )
        snapshot = guard["snapshot"]
        expected_hash = str(guard.get("snapshot_sha256", "")).strip()
        actual_hash = sha256_text(canonical_json(snapshot))
        if (
            not re.fullmatch(r"[0-9a-f]{64}", expected_hash)
            or expected_hash != actual_hash
        ):
            raise WorkflowError(
                f"package-only correction {key} hash mismatch"
            )
        guards.append(snapshot)
    if guards[0] != guards[1]:
        raise WorkflowError(
            "package-only correction may not change source-game semantics"
        )

    expected = manifest.get("package_member_sha256")
    if not isinstance(expected, dict):
        raise WorkflowError("package-only correction lacks package member hashes")
    for name in REQUIRED_PACKAGE_FILES:
        wanted = str(expected.get(name, "")).strip()
        path = repo / "schools" / school_key / name
        if (
            not re.fullmatch(r"[0-9a-f]{64}", wanted)
            or not path.is_file()
            or sha256_file(path) != wanted
        ):
            raise WorkflowError(
                f"package-only correction package member changed: {name}"
            )
    correction_diff_sha256 = str(
        manifest.get("correction_diff_sha256", "")
    ).strip()
    if not re.fullmatch(r"[0-9a-f]{64}", correction_diff_sha256):
        raise WorkflowError("invalid package-only correction diff SHA")
    return {
        "research_base_sha": research_base_sha,
        "correction_package_members": list(members),
        "correction_diff_sha256": correction_diff_sha256,
    }


def _correction_unchanged_published_source_ids(
    repo: Path,
    school_key: str,
    game_fields: list[str],
    games: list[dict[str, str]],
) -> set[str]:
    """Return exact unchanged baseline rows for a verified correction integration.

    This is deliberately narrower than a general validation bypass. Standard/new-school
    workflows return an empty set. Correction rows themselves, and any legacy row whose
    full package representation differs from the immutable published baseline, remain
    subject to the ordinary current validator.
    """

    manifest_path = repo / ".onboarding" / school_key / "integration-freeze.json"
    if not manifest_path.is_file():
        return set()

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("workflow_kind") != CORRECTION_WORKFLOW_KIND:
        return set()
    if manifest.get("status") != "INTEGRATION_FROZEN":
        raise WorkflowError(
            "correction Integration Freeze must have status INTEGRATION_FROZEN "
            "before Stage 2 package scoping"
        )
    if manifest.get("school_key") != school_key:
        raise WorkflowError("correction Integration Freeze belongs to another school")

    research_base_sha = str(manifest.get("research_base_sha", "")).strip()
    correction_ids = {
        str(value).strip()
        for value in manifest.get("correction_source_game_ids", [])
        if str(value).strip()
    }
    package_only = _package_only_correction_context(repo, school_key)
    if not research_base_sha or (not correction_ids and package_only is None):
        raise WorkflowError(
            "correction Integration Freeze lacks research_base_sha or "
            "correction_source_game_ids"
        )

    relative = f"schools/{school_key}/source-games.csv"
    try:
        baseline_text = subprocess.check_output(
            ["git", "show", f"{research_base_sha}:{relative}"],
            cwd=repo,
            text=True,
            encoding="utf-8-sig",
            stderr=subprocess.PIPE,
        )
    except (OSError, subprocess.CalledProcessError) as exc:
        raise WorkflowError(
            "cannot read immutable published source baseline for correction Stage 2"
        ) from exc

    reader = csv.DictReader(io.StringIO(baseline_text, newline=""))
    baseline_fields = list(reader.fieldnames or [])
    if baseline_fields != list(game_fields):
        raise WorkflowError(
            "correction source-games.csv header differs from immutable published baseline"
        )
    baseline_rows = {
        row.get("source_game_id", "").strip(): row
        for row in reader
        if row.get("source_game_id", "").strip()
    }

    unchanged: set[str] = set()
    for row in games:
        source_id = row.get("source_game_id", "").strip()
        if (
            source_id
            and source_id not in correction_ids
            and source_id in baseline_rows
            and row == baseline_rows[source_id]
        ):
            unchanged.add(source_id)
    return unchanged



def _expansion_unchanged_published_source_ids(
    repo: Path,
    school_key: str,
    game_fields: list[str],
    games: list[dict[str, str]],
) -> set[str]:
    """Return exact unchanged inherited rows for a frozen All-History expansion.

    This is not a general expansion validation bypass. It authenticates the immutable
    pre-expansion source-games.csv at the freeze's research_base_sha against the exact
    baseline package hash, requires the frozen inherited/supplemental row counts to match
    the current package population, and exempts only current rows that are byte-for-byte
    equal at the CSV-field level to that immutable published baseline. Supplemental rows
    and any changed inherited row remain subject to ordinary current validation.
    """

    manifest_path = repo / ".onboarding" / school_key / "integration-freeze.json"
    if not manifest_path.is_file():
        return set()

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("kind") != EXPANSION_INTEGRATION_FREEZE_KIND:
        return set()
    if manifest.get("status") != "INTEGRATION_FROZEN":
        raise WorkflowError(
            "expansion Integration Freeze must have status INTEGRATION_FROZEN "
            "before Stage 2 package scoping"
        )
    if manifest.get("school_key") != school_key:
        raise WorkflowError("expansion Integration Freeze belongs to another school")

    research_base_sha = str(manifest.get("research_base_sha", "")).strip()
    if not re.fullmatch(r"[0-9a-f]{40}", research_base_sha):
        raise WorkflowError("expansion Integration Freeze has invalid research_base_sha")

    preservation = manifest.get("source_preservation")
    if not isinstance(preservation, dict):
        raise WorkflowError("expansion Integration Freeze lacks source_preservation")
    try:
        inherited_count = int(preservation.get("inherited_count", -1))
        supplemental_count = int(preservation.get("supplemental_count", -1))
        combined_count = int(preservation.get("combined_count", -1))
    except (TypeError, ValueError) as exc:
        raise WorkflowError("expansion source_preservation counts are invalid") from exc
    if (
        inherited_count < 0
        or supplemental_count < 0
        or combined_count != inherited_count + supplemental_count
        or combined_count != len(games)
    ):
        raise WorkflowError("expansion source_preservation counts do not match package")

    baseline_hashes = manifest.get("baseline_package_member_sha256")
    expected_source_hash = (
        str(baseline_hashes.get("source-games.csv", "")).strip()
        if isinstance(baseline_hashes, dict)
        else ""
    )
    if not re.fullmatch(r"[0-9a-f]{64}", expected_source_hash):
        raise WorkflowError(
            "expansion Integration Freeze lacks exact baseline source-games hash"
        )

    relative = f"schools/{school_key}/source-games.csv"
    try:
        baseline_bytes = subprocess.check_output(
            ["git", "show", f"{research_base_sha}:{relative}"],
            cwd=repo,
            stderr=subprocess.PIPE,
        )
    except (OSError, subprocess.CalledProcessError) as exc:
        raise WorkflowError(
            "cannot read immutable published source baseline for expansion Stage 2"
        ) from exc
    if hashlib.sha256(baseline_bytes).hexdigest() != expected_source_hash:
        raise WorkflowError(
            "expansion immutable source baseline does not match frozen baseline hash"
        )

    baseline_text = baseline_bytes.decode("utf-8-sig")
    reader = csv.DictReader(io.StringIO(baseline_text, newline=""))
    baseline_fields = list(reader.fieldnames or [])
    if baseline_fields != list(game_fields):
        raise WorkflowError(
            "expansion source-games.csv header differs from immutable published baseline"
        )
    baseline_list = list(reader)
    baseline_rows = {
        row.get("source_game_id", "").strip(): row
        for row in baseline_list
        if row.get("source_game_id", "").strip()
    }
    if (
        len(baseline_list) != inherited_count
        or len(baseline_rows) != inherited_count
        or "" in baseline_rows
    ):
        raise WorkflowError(
            "expansion immutable published baseline row population is invalid"
        )

    unchanged: set[str] = set()
    for row in games:
        source_id = row.get("source_game_id", "").strip()
        if source_id and source_id in baseline_rows and row == baseline_rows[source_id]:
            unchanged.add(source_id)
    return unchanged

def _correction_inherited_current_d1_errors(repo: Path, school_key: str) -> set[str]:
    """Return only opponent metadata errors proven present in published baseline.

    This applies solely to a verified post-publication correction whose complete
    opponents.csv is byte-identical to the immutable published package. A mismatch
    introduced by a changed current-D1 registry cannot be inherited from baseline.
    Ordinary onboarding and changed opponent packages retain strict validation.
    """
    manifest_path = repo / ".onboarding" / school_key / "integration-freeze.json"
    if not manifest_path.is_file():
        return set()
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("workflow_kind") != CORRECTION_WORKFLOW_KIND:
        return set()
    if (
        manifest.get("status") != "INTEGRATION_FROZEN"
        or manifest.get("school_key") != school_key
    ):
        raise WorkflowError("invalid correction Integration Freeze for opponent metadata")

    expected = str(manifest.get("package_member_sha256", {}).get("opponents.csv", ""))
    if not re.fullmatch(r"[0-9a-f]{64}", expected):
        return set()  # Missing authority cannot grandfather any opponent errors.
    current_file = repo / "schools" / school_key / "opponents.csv"
    if sha256_file(current_file) != expected:
        return set()
    research_base = str(manifest.get("research_base_sha", ""))
    if not re.fullmatch(r"[0-9a-f]{40}", research_base):
        raise WorkflowError("invalid published correction baseline SHA")

    try:
        published_opponents = subprocess.check_output(
            ["git", "show", f"{research_base}:schools/{school_key}/opponents.csv"],
            cwd=repo, stderr=subprocess.PIPE,
        )
        published_programs = subprocess.check_output(
            ["git", "show", f"{research_base}:data/reference/programs.csv"],
            cwd=repo, stderr=subprocess.PIPE,
        )
    except (OSError, subprocess.CalledProcessError) as exc:
        raise WorkflowError("cannot read immutable correction opponent/D1 baseline") from exc

    if published_opponents != current_file.read_bytes():
        return set()

    def rows(data: bytes) -> list[dict[str, str]]:
        return list(csv.DictReader(io.StringIO(data.decode("utf-8-sig"), newline="")))

    return set(current_d1_opponent_key_errors(
        rows(published_programs), rows(published_opponents)
    ))


def _correction_assertion_reconciliation_context(
    repo: Path,
    school_key: str,
) -> dict[str, Any] | None:
    """Return verified correction snapshots used only to classify assertion drift.

    Ordinary/new-school workflows return None and retain the historical blocking
    behavior. A correction context is trusted only when both Integration Freeze
    semantic snapshots are present and their recorded hashes match their contents.
    """

    manifest_path = repo / ".onboarding" / school_key / "integration-freeze.json"
    if not manifest_path.is_file():
        return None

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("workflow_kind") != CORRECTION_WORKFLOW_KIND:
        return None
    if manifest.get("status") != "INTEGRATION_FROZEN":
        raise WorkflowError(
            "correction Integration Freeze must have status INTEGRATION_FROZEN "
            "before Stage 2 assertion reconciliation"
        )
    if manifest.get("school_key") != school_key:
        raise WorkflowError("correction Integration Freeze belongs to another school")

    correction_ids = {
        str(value).strip()
        for value in manifest.get("correction_source_game_ids", [])
        if str(value).strip()
    }
    package_only = _package_only_correction_context(repo, school_key)
    if not correction_ids and package_only is None:
        raise WorkflowError(
            "correction Integration Freeze lacks correction_source_game_ids"
        )

    snapshots: dict[str, dict[str, Any]] = {}
    for key in (
        "pre_correction_source_semantic_guard",
        "source_game_semantic_guard",
    ):
        guard = manifest.get(key)
        if not isinstance(guard, dict) or not isinstance(guard.get("snapshot"), dict):
            raise WorkflowError(
                f"correction Integration Freeze lacks verified {key} snapshot"
            )
        snapshot = guard["snapshot"]
        expected_hash = str(guard.get("snapshot_sha256", "")).strip()
        actual_hash = sha256_text(canonical_json(snapshot))
        if not re.fullmatch(r"[0-9a-f]{64}", expected_hash) or expected_hash != actual_hash:
            raise WorkflowError(
                f"correction Integration Freeze {key} snapshot hash mismatch"
            )
        fields = snapshot.get("fields")
        rows = snapshot.get("rows")
        if not isinstance(fields, list) or not isinstance(rows, dict):
            raise WorkflowError(
                f"correction Integration Freeze {key} snapshot is malformed"
            )
        if not set(SOURCE_ASSERTION_SYNC_FIELDS).issubset(set(fields)):
            raise WorkflowError(
                f"correction Integration Freeze {key} snapshot lacks assertion-sync fields"
            )
        snapshots[key] = {
            "fields": list(fields),
            "rows": rows,
            "sha256": actual_hash,
        }

    pre = snapshots["pre_correction_source_semantic_guard"]
    post = snapshots["source_game_semantic_guard"]
    if pre["fields"] != post["fields"]:
        raise WorkflowError(
            "correction Integration Freeze semantic snapshot field sets differ"
        )
    if package_only is not None:
        if pre["rows"] != post["rows"] or pre["sha256"] != post["sha256"]:
            raise WorkflowError(
                "package-only correction may not change source-game semantics"
            )
        return None
    missing_post = sorted(correction_ids - set(post["rows"]))
    if missing_post:
        raise WorkflowError(
            "correction Integration Freeze post-correction snapshot is missing "
            "correction source rows: "
            + ", ".join(missing_post[:20])
        )

    return {
        "correction_source_game_ids": correction_ids,
        "fields": post["fields"],
        "pre_rows": pre["rows"],
        "post_rows": post["rows"],
    }


def _is_authorized_correction_assertion_drift(
    context: dict[str, Any] | None,
    source: dict[str, str],
    assertion: dict[str, str],
    drift: dict[str, tuple[str, str]],
) -> bool:
    """Return whether drift is exactly the frozen correction delta awaiting Gate 1.

    The existing global assertion must still reproduce the immutable pre-correction
    source semantics. The tracked source row must reproduce the post-correction
    Integration Freeze semantics. Only assertion-sync fields actually changed by that
    exact baseline-to-frozen delta may differ.
    """

    if context is None or not drift:
        return False

    source_id = source.get("source_game_id", "").strip()
    if source_id not in context["correction_source_game_ids"]:
        return False

    pre = context["pre_rows"].get(source_id)
    post = context["post_rows"].get(source_id)
    if not isinstance(pre, dict) or not isinstance(post, dict):
        return False

    for field in context["fields"]:
        if source.get(field, "") != str(post.get(field, "")):
            return False

    for field in SOURCE_ASSERTION_SYNC_FIELDS:
        if assertion.get(field, "") != str(pre.get(field, "")):
            return False

    authorized_fields = {
        field
        for field in SOURCE_ASSERTION_SYNC_FIELDS
        if str(pre.get(field, "")) != str(post.get(field, ""))
    }
    if set(drift) != authorized_fields:
        return False

    return all(
        source_value == str(post.get(field, ""))
        and assertion_value == str(pre.get(field, ""))
        for field, (source_value, assertion_value) in drift.items()
    )


def _source_assertion_sync_issues(
    repo: Path,
    school_key: str,
    sources: list[dict[str, str]],
    assertions_by_source: dict[tuple[str, str], list[dict[str, str]]],
) -> tuple[list[str], list[str]]:
    """Classify source/global assertion drift without suppressing correction decisions."""

    context = _correction_assertion_reconciliation_context(repo, school_key)
    errors: list[str] = []
    warnings: list[str] = []

    for source in sources:
        pair = (school_key, source.get("source_game_id", ""))
        linked = assertions_by_source.get(pair, [])
        if len(linked) == 1:
            drift = assertion_drift(source, linked[0])
            if not drift:
                continue
            fields = ", ".join(sorted(drift))
            if _is_authorized_correction_assertion_drift(
                context, source, linked[0], drift
            ):
                warnings.append(
                    f"{pair[1]}: global assertion differs in {fields} "
                    "(authorized correction delta pending sealed reconciliation)"
                )
            else:
                errors.append(
                    f"{pair[1]}: global assertion differs in {fields}"
                )
        elif len(linked) > 1:
            errors.append(f"{pair[1]}: multiple global assertions exist")

    return errors, warnings


def validate_package(repo: Path, school_key: str) -> dict[str, Any]:
    """Run the permanent equivalent of the former pasted package-QA snippet."""

    school = repo / "schools" / school_key
    errors: list[str] = []
    warnings: list[str] = []
    source_consistency_issues: list[dict[str, str]] = []
    missing = [name for name in REQUIRED_PACKAGE_FILES if not (school / name).is_file()]
    if missing:
        return {
            "errors": ["Missing package files: " + ", ".join(missing)],
            "warnings": [],
            "source_consistency_issues": [],
            "counts": {},
        }

    game_fields, games = read_csv_table(school / "source-games.csv")
    _, partial_score_errors = source_score_authority(repo, school_key, games)
    errors.extend(partial_score_errors)
    _, opponents = read_csv_table(school / "opponents.csv")
    _, venues = read_csv_table(school / "venues.csv")
    _, conferences = read_csv_table(school / "conferences.csv")
    correction_legacy_ids = _correction_unchanged_published_source_ids(
        repo, school_key, game_fields, games
    )
    expansion_legacy_ids = _expansion_unchanged_published_source_ids(
        repo, school_key, game_fields, games
    )

    required_game_fields = {
        "source_game_id",
        "source_program_key",
        "season_label",
        "game_date",
        "normalized_opponent_key",
        "normalized_opponent_name",
        "team_score",
        "opponent_score",
        "played_result",
        "overtime_periods",
        "curated_site_type",
        "curated_game_type",
        "curated_postseason_round",
        "raw_text",
    }
    for field in sorted(required_game_fields - set(game_fields)):
        errors.append(f"source-games.csv missing column: {field}")

    source_ids = [row.get("source_game_id", "").strip() for row in games]
    if any(not value for value in source_ids):
        errors.append("source-games.csv contains a blank source_game_id")
    duplicates = sorted(
        value for value, count in Counter(source_ids).items() if value and count > 1
    )
    if duplicates:
        errors.append("Duplicate source_game_id values: " + ", ".join(duplicates[:10]))

    opponent_keys = {
        row.get("canonical_opponent_key", "").strip()
        for row in opponents
        if row.get("canonical_opponent_key", "").strip()
    }
    city_contamination_names = venue_names_for_city_contamination(venues)
    venue_names: set[str] = set()
    global_opponent_host_reference = None
    for row in venues:
        canonical_name = row.get("canonical_name", "").strip().casefold()
        if canonical_name:
            venue_names.add(canonical_name)
        for alias in row.get("aliases", "").split(";"):
            alias = alias.strip().casefold()
            if alias:
                venue_names.add(alias)
        if row.get("source_program_key", "").strip() not in {"", school_key}:
            errors.append(
                "venues.csv contains a row for another source program: "
                + row.get("source_program_key", "")
            )
        if location_pair_status(row.get("city", ""), row.get("state", "")) == "partial":
            errors.append(
                f"venue {row.get('venue_key', '[blank]')}: city/state must be both populated or both blank"
            )

    allowed_sites = {"SOURCE_PROGRAM_HOME", "OPPONENT_HOME", "NEUTRAL", "UNKNOWN"}
    allowed_types = {"REGULAR_SEASON", "CONFERENCE_TOURNAMENT", "NCAA_TOURNAMENT", "NIT", "POSTSEASON"}
    allowed_rounds = {
        "",
        "Play-in",
        "R64",
        "R32",
        "Sweet Sixteen",
        "Elite Eight",
        "Final Four",
        "Championship",
    }

    for line_number, row in enumerate(games, start=2):
        label = row.get("source_game_id", "").strip() or f"line {line_number}"
        if row.get("source_program_key", "").strip() != school_key:
            errors.append(f"{label}: wrong source_program_key")
        errors.extend(administrative_status_errors(row, label))
        season = row.get("season_label", "").strip()
        if not _season_is_valid(season):
            errors.append(f"{label}: invalid season_label {season!r}")
        game_date = row.get("game_date", "").strip()
        if game_date:
            try:
                dt.date.fromisoformat(game_date)
            except ValueError:
                errors.append(f"{label}: invalid ISO game_date {game_date!r}")

        opponent = row.get("normalized_opponent_key", "").strip()
        if not opponent:
            errors.append(f"{label}: blank normalized_opponent_key")
        elif opponent not in opponent_keys:
            errors.append(f"{label}: opponent key {opponent!r} absent from opponents.csv")

        team_score = row.get("team_score", "").strip()
        opponent_score = row.get("opponent_score", "").strip()
        # Partial scores are allowed only by the exact authority check above.
        if team_score and opponent_score:
            try:
                team_number = int(team_score)
                opponent_number = int(opponent_score)
            except ValueError:
                errors.append(f"{label}: score is not an integer")
            else:
                issue = score_result_consistency_issue(row)
                if issue is not None:
                    source_consistency_issues.append(issue)

        overtime = row.get("overtime_periods", "").strip()
        if overtime and (not overtime.isdigit() or int(overtime) < 0):
            errors.append(f"{label}: invalid overtime_periods {overtime!r}")
        site = row.get("curated_site_type", "").strip().upper()
        if site not in allowed_sites:
            errors.append(f"{label}: invalid curated_site_type {site!r}")
        if (
            location_pair_status(row.get("city", ""), row.get("state", "")) == "partial"
            and not has_supported_foreign_locality(row)
        ):
            message = f"{label}: normalized city/state must be both populated or both blank"
            if label in correction_legacy_ids:
                warnings.append(
                    message + " (unchanged published legacy debt outside this correction)"
                )
            elif label in expansion_legacy_ids:
                warnings.append(
                    message + " (unchanged published legacy debt outside this expansion)"
                )
            else:
                errors.append(message)
        city = row.get("city", "").strip()
        if city.casefold() in city_contamination_names:
            errors.append(f"{label}: normalized city contains a venue name")
        if " and " in city.casefold():
            errors.append(f"{label}: normalized city contains a combined multi-city value")

        game_type = row.get("curated_game_type", "").strip()
        round_name = row.get("curated_postseason_round", "").strip()
        if game_type not in allowed_types:
            errors.append(f"{label}: invalid curated_game_type {game_type!r}")
        if round_name not in allowed_rounds:
            errors.append(f"{label}: invalid curated_postseason_round {round_name!r}")
        if game_type == "REGULAR_SEASON" and round_name:
            errors.append(f"{label}: regular-season game has a postseason round")
        if game_type in {"CONFERENCE_TOURNAMENT", "NIT", "POSTSEASON"} and round_name not in {"", "Championship"}:
            errors.append(f"{label}: {game_type} round must be blank or Championship")

        venue = row.get("curated_venue_name", "").strip()
        if venue and venue.casefold() not in venue_names:
            # Only an exact, source-established opponent-host venue already
            # registered to one physical global identity may forgo a school-
            # local relationship. Do not infer H/A/N or patch source evidence.
            if row.get("curated_site_type", "").strip() == "OPPONENT_HOME":
                if global_opponent_host_reference is None:
                    try:
                        by_id, _, name_ids = load_global_venue_reference(repo)
                        global_opponent_host_reference = (by_id, name_ids)
                    except (FileNotFoundError, ValueError):
                        global_opponent_host_reference = ({}, {})
                registered = registered_opponent_home_venue(
                    row, venues, *global_opponent_host_reference
                )
            else:
                registered = None
            if registered is None:
                message = f"{label}: curated venue {venue!r} absent from venues.csv"
                if label in correction_legacy_ids:
                    warnings.append(
                        message
                        + " (unchanged published legacy debt outside this correction)"
                    )
                elif label in expansion_legacy_ids:
                    warnings.append(
                        message
                        + " (unchanged published legacy debt outside this expansion)"
                    )
                else:
                    errors.append(message)
        if exhibition_warning_required(
            row.get("raw_text", ""),
            row.get("event_or_tournament", ""),
            row.get("notes", ""),
        ):
            warnings.append(f"{label}: exhibition-like wording requires manual confirmation")

    for filename, rows in (("opponents.csv", opponents), ("conferences.csv", conferences)):
        for line_number, row in enumerate(rows, start=2):
            value = row.get("source_program_key", "").strip()
            if value and value != school_key:
                errors.append(f"{filename} line {line_number}: wrong source_program_key {value!r}")

    programs = read_csv(repo / "data/reference/programs.csv")
    inherited_d1_errors = _correction_inherited_current_d1_errors(repo, school_key)
    for message in current_d1_opponent_key_errors(programs, opponents):
        if message in inherited_d1_errors:
            warnings.append(
                message + " (unchanged published opponent metadata outside this correction)"
            )
        else:
            errors.append(message)

    program_registry = {
        row.get("program_key", "").strip(): row
        for row in programs
        if row.get("program_key", "").strip()
    }
    display_conflicts = historical_opponent_display_conflicts(repo, program_registry)
    for key, names in display_conflicts.items():
        errors.append(
            "historical opponent display conflict: "
            f"{key}: {names}. Normalize the school opponent display to existing "
            "project authority before Gate 1."
        )

    target_programs = [row for row in programs if row.get("program_key") == school_key]
    if len(target_programs) != 1:
        errors.append("Target must have exactly one programs.csv row")
    else:
        errors.extend(
            f"history scope: {problem}"
            for problem in history_scope_errors(target_programs[0], required=True)
        )

    conference_registry = registry_by_key(read_csv(repo / "data/reference/conferences.csv"))
    errors.extend(
        f"conferences.csv {problem}"
        for problem in history_errors(
            conferences,
            set(conference_registry),
            expected_program_key=school_key,
        )
    )

    return {
        "errors": errors,
        "warnings": warnings,
        "source_consistency_issues": source_consistency_issues,
        "counts": {
            "source_games": len(games),
            "correction_unchanged_published_rows": len(correction_legacy_ids),
            "opponents": len(opponents),
            "venues": len(venues),
            "conference_intervals": len(conferences),
            "source_consistency_issues": len(source_consistency_issues),
        },
    }


def _decision_id(category: str, *parts: str) -> str:
    raw = "-".join((category, *parts)).upper()
    return re.sub(r"[^A-Z0-9._-]+", "-", raw).strip("-")


def _literal_overtime_periods(source: dict[str, str]) -> str:
    """Recognize only a unique result-token OT annotation bound to the score."""
    matches = list(re.finditer(
        r"\b([WL])([1-9]\d*)?ot\s+(\d+)\s*[-–]\s*(\d+)\b",
        source.get("raw_text", ""), re.IGNORECASE,
    ))
    if len(matches) != 1:
        return ""
    result, periods, team_score, opponent_score = matches[0].groups()
    if (
        result.upper() != source.get("played_result", "").strip().upper()
        or team_score != source.get("team_score", "").strip()
        or opponent_score != source.get("opponent_score", "").strip()
        or len(periods or "1") > 2
        or int(periods or "1") > 10
    ):
        return ""
    return periods or "1"


def _literal_overtime_review_decisions(
    school_key, sources, decisions, confident_matches_by_canonical,
    canonical_by_id, assertions_by_game,
):
    """Expose missing structured overtime as review, never as freeze mutation."""
    choices = {d["source_game_id"]: d for d in decisions if d.get("category") == "identity"}
    confident = {
        member["source_game_id"]: game_id
        for game_id, members in confident_matches_by_canonical.items()
        for member in members
    }
    result = []
    for source in sources:
        expected = _literal_overtime_periods(source)
        if not expected or source.get("overtime_periods", "").strip():
            continue
        sid = source["source_game_id"]
        identity = choices.get(sid)
        if identity is not None:
            ids = sorted({
                action.split(":", 1)[1] for action in identity["allowed_actions"]
                if action.startswith("MATCH_CANONICAL:")
            })
        else:
            ids = [confident[sid]] if sid in confident else []
        values = {gid: canonical_by_id[gid].get("overtime_periods", "") for gid in ids}
        evidence = [
            f"{gid}: {a.get('source_program_key', '')}/{a.get('source_game_id', '')}"
            f" overtime={a.get('overtime_periods', '') or '[blank]'};"
            f" raw={a.get('raw_text', '')}"
            for gid in ids for a in assertions_by_game.get(gid, [])
            if a.get("source_program_key") != school_key
        ]
        result.append({
            "decision_id": _decision_id("LITERAL-OVERTIME", sid),
            "category": "literal_overtime_patch",
            "source_game_id": sid,
            "canonical_game_id": ids[0] if identity is None and ids else "",
            "season_label": source.get("season_label", ""),
            **_date_fields(
                source.get("game_date", ""),
                "; ".join(canonical_by_id[gid].get("game_date", "") or "[unknown]" for gid in ids),
            ),
            "matchup": f"{school_key} vs {source.get('normalized_opponent_key', '')}",
            "field_name": "overtime_periods",
            "source_value": f"[blank]; literal overtime={expected}",
            "canonical_value": "; ".join(f"{gid}={value or '[blank]'}" for gid, value in values.items()),
            "relevant_evidence": source.get("raw_text", "") + " | " + " | ".join(evidence),
            "recommended_action": "REVIEW_REQUIRED",
            "allowed_actions": ["APPLY_LITERAL_OVERTIME_PATCH", "LEAVE_UNRESOLVED"],
            "decision": "PENDING",
            "resolution_basis": "",
            "canonical_patch_json": "{}",
            "source_patch_json": "{}",
            "literal_overtime_expected": expected,
            "literal_overtime_frozen_raw": source.get("raw_text", ""),
            "literal_overtime_canonical_values": values,
            "literal_overtime_identity_review": identity is not None,
            "notes": "The selected identity controls applicability. Raw source and reciprocal evidence remain unchanged.",
        })
    return result


def _validate_literal_overtime_review(item, decision, source_patch, canonical_patch, venue_patch):
    expected = item.get("literal_overtime_expected", "")
    if venue_patch:
        raise WorkflowError("literal overtime review forbids venue patches")
    if decision == "LEAVE_UNRESOLVED":
        if source_patch or canonical_patch:
            raise WorkflowError("unresolved literal overtime review forbids patches")
        return
    if (
        decision != "APPLY_LITERAL_OVERTIME_PATCH"
        or not re.fullmatch(r"(?:[1-9]|10)", expected)
        or source_patch != {"overtime_periods": expected}
        or canonical_patch != {"overtime_periods": expected}
    ):
        raise WorkflowError("literal overtime review requires exact paired supported overtime patches")


def _apply_literal_overtime_review(item, source, assertion, canonical, identity_choice):
    """Validate the chosen identity and original values before a sealed write."""
    action = item.get("decision", "")
    _validate_literal_overtime_review(
        item, action, item.get("source_patch", {}), item.get("canonical_patch", {}),
        item.get("venue_relationship_patch", {}),
    )
    if action == "LEAVE_UNRESOLVED":
        return False
    gid = canonical.get("canonical_game_id", "")
    values = item["literal_overtime_canonical_values"]
    if item["literal_overtime_identity_review"]:
        if identity_choice == "FORCE_NEW":
            prior = ""
            if gid in values:
                raise WorkflowError("literal overtime FORCE_NEW unexpectedly reused a candidate")
        elif identity_choice == f"MATCH_CANONICAL:{gid}" and gid in values:
            prior = values[gid]
        else:
            raise WorkflowError("literal overtime selected identity changed")
    elif item.get("canonical_game_id"):
        if gid != item["canonical_game_id"] or gid not in values or identity_choice:
            raise WorkflowError("literal overtime confident identity changed")
        prior = values[gid]
    else:
        if gid in values or identity_choice:
            raise WorkflowError("literal overtime new identity changed")
        prior = ""
    expected = item["literal_overtime_expected"]
    if (
        not gid or assertion.get("canonical_game_id") != gid
        or assertion.get("source_game_id") != source.get("source_game_id")
        or assertion.get("source_program_key") != source.get("source_program_key")
        or source.get("raw_text", "") != item["literal_overtime_frozen_raw"]
        or assertion.get("raw_text", "") != source.get("raw_text", "")
        or source.get("overtime_periods", "") or assertion.get("overtime_periods", "")
        or canonical.get("overtime_periods", "") != prior
        or _literal_overtime_periods(source) != expected
    ):
        raise WorkflowError("literal overtime frozen evidence or canonical predecessor changed")
    source["overtime_periods"] = expected
    assertion["overtime_periods"] = expected
    canonical["overtime_periods"] = expected
    return True


def _canonical_value(row: dict[str, str], field_name: str) -> str:
    if field_name == "score":
        return f"{row.get('team_a_score', '')}-{row.get('team_b_score', '')}"
    return row.get(field_name, "")


def _assertion_value(
    assertion: dict[str, str],
    canonical: dict[str, str],
    field_name: str,
) -> str:
    if field_name == "score":
        score_a, score_b = ingest_school.source_scores_in_canonical_orientation(assertion)
        return f"{score_a}-{score_b}"
    if field_name == "site_type":
        return ingest_school.source_site_to_canonical(assertion)[0]
    if field_name == "game_type":
        return assertion.get("curated_game_type", "")
    if field_name == "postseason_round":
        return assertion.get("curated_postseason_round", "")
    if field_name == "result_winner_team_key":
        known, winner = ingest_school.source_result_winner(assertion)
        return (winner or "[TIE]") if known else "[UNKNOWN]"
    return assertion.get(field_name, "")


def _date_fields(source_date: str, canonical_date: str) -> dict[str, str]:
    """Dates are always separate; a date conflict can never hide behind one label."""

    return {
        "source_game_date": source_date or "[unknown]",
        "canonical_game_date": canonical_date or "[unknown]",
    }


def date_label(item: dict[str, Any]) -> str:
    source_date = str(item.get("source_game_date", "") or "[unknown]")
    canonical_date = str(item.get("canonical_game_date", "") or "[unknown]")
    if source_date == canonical_date:
        return f"Date: {source_date}"
    return f"Dates: source {source_date}; canonical {canonical_date}"


def _identity_candidates(
    candidates: list[dict[str, str]],
    assertions_by_game: dict[str, list[dict[str, str]]],
) -> tuple[str, str, str]:
    ids = ";".join(row["canonical_game_id"] for row in candidates) or "[none]"
    dates = ";".join(row.get("game_date", "") or "[unknown]" for row in candidates) or "[none]"
    evidence: list[str] = []
    for candidate in candidates:
        programs = sorted(
            {
                row.get("source_program_key", "")
                for row in assertions_by_game.get(candidate["canonical_game_id"], [])
                if row.get("source_program_key", "")
            }
        )
        evidence.append(
            f"{candidate['canonical_game_id']} "
            f"{candidate.get('season_label') or '[unknown season]'} "
            f"{candidate.get('game_date') or '[unknown]'} "
            f"{candidate.get('team_a_score','')}-{candidate.get('team_b_score','')} "
            f"sources={','.join(programs) or '[none]'}"
        )
    return ids, dates, "; ".join(evidence)



def _durable_duplicate_identity_authority(method: str) -> bool:
    """Return whether a confident target identity is already explicit durable authority."""
    method = (method or "").strip()
    return (
        method == "EXISTING_SOURCE_ASSERTION"
        or method.startswith("CURATED_MATCH_SOURCE_ASSERTION:")
    )


def _conditional_identity_discrepancies(
    *,
    school_key: str,
    season: str,
    source: dict[str, str],
    candidate: dict[str, str],
    assertions_by_game: dict[str, list[dict[str, str]]],
    existing_discrepancy_keys: set[tuple[str, str, str]],
) -> list[dict[str, Any]]:
    """Use the same field review contract for every offered canonical identity."""
    candidate_id = candidate["canonical_game_id"]
    rows: list[dict[str, Any]] = []
    for (
        field_name,
        source_value,
        canonical_value,
    ) in ingest_school.discrepancy_candidates(
        source,
        candidate,
    ):
        key = (candidate_id, field_name, school_key)
        if key in existing_discrepancy_keys:
            continue
        competing = []
        agreement_count = 0
        for assertion in assertions_by_game.get(candidate_id, []):
            if assertion.get("source_program_key") == school_key:
                continue
            value = _assertion_value(assertion, candidate, field_name)
            assertion_date = assertion.get("game_date", "") or "[unknown]"
            competing.append(
                f"{assertion.get('source_program_key','?')} "
                f"{assertion_date}: {value or '[blank]'}"
            )
            if value == canonical_value:
                agreement_count += 1
        recommended = (
            "KEEP_CANONICAL" if agreement_count else "LEAVE_UNRESOLVED"
        )
        rows.append(
            {
                "decision_id": _decision_id(
                    "CONDITIONAL-DISCREPANCY",
                    source.get("source_game_id", ""),
                    candidate_id,
                    field_name,
                ),
                "category": "conditional_discrepancy",
                "applies_if_identity_decision": (
                    f"MATCH_CANONICAL:{candidate_id}"
                ),
                "source_game_id": source.get("source_game_id", ""),
                "canonical_game_id": candidate_id,
                "season_label": season,
                **_date_fields(
                    source.get("game_date", ""),
                    candidate.get("game_date", ""),
                ),
                "matchup": (
                    f"{candidate['team_a_key']} vs {candidate['team_b_key']}"
                ),
                "field_name": field_name,
                "source_value": source_value,
                "canonical_value": canonical_value,
                "relevant_evidence": (
                    "; ".join(competing)
                    or "No reciprocal assertion is yet available."
                ),
                "recommended_action": recommended,
                "allowed_actions": sorted(
                    DISCREPANCY_ACTIONS | {"NOT_APPLICABLE"}
                ),
                "decision": "PENDING",
                "resolution_basis": "",
                "canonical_patch_json": "{}",
                "source_patch_json": "{}",
                "notes": (
                    "Applies only if the owner selects this canonical "
                    "identity; otherwise approval seals it NOT_APPLICABLE."
                ),
            }
        )
    return rows


def _represent_confident_identity_collisions(
    *,
    school_key: str,
    decisions: list[dict[str, Any]],
    sources_by_id: dict[str, dict[str, str]],
    confident_matches_by_canonical: dict[str, list[dict[str, str]]],
    canonical_by_id: dict[str, dict[str, str]],
    assertions_by_game: dict[str, list[dict[str, str]]],
    planned_target_canonical_ids: set[str],
    candidate_identity_source_ids_by_canonical: dict[str, set[str]],
    canonical_index: dict[tuple[str, str, str], list[dict[str, str]]],
    existing_discrepancy_keys: set[tuple[str, str, str]],
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], int, int]:
    """Turn unsafe many-to-one CONFIDENT target matches into coupled identity review.

    Existing durable target-assertion / curated assertion-link authority is preserved
    as explicit duplicate-source authority. Mixed durable/heuristic confident
    collisions fail closed as a distinct correction topology rather than guessing.
    """

    collision_groups: list[dict[str, Any]] = []
    blockers: list[dict[str, Any]] = []
    converted_discrepancies = 0
    additional_discrepancies = 0

    for canonical_game_id, raw_members in sorted(confident_matches_by_canonical.items()):
        members_by_source = {
            str(member.get("source_game_id", "")).strip(): member
            for member in raw_members
            if str(member.get("source_game_id", "")).strip()
        }
        members = [members_by_source[key] for key in sorted(members_by_source)]
        if len(members) <= 1:
            continue

        if any(member.get("method") == "OWNER_APPROVED_EXPANSION_IDENTITY_ONLY"
               for member in members):
            blockers.append({"canonical_game_id": canonical_game_id,
                             "source_game_ids": sorted(members_by_source),
                             "reason": "COLLISION_WITH_OWNER_APPROVED_EXPANSION_IDENTITY"})
            continue
        durable = [
            member
            for member in members
            if _durable_duplicate_identity_authority(member.get("method", ""))
        ]
        if len(durable) == len(members):
            # Multiple durable source assertions may intentionally describe one real
            # game. Do not manufacture duplicate Gate-1 identity decisions.
            continue
        if durable:
            blockers.append(
                {
                    "canonical_game_id": canonical_game_id,
                    "source_game_ids": sorted(members_by_source),
                    "reason": (
                        "CONFIDENT_CANONICAL_COLLISION_INTERSECTS_DURABLE_IDENTITY_AUTHORITY"
                    ),
                }
            )
            continue

        canonical = canonical_by_id.get(canonical_game_id)
        if canonical is None:
            blockers.append(
                {
                    "canonical_game_id": canonical_game_id,
                    "source_game_ids": sorted(members_by_source),
                    "reason": "CONFIDENT_CANONICAL_COLLISION_CANONICAL_MISSING",
                }
            )
            continue

        source_ids = sorted(members_by_source)
        source_summaries = []
        for source_id in source_ids:
            source = sources_by_id[source_id]
            source_summaries.append(
                (
                    f"{source_id}: date={source.get('game_date') or '[unknown]'}, "
                    f"score={source.get('team_score','')}-{source.get('opponent_score','')}, "
                    f"site={source.get('curated_site_type','') or '[unknown]'}, "
                    f"type={source.get('curated_game_type','') or '[unknown]'}"
                )
            )

        _, _, evidence = _identity_candidates([canonical], assertions_by_game)
        match_action = f"MATCH_CANONICAL:{canonical_game_id}"
        collision_evidence = (
            "Unsafe confident many-to-one target identity collision. Distinct target "
            f"source rows independently matched {canonical_game_id}: "
            + " | ".join(source_summaries)
            + ". Existing canonical fields may be hybridized across these rows; "
            "identity must be chosen before field reconciliation. "
            + (evidence or "")
        ).strip()

        # The existing canonical is no longer a safely planned target assertion until
        # Gate 1 chooses exactly one target row to retain it.
        planned_target_canonical_ids.discard(canonical_game_id)

        for source_id in source_ids:
            source = sources_by_id[source_id]
            team_a, team_b = ingest_school.ordered_pair(
                school_key, source.get("normalized_opponent_key", "").strip()
            )
            season = source.get("season_label", "").strip()
            # Preserve the ordinary same-pair/season review universe when
            # demoting a heuristic confident match to coupled review.
            candidates_by_id = {canonical_game_id: canonical}
            for candidate in canonical_index.get((team_a, team_b, season), []):
                candidates_by_id.setdefault(candidate["canonical_game_id"], candidate)
            alternatives = list(candidates_by_id.values())
            candidate_ids, candidate_dates, alternative_evidence = _identity_candidates(
                alternatives, assertions_by_game
            )
            for candidate in alternatives:
                candidate_id = candidate["canonical_game_id"]
                candidate_identity_source_ids_by_canonical[candidate_id].add(source_id)
                if candidate_id == canonical_game_id:
                    continue
                rows = _conditional_identity_discrepancies(
                    school_key=school_key,
                    season=season,
                    source=source,
                    candidate=candidate,
                    assertions_by_game=assertions_by_game,
                    existing_discrepancy_keys=existing_discrepancy_keys,
                )
                decisions.extend(rows)
                additional_discrepancies += len(rows)
            decisions.append(
                {
                    "decision_id": _decision_id("IDENTITY", source_id),
                    "category": "identity",
                    "source_game_id": source_id,
                    "season_label": source.get("season_label", "").strip(),
                    **_date_fields(source.get("game_date", ""), candidate_dates),
                    "matchup": (
                        f"{school_key} vs "
                        f"{source.get('normalized_opponent_key','').strip()}"
                    ),
                    "field_name": "game_identity",
                    "source_value": (
                        f"date={source.get('game_date') or '[unknown]'}; "
                        f"score={source.get('team_score','')}-"
                        f"{source.get('opponent_score','')}"
                    ),
                    "canonical_value": candidate_ids,
                    "relevant_evidence": collision_evidence + (
                        "; Eligible existing alternatives: " + alternative_evidence
                        if len(alternatives) > 1 else ""
                    ),
                    "recommended_action": "REVIEW_REQUIRED",
                    "allowed_actions": [
                        f"MATCH_CANONICAL:{candidate_id}"
                        for candidate_id in candidates_by_id
                    ] + ["FORCE_NEW"],
                    "decision": "PENDING",
                    "resolution_basis": "",
                    "canonical_patch_json": "{}",
                    "source_patch_json": "{}",
                    "source_identity_expected": {
                        "season_label": source.get("season_label", "").strip(),
                        "game_date": source.get("game_date", "").strip(),
                        "normalized_opponent_key": source.get(
                            "normalized_opponent_key", ""
                        ).strip(),
                        "normalized_opponent_name": source.get(
                            "normalized_opponent_name", ""
                        ).strip(),
                    },
                    "cross_season_source_patch_by_action": {},
                    "cross_opponent_source_patch_by_action": {},
                    "confident_collision_canonical_game_id": canonical_game_id,
                    "confident_collision_group_source_game_ids": source_ids,
                    "notes": (
                        "Generated by the generic confident-collision fail-closed path. "
                        "Exactly one coupled target identity may retain the existing "
                        "canonical game; the other distinct row(s) must select an eligible alternative or split. If this "
                        "row retains the canonical identity, conditional discrepancies "
                        "and their canonical_patch_json authority may repair hybrid "
                        "canonical fields supported by the source evidence. Do not invent "
                        "a blank/unknown source value merely to eliminate a hybrid field."
                    ),
                }
            )

        # Definite discrepancies against the previously assumed confident match are
        # now conditional on retaining that canonical identity.
        for item in decisions:
            source_id = str(item.get("source_game_id", "")).strip()
            if (
                source_id not in members_by_source
                or item.get("category") != "discrepancy"
                or str(item.get("canonical_game_id", "")).strip()
                != canonical_game_id
            ):
                continue
            field_name = str(item.get("field_name", "")).strip()
            item["decision_id"] = _decision_id(
                "CONDITIONAL-DISCREPANCY",
                source_id,
                canonical_game_id,
                field_name,
            )
            item["category"] = "conditional_discrepancy"
            item["applies_if_identity_decision"] = match_action
            item["allowed_actions"] = sorted(
                DISCREPANCY_ACTIONS | {"NOT_APPLICABLE"}
            )
            item["notes"] = (
                "Applies only if this source row is selected to retain the "
                f"{canonical_game_id} identity. FORCE_NEW seals this old-canonical "
                "comparison NOT_APPLICABLE."
            )
            converted_discrepancies += 1

        collision_groups.append(
            {
                "canonical_game_id": canonical_game_id,
                "source_game_ids": source_ids,
                "required_existing_canonical_matches": 1,
                "representation": "COUPLED_IDENTITY_REVIEW",
            }
        )

    return collision_groups, blockers, converted_discrepancies, additional_discrepancies


def _identity_cardinality_constraints(
    *,
    confident_matches_by_canonical: dict[str, list[dict[str, str]]],
    candidate_identity_source_ids_by_canonical: dict[str, set[str]],
    collision_groups: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    """Bind recommendation-map choices to one target match per existing canonical."""

    collision_ids = {
        str(group.get("canonical_game_id", "")).strip()
        for group in collision_groups
    }
    constraints: list[dict[str, Any]] = []

    for group in collision_groups:
        canonical_game_id = str(group["canonical_game_id"])
        review_source_ids = sorted(
            candidate_identity_source_ids_by_canonical.get(
                canonical_game_id, set()
            )
        )
        constraints.append(
            {
                "canonical_game_id": canonical_game_id,
                "fixed_confident_source_game_ids": [],
                "review_source_game_ids": review_source_ids,
                "required_total_target_matches": 1,
                "reason": "CONFIDENT_CANONICAL_COLLISION",
            }
        )

    for canonical_game_id, candidate_source_ids in sorted(
        candidate_identity_source_ids_by_canonical.items()
    ):
        if canonical_game_id in collision_ids or not candidate_source_ids:
            continue
        confident_members = [
            member
            for member in confident_matches_by_canonical.get(canonical_game_id, [])
            if not _durable_duplicate_identity_authority(member.get("method", ""))
        ]
        if len(confident_members) != 1:
            continue
        fixed_source_id = str(
            confident_members[0].get("source_game_id", "")
        ).strip()
        if not fixed_source_id:
            continue
        constraints.append(
            {
                "canonical_game_id": canonical_game_id,
                "fixed_confident_source_game_ids": [fixed_source_id],
                "review_source_game_ids": sorted(candidate_source_ids),
                "required_total_target_matches": 1,
                "reason": "CONFIDENT_MATCH_WITH_REVIEW_CANDIDATES",
            }
        )

    return constraints


def _validate_identity_cardinality(
    plan: dict[str, Any],
    identity_choices: dict[str, str],
) -> None:
    """Fail closed if one recommendation map attaches distinct target rows twice."""

    selected_by_canonical: dict[str, list[str]] = defaultdict(list)
    for source_game_id, action in identity_choices.items():
        if action.startswith("MATCH_CANONICAL:"):
            selected_by_canonical[action.split(":", 1)[1]].append(source_game_id)
    duplicated = {
        canonical_game_id: sorted(source_ids)
        for canonical_game_id, source_ids in selected_by_canonical.items()
        if len(source_ids) > 1
    }
    if duplicated:
        raise WorkflowError(
            "identity cardinality violation: multiple target source rows selected "
            "the same canonical identity: "
            + json.dumps(duplicated, sort_keys=True)
        )

    for constraint in plan.get("identity_cardinality_constraints", []):
        canonical_game_id = str(
            constraint.get("canonical_game_id", "")
        ).strip()
        fixed = {
            str(value).strip()
            for value in constraint.get(
                "fixed_confident_source_game_ids", []
            )
            if str(value).strip()
        }
        review = {
            str(value).strip()
            for value in constraint.get("review_source_game_ids", [])
            if str(value).strip()
        }
        missing = sorted(review - set(identity_choices))
        if missing:
            raise WorkflowError(
                f"{canonical_game_id}: identity cardinality review is missing "
                f"source decisions: {missing}"
            )
        selected_review = {
            source_game_id
            for source_game_id in review
            if identity_choices.get(source_game_id)
            == f"MATCH_CANONICAL:{canonical_game_id}"
        }
        expected = int(constraint.get("required_total_target_matches", 1))
        observed = len(fixed) + len(selected_review)
        if observed != expected:
            raise WorkflowError(
                f"{canonical_game_id}: identity cardinality requires exactly "
                f"{expected} target match(es); observed {observed}; "
                f"fixed={sorted(fixed)} selected={sorted(selected_review)}"
            )


def _unique_adjacent_season_score_identity_candidate(
    source: dict[str, str],
    canonical_index: dict[tuple[str, str, str], list[dict[str, str]]],
) -> dict[str, str] | None:
    """Return one exact-score adjacent-season candidate or None.

    This is deliberately narrow.  It never competes with an exact-score candidate
    in the source row's frozen season, and it refuses ambiguous adjacent-season
    populations.  A candidate must also have an exact canonical date because an
    owner-approved cross-season identity choice is represented by a sealed source
    patch to both season_label and game_date before ingestion.
    """

    school = source.get("source_program_key", "").strip()
    opponent = source.get("normalized_opponent_key", "").strip()
    season = source.get("season_label", "").strip()
    if not school or not opponent:
        return None
    match = re.fullmatch(r"(\d{4})-(\d{4})", season)
    if not match:
        return None
    start_year = int(match.group(1))
    end_year = int(match.group(2))
    if end_year != start_year + 1:
        return None

    team_a, team_b = ingest_school.ordered_pair(school, opponent)
    current_candidates = canonical_index.get((team_a, team_b, season), [])
    if any(ingest_school.scores_match(source, row) for row in current_candidates):
        return None

    adjacent_seasons = (
        f"{start_year - 1}-{end_year - 1}",
        f"{start_year + 1}-{end_year + 1}",
    )
    matches: list[dict[str, str]] = []
    for adjacent_season in adjacent_seasons:
        for candidate in canonical_index.get(
            (team_a, team_b, adjacent_season),
            [],
        ):
            if (
                candidate.get("game_date", "").strip()
                and ingest_school.scores_match(source, candidate)
            ):
                matches.append(candidate)

    return matches[0] if len(matches) == 1 else None


def _canonical_exact_fingerprint_index(
    canonical_rows: list[dict[str, str]],
) -> dict[tuple[str, str, str, str, str], list[dict[str, str]]]:
    """Index exact dated/scored games from each participant's perspective."""

    index: dict[
        tuple[str, str, str, str, str],
        list[dict[str, str]],
    ] = defaultdict(list)
    for row in canonical_rows:
        season = row.get("season_label", "").strip()
        game_date = row.get("game_date", "").strip()
        team_a = row.get("team_a_key", "").strip()
        team_b = row.get("team_b_key", "").strip()
        score_a = row.get("team_a_score", "").strip()
        score_b = row.get("team_b_score", "").strip()
        if (
            not season
            or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", game_date)
            or not team_a
            or not team_b
            or not score_a
            or not score_b
        ):
            continue
        index[(team_a, season, game_date, score_a, score_b)].append(row)
        index[(team_b, season, game_date, score_b, score_a)].append(row)
    return index


def _cross_opponent_exact_identity_candidates(
    source: dict[str, str],
    exact_fingerprint_index: dict[
        tuple[str, str, str, str, str],
        list[dict[str, str]],
    ],
) -> list[dict[str, str]]:
    """Return exact date/score candidates whose opponent key differs.

    This is deliberately strict discovery only.  It never auto-matches or
    changes historical identity: an exact cross-opponent fingerprint becomes
    an explicit owner-reviewed identity candidate.
    """

    school = source.get("source_program_key", "").strip()
    opponent = source.get("normalized_opponent_key", "").strip()
    season = source.get("season_label", "").strip()
    game_date = source.get("game_date", "").strip()
    team_score = source.get("team_score", "").strip()
    opponent_score = source.get("opponent_score", "").strip()
    if (
        not school
        or not opponent
        or not season
        or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", game_date)
        or not team_score
        or not opponent_score
    ):
        return []

    current_pair = ingest_school.ordered_pair(school, opponent)
    matches = [
        row
        for row in exact_fingerprint_index.get(
            (school, season, game_date, team_score, opponent_score),
            [],
        )
        if (
            row.get("team_a_key", "").strip(),
            row.get("team_b_key", "").strip(),
        )
        != current_pair
    ]
    return sorted(matches, key=lambda row: row.get("canonical_game_id", ""))


def _accomplishment_crosscheck_game(
    source: dict[str, str],
    status: str,
    game_id: str,
    canonical_by_id: dict[str, dict[str, str]],
    venue_name_map: dict[str, str],
    venue_metadata: dict[str, list[dict[str, str]]],
    synthetic_id: str,
) -> dict[str, str]:
    """Build one target-perspective game for accomplishment cross-checking.

    The target source remains primary.  For a CONFIDENT NCAA identity, a blank
    target postseason round may inherit an already-known canonical round because
    blank source evidence does not conflict with richer reciprocal canonical
    metadata.  Nonblank target rounds and review-required identities are never
    overwritten by this fallback.
    """

    candidate = ingest_school.build_new_canonical(
        source,
        synthetic_id,
        venue_name_map,
        venue_metadata,
    )

    if status != ingest_school.CONFIDENT:
        return candidate

    canonical = canonical_by_id.get(game_id)
    if canonical is None:
        return candidate

    if (
        candidate.get("game_type", "").strip() == "NCAA_TOURNAMENT"
        and ncaa_game_counts_as_appearance(candidate)
        and canonical.get("game_type", "").strip() == "NCAA_TOURNAMENT"
        and not candidate.get("postseason_round", "").strip()
        and canonical.get("postseason_round", "").strip()
    ):
        candidate["postseason_round"] = canonical["postseason_round"].strip()

    return candidate



def _project_accomplishment_games_with_existing_seasons(
    program: dict[str, str],
    target_games: list[dict[str, str]],
    canonical_games: list[dict[str, str]],
) -> list[dict[str, str]]:
    """Project NCAA appearance seasons that will survive target ingestion.

    The target's frozen source projections remain primary within each season.
    Previously accepted canonical NCAA games supply only appearance seasons
    wholly absent from the target projection. The final ingestion keeps those
    existing seasons, so a source-only tally can undercount and prematurely
    suppress historical NCAA-round reviews.

    This method neither infers rounds nor reclassifies generic POSTSEASON games.
    """
    school_key = program["program_key"]
    target_ncaa_seasons = {
        str(game.get("season_label", "")).strip()
        for game in target_games
        if ncaa_game_counts_as_appearance(game)
    }
    supplemental = [
        game for game in canonical_games
        if ncaa_game_counts_as_appearance(game)
        and school_key in {
            game.get("team_a_key", "").strip(),
            game.get("team_b_key", "").strip(),
        }
        and game.get("season_label", "").strip() not in target_ncaa_seasons
    ]
    return [*target_games, *supplemental]

def _accomplishment_conflicts(
    program: dict[str, str],
    reference: dict[str, str],
    canonical_games: list[dict[str, str]],
) -> tuple[dict[str, Any], list[str]]:
    derived = derive_top_level_ncaa_accomplishments(
        canonical_games,
        program["program_key"],
        program.get("history_start_season", "").strip(),
        program.get("history_scope_intervals", "").strip(),
    )
    comparisons = {
        "ncaa_tournament_appearances": str(derived["ncaa_tournament_appearances"]),
        "final_four_appearances": str(derived["final_four_appearances"]),
        "national_championships": str(derived["national_championships"]),
        "best_finish_key": derived["best_finish_key"] or "",
        "best_finish_year": (
            str(derived["best_finish_year"])
            if derived["best_finish_year"] is not None
            else ""
        ),
    }
    conflicts = [
        f"{field}: reference={reference.get(field, '')!r}, canonical={value!r}"
        for field, value in comparisons.items()
        if reference.get(field, "").strip() != value
    ]
    # Historical NCAA formats do not always map honestly to the project's
    # controlled modern round vocabulary. Research policy explicitly permits
    # such rounds to remain blank. Keep those incomplete-round diagnostics
    # attached to a genuine aggregate mismatch, but do not turn an honestly
    # unmappable historical round into a false blocker after every aggregate
    # accomplishment field independently matches the reference.
    if conflicts:
        conflicts.extend(derived["incomplete_reasons"])
    return derived, conflicts


def _accomplishment_round_conflict_is_reviewable(
    reference: dict[str, str],
    derived: dict[str, Any],
    candidates: list[dict[str, Any]],
) -> bool:
    """Return whether missing NCAA rounds can plausibly explain the aggregate mismatch.

    This is deliberately conservative. Missing round metadata may reveal a deeper
    finish, but it may not reduce an already-derived accomplishment or change the
    number of NCAA appearance seasons. The exact round remains an owner-reviewed
    historical fact and is never inferred here.
    """

    if not candidates:
        return False

    try:
        reference_appearances = int(reference.get("ncaa_tournament_appearances", ""))
        reference_final_fours = int(reference.get("final_four_appearances", ""))
        reference_titles = int(reference.get("national_championships", ""))
    except ValueError:
        return False

    if reference_appearances != int(derived["ncaa_tournament_appearances"]):
        return False

    derived_final_fours = int(derived["final_four_appearances"])
    derived_titles = int(derived["national_championships"])
    if reference_final_fours < derived_final_fours:
        return False
    if reference_titles < derived_titles:
        return False

    candidate_seasons = {
        str(item.get("source", {}).get("season_label", "") or "").strip()
        for item in candidates
        if str(item.get("source", {}).get("season_label", "") or "").strip()
    }
    if reference_final_fours - derived_final_fours > len(candidate_seasons):
        return False

    candidate_win_seasons = {
        str(item.get("source", {}).get("season_label", "") or "").strip()
        for item in candidates
        if str(item.get("source", {}).get("played_result", "") or "").strip().upper()
        == "W"
        and str(item.get("source", {}).get("season_label", "") or "").strip()
    }
    if reference_titles - derived_titles > len(candidate_win_seasons):
        return False

    reference_finish = reference.get("best_finish_key", "").strip()
    derived_finish = str(derived.get("best_finish_key", "") or "").strip()
    if reference_finish not in BEST_FINISH_RANK:
        return False
    if derived_finish and (
        derived_finish not in BEST_FINISH_RANK
        or BEST_FINISH_RANK[reference_finish] < BEST_FINISH_RANK[derived_finish]
    ):
        return False

    reference_year = reference.get("best_finish_year", "").strip()
    derived_year = (
        str(derived.get("best_finish_year"))
        if derived.get("best_finish_year") is not None
        else ""
    )
    if reference_year and reference_year != derived_year:
        candidate_years = {
            str(item.get("calendar_year", "") or "")
            for item in candidates
            if item.get("calendar_year") is not None
        }
        if reference_year not in candidate_years:
            return False

    if reference_year and (
        reference_year != derived_year or reference_finish != derived_finish
    ):
        year_candidates = [
            item
            for item in candidates
            if str(item.get("calendar_year", "") or "") == reference_year
        ]
        if reference_finish == "NATIONAL_CHAMPION" and not any(
            str(item.get("source", {}).get("played_result", "") or "")
            .strip()
            .upper()
            == "W"
            for item in year_candidates
        ):
            return False
        if reference_finish == "NATIONAL_RUNNER_UP" and not any(
            str(item.get("source", {}).get("played_result", "") or "")
            .strip()
            .upper()
            == "L"
            for item in year_candidates
        ):
            return False

    return True


def _ncaa_round_patch_decisions(
    school_key: str,
    candidates: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    """Surface unresolved projected NCAA rounds as explicit Gate-1 authority."""

    decisions: list[dict[str, Any]] = []
    for item in candidates:
        source = item["source"]
        game_id = str(item.get("canonical_game_id", "") or "")
        source_date = source.get("game_date", "").strip()
        canonical_date = str(item.get("canonical_game_date", "") or source_date)
        source_game_id = source.get("source_game_id", "").strip()
        opponent = source.get("normalized_opponent_key", "").strip()
        decisions.append(
            {
                "decision_id": _decision_id(
                    "NCAA-ROUND-PATCH",
                    source_game_id,
                ),
                "category": "ncaa_round_patch",
                "source_game_id": source_game_id,
                "canonical_game_id": game_id,
                "season_label": source.get("season_label", "").strip(),
                **_date_fields(source_date, canonical_date),
                "matchup": f"{school_key} vs {opponent}",
                "field_name": "postseason_round",
                "source_value": "",
                "canonical_value": "",
                "relevant_evidence": (
                    "Projected NCAA game remains round-blank after the safe canonical "
                    "fallback. A deeper verified program accomplishment may depend on "
                    "this row, but the exact round must come from authoritative evidence "
                    "and explicit Owner Gate 1 approval."
                ),
                "recommended_action": "REVIEW_REQUIRED",
                "allowed_actions": sorted(NCAA_ROUND_PATCH_ACTIONS),
                "decision": "PENDING",
                "resolution_basis": "",
                "canonical_patch_json": "{}",
                "source_patch_json": "{}",
                "notes": (
                    "Historical NCAA round enrichment only; raw source text remains "
                    "unchanged."
                ),
            }
        )
    return decisions


def _new_game_site_patch_decision(
    school_key: str,
    source: dict[str, str],
    status: str,
    venue_name_map: dict[str, str],
    venue_metadata: dict[str, list[dict[str, str]]],
    global_venues_by_id: dict[str, dict[str, str]],
) -> dict[str, Any] | None:
    """Return an owner-gated H/A/N patch decision for a new NCAA game when safe.

    This path is deliberately narrow. It applies only when Research already fixed
    the exact physical venue/location, the new game remains UNKNOWN for H/A/N, and
    at least one explicit non-UNKNOWN source-site classification would make the
    projected NCAA canonical row fully valid. The frozen source row is not changed
    during preflight; any approved patch is applied transactionally before ingestion.
    """

    if (
        status != ingest_school.NEW_GAME
        or source.get("curated_game_type", "").strip() != "NCAA_TOURNAMENT"
        or source.get("curated_site_type", "").strip() != "UNKNOWN"
        or not source.get("curated_venue_name", "").strip()
    ):
        return None

    venue = ingest_school.resolve_venue_metadata(source, venue_metadata)
    venue_key = venue.get("venue_key", "").strip()
    venue_id = venue.get("venue_id", "").strip()
    if not venue_key or not venue_id:
        return None

    viable_sites: list[str] = []
    for proposed_site in sorted(NEW_GAME_SITE_PATCH_VALUES):
        projected = dict(source)
        projected["curated_site_type"] = proposed_site
        source_id = source.get("source_game_id", "").strip() or "UNKNOWN"
        candidate = ingest_school.build_new_canonical(
            projected,
            f"PREFLIGHT-NCAA-{source_id}",
            venue_name_map,
            venue_metadata,
        )
        if not canonical_ncaa_errors([candidate], global_venues_by_id):
            viable_sites.append(proposed_site)

    if not viable_sites:
        return None

    source_game_id = source.get("source_game_id", "").strip()
    opponent = source.get("normalized_opponent_key", "").strip()
    return {
        "decision_id": _decision_id("NEW-GAME-SITE-PATCH", source_game_id),
        "category": "new_game_site_patch",
        "source_game_id": source_game_id,
        "canonical_game_id": "",
        "season_label": source.get("season_label", "").strip(),
        **_date_fields(source.get("game_date", "").strip(), ""),
        "matchup": f"{school_key} vs {opponent}",
        "field_name": "site_type",
        "source_value": "UNKNOWN",
        "canonical_value": "[new canonical game]",
        "relevant_evidence": (
            "New NCAA Tournament game has an exact accepted physical venue "
            f"{source.get('curated_venue_name', '').strip()} "
            f"({venue_key}/{venue_id}) with registry geography "
            f"{venue.get('city', '').strip()}, {venue.get('state', '').strip()}, "
            "but frozen H/A/N remains UNKNOWN. NCAA publication requires the exact "
            "venue/location and an explicit owner historical ruling is required before "
            "the source H/A/N may change."
        ),
        "recommended_action": "REVIEW_REQUIRED",
        "allowed_actions": sorted(NEW_GAME_SITE_PATCH_ACTIONS),
        "allowed_source_site_values": viable_sites,
        "decision": "PENDING",
        "resolution_basis": "",
        "canonical_patch_json": "{}",
        "source_patch_json": "{}",
        "notes": (
            "If approved, the sealed transaction patches curated_site_type before "
            "ingestion; raw_text and the Integration Freeze baseline remain preserved."
        ),
    }


def _new_game_date_patch_decision(
    school_key: str,
    source: dict[str, str],
    status: str,
    directive: dict[str, str] | None,
) -> dict[str, Any] | None:
    """Expose one owner-gated date patch only for frozen owner-final NEW_GAME authority."""
    if status != ingest_school.NEW_GAME or directive is None:
        return None
    source_id = source.get("source_game_id", "").strip()
    original = source.get("game_date", "").strip()
    corrected = str(directive.get("game_date", "")).strip()
    if not source_id or not original or not corrected:
        raise WorkflowError("owner-final new-game date decision is incomplete")

    # Reuse the same exact-date and same-season invariants enforced at seal/apply.
    probe = {
        "decision_id": _decision_id("NEW-GAME-DATE-PATCH", source_id),
        "category": "new_game_date_patch",
        "canonical_game_id": "",
        "season_label": source.get("season_label", "").strip(),
        "source_game_date": original,
    }
    _reviewed_new_game_date_patch(probe, {"game_date": corrected})

    opponent = source.get("normalized_opponent_key", "").strip()
    return {
        "decision_id": probe["decision_id"],
        "category": "new_game_date_patch",
        "source_game_id": source_id,
        "canonical_game_id": "",
        "season_label": source.get("season_label", "").strip(),
        **_date_fields(original, ""),
        "matchup": f"{school_key} vs {opponent}",
        "field_name": "game_date",
        "source_value": original,
        "canonical_value": "[new canonical game]",
        "relevant_evidence": directive["directive_line"],
        "recommended_action": "APPLY_SOURCE_DATE_PATCH",
        "allowed_actions": sorted(NEW_GAME_DATE_PATCH_ACTIONS),
        "allowed_source_date_value": corrected,
        "owner_final_directive_kind": directive["directive_kind"],
        "owner_final_directive_sha256": directive["directive_sha256"],
        "source_game_type": source.get("curated_game_type", "").strip(),
        "planned_identity_status": status,
        "decision": "PENDING",
        "resolution_basis": "",
        "canonical_patch_json": "{}",
        "source_patch_json": "{}",
        "notes": (
            "Owner-final Research authority is preserved unchanged in the frozen package. "
            "If approved at Gate 1, the sealed transaction patches only game_date before "
            "ingestion and records both old and corrected dates in provenance."
        ),
    }


def _planned_venue_geography_errors(
    source: dict[str, str],
    status: str,
    game_id: str,
    canonical_by_id: dict[str, dict[str, str]],
    venue_metadata: dict[str, dict[str, str]],
) -> list[str]:
    """Catch unsafe proposed venue enrichment before Owner Gate 1."""

    if status != ingest_school.CONFIDENT:
        return []

    canonical = canonical_by_id.get(game_id)
    if canonical is None:
        return []

    conflict = ingest_school.venue_geography_enrichment_conflict(
        source,
        canonical,
        venue_metadata,
    )
    if conflict is None:
        return []

    return [
        (
            f"{game_id}: canonical geography "
            f"{conflict['canonical_city']}, {conflict['canonical_state']} "
            f"conflicts with proposed venue {conflict['venue_name']} "
            f"({conflict['venue_id']}) registry geography "
            f"{conflict['registry_city']}, {conflict['registry_state']}; "
            "resolve the source/canonical location conflict before owner approval"
        )
    ]


def _planned_ncaa_safety_errors(
    source: dict[str, str],
    status: str,
    game_id: str,
    canonical_by_id: dict[str, dict[str, str]],
    venue_name_map: dict[str, str],
    venue_metadata: dict[str, dict[str, str]],
    global_venues_by_id: dict[str, dict[str, str]],
) -> list[str]:
    # Evaluate the NCAA state that would exist after safe ingestion.
    # REVIEW identities stay owner-gated; any later FORCE_NEW outcome is
    # independently protected by ingestion's pre-write NCAA gate.
    if status == ingest_school.REVIEW:
        return []

    if status == ingest_school.CONFIDENT:
        canonical = canonical_by_id.get(game_id)
        if canonical is None:
            return [f"{game_id or '[unknown]'}: matched canonical game is missing"]
        candidate = dict(canonical)
        for field_name, value in ingest_school.canonical_enrichment_candidates(
            source,
            candidate,
            venue_metadata,
        ):
            candidate[field_name] = value
    elif status == ingest_school.NEW_GAME:
        source_id = source.get("source_game_id", "").strip() or "UNKNOWN"
        candidate = ingest_school.build_new_canonical(
            source,
            f"PREFLIGHT-NCAA-{source_id}",
            venue_name_map,
            venue_metadata,
        )
    else:
        return []

    return canonical_ncaa_errors([candidate], global_venues_by_id)


def _home_relationship_boundary(value: str, *, end: bool):
    value = chronology_clean(value)
    if end and value.casefold() in {"present", "current"}:
        return None
    return parse_boundary(value, end=end)


def _home_relationship_covers(rel: dict[str, str], game_day) -> bool:
    start = _home_relationship_boundary(rel.get("relationship_start", ""), end=False)
    end = _home_relationship_boundary(rel.get("relationship_end", ""), end=True)
    if start is None and end is None:
        return False
    if start is not None and game_day < start:
        return False
    if end is not None and game_day > end:
        return False
    return True


def _full_season_home_relationship_covered(
    rel: dict[str, str],
    season_label: str,
) -> bool:
    if not season_label:
        return False
    season_start = parse_boundary(season_label, end=False)
    season_end = parse_boundary(season_label, end=True)
    rel_start = _home_relationship_boundary(rel.get("relationship_start", ""), end=False)
    rel_end = _home_relationship_boundary(rel.get("relationship_end", ""), end=True)
    if season_start is None or season_end is None:
        return False
    if rel_start is None and rel_end is None:
        return False
    if rel_start is not None and rel_start > season_start:
        return False
    if rel_end is not None and rel_end < season_end:
        return False
    return True


def _canonical_home_program(game: dict[str, str]) -> str:
    site = chronology_clean(game.get("site_type"))
    if site == "TEAM_A_HOME":
        return chronology_clean(game.get("team_a_key"))
    if site == "TEAM_B_HOME":
        return chronology_clean(game.get("team_b_key"))
    return ""


def _home_relationship_candidates(
    game: dict[str, str],
    relationships: list[dict[str, str]],
) -> list[dict[str, str]]:
    game_day = parse_game_date(game.get("game_date", ""))
    if game_day is not None:
        return _dedupe_relationships(
            [rel for rel in relationships if _home_relationship_covers(rel, game_day)]
        )
    season_label = chronology_clean(game.get("season_label"))
    return _dedupe_relationships(
        [
            rel
            for rel in relationships
            if _full_season_home_relationship_covered(rel, season_label)
        ]
    )


def _deterministic_reciprocal_home_backfill_available(
    game: dict[str, str],
    relationships: list[dict[str, str]],
    venues_by_id: dict[str, dict[str, str]],
    venues_by_key: dict[str, dict[str, str]],
) -> bool:
    matches = _home_relationship_candidates(game, relationships)
    if len(matches) != 1:
        return False

    rel = matches[0]
    if not chronology_clean(rel.get("source_basis")):
        return False
    registry, registry_error = _registry_identity(
        rel,
        venues_by_id,
        venues_by_key,
    )
    if registry_error or registry is None:
        return False

    desired = {
        "venue_id": chronology_clean(registry.get("venue_id")),
        "venue_key": chronology_clean(registry.get("venue_key")),
        "site_city": chronology_clean(registry.get("city")),
        "site_state": chronology_clean(registry.get("state")),
    }
    for field, proposed in desired.items():
        current = chronology_clean(game.get(field))
        if current and current != proposed:
            return False
    return True



def _verified_correction_identity_context(
    repo: Path, school_key: str,
) -> dict[str, Any] | None:
    """Require a frozen, byte-matching correction package for identity changes.

    Unlike ordinary assertion/site drift, an opponent key is representation
    metadata outside the semantic snapshot. The package hash therefore matters.
    This deliberately reads no Git history: disposable copies have no .git.
    """
    context = _correction_assertion_reconciliation_context(repo, school_key)
    if context is None:
        return None
    path = repo / ".onboarding" / school_key / "integration-freeze.json"
    manifest = json.loads(path.read_text(encoding="utf-8"))
    expected = manifest.get("package_member_sha256", {})
    source = repo / "schools" / school_key / "source-games.csv"
    expected_source_hash = (
        str(expected.get("source-games.csv", ""))
        if isinstance(expected, dict)
        else ""
    )
    if (
        not re.fullmatch(r"[0-9a-f]{64}", expected_source_hash)
        or not re.fullmatch(r"[0-9a-f]{40}", str(manifest.get("research_base_sha", "")))
    ):
        raise WorkflowError(
            "correction identity requires the exact verified frozen package/source hash"
        )
    return {
        **context,
        "research_base_sha": manifest["research_base_sha"],
        "expected_source_game_hash": expected_source_hash,
        "source_package_exact": sha256_file(source) == expected_source_hash,
    }


def _published_correction_opponent_rows(
    repo: Path, school_key: str, research_base_sha: str,
) -> dict[str, dict[str, str]]:
    """Use immutable published source identities only in real-repo preflight."""
    try:
        raw = subprocess.check_output(
            ["git", "show", f"{research_base_sha}:schools/{school_key}/source-games.csv"],
            cwd=repo, text=True, encoding="utf-8-sig", stderr=subprocess.PIPE,
        )
    except (OSError, subprocess.CalledProcessError) as exc:
        raise WorkflowError("cannot inspect correction's immutable opponent baseline") from exc
    rows = list(csv.DictReader(io.StringIO(raw, newline="")))
    by_id = {row.get("source_game_id", "").strip(): row for row in rows}
    if len(by_id) != len(rows) or "" in by_id:
        raise WorkflowError("immutable correction baseline has invalid source IDs")
    return by_id


def _archived_applied_correction_decision(
    repo: Path,
    school_key: str,
    source_id: str,
    game_id: str,
    canonical: dict[str, str],
    *,
    marker_kind: str,
    expected_category: str,
    expected_action: str,
) -> dict[str, Any] | None:
    """Return one exact archived sealed correction decision already applied.

    A current canonical note is not authority by itself. The note must identify
    an archived approved plan whose full hash, school, decision, source, game,
    category, and action all match the current correction context.
    """
    if marker_kind == "identity":
        marker = (
            r"\[OWNER_APPROVED_CORRECTION_IDENTITY "
            + rf"school={re.escape(school_key)} "
            + rf"source={re.escape(source_id)} "
            + r"old=[^\s\]]+ new=[^\s\]]+ "
            + r"decision=([^\s\]]+) plan=([0-9a-f]{12})\]"
        )
    elif marker_kind == "site":
        marker = (
            r"\[OWNER_APPROVED_CORRECTION_SITE_PATCH "
            + rf"school={re.escape(school_key)} "
            + rf"source={re.escape(source_id)} "
            + r"decision=([^\s\]]+) plan=([0-9a-f]{12})\]"
        )
    else:
        raise WorkflowError("invalid correction applied-state marker kind")

    matches = re.findall(marker, canonical.get("notes", ""))
    if not matches:
        return None
    if len(matches) != 1:
        raise WorkflowError(
            f"{source_id}: ambiguous applied correction marker population"
        )
    decision_id, plan_prefix = matches[0]
    archive = (
        repo / "data/reconciliation/onboarding-decisions"
        / f"{school_key}-{plan_prefix}.json"
    )
    if not archive.is_file():
        raise WorkflowError(
            f"{source_id}: applied correction marker lacks archived sealed plan"
        )
    try:
        approved = json.loads(archive.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise WorkflowError(
            f"{source_id}: archived sealed correction plan is unreadable"
        ) from exc
    approved_hash = str(approved.get("approved_plan_hash", ""))
    if (
        approved.get("school_key") != school_key
        or not re.fullmatch(r"[0-9a-f]{64}", approved_hash)
        or not approved_hash.startswith(plan_prefix)
    ):
        raise WorkflowError(
            f"{source_id}: archived sealed correction plan identity mismatch"
        )
    items = [
        item for item in approved.get("decisions", [])
        if item.get("decision_id") == decision_id
    ]
    if len(items) != 1:
        raise WorkflowError(
            f"{source_id}: archived sealed correction decision is missing or duplicated"
        )
    item = items[0]
    if (
        item.get("category") != expected_category
        or item.get("decision") != expected_action
        or item.get("source_game_id") != source_id
        or item.get("canonical_game_id") != game_id
    ):
        raise WorkflowError(
            f"{source_id}: archived sealed correction decision context mismatch"
        )
    return item


def _verified_applied_correction_source_note_delta(
    repo: Path,
    school_key: str,
    source_id: str,
    canonical: dict[str, str],
    context: dict[str, Any],
) -> None:
    """Verify the only supported post-apply source-package mutation.

    Identity+site correction execution may append one deterministic explanatory
    note to the authorized source row. The staged HEAD package must equal the
    frozen package hash, every other row/field must remain exact, and the note
    must be reproduced exactly from the archived sealed site decision.
    """
    if context.get("source_package_exact"):
        return

    applied_site = _archived_applied_correction_decision(
        repo,
        school_key,
        source_id,
        canonical.get("canonical_game_id", "").strip(),
        canonical,
        marker_kind="site",
        expected_category="correction_site_patch",
        expected_action="APPLY_CANONICAL_PATCH",
    )
    if applied_site is None:
        raise WorkflowError(
            f"{source_id}: correction source package changed without sealed site authority"
        )

    relative = f"schools/{school_key}/source-games.csv"
    try:
        staged_bytes = subprocess.check_output(
            ["git", "show", f"HEAD:{relative}"],
            cwd=repo,
            stderr=subprocess.PIPE,
        )
    except (OSError, subprocess.CalledProcessError) as exc:
        raise WorkflowError(
            f"{source_id}: cannot inspect staged correction source package"
        ) from exc
    expected_source_hash = str(context.get("expected_source_game_hash", ""))
    if not re.fullmatch(r"[0-9a-f]{64}", expected_source_hash):
        manifest_path = repo / ".onboarding" / school_key / "integration-freeze.json"
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise WorkflowError(
                f"{source_id}: cannot read correction Integration Freeze for applied source proof"
            ) from exc
        expected_source_hash = str(
            manifest.get("package_member_sha256", {}).get("source-games.csv", "")
        )
    if (
        not re.fullmatch(r"[0-9a-f]{64}", expected_source_hash)
        or hashlib.sha256(staged_bytes).hexdigest() != expected_source_hash
    ):
        raise WorkflowError(
            f"{source_id}: HEAD source package does not match frozen correction package"
        )

    current_path = repo / relative
    staged_text = staged_bytes.decode("utf-8-sig")
    staged_reader = csv.DictReader(io.StringIO(staged_text, newline=""))
    staged_fields = list(staged_reader.fieldnames or [])
    current_fields, current_rows = read_csv_table(current_path)
    staged_rows = list(staged_reader)
    if staged_fields != current_fields or len(staged_rows) != len(current_rows):
        raise WorkflowError(
            f"{source_id}: applied correction source package structure changed"
        )

    staged_by_id = {
        row.get("source_game_id", "").strip(): row for row in staged_rows
    }
    current_by_id = {
        row.get("source_game_id", "").strip(): row for row in current_rows
    }
    if (
        set(staged_by_id) != set(current_by_id)
        or len(staged_by_id) != len(staged_rows)
        or len(current_by_id) != len(current_rows)
    ):
        raise WorkflowError(
            f"{source_id}: applied correction source package row IDs changed"
        )
    patch = applied_site.get("canonical_patch")
    if not isinstance(patch, dict) or set(patch) != CORRECTION_SITE_PATCH_FIELDS:
        raise WorkflowError(
            f"{source_id}: archived sealed site decision has invalid canonical patch"
        )
    staged = staged_by_id.get(source_id)
    current = current_by_id.get(source_id)
    if staged is None or current is None:
        raise WorkflowError(
            f"{source_id}: applied correction source row is missing"
        )
    expected_note = _append_note(
        staged.get("notes", ""),
        (
            "OWNER GATE 1 SUPERSEDING CANONICAL SITE: "
            f"site_type={patch['site_type']}; "
            f"home={canonical.get('designated_home_team_key', '') or '[neutral]'}; "
            f"venue_id={patch['venue_id'] or '[unresolved]'}; "
            f"venue_key={patch['venue_key'] or '[unresolved]'}; "
            f"locality={patch['site_city']}, {patch['site_state']}; "
            f"basis={applied_site['resolution_basis']}; "
            "any contradictory earlier owner-approval claim in preserved notes "
            "is superseded; source H/A/N and raw_text remain unchanged; "
            f"decision={applied_site['decision_id']}."
        ),
    )
    for sid, staged_row in staged_by_id.items():
        current_row = current_by_id[sid]
        if sid != source_id:
            if current_row != staged_row:
                raise WorkflowError(
                    f"{source_id}: unrelated source row changed after sealed correction"
                )
            continue
        for field in staged_fields:
            expected_value = expected_note if field == "notes" else staged_row.get(field, "")
            if current_row.get(field, "") != expected_value:
                raise WorkflowError(
                    f"{source_id}: applied correction source row has unauthorized {field} drift"
                )


def _post_publication_identity_review_decisions(
    repo: Path,
    school_key: str,
    sources: list[dict[str, str]],
    canonical_by_id: dict[str, dict[str, str]],
    assertions_by_source: dict[tuple[str, str], list[dict[str, str]]],
    assertions_by_game: dict[str, list[dict[str, str]]],
) -> tuple[list[dict[str, Any]], dict[str, dict[str, str]]]:
    """Review only exact, collision-free one-assertion opponent corrections."""
    projected = dict(canonical_by_id)
    context = _verified_correction_identity_context(repo, school_key)
    if context is None:
        return [], projected
    baseline = _published_correction_opponent_rows(
        repo, school_key, context["research_base_sha"]
    )
    source_by_id = {row.get("source_game_id", "").strip(): row for row in sources}
    decisions: list[dict[str, Any]] = []
    for sid in sorted(context["correction_source_game_ids"]):
        source = source_by_id.get(sid)
        if source is None:
            continue  # Newly added/out-of-scope correction rows cannot retarget an assertion.
        original = baseline.get(sid)
        if original is None:
            continue  # A newly added source game has no published identity to repair.
        old_key = original.get("normalized_opponent_key", "").strip()
        new_key = source.get("normalized_opponent_key", "").strip()
        if old_key == new_key:
            continue
        if not old_key or not new_key or new_key == school_key:
            raise WorkflowError(f"{sid}: invalid frozen correction opponent identity")
        if any(
            source.get(field, "") != str(context["post_rows"].get(sid, {}).get(field, ""))
            for field in context["fields"]
        ):
            raise WorkflowError(f"{sid}: correction identity source differs from frozen snapshot")
        linked = assertions_by_source.get((school_key, sid), [])
        if len(linked) != 1:
            raise WorkflowError(f"{sid}: correction identity needs exactly one source assertion")
        assertion = linked[0]
        game_id = assertion.get("canonical_game_id", "").strip()
        game = canonical_by_id.get(game_id)
        if game is None or len(assertions_by_game.get(game_id, [])) != 1:
            raise WorkflowError(f"{sid}: correction identity needs an exclusively linked canonical game")
        common_identity_context_ok = (
            assertion.get("source_program_key", "").strip() == school_key
            and assertion.get("source_game_id", "").strip() == sid
            and assertion.get("season_label", "").strip()
                == source.get("season_label", "").strip()
            and game.get("season_label", "").strip()
                == source.get("season_label", "").strip()
            and original.get("source_program_key", "").strip() == school_key
        )
        old_identity_state = (
            assertion.get("normalized_opponent_key", "").strip() == old_key
            and tuple(sorted((school_key, old_key))) ==
                (game.get("team_a_key", "").strip(), game.get("team_b_key", "").strip())
        )
        new_identity_state = (
            assertion.get("normalized_opponent_key", "").strip() == new_key
            and assertion.get("normalized_opponent_name", "").strip()
                == source.get("normalized_opponent_name", "").strip()
            and tuple(sorted((school_key, new_key))) ==
                (game.get("team_a_key", "").strip(), game.get("team_b_key", "").strip())
        )
        if not common_identity_context_ok:
            raise WorkflowError(
                f"{sid}: assertion/canonical correction context does not match published baseline"
            )
        if new_identity_state:
            applied = _archived_applied_correction_decision(
                repo,
                school_key,
                sid,
                game_id,
                game,
                marker_kind="identity",
                expected_category="correction_identity_patch",
                expected_action=CORRECTION_IDENTITY_ACTION,
            )
            if applied is None:
                raise WorkflowError(
                    f"{sid}: corrected identity exists without sealed applied authority"
                )
            _verified_applied_correction_source_note_delta(
                repo, school_key, sid, game, context
            )
            current_identity = {
                field: game.get(field, "") for field in CORRECTION_IDENTITY_FIELDS
            }
            if (
                applied.get("old_opponent_key") != old_key
                or applied.get("new_opponent_key") != new_key
                or applied.get("assertion_id") != assertion.get("assertion_id")
                or applied.get("canonical_identity_projected") != current_identity
            ):
                raise WorkflowError(
                    f"{sid}: applied correction identity differs from archived sealed decision"
                )
            drift = assertion_drift(source, assertion)
            if drift and not _is_authorized_correction_assertion_drift(
                context, source, assertion, drift
            ):
                raise WorkflowError(
                    f"{sid}: applied correction has unauthorized assertion drift"
                )
            projected[game_id] = game
            continue
        if not old_identity_state:
            raise WorkflowError(
                f"{sid}: original assertion/canonical identity does not match published baseline"
            )
        if not context.get("source_package_exact"):
            raise WorkflowError(
                f"{sid}: pre-apply correction source package no longer matches frozen package"
            )
        drift = assertion_drift(source, assertion)
        if drift and not _is_authorized_correction_assertion_drift(
            context, source, assertion, drift
        ):
            raise WorkflowError(f"{sid}: identity correction also has unapproved assertion drift")
        target_pair = tuple(sorted((school_key, new_key)))
        if any(
            candidate.get("canonical_game_id") != game_id
            and (candidate.get("team_a_key"), candidate.get("team_b_key")) == target_pair
            and candidate.get("season_label") == game.get("season_label")
            for candidate in canonical_by_id.values()
        ):
            raise WorkflowError(f"{sid}: corrected canonical pair/season collision")
        mapped = correction_canonical_view(game, old_key, new_key)
        expected = {field: game.get(field, "") for field in CORRECTION_IDENTITY_FIELDS}
        outcome = {field: mapped.get(field, "") for field in CORRECTION_IDENTITY_FIELDS}
        projected[game_id] = mapped
        decisions.append({
            "decision_id": _decision_id("CORRECTION-IDENTITY", sid, game_id),
            "category": "correction_identity_patch",
            "source_game_id": sid,
            "canonical_game_id": game_id,
            "season_label": source.get("season_label", ""),
            **_date_fields(source.get("game_date", ""), game.get("game_date", "")),
            "matchup": f"{school_key} vs {new_key}",
            "field_name": "normalized_opponent_key",
            "source_value": new_key,
            "canonical_value": old_key,
            "old_opponent_key": old_key,
            "new_opponent_key": new_key,
            "assertion_id": assertion.get("assertion_id", ""),
            "canonical_identity_expected": expected,
            "canonical_identity_projected": outcome,
            "relevant_evidence": (
                f"Immutable published {sid}: {old_key}; corrected frozen source: {new_key}; "
                f"one assertion {assertion.get('assertion_id', '')}; canonical {game_id}; "
                "no corrected-pair collision. Literal source evidence is retained."
            ),
            "recommended_action": CORRECTION_IDENTITY_ACTION,
            "allowed_actions": [CORRECTION_IDENTITY_ACTION],
            "decision": "PENDING",
            "resolution_basis": "",
            "canonical_patch_json": "{}",
            "source_patch_json": "{}",
            "notes": "Retarget the existing canonical ID before ingestion; no free-form identity patch.",
        })
    return decisions, projected


def apply_pre_ingest_correction_identity_patches(
    repo: Path, approved: dict[str, Any],
) -> dict[str, int]:
    """Sealed correction-only retarget, before ordinary existing-assertion ingestion.

    This code is reachable only through an approved sealed transaction. It never
    changes source literal labels, raw text, or normal ingestion semantics.
    """
    items = [
        item for item in approved.get("decisions", [])
        if item.get("category") == "correction_identity_patch"
    ]
    if not items:
        return {}
    school = approved["school_key"]
    context = _verified_correction_identity_context(repo, school)
    if context is None:
        raise WorkflowError("correction identity patches require a verified correction freeze")
    if not context.get("source_package_exact"):
        raise WorkflowError(
            "correction identity requires the exact verified frozen package/source hash"
        )
    source_path = repo / "schools" / school / "source-games.csv"
    canonical_path = repo / "data/canonical/games.csv"
    assertion_path = repo / "data/evidence/game-assertions.csv"
    sources = {row.get("source_game_id", ""): row for row in read_csv(source_path)}
    cf, canonicals = read_csv_table(canonical_path)
    af, assertions = read_csv_table(assertion_path)
    canonical_by_id = {r.get("canonical_game_id", ""): r for r in canonicals}
    by_source: dict[tuple[str, str], list[dict[str, str]]] = defaultdict(list)
    by_game: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in assertions:
        by_source[(row.get("source_program_key", ""), row.get("source_game_id", ""))].append(row)
        by_game[row.get("canonical_game_id", "")].append(row)

    seen: set[str] = set()
    for item in items:
        sid = str(item.get("source_game_id", "")).strip()
        did = str(item.get("decision_id", "")).strip()
        game_id = str(item.get("canonical_game_id", "")).strip()
        old_key = str(item.get("old_opponent_key", "")).strip()
        new_key = str(item.get("new_opponent_key", "")).strip()
        source = sources.get(sid)
        linked = by_source.get((school, sid), [])
        game = canonical_by_id.get(game_id)
        if (
            sid in seen or sid not in context["correction_source_game_ids"]
            or item.get("decision") != CORRECTION_IDENTITY_ACTION
            or item.get("canonical_patch") or item.get("source_patch")
            or source is None or game is None or len(linked) != 1
            or len(by_game.get(game_id, [])) != 1
            or not old_key or not new_key or old_key == new_key or new_key == school
        ):
            raise WorkflowError(f"{did}: invalid or out-of-scope sealed correction identity")
        seen.add(sid)
        assertion = linked[0]
        if (
            assertion.get("assertion_id") != item.get("assertion_id")
            or assertion.get("canonical_game_id") != game_id
            or assertion.get("normalized_opponent_key") != old_key
            or source.get("normalized_opponent_key") != new_key
            or source.get("source_program_key") != school
            or source.get("season_label") != game.get("season_label")
            or (game.get("team_a_key"), game.get("team_b_key")) !=
                tuple(sorted((school, old_key)))
            or any(
                source.get(field, "") != str(context["post_rows"].get(sid, {}).get(field, ""))
                for field in context["fields"]
            )
        ):
            raise WorkflowError(f"{did}: frozen source/assertion/original canonical identity changed")
        drift = assertion_drift(source, assertion)
        if drift and not _is_authorized_correction_assertion_drift(
            context, source, assertion, drift
        ):
            raise WorkflowError(f"{did}: unauthorized correction assertion drift")
        expected = {field: game.get(field, "") for field in CORRECTION_IDENTITY_FIELDS}
        mapped = correction_canonical_view(game, old_key, new_key)
        outcome = {field: mapped.get(field, "") for field in CORRECTION_IDENTITY_FIELDS}
        if (
            expected != item.get("canonical_identity_expected")
            or outcome != item.get("canonical_identity_projected")
            or any(
                other.get("canonical_game_id") != game_id
                and (other.get("team_a_key"), other.get("team_b_key")) ==
                    tuple(sorted((school, new_key)))
                and other.get("season_label") == game.get("season_label")
                for other in canonicals
            )
        ):
            raise WorkflowError(f"{did}: canonical identity changed or collides")
        game.update(outcome)
        game["notes"] = _append_note(
            game.get("notes", ""),
            f"[OWNER_APPROVED_CORRECTION_IDENTITY school={school} source={sid} "
            f"old={old_key} new={new_key} decision={did} "
            f"plan={approved['approved_plan_hash'][:12]}]",
        )
        assertion["normalized_opponent_key"] = new_key
        assertion["normalized_opponent_name"] = source.get("normalized_opponent_name", "")
    write_csv_preserving_format(canonical_path, cf, canonicals)
    write_csv_preserving_format(assertion_path, af, assertions)
    return {"correction_identity_patches": len(items)}


def _verified_correction_ingest_locality_enrichment(
    source: dict[str, str],
    expected: dict[str, str],
    actual: dict[str, str],
) -> bool:
    """Admit ONLY the atomic city/state fill performed by ordinary ingestion.

    This does not authorize a changed venue, site type, home designation, or
    arbitrary canonical mutation. A Gate 1 patch remains mandatory even if
    ingestion already supplied exactly its historically supported locality.
    """
    if expected == actual:
        return False
    filled = dict(expected)
    for field, value in atomic_location_enrichments(
        expected.get("site_city", ""),
        expected.get("site_state", ""),
        source.get("city", ""),
        source.get("state", ""),
    ):
        filled[field] = value
    return filled != expected and filled == actual


def _post_publication_site_review_decisions(
    repo: Path,
    school_key: str,
    sources: list[dict[str, str]],
    canonical_by_id: dict[str, dict[str, str]],
    assertions_by_source: dict[tuple[str, str], list[dict[str, str]]],
    assertions_by_game: dict[str, list[dict[str, str]]],
) -> list[dict[str, Any]]:
    """Propose explicit Gate 1 site reviews for frozen published corrections only.

    No school, H/A/N, venue, or correction outcome is inferred. The verified
    Integration Freeze restricts the exact source IDs and the owner supplies an
    explicit complete site patch for each resulting review decision.
    """
    context = _correction_assertion_reconciliation_context(repo, school_key)
    if context is None:
        return []
    by_source = {row.get("source_game_id", ""): row for row in sources}
    decisions: list[dict[str, Any]] = []
    for source_id in sorted(context["correction_source_game_ids"]):
        source = by_source.get(source_id)
        if source is None:
            raise WorkflowError(
                f"correction site review: {source_id} not in published source scope"
            )
        assertions = assertions_by_source.get((school_key, source_id), [])
        if len(assertions) != 1:
            raise WorkflowError(
                f"correction site review: {source_id} requires exactly one assertion"
            )
        assertion = assertions[0]
        game_id = assertion.get("canonical_game_id", "").strip()
        canonical = canonical_by_id.get(game_id)
        if canonical is None:
            raise WorkflowError(
                f"correction site review: {source_id} lacks an existing canonical game"
            )
        post = context["post_rows"].get(source_id)
        pre = context["pre_rows"].get(source_id)
        if not isinstance(post, dict) or not isinstance(pre, dict):
            raise WorkflowError(
                f"correction site review: {source_id} lacks verified snapshots"
            )
        if any(source.get(field, "") != str(post.get(field, ""))
               for field in context["fields"]):
            raise WorkflowError(
                f"correction site review: {source_id} differs from frozen source"
            )
        drift = assertion_drift(source, assertion)
        if drift and not _is_authorized_correction_assertion_drift(
            context, source, assertion, drift
        ):
            raise WorkflowError(
                f"correction site review: {source_id} has unauthorized assertion drift"
            )
        # A correction may cover scores, dates, or other non-site fields.
        # Site reviews are limited to site-field changes or an explicit
        # owner-authorized canonical site amendment in the corrected notes.
        site_fields = {"curated_site_type", "curated_venue_name", "city", "state"}
        site_delta = any(
            str(pre.get(field, "")) != str(post.get(field, ""))
            for field in site_fields
        )
        note = source.get("notes", "").casefold()
        explicit_site_authority = (
            bool(re.search(r"\bowner[- ]approved\b[^\n]{0,80}\bcanonical\b", note))
            and bool(re.search(r"\b(home|neutral|h/a/n|site)\b", note))
        )
        if not site_delta and not explicit_site_authority:
            continue

        applied_site = _archived_applied_correction_decision(
            repo,
            school_key,
            source_id,
            game_id,
            canonical,
            marker_kind="site",
            expected_category="correction_site_patch",
            expected_action="APPLY_CANONICAL_PATCH",
        )
        if applied_site is not None:
            _verified_applied_correction_source_note_delta(
                repo, school_key, source_id, canonical, context
            )
            patch = applied_site.get("canonical_patch")
            current_site = {
                key: canonical.get(key, "").strip()
                for key in CORRECTION_SITE_PATCH_FIELDS
            }
            expected_site = (
                {
                    key: str(patch.get(key, "") or "").strip()
                    for key in CORRECTION_SITE_PATCH_FIELDS
                }
                if isinstance(patch, dict)
                else {}
            )
            if (
                set(patch or {}) != set(CORRECTION_SITE_PATCH_FIELDS)
                or current_site != expected_site
            ):
                raise WorkflowError(
                    f"correction site review: {source_id} differs from archived sealed patch"
                )
            continue

        expected = {
            key: canonical.get(key, "").strip()
            for key in sorted(CORRECTION_SITE_PATCH_FIELDS)
        }
        reciprocal = sorted({
            row.get("source_program_key", "").strip()
            for row in assertions_by_game.get(game_id, [])
            if row.get("source_program_key", "").strip() not in {"", school_key}
        })
        decisions.append({
            "decision_id": _decision_id("CORRECTION-SITE", source_id, game_id),
            "category": "correction_site_patch",
            "source_game_id": source_id,
            "canonical_game_id": game_id,
            "season_label": canonical.get("season_label", ""),
            **_date_fields(source.get("game_date", ""), canonical.get("game_date", "")),
            "matchup": (
                f"{canonical.get('team_a_key', '')} vs "
                f"{canonical.get('team_b_key', '')}"
            ),
            "field_name": "site_metadata",
            "source_value": source.get("curated_site_type", ""),
            "canonical_value": canonical_json(expected),
            "canonical_site_expected": expected,
            "relevant_evidence": (
                f"Authorized frozen source {source_id}; reciprocal assertions "
                f"{', '.join(reciprocal) or '[none]'}; original source "
                f"H/A/N={source.get('curated_site_type', '')}; "
                f"preserved research notes: {source.get('notes', '')}"
            ),
            "recommended_action": "REVIEW_REQUIRED",
            "allowed_actions": ["APPLY_CANONICAL_PATCH"],
            "decision": "PENDING",
            "resolution_basis": "",
            "canonical_patch_json": "{}",
            "source_patch_json": "{}",
            "notes": (
                "Frozen published site correction only. Gate 1 must explicitly "
                "set all five canonical site fields; do not change source H/A/N."
            ),
        })
    return decisions


def _canonical_site_patch_review_decisions(
    *,
    school_key: str,
    history_start_season: str,
    history_scope_intervals: str = "",
    canonical_rows: list[dict[str, str]],
    assertions_by_game: dict[str, list[dict[str, str]]],
    planned_target_canonical_ids: set[str],
    school_venue_rows: list[dict[str, str]],
    venues_by_id: dict[str, dict[str, str]],
    venues_by_key: dict[str, dict[str, str]],
    candidate_identity_source_ids_by_canonical: dict[str, set[str]] | None = None,
) -> list[dict[str, Any]]:
    """Surface reciprocal-only HOME gaps, including potential rejected identity matches.

    A merely possible canonical identity does not establish a target assertion.
    Such a candidate receives a conditional site review, which the approved
    identity choice will make inapplicable if that same canonical game is matched.
    """

    relationships = _home_relationships(school_venue_rows)
    decisions: list[dict[str, Any]] = []

    for game in canonical_rows:
        game_id = chronology_clean(game.get("canonical_game_id"))
        season = chronology_clean(game.get("season_label"))
        if (
            not game_id
            or not season_is_in_scope(
                season,
                history_start_season,
                history_scope_intervals,
            )
            or school_key
            not in {
                chronology_clean(game.get("team_a_key")),
                chronology_clean(game.get("team_b_key")),
            }
            or _canonical_home_program(game) != school_key
            or game_id in planned_target_canonical_ids
        ):
            continue

        game_assertions = assertions_by_game.get(game_id, [])
        if any(
            chronology_clean(row.get("source_program_key")) == school_key
            for row in game_assertions
        ):
            continue
        reciprocal_assertions = [
            row
            for row in game_assertions
            if chronology_clean(row.get("source_program_key"))
            and chronology_clean(row.get("source_program_key")) != school_key
        ]
        if not reciprocal_assertions:
            continue

        venue_complete = bool(
            chronology_clean(game.get("venue_id"))
            and chronology_clean(game.get("venue_key"))
        )
        location_complete = bool(
            chronology_clean(game.get("site_city"))
            and chronology_clean(game.get("site_state"))
        )
        if (venue_complete and location_complete) or valid_home_exception_shape(game):
            continue

        if _deterministic_reciprocal_home_backfill_available(
            game,
            relationships,
            venues_by_id,
            venues_by_key,
        ):
            continue

        identity_candidate_sources = sorted(
            (candidate_identity_source_ids_by_canonical or {}).get(game_id, set())
        )
        candidates = _home_relationship_candidates(game, relationships)
        candidate_names = sorted(
            {
                chronology_clean(rel.get("canonical_name"))
                or chronology_clean(rel.get("venue_key"))
                or chronology_clean(rel.get("venue_id"))
                for rel in candidates
                if (
                    chronology_clean(rel.get("canonical_name"))
                    or chronology_clean(rel.get("venue_key"))
                    or chronology_clean(rel.get("venue_id"))
                )
            }
        )
        reciprocal_programs = sorted(
            {
                chronology_clean(row.get("source_program_key"))
                for row in reciprocal_assertions
                if chronology_clean(row.get("source_program_key"))
            }
        )
        current_site = {
            "site_type": chronology_clean(game.get("site_type")),
            "venue_id": chronology_clean(game.get("venue_id")),
            "venue_key": chronology_clean(game.get("venue_key")),
            "site_city": chronology_clean(game.get("site_city")),
            "site_state": chronology_clean(game.get("site_state")),
        }
        chronology_detail = (
            ", ".join(candidate_names)
            if candidate_names
            else "no uniquely covering HOME venue relationship"
        )
        decisions.append(
            {
                "decision_id": _decision_id("CANONICAL-SITE-PATCH", game_id),
                "category": "canonical_site_patch",
                **({"conditional_identity_source_game_ids": identity_candidate_sources}
                   if identity_candidate_sources else {}),
                "source_game_id": "",
                "canonical_game_id": game_id,
                "season_label": season,
                **_date_fields("", game.get("game_date", "")),
                "matchup": (
                    f"{game.get('team_a_key', '')} vs {game.get('team_b_key', '')}"
                ),
                "field_name": "site_metadata",
                "source_value": "[no target source row]",
                "canonical_value": canonical_json(current_site),
                "relevant_evidence": (
                    "Canonical target-HOME game is preserved only by reciprocal "
                    f"assertion(s) from {', '.join(reciprocal_programs)}; documented "
                    f"target HOME chronology yields {len(candidates)} candidate "
                    f"physical venue(s): {chronology_detail}. An explicit owner-reviewed "
                    "site patch is required rather than a chronology guess."
                    + (
                        " This review applies only if no pending target identity "
                        "is approved as a match to this canonical game."
                        if identity_candidate_sources else ""
                    )
                ),
                "recommended_action": "REVIEW_REQUIRED",
                "allowed_actions": sorted(CANONICAL_SITE_PATCH_ACTIONS),
                "decision": "PENDING",
                "resolution_basis": "",
                "canonical_patch_json": "{}",
                "source_patch_json": "{}",
                "notes": (
                    "Reciprocal-only canonical target HOME site gap; no target assertion "
                    "will be fabricated."
                ),
            }
        )

    return decisions



MULTI_GAME_IDENTITY_CORRECTION_KIND = "MULTI_GAME_IDENTITY_ONLY"


def _single_game_correction_transaction_kind(
    correction_source_ids: set[str],
    identity_decisions: list[dict[str, Any]],
    site_decisions: list[dict[str, Any]],
) -> str:
    """Classify the supported bounded one-game correction topologies."""
    if (
        len(correction_source_ids) != 1
        or len(identity_decisions) != 1
        or len(site_decisions) > 1
    ):
        raise WorkflowError(
            "single-game correction requires exactly one frozen source identity "
            "and zero or one canonical site review"
        )
    return (
        "SINGLE_GAME_IDENTITY_SITE"
        if site_decisions
        else "SINGLE_GAME_IDENTITY"
    )


def _correction_transaction_kind(
    correction_source_ids: set[str],
    identity_decisions: list[dict[str, Any]],
    site_decisions: list[dict[str, Any]],
) -> str:
    """Classify bounded published identity corrections without widening site authority."""
    if len(correction_source_ids) == 1:
        return _single_game_correction_transaction_kind(
            correction_source_ids, identity_decisions, site_decisions
        )

    if site_decisions:
        raise WorkflowError(
            "multi-game correction with canonical site review requires explicit tooling"
        )
    source_ids = [
        str(item.get("source_game_id", "")).strip()
        for item in identity_decisions
    ]
    game_ids = [
        str(item.get("canonical_game_id", "")).strip()
        for item in identity_decisions
    ]
    if (
        not correction_source_ids
        or len(identity_decisions) != len(correction_source_ids)
        or not all(source_ids)
        or not all(game_ids)
        or set(source_ids) != correction_source_ids
        or len(set(source_ids)) != len(source_ids)
        or len(set(game_ids)) != len(game_ids)
    ):
        raise WorkflowError(
            "multi-game identity-only correction requires exactly one identity review "
            "for each frozen correction source, unique canonical games, and zero site reviews"
        )
    return MULTI_GAME_IDENTITY_CORRECTION_KIND

def build_plan(
    repo: Path,
    school_key: str,
    *,
    historical_game_type_challenges: dict[str, Any] | None = None,
) -> dict[str, Any]:
    repo = repo.resolve()
    package = validate_package(repo, school_key)
    blockers = list(package["errors"])
    warnings = list(package["warnings"])
    if blockers:
        return {
            "schema_version": PLAN_SCHEMA_VERSION,
            "workflow_version": WORKFLOW_VERSION,
            "school_key": school_key,
            "created_at": dt.datetime.now(dt.timezone.utc).isoformat(),
            "input_fingerprint": input_fingerprint(repo, school_key),
            "package": package,
            "blockers": blockers,
            "warnings": warnings,
            "summary": {},
            "decisions": [],
        }

    package_only = _package_only_correction_context(repo, school_key)
    if package_only is not None:
        programs = read_csv(repo / "data/reference/programs.csv")
        program = next(
            row for row in programs if row["program_key"] == school_key
        )
        all_sources = read_csv(
            repo / "schools" / school_key / "source-games.csv"
        )
        return {
            "schema_version": PLAN_SCHEMA_VERSION,
            "workflow_version": WORKFLOW_VERSION,
            "school_key": school_key,
            "created_at": dt.datetime.now(dt.timezone.utc).isoformat(),
            "input_fingerprint": input_fingerprint(repo, school_key),
            "package": package,
            "blockers": [],
            "warnings": warnings,
            "summary": {
                "source_rows": len(all_sources),
                "in_scope_source_rows": 0,
                "top_level_source_rows": 0,
                "pre_cutoff_rows": 0,
                "existing_game_matches": 0,
                "new_canonical_games": 0,
                "identity_review_required": 0,
                "assertions_to_add": 0,
                "canonical_enrichment_games": 0,
                "canonical_enrichment_fields": 0,
                "discrepancies_to_add": 0,
                "conditional_discrepancies": 0,
                "canonical_site_patch_reviews": 0,
                "affected_public_programs": [],
                "already_public": program.get("public_page_enabled") == "Yes",
                "correction_transaction_kind": PACKAGE_ONLY_CORRECTION_KIND,
                "correction_package_members": package_only[
                    "correction_package_members"
                ],
                "correction_diff_sha256": package_only[
                    "correction_diff_sha256"
                ],
                "inherited_unrelated_reviews_excluded": "ALL",
            },
            "decisions": [],
            "identity_collision_groups": [],
            "identity_cardinality_constraints": [],
        }

    source_path = repo / "schools" / school_key / "source-games.csv"
    all_sources = read_csv(source_path)
    historical_challenge_by_source = validate_historical_game_type_challenges(
        historical_game_type_challenges,
        school_key,
    )
    programs = read_csv(repo / "data/reference/programs.csv")
    program = next(row for row in programs if row["program_key"] == school_key)
    planning_program = stage2_program_for_planning(repo, school_key, program)
    sources, pre_cutoff, top_level_sources = partition_stage2_source_rows(
        all_sources,
        planning_program,
    )
    top_level_source_ids = {
        row.get("source_game_id", "").strip()
        for row in top_level_sources
        if row.get("source_game_id", "").strip()
    }
    source_consistency_by_id = {
        item.get("source_game_id", ""): item
        for item in package.get("source_consistency_issues", [])
        if item.get("source_game_id", "")
    }
    canonical = read_csv(repo / "data/canonical/games.csv")
    _, assertions = read_game_assertions(repo)
    discrepancies = read_csv(repo / "data/reconciliation/discrepancies.csv")
    accomplishments = read_csv(repo / "data/reference/program-accomplishments.csv")
    accomplishment = next(
        (row for row in accomplishments if row.get("program_key") == school_key),
        None,
    )
    if accomplishment is None:
        blockers.append("Target has no program-accomplishments.csv row")

    canonical_by_id = {row["canonical_game_id"]: row for row in canonical}
    canonical_index: dict[tuple[str, str, str], list[dict[str, str]]] = defaultdict(list)
    for row in canonical:
        canonical_index[(row["team_a_key"], row["team_b_key"], row["season_label"])].append(row)
    canonical_exact_fingerprint_index = _canonical_exact_fingerprint_index(canonical)
    frozen_identity_bindings = load_frozen_identity_bindings(
        repo, school_key, all_sources, canonical, assertions)

    assertions_by_source: dict[tuple[str, str], list[dict[str, str]]] = defaultdict(list)
    assertions_by_game: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in assertions:
        assertions_by_source[(row.get("source_program_key", ""), row.get("source_game_id", ""))].append(row)
        assertions_by_game[row.get("canonical_game_id", "")].append(row)

    existing_pairs = set(assertions_by_source)
    venue_name_map = ingest_school.load_venue_name_map(
        repo / "schools" / school_key / "venues.csv"
    )
    venue_names = venue_names_for_city_contamination(
        read_csv(repo / "schools" / school_key / "venues.csv")
    )
    location_errors, location_warnings = source_location_preflight(
        sources,
        existing_pairs,
        venue_names,
    )
    blockers.extend(location_errors)
    warnings.extend(location_warnings)

    sync_errors, sync_warnings = _source_assertion_sync_issues(
        repo,
        school_key,
        sources,
        assertions_by_source,
    )
    blockers.extend(sync_errors)
    warnings.extend(sync_warnings)

    existing_discrepancy_keys = {
        (
            row.get("canonical_game_id", ""),
            row.get("field_name", ""),
            row.get("source_a_program_key", ""),
        )
        for row in discrepancies
    }

    decisions: list[dict[str, Any]] = []
    # A possible identity candidate is not yet a target source assertion.
    planned_target_canonical_ids: set[str] = set()
    candidate_identity_source_ids_by_canonical: dict[str, set[str]] = defaultdict(set)
    confident_matches_by_canonical: dict[str, list[dict[str, str]]] = defaultdict(list)
    sources_by_id = {
        row.get("source_game_id", "").strip(): row
        for row in sources
        if row.get("source_game_id", "").strip()
    }
    identity_counts = Counter()
    predicted_conflicts = 0
    conditional_conflicts = 0
    predicted_enrichment_fields = 0
    predicted_enrichment_games: set[str] = set()
    accomplishment_crosscheck_games: list[dict[str, str]] = []
    accomplishment_round_candidates: list[dict[str, Any]] = []
    generic_postseason_candidates: list[dict[str, Any]] = []
    historical_challenge_candidates: list[dict[str, Any]] = []
    historical_challenge_decisions: list[dict[str, Any]] = []
    historical_challenge_seen: set[str] = set()
    affected_public_programs: set[str] = set()
    public_keys = {
        row["program_key"]
        for row in programs
        if row.get("public_page_enabled") == "Yes"
    }
    program_display_by_key = {
        row.get("program_key", "").strip(): (
            row.get("display_name", "").strip()
            or row.get("program_name", "").strip()
        )
        for row in programs
        if row.get("program_key", "").strip()
    }
    global_venues_by_id, global_venues_by_key, _ = load_global_venue_reference(repo)
    venue_metadata = ingest_school.load_venue_metadata_map_with_name_periods(
        repo,
        repo / "schools" / school_key / "venues.csv",
        global_venues_by_id,
    )
    split_authority = frozen_venue_split_authority(repo, school_key)
    if split_authority:
        ingest_school.bind_frozen_venue_split_authority(
            venue_metadata,
            split_authority,
        )
    owner_final_date_directives = frozen_owner_final_date_directives(
        repo,
        school_key,
    )

    for source in sources:
        opponent = source.get("normalized_opponent_key", "").strip()
        if opponent in public_keys:
            affected_public_programs.add(opponent)
        season = source.get("season_label", "").strip()
        source_id = source.get("source_game_id", "").strip()
        source_is_top_level = source_id in top_level_source_ids
        team_a, team_b = ingest_school.ordered_pair(school_key, opponent)
        candidates = canonical_index.get((team_a, team_b, season), [])
        identity_candidates = list(candidates)
        adjacent_season_candidate: dict[str, str] | None = None
        cross_opponent_source_patch_by_action: dict[str, dict[str, str]] = {}
        pair = (school_key, source.get("source_game_id", ""))
        prior_ids = sorted(
            {
                row.get("canonical_game_id", "").strip()
                for row in assertions_by_source.get(pair, [])
                if row.get("canonical_game_id", "").strip()
            }
        )
        override = None
        if len(prior_ids) == 1:
            status, game_id, method = ingest_school.CONFIDENT, prior_ids[0], "EXISTING_SOURCE_ASSERTION"
        elif len(prior_ids) > 1:
            status, game_id, method = ingest_school.REVIEW, "", "SOURCE_ASSERTION_LINKS_MULTIPLE_CANONICAL_GAMES"
        elif source_id in frozen_identity_bindings:
            status, game_id, method = (ingest_school.CONFIDENT,
                frozen_identity_bindings[source_id], "OWNER_APPROVED_EXPANSION_IDENTITY_ONLY")
        else:
            override = ingest_school.resolve_identity_override(
                source,
                candidates,
                assertions_by_source,
                canonical_by_id,
            )
            status, game_id, method = override or ingest_school.identify_game(source, candidates)
            if override is None and status in {ingest_school.REVIEW, ingest_school.NEW_GAME}:
                adjacent_season_candidate = (
                    _unique_adjacent_season_score_identity_candidate(
                        source,
                        canonical_index,
                    )
                )
                if adjacent_season_candidate is not None:
                    identity_candidates.append(adjacent_season_candidate)
                    status = ingest_school.REVIEW
                    game_id = ""
                    method = (
                        method
                        + "+UNIQUE_ADJACENT_SEASON_EXACT_SCORE_CANDIDATE"
                    )

                cross_opponent_candidates = _cross_opponent_exact_identity_candidates(
                    source,
                    canonical_exact_fingerprint_index,
                )
                seen_candidate_ids = {
                    row.get("canonical_game_id", "").strip()
                    for row in identity_candidates
                }
                for candidate in cross_opponent_candidates:
                    candidate_id = candidate.get("canonical_game_id", "").strip()
                    if not candidate_id or candidate_id in seen_candidate_ids:
                        continue
                    if candidate.get("team_a_key", "").strip() == school_key:
                        candidate_opponent = candidate.get("team_b_key", "").strip()
                    elif candidate.get("team_b_key", "").strip() == school_key:
                        candidate_opponent = candidate.get("team_a_key", "").strip()
                    else:
                        continue
                    candidate_name = program_display_by_key.get(candidate_opponent, "")
                    if not candidate_name:
                        blockers.append(
                            f"{source.get('source_game_id','')}: exact cross-opponent "
                            f"candidate {candidate_id} uses unregistered opponent "
                            f"{candidate_opponent!r}"
                        )
                        continue
                    identity_candidates.append(candidate)
                    seen_candidate_ids.add(candidate_id)
                    cross_opponent_source_patch_by_action[
                        f"MATCH_CANONICAL:{candidate_id}"
                    ] = {
                        "normalized_opponent_key": candidate_opponent,
                        "normalized_opponent_name": candidate_name,
                    }

                if cross_opponent_source_patch_by_action:
                    status = ingest_school.REVIEW
                    game_id = ""
                    method = method + "+EXACT_DATE_SCORE_CROSS_OPPONENT_CANDIDATE"
        identity_counts[status] += 1
        if status == ingest_school.CONFIDENT and game_id:
            planned_target_canonical_ids.add(game_id)
            confident_matches_by_canonical[game_id].append(
                {
                    "source_game_id": source.get("source_game_id", "").strip(),
                    "method": method,
                }
            )
        elif status == ingest_school.REVIEW:
            source_id = source.get("source_game_id", "").strip()
            for candidate in identity_candidates:
                candidate_id = candidate.get("canonical_game_id", "").strip()
                if candidate_id and source_id:
                    candidate_identity_source_ids_by_canonical[candidate_id].add(source_id)

        new_game_date_decision = _new_game_date_patch_decision(
            school_key,
            source,
            status,
            owner_final_date_directives.get(
                source.get("source_game_id", "").strip()
            ),
        )
        if new_game_date_decision is not None:
            decisions.append(new_game_date_decision)

        consistency_issue = source_consistency_by_id.get(
            source.get("source_game_id", "").strip()
        )
        if consistency_issue is not None:
            if status == ingest_school.CONFIDENT and game_id in canonical_by_id:
                canonical_row = canonical_by_id[game_id]
                canonical_context = (
                    f"score={_canonical_value(canonical_row, 'score')}; "
                    f"winner={canonical_row.get('result_winner_team_key', '') or '[TIE]'}"
                )
                canonical_date = canonical_row.get("game_date", "")
            elif status == ingest_school.NEW_GAME:
                canonical_context = "[new canonical game]"
                canonical_date = ""
            else:
                canonical_context = "[identity pending]"
                canonical_date = ""
            decisions.append(
                {
                    "decision_id": _decision_id(
                        "SOURCE-CONSISTENCY",
                        source.get("source_game_id", ""),
                    ),
                    "category": "source_consistency",
                    "source_game_id": source.get("source_game_id", ""),
                    "canonical_game_id": game_id if status == ingest_school.CONFIDENT else "",
                    "season_label": season,
                    **_date_fields(source.get("game_date", ""), canonical_date),
                    "matchup": f"{school_key} vs {opponent}",
                    "field_name": "score_result_consistency",
                    "source_value": (
                        f"score={consistency_issue['team_score']}-"
                        f"{consistency_issue['opponent_score']}; "
                        f"played_result={consistency_issue['played_result']}"
                    ),
                    "canonical_value": canonical_context,
                    "relevant_evidence": (
                        "Frozen structured score implies "
                        f"{consistency_issue['score_implied_result']} while "
                        "frozen played_result is "
                        f"{consistency_issue['played_result']}. "
                        "Gate 1 must choose an explicit source-only structured correction; "
                        "raw_text remains immutable."
                    ),
                    "recommended_action": "REVIEW_REQUIRED",
                    "allowed_actions": sorted(SOURCE_CONSISTENCY_ACTIONS),
                    "decision": "PENDING",
                    "resolution_basis": "",
                    "canonical_patch_json": "{}",
                    "source_patch_json": "{}",
                    "source_consistency_expected": {
                        "team_score": consistency_issue["team_score"],
                        "opponent_score": consistency_issue["opponent_score"],
                        "played_result": consistency_issue["played_result"],
                    },
                    "planned_identity_status": status,
                    "identity_method": method,
                    "notes": (
                        "Owner-approved source consistency repair may patch only "
                        "team_score, opponent_score, and/or played_result; raw_text "
                        "must remain preserved."
                    ),
                }
            )

        challenge = historical_challenge_by_source.get(source_id)
        if challenge is not None:
            historical_challenge_seen.add(source_id)
            if status != ingest_school.NEW_GAME:
                raise WorkflowError(
                    f"{source_id}: historical game-type challenge requires "
                    f"NEW_GAME identity, found {status}"
                )
            projected = ingest_school.build_new_canonical(
                source,
                "CBBG-CHALLENGE",
                venue_name_map,
                venue_metadata,
            )
            expected_canonical_identity = {
                field: str(projected.get(field, ""))
                for field in HISTORICAL_CHALLENGE_CANONICAL_IDENTITY_FIELDS
            }
            candidate = {
                "source": source,
                "planned_identity_status": status,
                "identity_method": method,
                "historical_challenge_type": challenge.get(
                    "challenge_type", HISTORICAL_CHALLENGE_LEGACY_TYPE
                ),
            }
            challenge_decision = build_historical_game_type_challenge_review(
                school_key,
                candidate,
                challenge,
                expected_canonical_identity,
            )
            historical_challenge_decisions.append(challenge_decision)
            if challenge_decision.get("literal_nit_challenge"):
                # Explicit, hash-bound NIT review is independent of NCAA totals.
                decisions.append(challenge_decision)
            elif source_is_top_level:
                historical_challenge_candidates.append(candidate)
            else:
                decisions.append(challenge_decision)

        if source_is_top_level:
            accomplishment_candidate = _accomplishment_crosscheck_game(
                source,
                status,
                game_id,
                canonical_by_id,
                venue_name_map,
                venue_metadata,
                (
                    "PREFLIGHT-ACCOMPLISHMENT-"
                    + (source.get("source_game_id", "").strip() or "UNKNOWN")
                ),
            )
            accomplishment_crosscheck_games.append(accomplishment_candidate)
            if (source.get("curated_game_type", "").strip() == "POSTSEASON"
                    and not (challenge or {}).get("challenge_type") == HISTORICAL_CHALLENGE_LITERAL_NIT_TYPE):
                generic_postseason_candidates.append({
                    "source": source,
                    "canonical_game_id": game_id if status == ingest_school.CONFIDENT else "",
                    "canonical_game_date": (
                        canonical_by_id.get(game_id, {}).get("game_date", "")
                        if status == ingest_school.CONFIDENT else ""
                    ),
                    "canonical_game_type": (
                        canonical_by_id.get(game_id, {}).get("game_type", "")
                        if status == ingest_school.CONFIDENT else ""
                    ),
                })
            if (
                status != ingest_school.REVIEW
                and source.get("curated_game_type", "").strip() == "NCAA_TOURNAMENT"
                and ncaa_game_counts_as_appearance(accomplishment_candidate)
                and not accomplishment_candidate.get("postseason_round", "").strip()
            ):
                canonical_match = canonical_by_id.get(game_id, {})
                source_date = source.get("game_date", "").strip()
                calendar_year = (
                    int(source_date[:4])
                    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", source_date)
                    else int(source.get("season_label", "0000-0000").split("-")[1])
                    if re.fullmatch(r"\d{4}-\d{4}", source.get("season_label", ""))
                    else None
                )
                accomplishment_round_candidates.append(
                    {
                        "source": source,
                        "canonical_game_id": game_id if status == ingest_school.CONFIDENT else "",
                        "canonical_game_date": canonical_match.get("game_date", ""),
                        "calendar_year": calendar_year,
                    }
                )

        for problem in _planned_venue_geography_errors(
            source,
            status,
            game_id,
            canonical_by_id,
            venue_metadata,
        ):
            blockers.append(
                f"{source.get('source_game_id', '')}: venue/geography before owner review: "
                + problem
            )

        ncaa_problems = _planned_ncaa_safety_errors(
            source,
            status,
            game_id,
            canonical_by_id,
            venue_name_map,
            venue_metadata,
            global_venues_by_id,
        )
        if ncaa_problems:
            site_patch_decision = _new_game_site_patch_decision(
                school_key,
                source,
                status,
                venue_name_map,
                venue_metadata,
                global_venues_by_id,
            )
            if site_patch_decision is not None:
                decisions.append(site_patch_decision)
            else:
                for problem in ncaa_problems:
                    blockers.append(
                        f"{source.get('source_game_id', '')}: "
                        "NCAA safety before owner review: " + problem
                    )

        if status == ingest_school.REVIEW:
            if method == "SOURCE_ASSERTION_LINKS_MULTIPLE_CANONICAL_GAMES":
                blockers.append(
                    f"{source.get('source_game_id','')}: one source row is already linked "
                    "to multiple canonical games; repair evidence identity before approval"
                )
                continue
            candidate_ids, candidate_dates, evidence = _identity_candidates(
                identity_candidates,
                assertions_by_game,
            )
            allowed = [
                f"MATCH_CANONICAL:{row['canonical_game_id']}"
                for row in identity_candidates
            ]
            allowed.append("FORCE_NEW")
            cross_season_source_patch_by_action: dict[str, dict[str, str]] = {}
            if adjacent_season_candidate is not None:
                adjacent_id = adjacent_season_candidate["canonical_game_id"]
                cross_season_source_patch_by_action[
                    f"MATCH_CANONICAL:{adjacent_id}"
                ] = {
                    "season_label": adjacent_season_candidate["season_label"].strip(),
                    "game_date": adjacent_season_candidate["game_date"].strip(),
                }
            decisions.append(
                {
                    "decision_id": _decision_id("IDENTITY", source.get("source_game_id", "")),
                    "category": "identity",
                    "source_game_id": source.get("source_game_id", ""),
                    "season_label": season,
                    **_date_fields(source.get("game_date", ""), candidate_dates),
                    "matchup": f"{school_key} vs {opponent}",
                    "field_name": "game_identity",
                    "source_value": (
                        f"date={source.get('game_date') or '[unknown]'}; "
                        f"score={source.get('team_score','')}-{source.get('opponent_score','')}"
                    ),
                    "canonical_value": candidate_ids,
                    "relevant_evidence": evidence or method,
                    "recommended_action": "REVIEW_REQUIRED",
                    "allowed_actions": allowed,
                    "decision": "PENDING",
                    "resolution_basis": "",
                    "canonical_patch_json": "{}",
                    "source_patch_json": "{}",
                    "source_identity_expected": {
                        "season_label": season,
                        "game_date": source.get("game_date", "").strip(),
                        "normalized_opponent_key": source.get(
                            "normalized_opponent_key", ""
                        ).strip(),
                        "normalized_opponent_name": source.get(
                            "normalized_opponent_name", ""
                        ).strip(),
                    },
                    "cross_season_source_patch_by_action": (
                        cross_season_source_patch_by_action
                    ),
                    "cross_opponent_source_patch_by_action": (
                        cross_opponent_source_patch_by_action
                    ),
                    "notes": method,
                }
            )
            for candidate in identity_candidates:
                candidate_id = candidate["canonical_game_id"]
                for participant in (candidate["team_a_key"], candidate["team_b_key"]):
                    if participant != school_key and participant in public_keys:
                        affected_public_programs.add(participant)
                projected_source = source
                candidate_action = f"MATCH_CANONICAL:{candidate_id}"
                projected_patch: dict[str, str] = {}
                projected_patch.update(
                    cross_season_source_patch_by_action.get(
                        candidate_action,
                        {},
                    )
                )
                projected_patch.update(
                    cross_opponent_source_patch_by_action.get(
                        candidate_action,
                        {},
                    )
                )
                if projected_patch:
                    projected_source = dict(source)
                    projected_source.update(projected_patch)
                candidate_discrepancies = _conditional_identity_discrepancies(
                    school_key=school_key,
                    season=season,
                    source=projected_source,
                    candidate=candidate,
                    assertions_by_game=assertions_by_game,
                    existing_discrepancy_keys=existing_discrepancy_keys,
                )
                decisions.extend(candidate_discrepancies)
                conditional_conflicts += len(candidate_discrepancies)
            continue

        if status == ingest_school.NEW_GAME:
            continue

        canonical_row = canonical_by_id[game_id]
        for participant in (canonical_row["team_a_key"], canonical_row["team_b_key"]):
            if participant != school_key and participant in public_keys:
                affected_public_programs.add(participant)

        enrichments = ingest_school.canonical_enrichment_candidates(
            source,
            canonical_row,
            venue_metadata,
        )
        if enrichments:
            predicted_enrichment_games.add(game_id)
            predicted_enrichment_fields += len(enrichments)

        for field_name, source_value, canonical_value in ingest_school.discrepancy_candidates(
            source,
            canonical_row,
        ):
            key = (game_id, field_name, school_key)
            if key in existing_discrepancy_keys:
                continue
            predicted_conflicts += 1
            competing = []
            agreement_count = 0
            for assertion in assertions_by_game.get(game_id, []):
                if assertion.get("source_program_key") == school_key:
                    continue
                value = _assertion_value(assertion, canonical_row, field_name)
                assertion_date = assertion.get("game_date", "") or "[unknown]"
                competing.append(
                    f"{assertion.get('source_program_key','?')} "
                    f"{assertion_date}: {value or '[blank]'}"
                )
                if value == canonical_value:
                    agreement_count += 1
            recommended = "KEEP_CANONICAL" if agreement_count else "LEAVE_UNRESOLVED"
            decisions.append(
                {
                    "decision_id": _decision_id(
                        "DISCREPANCY",
                        source.get("source_game_id", ""),
                        field_name,
                    ),
                    "category": "discrepancy",
                    "source_game_id": source.get("source_game_id", ""),
                    "canonical_game_id": game_id,
                    "season_label": season,
                    **_date_fields(
                        source.get("game_date", ""),
                        canonical_row.get("game_date", ""),
                    ),
                    "matchup": f"{canonical_row['team_a_key']} vs {canonical_row['team_b_key']}",
                    "field_name": field_name,
                    "source_value": source_value,
                    "canonical_value": canonical_value,
                    "relevant_evidence": "; ".join(competing) or "No reciprocal assertion is yet available.",
                    "recommended_action": recommended,
                    "allowed_actions": sorted(DISCREPANCY_ACTIONS),
                    "decision": "PENDING",
                    "resolution_basis": "",
                    "canonical_patch_json": "{}",
                    "source_patch_json": "{}",
                    "notes": "Material source/canonical conflict; raw source evidence will remain preserved.",
                }
            )

    (
        identity_collision_groups,
        identity_collision_blockers,
        converted_collision_discrepancies,
        additional_collision_discrepancies,
    ) = _represent_confident_identity_collisions(
        school_key=school_key,
        decisions=decisions,
        sources_by_id=sources_by_id,
        confident_matches_by_canonical=confident_matches_by_canonical,
        canonical_by_id=canonical_by_id,
        assertions_by_game=assertions_by_game,
        planned_target_canonical_ids=planned_target_canonical_ids,
        candidate_identity_source_ids_by_canonical=(
            candidate_identity_source_ids_by_canonical
        ),
        canonical_index=canonical_index,
        existing_discrepancy_keys=existing_discrepancy_keys,
    )
    if identity_collision_blockers:
        blockers.extend(
            "Confident canonical identity collision requires separate durable-authority "
            "reconciliation: " + json.dumps(blocker, sort_keys=True)
            for blocker in identity_collision_blockers
        )
    converted_collision_source_count = sum(
        len(group.get("source_game_ids", []))
        for group in identity_collision_groups
    )
    if converted_collision_source_count:
        identity_counts[ingest_school.CONFIDENT] -= converted_collision_source_count
        identity_counts[ingest_school.REVIEW] += converted_collision_source_count
        predicted_conflicts -= converted_collision_discrepancies
        conditional_conflicts += (
            converted_collision_discrepancies + additional_collision_discrepancies
        )

    identity_cardinality_constraints = _identity_cardinality_constraints(
        confident_matches_by_canonical=confident_matches_by_canonical,
        candidate_identity_source_ids_by_canonical=(
            candidate_identity_source_ids_by_canonical
        ),
        collision_groups=identity_collision_groups,
    )

    decisions.extend(_literal_overtime_review_decisions(
        school_key, sources, decisions, confident_matches_by_canonical,
        canonical_by_id, assertions_by_game,
    ))

    correction_identity_decisions, post_identity_canonical = (
        _post_publication_identity_review_decisions(
            repo, school_key, sources, canonical_by_id,
            assertions_by_source, assertions_by_game,
        )
    )
    decisions.extend(correction_identity_decisions)
    for item in correction_identity_decisions:
        prior = item["old_opponent_key"]
        if prior in public_keys:
            affected_public_programs.add(prior)

    correction_site_decisions = _post_publication_site_review_decisions(
        repo, school_key, sources, post_identity_canonical,
        assertions_by_source, assertions_by_game,
    )
    decisions.extend(correction_site_decisions)
    for item in correction_site_decisions:
        game = canonical_by_id[item["canonical_game_id"]]
        for participant in (game.get("team_a_key", ""), game.get("team_b_key", "")):
            if participant != school_key and participant in public_keys:
                affected_public_programs.add(participant)

    missing_challenge_sources = sorted(
        set(historical_challenge_by_source) - historical_challenge_seen
    )
    if missing_challenge_sources:
        raise WorkflowError(
            "historical game-type challenge source rows are missing or out of scope: "
            + ", ".join(missing_challenge_sources)
        )

    canonical_site_patch_decisions = _canonical_site_patch_review_decisions(
        school_key=school_key,
        history_start_season=program.get("history_start_season", "").strip(),
        history_scope_intervals=program.get("history_scope_intervals", "").strip(),
        canonical_rows=canonical,
        assertions_by_game=assertions_by_game,
        planned_target_canonical_ids=planned_target_canonical_ids,
        candidate_identity_source_ids_by_canonical=candidate_identity_source_ids_by_canonical,
        school_venue_rows=read_csv(repo / "schools" / school_key / "venues.csv"),
        venues_by_id=global_venues_by_id,
        venues_by_key=global_venues_by_key,
    )
    decisions.extend(canonical_site_patch_decisions)
    for item in canonical_site_patch_decisions:
        game = canonical_by_id.get(item.get("canonical_game_id", ""), {})
        for participant in (game.get("team_a_key", ""), game.get("team_b_key", "")):
            if participant != school_key and participant in public_keys:
                affected_public_programs.add(participant)

    if accomplishment is not None:
        # Cross-check the target package as the primary history source while
        # preserving richer non-conflicting NCAA round metadata from confident
        # reciprocal canonical matches. If the remaining aggregate mismatch can
        # only become deeper through still-blank projected NCAA rounds, expose
        # those historical round facts at Gate 1 rather than blocking before the
        # owner can review them.
        projected_accomplishment_games = (
            _project_accomplishment_games_with_existing_seasons(
                program,
                accomplishment_crosscheck_games,
                canonical,
            )
        )
        derived, accomplishment_conflicts = _accomplishment_conflicts(
            program,
            accomplishment,
            projected_accomplishment_games,
        )
        round_review_decisions: list[dict[str, Any]] = []
        classification_review_decisions: list[dict[str, Any]] = []
        if accomplishment_conflicts and _accomplishment_round_conflict_is_reviewable(
            accomplishment,
            derived,
            accomplishment_round_candidates,
        ):
            round_review_decisions = _ncaa_round_patch_decisions(
                school_key,
                accomplishment_round_candidates,
            )
            decisions.extend(round_review_decisions)
        else:
            legacy_historical_candidates = [
                candidate
                for candidate in historical_challenge_candidates
                if candidate.get("historical_challenge_type")
                != HISTORICAL_CHALLENGE_NONAPPEARANCE_TYPE
            ]
            qualifier_historical_candidates = [
                candidate
                for candidate in historical_challenge_candidates
                if candidate.get("historical_challenge_type")
                == HISTORICAL_CHALLENGE_NONAPPEARANCE_TYPE
            ]
            appearance_game_counts_by_season = Counter(
                str(game.get("season_label", "")).strip()
                for game in projected_accomplishment_games
                if ncaa_game_counts_as_appearance(game)
                and str(game.get("season_label", "")).strip()
            )
            legacy_reviewable = bool(
                accomplishment_conflicts
                and postseason_mismatch_is_reviewable(
                    accomplishment,
                    derived,
                    generic_postseason_candidates + legacy_historical_candidates,
                )
            )
            qualifier_reviewable = bool(
                accomplishment_conflicts
                and nonappearance_qualifier_mismatch_is_reviewable(
                    accomplishment,
                    derived,
                    qualifier_historical_candidates,
                    dict(appearance_game_counts_by_season),
                )
            )

            if legacy_reviewable:
                existing_ncaa_seasons = set(appearance_game_counts_by_season)
                challenge_seasons = {
                    str(candidate["source"].get("season_label", "")).strip()
                    for candidate in legacy_historical_candidates
                }
                appearance_deficit = (
                    int(accomplishment.get("ncaa_tournament_appearances", 0) or 0)
                    - int(derived.get("ncaa_tournament_appearances", 0) or 0)
                )
                if challenge_seasons & existing_ncaa_seasons:
                    raise WorkflowError(
                        "historical game-type challenge duplicates an already counted "
                        "NCAA appearance season"
                    )
                if len(challenge_seasons) > max(appearance_deficit, 0):
                    raise WorkflowError(
                        "historical game-type challenge exceeds the NCAA appearance deficit"
                    )
                classification_review_decisions = build_postseason_classification_reviews(
                    school_key, generic_postseason_candidates,
                )
                classification_review_decisions.extend(
                    decision
                    for decision in historical_challenge_decisions
                    if not decision.get(
                        "historical_ncaa_nonappearance_qualifier_challenge"
                    ) and not decision.get("literal_nit_challenge")
                )
                decisions.extend(classification_review_decisions)
            elif qualifier_reviewable:
                if legacy_historical_candidates:
                    raise WorkflowError(
                        "NCAA non-appearance qualifier challenge cannot be mixed with "
                        "an appearance-addition historical challenge in one mismatch"
                    )
                # Generic POSTSEASON rows elsewhere in the package are not themselves
                # a conflict here. They are not counted as NCAA appearances and cannot
                # explain an appearance surplus, so leave them untouched while this
                # exact qualifier challenge is presented at Gate 1.
                qualifier_seasons = {
                    str(candidate["source"].get("season_label", "")).strip()
                    for candidate in qualifier_historical_candidates
                }
                appearance_surplus = (
                    int(derived.get("ncaa_tournament_appearances", 0) or 0)
                    - int(accomplishment.get("ncaa_tournament_appearances", 0) or 0)
                )
                if any(
                    appearance_game_counts_by_season.get(season, 0) != 1
                    for season in qualifier_seasons
                ):
                    raise WorkflowError(
                        "NCAA non-appearance qualifier challenge requires a season "
                        "with exactly one currently appearance-counting NCAA game"
                    )
                if len(qualifier_seasons) > max(appearance_surplus, 0):
                    raise WorkflowError(
                        "NCAA non-appearance qualifier challenge exceeds the NCAA "
                        "appearance surplus"
                    )
                classification_review_decisions = [
                    decision
                    for decision in historical_challenge_decisions
                    if decision.get(
                        "historical_ncaa_nonappearance_qualifier_challenge"
                    )
                ]
                decisions.extend(classification_review_decisions)
            elif accomplishment_conflicts:
                # A surviving NCAA aggregate mismatch may be an intentional
                # administrative distinction (for example, vacated participation)
                # rather than a defect in the preserved on-court canonical games.
                # Do not infer that distinction here. Expose it as an explicit
                # Gate 1 accomplishment decision unless it was already owner-sealed
                # and remains a live mismatch.
                pass

        explained_admin_difference = (
            bool(accomplishment_conflicts)
            and accomplishment.get("verification_status", "").strip() == "VERIFIED"
            and accomplishment.get("canonical_crosscheck_status", "").strip()
            == "EXPLAINED_ADMIN_DIFFERENCE"
            and bool(accomplishment.get("verification_basis", "").strip())
        )
        if (
            not accomplishment_conflicts
            and accomplishment.get("canonical_crosscheck_status", "").strip()
            == "EXPLAINED_ADMIN_DIFFERENCE"
        ):
            blockers.append(
                "Accomplishment reference has stale EXPLAINED_ADMIN_DIFFERENCE "
                "but the current canonical cross-check no longer differs"
            )

        if (
            not blockers
            and not explained_admin_difference
            and (
                bool(accomplishment_conflicts)
                or accomplishment.get("verification_status") != "VERIFIED"
                or accomplishment.get("canonical_crosscheck_status") != "MATCH"
            )
        ):
            accomplishment_allowed_actions = set(ACCOMPLISHMENT_ACTIONS)
            if not accomplishment_conflicts:
                accomplishment_allowed_actions -= ACCOMPLISHMENT_ADMIN_DIFFERENCE_ACTIONS
            decisions.append(
                {
                    "decision_id": _decision_id("ACCOMPLISHMENTS", school_key),
                    "category": "accomplishments",
                    "source_game_id": "",
                    "season_label": "",
                    **_date_fields("", ""),
                    "matchup": school_key,
                    "field_name": "program_accomplishments",
                    "source_value": canonical_json(
                        {
                            key: accomplishment.get(key, "")
                            for key in (
                                "conference_regular_season_championships",
                                "conference_tournament_championships",
                                "ncaa_tournament_appearances",
                                "final_four_appearances",
                                "national_championships",
                                "best_finish_key",
                                "best_finish_year",
                            )
                        }
                    ),
                    "canonical_value": canonical_json(
                        {
                            "ncaa_tournament_appearances": derived["ncaa_tournament_appearances"],
                            "final_four_appearances": derived["final_four_appearances"],
                            "national_championships": derived["national_championships"],
                            "best_finish_key": derived["best_finish_key"],
                            "best_finish_year": derived["best_finish_year"],
                        }
                    ),
                    "relevant_evidence": (
                        "Projected NCAA aggregate remains incomplete pending the "
                        "owner-reviewed NCAA round decisions in this same Gate 1 packet; "
                        "the disposable recommendation-map rehearsal must prove that the "
                        "final canonical aggregate matches before verification."
                        if round_review_decisions
                        else (
                            "Projected NCAA totals depend on explicit owner-reviewed "
                            "classification and round decisions for generic postseason "
                            "source games; the normal sealed disposable rehearsal must "
                            "establish exact canonical accomplishment equality before "
                            "publication or VERIFIED status."
                            if classification_review_decisions
                            else (
                                "Reference accomplishment values differ from the preserved "
                                "on-court canonical derivation. Gate 1 must either correct "
                                "the accomplishment values to an exact canonical MATCH or "
                                "explicitly authorize EXPLAINED_ADMIN_DIFFERENCE with an "
                                "authoritative administrative basis. Canonical game history "
                                "is unchanged unless a separate historical game decision "
                                "independently authorizes it."
                                if accomplishment_conflicts
                                else "Canonical NCAA fields match; conference titles still "
                                "require authoritative source verification."
                            )
                        )
                    ),
                    "recommended_action": (
                        "KEEP_UNDER_REVIEW"
                        if accomplishment_conflicts
                        else "VERIFY_REFERENCE_VALUES"
                    ),
                    "allowed_actions": sorted(accomplishment_allowed_actions),
                    "accomplishment_conflicts": list(accomplishment_conflicts),
                    "decision": "PENDING",
                    "resolution_basis": "",
                    "canonical_patch_json": "{}",
                    "source_patch_json": "{}",
                    "notes": "Approval basis must cite the authoritative accomplishment source.",
                }
            )

    if historical_challenge_decisions:
        emitted_challenge_ids = {
            str(item.get("decision_id", ""))
            for item in decisions
            if item.get("historical_game_type_challenge")
            or item.get("historical_ncaa_nonappearance_qualifier_challenge")
        }
        expected_challenge_ids = {
            str(item.get("decision_id", ""))
            for item in historical_challenge_decisions
        }
        if emitted_challenge_ids != expected_challenge_ids:
            raise WorkflowError(
                "historical game-type challenge was not exposed in the Gate 1 "
                "decision universe"
            )

    if program.get("public_page_enabled") != "Yes":
        decisions.append(
            {
                "decision_id": _decision_id("PUBLICATION", school_key),
                "category": "publication",
                "source_game_id": "",
                "season_label": "",
                **_date_fields("", ""),
                "matchup": school_key,
                "field_name": "public_page_enabled",
                "source_value": program.get("public_page_enabled", ""),
                "canonical_value": "Yes",
                "relevant_evidence": (
                    f"{len(sources):,} publication-eligible source rows; "
                    f"{len(top_level_sources):,} top-level source rows; "
                    + (
                        f"{len(pre_cutoff):,} researched rows remain outside authorized "
                        "publication coverage; "
                        if pre_cutoff
                        else ""
                    )
                    + f"{identity_counts[ingest_school.REVIEW]:,} identity reviews; "
                    f"{predicted_conflicts:,} definite and "
                    f"{conditional_conflicts:,} conditional discrepancies."
                ),
                "recommended_action": "ENABLE_PUBLIC_PAGE",
                "allowed_actions": sorted(PUBLICATION_ACTIONS),
                "decision": "PENDING",
                "resolution_basis": "",
                "canonical_patch_json": "{}",
                "source_patch_json": "{}",
                "notes": "Publication occurs only after every approved decision and automated gate passes.",
            }
        )

    pre_cutoff_seasons = sorted(
        {
            row.get("season_label", "").strip()
            for row in pre_cutoff
            if row.get("season_label", "").strip()
        }
    )
    summary = {
        "source_rows": len(all_sources),
        "in_scope_source_rows": len(sources),
        "top_level_source_rows": len(top_level_sources),
        "pre_cutoff_rows": len(pre_cutoff),
        "history_start_season": program.get("history_start_season", "").strip(),
        "history_scope_intervals": program.get("history_scope_intervals", "").strip(),
        "pre_cutoff_first_season": pre_cutoff_seasons[0] if pre_cutoff_seasons else "",
        "pre_cutoff_last_season": pre_cutoff_seasons[-1] if pre_cutoff_seasons else "",
        "existing_game_matches": identity_counts[ingest_school.CONFIDENT],
        "new_canonical_games": identity_counts[ingest_school.NEW_GAME],
        "identity_review_required": identity_counts[ingest_school.REVIEW],
        "confident_collision_groups": len(identity_collision_groups),
        "confident_collision_source_rows": converted_collision_source_count,
        "identity_cardinality_constraints": len(identity_cardinality_constraints),
        "assertions_to_add": sum(
            (school_key, row.get("source_game_id", "")) not in existing_pairs
            for row in sources
        ),
        "canonical_enrichment_games": len(predicted_enrichment_games),
        "canonical_enrichment_fields": predicted_enrichment_fields,
        "discrepancies_to_add": predicted_conflicts,
        "conditional_discrepancies": conditional_conflicts,
        "canonical_site_patch_reviews": len(canonical_site_patch_decisions),
        "affected_public_programs": sorted(affected_public_programs),
        "already_public": program.get("public_page_enabled") == "Yes",
    }

    # An already-published, frozen opponent retarget must not turn unrelated,
    # previously accepted source/canonical residuals into a new correction
    # transaction. Multi-game support is identity-only; any multi-game site
    # amendment remains fail-closed until a separately tested transaction exists.
    if correction_identity_decisions:
        context = _verified_correction_identity_context(repo, school_key)
        ids = set(context["correction_source_game_ids"]) if context else set()
        transaction_kind = _correction_transaction_kind(
            ids, correction_identity_decisions, correction_site_decisions
        )

        if transaction_kind in {"SINGLE_GAME_IDENTITY", "SINGLE_GAME_IDENTITY_SITE"}:
            identity = correction_identity_decisions[0]
            site = correction_site_decisions[0] if correction_site_decisions else None
            source_id = next(iter(ids))
            game_id = identity["canonical_game_id"]
            if identity["source_game_id"] != source_id:
                raise WorkflowError("correction identity decision targets the wrong source game")
            if site is not None and (
                site["source_game_id"] != source_id
                or site["canonical_game_id"] != game_id
            ):
                raise WorkflowError("correction identity/site decisions target different games")
            duplicates = [
                d for d in decisions
                if d.get("category") == "discrepancy"
                and d.get("source_game_id") == source_id
                and d.get("canonical_game_id") == game_id
                and d.get("field_name") == "result_winner_team_key"
                and d.get("source_value") == identity["new_opponent_key"]
                and d.get("canonical_value") == identity["old_opponent_key"]
            ]
            related = [
                d for d in decisions
                if d.get("source_game_id") == source_id
                or d.get("canonical_game_id") == game_id
            ]
            expected_related_ids = {
                identity["decision_id"],
                *(d["decision_id"] for d in duplicates),
            }
            if site is not None:
                expected_related_ids.add(site["decision_id"])
            if set(d["decision_id"] for d in related) != expected_related_ids:
                raise WorkflowError(
                    "correction has additional same-game reviews; single-game "
                    "correction transaction cannot silently omit them"
                )
            excluded_count = len(decisions) - len(related)
            decisions = [identity] + ([site] if site is not None else [])
            summary["correction_source_game_id"] = source_id
            summary["correction_canonical_game_id"] = game_id
        else:
            identities = sorted(
                correction_identity_decisions,
                key=lambda item: str(item.get("source_game_id", "")),
            )
            bindings = [
                {
                    "source_game_id": str(item.get("source_game_id", "")).strip(),
                    "canonical_game_id": str(item.get("canonical_game_id", "")).strip(),
                }
                for item in identities
            ]
            game_ids = {item["canonical_game_id"] for item in bindings}
            identity_by_source = {
                str(item.get("source_game_id", "")).strip(): item
                for item in identities
            }
            duplicate_ids: set[str] = set()
            for source_id, identity in identity_by_source.items():
                game_id = str(identity.get("canonical_game_id", "")).strip()
                duplicate_ids.update(
                    str(d.get("decision_id", ""))
                    for d in decisions
                    if d.get("category") == "discrepancy"
                    and d.get("source_game_id") == source_id
                    and d.get("canonical_game_id") == game_id
                    and d.get("field_name") == "result_winner_team_key"
                    and d.get("source_value") == identity["new_opponent_key"]
                    and d.get("canonical_value") == identity["old_opponent_key"]
                )
            related = [
                d for d in decisions
                if d.get("source_game_id") in ids
                or d.get("canonical_game_id") in game_ids
            ]
            expected_related_ids = {
                *(str(item.get("decision_id", "")) for item in identities),
                *duplicate_ids,
            }
            if set(str(d.get("decision_id", "")) for d in related) != expected_related_ids:
                raise WorkflowError(
                    "multi-game identity correction has additional targeted reviews; "
                    "the bounded identity-only transaction cannot silently omit them"
                )
            excluded_count = len(decisions) - len(related)
            decisions = identities
            summary["correction_source_game_ids"] = sorted(ids)
            summary["correction_canonical_game_ids"] = sorted(game_ids)
            summary["correction_game_bindings"] = bindings

        summary["correction_transaction_kind"] = transaction_kind
        summary["inherited_unrelated_reviews_excluded"] = excluded_count
        summary["discrepancies_to_add"] = 0
        summary["new_canonical_games"] = 0
        summary["assertions_to_add"] = 0

    try:
        zero_delta_expansion = authenticate_zero_delta_expansion(repo, school_key)
    except ZeroDeltaExpansionError as exc:
        raise WorkflowError(str(exc)) from exc
    if zero_delta_expansion is not None:
        provisional_plan = {
            "summary": summary,
            "blockers": blockers,
            "decisions": decisions,
            "identity_collision_groups": identity_collision_groups,
            "identity_cardinality_constraints": identity_cardinality_constraints,
        }
        try:
            apply_zero_delta_projection(provisional_plan, zero_delta_expansion)
        except ZeroDeltaExpansionError as exc:
            raise WorkflowError(str(exc)) from exc
        blockers = provisional_plan["blockers"]
        decisions = provisional_plan["decisions"]


    result = {
        "schema_version": PLAN_SCHEMA_VERSION,
        "workflow_version": WORKFLOW_VERSION,
        "school_key": school_key,
        "created_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "input_fingerprint": input_fingerprint(repo, school_key),
        "package": package,
        "blockers": blockers,
        "warnings": warnings,
        "summary": summary,
        "decisions": decisions,
        "identity_collision_groups": identity_collision_groups,
        "identity_cardinality_constraints": identity_cardinality_constraints,
    }
    if not blockers:
        site_gap_provenance = _discover_reciprocal_only_site_gap_provenance(
            repo,
            result,
        )
        if site_gap_provenance:
            result["site_gap_provenance"] = site_gap_provenance
    return result


def render_report(plan: dict[str, Any], approved_hash: str = "") -> str:
    summary = plan.get("summary", {})
    lines = [
        f"# {plan['school_key']} onboarding review",
        "",
        f"Generated: {plan.get('created_at', '')}",
        f"Input fingerprint: `{plan.get('input_fingerprint', {}).get('sha256', '')}`",
    ]
    if approved_hash:
        lines.append(f"Approved plan: `{approved_hash}`")
    lines.extend(["", "## Preflight summary", ""])
    if summary:
        labels = (
            ("Source rows", "source_rows"),
            ("Publication-eligible rows", "in_scope_source_rows"),
            ("Top-level rows", "top_level_source_rows"),
            ("Publication-excluded researched rows", "pre_cutoff_rows"),
            ("Existing matches", "existing_game_matches"),
            ("New canonical games", "new_canonical_games"),
            ("Identity reviews", "identity_review_required"),
            ("Safe enrichment fields", "canonical_enrichment_fields"),
            ("Discrepancies", "discrepancies_to_add"),
            ("Conditional discrepancies", "conditional_discrepancies"),
            ("Canonical-only site reviews", "canonical_site_patch_reviews"),
        )
        for label, key in labels:
            lines.append(f"- {label}: {summary.get(key, 0):,}")
        affected = summary.get("affected_public_programs", [])
        lines.append(
            "- Affected existing public programs: "
            + (", ".join(affected) if affected else "none")
        )
        if summary.get("pre_cutoff_rows", 0):
            lines.append(
                "- **PUBLIC SCOPE:** the published page begins with "
                f"{summary.get('history_start_season') or '[unknown]'}; "
                f"{summary.get('pre_cutoff_rows', 0):,} researched rows from "
                f"{summary.get('pre_cutoff_first_season') or '[unknown]'} through "
                f"{summary.get('pre_cutoff_last_season') or '[unknown]'} remain preserved "
                "but will not appear on the public page unless history scope changes."
            )
    else:
        lines.append("- Counts unavailable because package blockers stopped planning.")

    blockers = plan.get("blockers", [])
    warnings = plan.get("warnings", [])
    lines.extend(["", "## Blockers", ""])
    lines.extend(f"- {value}" for value in blockers)
    if not blockers:
        lines.append("- None.")
    lines.extend(["", "## Warnings", ""])
    lines.extend(f"- {value}" for value in warnings)
    if not warnings:
        lines.append("- None.")

    site_gap_provenance = plan.get("site_gap_provenance", [])
    lines.extend(["", "## Non-substantive site-gap provenance", ""])
    if site_gap_provenance:
        lines.append(
            "These field-specific records do not add substantive Gate 1 decisions or "
            "change canonical basketball facts. They are sealed only with the publication "
            "review and materialize as reconciliation provenance during apply."
        )
        lines.append("")
        for entry in site_gap_provenance:
            lines.append(
                "- "
                + entry["canonical_game_id"]
                + ": "
                + ", ".join(entry["fields"])
                + "; reciprocal "
                + entry["reciprocal_source_program_key"]
                + "/"
                + entry["reciprocal_source_game_id"]
                + "; "
                + entry["resolution_basis"]
            )
    else:
        lines.append("- None.")

    lines.extend(["", "## Owner decisions", ""])
    decisions = plan.get("decisions", [])
    if not decisions:
        lines.append("No owner decisions are pending.")
    for number, item in enumerate(decisions, start=1):
        lines.extend(
            [
                f"### {number}. {item['decision_id']}",
                "",
                f"- Category: {item['category']}",
                f"- Matchup: {item.get('matchup') or '[not game-specific]'}",
                f"- {date_label(item)}",
                f"- Field: {item.get('field_name', '')}",
                f"- Source value: `{item.get('source_value', '')}`",
                f"- Canonical value: `{item.get('canonical_value', '')}`",
                f"- Evidence: {item.get('relevant_evidence', '')}",
                f"- Recommended: `{item.get('recommended_action', '')}`",
                f"- Decision: `{item.get('decision', 'PENDING')}`",
                f"- Basis: {item.get('resolution_basis') or '[required before approval]'}",
            ]
        )
        if item.get("applies_if_identity_decision"):
            lines.append(
                "- Applies if identity decision: `"
                + item["applies_if_identity_decision"]
                + "`"
            )
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def write_preflight_artifacts(plan: dict[str, Any], output_dir: Path) -> dict[str, Path]:
    output_dir.mkdir(parents=True, exist_ok=True)
    plan_path = output_dir / "plan.json"
    review_path = output_dir / "review.csv"
    report_path = output_dir / "review.md"
    plan_path.write_text(json.dumps(plan, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    with review_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(REVIEW_COLUMNS))
        writer.writeheader()
        for item in plan.get("decisions", []):
            row = dict(item)
            row["allowed_actions"] = " | ".join(item.get("allowed_actions", []))
            if (
                item.get("category") == "publication"
                and plan.get("site_gap_provenance")
            ):
                row["site_gap_provenance_json"] = json.dumps(
                    plan["site_gap_provenance"],
                    ensure_ascii=False,
                    sort_keys=True,
                    separators=(",", ":"),
                )
            writer.writerow({field: row.get(field, "") for field in REVIEW_COLUMNS})
    report_path.write_text(render_report(plan), encoding="utf-8")
    return {"plan": plan_path, "review": review_path, "report": report_path}


def _parse_patch(value: str, label: str) -> dict[str, str]:
    value = (value or "{}").strip() or "{}"
    try:
        parsed = json.loads(value)
    except json.JSONDecodeError as exc:
        raise WorkflowError(f"{label} is not valid JSON: {exc}") from exc
    if not isinstance(parsed, dict) or any(not isinstance(key, str) for key in parsed):
        raise WorkflowError(f"{label} must be a JSON object")
    return {str(key): "" if val is None else str(val) for key, val in parsed.items()}


def _parse_site_gap_provenance(value: str, label: str) -> list[dict[str, Any]]:
    value = (value or "[]").strip() or "[]"
    try:
        parsed = json.loads(value)
    except json.JSONDecodeError as exc:
        raise WorkflowError(f"{label} is not valid JSON: {exc}") from exc
    if not isinstance(parsed, list):
        raise WorkflowError(f"{label} must be a JSON array")
    if any(not isinstance(item, dict) for item in parsed):
        raise WorkflowError(f"{label} entries must be JSON objects")
    return [dict(item) for item in parsed]


def _allowed_decision(item: dict[str, Any], decision: str) -> bool:
    category = item["category"]
    if category == "identity":
        if decision == "FORCE_NEW":
            return True
        if decision.startswith("MATCH_CANONICAL:"):
            candidate = decision.split(":", 1)[1]
            return candidate in str(item.get("canonical_value", "")).split(";")
        return False
    if category == "conditional_discrepancy":
        return decision == "NOT_APPLICABLE" or decision in DISCREPANCY_ACTIONS
    allowed = set(item.get("allowed_actions", []))
    return decision in allowed



def _validate_game_site_venue_relationship_patch(
    repo: Path,
    school_key: str,
    item: dict[str, Any],
    source_patch: dict[str, str],
    relationship_patch: dict[str, str],
) -> dict[str, str]:
    """Authenticate one sealed GAME_SITE relationship against existing global truth."""

    decision_id = str(item.get("decision_id", "")).strip() or "[unknown decision]"
    if item.get("category") not in {"discrepancy", "conditional_discrepancy"}:
        raise WorkflowError(
            f"{decision_id}: venue relationship patches are valid only on "
            "discrepancy decisions"
        )
    if str(item.get("decision", "")).strip() != "NORMALIZE_SOURCE_TO_CANONICAL":
        raise WorkflowError(
            f"{decision_id}: venue relationship patch requires "
            "NORMALIZE_SOURCE_TO_CANONICAL"
        )
    if set(relationship_patch) != VENUE_RELATIONSHIP_PATCH_FIELDS:
        raise WorkflowError(
            f"{decision_id}: venue relationship patch requires exactly venue_id "
            "and venue_key"
        )

    source_id = str(item.get("source_game_id", "")).strip()
    game_date = str(item.get("source_game_date", "")).strip()
    if not source_id or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", game_date):
        raise WorkflowError(
            f"{decision_id}: GAME_SITE relationship requires one source game "
            "with an exact source_game_date"
        )
    try:
        dt.date.fromisoformat(game_date)
    except ValueError as exc:
        raise WorkflowError(
            f"{decision_id}: invalid exact source_game_date {game_date!r}"
        ) from exc

    required_source_fields = {"curated_venue_name", "city", "state"}
    if not required_source_fields <= set(source_patch):
        raise WorkflowError(
            f"{decision_id}: venue relationship patch requires paired source "
            "curated_venue_name, city, and state"
        )
    venue_name = str(source_patch.get("curated_venue_name", "")).strip()
    city = str(source_patch.get("city", "")).strip()
    state = str(source_patch.get("state", "")).strip()
    if not venue_name or not city or not state:
        raise WorkflowError(
            f"{decision_id}: paired source venue relationship fields must be nonblank"
        )

    venues_by_id, venues_by_key, name_ids = load_global_venue_reference(repo)
    venue_id = str(relationship_patch.get("venue_id", "")).strip()
    venue_key = str(relationship_patch.get("venue_key", "")).strip()
    global_by_id = venues_by_id.get(venue_id)
    global_by_key = venues_by_key.get(venue_key)
    if (
        global_by_id is None
        or global_by_key is None
        or global_by_id.get("venue_key", "").strip() != venue_key
        or global_by_key.get("venue_id", "").strip() != venue_id
    ):
        raise WorkflowError(
            f"{decision_id}: venue relationship must reference one existing "
            "global venue_id/venue_key pair"
        )
    if (
        global_by_id.get("city", "").strip() != city
        or global_by_id.get("state", "").strip() != state
    ):
        raise WorkflowError(
            f"{decision_id}: source venue locality does not match the existing "
            "global venue identity"
        )

    registered_ids = name_ids.get(normalized_venue_name(venue_name), set())
    if registered_ids != {venue_id}:
        raise WorkflowError(
            f"{decision_id}: source venue name {venue_name!r} does not resolve "
            "uniquely to the sealed global venue identity"
        )

    venue_path = repo / "schools" / school_key / "venues.csv"
    local_rows = read_csv(venue_path)
    if any(
        row.get("venue_id", "").strip() == venue_id
        or row.get("venue_key", "").strip() == venue_key
        for row in local_rows
    ):
        raise WorkflowError(
            f"{decision_id}: venue relationship patch is redundant with an "
            "existing target-school venue identity"
        )

    folded_name = normalized_venue_name(venue_name)
    for row in local_rows:
        local_names = [row.get("canonical_name", "").strip()]
        local_names.extend(
            alias.strip()
            for alias in row.get("aliases", "").split(";")
            if alias.strip()
        )
        if (
            any(normalized_venue_name(name) == folded_name for name in local_names if name)
            and row.get("venue_id", "").strip() != venue_id
        ):
            raise WorkflowError(
                f"{decision_id}: source venue name already maps to a different "
                "target-school venue identity"
            )

    return dict(global_by_id)


def _apply_sealed_game_site_venue_relationship_patches(
    repo: Path,
    approved: dict[str, Any],
) -> int:
    """Append only owner-sealed one-game relationships to the target venue portfolio."""

    school_key = str(approved.get("school_key", "")).strip()
    items = [
        item
        for item in approved.get("decisions", [])
        if item.get("venue_relationship_patch")
    ]
    if not items:
        return 0

    identities = [
        (
            str(item["venue_relationship_patch"].get("venue_id", "")).strip(),
            str(item["venue_relationship_patch"].get("venue_key", "")).strip(),
        )
        for item in items
    ]
    if len(identities) != len(set(identities)):
        raise WorkflowError(
            "one sealed GAME_SITE relationship per global venue identity is required"
        )

    venue_path = repo / "schools" / school_key / "venues.csv"
    venue_fields, venue_rows = read_csv_table(venue_path)
    required_columns = {
        "source_program_key",
        "venue_key",
        "venue_id",
        "canonical_name",
        "aliases",
        "city",
        "state",
        "games_currently_assigned",
        "first_assigned_game",
        "last_assigned_game",
        "relationship_type",
        "site_rule",
        "source_basis",
        "notes",
    }
    missing = sorted(required_columns - set(venue_fields))
    if missing:
        raise WorkflowError(
            "target venue portfolio cannot carry sealed GAME_SITE relationship; "
            "missing columns: " + ", ".join(missing)
        )

    additions: list[dict[str, str]] = []
    for item in items:
        relationship_patch = {
            key: str(value)
            for key, value in dict(item.get("venue_relationship_patch", {})).items()
        }
        source_patch = {
            key: str(value)
            for key, value in dict(item.get("source_patch", {})).items()
        }
        global_venue = _validate_game_site_venue_relationship_patch(
            repo,
            school_key,
            item,
            source_patch,
            relationship_patch,
        )
        game_date = str(item.get("source_game_date", "")).strip()
        venue_name = source_patch["curated_venue_name"].strip()
        display_name = global_venue.get("display_name", "").strip()
        row = {field: "" for field in venue_fields}
        row.update(
            {
                "source_program_key": school_key,
                "venue_key": relationship_patch["venue_key"].strip(),
                "venue_id": relationship_patch["venue_id"].strip(),
                "canonical_name": display_name,
                "aliases": (
                    venue_name
                    if normalized_venue_name(venue_name)
                    != normalized_venue_name(display_name)
                    else ""
                ),
                "city": global_venue.get("city", "").strip(),
                "state": global_venue.get("state", "").strip(),
                "games_currently_assigned": "1",
                "first_assigned_game": game_date,
                "last_assigned_game": game_date,
                "relationship_type": "GAME_SITE",
                "site_rule": (
                    "Venue identity never establishes H/A/N; relationship applies "
                    "only to the exact sealed source game."
                ),
                "source_basis": str(item.get("resolution_basis", "")).strip(),
                "notes": (
                    "Owner-sealed Gate 1 GAME_SITE relationship for "
                    f"{item.get('source_game_id', '')}; reuses existing global "
                    f"{relationship_patch['venue_key']}/"
                    f"{relationship_patch['venue_id']}."
                ),
            }
        )
        if "known_opened" in row:
            row["known_opened"] = global_venue.get("opened", "").strip()
        if "known_closed" in row:
            row["known_closed"] = global_venue.get("closed", "").strip()
        if "venue_date_precision" in row:
            row["venue_date_precision"] = global_venue.get("date_precision", "").strip()
        additions.append(row)

    original = venue_path.read_bytes()
    line_ending = "\r\n" if b"\r\n" in original else "\n"
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(
        buffer,
        fieldnames=venue_fields,
        lineterminator=line_ending,
    )
    for row in additions:
        writer.writerow({field: row.get(field, "") for field in venue_fields})
    addition_bytes = buffer.getvalue().encode("utf-8")
    separator = b"" if original.endswith(line_ending.encode("ascii")) else line_ending.encode("ascii")
    venue_path.write_bytes(original + separator + addition_bytes)
    return len(additions)


def approve_plan(
    repo: Path,
    plan_path: Path,
    review_path: Path,
    approved_by: str,
    *,
    approved_at: str | None = None,
) -> tuple[dict[str, Any], str]:
    plan = json.loads(plan_path.read_text(encoding="utf-8"))
    if approved_by == "technical-readiness-preview" and approved_at is not None:
        plan["created_at"] = approved_at
    if plan.get("blockers"):
        raise WorkflowError("Preflight blockers must be cleared before approval")
    current = input_fingerprint(repo, plan["school_key"])
    expected = plan.get("input_fingerprint", {})
    if current.get("sha256") != expected.get("sha256"):
        raise WorkflowError(
            "Plan inputs changed after preflight; run --preflight again before approving"
        )

    with review_path.open(newline="", encoding="utf-8-sig") as handle:
        review_rows = list(csv.DictReader(handle))
    by_id = {row.get("decision_id", ""): row for row in review_rows}
    if len(by_id) != len(review_rows):
        raise WorkflowError("review.csv contains blank or duplicate decision_id values")
    expected_ids = {item["decision_id"] for item in plan.get("decisions", [])}
    if set(by_id) != expected_ids:
        extra = sorted(set(by_id) - expected_ids)
        missing = sorted(expected_ids - set(by_id))
        detail = []
        if missing:
            detail.append("missing: " + ", ".join(missing))
        if extra:
            detail.append("unexpected: " + ", ".join(extra))
        raise WorkflowError("review.csv decision set changed; " + "; ".join(detail))

    site_gap_provenance: list[dict[str, Any]] = []
    for item in plan.get("decisions", []):
        review = by_id[item["decision_id"]]
        raw_provenance = review.get("site_gap_provenance_json", "").strip()
        if raw_provenance and item.get("category") != "publication":
            raise WorkflowError(
                f"{item['decision_id']}: site-gap provenance is valid only on the "
                "publication review row"
            )
        if item.get("category") == "publication" and raw_provenance:
            if site_gap_provenance:
                raise WorkflowError(
                    "site-gap provenance may be attached to only one publication row"
                )
            site_gap_provenance = _parse_site_gap_provenance(
                raw_provenance,
                f"{item['decision_id']} site_gap_provenance_json",
            )

    if site_gap_provenance:
        site_gap_provenance = _validate_reciprocal_only_site_gap_provenance(
            repo,
            plan,
            site_gap_provenance,
        )

    identity_choices: dict[str, str] = {}
    for item in plan.get("decisions", []):
        if item.get("category") != "identity":
            continue
        review = by_id[item["decision_id"]]
        decision = review.get("decision", "").strip()
        if not decision or decision == "PENDING":
            raise WorkflowError(f"{item['decision_id']}: decision is still PENDING")
        if not _allowed_decision(item, decision):
            raise WorkflowError(
                f"{item['decision_id']}: unsupported decision {decision!r}"
            )
        identity_choices[item["source_game_id"]] = decision

    _validate_identity_cardinality(plan, identity_choices)

    sealed_items: list[dict[str, Any]] = []
    for item in plan.get("decisions", []):
        decision_id = item["decision_id"]
        review = by_id.get(decision_id)
        if review is None:
            raise WorkflowError(f"review.csv is missing {decision_id}")
        decision = review.get("decision", "").strip()
        basis = review.get("resolution_basis", "").strip()
        if item.get("category") == "canonical_site_patch":
            possible_sources = item.get("conditional_identity_source_game_ids", [])
            if possible_sources:
                if any(source_id not in identity_choices for source_id in possible_sources):
                    raise WorkflowError(
                        f"{decision_id}: conditional site patch has a missing identity review"
                    )
                chosen_matches = [
                    source_id for source_id in possible_sources
                    if identity_choices[source_id]
                    == f"MATCH_CANONICAL:{item['canonical_game_id']}"
                ]
                if chosen_matches:
                    sealed = dict(item)
                    sealed.update({
                        "decision": "NOT_APPLICABLE",
                        "resolution_basis": (
                            "Not applicable because target identity was matched to this "
                            "canonical game: " + ", ".join(chosen_matches)
                        ),
                        "canonical_patch": {},
                        "source_patch": {},
                        "venue_relationship_patch": {},
                    })
                    sealed_items.append(sealed)
                    continue
        if item.get("category") == "conditional_discrepancy":
            selected_identity = identity_choices.get(item.get("source_game_id", ""))
            applies = selected_identity == item.get("applies_if_identity_decision")
            if not applies:
                sealed = dict(item)
                sealed.update(
                    {
                        "decision": "NOT_APPLICABLE",
                        "resolution_basis": (
                            "Not applicable because the sealed identity decision was "
                            f"{selected_identity or '[missing]'}"
                        ),
                        "canonical_patch": {},
                        "source_patch": {},
                        "venue_relationship_patch": {},
                    }
                )
                sealed_items.append(sealed)
                continue
            if decision == "NOT_APPLICABLE":
                raise WorkflowError(
                    f"{decision_id}: selected identity makes this discrepancy applicable"
                )
        if not decision or decision == "PENDING":
            raise WorkflowError(f"{decision_id}: decision is still PENDING")
        if not _allowed_decision(item, decision):
            raise WorkflowError(f"{decision_id}: unsupported decision {decision!r}")
        if not basis:
            raise WorkflowError(f"{decision_id}: resolution_basis is required")
        canonical_patch = _parse_patch(
            review.get("canonical_patch_json", "{}"),
            f"{decision_id} canonical_patch_json",
        )
        source_patch = _parse_patch(
            review.get("source_patch_json", "{}"),
            f"{decision_id} source_patch_json",
        )
        venue_relationship_patch = _parse_patch(
            review.get("venue_relationship_patch_json", "{}"),
            f"{decision_id} venue_relationship_patch_json",
        )
        if venue_relationship_patch:
            validation_item = dict(item)
            validation_item["decision"] = decision
            _validate_game_site_venue_relationship_patch(
                repo,
                plan["school_key"],
                validation_item,
                source_patch,
                venue_relationship_patch,
            )
        if item.get("category") == "accomplishments":
            unknown_canonical = sorted(
                set(canonical_patch) - ACCOMPLISHMENT_PATCH_FIELDS
            )
        else:
            unknown_canonical = sorted(set(canonical_patch) - CANONICAL_PATCH_FIELDS)
        unknown_source = sorted(set(source_patch) - SOURCE_PATCH_FIELDS)
        if item.get("category") == "identity":
            if canonical_patch:
                raise WorkflowError(
                    f"{decision_id}: identity review may not carry a canonical patch"
                )
            cross_season_patches = item.get(
                "cross_season_source_patch_by_action",
                {},
            )
            cross_opponent_patches = item.get(
                "cross_opponent_source_patch_by_action",
                {},
            )
            expected_cross_season_patch = cross_season_patches.get(decision)
            expected_cross_opponent_patch = cross_opponent_patches.get(decision)
            if (
                expected_cross_season_patch is not None
                and expected_cross_opponent_patch is not None
            ):
                raise WorkflowError(
                    f"{decision_id}: one identity action cannot require both "
                    "cross-season and cross-opponent source patches"
                )
            if (
                expected_cross_season_patch is None
                and expected_cross_opponent_patch is None
            ):
                if source_patch:
                    raise WorkflowError(
                        f"{decision_id}: source patches are permitted only for a "
                        "preflight-proven identity choice"
                    )
            elif expected_cross_season_patch is not None:
                expected_cross_season_patch = {
                    key: str(value)
                    for key, value in expected_cross_season_patch.items()
                }
                if (
                    set(expected_cross_season_patch)
                    != CROSS_SEASON_IDENTITY_PATCH_FIELDS
                    or source_patch != expected_cross_season_patch
                ):
                    raise WorkflowError(
                        f"{decision_id}: adjacent-season identity choice requires "
                        "the exact preflight-proven season_label and game_date "
                        "source patch"
                    )
            else:
                expected_cross_opponent_patch = {
                    key: str(value)
                    for key, value in expected_cross_opponent_patch.items()
                }
                if (
                    set(expected_cross_opponent_patch)
                    != CROSS_OPPONENT_IDENTITY_PATCH_FIELDS
                    or source_patch != expected_cross_opponent_patch
                ):
                    raise WorkflowError(
                        f"{decision_id}: cross-opponent identity choice requires "
                        "the exact preflight-proven normalized_opponent_key and "
                        "normalized_opponent_name source patch"
                    )
        if item.get("category") == "postseason_classification":
            game_type_challenge = bool(item.get("historical_game_type_challenge"))
            qualifier_challenge = bool(
                item.get("historical_ncaa_nonappearance_qualifier_challenge")
            )
            historical_challenge = game_type_challenge or qualifier_challenge
            if historical_challenge:
                if decision != "APPLY_POSTSEASON_CLASSIFICATION_PATCH":
                    raise WorkflowError(
                        f"{decision_id}: historical challenge must remain "
                        "an explicit Gate 1 apply decision"
                    )
                if canonical_patch:
                    raise WorkflowError(
                        f"{decision_id}: historical challenge may not "
                        "carry a direct canonical patch"
                    )
                if game_type_challenge:
                    try:
                        expected_type, target_type = historical_challenge_type_pair(item)
                    except ValueError as exc:
                        raise WorkflowError(f"{decision_id}: {exc}") from exc
                    if source_patch != {
                        "curated_game_type": target_type
                    }:
                        raise WorkflowError(
                            f"{decision_id}: historical game-type challenge may change "
                            f"only curated_game_type to {target_type}"
                        )
                    if item.get("source_value") != expected_type:
                        raise WorkflowError(
                            f"{decision_id}: historical game-type challenge source "
                            f"classification is no longer {expected_type}"
                        )
                else:
                    if source_patch != {
                        "curated_game_type": "NCAA_TOURNAMENT",
                        "curated_postseason_round": "",
                    }:
                        raise WorkflowError(
                            f"{decision_id}: historical qualifier challenge may only "
                            "preserve NCAA_TOURNAMENT and clear curated_postseason_round"
                        )
                    if (
                        item.get("source_game_type") != "NCAA_TOURNAMENT"
                        or item.get("source_value")
                        != item.get("expected_source_postseason_round")
                        or not item.get("source_value")
                    ):
                        raise WorkflowError(
                            f"{decision_id}: historical qualifier source binding changed"
                        )
                if item.get("planned_identity_status") != ingest_school.NEW_GAME:
                    raise WorkflowError(
                        f"{decision_id}: historical challenge identity "
                        "is no longer NEW_GAME"
                    )
                expected_identity = item.get("expected_canonical_identity")
                if (
                    not isinstance(expected_identity, dict)
                    or set(expected_identity)
                    != set(HISTORICAL_CHALLENGE_CANONICAL_IDENTITY_FIELDS)
                ):
                    raise WorkflowError(
                        f"{decision_id}: historical challenge canonical "
                        "identity binding is incomplete"
                    )
            if canonical_patch and (
                decision != "APPLY_POSTSEASON_CLASSIFICATION_PATCH"
                or set(canonical_patch) != {"postseason_round"}
            ):
                raise WorkflowError(
                    f"{decision_id}: classification permits only an explicit "
                    "canonical postseason_round correction alongside a source patch"
                )
            if decision == "KEEP_POSTSEASON_UNRESOLVED":
                if source_patch:
                    raise WorkflowError(
                        f"{decision_id}: unresolved postseason cannot carry source patches"
                    )
            elif decision == "APPLY_POSTSEASON_CLASSIFICATION_PATCH":
                allowed_fields = {
                    "curated_game_type", "curated_postseason_round", "curated_site_type",
                }
                if not source_patch or set(source_patch) - allowed_fields:
                    raise WorkflowError(
                        f"{decision_id}: classification patch may set only "
                        "curated_game_type, curated_postseason_round and curated_site_type"
                    )
                desired_type = source_patch.get("curated_game_type", "").strip()
                if desired_type not in POSTSEASON_CLASSIFICATION_TYPES:
                    raise WorkflowError(
                        f"{decision_id}: invalid proposed postseason game type {desired_type!r}"
                    )
                desired_round = source_patch.get("curated_postseason_round", "").strip()
                if desired_type == "NCAA_TOURNAMENT":
                    if desired_round and desired_round not in POSTSEASON_REVIEW_NCAA_ROUNDS:
                        raise WorkflowError(
                            f"{decision_id}: invalid controlled NCAA round {desired_round!r}"
                        )
                elif desired_round not in {"", "Championship"}:
                    raise WorkflowError(
                        f"{decision_id}: non-NCAA tournament round must be blank "
                        "or Championship"
                    )
                if canonical_patch:
                    corrected_round = canonical_patch["postseason_round"].strip()
                    if (
                        desired_type != "NCAA_TOURNAMENT"
                        or not desired_round
                        or corrected_round != desired_round
                    ):
                        raise WorkflowError(
                            f"{decision_id}: explicit canonical NCAA round correction "
                            "must equal the reviewed nonblank source NCAA round"
                        )
                    game_id = str(item.get("canonical_game_id", "")).strip()
                    existing_game = next(
                        (
                            row
                            for row in read_csv(repo / "data/canonical/games.csv")
                            if row.get("canonical_game_id", "").strip() == game_id
                        ),
                        None,
                    ) if game_id else None
                    old_round = (
                        existing_game.get("postseason_round", "").strip()
                        if existing_game else ""
                    )
                    if (
                        existing_game is None
                        or existing_game.get("game_type", "").strip() != "NCAA_TOURNAMENT"
                        or not old_round
                        or old_round == desired_round
                    ):
                        raise WorkflowError(
                            f"{decision_id}: explicit canonical round correction "
                            "requires an established, conflicting NCAA Tournament round"
                        )
                proposed_site = source_patch.get("curated_site_type")
                if proposed_site is not None:
                    if proposed_site not in POSTSEASON_REVIEW_SITES:
                        raise WorkflowError(
                            f"{decision_id}: unsupported proposed site {proposed_site!r}"
                        )
                    if proposed_site == item.get("original_site_type", ""):
                        raise WorkflowError(
                            f"{decision_id}: omit redundant H/A/N patches"
                        )
            else:
                raise WorkflowError(
                    f"{decision_id}: unsupported postseason review action {decision!r}"
                )
        if item.get("category") == "accomplishments":
            if source_patch:
                raise WorkflowError(
                    f"{decision_id}: accomplishment review may not carry a source patch"
                )
            if decision in {
                "APPLY_ACCOMPLISHMENT_PATCH",
                "APPLY_ACCOMPLISHMENT_PATCH_WITH_ADMIN_DIFFERENCE",
            }:
                if (
                    decision == "APPLY_ACCOMPLISHMENT_PATCH_WITH_ADMIN_DIFFERENCE"
                    and not item.get("accomplishment_conflicts")
                ):
                    raise WorkflowError(
                        f"{decision_id}: explained administrative difference requires "
                        "a live accomplishment/canonical conflict"
                    )
                project_accomplishment_patch(
                    repo,
                    plan["school_key"],
                    canonical_patch,
                )
            elif decision in {
                "VERIFY_REFERENCE_VALUES",
                "KEEP_UNDER_REVIEW",
                "VERIFY_EXPLAINED_ADMIN_DIFFERENCE",
            }:
                if canonical_patch:
                    raise WorkflowError(
                        f"{decision_id}: {decision} may not carry an accomplishment patch"
                    )
                if (
                    decision == "VERIFY_EXPLAINED_ADMIN_DIFFERENCE"
                    and not item.get("accomplishment_conflicts")
                ):
                    raise WorkflowError(
                        f"{decision_id}: explained administrative difference requires "
                        "a live accomplishment/canonical conflict"
                    )
            else:
                raise WorkflowError(
                    f"{decision_id}: unsupported accomplishment decision {decision!r}"
                )
        if item.get("category") == "literal_overtime_patch":
            _validate_literal_overtime_review(
                item, decision, source_patch, canonical_patch, venue_relationship_patch,
            )
        if item.get("category") == "source_consistency":
            if decision != "APPLY_SOURCE_CONSISTENCY_PATCH":
                raise WorkflowError(
                    f"{decision_id}: unsupported source-consistency decision {decision!r}"
                )
            if canonical_patch:
                raise WorkflowError(
                    f"{decision_id}: source-consistency repair may not carry a canonical patch"
                )
            if (
                not source_patch
                or set(source_patch) - SOURCE_CONSISTENCY_PATCH_FIELDS
            ):
                raise WorkflowError(
                    f"{decision_id}: source-consistency repair requires a nonempty "
                    "source patch limited to team_score, opponent_score, and played_result"
                )
            expected_state = dict(item.get("source_consistency_expected", {}))
            projected = {
                "team_score": str(expected_state.get("team_score", "")),
                "opponent_score": str(expected_state.get("opponent_score", "")),
                "played_result": str(expected_state.get("played_result", "")),
            }
            projected.update(source_patch)
            try:
                team_number = int(projected["team_score"])
                opponent_number = int(projected["opponent_score"])
            except (TypeError, ValueError):
                raise WorkflowError(
                    f"{decision_id}: source-consistency score patch must leave integer scores"
                )
            played = projected["played_result"].strip().upper()
            if played not in {"W", "L", "T"}:
                raise WorkflowError(
                    f"{decision_id}: source-consistency patch must leave played_result W/L/T"
                )
            implied = (
                "W"
                if team_number > opponent_number
                else "L"
                if opponent_number > team_number
                else "T"
            )
            if played != implied:
                raise WorkflowError(
                    f"{decision_id}: source-consistency patch remains contradictory; "
                    f"score implies {implied}, played_result is {played}"
                )
        if item.get("category") == "new_game_site_patch":
            if decision != "APPLY_SOURCE_SITE_PATCH":
                raise WorkflowError(
                    f"{decision_id}: unsupported new-game site decision {decision!r}"
                )
            if canonical_patch:
                raise WorkflowError(
                    f"{decision_id}: new-game site patch may not carry a canonical patch"
                )
            if set(source_patch) != {"curated_site_type"}:
                raise WorkflowError(
                    f"{decision_id}: APPLY_SOURCE_SITE_PATCH requires exactly "
                    "source curated_site_type"
                )
            desired_site = source_patch["curated_site_type"].strip()
            allowed_sites = set(item.get("allowed_source_site_values", []))
            if (
                desired_site not in NEW_GAME_SITE_PATCH_VALUES
                or desired_site not in allowed_sites
            ):
                raise WorkflowError(
                    f"{decision_id}: source site patch {desired_site!r} is not one "
                    "of the preflight-proven viable values"
                )
        if item.get("category") == "new_game_date_patch":
            if decision != "APPLY_SOURCE_DATE_PATCH":
                raise WorkflowError(
                    f"{decision_id}: unsupported new-game date decision {decision!r}"
                )
            if canonical_patch or set(source_patch) != {"game_date"}:
                raise WorkflowError(
                    f"{decision_id}: APPLY_SOURCE_DATE_PATCH requires exactly "
                    "source game_date and no canonical patch"
                )
            corrected = _reviewed_new_game_date_patch(item, source_patch)
            if corrected != str(item.get("allowed_source_date_value", "")).strip():
                raise WorkflowError(
                    f"{decision_id}: source date patch does not equal the frozen "
                    "owner-final directive"
                )
            if not re.fullmatch(
                r"[0-9a-f]{64}",
                str(item.get("owner_final_directive_sha256", "")).strip(),
            ):
                raise WorkflowError(
                    f"{decision_id}: owner-final directive fingerprint is invalid"
                )
        if item.get("category") == "ncaa_round_patch":
            date_patch = _reviewed_new_game_date_patch(item, source_patch)
            round_source_patch = {
                field: value for field, value in source_patch.items()
                if field != "game_date"
            }
            if date_patch and not (
                str(review.get("notes", "") or "").find(item["source_game_date"]) >= 0
                and date_patch in str(review.get("notes", "") or "")
            ):
                raise WorkflowError(
                    f"{decision_id}: date patch notes must record original and "
                    "corrected dates with the authoritative evidence basis"
                )
            if decision == "APPLY_NCAA_ROUND_PATCH":
                if set(canonical_patch) != {"postseason_round"}:
                    raise WorkflowError(
                        f"{decision_id}: APPLY_NCAA_ROUND_PATCH requires exactly "
                        "canonical postseason_round"
                    )
                if set(round_source_patch) != {"curated_postseason_round"}:
                    raise WorkflowError(
                        f"{decision_id}: APPLY_NCAA_ROUND_PATCH requires "
                        "curated_postseason_round and optionally reviewed game_date"
                    )
                canonical_round = canonical_patch["postseason_round"].strip()
                source_round = source_patch["curated_postseason_round"].strip()
                if (
                    canonical_round != source_round
                    or canonical_round not in NCAA_ROUND_PATCH_VALUES
                ):
                    raise WorkflowError(
                        f"{decision_id}: NCAA round patches must use the same controlled "
                        "nonblank round value"
                    )
            elif decision == "LEAVE_UNRESOLVED":
                if canonical_patch or round_source_patch:
                    raise WorkflowError(
                        f"{decision_id}: LEAVE_UNRESOLVED may not carry NCAA round patches"
                    )
            else:
                raise WorkflowError(
                    f"{decision_id}: unsupported NCAA round decision {decision!r}"
                )
        if item.get("category") == "correction_identity_patch":
            if decision != CORRECTION_IDENTITY_ACTION or canonical_patch or source_patch:
                raise WorkflowError(
                    f"{decision_id}: correction identity must use the exact sealed action without field patches"
                )
        if item.get("category") == "correction_site_patch":
            if decision != "APPLY_CANONICAL_PATCH":
                raise WorkflowError(
                    f"{decision_id}: frozen site correction requires a Gate 1 patch"
                )
            if set(canonical_patch) != CORRECTION_SITE_PATCH_FIELDS or source_patch:
                raise WorkflowError(
                    f"{decision_id}: correction requires all five canonical site "
                    "fields and forbids source patches"
                )
            if canonical_patch["site_type"] not in {
                "TEAM_A_HOME", "TEAM_B_HOME", "NEUTRAL",
            }:
                raise WorkflowError(f"{decision_id}: invalid H/A/N correction")
            if bool(canonical_patch["venue_key"]) != bool(canonical_patch["venue_id"]):
                raise WorkflowError(f"{decision_id}: venue key and ID must be paired")
            if bool(canonical_patch["site_city"]) != bool(canonical_patch["site_state"]):
                raise WorkflowError(f"{decision_id}: site city and state must be paired")
            if canonical_patch == item.get("canonical_site_expected"):
                raise WorkflowError(f"{decision_id}: no-op correction site patch")
        if item.get("category") == "canonical_site_patch":
            forbidden_site_fields = sorted(
                set(canonical_patch) - CANONICAL_SITE_PATCH_FIELDS
            )
            if forbidden_site_fields:
                raise WorkflowError(
                    f"{decision_id}: canonical-only site patch may change only "
                    "venue_key, venue_id, site_city, and site_state; forbidden: "
                    + ", ".join(forbidden_site_fields)
                )
            if source_patch:
                raise WorkflowError(
                    f"{decision_id}: canonical-only site patch may not create or "
                    "modify target source evidence"
                )
            if decision == "APPLY_CANONICAL_PATCH" and not canonical_patch:
                raise WorkflowError(
                    f"{decision_id}: APPLY_CANONICAL_PATCH requires canonical_patch_json"
                )
            if decision == "LEAVE_UNRESOLVED" and canonical_patch:
                raise WorkflowError(
                    f"{decision_id}: LEAVE_UNRESOLVED may not carry a canonical patch"
                )
        if unknown_canonical:
            raise WorkflowError(
                f"{decision_id}: forbidden canonical patch fields: {', '.join(unknown_canonical)}"
            )
        if unknown_source:
            raise WorkflowError(
                f"{decision_id}: forbidden source patch fields: {', '.join(unknown_source)}"
            )
        if (
            (canonical_patch or source_patch or venue_relationship_patch)
            and item.get("category") not in PATCH_CAPABLE_DECISION_CATEGORIES
        ):
            raise WorkflowError(
                f"{decision_id}: historical patches are not valid on "
                f"{item.get('category', '')} decisions"
            )
        sealed = dict(item)
        sealed.update(
            {
                "decision": decision,
                "resolution_basis": basis,
                "canonical_patch": canonical_patch,
                "source_patch": source_patch,
                "venue_relationship_patch": venue_relationship_patch,
                "notes": review.get("notes", item.get("notes", "")).strip(),
            }
        )
        if sealed.get("category") == "conditional_discrepancy":
            sealed["category"] = "discrepancy"
            sealed["conditional_identity_satisfied"] = True
        sealed_items.append(sealed)

    publication = next(
        (item for item in sealed_items if item["category"] == "publication"),
        None,
    )
    accomplishment = next(
        (item for item in sealed_items if item["category"] == "accomplishments"),
        None,
    )
    if publication and publication["decision"] == "ENABLE_PUBLIC_PAGE":
        if accomplishment and accomplishment["decision"] not in {
            "VERIFY_REFERENCE_VALUES",
            "APPLY_ACCOMPLISHMENT_PATCH",
            "VERIFY_EXPLAINED_ADMIN_DIFFERENCE",
            "APPLY_ACCOMPLISHMENT_PATCH_WITH_ADMIN_DIFFERENCE",
        }:
            raise WorkflowError(
                "Publication cannot be enabled while accomplishments remain under review"
            )

    approved = dict(plan)
    approved["decisions"] = sealed_items
    approved["summary"] = dict(plan.get("summary", {}))
    approved["summary"]["discrepancies_to_add"] = sum(
        item.get("category") == "discrepancy" for item in sealed_items
    )
    approved["approval"] = {
        "approved_by": approved_by,
        "approved_at": (
            approved_at
            if approved_at is not None
            else dt.datetime.now(dt.timezone.utc).isoformat()
        ),
    }
    if site_gap_provenance:
        approved["site_gap_provenance"] = site_gap_provenance
    from home_chronology_publication_authority import SEALED_FIELD, ordinary_seal_authority
    try:
        chronology = ordinary_seal_authority(repo, plan["school_key"])
        if SEALED_FIELD in plan:
            raise ValueError("preflight cannot supply sealed chronology authority")
        if chronology is not None:
            approved[SEALED_FIELD] = chronology
    except (ValueError, KeyError, TypeError, OSError) as exc:
        raise WorkflowError(f"chronology seal blocked: {exc}") from exc
    approved_hash = sha256_text(canonical_json(approved))
    approved["approved_plan_hash"] = approved_hash
    return approved, approved_hash


def write_approved_plan(
    approved: dict[str, Any],
    output_dir: Path,
) -> Path:
    path = output_dir / "approved-plan.json"
    path.write_text(json.dumps(approved, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (output_dir / "approved-review.md").write_text(
        render_report(approved, approved["approved_plan_hash"]),
        encoding="utf-8",
    )
    return path


def verify_approved_plan(
    repo: Path,
    approved: dict[str, Any],
    supplied_hash: str,
) -> None:
    stored = approved.get("approved_plan_hash", "")
    if not supplied_hash or supplied_hash != stored:
        raise WorkflowError("--approved-plan must exactly match approved-plan.json")
    unhashed = dict(approved)
    unhashed.pop("approved_plan_hash", None)
    actual_hash = sha256_text(canonical_json(unhashed))
    if actual_hash != stored:
        raise WorkflowError("approved-plan.json content does not match its sealed hash")
    current = input_fingerprint(repo, approved["school_key"])
    if current.get("sha256") != approved.get("input_fingerprint", {}).get("sha256"):
        raise WorkflowError(
            "Repository inputs changed after owner approval; preflight and approval must be repeated"
        )
    _verify_sealed_chronology(repo, approved)


def _verify_sealed_chronology(repo: Path, approved: dict[str, Any]) -> None:
    from home_chronology_publication_authority import SEALED_FIELD, ordinary_seal_authority
    try:
        authority = ordinary_seal_authority(repo, approved["school_key"])
        if (SEALED_FIELD in approved) != (authority is not None) or approved.get(SEALED_FIELD) != authority:
            raise ValueError("sealed chronology authority differs from Phase 0 proof")
    except (ValueError, KeyError, TypeError, OSError) as exc:
        raise WorkflowError(f"chronology seal blocked: {exc}") from exc


def canonical_field_value(row: dict[str, str], field_name: str) -> str:
    return _canonical_value(row, field_name)


def set_canonical_field(row: dict[str, str], field_name: str, value: str) -> None:
    if field_name == "score":
        score_a, score_b = value.split("-", 1)
        row["team_a_score"] = score_a
        row["team_b_score"] = score_b
        a, b = int(score_a), int(score_b)
        row["result_winner_team_key"] = (
            row["team_a_key"] if a > b else row["team_b_key"] if b > a else ""
        )
        return
    row[field_name] = value
    if field_name == "game_date" and value:
        row["date_precision"] = "EXACT"
    if field_name == "site_type":
        if value == "TEAM_A_HOME":
            row["designated_home_team_key"] = row["team_a_key"]
        elif value == "TEAM_B_HOME":
            row["designated_home_team_key"] = row["team_b_key"]
        else:
            row["designated_home_team_key"] = ""


def relative_source_site(
    source_program_key: str,
    canonical: dict[str, str],
    canonical_site: str,
) -> str:
    if canonical_site in {"NEUTRAL", "UNKNOWN", ""}:
        return canonical_site or "UNKNOWN"
    home_key = (
        canonical["team_a_key"]
        if canonical_site == "TEAM_A_HOME"
        else canonical["team_b_key"]
    )
    return "SOURCE_PROGRAM_HOME" if home_key == source_program_key else "OPPONENT_HOME"


def set_source_field(
    source: dict[str, str],
    canonical: dict[str, str],
    field_name: str,
    value: str,
) -> None:
    if field_name == "score":
        score_a, score_b = value.split("-", 1)
        if source["source_program_key"] == canonical["team_a_key"]:
            team_score, opponent_score = score_a, score_b
        else:
            team_score, opponent_score = score_b, score_a
        source["team_score"] = team_score
        source["opponent_score"] = opponent_score
        team_number, opponent_number = int(team_score), int(opponent_score)
        source["played_result"] = (
            "W" if team_number > opponent_number else "L" if opponent_number > team_number else "T"
        )
        return
    if field_name == "site_type":
        source["curated_site_type"] = relative_source_site(
            source["source_program_key"], canonical, value
        )
        return
    if field_name == "game_type":
        source["curated_game_type"] = value
        return
    if field_name == "postseason_round":
        source["curated_postseason_round"] = value
        return
    if field_name == "result_winner_team_key":
        if value in {"[TIE]", ""}:
            source["played_result"] = "T"
        elif value == source["source_program_key"]:
            source["played_result"] = "W"
        else:
            source["played_result"] = "L"
        return
    source[field_name] = value


def _append_note(existing: str, addition: str) -> str:
    existing = (existing or "").strip()
    if addition in existing:
        return existing
    return f"{existing}; {addition}" if existing else addition


def _retire_target_home_exception_markers_after_site_reconciliation(
    school_key: str,
    canonical: dict[str, str],
) -> int:
    """Retire target-HOME-only provenance after H/A/N moves away from the target.

    Research-backed HOME venue exception markers are valid only while the named
    target school remains the canonical home program.  A sealed USE_SOURCE site
    reconciliation can legitimately change that H/A/N while leaving the old
    canonical note behind.  Remove only markers owned by this target school;
    preserve other programs' provenance and preserve every marker when the
    target remains HOME.
    """

    school_key = (school_key or "").strip()
    if not school_key:
        return 0
    site_type = canonical.get("site_type", "").strip()
    target_home = (
        site_type == "TEAM_A_HOME"
        and canonical.get("team_a_key", "").strip() == school_key
    ) or (
        site_type == "TEAM_B_HOME"
        and canonical.get("team_b_key", "").strip() == school_key
    )
    if target_home:
        return 0

    escaped_school = re.escape(school_key)
    patterns = (
        rf"\[RESEARCHED_UNRESOLVED_HOME_VENUE source={escaped_school}/[^\]]+\]",
        rf"\[RECONCILED_UNRESOLVED_HOME_VENUE source={escaped_school}/[^\]]+\]",
        rf"\[RECONCILED_UNKNOWN_SITE_HOME_VENUE source={escaped_school}/[^\]]+\]",
        rf"\[RECIPROCAL_ONLY_UNRESOLVED_HOME_VENUE target={escaped_school} [^\]]+\]",
    )

    notes = canonical.get("notes", "")
    retired = 0
    for pattern in patterns:
        notes, count = re.subn(pattern, "", notes)
        retired += count

    if retired:
        notes = "; ".join(
            part.strip()
            for part in notes.split(";")
            if part.strip()
        )
        canonical["notes"] = notes
    return retired


def _sync_site_metadata_from_source(
    source: dict[str, str],
    canonical: dict[str, str],
    venue_map: dict[str, list[dict[str, str]]],
) -> int:
    site = canonical.get("site_type", "")
    if site == "UNKNOWN":
        canonical["venue_key"] = ""
        canonical["venue_id"] = ""
        canonical["site_city"] = ""
        canonical["site_state"] = ""
        return _retire_target_home_exception_markers_after_site_reconciliation(
            source.get("source_program_key", ""),
            canonical,
        )

    venue_name = source.get("curated_venue_name", "").strip()
    venue = (
        ingest_school.resolve_venue_metadata(source, venue_map)
        if venue_name
        else {}
    )
    canonical["venue_key"] = venue.get("venue_key", "")
    canonical["venue_id"] = venue.get("venue_id", "")
    registry_fields: list[str] = []

    if canonical["venue_key"] and canonical["venue_id"]:
        registry_fields.extend(("venue_key", "venue_id"))
    elif canonical["venue_key"] or canonical["venue_id"]:
        raise WorkflowError(
            "venue relationship resolved only one half of venue_key/venue_id"
        )

    source_location_status = location_pair_status(
        source.get("city", ""),
        source.get("state", ""),
    )
    registry_location_status = location_pair_status(
        venue.get("city", ""),
        venue.get("state", ""),
    )

    if (
        canonical["venue_key"]
        and canonical["venue_id"]
        and registry_location_status == "complete"
    ):
        canonical["site_city"] = venue["city"].strip()
        canonical["site_state"] = venue["state"].strip()
        registry_fields.extend(("site_city", "site_state"))
    elif source_location_status == "complete":
        canonical["site_city"] = source["city"].strip()
        canonical["site_state"] = source["state"].strip()
    else:
        canonical["site_city"] = ""
        canonical["site_state"] = ""

    if registry_fields:
        canonical["notes"] = append_note(
            canonical.get("notes", ""),
            registry_fallback_marker(
                source.get("source_program_key", ""),
                source.get("source_game_id", ""),
                canonical["venue_key"],
                canonical.get("site_type", ""),
                registry_fields,
            ),
        )

    # A USE_SOURCE site reconciliation can turn a previously non-HOME
    # canonical row into the target program's researched HOME row.
    # Initial ingestion cannot attach this exception marker while H/A/N
    # disagrees, so reconciliation must propagate it once the selected
    # canonical site agrees with the qualifying source.
    if (
        researched_unresolved_home_venue(source)
        and relative_source_site(
            source.get("source_program_key", ""),
            canonical,
            canonical.get("site_type", ""),
        )
        == "SOURCE_PROGRAM_HOME"
    ):
        canonical["notes"] = append_note(
            canonical.get("notes", ""),
            "[RESEARCHED_UNRESOLVED_HOME_VENUE "
            f"source={source.get('source_program_key', '').strip()}/"
            f"{source.get('source_game_id', '').strip()}]",
        )

    return _retire_target_home_exception_markers_after_site_reconciliation(
        source.get("source_program_key", ""),
        canonical,
    )


def _sync_site_metadata_to_source(
    source: dict[str, str],
    canonical: dict[str, str],
    venue_names: dict[str, str],
) -> None:
    source["curated_venue_name"] = venue_names.get(canonical.get("venue_key", ""), "")
    source["city"] = canonical.get("site_city", "")
    source["state"] = canonical.get("site_state", "")

    # Reconciliation may fully resolve a row that previously carried
    # research-accounting metadata for a material site gap. Once the
    # material gap is gone, retaining an unresolved marker is misleading
    # and fails the permanent site-completeness contract.
    if not _row_gap_categories(source):
        if "site_research_status" in source:
            source["site_research_status"] = ""
        if "site_research_basis" in source:
            source["site_research_basis"] = ""


def _sync_explicit_source_site_patch_to_canonical(
    source: dict[str, str],
    canonical: dict[str, str],
    venue_map: dict[str, dict[str, str]],
    patched_fields: set[str],
    *,
    site_agreement_guaranteed: bool = False,
) -> None:
    """Propagate only explicitly Gate-1-patched source site metadata to canonical.

    NORMALIZE_SOURCE_TO_CANONICAL on site_type already establishes exact H/A/N
    agreement by construction. In that narrow path, do not re-derive agreement
    from the mutable source row after normalization; doing so can suppress the
    explicit venue/locality patch before canonical propagation.
    """

    canonical_site = canonical.get("site_type", "").strip()
    if canonical_site in {"", "UNKNOWN"}:
        return
    if (
        not site_agreement_guaranteed
        and _assertion_site_to_canonical(source, canonical) != canonical_site
    ):
        return

    registry_fields: list[str] = []
    if "curated_venue_name" in patched_fields:
        venue_name = source.get("curated_venue_name", "").strip()
        if venue_name:
            venue = ingest_school.resolve_venue_metadata(source, venue_map)
            venue_key = venue.get("venue_key", "").strip()
            venue_id = venue.get("venue_id", "").strip()
            if bool(venue_key) != bool(venue_id):
                raise WorkflowError(
                    "explicit source site patch resolved only one half of venue_key/venue_id"
                )
            if not venue_key:
                raise WorkflowError(
                    "explicit nonblank source venue patch did not resolve a registered venue identity"
                )
            canonical["venue_key"] = venue_key
            canonical["venue_id"] = venue_id
            registry_fields.extend(("venue_key", "venue_id"))
            if not ({"city", "state"} & patched_fields) and location_pair_status(
                venue.get("city", ""), venue.get("state", "")
            ) == "complete":
                canonical["site_city"] = venue["city"].strip()
                canonical["site_state"] = venue["state"].strip()
                registry_fields.extend(("site_city", "site_state"))

    if {"city", "state"} & patched_fields:
        if location_pair_status(source.get("city", ""), source.get("state", "")) != "complete":
            raise WorkflowError(
                "explicit source site locality patch must leave a complete city/state pair"
            )
        canonical["site_city"] = source["city"].strip()
        canonical["site_state"] = source["state"].strip()

    if registry_fields:
        canonical["notes"] = append_note(
            canonical.get("notes", ""),
            registry_fallback_marker(
                source.get("source_program_key", ""),
                source.get("source_game_id", ""),
                canonical["venue_key"],
                canonical_site,
                registry_fields,
            ),
        )


def _venue_maps(
    repo: Path,
    school_key: str,
    *,
    approved_plan: dict[str, Any] | None = None,
) -> tuple[dict[str, list[dict[str, str]]], dict[str, str]]:
    global_venues_by_id, _, _ = load_global_venue_reference(repo)
    target_metadata = ingest_school.load_runtime_venue_metadata_map(
        repo,
        school_key,
        repo / "schools" / school_key / "venues.csv",
        global_venues_by_id,
        sealed_plan_context=approved_plan,
        post_reconciliation_venue_relationships=True,
    )
    names_by_key: dict[str, str] = {}
    for path in sorted((repo / "schools").glob("*/venues.csv")):
        for row in read_csv(path):
            key = row.get("venue_key", "").strip()
            name = row.get("canonical_name", "").strip()
            if key and name:
                names_by_key.setdefault(key, name)
    return target_metadata, names_by_key


def _registry_fallback_marker_supported(
    canonical: dict[str, str],
    marker: dict[str, str],
    assertion: dict[str, str],
    venue_metadata: dict[str, list[dict[str, str]]],
) -> bool:
    """Return whether one marker still supports every canonical field it claims."""
    allowed_fields = {"venue_key", "venue_id", "site_city", "site_state"}
    fields = {field.strip() for field in marker.get("fields", "").split(",") if field.strip()}
    if not fields or not fields <= allowed_fields:
        return False

    site_type = canonical.get("site_type", "").strip()
    if not site_type or site_type == "UNKNOWN":
        return False
    if marker.get("site_type", "").strip() != site_type:
        return False
    if not source_site_agrees_with_canonical(assertion, canonical):
        return False

    if not assertion.get("curated_venue_name", "").strip():
        return False
    try:
        resolved = ingest_school.resolve_venue_metadata(assertion, venue_metadata)
    except ValueError:
        return False

    marker_key = marker.get("venue_key", "").strip()
    if not marker_key or resolved.get("venue_key", "").strip() != marker_key:
        return False

    if "venue_key" in fields and canonical.get("venue_key", "").strip() != marker_key:
        return False

    if "venue_id" in fields:
        resolved_id = resolved.get("venue_id", "").strip()
        if not resolved_id or canonical.get("venue_id", "").strip() != resolved_id:
            return False

    if fields & {"site_city", "site_state"}:
        if location_pair_status(
            resolved.get("city", ""), resolved.get("state", "")
        ) != "complete":
            return False
        canonical_location = (
            canonical.get("site_city", "").strip(),
            canonical.get("site_state", "").strip(),
        )
        resolved_location = (
            resolved.get("city", "").strip(),
            resolved.get("state", "").strip(),
        )
        if canonical_location != resolved_location:
            return False

    return True


def _retire_invalid_registry_fallbacks_after_site_reconciliation(
    repo: Path,
    canonical: dict[str, str],
    assertion_by_source: dict[tuple[str, str], list[dict[str, str]]],
    support_cache: dict[str, Any],
) -> int:
    """Retire only fallback markers no longer traceable after site reconciliation."""
    notes = canonical.get("notes", "")
    if not parse_registry_fallback_markers(notes):
        return 0

    game_id = canonical.get("canonical_game_id", "").strip()
    global_venues_by_id = support_cache.get("global_venues_by_id")
    if global_venues_by_id is None:
        global_venues_by_id, _, _ = load_global_venue_reference(repo)
        support_cache["global_venues_by_id"] = global_venues_by_id
    venue_metadata_by_program = support_cache.setdefault(
        "venue_metadata_by_program",
        {},
    )

    def should_retire(marker: dict[str, str]) -> bool:
        pair = (
            marker.get("source_program_key", "").strip(),
            marker.get("source_game_id", "").strip(),
        )
        linked = [
            assertion
            for assertion in assertion_by_source.get(pair, [])
            if assertion.get("canonical_game_id", "").strip() == game_id
        ]
        if len(linked) != 1:
            return True

        program = pair[0]
        if program not in venue_metadata_by_program:
            venue_path = repo / "schools" / program / "venues.csv"
            if not venue_path.exists():
                venue_metadata_by_program[program] = {}
            else:
                try:
                    venue_metadata_by_program[program] = (
                        ingest_school.load_venue_metadata_map_with_name_periods(
                            repo,
                            venue_path,
                            global_venues_by_id,
                        )
                    )
                except ValueError:
                    venue_metadata_by_program[program] = {}

        return not _registry_fallback_marker_supported(
            canonical,
            marker,
            linked[0],
            venue_metadata_by_program[program],
        )

    canonical["notes"], retired = retire_registry_fallbacks(notes, should_retire)
    return retired

def _ensure_source_research_patch_schema(
    source_fields: list[str],
    source_rows: list[dict[str, str]],
    reconciliation_items: list[dict[str, Any]],
) -> None:
    """Ensure source research-accounting patches have a durable paired schema."""

    requested = any(
        set(item.get("source_patch", {})) & set(SOURCE_RESEARCH_PATCH_FIELDS)
        for item in reconciliation_items
    )
    if not requested:
        return

    present = [
        field for field in SOURCE_RESEARCH_PATCH_FIELDS if field in source_fields
    ]
    if present and len(present) != len(SOURCE_RESEARCH_PATCH_FIELDS):
        raise WorkflowError(
            "source-games.csv must contain both site_research_status and "
            "site_research_basis when either column is present"
        )

    if not present:
        source_fields.extend(SOURCE_RESEARCH_PATCH_FIELDS)
        for row in source_rows:
            for field in SOURCE_RESEARCH_PATCH_FIELDS:
                row.setdefault(field, "")


def _apply_canonical_patch(
    canonical: dict[str, str],
    patch: dict[str, str],
    *,
    valid_venue_pairs: set[tuple[str, str]] | None = None,
) -> int:
    venue_key_requested = "venue_key" in patch
    venue_id_requested = "venue_id" in patch

    if venue_key_requested:
        proposed_key = str(patch.get("venue_key", "") or "").strip()

        # Backward-compatible clearing shorthand: an explicit blank venue_key
        # retires both halves of the canonical physical venue identity.
        if not proposed_key and not venue_id_requested:
            canonical["venue_key"] = ""
            canonical["venue_id"] = ""
            patch = {field: value for field, value in patch.items() if field != "venue_key"}
            venue_key_requested = False
        elif not venue_id_requested:
            raise WorkflowError(
                "nonblank canonical venue identity patch must provide venue_key "
                "and venue_id together"
            )

    if venue_id_requested and not venue_key_requested:
        raise WorkflowError(
            "canonical venue_id patch requires venue_key in the same payload"
        )

    if venue_key_requested and venue_id_requested:
        proposed_key = str(patch.get("venue_key", "") or "").strip()
        proposed_id = str(patch.get("venue_id", "") or "").strip()
        if bool(proposed_key) != bool(proposed_id):
            raise WorkflowError(
                "canonical venue identity patch must set or clear venue_key/venue_id together"
            )
        if (
            proposed_key
            and valid_venue_pairs is not None
            and (proposed_id, proposed_key) not in valid_venue_pairs
        ):
            raise WorkflowError(
                "canonical venue identity patch does not match the global venue registry: "
                f"{proposed_id}/{proposed_key}"
            )

    for field, value in patch.items():
        canonical[field] = value

    if bool(canonical.get("venue_key", "").strip()) != bool(
        canonical.get("venue_id", "").strip()
    ):
        raise WorkflowError(
            "canonical patch leaves only one half of venue_key/venue_id populated"
        )

    canonical["notes"], retired = retire_site_mismatched_registry_fallbacks(
        canonical.get("notes", ""),
        canonical.get("site_type", ""),
    )
    return retired



def _assertion_site_to_canonical(
    assertion: dict[str, str],
    canonical: dict[str, str],
) -> str:
    """Translate one assertion/source H/A/N value into canonical orientation."""

    source_program = assertion.get("source_program_key", "").strip()
    source_site = assertion.get("curated_site_type", "").strip().upper()

    if source_site in {"", "UNKNOWN"}:
        return "UNKNOWN"
    if source_site == "NEUTRAL":
        return "NEUTRAL"
    if source_site not in {"SOURCE_PROGRAM_HOME", "OPPONENT_HOME"}:
        return "UNKNOWN"
    if source_program not in {
        canonical.get("team_a_key", "").strip(),
        canonical.get("team_b_key", "").strip(),
    }:
        return "UNKNOWN"

    for candidate in ("TEAM_A_HOME", "TEAM_B_HOME"):
        if relative_source_site(source_program, canonical, candidate) == source_site:
            return candidate
    return "UNKNOWN"


def _decision_references_canonical_game(
    item: dict[str, Any],
    canonical_game_id: str,
) -> bool:
    """Return whether one substantive review item can select or mutate this game."""

    if item.get("canonical_game_id", "").strip() == canonical_game_id:
        return True
    canonical_value = str(item.get("canonical_value", "") or "")
    if canonical_game_id in {
        token.strip() for token in canonical_value.split(";") if token.strip()
    }:
        return True
    applies = str(item.get("applies_if_identity_decision", "") or "").strip()
    if applies == f"MATCH_CANONICAL:{canonical_game_id}":
        return True
    return any(
        str(action).strip() == f"MATCH_CANONICAL:{canonical_game_id}"
        for action in item.get("allowed_actions", [])
    )


def _validate_reciprocal_only_site_gap_provenance_rows(
    school_key: str,
    plan: dict[str, Any],
    entries: list[dict[str, Any]],
    canonical_rows: list[dict[str, str]],
    assertion_rows: list[dict[str, str]],
    source_rows: list[dict[str, str]],
    discrepancy_rows: list[dict[str, str]],
) -> list[dict[str, Any]]:
    """Validate non-substantive provenance for reciprocal-only regular-season NEUTRAL gaps.

    This capability is deliberately narrower than a historical decision. It can only
    account for already-known NEUTRAL regular-season games whose venue/locality remain
    blank, for which the target has no source assertion or exact source row and no
    substantive Gate 1 decision can select or mutate the game. The named reciprocal
    assertion must agree with the canonical H/A/N and must not itself contain the
    site evidence being declared unresolved.
    """

    if not entries:
        return []

    canonical_by_id = {
        row.get("canonical_game_id", "").strip(): row
        for row in canonical_rows
        if row.get("canonical_game_id", "").strip()
    }
    assertions_by_game: dict[str, list[dict[str, str]]] = defaultdict(list)
    for assertion in assertion_rows:
        game_id = assertion.get("canonical_game_id", "").strip()
        if game_id:
            assertions_by_game[game_id].append(assertion)

    seen_games: set[str] = set()
    normalized: list[dict[str, Any]] = []

    for raw in entries:
        allowed_keys = {
            "canonical_game_id",
            "fields",
            "reciprocal_source_program_key",
            "reciprocal_source_game_id",
            "resolution_basis",
        }
        unknown_keys = sorted(set(raw) - allowed_keys)
        if unknown_keys:
            raise WorkflowError(
                "site-gap provenance contains unsupported keys: "
                + ", ".join(unknown_keys)
            )

        game_id = str(raw.get("canonical_game_id", "") or "").strip()
        reciprocal_program = str(
            raw.get("reciprocal_source_program_key", "") or ""
        ).strip()
        reciprocal_source_id = str(
            raw.get("reciprocal_source_game_id", "") or ""
        ).strip()
        basis = str(raw.get("resolution_basis", "") or "").strip()
        fields = raw.get("fields", [])

        if not game_id or not reciprocal_program or not reciprocal_source_id or not basis:
            raise WorkflowError(
                "site-gap provenance requires canonical_game_id, reciprocal source "
                "program/game identity, and a nonblank resolution_basis"
            )
        if game_id in seen_games:
            raise WorkflowError(
                f"{game_id}: duplicate reciprocal-only site-gap provenance entry"
            )
        seen_games.add(game_id)
        if not isinstance(fields, list) or any(
            not isinstance(field, str) for field in fields
        ):
            raise WorkflowError(f"{game_id}: site-gap provenance fields must be a string array")
        normalized_fields = sorted({field.strip() for field in fields if field.strip()})
        if len(normalized_fields) != len(fields):
            raise WorkflowError(
                f"{game_id}: site-gap provenance fields must be unique and nonblank"
            )
        if set(normalized_fields) - {"venue", "location"}:
            raise WorkflowError(
                f"{game_id}: reciprocal-only site-gap provenance may account only "
                "for venue and/or location"
            )

        canonical = canonical_by_id.get(game_id)
        if canonical is None:
            raise WorkflowError(f"{game_id}: canonical game is missing")
        if school_key not in {
            canonical.get("team_a_key", "").strip(),
            canonical.get("team_b_key", "").strip(),
        }:
            raise WorkflowError(
                f"{game_id}: canonical game does not involve target {school_key}"
            )
        summary = plan.get("summary", {})
        history_start = str(summary.get("history_start_season", "") or "").strip()
        history_intervals = str(
            summary.get("history_scope_intervals", "") or ""
        ).strip()
        if not history_start:
            raise WorkflowError(
                f"{game_id}: site-gap provenance requires explicit public history scope"
            )
        if not season_is_in_scope(
            canonical.get("season_label", "").strip(),
            history_start,
            history_intervals,
        ):
            raise WorkflowError(
                f"{game_id}: reciprocal-only site-gap provenance is valid only for "
                "a canonical game inside the target's public history scope"
            )
        if canonical.get("site_type", "").strip() != "NEUTRAL":
            raise WorkflowError(
                f"{game_id}: reciprocal-only site-gap provenance requires an "
                "already-established NEUTRAL canonical site"
            )
        if canonical.get("game_type", "").strip() != "REGULAR_SEASON":
            raise WorkflowError(
                f"{game_id}: reciprocal-only site-gap provenance cannot waive "
                "NCAA or other postseason site strictness"
            )
        if canonical.get("venue_key", "").strip() or canonical.get("venue_id", "").strip():
            venue_missing = False
        else:
            venue_missing = True
        city = canonical.get("site_city", "").strip()
        state = canonical.get("site_state", "").strip()
        if bool(city) != bool(state):
            raise WorkflowError(
                f"{game_id}: partial canonical locality cannot be represented as "
                "reviewed reciprocal-only site-gap provenance"
            )
        location_missing = not city and not state
        required_fields = sorted(
            (["venue"] if venue_missing else [])
            + (["location"] if location_missing else [])
        )
        if not required_fields:
            raise WorkflowError(
                f"{game_id}: canonical game has no venue/location gap to account"
            )
        if normalized_fields != required_fields:
            raise WorkflowError(
                f"{game_id}: site-gap provenance must account for exactly the "
                f"current primitive gaps {required_fields}; got {normalized_fields}"
            )

        if any(
            _decision_references_canonical_game(item, game_id)
            for item in plan.get("decisions", [])
        ):
            raise WorkflowError(
                f"{game_id}: substantive Gate 1 decision already references this "
                "canonical game; use ordinary decision/reconciliation accounting"
            )

        game_assertions = assertions_by_game.get(game_id, [])
        target_assertions = [
            assertion for assertion in game_assertions
            if assertion.get("source_program_key", "").strip() == school_key
        ]
        if target_assertions:
            raise WorkflowError(
                f"{game_id}: target source assertion exists; use ordinary "
                "decision/source accounting"
            )

        opponent_key = (
            canonical.get("team_b_key", "").strip()
            if canonical.get("team_a_key", "").strip() == school_key
            else canonical.get("team_a_key", "").strip()
        )
        team_score = (
            canonical.get("team_a_score", "").strip()
            if canonical.get("team_a_key", "").strip() == school_key
            else canonical.get("team_b_score", "").strip()
        )
        opponent_score = (
            canonical.get("team_b_score", "").strip()
            if canonical.get("team_a_key", "").strip() == school_key
            else canonical.get("team_a_score", "").strip()
        )
        exact_target_rows = [
            row for row in source_rows
            if row.get("normalized_opponent_key", "").strip() == opponent_key
            and row.get("game_date", "").strip() == canonical.get("game_date", "").strip()
            and row.get("team_score", "").strip() == team_score
            and row.get("opponent_score", "").strip() == opponent_score
        ]
        if exact_target_rows:
            raise WorkflowError(
                f"{game_id}: exact target source row exists; use ordinary "
                "decision/source accounting"
            )

        reciprocal_assertions = [
            assertion for assertion in game_assertions
            if assertion.get("source_program_key", "").strip() != school_key
        ]
        reciprocal_matches = [
            assertion for assertion in reciprocal_assertions
            if assertion.get("source_program_key", "").strip() == reciprocal_program
            and assertion.get("source_game_id", "").strip() == reciprocal_source_id
        ]
        if len(reciprocal_matches) != 1:
            raise WorkflowError(
                f"{game_id}: expected exactly one named reciprocal assertion "
                f"{reciprocal_program}/{reciprocal_source_id}; found "
                f"{len(reciprocal_matches)}"
            )
        reciprocal = reciprocal_matches[0]
        if reciprocal.get("normalized_opponent_key", "").strip() != school_key:
            raise WorkflowError(
                f"{game_id}: named reciprocal assertion does not point back to "
                f"target {school_key}"
            )
        if _assertion_site_to_canonical(reciprocal, canonical) != "NEUTRAL":
            raise WorkflowError(
                f"{game_id}: named reciprocal assertion conflicts with canonical NEUTRAL"
            )
        reciprocal_game_type = reciprocal.get("curated_game_type", "").strip()
        if reciprocal_game_type and reciprocal_game_type != "REGULAR_SEASON":
            raise WorkflowError(
                f"{game_id}: named reciprocal assertion conflicts with canonical "
                "regular-season classification"
            )

        for assertion in reciprocal_assertions:
            assertion_site = _assertion_site_to_canonical(assertion, canonical)
            if assertion_site not in {"UNKNOWN", "NEUTRAL"}:
                raise WorkflowError(
                    f"{game_id}: materially conflicting reciprocal H/A/N assertion "
                    "prevents gap-provenance accounting"
                )
            if "venue" in normalized_fields and (
                assertion.get("curated_venue_name", "").strip()
                or assertion.get("source_venue_name", "").strip()
            ):
                raise WorkflowError(
                    f"{game_id}: reciprocal venue evidence exists and must be "
                    "reconciled rather than marked unresolved"
                )
            if "location" in normalized_fields and (
                assertion.get("city", "").strip()
                or assertion.get("state", "").strip()
            ):
                raise WorkflowError(
                    f"{game_id}: reciprocal locality evidence exists and must be "
                    "reconciled rather than marked unresolved"
                )

        existing_reviews = [
            row for row in discrepancy_rows
            if row.get("canonical_game_id", "").strip() == game_id
            and row.get("field_name", "").strip() in set(normalized_fields)
            and row.get("status", "").strip().upper() in {"UNDER_REVIEW", "RESOLVED"}
        ]
        if existing_reviews:
            raise WorkflowError(
                f"{game_id}: field-specific reconciliation provenance already exists; "
                "do not duplicate it through reciprocal-only site-gap provenance"
            )

        normalized.append(
            {
                "canonical_game_id": game_id,
                "fields": normalized_fields,
                "reciprocal_source_program_key": reciprocal_program,
                "reciprocal_source_game_id": reciprocal_source_id,
                "resolution_basis": basis,
            }
        )

    return sorted(normalized, key=lambda item: item["canonical_game_id"])


def _validate_reciprocal_only_site_gap_provenance(
    repo: Path,
    plan: dict[str, Any],
    entries: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    school_key = str(plan.get("school_key", "") or "").strip()
    if not school_key:
        raise WorkflowError("site-gap provenance requires a target school key")
    canonical_rows = read_csv(repo / "data/canonical/games.csv")
    _, assertion_rows = read_game_assertions(repo)
    source_rows = read_csv(repo / "schools" / school_key / "source-games.csv")
    discrepancy_rows = read_csv(repo / "data/reconciliation/discrepancies.csv")
    return _validate_reciprocal_only_site_gap_provenance_rows(
        school_key,
        plan,
        entries,
        canonical_rows,
        assertion_rows,
        source_rows,
        discrepancy_rows,
    )


def _discover_reciprocal_only_site_gap_provenance(
    repo: Path,
    plan: dict[str, Any],
) -> list[dict[str, Any]]:
    """Propose owner-visible provenance for the narrow reciprocal-only gap topology.

    Discovery is deterministic representation work, not historical adjudication. It
    proposes provenance only when the canonical game is already regular-season NEUTRAL,
    the target has no source assertion/exact source row or substantive decision for the
    game, all reciprocal H/A/N evidence is compatible, no usable reciprocal site field
    exists for the gap, and neither source research metadata nor an existing
    reconciliation record already accounts for it.
    """

    school_key = str(plan.get("school_key", "") or "").strip()
    if not school_key:
        return []

    canonical_rows = read_csv(repo / "data/canonical/games.csv")
    _, assertion_rows = read_game_assertions(repo)
    source_rows = read_csv(repo / "schools" / school_key / "source-games.csv")
    discrepancy_rows = read_csv(repo / "data/reconciliation/discrepancies.csv")
    assertions_by_game: dict[str, list[dict[str, str]]] = defaultdict(list)
    for assertion in assertion_rows:
        game_id = assertion.get("canonical_game_id", "").strip()
        if game_id:
            assertions_by_game[game_id].append(assertion)

    reciprocal_source_cache: dict[str, dict[str, dict[str, str]]] = {}

    def reciprocal_source_row(program: str, source_id: str) -> dict[str, str]:
        if program not in reciprocal_source_cache:
            path = repo / "schools" / program / "source-games.csv"
            rows = read_csv(path) if path.is_file() else []
            reciprocal_source_cache[program] = {
                row.get("source_game_id", "").strip(): row
                for row in rows
                if row.get("source_game_id", "").strip()
            }
        return reciprocal_source_cache[program].get(source_id, {})

    proposals: list[dict[str, Any]] = []
    for canonical in canonical_rows:
        game_id = canonical.get("canonical_game_id", "").strip()
        if not game_id or school_key not in {
            canonical.get("team_a_key", "").strip(),
            canonical.get("team_b_key", "").strip(),
        }:
            continue
        if canonical.get("site_type", "").strip() != "NEUTRAL":
            continue
        if canonical.get("game_type", "").strip() != "REGULAR_SEASON":
            continue

        venue_missing = not (
            canonical.get("venue_key", "").strip()
            or canonical.get("venue_id", "").strip()
        )
        city = canonical.get("site_city", "").strip()
        state = canonical.get("site_state", "").strip()
        if bool(city) != bool(state):
            continue
        fields = sorted(
            (["venue"] if venue_missing else [])
            + (["location"] if not city and not state else [])
        )
        if not fields:
            continue
        if any(
            _decision_references_canonical_game(item, game_id)
            for item in plan.get("decisions", [])
        ):
            continue

        game_assertions = assertions_by_game.get(game_id, [])
        if any(
            assertion.get("source_program_key", "").strip() == school_key
            for assertion in game_assertions
        ):
            continue
        reciprocals = [
            assertion
            for assertion in game_assertions
            if assertion.get("source_program_key", "").strip() != school_key
        ]
        compatible = [
            assertion
            for assertion in reciprocals
            if assertion.get("normalized_opponent_key", "").strip() == school_key
            and _assertion_site_to_canonical(assertion, canonical) == "NEUTRAL"
        ]
        if not compatible:
            continue
        if any(
            _assertion_site_to_canonical(assertion, canonical)
            not in {"UNKNOWN", "NEUTRAL"}
            for assertion in reciprocals
        ):
            continue
        if "venue" in fields and any(
            assertion.get("curated_venue_name", "").strip()
            or assertion.get("source_venue_name", "").strip()
            for assertion in reciprocals
        ):
            continue
        if "location" in fields and any(
            assertion.get("city", "").strip() or assertion.get("state", "").strip()
            for assertion in reciprocals
        ):
            continue
        if any(
            row.get("canonical_game_id", "").strip() == game_id
            and row.get("field_name", "").strip() in set(fields)
            and row.get("status", "").strip().upper() in {"UNDER_REVIEW", "RESOLVED"}
            for row in discrepancy_rows
        ):
            continue

        researched_reciprocal = False
        for assertion in compatible:
            program = assertion.get("source_program_key", "").strip()
            source_id = assertion.get("source_game_id", "").strip()
            source = reciprocal_source_row(program, source_id)
            if (
                source.get("site_research_status", "").strip().upper()
                in ALLOWED_SITE_RESEARCH_STATUSES
                and source.get("site_research_basis", "").strip()
            ):
                researched_reciprocal = True
                break
        if researched_reciprocal:
            continue

        named = sorted(
            compatible,
            key=lambda row: (
                row.get("source_program_key", "").strip(),
                row.get("source_game_id", "").strip(),
            ),
        )[0]
        entry = {
            "canonical_game_id": game_id,
            "fields": fields,
            "reciprocal_source_program_key": named.get(
                "source_program_key", ""
            ).strip(),
            "reciprocal_source_game_id": named.get("source_game_id", "").strip(),
            "resolution_basis": (
                "Non-substantive publication provenance: the established canonical "
                "regular-season H/A/N is NEUTRAL; the target has no source assertion "
                "or substantive decision for this game; accepted reciprocal evidence "
                "agrees with NEUTRAL but supplies no supported "
                + " and ".join(fields)
                + ". Preserve the surviving blank field(s) rather than infer from "
                "event text or geography."
            ),
        }
        try:
            validated = _validate_reciprocal_only_site_gap_provenance_rows(
                school_key,
                plan,
                [entry],
                canonical_rows,
                assertion_rows,
                source_rows,
                discrepancy_rows,
            )
        except WorkflowError:
            continue
        proposals.extend(validated)

    return sorted(proposals, key=lambda item: item["canonical_game_id"])


def _current_reciprocal_only_site_gap_fields(
    canonical: dict[str, str],
) -> list[str]:
    """Return the current primitive venue/location gaps, failing on partial pairs."""

    venue_key = canonical.get("venue_key", "").strip()
    venue_id = canonical.get("venue_id", "").strip()
    if bool(venue_key) != bool(venue_id):
        raise WorkflowError(
            f"{canonical.get('canonical_game_id', '')}: partial canonical venue identity "
            "cannot be represented by reciprocal-only site-gap provenance"
        )
    city = canonical.get("site_city", "").strip()
    state = canonical.get("site_state", "").strip()
    if bool(city) != bool(state):
        raise WorkflowError(
            f"{canonical.get('canonical_game_id', '')}: partial canonical locality "
            "cannot be represented by reciprocal-only site-gap provenance"
        )
    return sorted(
        (["venue"] if not venue_key and not venue_id else [])
        + (["location"] if not city and not state else [])
    )


_SITE_GAP_REVIEW_FIELDS = {
    "venue": {"venue", "venue_key", "venue_id"},
    "location": {"location", "site_city", "site_state"},
}


def _resolved_site_gap_field_has_review_provenance(
    game_id: str,
    field_name: str,
    discrepancy_rows: list[dict[str, str]],
) -> bool:
    accepted = _SITE_GAP_REVIEW_FIELDS[field_name]
    return any(
        row.get("canonical_game_id", "").strip() == game_id
        and row.get("field_name", "").strip() in accepted
        and row.get("status", "").strip().upper() == "RESOLVED"
        and bool(row.get("resolution_basis", "").strip())
        for row in discrepancy_rows
    )


def _target_assertion_supports_resolved_site_field(
    canonical: dict[str, str],
    target_assertions: list[dict[str, str]],
    field_name: str,
) -> bool:
    """Prove a post-ingest fill came from the new target assertion/registry path."""

    if field_name == "location":
        city = canonical.get("site_city", "").strip()
        state = canonical.get("site_state", "").strip()
        if city and state and any(
            assertion.get("city", "").strip() == city
            and assertion.get("state", "").strip() == state
            for assertion in target_assertions
        ):
            return True

    markers = parse_registry_fallback_markers(canonical.get("notes", ""))
    assertion_pairs = {
        (
            assertion.get("source_program_key", "").strip(),
            assertion.get("source_game_id", "").strip(),
        )
        for assertion in target_assertions
    }
    for marker in markers:
        pair = (
            marker.get("source_program_key", "").strip(),
            marker.get("source_game_id", "").strip(),
        )
        if pair not in assertion_pairs:
            continue
        marker_fields = {
            value.strip()
            for value in marker.get("fields", "").split(",")
            if value.strip()
        }
        if field_name == "venue":
            if (
                canonical.get("venue_key", "").strip()
                and canonical.get("venue_id", "").strip()
                and marker.get("venue_key", "").strip()
                == canonical.get("venue_key", "").strip()
                and {"venue_key", "venue_id"} <= marker_fields
            ):
                return True
        elif field_name == "location":
            if (
                canonical.get("site_city", "").strip()
                and canonical.get("site_state", "").strip()
                and {"site_city", "site_state"} <= marker_fields
            ):
                return True
    return False


def _target_source_site_gaps_are_ordinary_accounted(
    target_assertions: list[dict[str, str]],
    source_by_id: dict[str, dict[str, str]],
    game_id: str,
    current_fields: list[str],
    discrepancy_rows: list[dict[str, str]],
) -> bool:
    """Match implementation-site-gate ordinary target-source/review accounting."""

    if not current_fields:
        return True
    researched = any(
        (
            source_by_id.get(
                assertion.get("source_game_id", "").strip(),
                {},
            ).get("site_research_status", "").strip().upper()
            in ALLOWED_SITE_RESEARCH_STATUSES
        )
        and bool(
            source_by_id.get(
                assertion.get("source_game_id", "").strip(),
                {},
            ).get("site_research_basis", "").strip()
        )
        for assertion in target_assertions
    )
    if researched:
        return True
    return all(
        _resolved_site_gap_field_has_review_provenance(
            game_id,
            field_name,
            discrepancy_rows,
        )
        for field_name in current_fields
    )


def _materialize_reciprocal_only_site_gap_provenance_rows(
    school_key: str,
    approved: dict[str, Any],
    entries: list[dict[str, Any]],
    canonical_rows: list[dict[str, str]],
    assertion_rows: list[dict[str, str]],
    source_rows: list[dict[str, str]],
    discrepancy_rows: list[dict[str, str]],
) -> tuple[list[dict[str, Any]], Counter[str]]:
    """Normalize discovery-time provenance to the legitimate materialization state.

    The approved payload is a conservative pre-apply snapshot.  Ingestion and
    reconciliation run before this function and may legitimately resolve some or all
    primitive gaps, or may create a target assertion that moves the game out of the
    reciprocal-only topology entirely.  This function may only retire approved gaps;
    it never invents a new one and never weakens the strict discovery/approval
    validator.
    """

    canonical_by_id = {
        row.get("canonical_game_id", "").strip(): row
        for row in canonical_rows
        if row.get("canonical_game_id", "").strip()
    }
    assertions_by_game: dict[str, list[dict[str, str]]] = defaultdict(list)
    for assertion in assertion_rows:
        game_id = assertion.get("canonical_game_id", "").strip()
        if game_id:
            assertions_by_game[game_id].append(assertion)
    source_by_id = {
        row.get("source_game_id", "").strip(): row
        for row in source_rows
        if row.get("source_game_id", "").strip()
    }

    normalized: list[dict[str, Any]] = []
    counts: Counter[str] = Counter()
    for entry in entries:
        game_id = str(entry.get("canonical_game_id", "") or "").strip()
        discovery_fields_raw = entry.get("fields", [])
        if not isinstance(discovery_fields_raw, list) or any(
            not isinstance(field, str) for field in discovery_fields_raw
        ):
            raise WorkflowError(
                f"{game_id or '[unknown]'}: site-gap provenance fields must be a string array"
            )
        discovery_fields = sorted(
            {field.strip() for field in discovery_fields_raw if field.strip()}
        )
        if len(discovery_fields) != len(discovery_fields_raw):
            raise WorkflowError(
                f"{game_id or '[unknown]'}: site-gap provenance fields must be unique "
                "and nonblank"
            )
        if set(discovery_fields) - {"venue", "location"}:
            raise WorkflowError(
                f"{game_id or '[unknown]'}: reciprocal-only site-gap provenance may "
                "account only for venue and/or location"
            )

        canonical = canonical_by_id.get(game_id)
        if canonical is None:
            raise WorkflowError(f"{game_id}: canonical game is missing")
        if school_key not in {
            canonical.get("team_a_key", "").strip(),
            canonical.get("team_b_key", "").strip(),
        }:
            raise WorkflowError(
                f"{game_id}: canonical game does not involve target {school_key}"
            )
        if canonical.get("site_type", "").strip() != "NEUTRAL":
            raise WorkflowError(
                f"{game_id}: reciprocal-only site-gap provenance cannot survive "
                "a non-NEUTRAL canonical site"
            )
        if canonical.get("game_type", "").strip() != "REGULAR_SEASON":
            raise WorkflowError(
                f"{game_id}: reciprocal-only site-gap provenance cannot waive "
                "NCAA or other postseason site strictness"
            )
        summary = approved.get("summary", {})
        history_start = str(summary.get("history_start_season", "") or "").strip()
        history_intervals = str(
            summary.get("history_scope_intervals", "") or ""
        ).strip()
        if not history_start or not season_is_in_scope(
            canonical.get("season_label", "").strip(),
            history_start,
            history_intervals,
        ):
            raise WorkflowError(
                f"{game_id}: reciprocal-only site-gap provenance moved outside "
                "the target's public history scope"
            )
        if any(
            _decision_references_canonical_game(item, game_id)
            for item in approved.get("decisions", [])
        ):
            raise WorkflowError(
                f"{game_id}: substantive Gate 1 decision references this canonical "
                "game; reciprocal-only provenance may not absorb it"
            )

        current_fields = _current_reciprocal_only_site_gap_fields(canonical)
        new_fields = sorted(set(current_fields) - set(discovery_fields))
        if new_fields:
            raise WorkflowError(
                f"{game_id}: materialization introduced primitive site gaps "
                f"{new_fields} that were not in approved discovery fields "
                f"{discovery_fields}"
            )
        retired_fields = sorted(set(discovery_fields) - set(current_fields))
        game_assertions = assertions_by_game.get(game_id, [])
        target_assertions = [
            assertion
            for assertion in game_assertions
            if assertion.get("source_program_key", "").strip() == school_key
        ]

        for field_name in retired_fields:
            supported = _resolved_site_gap_field_has_review_provenance(
                game_id,
                field_name,
                discrepancy_rows,
            )
            if target_assertions:
                supported = supported or _target_assertion_supports_resolved_site_field(
                    canonical,
                    target_assertions,
                    field_name,
                )
            if not supported:
                raise WorkflowError(
                    f"{game_id}: approved discovery field {field_name!r} is now "
                    "resolved but no accepted target-assertion/registry or resolved "
                    "reconciliation provenance supports that enrichment"
                )
            counts["reciprocal_only_site_gap_fields_retired_as_resolved"] += 1

        if target_assertions:
            if not _target_source_site_gaps_are_ordinary_accounted(
                target_assertions,
                source_by_id,
                game_id,
                current_fields,
                discrepancy_rows,
            ):
                raise WorkflowError(
                    f"{game_id}: target source assertion now exists but surviving "
                    f"primitive gaps {current_fields} lack ordinary target-source "
                    "research/reconciliation accounting"
                )
            counts[
                "reciprocal_only_site_gap_entries_retired_to_target_source_accounting"
            ] += 1
            counts["reciprocal_only_site_gap_fields_retired_to_target_source_accounting"] += len(
                current_fields
            )
            continue

        if not current_fields:
            counts["reciprocal_only_site_gap_entries_retired_fully_resolved"] += 1
            continue

        adjusted = dict(entry)
        adjusted["fields"] = current_fields
        validated = _validate_reciprocal_only_site_gap_provenance_rows(
            school_key,
            approved,
            [adjusted],
            canonical_rows,
            assertion_rows,
            source_rows,
            discrepancy_rows,
        )
        if len(validated) != 1:
            raise WorkflowError(
                f"{game_id}: materialization failed to preserve one validated "
                "reciprocal-only site-gap provenance entry"
            )
        normalized.extend(validated)

    return (
        sorted(normalized, key=lambda item: item["canonical_game_id"]),
        counts,
    )


def _record_reciprocal_only_site_gap_provenance(
    school_key: str,
    approved: dict[str, Any],
    canonical_rows: list[dict[str, str]],
    assertion_rows: list[dict[str, str]],
    source_rows: list[dict[str, str]],
    discrepancy_rows: list[dict[str, str]],
) -> dict[str, int]:
    """Materialize only still-legitimate reciprocal-only site-gap provenance."""

    entries = list(approved.get("site_gap_provenance", []))
    if not entries:
        return {}

    validated, counts = _materialize_reciprocal_only_site_gap_provenance_rows(
        school_key,
        approved,
        entries,
        canonical_rows,
        assertion_rows,
        source_rows,
        discrepancy_rows,
    )
    next_number = ingest_school.next_discrepancy_number(discrepancy_rows)

    for entry in validated:
        surviving_fields = list(entry["fields"])
        field_text = " and ".join(surviving_fields)
        for field_name in surviving_fields:
            discrepancy_rows.append(
                {
                    "discrepancy_id": f"DISC-{next_number:06d}",
                    "canonical_game_id": entry["canonical_game_id"],
                    "field_name": field_name,
                    "source_a_program_key": entry["reciprocal_source_program_key"],
                    "source_a_value": "",
                    "source_b_program_key": "",
                    "source_b_value": "",
                    "canonical_value": "",
                    "status": "RESOLVED",
                    "resolution_basis": entry["resolution_basis"],
                    "notes": (
                        "Sealed non-substantive reciprocal-only site-gap provenance; "
                        "the established canonical NEUTRAL H/A/N and surviving blank "
                        f"{field_text} field(s) are intentionally preserved without "
                        "creating a target source assertion. Reciprocal source: "
                        f"{entry['reciprocal_source_program_key']}/"
                        f"{entry['reciprocal_source_game_id']}; plan "
                        f"{approved['approved_plan_hash'][:12]}."
                    ),
                }
            )
            next_number += 1
            counts["reciprocal_only_site_gap_provenance_rows_added"] += 1
        counts["reciprocal_only_site_gap_games_accounted"] += 1

    return dict(counts)

def _record_dependent_site_gap_discrepancies(
    school_key: str,
    reconciliation_items: list[dict[str, Any]],
    canonical_by_id: dict[str, dict[str, str]],
    source_by_id: dict[str, dict[str, str]],
    discrepancy_rows: list[dict[str, str]],
) -> dict[str, int]:
    """Record primitive site-field provenance behind a reviewed H/A/N conflict.

    Venue/location evidence attached to a losing site classification cannot safely
    be projected onto the retained canonical site.  The retained canonical H/A/N
    can also carry a primitive venue/location gap even when the losing source did
    not supply that dependent field.  This applies both when the owner deliberately
    leaves the H/A/N conflict unresolved and when Gate 1 affirmatively keeps the
    canonical H/A/N.  Primitive public gaps must still carry field-specific
    reconciliation provenance instead of appearing as unexplained publication loss.
    """

    counts = Counter()
    existing: dict[tuple[str, str, str], list[dict[str, str]]] = defaultdict(list)
    for row in discrepancy_rows:
        existing[
            (
                row.get("canonical_game_id", "").strip(),
                row.get("field_name", "").strip(),
                row.get("source_a_program_key", "").strip(),
            )
        ].append(row)

    next_number = ingest_school.next_discrepancy_number(discrepancy_rows)

    for item in reconciliation_items:
        if item.get("field_name") != "site_type":
            continue

        decision = item.get("decision")
        if decision not in {"LEAVE_UNRESOLVED", "KEEP_CANONICAL"}:
            continue

        game_id = item["canonical_game_id"]
        source_game_id = item["source_game_id"]
        canonical = canonical_by_id.get(game_id)
        source = source_by_id.get(source_game_id)
        if canonical is None or source is None:
            raise WorkflowError(
                f"{item['decision_id']}: cannot record dependent site provenance; "
                "canonical or source row is missing"
            )

        source_site = _assertion_site_to_canonical(source, canonical)
        canonical_site = canonical.get("site_type", "").strip()

        if source_site in {"", "UNKNOWN"}:
            continue
        if canonical_site in {"", "UNKNOWN"}:
            continue
        if source_site == canonical_site:
            continue

        candidates: list[tuple[str, str, str]] = []

        canonical_venue_blank = not (
            canonical.get("venue_key", "").strip()
            or canonical.get("venue_id", "").strip()
        )
        source_venue = source.get("curated_venue_name", "").strip()
        if canonical_venue_blank:
            candidates.append(("venue", source_venue, ""))

        source_city = source.get("city", "").strip()
        source_state = source.get("state", "").strip()
        canonical_city = canonical.get("site_city", "").strip()
        canonical_state = canonical.get("site_state", "").strip()
        if location_pair_status(canonical_city, canonical_state) != "complete":
            candidates.append(
                (
                    "location",
                    (
                        f"{source_city}, {source_state}"
                        if location_pair_status(source_city, source_state) == "complete"
                        else ""
                    ),
                    (
                        f"{canonical_city}, {canonical_state}"
                        if canonical_city or canonical_state
                        else ""
                    ),
                )
            )

        status = "UNDER_REVIEW" if decision == "LEAVE_UNRESOLVED" else "RESOLVED"
        if decision == "LEAVE_UNRESOLVED":
            note = (
                "Dependent site metadata remains unresolved because the sealed "
                "owner-approved site_type conflict preserves the canonical H/A/N "
                "while preventing unsupported venue/location projection from the "
                "losing H/A/N classification."
            )
        else:
            note = (
                "Dependent site metadata is intentionally left unresolved because "
                "the sealed owner-approved site_type reconciliation retained the "
                "canonical H/A/N classification. Unsupported venue/location values "
                "from the losing H/A/N premise are not projected onto that site."
            )

        for field_name, source_value, canonical_value in candidates:
            key = (game_id, field_name, school_key)
            matches = existing.get(key, [])
            if len(matches) > 1:
                raise WorkflowError(
                    f"{game_id}/{field_name}/{school_key}: multiple dependent "
                    "site-provenance discrepancy rows exist"
                )
            if matches:
                counts["dependent_site_gap_discrepancies_existing"] += 1
                continue

            row = {
                "discrepancy_id": f"DISC-{next_number:06d}",
                "canonical_game_id": game_id,
                "field_name": field_name,
                "source_a_program_key": school_key,
                "source_a_value": source_value,
                "source_b_program_key": "",
                "source_b_value": "",
                "canonical_value": canonical_value,
                "status": status,
                "resolution_basis": item.get("resolution_basis", ""),
                "notes": note,
            }
            discrepancy_rows.append(row)
            existing[key].append(row)
            next_number += 1
            counts["dependent_site_gap_discrepancies_added"] += 1

    return dict(counts)


def _record_reciprocal_only_canonical_site_patch_home_venue_marker(
    school_key: str,
    item: dict[str, Any],
    canonical: dict[str, str],
    assertion_rows: list[dict[str, str]],
) -> str:
    """Record provenance for an owner-reviewed reciprocal-only HOME locality patch.

    This is a provenance capability, not an H/A/N or venue inference rule.  It
    applies only after a canonical_site_patch explicitly supplies complete
    locality while leaving the physical venue unresolved.
    """

    if (
        item.get("category") != "canonical_site_patch"
        or item.get("decision") != "APPLY_CANONICAL_PATCH"
    ):
        return ""

    resolution_basis = str(item.get("resolution_basis", "") or "").strip()
    if not resolution_basis:
        raise WorkflowError(
            f"{item.get('decision_id', '')}: reciprocal-only HOME locality patch "
            "requires substantive resolution_basis"
        )

    canonical_site = canonical.get("site_type", "").strip()
    if canonical_site == "TEAM_A_HOME":
        home_program = canonical.get("team_a_key", "").strip()
    elif canonical_site == "TEAM_B_HOME":
        home_program = canonical.get("team_b_key", "").strip()
    else:
        return ""
    if home_program != school_key:
        return ""

    if canonical.get("game_type", "").strip().upper() == "NCAA_TOURNAMENT":
        return ""
    if canonical.get("venue_key", "").strip() or canonical.get("venue_id", "").strip():
        return ""

    patch = item.get("canonical_patch", {})
    if not isinstance(patch, dict):
        return ""
    patch_city = str(patch.get("site_city", "") or "").strip()
    patch_state = str(patch.get("site_state", "") or "").strip()
    if not patch_city or not patch_state:
        return ""
    if (
        str(patch.get("venue_key", "") or "").strip()
        or str(patch.get("venue_id", "") or "").strip()
    ):
        return ""

    canonical_location = (
        canonical.get("site_city", "").strip(),
        canonical.get("site_state", "").strip(),
    )
    if canonical_location != (patch_city, patch_state):
        raise WorkflowError(
            f"{item.get('decision_id', '')}: approved reciprocal-only HOME locality "
            "patch did not produce its exact canonical city/state"
        )

    game_id = canonical.get("canonical_game_id", "").strip()
    if not game_id:
        return ""
    linked = [
        assertion
        for assertion in assertion_rows
        if assertion.get("canonical_game_id", "").strip() == game_id
    ]
    if any(
        assertion.get("source_program_key", "").strip() == school_key
        for assertion in linked
    ):
        return ""

    reciprocal = [
        assertion
        for assertion in linked
        if assertion.get("source_program_key", "").strip()
        and assertion.get("source_program_key", "").strip() != school_key
        and assertion.get("normalized_opponent_key", "").strip() == school_key
    ]
    agreeing = [
        assertion
        for assertion in reciprocal
        if _assertion_site_to_canonical(assertion, canonical) == canonical_site
    ]
    if not agreeing:
        return ""
    if any(
        assertion.get("curated_venue_name", "").strip()
        for assertion in agreeing
    ):
        return ""

    reciprocal_locations = {
        (
            assertion.get("city", "").strip(),
            assertion.get("state", "").strip(),
        )
        for assertion in reciprocal
        if location_pair_status(
            assertion.get("city", ""),
            assertion.get("state", ""),
        )
        == "complete"
    }
    if reciprocal_locations and reciprocal_locations != {canonical_location}:
        return ""

    support = sorted(
        agreeing,
        key=lambda row: (
            row.get("source_program_key", "").strip(),
            row.get("source_game_id", "").strip(),
        ),
    )[0]
    reciprocal_program = support.get("source_program_key", "").strip()
    reciprocal_game_id = support.get("source_game_id", "").strip()
    if not reciprocal_program or not reciprocal_game_id:
        return ""

    marker = (
        "[RECIPROCAL_ONLY_UNRESOLVED_HOME_VENUE "
        f"target={school_key} "
        f"reciprocal={reciprocal_program}/{reciprocal_game_id}]"
    )
    old_notes = canonical.get("notes", "")
    canonical["notes"] = _append_note(old_notes, marker)
    return "existing" if canonical["notes"] == old_notes else "added"


def _record_reconciled_unresolved_home_venue_markers(
    school_key: str,
    reconciliation_items: list[dict[str, Any]],
    canonical_by_id: dict[str, dict[str, str]],
    source_by_id: dict[str, dict[str, str]],
    assertion_rows: list[dict[str, str]],
    discrepancy_rows: list[dict[str, str]],
) -> dict[str, int]:
    """Mark narrow reconciliation-backed HOME venue exceptions."""

    counts = Counter()
    for item in reconciliation_items:
        if item.get("field_name") != "site_type" or item.get("decision") == "LEAVE_UNRESOLVED":
            continue

        game_id = item["canonical_game_id"]
        source_game_id = item["source_game_id"]
        canonical = canonical_by_id.get(game_id)
        source = source_by_id.get(source_game_id)
        if canonical is None or source is None:
            raise WorkflowError(
                f"{item['decision_id']}: cannot evaluate reconciled HOME venue exception"
            )

        canonical_site = canonical.get("site_type", "").strip()
        if canonical_site == "TEAM_A_HOME":
            canonical_home_key = canonical.get("team_a_key", "").strip()
        elif canonical_site == "TEAM_B_HOME":
            canonical_home_key = canonical.get("team_b_key", "").strip()
        else:
            continue

        if canonical_home_key != school_key:
            continue
        if canonical.get("venue_key", "").strip() or canonical.get("venue_id", "").strip():
            continue
        if location_pair_status(canonical.get("site_city", ""), canonical.get("site_state", "")) != "complete":
            continue
        if canonical.get("game_type", "").strip().upper() == "NCAA_TOURNAMENT":
            continue

        source_site = _assertion_site_to_canonical(source, canonical)
        if not source_site:
            continue
        source_unknown = source_site == "UNKNOWN"

        site_reviews = [
            row
            for row in discrepancy_rows
            if row.get("canonical_game_id", "").strip() == game_id
            and row.get("field_name", "").strip() == "site_type"
            and row.get("source_a_program_key", "").strip() == school_key
        ]
        if len(site_reviews) != 1:
            continue
        site_review = site_reviews[0]
        if site_review.get("status", "").strip().upper() != "RESOLVED":
            continue
        if not site_review.get("resolution_basis", "").strip():
            continue

        agreeing = [
            assertion
            for assertion in assertion_rows
            if assertion.get("canonical_game_id", "").strip() == game_id
            and assertion.get("source_program_key", "").strip() != school_key
            and _assertion_site_to_canonical(assertion, canonical) == canonical_site
        ]
        if not agreeing:
            continue
        if any(assertion.get("curated_venue_name", "").strip() for assertion in agreeing):
            continue

        canonical_location = (
            canonical.get("site_city", "").strip(),
            canonical.get("site_state", "").strip(),
        )

        if source_site == canonical_site:
            # The sealed normalization may establish HOME and explicitly supply
            # the already-authorized researched-unresolved venue metadata.
            # Ingestion saw the original non-HOME row, so it could not emit the
            # ordinary source-backed marker. Emit it only from the final,
            # qualifying source state, never from an unresolved H/A/N decision.
            patch = item.get("source_patch", {})
            if (
                item.get("decision") != "NORMALIZE_SOURCE_TO_CANONICAL"
                or item.get("source_value") not in {
                    "TEAM_A_HOME", "TEAM_B_HOME", "NEUTRAL", "UNKNOWN",
                }
                or item.get("source_value") == canonical_site
                or source.get("source_program_key", "").strip() != school_key
                or source.get("source_game_id", "").strip() != source_game_id
                or not researched_unresolved_home_venue(source)
                or patch.get("site_research_status")
                != source.get("site_research_status")
                or patch.get("site_research_basis")
                != source.get("site_research_basis")
                or (
                    source.get("city", "").strip(),
                    source.get("state", "").strip(),
                ) != canonical_location
            ):
                continue
            all_agreeing = [
                assertion
                for assertion in assertion_rows
                if assertion.get("canonical_game_id", "").strip() == game_id
                and _assertion_site_to_canonical(assertion, canonical)
                == canonical_site
            ]
            if any(
                assertion.get("curated_venue_name", "").strip()
                or (
                    location_pair_status(
                        assertion.get("city", ""), assertion.get("state", "")
                    ) == "complete"
                    and (
                        assertion.get("city", "").strip(),
                        assertion.get("state", "").strip(),
                    ) != canonical_location
                )
                for assertion in all_agreeing
            ):
                continue
            marker = (
                "[RESEARCHED_UNRESOLVED_HOME_VENUE "
                f"source={school_key}/{source_game_id}]"
            )
            old_notes = canonical.get("notes", "")
            canonical["notes"] = _append_note(old_notes, marker)
            if canonical["notes"] == old_notes:
                counts["normalized_home_venue_markers_existing"] += 1
            else:
                counts["normalized_home_venue_markers_added"] += 1
            continue

        if source_unknown:
            if (
                source.get("site_research_status", "").strip().upper()
                != "RESEARCHED_UNRESOLVED"
                or not source.get("site_research_basis", "").strip()
            ):
                continue
            patch = item.get("canonical_patch", {})
            if (
                str(patch.get("site_city", "") or "").strip(),
                str(patch.get("site_state", "") or "").strip(),
            ) != canonical_location:
                continue
            reciprocal_locations = {
                (a.get("city", "").strip(), a.get("state", "").strip())
                for a in agreeing
                if location_pair_status(a.get("city", ""), a.get("state", "")) == "complete"
            }
            if reciprocal_locations and reciprocal_locations != {canonical_location}:
                continue
            reciprocal = sorted(
                agreeing,
                key=lambda row: (
                    row.get("source_program_key", ""),
                    row.get("source_game_id", ""),
                ),
            )[0]
            marker = (
                "[RECONCILED_UNKNOWN_SITE_HOME_VENUE "
                f"source={school_key}/{source_game_id} "
                f"reciprocal={reciprocal.get('source_program_key', '').strip()}/"
                f"{reciprocal.get('source_game_id', '').strip()}]"
            )
            old_notes = canonical.get("notes", "")
            canonical["notes"] = _append_note(old_notes, marker)
            if canonical["notes"] == old_notes:
                counts["reconciled_unknown_site_home_venue_markers_existing"] += 1
            else:
                counts["reconciled_unknown_site_home_venue_markers_added"] += 1
            continue

        location_support = [
            assertion
            for assertion in agreeing
            if location_pair_status(assertion.get("city", ""), assertion.get("state", ""))
            == "complete"
            and (
                assertion.get("city", "").strip(),
                assertion.get("state", "").strip(),
            ) == canonical_location
        ]
        if not location_support:
            continue
        reciprocal = sorted(
            location_support,
            key=lambda row: (
                row.get("source_program_key", ""),
                row.get("source_game_id", ""),
            ),
        )[0]
        marker = (
            "[RECONCILED_UNRESOLVED_HOME_VENUE "
            f"source={school_key}/{source_game_id} "
            f"reciprocal={reciprocal.get('source_program_key', '').strip()}/"
            f"{reciprocal.get('source_game_id', '').strip()}]"
        )
        old_notes = canonical.get("notes", "")
        canonical["notes"] = _append_note(old_notes, marker)
        if canonical["notes"] == old_notes:
            counts["reconciled_home_venue_markers_existing"] += 1
        else:
            counts["reconciled_home_venue_markers_added"] += 1
    return dict(counts)

def _record_reciprocal_discrepancies(
    school_key: str,
    changed_field_bases: dict[tuple[str, str], str],
    canonical_by_id: dict[str, dict[str, str]],
    assertion_rows: list[dict[str, str]],
    discrepancy_rows: list[dict[str, str]],
) -> dict[str, int]:
    # Preserve idempotence for previously onboarded sources after an owner-approved
    # canonical change. If an existing assertion now loses to the selected canonical
    # fact, the discrepancy ledger must represent that reciprocal conflict.
    counts = Counter()
    existing: dict[tuple[str, str, str], list[dict[str, str]]] = defaultdict(list)
    for row in discrepancy_rows:
        existing[
            (
                row.get("canonical_game_id", ""),
                row.get("field_name", ""),
                row.get("source_a_program_key", ""),
            )
        ].append(row)

    next_number = ingest_school.next_discrepancy_number(discrepancy_rows)

    for (game_id, field_name), resolution_basis in sorted(changed_field_bases.items()):
        canonical = canonical_by_id.get(game_id)
        if canonical is None:
            raise WorkflowError(
                f"Cannot rebalance reciprocal discrepancies: canonical game {game_id} is missing"
            )

        for assertion in assertion_rows:
            if assertion.get("canonical_game_id", "") != game_id:
                continue
            source_program = assertion.get("source_program_key", "").strip()
            if not source_program or source_program == school_key:
                continue

            conflicts = {
                candidate_field: (source_value, canonical_value)
                for candidate_field, source_value, canonical_value
                in ingest_school.discrepancy_candidates(assertion, canonical)
            }
            if field_name not in conflicts:
                continue

            source_value, canonical_value = conflicts[field_name]
            key = (game_id, field_name, source_program)
            matches = existing.get(key, [])
            if len(matches) > 1:
                raise WorkflowError(
                    f"{game_id}/{field_name}/{source_program}: multiple reciprocal "
                    "discrepancy rows exist"
                )

            if matches:
                row = matches[0]
                row["canonical_value"] = canonical_value
                row["status"] = "RESOLVED"
                row["resolution_basis"] = resolution_basis
                row["notes"] = (
                    "Reciprocal conflict resolved by the same sealed owner-approved "
                    "canonical decision; the losing source assertion remains preserved."
                )
                counts["reciprocal_discrepancies_resolved"] += 1
                continue

            row = {
                "discrepancy_id": f"DISC-{next_number:06d}",
                "canonical_game_id": game_id,
                "field_name": field_name,
                "source_a_program_key": source_program,
                "source_a_value": source_value,
                "source_b_program_key": "",
                "source_b_value": "",
                "canonical_value": canonical_value,
                "status": "RESOLVED",
                "resolution_basis": resolution_basis,
                "notes": (
                    "Reciprocal conflict recorded after a sealed owner-approved canonical "
                    "change; the losing source assertion remains preserved."
                ),
            }
            discrepancy_rows.append(row)
            existing[key].append(row)
            next_number += 1
            counts["reciprocal_discrepancies_added"] += 1

    return dict(counts)


def _reviewed_new_game_date_patch(
    item: dict[str, Any],
    source_patch: dict[str, str],
) -> str | None:
    """Validate an explicit, sealed date correction on a planned new game.

    The correction must ride either the established NCAA round-review path or
    the explicit owner-final new-game date decision. It never infers a date or
    authorizes changes to an already-canonical game.
    """
    if "game_date" not in source_patch:
        return None
    decision_id = item.get("decision_id", "")
    if (
        item.get("category") not in {"ncaa_round_patch", "new_game_date_patch"}
        or item.get("canonical_game_id")
    ):
        raise WorkflowError(
            f"{decision_id}: date patch requires a NEW_GAME owner-gated review"
        )
    original = str(item.get("source_game_date", "")).strip()
    corrected = str(source_patch["game_date"]).strip()
    try:
        old_day = dt.date.fromisoformat(original)
        new_day = dt.date.fromisoformat(corrected)
    except ValueError as exc:
        raise WorkflowError(
            f"{decision_id}: new-game date patch requires exact ISO dates"
        ) from exc
    if new_day == old_day:
        raise WorkflowError(
            f"{decision_id}: new-game date patch must change the frozen date"
        )
    season = str(item.get("season_label", "")).strip()
    match = re.fullmatch(r"(\d{4})-(\d{4})", season)
    if not match or int(match.group(2)) != int(match.group(1)) + 1:
        raise WorkflowError(
            f"{decision_id}: new-game date patch requires a valid season"
        )
    expected_year = int(match.group(1)) if new_day.month >= 7 else int(match.group(2))
    if new_day.year != expected_year:
        raise WorkflowError(
            f"{decision_id}: new-game date patch cannot change the season"
        )
    return corrected


def apply_pre_ingest_source_patches(
    repo: Path,
    approved: dict[str, Any],
) -> dict[str, int]:
    """Apply sealed source-only patches that must exist before ingestion.

    Supported populations are:
    - owner-approved H/A/N for a NEW_GAME whose authoritative preflight could
      not otherwise satisfy NCAA site safety;
    - owner-approved exact-date correction for a NEW_GAME backed by frozen
      owner-final Research authority;
    - an owner-approved adjacent-season identity match whose exact source
      season/date correction was preflight-proven; and
    - an owner-approved exact-fingerprint cross-opponent identity match whose
      opponent key/name correction was preflight-proven.

    This runs only inside the sealed disposable/apply transaction, never during
    preflight.
    """

    classification_items = [
        item
        for item in approved.get("decisions", [])
        if item.get("category") == "postseason_classification"
    ]
    site_items = [
        item
        for item in approved.get("decisions", [])
        if item.get("category") == "new_game_site_patch"
    ]
    date_items = [
        item for item in approved.get("decisions", [])
        if (
            item.get("category") == "new_game_date_patch"
            or (
                item.get("category") == "ncaa_round_patch"
                and "game_date" in item.get("source_patch", {})
            )
        )
    ]
    cross_season_identity_items = []
    cross_opponent_identity_items = []
    for item in approved.get("decisions", []):
        if item.get("category") != "identity":
            continue
        action = item.get("decision", "")
        expected_cross_season = item.get(
            "cross_season_source_patch_by_action",
            {},
        ).get(action)
        expected_cross_opponent = item.get(
            "cross_opponent_source_patch_by_action",
            {},
        ).get(action)
        if (
            expected_cross_season is not None
            and expected_cross_opponent is not None
        ):
            raise WorkflowError(
                f"{item.get('decision_id','')}: sealed identity action has "
                "conflicting pre-ingest patch modes"
            )
        if expected_cross_season is not None:
            cross_season_identity_items.append(item)
        if expected_cross_opponent is not None:
            cross_opponent_identity_items.append(item)

    if not (
        classification_items
        or site_items
        or cross_season_identity_items
        or cross_opponent_identity_items
        or date_items
    ):
        return {}

    school_key = approved["school_key"]
    source_path = repo / "schools" / school_key / "source-games.csv"
    source_fields, source_rows = read_csv_table(source_path)
    source_by_id = {
        row.get("source_game_id", "").strip(): row
        for row in source_rows
        if row.get("source_game_id", "").strip()
    }
    counts = Counter()

    # This is the ONLY place where owner-reviewed generic postseason meanings
    # may change before ingestion.  The real source and its Integration Freeze
    # baseline stay untouched until a sealed disposable/apply transaction.
    for item in classification_items:
        decision_id = item["decision_id"]
        source_id = item.get("source_game_id", "").strip()
        source = source_by_id.get(source_id)
        if source is None:
            raise WorkflowError(
                f"{decision_id}: reviewed postseason source game is missing"
            )
        game_type_challenge = bool(item.get("historical_game_type_challenge"))
        qualifier_challenge = bool(
            item.get("historical_ncaa_nonappearance_qualifier_challenge")
        )
        historical_challenge = game_type_challenge or qualifier_challenge
        try:
            challenge_source_type, challenge_target_type = historical_challenge_type_pair(item)
        except ValueError as exc:
            raise WorkflowError(f"{decision_id}: {exc}") from exc
        expected_source_type = (
            str(item.get("source_game_type", "")).strip()
            if qualifier_challenge
            else str(item.get("source_value", "")).strip()
        )
        if (source.get("curated_game_type", "").strip() != expected_source_type
                or source.get("season_label", "").strip() != item.get("season_label", "")
                or source.get("game_date", "").strip() != item.get("source_game_date", "")
                or postseason_row_fingerprint(source) != item.get("source_row_sha256", "")):
            raise WorkflowError(
                f"{decision_id}: frozen postseason source row changed before sealed apply"
            )
        if qualifier_challenge and (
            source.get("curated_postseason_round", "").strip()
            != item.get("expected_source_postseason_round", "")
        ):
            raise WorkflowError(
                f"{decision_id}: historical qualifier source round changed"
            )
        if historical_challenge:
            frozen_source = item.get("frozen_source_row")
            if (
                not isinstance(frozen_source, dict)
                or frozen_source != source
                or (
                    game_type_challenge
                    and expected_source_type != challenge_source_type
                )
                or (
                    qualifier_challenge
                    and expected_source_type != "NCAA_TOURNAMENT"
                )
            ):
                raise WorkflowError(
                    f"{decision_id}: historical challenge frozen source binding changed"
                )
        action = item.get("decision", "")
        patch = dict(item.get("source_patch", {}))
        if action == "KEEP_POSTSEASON_UNRESOLVED":
            if historical_challenge:
                raise WorkflowError(
                    f"{decision_id}: historical game-type challenge cannot be "
                    "silently left unresolved inside an approved Gate 1 packet"
                )
            if patch:
                raise WorkflowError(
                    f"{decision_id}: unresolved postseason must remain unchanged"
                )
            counts["postseason_classifications_left_unresolved"] += 1
            continue
        if action != "APPLY_POSTSEASON_CLASSIFICATION_PATCH":
            raise WorkflowError(
                f"{decision_id}: unsupported sealed postseason classification action"
            )
        canonical_patch = dict(item.get("canonical_patch", {}))
        if canonical_patch and (
            action != "APPLY_POSTSEASON_CLASSIFICATION_PATCH"
            or set(canonical_patch) != {"postseason_round"}
            or patch.get("curated_game_type") != "NCAA_TOURNAMENT"
            or not patch.get("curated_postseason_round")
            or canonical_patch["postseason_round"] != patch["curated_postseason_round"]
        ):
            raise WorkflowError(
                f"{decision_id}: sealed canonical round correction must match "
                "the owner-reviewed source NCAA classification"
            )
        desired_type = str(patch.get("curated_game_type", "")).strip()
        desired_round = str(patch.get("curated_postseason_round", "")).strip()
        if desired_type not in POSTSEASON_CLASSIFICATION_TYPES:
            raise WorkflowError(
                f"{decision_id}: invalid sealed postseason type {desired_type!r}"
            )
        if (desired_type == "NCAA_TOURNAMENT"
                and desired_round
                and desired_round not in POSTSEASON_REVIEW_NCAA_ROUNDS):
            raise WorkflowError(
                f"{decision_id}: invalid NCAA round {desired_round!r}"
            )
        if desired_type != "NCAA_TOURNAMENT" and desired_round not in {"", "Championship"}:
            raise WorkflowError(
                f"{decision_id}: invalid non-NCAA postseason round"
            )
        if set(patch) - {
            "curated_game_type", "curated_postseason_round", "curated_site_type",
        }:
            raise WorkflowError(
                f"{decision_id}: sealed classification includes forbidden source fields"
            )
        site = patch.get("curated_site_type")
        if site is not None:
            if (site not in POSTSEASON_REVIEW_SITES
                    or site == source.get("curated_site_type", "").strip()):
                raise WorkflowError(
                    f"{decision_id}: invalid or redundant historical H/A/N patch"
                )
        if game_type_challenge and patch != {
            "curated_game_type": challenge_target_type
        }:
            raise WorkflowError(
                f"{decision_id}: historical game-type challenge source delta widened"
            )
        if qualifier_challenge and patch != {
            "curated_game_type": "NCAA_TOURNAMENT",
            "curated_postseason_round": "",
        }:
            raise WorkflowError(
                f"{decision_id}: historical qualifier challenge source delta widened"
            )
        source["curated_game_type"] = desired_type
        if "curated_postseason_round" in patch:
            source["curated_postseason_round"] = desired_round
        if qualifier_challenge:
            source["notes"] = _append_note(
                source.get("notes", ""),
                NCAA_NON_APPEARANCE_QUALIFIER_MARKER,
            )
        if site is not None:
            source["curated_site_type"] = site
            counts["postseason_owner_site_patches"] += 1
        if historical_challenge:
            frozen_source = item["frozen_source_row"]
            allowed_changed_fields = (
                {"curated_game_type"}
                if game_type_challenge
                else {"curated_postseason_round", "notes"}
            )
            for field, frozen_value in frozen_source.items():
                if field in allowed_changed_fields:
                    continue
                if source.get(field, "") != frozen_value:
                    raise WorkflowError(
                        f"{decision_id}: historical challenge changed unrelated "
                        f"source field {field}"
                    )
            if game_type_challenge:
                counts["historical_game_type_challenges_applied"] += 1
            else:
                if (
                    source.get("curated_postseason_round", "").strip()
                    or NCAA_NON_APPEARANCE_QUALIFIER_MARKER
                    not in source.get("notes", "")
                ):
                    raise WorkflowError(
                        f"{decision_id}: historical qualifier semantics did not persist"
                    )
                counts[
                    "historical_ncaa_nonappearance_qualifier_challenges_applied"
                ] += 1
        else:
            source["notes"] = _append_note(
                source.get("notes", ""),
                "Owner-approved postseason source classification through sealed "
                f"decision {decision_id}; literal raw_text preserved.",
            )
        counts["postseason_classifications_applied"] += 1

    for item in site_items:
        decision_id = item["decision_id"]
        if item.get("decision") != "APPLY_SOURCE_SITE_PATCH":
            raise WorkflowError(
                f"{decision_id}: unsupported pre-ingest source decision "
                f"{item.get('decision')!r}"
            )
        source_game_id = item.get("source_game_id", "").strip()
        source = source_by_id.get(source_game_id)
        if source is None:
            raise WorkflowError(
                f"{decision_id}: source row {source_game_id!r} is missing"
            )
        current_site = source.get("curated_site_type", "").strip()
        expected_site = str(item.get("source_value", "") or "").strip()
        if current_site != expected_site:
            raise WorkflowError(
                f"{decision_id}: frozen source site changed before sealed apply; "
                f"expected {expected_site!r}, found {current_site!r}"
            )
        patch = item.get("source_patch", {})
        if set(patch) != {"curated_site_type"}:
            raise WorkflowError(
                f"{decision_id}: pre-ingest site patch must contain only "
                "curated_site_type"
            )
        desired_site = str(patch["curated_site_type"]).strip()
        allowed_sites = set(item.get("allowed_source_site_values", []))
        if (
            desired_site not in NEW_GAME_SITE_PATCH_VALUES
            or desired_site not in allowed_sites
        ):
            raise WorkflowError(
                f"{decision_id}: sealed site {desired_site!r} is not a "
                "preflight-proven viable value"
            )

        source["curated_site_type"] = desired_site
        source["notes"] = _append_note(
            source.get("notes", ""),
            "Owner-approved new-game H/A/N patch applied by sealed onboarding "
            f"decision {decision_id}; raw_text preserved.",
        )
        counts["new_game_site_patches"] += 1

    for item in date_items:
        decision_id = item["decision_id"]
        corrected = _reviewed_new_game_date_patch(item, item["source_patch"])
        source_id = str(item.get("source_game_id", "")).strip()
        source = source_by_id.get(source_id)
        if source is None:
            raise WorkflowError(
                f"{decision_id}: date-patch source game is missing"
            )
        original = str(item.get("source_game_date", "")).strip()
        if (
            source.get("source_program_key", "").strip() != school_key
            or source.get("game_date", "").strip() != original
            or source.get("season_label", "").strip()
            != str(item.get("season_label", "")).strip()
        ):
            raise WorkflowError(
                f"{decision_id}: frozen new-game date/season state changed"
            )
        if item.get("category") == "ncaa_round_patch":
            if (
                source.get("curated_game_type", "").strip() != "NCAA_TOURNAMENT"
                or source.get("curated_postseason_round", "").strip()
            ):
                raise WorkflowError(
                    f"{decision_id}: frozen new-game NCAA state changed"
                )
        elif item.get("category") == "new_game_date_patch":
            if (
                item.get("decision") != "APPLY_SOURCE_DATE_PATCH"
                or set(item.get("source_patch", {})) != {"game_date"}
                or source.get("curated_game_type", "").strip()
                != str(item.get("source_game_type", "")).strip()
            ):
                raise WorkflowError(
                    f"{decision_id}: frozen owner-final new-game date authority changed"
                )
        else:
            raise WorkflowError(
                f"{decision_id}: unsupported new-game date patch category"
            )
        # A date correction cannot silently convert a planned new game into an
        # existing same-game match. Such identity evidence requires its own gate.
        pair = ingest_school.ordered_pair(
            school_key, source.get("normalized_opponent_key", "").strip()
        )
        for canonical in read_csv(repo / "data/canonical/games.csv"):
            if (
                canonical.get("season_label", "").strip()
                == source["season_label"].strip()
                and canonical.get("game_date", "").strip() == corrected
                and (
                    canonical.get("team_a_key", "").strip(),
                    canonical.get("team_b_key", "").strip(),
                ) == pair
            ):
                raise WorkflowError(
                    f"{decision_id}: corrected date collides with an existing "
                    "canonical matchup; explicit identity review required"
                )
        source["game_date"] = corrected
        source["notes"] = _append_note(
            source.get("notes", ""),
            "[OWNER_APPROVED_NEW_GAME_DATE_PATCH "
            f"source={source_id} old={original} new={corrected} "
            f"decision={decision_id}]; raw_text preserved.",
        )
        counts["new_game_date_patches"] += 1

    canonical_by_id: dict[str, dict[str, str]] = {}
    if cross_season_identity_items or cross_opponent_identity_items:
        canonical_by_id = {
            row.get("canonical_game_id", "").strip(): row
            for row in read_csv(repo / "data/canonical/games.csv")
            if row.get("canonical_game_id", "").strip()
        }

    for item in cross_season_identity_items:
        decision_id = item["decision_id"]
        action = item.get("decision", "")
        if not action.startswith("MATCH_CANONICAL:"):
            raise WorkflowError(
                f"{decision_id}: adjacent-season source patch requires an exact "
                "MATCH_CANONICAL identity decision"
            )
        canonical_game_id = action.split(":", 1)[1]
        expected_patch = item.get(
            "cross_season_source_patch_by_action",
            {},
        ).get(action)
        patch = item.get("source_patch", {})
        if (
            not isinstance(expected_patch, dict)
            or set(expected_patch) != CROSS_SEASON_IDENTITY_PATCH_FIELDS
            or patch != expected_patch
        ):
            raise WorkflowError(
                f"{decision_id}: sealed adjacent-season source patch does not "
                "match the preflight-proven patch"
            )

        source_game_id = item.get("source_game_id", "").strip()
        source = source_by_id.get(source_game_id)
        if source is None:
            raise WorkflowError(
                f"{decision_id}: source row {source_game_id!r} is missing"
            )
        expected_frozen = item.get("source_identity_expected", {})
        for field in CROSS_SEASON_IDENTITY_PATCH_FIELDS:
            current = source.get(field, "").strip()
            expected = str(expected_frozen.get(field, "")).strip()
            if current != expected:
                raise WorkflowError(
                    f"{decision_id}: frozen source {field} changed before sealed "
                    f"apply; expected {expected!r}, found {current!r}"
                )

        canonical = canonical_by_id.get(canonical_game_id)
        if canonical is None:
            raise WorkflowError(
                f"{decision_id}: reviewed canonical game {canonical_game_id!r} "
                "is missing before sealed apply"
            )
        school = source.get("source_program_key", "").strip()
        opponent = source.get("normalized_opponent_key", "").strip()
        team_a, team_b = ingest_school.ordered_pair(school, opponent)
        if (
            canonical.get("team_a_key", "").strip(),
            canonical.get("team_b_key", "").strip(),
        ) != (team_a, team_b):
            raise WorkflowError(
                f"{decision_id}: reviewed cross-season canonical team pair drifted"
            )
        if (
            canonical.get("season_label", "").strip()
            != str(expected_patch["season_label"]).strip()
            or canonical.get("game_date", "").strip()
            != str(expected_patch["game_date"]).strip()
        ):
            raise WorkflowError(
                f"{decision_id}: reviewed cross-season canonical season/date drifted"
            )

        source["season_label"] = str(expected_patch["season_label"]).strip()
        source["game_date"] = str(expected_patch["game_date"]).strip()
        source["notes"] = _append_note(
            source.get("notes", ""),
            "Owner-approved adjacent-season identity correction applied by "
            f"sealed onboarding decision {decision_id}; raw_text preserved.",
        )
        counts["adjacent_season_identity_patches"] += 1

    for item in cross_opponent_identity_items:
        decision_id = item["decision_id"]
        action = item.get("decision", "")
        if not action.startswith("MATCH_CANONICAL:"):
            raise WorkflowError(
                f"{decision_id}: cross-opponent source patch requires an exact "
                "MATCH_CANONICAL identity decision"
            )
        canonical_game_id = action.split(":", 1)[1]
        expected_patch = item.get(
            "cross_opponent_source_patch_by_action",
            {},
        ).get(action)
        patch = item.get("source_patch", {})
        if (
            not isinstance(expected_patch, dict)
            or set(expected_patch) != CROSS_OPPONENT_IDENTITY_PATCH_FIELDS
            or patch != expected_patch
        ):
            raise WorkflowError(
                f"{decision_id}: sealed cross-opponent source patch does not "
                "match the preflight-proven patch"
            )

        source_game_id = item.get("source_game_id", "").strip()
        source = source_by_id.get(source_game_id)
        if source is None:
            raise WorkflowError(
                f"{decision_id}: source row {source_game_id!r} is missing"
            )
        expected_frozen = item.get("source_identity_expected", {})
        for field in CROSS_OPPONENT_IDENTITY_PATCH_FIELDS:
            current = source.get(field, "").strip()
            expected = str(expected_frozen.get(field, "")).strip()
            if current != expected:
                raise WorkflowError(
                    f"{decision_id}: frozen source {field} changed before sealed "
                    f"apply; expected {expected!r}, found {current!r}"
                )

        canonical = canonical_by_id.get(canonical_game_id)
        if canonical is None:
            raise WorkflowError(
                f"{decision_id}: reviewed canonical game {canonical_game_id!r} "
                "is missing before sealed apply"
            )
        school = source.get("source_program_key", "").strip()
        if canonical.get("team_a_key", "").strip() == school:
            canonical_opponent = canonical.get("team_b_key", "").strip()
            canonical_team_score = canonical.get("team_a_score", "").strip()
            canonical_opponent_score = canonical.get("team_b_score", "").strip()
        elif canonical.get("team_b_key", "").strip() == school:
            canonical_opponent = canonical.get("team_a_key", "").strip()
            canonical_team_score = canonical.get("team_b_score", "").strip()
            canonical_opponent_score = canonical.get("team_a_score", "").strip()
        else:
            raise WorkflowError(
                f"{decision_id}: reviewed cross-opponent canonical no longer "
                "contains the source program"
            )

        if canonical_opponent != str(expected_patch["normalized_opponent_key"]).strip():
            raise WorkflowError(
                f"{decision_id}: reviewed cross-opponent canonical opponent drifted"
            )
        if (
            canonical.get("season_label", "").strip()
            != source.get("season_label", "").strip()
            or canonical.get("game_date", "").strip()
            != source.get("game_date", "").strip()
            or canonical_team_score != source.get("team_score", "").strip()
            or canonical_opponent_score != source.get("opponent_score", "").strip()
        ):
            raise WorkflowError(
                f"{decision_id}: reviewed cross-opponent exact fingerprint drifted"
            )

        source["normalized_opponent_key"] = str(
            expected_patch["normalized_opponent_key"]
        ).strip()
        source["normalized_opponent_name"] = str(
            expected_patch["normalized_opponent_name"]
        ).strip()
        source["notes"] = _append_note(
            source.get("notes", ""),
            "Owner-approved exact-fingerprint opponent identity correction "
            f"applied by sealed onboarding decision {decision_id}; raw_text preserved.",
        )
        counts["cross_opponent_identity_patches"] += 1

    write_csv_preserving_format(source_path, source_fields, source_rows)
    return dict(counts)


def apply_reconciliation_decisions(
    repo: Path,
    approved: dict[str, Any],
) -> dict[str, int]:
    school_key = approved["school_key"]
    reconciliation_items = [
        item
        for item in approved.get("decisions", [])
        if item.get("category") in {
            "discrepancy",
            "canonical_site_patch",
            "correction_site_patch",
            "new_game_date_patch",
            "ncaa_round_patch",
        }
    ]
    source_consistency_items = [
        item
        for item in approved.get("decisions", [])
        if item.get("category") == "source_consistency"
    ]
    classification_items = [
        item for item in approved.get("decisions", [])
        if item.get("category") == "postseason_classification"
    ]
    literal_overtime_items = [
        item for item in approved.get("decisions", [])
        if item.get("category") == "literal_overtime_patch"
    ]
    site_gap_provenance = list(approved.get("site_gap_provenance", []))
    if (
        not reconciliation_items
        and not source_consistency_items
        and not classification_items
        and not literal_overtime_items
        and not site_gap_provenance
    ):
        return {}
    canonical_path = repo / "data/canonical/games.csv"
    assertions_path = repo / "data/evidence/game-assertions.csv"
    discrepancies_path = repo / "data/reconciliation/discrepancies.csv"
    source_path = repo / "schools" / school_key / "source-games.csv"

    venue_relationship_patch_count = (
        _apply_sealed_game_site_venue_relationship_patches(repo, approved)
    )

    canonical_fields, canonical_rows = read_csv_table(canonical_path)
    assertion_fields, assertion_rows = read_game_assertions(repo)
    discrepancy_fields, discrepancy_rows = read_csv_table(discrepancies_path)
    source_fields, source_rows = read_csv_table(source_path)
    _ensure_source_research_patch_schema(
        source_fields,
        source_rows,
        reconciliation_items,
    )
    canonical_by_id = {row["canonical_game_id"]: row for row in canonical_rows}
    source_by_id = {row["source_game_id"]: row for row in source_rows}
    assertion_by_source: dict[tuple[str, str], list[dict[str, str]]] = defaultdict(list)
    for row in assertion_rows:
        assertion_by_source[(row.get("source_program_key", ""), row.get("source_game_id", ""))].append(row)

    discrepancy_index: dict[tuple[str, str, str], list[dict[str, str]]] = defaultdict(list)
    for row in discrepancy_rows:
        discrepancy_index[
            (
                row.get("canonical_game_id", ""),
                row.get("field_name", ""),
                row.get("source_a_program_key", ""),
            )
        ].append(row)

    target_venue_metadata: dict[str, dict[str, str]] | None = None
    venue_names: dict[str, str] | None = None
    global_venue_pairs: set[tuple[str, str]] | None = None
    registry_fallback_support_cache: dict[str, Any] = {
        "global_venues_by_id": None,
        "venue_metadata_by_program": {},
    }
    counts = Counter()
    if venue_relationship_patch_count:
        counts["venue_relationship_patches"] = venue_relationship_patch_count
    changed_field_bases: dict[tuple[str, str], str] = {}
    touched_canonical_ids: set[str] = set()
    touched_source_ids: set[str] = set()
    classification_by_source: dict[str, str] = {}
    for item in classification_items:
        if item.get("decision") != "APPLY_POSTSEASON_CLASSIFICATION_PATCH":
            continue
        source_id = item["source_game_id"]
        source = source_by_id.get(source_id)
        assertions = assertion_by_source.get((school_key, source_id), [])
        if source is None or len(assertions) != 1:
            raise WorkflowError(
                f"{item['decision_id']}: classification requires one ingested target assertion"
            )
        assertion = assertions[0]
        game_id = assertion["canonical_game_id"]
        expected_game_id = item.get("canonical_game_id", "")
        if expected_game_id and game_id != expected_game_id:
            raise WorkflowError(
                f"{item['decision_id']}: source game identity changed after planning"
            )
        canonical = canonical_by_id.get(game_id)
        if canonical is None:
            raise WorkflowError(
                f"{item['decision_id']}: classified canonical game is missing"
            )
        desired = str(item["source_patch"]["curated_game_type"])
        if (source.get("curated_game_type") != desired
                or assertion.get("curated_game_type") != desired):
            raise WorkflowError(
                f"{item['decision_id']}: sealed pre-ingest source classification did not persist"
            )
        game_type_challenge = bool(item.get("historical_game_type_challenge"))
        qualifier_challenge = bool(
            item.get("historical_ncaa_nonappearance_qualifier_challenge")
        )
        if game_type_challenge or qualifier_challenge:
            frozen_source = item.get("frozen_source_row") or {}
            allowed_changed_fields = (
                {"curated_game_type"}
                if game_type_challenge
                else {"curated_postseason_round", "notes"}
            )
            for field, frozen_value in frozen_source.items():
                if field in allowed_changed_fields:
                    continue
                if source.get(field, "") != frozen_value:
                    raise WorkflowError(
                        f"{item['decision_id']}: historical challenge changed "
                        f"unrelated source field {field}"
                    )
            expected_identity = item.get("expected_canonical_identity") or {}
            actual_identity = {
                field: canonical.get(field, "")
                for field in HISTORICAL_CHALLENGE_CANONICAL_IDENTITY_FIELDS
            }
            if actual_identity != expected_identity:
                raise WorkflowError(
                    f"{item['decision_id']}: historical challenge canonical identity "
                    "changed after ingestion"
                )
            try:
                _, challenge_target_type = historical_challenge_type_pair(item)
            except ValueError as exc:
                raise WorkflowError(f"{item['decision_id']}: {exc}") from exc
            if canonical.get("game_type", "").strip() != challenge_target_type:
                raise WorkflowError(
                    f"{item['decision_id']}: historical challenge canonical game type "
                    "did not persist through ingestion"
                )
            if canonical.get("postseason_round", "").strip():
                raise WorkflowError(
                    f"{item['decision_id']}: historical challenge inferred an "
                    "unauthorized postseason round"
                )
            if qualifier_challenge:
                if (
                    source.get("curated_postseason_round", "").strip()
                    or assertion.get("curated_postseason_round", "").strip()
                    or NCAA_NON_APPEARANCE_QUALIFIER_MARKER
                    not in source.get("notes", "")
                    or NCAA_NON_APPEARANCE_QUALIFIER_MARKER
                    not in canonical.get("notes", "")
                ):
                    raise WorkflowError(
                        f"{item['decision_id']}: historical qualifier marker/round "
                        "did not persist through ingestion"
                    )
        classification_by_source[source_id] = desired
        previous_type = canonical.get("game_type", "").strip()
        if previous_type == "POSTSEASON":
            canonical["game_type"] = desired
            changed_field_bases[(game_id, "game_type")] = item["resolution_basis"]
            counts["postseason_canonical_types_enriched"] += 1
        elif previous_type != desired:
            if not any(
                review.get("category") == "discrepancy"
                and review.get("source_game_id") == source_id
                and review.get("field_name") == "game_type"
                for review in reconciliation_items
            ):
                raise WorkflowError(
                    f"{item['decision_id']}: a conflicting non-generic canonical game "
                    "type requires its own explicit Gate 1 discrepancy decision"
                )
        patch_round = item["source_patch"].get("curated_postseason_round")
        canonical_patch = dict(item.get("canonical_patch", {}))
        if patch_round:
            old_round = canonical.get("postseason_round", "").strip()
            if old_round and old_round != patch_round:
                if (
                    canonical_patch != {"postseason_round": patch_round}
                    or previous_type != "NCAA_TOURNAMENT"
                    or desired != "NCAA_TOURNAMENT"
                ):
                    raise WorkflowError(
                        f"{item['decision_id']}: cannot overwrite established "
                        "canonical postseason round without an exact owner-reviewed patch"
                    )
                canonical["notes"] = _append_note(
                    canonical.get("notes", ""),
                    "Owner-approved established NCAA round correction "
                    f"{old_round!r} -> {patch_round!r}; "
                    f"decision={item['decision_id']}; "
                    f"plan={approved['approved_plan_hash'][:12]}.",
                )
                changed_field_bases[(game_id, "postseason_round")] = item["resolution_basis"]
                counts["postseason_canonical_rounds_corrected"] += 1
            elif canonical_patch:
                raise WorkflowError(
                    f"{item['decision_id']}: redundant canonical postseason round correction"
                )
            else:
                counts["postseason_canonical_rounds_enriched"] += 1
            canonical["postseason_round"] = patch_round
        elif canonical_patch:
            raise WorkflowError(
                f"{item['decision_id']}: canonical round correction requires a source NCAA round"
            )
        touched_canonical_ids.add(game_id)
        touched_source_ids.add(source_id)

    # Reconciliation discrepancies are stored at the source-program level, while
    # the sealed review is source-row specific. Multiple historical source rows
    # may therefore map to one real canonical game and share one aggregate
    # discrepancy row. Validate those source assertions independently and require
    # their sealed decisions to converge before applying any order-sensitive
    # canonical mutation.
    shared_discrepancy_items: dict[
        tuple[str, str, str], list[dict[str, Any]]
    ] = defaultdict(list)
    for item in reconciliation_items:
        if item.get("category") != "discrepancy":
            continue
        shared_discrepancy_items[
            (
                item.get("canonical_game_id", "").strip(),
                item.get("field_name", "").strip(),
                school_key,
            )
        ].append(item)

    shared_discrepancy_source_values: dict[
        tuple[str, str, str], set[str]
    ] = {}
    shared_discrepancy_status: dict[tuple[str, str, str], str] = {}
    shared_discrepancy_basis: dict[tuple[str, str, str], str] = {}
    for key, grouped_items in shared_discrepancy_items.items():
        if len(grouped_items) == 1:
            item = grouped_items[0]
            classified_value = (
                classification_by_source.get(item.get("source_game_id", ""), "")
                if item.get("field_name") == "game_type"
                else ""
            )
            shared_discrepancy_source_values[key] = {
                classified_value or str(item.get("source_value", ""))
            }
            shared_discrepancy_status[key] = (
                "UNDER_REVIEW"
                if item.get("decision") == "LEAVE_UNRESOLVED"
                else "RESOLVED"
            )
            shared_discrepancy_basis[key] = str(
                item.get("resolution_basis", "")
            )
            continue

        final_values: set[str] = set()
        source_values: set[str] = set()
        for grouped_item in grouped_items:
            grouped_source_id = grouped_item.get("source_game_id", "")
            classified_value = (
                classification_by_source.get(grouped_source_id, "")
                if grouped_item.get("field_name") == "game_type"
                else ""
            )
            effective_source_value = classified_value or str(
                grouped_item.get("source_value", "")
            )
            source_values.add(effective_source_value)
            decision = grouped_item.get("decision", "")
            final_value = (
                effective_source_value
                if decision == "USE_SOURCE"
                else str(grouped_item.get("canonical_value", ""))
            )
            canonical_patch = grouped_item.get("canonical_patch", {})
            if grouped_item.get("field_name") in canonical_patch:
                final_value = str(
                    canonical_patch[grouped_item["field_name"]]
                )
            final_values.add(final_value)

        if len(final_values) != 1:
            decision_ids = ", ".join(
                sorted(
                    str(grouped_item.get("decision_id", ""))
                    for grouped_item in grouped_items
                )
            )
            raise WorkflowError(
                f"{key[0]}/{key[1]}/{key[2]}: multiple source assertions for one "
                "canonical discrepancy must converge on one final canonical value; "
                f"decisions={decision_ids}"
            )

        shared_discrepancy_source_values[key] = source_values
        shared_discrepancy_status[key] = (
            "UNDER_REVIEW"
            if any(
                grouped_item.get("decision") == "LEAVE_UNRESOLVED"
                for grouped_item in grouped_items
            )
            else "RESOLVED"
        )
        shared_discrepancy_basis[key] = " | ".join(
            f"{grouped_item.get('source_game_id', '')}: "
            f"{grouped_item.get('resolution_basis', '')}"
            for grouped_item in sorted(
                grouped_items,
                key=lambda grouped_item: (
                    grouped_item.get("source_game_id", ""),
                    grouped_item.get("decision_id", ""),
                ),
            )
        )

    # Score application derives the winner as a dependent field. For a sealed,
    # compatible pair, consume the explicit winner review before the score
    # review so both original assertion checks still execute. Never bypass
    # either check or reorder a pair carrying additional field patches.
    paired_winner_reviews = {}
    for item in reconciliation_items:
        if (item.get("category") == "discrepancy"
                and item.get("field_name") == "result_winner_team_key"):
            key = (item.get("source_game_id"), item.get("canonical_game_id"))
            paired_winner_reviews.setdefault(key, []).append(item)
    moved_winners = set()
    ordered_reconciliation = []
    for item in reconciliation_items:
        key = (item.get("source_game_id"), item.get("canonical_game_id"))
        if (item.get("category") == "discrepancy"
                and item.get("field_name") == "score"
                and item.get("decision") in {"USE_SOURCE", "NORMALIZE_SOURCE_TO_CANONICAL"}):
            winners = paired_winner_reviews.get(key, [])
            if len(winners) == 1:
                winner = winners[0]
                canonical = canonical_by_id.get(key[1], {})
                def score_winner(value):
                    parts = value.split("-")
                    if len(parts) != 2 or not all(v.isdigit() for v in parts):
                        return None
                    a, b = map(int, parts)
                    return canonical.get("team_a_key") if a > b else canonical.get("team_b_key") if b > a else ""
                if (winner.get("decision") == item.get("decision")
                        and not any(row.get(field) for row in (item, winner)
                                    for field in ("source_patch", "canonical_patch", "venue_relationship_patch"))
                        and score_winner(item.get("source_value", "")) == winner.get("source_value")
                        and score_winner(item.get("canonical_value", "")) == winner.get("canonical_value")
                        and winner["decision_id"] not in moved_winners
                        and winner not in ordered_reconciliation):
                    ordered_reconciliation.append(winner)
                    moved_winners.add(winner["decision_id"])
        if item["decision_id"] not in moved_winners:
            ordered_reconciliation.append(item)

    for item in ordered_reconciliation:
        game_id = item.get("canonical_game_id", "").strip()

        if item.get("category") == "new_game_date_patch":
            source_game_id = item["source_game_id"]
            source = source_by_id.get(source_game_id)
            assertions = assertion_by_source.get((school_key, source_game_id), [])
            if source is None:
                raise WorkflowError(
                    f"{item['decision_id']}: new-game date source row is missing after ingestion"
                )
            if len(assertions) != 1:
                raise WorkflowError(
                    f"{item['decision_id']}: expected one target assertion after ingestion; "
                    f"found {len(assertions)}"
                )
            assertion = assertions[0]
            actual_game_id = assertion.get("canonical_game_id", "").strip()
            canonical = canonical_by_id.get(actual_game_id)
            if canonical is None:
                raise WorkflowError(
                    f"{item['decision_id']}: ingested new-game date canonical row is missing"
                )
            corrected = _reviewed_new_game_date_patch(
                item,
                item.get("source_patch", {}),
            )
            if not (
                source.get("game_date", "").strip() == corrected
                and assertion.get("game_date", "").strip() == corrected
                and canonical.get("game_date", "").strip() == corrected
                and source.get("season_label", "").strip()
                == str(item.get("season_label", "")).strip()
                and canonical.get("season_label", "").strip()
                == str(item.get("season_label", "")).strip()
            ):
                raise WorkflowError(
                    f"{item['decision_id']}: owner-final new-game date did not "
                    "persist through ingestion"
                )
            canonical["notes"] = _append_note(
                canonical.get("notes", ""),
                "[OWNER_APPROVED_NEW_GAME_DATE_PATCH "
                f"school={school_key} source={source_game_id} "
                f"old={item['source_game_date']} new={corrected} "
                f"authority={item.get('owner_final_directive_sha256','')[:12]} "
                f"decision={item['decision_id']} "
                f"plan={approved['approved_plan_hash'][:12]}]",
            )
            counts["new_game_dates_verified"] += 1
            touched_canonical_ids.add(actual_game_id)
            touched_source_ids.add(source_game_id)
            continue

        if item.get("category") == "ncaa_round_patch":
            source_game_id = item["source_game_id"]
            source = source_by_id.get(source_game_id)
            assertions = assertion_by_source.get((school_key, source_game_id), [])
            if source is None:
                raise WorkflowError(
                    f"{item['decision_id']}: NCAA round source row is missing after ingestion"
                )
            if len(assertions) != 1:
                raise WorkflowError(
                    f"{item['decision_id']}: expected one target assertion after ingestion; "
                    f"found {len(assertions)}"
                )
            assertion = assertions[0]
            actual_game_id = assertion.get("canonical_game_id", "").strip()
            planned_game_id = item.get("canonical_game_id", "").strip()
            if planned_game_id and planned_game_id != actual_game_id:
                raise WorkflowError(
                    f"{item['decision_id']}: canonical identity changed after Gate 1 planning"
                )
            canonical = canonical_by_id.get(actual_game_id)
            if canonical is None:
                raise WorkflowError(
                    f"{item['decision_id']}: ingested canonical game is missing"
                )
            if (
                source.get("curated_game_type", "").strip() != "NCAA_TOURNAMENT"
                or canonical.get("game_type", "").strip() != "NCAA_TOURNAMENT"
            ):
                raise WorkflowError(
                    f"{item['decision_id']}: NCAA round patch requires NCAA Tournament game type"
                )

            decision = item["decision"]
            canonical_patch = item.get("canonical_patch", {})
            source_patch = item.get("source_patch", {})
            if "game_date" in source_patch:
                corrected = _reviewed_new_game_date_patch(item, source_patch)
                if not (
                    source.get("game_date", "").strip() == corrected
                    and assertion.get("game_date", "").strip() == corrected
                    and canonical.get("game_date", "").strip() == corrected
                ):
                    raise WorkflowError(
                        f"{item['decision_id']}: owner-approved new-game date "
                        "did not persist through ingestion"
                    )
                canonical["notes"] = _append_note(
                    canonical.get("notes", ""),
                    "[OWNER_APPROVED_NEW_GAME_DATE_PATCH "
                    f"school={school_key} source={source_game_id} "
                    f"old={item['source_game_date']} new={corrected} "
                    f"decision={item['decision_id']} "
                    f"plan={approved['approved_plan_hash'][:12]}]",
                )
                counts["new_game_dates_verified"] += 1
            if decision == "APPLY_NCAA_ROUND_PATCH":
                desired = str(canonical_patch.get("postseason_round", "")).strip()
                source_desired = str(
                    source_patch.get("curated_postseason_round", "")
                ).strip()
                if desired != source_desired or desired not in NCAA_ROUND_PATCH_VALUES:
                    raise WorkflowError(
                        f"{item['decision_id']}: invalid sealed NCAA round patch"
                    )
                current_values = {
                    "source": source.get("curated_postseason_round", "").strip(),
                    "assertion": assertion.get("curated_postseason_round", "").strip(),
                    "canonical": canonical.get("postseason_round", "").strip(),
                }
                conflicts = {
                    label: value
                    for label, value in current_values.items()
                    if value and value != desired
                }
                if conflicts:
                    raise WorkflowError(
                        f"{item['decision_id']}: refuses to overwrite established NCAA "
                        f"round metadata: {conflicts}"
                    )
                source["curated_postseason_round"] = desired
                assertion["curated_postseason_round"] = desired
                canonical["postseason_round"] = desired
                source["notes"] = _append_note(
                    source.get("notes", ""),
                    "Owner-approved NCAA round enrichment; raw_text preserved.",
                )
                canonical["notes"] = _append_note(
                    canonical.get("notes", ""),
                    "[OWNER_APPROVED_NCAA_ROUND_PATCH "
                    f"school={school_key} source={source_game_id} "
                    f"decision={item['decision_id']} "
                    f"plan={approved['approved_plan_hash'][:12]}]",
                )
                counts["ncaa_round_patches"] += 1
            elif decision == "LEAVE_UNRESOLVED":
                if canonical_patch or set(source_patch) - {"game_date"}:
                    raise WorkflowError(
                        f"{item['decision_id']}: unresolved NCAA round may not "
                        "carry a round patch"
                    )
                counts["ncaa_rounds_left_unresolved"] += 1
            else:
                raise WorkflowError(
                    f"{item['decision_id']}: unsupported NCAA round decision {decision}"
                )
            touched_canonical_ids.add(actual_game_id)
            touched_source_ids.add(source_game_id)
            continue

        canonical = canonical_by_id.get(game_id)
        if canonical is None:
            raise WorkflowError(
                f"{item['decision_id']}: canonical row is missing after ingestion"
            )

        if item.get("category") == "correction_site_patch":
            source_id = item.get("source_game_id", "").strip()
            source = source_by_id.get(source_id)
            linked = assertion_by_source.get((school_key, source_id), [])
            if source is None or len(linked) != 1:
                raise WorkflowError(
                    f"{item['decision_id']}: missing correction source/assertion"
                )
            if linked[0].get("canonical_game_id") != game_id:
                raise WorkflowError(
                    f"{item['decision_id']}: canonical identity changed"
                )
            context = _correction_assertion_reconciliation_context(repo, school_key)
            if context is None or source_id not in context["correction_source_game_ids"]:
                raise WorkflowError(
                    f"{item['decision_id']}: correction freeze authority missing"
                )
            post = context["post_rows"].get(source_id, {})
            if any(source.get(f, "") != str(post.get(f, ""))
                   for f in context["fields"]):
                raise WorkflowError(
                    f"{item['decision_id']}: frozen source semantic drift"
                )
            drift = assertion_drift(source, linked[0])
            if drift and not _is_authorized_correction_assertion_drift(
                context, source, linked[0], drift
            ):
                raise WorkflowError(
                    f"{item['decision_id']}: unapproved global assertion drift"
                )
            old = {
                key: canonical.get(key, "").strip()
                for key in CORRECTION_SITE_PATCH_FIELDS
            }
            expected_before_ingest = item.get("canonical_site_expected")
            safe_ingest_locality_fill = (
                isinstance(expected_before_ingest, dict)
                and _verified_correction_ingest_locality_enrichment(
                    source, expected_before_ingest, old
                )
            )
            if old != expected_before_ingest and not safe_ingest_locality_fill:
                raise WorkflowError(
                    f"{item['decision_id']}: canonical site drifted since review"
                )
            patch = dict(item.get("canonical_patch", {}))
            if (
                item.get("decision") != "APPLY_CANONICAL_PATCH"
                or set(patch) != CORRECTION_SITE_PATCH_FIELDS
                or item.get("source_patch")
                or (patch == old and not safe_ingest_locality_fill)
            ):
                raise WorkflowError(
                    f"{item['decision_id']}: invalid or empty correction patch"
                )
            if patch["site_type"] not in {
                "TEAM_A_HOME", "TEAM_B_HOME", "NEUTRAL",
            }:
                raise WorkflowError(f"{item['decision_id']}: invalid H/A/N")
            if bool(patch["site_city"]) != bool(patch["site_state"]):
                raise WorkflowError(f"{item['decision_id']}: partial site location")
            if bool(patch["venue_key"]) != bool(patch["venue_id"]):
                raise WorkflowError(f"{item['decision_id']}: partial venue pair")
            global_venues = read_csv(repo / "data/reference/venues.csv")
            global_pairs = {
                (v.get("venue_id", "").strip(), v.get("venue_key", "").strip()): v
                for v in global_venues
            }
            if patch["venue_id"]:
                venue = global_pairs.get((patch["venue_id"], patch["venue_key"]))
                if venue is None:
                    raise WorkflowError(
                        f"{item['decision_id']}: venue not globally registered"
                    )
                if (
                    venue.get("city", "").strip() != patch["site_city"]
                    or venue.get("state", "").strip() != patch["site_state"]
                ):
                    raise WorkflowError(
                        f"{item['decision_id']}: venue geography mismatch"
                    )
            if old["venue_id"] and not patch["venue_id"]:
                raise WorkflowError(
                    f"{item['decision_id']}: established canonical venue cannot be erased "
                    "by a blank correction venue"
                )
            set_canonical_field(canonical, "site_type", patch["site_type"])
            counts["registry_fallbacks_retired"] += _apply_canonical_patch(
                canonical,
                {key: value for key, value in patch.items() if key != "site_type"},
                valid_venue_pairs=set(global_pairs),
            )
            # Preserve frozen source notes, including any superseded historical
            # proposal, and append the sealed owner-approved canonical outcome.
            # Only explanatory notes change here: source H/A/N and raw text do not.
            supersession_note = (
                "OWNER GATE 1 SUPERSEDING CANONICAL SITE: "
                f"site_type={patch['site_type']}; "
                f"home={canonical.get('designated_home_team_key', '') or '[neutral]'}; "
                f"venue_id={patch['venue_id'] or '[unresolved]'}; "
                f"venue_key={patch['venue_key'] or '[unresolved]'}; "
                f"locality={patch['site_city']}, {patch['site_state']}; "
                f"basis={item['resolution_basis']}; "
                "any contradictory earlier owner-approval claim in preserved notes "
                "is superseded; source H/A/N and raw_text remain unchanged; "
                f"decision={item['decision_id']}."
            )
            source["notes"] = _append_note(source.get("notes", ""), supersession_note)
            for field in SOURCE_ASSERTION_COPY_FIELDS:
                linked[0][field] = source.get(field, "")
            for discrepancy in discrepancy_rows:
                if (
                    discrepancy.get("canonical_game_id") == game_id
                    and discrepancy.get("field_name") == "site_type"
                ):
                    previous = (
                        f"Prior canonical={discrepancy.get('canonical_value', '')}; "
                        f"prior basis={discrepancy.get('resolution_basis', '')}"
                    )
                    discrepancy["canonical_value"] = patch["site_type"]
                    discrepancy["status"] = "RESOLVED"
                    discrepancy["resolution_basis"] = item["resolution_basis"]
                    discrepancy["notes"] = _append_note(
                        discrepancy.get("notes", ""),
                        f"{previous}; corrected under {item['decision_id']}",
                    )
            if old["site_type"] != patch["site_type"]:
                changed_field_bases[(game_id, "site_type")] = item["resolution_basis"]
            canonical["notes"] = _append_note(
                canonical.get("notes", ""),
                f"[OWNER_APPROVED_CORRECTION_SITE_PATCH school={school_key} "
                f"source={source_id} decision={item['decision_id']} "
                f"plan={approved['approved_plan_hash'][:12]}]",
            )
            touched_canonical_ids.add(game_id)
            touched_source_ids.add(source_id)
            counts["correction_site_patches"] += 1
            continue

        if item.get("category") == "canonical_site_patch":
            if item["decision"] == "NOT_APPLICABLE":
                if not item.get("conditional_identity_source_game_ids"):
                    raise WorkflowError(
                        f"{item['decision_id']}: unconditioned site patch cannot be NOT_APPLICABLE"
                    )
                counts["conditional_canonical_site_not_applicable"] += 1
                continue
            touched_canonical_ids.add(game_id)
            decision = item["decision"]
            canonical_patch = item.get("canonical_patch", {})
            if decision == "APPLY_CANONICAL_PATCH":
                forbidden_site_fields = sorted(
                    set(canonical_patch) - CANONICAL_SITE_PATCH_FIELDS
                )
                if forbidden_site_fields:
                    raise WorkflowError(
                        f"{item['decision_id']}: forbidden canonical-only site fields: "
                        + ", ".join(forbidden_site_fields)
                    )
                if (
                    str(canonical_patch.get("venue_key", "") or "").strip()
                    or str(canonical_patch.get("venue_id", "") or "").strip()
                ):
                    if global_venue_pairs is None:
                        global_venue_pairs = {
                            (
                                row.get("venue_id", "").strip(),
                                row.get("venue_key", "").strip(),
                            )
                            for row in read_csv(repo / "data/reference/venues.csv")
                            if row.get("venue_id", "").strip()
                            and row.get("venue_key", "").strip()
                        }
                counts["registry_fallbacks_retired"] += _apply_canonical_patch(
                    canonical,
                    canonical_patch,
                    valid_venue_pairs=global_venue_pairs,
                )
                counts["registry_fallbacks_retired"] += (
                    _retire_invalid_registry_fallbacks_after_site_reconciliation(
                        repo,
                        canonical,
                        assertion_by_source,
                        registry_fallback_support_cache,
                    )
                )
                marker_status = (
                    _record_reciprocal_only_canonical_site_patch_home_venue_marker(
                        school_key,
                        item,
                        canonical,
                        assertion_rows,
                    )
                )
                if marker_status:
                    counts[
                        "reciprocal_only_site_patch_home_venue_markers_"
                        + marker_status
                    ] += 1
                canonical["notes"] = _append_note(
                    canonical.get("notes", ""),
                    "[OWNER_APPROVED_CANONICAL_SITE_PATCH "
                    f"school={school_key} decision={item['decision_id']} "
                    f"plan={approved['approved_plan_hash'][:12]}]",
                )
                counts["canonical_site_patches"] += 1
            elif decision == "LEAVE_UNRESOLVED":
                if canonical_patch:
                    raise WorkflowError(
                        f"{item['decision_id']}: unresolved canonical site decision "
                        "may not carry a patch"
                    )
                counts["canonical_site_left_unresolved"] += 1
            else:
                raise WorkflowError(
                    f"{item['decision_id']}: unsupported canonical site decision {decision}"
                )
            continue

        field_name = item["field_name"]
        source_game_id = item["source_game_id"]
        source = source_by_id.get(source_game_id)
        assertions = assertion_by_source.get((school_key, source_game_id), [])
        discrepancy_matches = discrepancy_index.get((game_id, field_name, school_key), [])
        classified_type = (
            classification_by_source.get(source_game_id, "")
            if field_name == "game_type" else ""
        )
        if classified_type:
            if item.get("source_value") != "POSTSEASON":
                raise WorkflowError(
                    f"{item['decision_id']}: classification overlaps an unrelated game-type review"
                )
            if source is None or source.get("curated_game_type") != classified_type:
                raise WorkflowError(
                    f"{item['decision_id']}: classified source disagrees with sealed review"
                )
            if not discrepancy_matches and canonical_field_value(
                canonical, field_name,
            ) == classified_type:
                counts["postseason_prior_discrepancies_satisfied"] += 1
                continue
        if source is None:
            raise WorkflowError(f"{item['decision_id']}: source row is missing after ingestion")
        touched_canonical_ids.add(game_id)
        touched_source_ids.add(source_game_id)
        if len(assertions) != 1:
            raise WorkflowError(f"{item['decision_id']}: expected one target assertion; found {len(assertions)}")
        if len(discrepancy_matches) != 1:
            raise WorkflowError(f"{item['decision_id']}: expected one discrepancy; found {len(discrepancy_matches)}")
        assertion = assertions[0]
        discrepancy = discrepancy_matches[0]
        effective_source_value = classified_type or item.get("source_value", "")
        assertion_source_value = _assertion_value(
            assertion,
            canonical,
            field_name,
        )
        if assertion_source_value != effective_source_value:
            raise WorkflowError(
                f"{item['decision_id']}: ingested source assertion value changed"
            )

        discrepancy_key = (game_id, field_name, school_key)
        grouped_source_values = shared_discrepancy_source_values.get(
            discrepancy_key,
            {effective_source_value},
        )
        if discrepancy.get("source_a_value", "") not in grouped_source_values:
            raise WorkflowError(
                f"{item['decision_id']}: aggregate source discrepancy value is not "
                "represented by the sealed source assertions"
            )

        current = canonical_field_value(canonical, field_name)
        expected = item.get("canonical_value", "")
        decision = item["decision"]
        if current != expected and not (
            decision == "USE_SOURCE" and current == effective_source_value
        ):
            raise WorkflowError(
                f"{item['decision_id']}: canonical {field_name} is {current!r}, expected {expected!r}"
            )

        final_value = current
        if decision == "USE_SOURCE":
            final_value = effective_source_value
            set_canonical_field(canonical, field_name, final_value)
            if field_name == "site_type":
                if target_venue_metadata is None or venue_names is None:
                    target_venue_metadata, venue_names = _venue_maps(
                        repo,
                        school_key,
                        approved_plan=approved,
                    )
                counts["home_exception_markers_retired"] += (
                    _sync_site_metadata_from_source(
                        source,
                        canonical,
                        target_venue_metadata,
                    )
                )
                canonical["notes"], retired = retire_site_mismatched_registry_fallbacks(
                    canonical.get("notes", ""),
                    canonical.get("site_type", ""),
                )
                counts["registry_fallbacks_retired"] += retired
            changed_field_bases[(game_id, field_name)] = item["resolution_basis"]
            counts["canonical_changes"] += 1
        elif decision == "NORMALIZE_SOURCE_TO_CANONICAL":
            final_value = current
            set_source_field(source, canonical, field_name, final_value)
            if field_name == "site_type":
                if target_venue_metadata is None or venue_names is None:
                    target_venue_metadata, venue_names = _venue_maps(
                        repo,
                        school_key,
                        approved_plan=approved,
                    )
                _sync_site_metadata_to_source(
                    source,
                    canonical,
                    venue_names,
                )
            counts["source_normalizations"] += 1
        elif decision == "KEEP_CANONICAL":
            final_value = current
            counts["canonical_retentions"] += 1
        elif decision == "LEAVE_UNRESOLVED":
            final_value = current
            counts["left_under_review"] += 1
        else:
            raise WorkflowError(f"{item['decision_id']}: unsupported discrepancy action {decision}")

        canonical_patch = item.get("canonical_patch", {})
        if (
            str(canonical_patch.get("venue_key", "") or "").strip()
            or str(canonical_patch.get("venue_id", "") or "").strip()
        ):
            if global_venue_pairs is None:
                global_venue_pairs = {
                    (
                        row.get("venue_id", "").strip(),
                        row.get("venue_key", "").strip(),
                    )
                    for row in read_csv(repo / "data/reference/venues.csv")
                    if row.get("venue_id", "").strip()
                    and row.get("venue_key", "").strip()
                }
        counts["registry_fallbacks_retired"] += _apply_canonical_patch(
            canonical,
            canonical_patch,
            valid_venue_pairs=global_venue_pairs,
        )
        source_patch_fields = set(item.get("source_patch", {}))
        for field, value in item.get("source_patch", {}).items():
            source[field] = value
        if source_patch_fields & {"curated_site_type", "curated_venue_name", "city", "state"}:
            if target_venue_metadata is None or venue_names is None:
                target_venue_metadata, venue_names = _venue_maps(
                    repo,
                    school_key,
                    approved_plan=approved,
                )
            _sync_explicit_source_site_patch_to_canonical(
                source,
                canonical,
                target_venue_metadata,
                source_patch_fields,
                site_agreement_guaranteed=(
                    field_name == "site_type"
                    and decision == "NORMALIZE_SOURCE_TO_CANONICAL"
                ),
            )
        if decision == "NORMALIZE_SOURCE_TO_CANONICAL" or item.get("source_patch"):
            note = (
                f"Owner-approved onboarding reconciliation {approved['approved_plan_hash'][:12]}: "
                f"{field_name} normalized; raw_text preserved."
            )
            source["notes"] = _append_note(source.get("notes", ""), note)
        for field in SOURCE_ASSERTION_COPY_FIELDS:
            assertion[field] = source.get(field, "")

        site_provenance_touched = (
            field_name == "site_type"
            or bool(set(canonical_patch) & CANONICAL_SITE_PATCH_FIELDS)
            or bool(
                set(item.get("source_patch", {}))
                & {
                    "game_date",
                    "curated_site_type",
                    "curated_venue_name",
                    "city",
                    "state",
                }
            )
        )
        if site_provenance_touched:
            counts["registry_fallbacks_retired"] += (
                _retire_invalid_registry_fallbacks_after_site_reconciliation(
                    repo,
                    canonical,
                    assertion_by_source,
                    registry_fallback_support_cache,
                )
            )

        discrepancy["canonical_value"] = canonical_field_value(canonical, field_name)
        grouped_items = shared_discrepancy_items.get(
            discrepancy_key,
            [item],
        )
        discrepancy["resolution_basis"] = shared_discrepancy_basis.get(
            discrepancy_key,
            item["resolution_basis"],
        )
        aggregate_status = shared_discrepancy_status.get(
            discrepancy_key,
            "UNDER_REVIEW" if decision == "LEAVE_UNRESOLVED" else "RESOLVED",
        )
        discrepancy["status"] = aggregate_status
        if len(grouped_items) > 1:
            source_ids = ", ".join(
                sorted(
                    str(grouped_item.get("source_game_id", ""))
                    for grouped_item in grouped_items
                )
            )
            if aggregate_status == "UNDER_REVIEW":
                discrepancy["notes"] = (
                    "Sealed source-specific reconciliation leaves at least one "
                    "assertion conflict unresolved; aggregate canonical and source "
                    "evidence remain preserved. Source assertions: "
                    f"{source_ids}."
                )
            else:
                discrepancy["notes"] = (
                    "Resolved through the sealed generic onboarding plan for "
                    "multiple source assertions sharing one aggregate discrepancy; "
                    "source raw_text and source-specific values remain preserved. "
                    f"Source assertions: {source_ids}."
                )
        elif aggregate_status == "UNDER_REVIEW":
            discrepancy["notes"] = (
                "Owner explicitly approved publication with this dated conflict unresolved; "
                "canonical and source evidence remain preserved."
            )
        else:
            discrepancy["notes"] = (
                "Resolved through the sealed generic onboarding plan; source raw_text and "
                "the original discrepancy value remain preserved."
            )
        counts["processed"] += 1

    identity_choices = {
        item.get("source_game_id", ""): item.get("decision", "")
        for item in approved.get("decisions", [])
        if item.get("category") == "identity"
    }
    reviewed_by_source_field: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
    for item in approved.get("decisions", []):
        if item.get("category") == "discrepancy":
            reviewed_by_source_field[
                (item.get("source_game_id", ""), item.get("field_name", ""))
            ].append(item)

    for item in source_consistency_items:
        decision_id = item["decision_id"]
        if item.get("decision") != "APPLY_SOURCE_CONSISTENCY_PATCH":
            raise WorkflowError(
                f"{decision_id}: unsupported source-consistency decision "
                f"{item.get('decision')!r}"
            )
        source_game_id = item.get("source_game_id", "").strip()
        source = source_by_id.get(source_game_id)
        if source is None:
            raise WorkflowError(
                f"{decision_id}: source row {source_game_id!r} is missing after ingestion"
            )

        expected_state = dict(item.get("source_consistency_expected", {}))
        for field in SOURCE_CONSISTENCY_PATCH_FIELDS:
            expected = str(expected_state.get(field, ""))
            current = source.get(field, "").strip()
            if current != expected:
                raise WorkflowError(
                    f"{decision_id}: frozen source {field} changed before sealed apply; "
                    f"expected {expected!r}, found {current!r}"
                )

        patch = dict(item.get("source_patch", {}))
        if not patch or set(patch) - SOURCE_CONSISTENCY_PATCH_FIELDS:
            raise WorkflowError(
                f"{decision_id}: invalid sealed source-consistency patch fields"
            )
        for field, value in patch.items():
            source[field] = str(value)

        remaining_issue = score_result_consistency_issue(source)
        if remaining_issue is not None:
            raise WorkflowError(
                f"{decision_id}: sealed source-consistency patch remains contradictory"
            )

        assertions = assertion_by_source.get((school_key, source_game_id), [])
        if len(assertions) != 1:
            raise WorkflowError(
                f"{decision_id}: expected one target assertion after ingestion; "
                f"found {len(assertions)}"
            )
        assertion = assertions[0]
        for field in SOURCE_ASSERTION_COPY_FIELDS:
            assertion[field] = source.get(field, "")

        actual_game_id = assertion.get("canonical_game_id", "").strip()
        canonical = canonical_by_id.get(actual_game_id)
        if canonical is None:
            raise WorkflowError(
                f"{decision_id}: ingested canonical game {actual_game_id!r} is missing"
            )

        created_from_source = (
            item.get("planned_identity_status") == ingest_school.NEW_GAME
            or identity_choices.get(source_game_id) == "FORCE_NEW"
        )
        if created_from_source:
            score_a, score_b = ingest_school.source_scores_in_canonical_orientation(
                assertion
            )
            if not score_a or not score_b:
                raise WorkflowError(
                    f"{decision_id}: corrected new-game source must retain both scores"
                )
            set_canonical_field(canonical, "score", f"{score_a}-{score_b}")
            counts["source_consistency_canonical_syncs"] += 1
        else:
            for field_name in ("score", "result_winner_team_key"):
                post_patch_value = _assertion_value(
                    assertion,
                    canonical,
                    field_name,
                )
                canonical_value = _canonical_value(canonical, field_name)
                if post_patch_value == canonical_value:
                    continue
                reviewed = reviewed_by_source_field.get(
                    (source_game_id, field_name),
                    [],
                )
                if not any(
                    review.get("source_value", "") == post_patch_value
                    for review in reviewed
                ):
                    raise WorkflowError(
                        f"{decision_id}: source-consistency patch would create an "
                        f"unreviewed {field_name} conflict with canonical "
                        f"{actual_game_id}: source={post_patch_value!r}, "
                        f"canonical={canonical_value!r}"
                    )

        source["notes"] = _append_note(
            source.get("notes", ""),
            "Owner-approved structured score/result consistency repair applied by "
            f"sealed onboarding decision {decision_id}; raw_text preserved.",
        )
        for field in SOURCE_ASSERTION_COPY_FIELDS:
            assertion[field] = source.get(field, "")
        touched_source_ids.add(source_game_id)
        touched_canonical_ids.add(actual_game_id)
        counts["source_consistency_patches"] += 1

    for item in literal_overtime_items:
        sid = item["source_game_id"]
        source = source_by_id.get(sid)
        linked = assertion_by_source.get((school_key, sid), [])
        if source is None or len(linked) != 1:
            raise WorkflowError(f"{sid}: literal overtime requires one target assertion")
        assertion = linked[0]
        gid = assertion.get("canonical_game_id", "")
        canonical = canonical_by_id.get(gid)
        if canonical is None:
            raise WorkflowError(f"{sid}: literal overtime canonical game is missing")
        if _apply_literal_overtime_review(
            item, source, assertion, canonical, identity_choices.get(sid, ""),
        ):
            changed_field_bases[(gid, "overtime_periods")] = item["resolution_basis"]
            touched_source_ids.add(sid)
            touched_canonical_ids.add(gid)
            counts["literal_overtime_patches"] += 1

    # Location integrity is a property of the completed reconciliation
    # transaction, not of an arbitrary intermediate decision ordering.
    # Multiple approved decisions may touch the same game; a later site
    # decision can legitimately complete geography that is partial while
    # an earlier date/score decision is being processed.
    for game_id in sorted(touched_canonical_ids):
        canonical = canonical_by_id[game_id]
        if (
            location_pair_status(
                canonical.get("site_city", ""),
                canonical.get("site_state", ""),
            )
            == "partial"
        ):
            raise WorkflowError(
                f"{game_id}: final reconciliation leaves partial canonical city/state"
            )

    for source_game_id in sorted(touched_source_ids):
        source = source_by_id[source_game_id]
        if (
            location_pair_status(
                source.get("city", ""),
                source.get("state", ""),
            )
            == "partial"
            and not has_supported_foreign_locality(source)
        ):
            raise WorkflowError(
                f"{source_game_id}: final reconciliation leaves partial source city/state"
            )

    counts.update(
        _record_dependent_site_gap_discrepancies(
            school_key,
            reconciliation_items,
            canonical_by_id,
            source_by_id,
            discrepancy_rows,
        )
    )
    counts.update(
        _record_reconciled_unresolved_home_venue_markers(
            school_key,
            reconciliation_items,
            canonical_by_id,
            source_by_id,
            assertion_rows,
            discrepancy_rows,
        )
    )
    counts.update(
        _record_reciprocal_discrepancies(
            school_key,
            changed_field_bases,
            canonical_by_id,
            assertion_rows,
            discrepancy_rows,
        )
    )
    counts.update(
        _record_reciprocal_only_site_gap_provenance(
            school_key,
            approved,
            canonical_rows,
            assertion_rows,
            source_rows,
            discrepancy_rows,
        )
    )

    write_csv_preserving_format(canonical_path, canonical_fields, canonical_rows)
    rewrite_game_assertions(repo, assertion_fields, assertion_rows)
    write_csv_preserving_format(discrepancies_path, discrepancy_fields, discrepancy_rows)
    write_csv_preserving_format(source_path, source_fields, source_rows)
    return dict(counts)



def prepare_pre_ingest_complete_institutional_coverage(
    repo: Path,
    approved: dict[str, Any],
) -> dict[str, int]:
    """Expose frozen complete-institutional coverage to ingestion inside a sealed transaction.

    Stage 2 planning may project an unpublished UNMIGRATED program to
    COMPLETE_INSTITUTIONAL from hash-authenticated frozen Research authority.  The
    disposable/sealed apply path must use that same publication universe before
    ingestion creates target assertions.  This helper deliberately does not enable
    the public page; the existing publication decision remains the sole place that
    flips public_page_enabled.
    """

    publication_items = [
        item
        for item in approved.get("decisions", [])
        if item.get("category") == "publication"
    ]
    if not any(
        item.get("decision") == "ENABLE_PUBLIC_PAGE"
        for item in publication_items
    ):
        return {}

    school_key = approved["school_key"]
    programs_path = repo / "data/reference/programs.csv"
    program_fields, program_rows = read_csv_table(programs_path)
    matches = [
        row for row in program_rows
        if row.get("program_key", "").strip() == school_key
    ]
    if len(matches) != 1:
        raise WorkflowError(
            f"{school_key}: pre-ingest coverage transition requires exactly one program row"
        )
    program = matches[0]
    if program.get("history_coverage_status", "").strip() != "UNMIGRATED":
        return {}

    projected = stage2_program_for_planning(repo, school_key, program)
    if projected.get("history_coverage_status", "").strip() != "COMPLETE_INSTITUTIONAL":
        return {}

    program["program_inception_season"] = projected[
        "program_inception_season"
    ]
    program["history_coverage_status"] = "COMPLETE_INSTITUTIONAL"
    write_csv_preserving_format(programs_path, program_fields, program_rows)
    return {"complete_institutional_coverage_transitions": 1}

def apply_publication_decisions(
    repo: Path,
    approved: dict[str, Any],
) -> dict[str, int]:
    school_key = approved["school_key"]
    programs_path = repo / "data/reference/programs.csv"
    accomplishments_path = repo / "data/reference/program-accomplishments.csv"
    program_fields, program_rows = read_csv_table(programs_path)
    accomplishment_fields, accomplishment_rows = read_csv_table(accomplishments_path)
    program = next(row for row in program_rows if row["program_key"] == school_key)
    accomplishment = next(row for row in accomplishment_rows if row["program_key"] == school_key)
    counts = Counter()
    program_changed = False
    accomplishment_changed = False

    for item in approved.get("decisions", []):
        if item["category"] == "accomplishments":
            if item["decision"] == "VERIFY_REFERENCE_VALUES":
                accomplishment["verification_status"] = "VERIFIED"
                accomplishment["verification_basis"] = item["resolution_basis"]
                accomplishment["canonical_crosscheck_status"] = "MATCH"
                accomplishment["notes"] = _append_note(
                    accomplishment.get("notes", ""),
                    f"Verified through onboarding plan {approved['approved_plan_hash'][:12]}.",
                )
                counts["accomplishments_verified"] += 1
                accomplishment_changed = True
            elif item["decision"] in {
                "APPLY_ACCOMPLISHMENT_PATCH",
                "APPLY_ACCOMPLISHMENT_PATCH_WITH_ADMIN_DIFFERENCE",
            }:
                patch = dict(item.get("canonical_patch", {}))
                projected = project_accomplishment_patch(repo, school_key, patch)
                for field in ACCOMPLISHMENT_PATCH_FIELDS:
                    if field in patch:
                        accomplishment[field] = projected[field]
                accomplishment["verification_status"] = "VERIFIED"
                accomplishment["verification_basis"] = item["resolution_basis"]
                explained_admin = (
                    item["decision"]
                    == "APPLY_ACCOMPLISHMENT_PATCH_WITH_ADMIN_DIFFERENCE"
                )
                accomplishment["canonical_crosscheck_status"] = (
                    "EXPLAINED_ADMIN_DIFFERENCE" if explained_admin else "MATCH"
                )
                accomplishment["notes"] = _append_note(
                    accomplishment.get("notes", ""),
                    (
                        "Owner-approved accomplishment correction applied with an "
                        "explicit administrative difference from preserved on-court "
                        f"canonical history through onboarding plan "
                        f"{approved['approved_plan_hash'][:12]}."
                        if explained_admin
                        else "Owner-approved accomplishment correction applied and verified "
                        f"through onboarding plan {approved['approved_plan_hash'][:12]}."
                    ),
                )
                counts["accomplishments_patched"] += 1
                counts["accomplishment_fields_patched"] += len(patch)
                if explained_admin:
                    counts["accomplishment_admin_differences_explained"] += 1
                accomplishment_changed = True
            elif item["decision"] == "VERIFY_EXPLAINED_ADMIN_DIFFERENCE":
                accomplishment["verification_status"] = "VERIFIED"
                accomplishment["verification_basis"] = item["resolution_basis"]
                accomplishment["canonical_crosscheck_status"] = (
                    "EXPLAINED_ADMIN_DIFFERENCE"
                )
                accomplishment["notes"] = _append_note(
                    accomplishment.get("notes", ""),
                    (
                        "Owner-approved administrative difference from preserved on-court "
                        f"canonical history verified through onboarding plan "
                        f"{approved['approved_plan_hash'][:12]}."
                    ),
                )
                counts["accomplishments_verified"] += 1
                counts["accomplishment_admin_differences_explained"] += 1
                accomplishment_changed = True
            elif item["decision"] != "KEEP_UNDER_REVIEW":
                raise WorkflowError(f"Unsupported accomplishment decision {item['decision']}")
        elif item["category"] == "publication":
            if item["decision"] == "ENABLE_PUBLIC_PAGE":
                prepare_publication_coverage_transition(
                    program,
                    repo=repo,
                    school_key=school_key,
                )
                program["public_page_enabled"] = "Yes"
                counts["pages_enabled"] += 1
                program_changed = True
            elif item["decision"] != "KEEP_DISABLED":
                raise WorkflowError(f"Unsupported publication decision {item['decision']}")

    if program_changed:
        write_csv_preserving_format(programs_path, program_fields, program_rows)
    if accomplishment_changed:
        write_csv_preserving_format(
            accomplishments_path,
            accomplishment_fields,
            accomplishment_rows,
        )
    return dict(counts)


def archive_approved_plan(
    repo: Path, approved: dict[str, Any], *, chronology_preapply_venues: bytes | None = None,
) -> Path:
    directory = repo / "data/reconciliation/onboarding-decisions"
    directory.mkdir(parents=True, exist_ok=True)
    name = f"{approved['school_key']}-{approved['approved_plan_hash'][:12]}.json"
    path = directory / name
    payload = dict(approved)
    from home_chronology_publication_authority import SEALED_FIELD, verify_applied_chronology
    if chronology_preapply_venues is None:
        _verify_sealed_chronology(repo, approved)
    else:
        if SEALED_FIELD not in payload:
            raise WorkflowError("post-apply chronology archive requires sealed authority")
        try:
            verify_applied_chronology(repo, approved, staged_venues_bytes=chronology_preapply_venues)
        except (ValueError, KeyError, TypeError, OSError) as exc:
            raise WorkflowError(f"chronology archive blocked: {exc}") from exc
    encoded = (json.dumps(payload, indent=2, ensure_ascii=False) + "\n").encode("utf-8")
    if SEALED_FIELD in payload:
        unhashed = dict(payload)
        stored = unhashed.pop("approved_plan_hash")
        if sha256_text(canonical_json(unhashed)) != stored:
            raise WorkflowError("chronology archive does not match approved-plan hash")
        if path.exists() and path.read_bytes() != encoded:
            raise WorkflowError("refusing to overwrite sealed chronology archive")
    path.write_bytes(encoded)
    return path
