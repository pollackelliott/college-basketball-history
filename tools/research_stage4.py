#!/usr/bin/env python3
"""Deterministic Research Stage 4 package authoring and closeout.

A current-policy Stage 3B COMPLETE checkpoint carries a small durable
stage4-authoring capsule containing package-ready opponents.csv, venues.csv,
and conferences.csv. This command projects the accepted Stage 3B ledger into
source-games.csv, generates notes from durable checkpoint evidence, and then
invokes the permanent Stage 4 closeout.

It does not research, consult current registries, or reconstruct missing
historical authority. Missing authoring state is an explicit prior-stage stop.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import re
import shutil
import zipfile

from research_stage1_aggregate_coverage import OVERLAP_SCHEMA, validate_overlap_record
from research_stage1_early_history_uncertainty import _row_result as early_history_row_result
from research_stage1_early_accounting_closeout import ACCOUNTING_SCHEMA, validate_composed_accounting_entry
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

from research_authoring_capsule import checkpoint_continuity_defects
from research_uncertain_inception_coverage import (
    COVERAGE_BASENAME, coverage_block, validate_carried_coverage,
)
from home_chronology_accounting import accounting_block, accounting_report, checkpoint_accounting
from home_chronology_contract import select_physical_venue_relationship
from research_stage3a4_accounting import (
    reconcile_opponent_home_outside_responsibility,
)
from onboarding_hardening import refresh_venue_assignment_summaries

from research_stage4_closeout import (
    closeout,
    boise_source_locator_evidence,
    first_literal,
    normalize_game_type,
    effective_parent_game_type,
    normalize_site,
    project_administrative_status,
    project_game_id,
    project_season_label,
    explicit_opponent_home_site,
    resolve_stage3b_parent_layout,
    sha256_bytes,
    stage3b_preflight_admissible_status,
    accepted_source_date_iso,
    accepted_dotted_source_date_iso,
    accepted_stage3a_han_debt,
    accepted_legacy_source_score_alias,
    accepted_structured_points,
    accepted_played_result,
    accepted_structured_source_locator,
    accepted_structured_source_note,
    accepted_contested_neutral_locality,
    accepted_documented_neutral_partial_locality,
    documented_neutral_partial_locality_note,
    validate_checkpoint_manifest,
    write_json,
)

AUTHORING_DIR = "stage4-authoring"
AUTHORING_FILES = ("opponents.csv", "venues.csv", "conferences.csv")
EARLY_HISTORY_AUTHORING_FILE = "early-history-uncertainty.json"
AGGREGATE_COVERAGE_AUTHORING_FILE = "season-coverage.json"
INSTITUTIONAL_SCOPE_AUTHORING_FILE = "institutional-scope.json"

OPPONENT_FIELDS = {
    "source_program_key",
    "source_opponent_label",
    "canonical_opponent_key",
    "canonical_opponent_name",
    "current_d1",
    "games_with_source_label",
    "first_season",
    "last_season",
    "resolution_status",
    "resolution_method",
    "user_choice",
    "audit_note",
}
# Accepted Stage 2 authoring capsules used these names before the Stage 4
# package schema was standardized. Translation is in memory only: no checkpoint
# CSV or original manifest is rewritten, and conflicting dual headers fail closed.
LEGACY_OPPONENT_FIELD_ALIASES = {
    "canonical_opponent_name": "canonical_opponent_display_name",
    "current_d1": "current_d1_at_research_base",
    "games_with_source_label": "game_count",
    "user_choice": "owner_choice",
    "audit_note": "audit_provenance_note",
}

VENUE_FIELDS = {
    "source_program_key",
    "venue_key",
    "venue_id",
    "canonical_name",
    "aliases",
    "city",
    "state",
    "venue_type",
    "known_opened",
    "known_closed",
    "venue_date_precision",
    "games_currently_assigned",
    "first_assigned_game",
    "last_assigned_game",
    "relationship_type",
    "relationship_start",
    "relationship_end",
    "relationship_date_precision",
    "site_rule",
    "source_basis",
    "notes",
}
CONFERENCE_FIELDS = {
    "source_program_key",
    "start_season",
    "end_season",
    "conference_key",
    "conference_name",
    "membership_type",
    "ongoing",
    "basis",
    "notes",
}
SOURCE_GAME_FIELDS = [
    "source_game_id",
    "source_program_key",
    "source_era",
    "season_label",
    "game_date",
    "source_opponent_label",
    "normalized_opponent_key",
    "normalized_opponent_name",
    "team_score",
    "opponent_score",
    "played_result",
    "overtime_periods",
    "source_site_candidate",
    "curated_site_type",
    "source_venue_name",
    "curated_venue_name",
    "city",
    "state",
    "country",
    "event_or_tournament",
    "source_round",
    "curated_game_type",
    "curated_postseason_round",
    "source_page",
    "raw_text",
    "normalization_status",
    "administrative_status",
    "administrative_note",
    "notes",
    "site_research_status",
    "site_research_basis",
]
ALLOWED_RESEARCH_STATUSES = {
    "RESEARCHED_PARTIAL",
    "RESEARCHED_UNRESOLVED",
    "RESEARCHED_UNRESOLVED_HOME_VENUE",
    "RESEARCHED_UNRESOLVED_HOME_LOCATION",
}
D1_VALUES = {"yes", "true", "1", "y", "d1", "current_d1", "current-d1"}
NON_D1_VALUES = {"no", "false", "0", "n", "non_d1", "non-d1", "non d1"}


def _csv_bytes(data: bytes) -> tuple[list[str], list[dict[str, str]]]:
    reader = csv.DictReader(io.StringIO(data.decode("utf-8-sig"), newline=""))
    return list(reader.fieldnames or []), list(reader)


def _opponent_authoring_schema_compatibility(
    fields: list[str],
    rows: list[dict[str, str]],
) -> tuple[list[str], list[dict[str, str]], list[dict[str, Any]], dict[str, Any]]:
    """Project documented legacy Stage 2 opponent columns without changing evidence.

    Only a known one-to-one column alias is allowed. An existing canonical
    column takes precedence only when a simultaneous legacy column agrees
    on every row; disagreements remain preflight defects. All input columns
    are retained alongside projected canonical fields for literal provenance.
    """
    normalized_fields = list(fields)
    normalized_rows = [dict(row) for row in rows]
    defects: list[dict[str, Any]] = []
    projected: list[str] = []
    for canonical, legacy in LEGACY_OPPONENT_FIELD_ALIASES.items():
        if legacy not in fields:
            continue
        if canonical in fields:
            for line, row in enumerate(rows, start=2):
                accepted = (row.get(canonical) or "").strip()
                inherited = (row.get(legacy) or "").strip()
                if accepted != inherited:
                    defects.append({
                        "reason": "LEGACY_OPPONENT_SCHEMA_ALIAS_CONFLICT",
                        "table": "opponents.csv",
                        "line": line,
                        "canonical_column": canonical,
                        "legacy_column": legacy,
                        "canonical_value": accepted,
                        "legacy_value": inherited,
                    })
            continue
        normalized_fields.append(canonical)
        for row in normalized_rows:
            row[canonical] = row.get(legacy, "")
        projected.append(canonical)
    return normalized_fields, normalized_rows, defects, {
        "legacy_schema_detected": bool(
            set(fields) & set(LEGACY_OPPONENT_FIELD_ALIASES.values())
        ),
        "projected_canonical_columns": sorted(projected),
        "source_opponent_rows": len(rows),
        "projection_is_in_memory_only": True,
    }


def _write_csv(path: Path, fields: list[str], rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({field: row.get(field, "") for field in fields})


def _first(row: dict[str, str], *fields: str) -> str:
    for field in fields:
        value = row.get(field, "").strip()
        if value:
            return value
    return ""


def _research_accounting(
    row: dict[str, str],
) -> tuple[str, str]:
    """Project accepted research-accounting fields across schema generations.

    Legacy Stage 3A ledgers may split H/A/N accounting from venue accounting.
    Skip resolved/nonterminal status values and preserve the first actual
    research-debt status together with its matching basis instead of letting
    an unrelated resolved status mask a later unresolved one.
    """

    # An explicit accepted HOME-venue research exception must not be masked by
    # a generic legacy Stage 3A site-debt status. Require independent agreement
    # across the accepted source and HOME-venue classifications; the permanent
    # site gate still validates HOME, locality, and a substantive research basis.
    if (
        row.get("site_research_status", "").strip().upper()
        == "RESEARCHED_UNRESOLVED_HOME_VENUE"
        and row.get("stage3a2_home_venue_status", "").strip().upper()
        == "RESEARCHED_UNRESOLVED_HOME_VENUE"
    ):
        return "RESEARCHED_UNRESOLVED_HOME_VENUE", _first(
            row, "site_research_basis", "stage3a_site_research_basis"
        )

    accepted_han = accepted_stage3a_han_debt(row)
    if accepted_han is not None:
        return accepted_han

    candidates = (
        (
            "stage3b_site_research_status",
            ("stage3b_site_research_basis",),
        ),
        (
            "stage3b_postseason_han_status",
            ("stage3b_postseason_han_basis",),
        ),
        (
            "stage3a_site_research_status",
            ("stage3a_site_research_basis",),
        ),
        (
            "stage3a2_home_venue_status",
            ("stage3a2_resolution_note", "stage3a2_evidence_locator"),
        ),
        (
            "site_research_status",
            ("site_research_basis",),
        ),
        (
            "han_research_status",
            ("han_research_note", "han_research_basis"),
        ),
        (
            "venue_research_status",
            ("venue_research_note", "venue_research_basis"),
        ),
        (
            "stage3a1_status",
            ("stage3a1_evidence_basis", "stage3a1_review_notes"),
        ),
    )
    for status_field, basis_fields in candidates:
        status = row.get(status_field, "").strip().upper()
        if status not in ALLOWED_RESEARCH_STATUSES:
            continue
        return status, _first(row, *basis_fields)

    # Accepted current-transition Stage 3 statuses may encode terminal research
    # debt with a prefixed workflow vocabulary rather than the controlled
    # six-file status tokens. Translate only the narrow semantic shapes already
    # established by the parent row; unrelated or active status strings remain
    # fail-closed.
    site = normalize_site(_first(
        row, "curated_site_type", "stage3b_site_type",
        "stage3a_final_site_type", "stage3a_final_han", "site_type",
    ))
    game_type = effective_parent_game_type(row)
    accepted_venue = _first(
        row, "stage3b_physical_venue_name", "stage3b_curated_venue_name",
        "stage3a_final_physical_venue_name", "stage3a_final_venue_name",
        "accepted_venue_name", "stage3a_curated_venue_name",
        "stage3a2_physical_venue_name", "stage3a3_physical_venue_name",
        "curated_venue_name", "venue_name",
    )

    legacy_han_status = row.get("site_research_status", "").strip().upper()
    legacy_han_basis = row.get("site_research_basis", "").strip()
    if legacy_han_status.startswith("STAGE3A1_RESEARCHED_UNRESOLVED_"):
        if (
            game_type == "REGULAR_SEASON"
            and site == "UNKNOWN"
            and not accepted_venue
            and legacy_han_basis
        ):
            return "RESEARCHED_UNRESOLVED", legacy_han_basis
        return "", ""

    legacy_venue_status = row.get("venue_research_status", "").strip().upper()
    legacy_venue_basis = row.get("venue_research_basis", "").strip()
    if legacy_venue_status == "RESEARCHED_UNRESOLVED_STAGE3A3_HISTORICAL_LOCALITY":
        season = _first(row, "season_label", "season")
        if (
            game_type == "REGULAR_SEASON"
            and site == "NEUTRAL"
            and not accepted_venue
            and season[:4].isdigit()
            and int(season[:4]) <= 1995
            and legacy_venue_basis
        ):
            return "RESEARCHED_UNRESOLVED", legacy_venue_basis
        return "", ""

    if legacy_venue_status in {
        "RESEARCHED_UNRESOLVED_STAGE3A3_MODERN_ONEOFF_EXACT_VENUE",
        "RESEARCHED_UNRESOLVED_STAGE3A3_MODERN_RECURRING_EXACT_VENUE",
    }:
        season = _first(row, "season_label", "season")
        city = _first(
            row, "curated_venue_city", "curated_city", "city", "venue_city"
        )
        state = _first(
            row, "curated_venue_state", "curated_state", "state", "venue_state"
        )
        if (
            game_type == "REGULAR_SEASON"
            and site == "NEUTRAL"
            and not accepted_venue
            and season[:4].isdigit()
            and int(season[:4]) >= 1996
            and city
            and state
            and legacy_venue_basis
        ):
            return "RESEARCHED_UNRESOLVED", legacy_venue_basis
        return "", ""

    # Accepted historical-location-only neutral building debt is not a new
    # absence of research.  Preserve the exact checkpoint basis, not merely
    # a generic status inferred from the missing building.
    historical = row.get("neutral_venue_research_status", "").strip().upper()
    if historical == "HISTORICAL_LOCATION_ACCEPTED_EXACT_BUILDING_ENRICHMENT_UNRESOLVED":
        site = normalize_site(_first(row, "curated_site_type", "stage3b_site_type",
                                    "stage3a_final_site_type", "site_type"))
        game_type = effective_parent_game_type(row)
        season = _first(row, "season_label", "season")
        city = _first(row, "curated_venue_city", "curated_city", "city")
        state = _first(row, "curated_venue_state", "curated_state", "state")
        venue = _first(row, "curated_venue_name", "accepted_venue_name")
        basis = _first(row, "neutral_venue_research_basis")
        if (game_type == "REGULAR_SEASON" and site == "NEUTRAL"
                and season[:4].isdigit() and int(season[:4]) <= 1995
                and city and state and not venue and basis):
            return "RESEARCHED_PARTIAL", (
                f"Accepted historical-neutral location {city}, {state}: {basis}; "
                "exact-building enrichment remains unresolved under location-first policy."
            )
        return "", ""  # Projection parity preflight will fail this unsupported shape.

    # Narrow owner-approved campus-road conference-tournament boundary.
    # This is NOT a claim of exhaustive venue research, or a general waiver
    # for NIT/NCAA/neutral/postseason sites.
    postseason = row.get("postseason_site_research_status", "").strip().upper()
    if postseason == "OPPONENT_HOME_VENUE_OUTSIDE_TARGET_RESEARCH_RESPONSIBILITY":
        site = normalize_site(_first(row, "curated_site_type", "stage3b_site_type",
                                    "stage3a_final_site_type", "site_type"))
        game_type = effective_parent_game_type(row)
        basis = _first(row, "postseason_site_research_basis")
        shared_row = _first(row, "postseason_shared_ref_source_row")
        if (site == "OPPONENT_HOME" and game_type == "CONFERENCE_TOURNAMENT"
                and basis.startswith("OWNER_EXPLICIT_NEC_ROAD_SITE_SCOPE")
                and shared_row):
            return "RESEARCHED_PARTIAL", (
                "Owner-approved NEC campus-hosted road conference-tournament "
                f"opponent-building research exclusion: {basis}; shared site "
                f"reference row {shared_row}; not claimed research-exhausted."
            )
        return "", ""  # Fail closed for unrelated game/site/research shapes.

    # Preserve terminal historical site research across accepted schema eras.
    # The site classification, locality and blank venue must all be accepted;
    # never apply the historical building exception to postseason or modern rows.
    site = normalize_site(_first(
        row, "curated_site_type", "stage3b_site_type",
        "stage3a_final_site_type", "stage3a_final_han", "site_type",
    ))
    game_type = effective_parent_game_type(row)
    accepted_venue = _first(
        row, "stage3b_physical_venue_name", "stage3b_curated_venue_name",
        "stage3a_final_physical_venue_name", "stage3a_final_venue_name",
        "accepted_venue_name", "stage3a_curated_venue_name",
        "stage3a2_physical_venue_name", "stage3a3_physical_venue_name",
        "curated_venue_name", "venue_name",
    )
    if game_type == "REGULAR_SEASON" and site == "NEUTRAL" and not accepted_venue:
        modern_status = _first(row, "stage3a3_modern_recurring_status")
        if modern_status.startswith("RESEARCHED_UNRESOLVED_EXACT_VENUE"):
            basis = _first(row, "stage3a3_modern_recurring_provenance")
            if basis:
                notes = _first(row, "stage3a3_modern_recurring_notes")
                return "RESEARCHED_UNRESOLVED", (
                    f"Accepted Stage 3A-3 modern tournament evidence: {basis}"
                    + (f"; {notes}" if notes else "")
                )
        season = _first(row, "season_label", "season")
        city = _first(row, "stage3a_final_city", "accepted_city",
                      "curated_venue_city", "curated_city", "city", "venue_city")
        state = _first(row, "stage3a_final_state", "accepted_state",
                       "curated_venue_state", "curated_state", "state", "venue_state")
        if season[:4].isdigit() and int(season[:4]) <= 1995 and city and state:
            basis = _first(
                row, "stage3a3_historical_evidence_basis",
                "venue_research_basis", "site_research_basis",
            )
            if basis:
                return "RESEARCHED_PARTIAL", (
                    f"Accepted Stage 3A-3 historical neutral location {city}, {state}: "
                    f"{basis}; exact building not established under location-first policy."
                )
            return "RESEARCHED_PARTIAL", (
                f"Accepted Stage 3A neutral location {city}, {state}; "
                "exact physical building not established and is historical "
                "enrichment debt under the location-first research standard."
            )

    # Opponent-home venue archaeology is outside the source-school obligation.
    # Preserve the literal label instead of inventing a physical identity from
    # shorthand such as (MSG), (NY), or (Palestra). The accepted source was
    # already examined for H/A/N in Stage 3A-1.
    if game_type == "REGULAR_SEASON" and site == "OPPONENT_HOME":
        literal = _first(row, "source_venue_name")
        if literal and not explicit_opponent_home_site(row):
            source_basis = _first(row, "stage3a1_evidence_basis")
            if source_basis:
                return "RESEARCHED_PARTIAL", (
                    f"Accepted opponent-home source label {literal!r} retained "
                    "without asserting an unidentified physical venue or locality; "
                    f"Stage 3A-1 institutional H/A/N evidence: {source_basis}. "
                    "Opponent-home building archaeology remains outside this "
                    "source-school's Research obligation."
                )
    # Narrowly project already accepted terminal Air Force neutral-site research.
    # The original parent research status and basis remain completely unchanged.
    legacy_status = row.get("site_research_status", "").strip().upper()
    legacy_basis = row.get("site_research_basis", "").strip()
    if game_type == "REGULAR_SEASON" and site == "NEUTRAL" and not accepted_venue and legacy_basis:
        season = _first(row, "season_label", "season")
        city = _first(row, "curated_venue_city", "city", "stage3a_final_city")
        state = _first(row, "curated_venue_state", "state", "stage3a_final_state")
        country = _first(row, "curated_venue_country", "country")
        if season[:4].isdigit() and city:
            year = int(season[:4])
            if (legacy_status == "TIER4_HISTORICAL_LOCATION_COMPLETE"
                    and year <= 1995 and country
                    and country.casefold() not in {"united states", "usa", "us"}
                    and not state):
                return "RESEARCHED_PARTIAL", (
                    "Accepted non-U.S. historical neutral location "
                    + city + ", " + country + ": " + legacy_basis
                    + "; exact-building enrichment was not established."
                )
            if (legacy_status == "RESEARCHED_UNRESOLVED_NEUTRAL_VENUE"
                    and year >= 1996 and state):
                return "RESEARCHED_UNRESOLVED", legacy_basis

    return "", ""


def _project_overtime(value: str) -> str:
    value = (value or "").strip()
    if not value:
        return ""
    if value.isdigit():
        return value
    if value.startswith("(") and value.endswith(")"):
        value = value[1:-1].strip()
    match = re.fullmatch(r"(?:(\d+))?OT-?", value.upper())
    if match:
        return match.group(1) or "1"
    return value


_LEGACY_LITERAL_SCORE_RESULT_RE = re.compile(
    r"(?<!\d)(?P<a>\d{1,3})\s+(?P<b>\d{1,3})\s+(?P<result>[WLT])\s*$",
    re.IGNORECASE,
)
_LEGACY_LITERAL_SCORE_PAIR_RE = re.compile(
    r"(?<!\d)(?P<a>\d{1,3})\s+(?P<b>\d{1,3})(?!\d)"
)


def _score_result_consistent(team: int, opponent: int, result: str) -> bool:
    result = (result or "").strip().upper()
    if result == "W":
        return team > opponent
    if result == "L":
        return team < opponent
    if result == "T":
        return team == opponent
    return False


def _legacy_date_projection(row: dict[str, str], game_id: str) -> tuple[str, str, list[dict[str, str]]]:
    """Convert only exact, unambiguous season-bound month/day tokens.

    Original tokens remain in raw_text and notes regardless of date precision.
    """
    date = _first(row, "game_date")
    if date:
        return date, "", []
    if row.get("source_game_date", "").strip():
        exact = accepted_source_date_iso(row)
        if exact:
            return exact, "", []
        return "", "", [{
            "reason": "ACCEPTED_SOURCE_GAME_DATE_INVALID",
            "source_game_id": game_id,
        }]
    source_date = row.get("source_date", "").strip()
    if source_date:
        exact = accepted_source_date_iso(row)
        if exact:
            return exact, f"Accepted original source_date={source_date!r}; exact date projected from explicit source year and recorded season.", []
        return "", f"Accepted original source_date={source_date!r}; no exact ISO date inferred.", []
    raw = row.get("source_date_raw", "").strip()
    token = row.get("source_date_token", "").strip()
    if not raw and re.match(r"^[NDJFMA]\.", token):
        exact = accepted_dotted_source_date_iso(row)
        if not exact:
            return "", "", [{"reason": "LEGACY_DOTTED_DATE_TOKEN_INVALID",
                              "source_game_id": game_id, "token": token}]
        return exact, f"Accepted original source_date_token={token!r}; exact ISO date projected from matching literal month/day and season.", []
    if not raw:
        return "", "", []
    match = re.fullmatch(r"([NDJFMA])\s*(\d{1,2})", raw.upper())
    if not match:
        return "", f"Accepted original source_date_raw={raw!r} (not an exact date).", []
    season = _first(row, "season_label", "season")
    try:
        normalized = project_season_label(season)
        start, end = (int(x) for x in normalized.split("-"))
        month = {"N": 11, "D": 12, "J": 1, "F": 2, "M": 3, "A": 4}[match.group(1)]
        day = int(match.group(2))
        from datetime import date as _date
        iso = _date(start if month >= 9 else end, month, day).isoformat()
    except (ValueError, TypeError):
        return "", "", [{"reason": "LEGACY_DATE_TOKEN_INVALID", "source_game_id": game_id, "token": raw}]
    return iso, f"Accepted original source_date_raw={raw!r}; exact ISO date derived from season and unambiguous month/day token.", []


def _legacy_score_projection(
    row: dict[str, str],
    *,
    game_id: str,
) -> tuple[str, str, str, list[dict[str, Any]]]:
    """Project an accepted legacy positional score pair into team/opponent order.

    This is deliberately fail-closed. Current-schema team/opponent fields are
    never reinterpreted. A legacy row is eligible only when it carries the older
    research-ledger topology (season rather than season_label and no
    source_program_key), the accepted W/L/T conflicts with the current numeric
    orientation, and the preserved source literal ends with exactly the same two
    accepted numbers plus the same result token. The unordered numeric pair and
    played result remain unchanged; only package-field orientation changes.
    """

    pair = accepted_structured_points(row)
    if pair is not None:
        team, opponent = pair
        result = accepted_played_result(row).upper()
        if team and opponent and (
            not team.isdigit() or not opponent.isdigit()
            or (result in {"W", "L", "T"} and not _score_result_consistent(int(team), int(opponent), result))
        ):
            return team, opponent, "", [{
                "reason": "ACCEPTED_STRUCTURED_SCORE_RESULT_CONFLICT",
                "source_game_id": game_id,
            }]
        return team, opponent, "", []

    team = _first(row, "team_score", "new_mexico_points", "air_force_points", "wagner_points", "dayton_score", "score_for", "source_points_for", "source_score_for")
    opponent = _first(row, "opponent_score", "opponent_points", "score_against", "source_points_against", "source_score_against")
    result = _first(
        row, "played_result", "on_court_result", "source_result", "result"
    ).upper()
    if not team or not opponent:
        # Older Stage 1 ledgers retained only an on-page score token. Require
        # exact agreement with the original literal line and accepted result,
        # and never replace a populated structured score field.
        raw_pair = row.get("source_score_raw", "").strip()
        literal_line = row.get("source_line_raw", "").strip()
        alias = accepted_legacy_source_score_alias(row)
        if alias:
            raw_pair, literal_line = alias
        if not team and not opponent and raw_pair:
            m = re.fullmatch(r"(\d{1,3})\s*-\s*(\d{1,3})(?:\s*\(ot\))?", raw_pair, re.I)
            exact_literal = bool(literal_line and len(re.findall(
                r"\b" + re.escape(result) + r"\s+" + re.escape(raw_pair) + r"(?=\s|$)",
                literal_line, re.I,
            )) == 1)
            if not m or not exact_literal or result not in {"W", "L", "T"}:
                return "", "", "", [{"reason": "LEGACY_LITERAL_SCORE_AMBIGUOUS", "source_game_id": game_id}]
            a, b = map(int, m.groups())
            if result == "T" and a != b:
                return "", "", "", [{"reason": "LEGACY_LITERAL_SCORE_RESULT_CONFLICT", "source_game_id": game_id}]
            if result in {"W", "L"} and a == b:
                return "", "", "", [{"reason": "LEGACY_LITERAL_SCORE_RESULT_CONFLICT", "source_game_id": game_id}]
            # Most source pages use school-first; some recent pages print
            # winner-first. The accepted W/L and literal *unordered* pair
            # distinguish the two representations without inventing a score.
            projected_team = max(a, b) if result == "W" else min(a, b) if result == "L" else a
            projected_opponent = min(a, b) if result == "W" else max(a, b) if result == "L" else b
            note = (
                "Stage 4 accepted literal score-pair compatibility: "
                + (f"source_score={raw_pair!r}; raw_text={literal_line!r}; " if alias
                   else f"source_score_raw={raw_pair!r}; source_line_raw={literal_line!r}; ")
                + f"played_result={result}; unordered accepted score pair preserved."
            )
            return str(projected_team), str(projected_opponent), note, []
        return team, opponent, "", []
    if not (team.isdigit() and opponent.isdigit()) or result not in {"W", "L", "T"}:
        return team, opponent, "", []

    team_value = int(team)
    opponent_value = int(opponent)
    if _score_result_consistent(team_value, opponent_value, result):
        return team, opponent, "", []

    legacy_topology = (
        bool(row.get("research_game_id", "").strip())
        and bool(row.get("season", "").strip())
        and not row.get("season_label", "").strip()
        and not row.get("source_program_key", "").strip()
    )
    raw_text = first_literal(row, "raw_text", "source_raw_text", "source_entry_literal", "source_raw_line", "source_line_raw", "guide_literal_row", "source_result_text", "source_literal_line", "literal_source_line", "raw_source_row", "literal_source")
    literal = _LEGACY_LITERAL_SCORE_RESULT_RE.search(raw_text)
    literal_pairs = [
        (int(match.group("a")), int(match.group("b")))
        for match in _LEGACY_LITERAL_SCORE_PAIR_RE.finditer(raw_text)
    ]
    accepted_pair = sorted((team_value, opponent_value))
    if (
        not legacy_topology
        or literal is None
        or literal.group("result").upper() != result
        or sorted((int(literal.group("a")), int(literal.group("b")))) != accepted_pair
        or len(literal_pairs) != 1
        or sorted(literal_pairs[0]) != accepted_pair
    ):
        return team, opponent, "", [
            {
                "reason": "LEGACY_SCORE_ORIENTATION_AMBIGUOUS",
                "source_game_id": game_id,
                "team_score": team,
                "opponent_score": opponent,
                "played_result": result,
            }
        ]

    if result == "T":
        return team, opponent, "", [
            {
                "reason": "LEGACY_SCORE_ORIENTATION_AMBIGUOUS",
                "source_game_id": game_id,
                "team_score": team,
                "opponent_score": opponent,
                "played_result": result,
            }
        ]

    projected_team = (
        max(team_value, opponent_value)
        if result == "W"
        else min(team_value, opponent_value)
    )
    projected_opponent = (
        min(team_value, opponent_value)
        if result == "W"
        else max(team_value, opponent_value)
    )
    note = (
        "Stage 4 legacy score-orientation compatibility: preserved accepted "
        f"unordered score pair {{{min(accepted_pair)}, {max(accepted_pair)}}} and "
        f"played_result={result}; source literal {raw_text!r} deterministically "
        "orients package team_score/opponent_score without changing the parent ledger."
    )
    return str(projected_team), str(projected_opponent), note, []


def _norm_name(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", value.casefold())


def _coverage_declaration(
    status: dict[str, Any],
    *,
    primary_source_historical_cutoff: str = "",
    required_completed_season_cutoff: str = "",
) -> tuple[dict[str, str], list[dict[str, Any]]]:
    nested = status.get("research_coverage", {})
    if not isinstance(nested, dict):
        nested = {}
    primary = (
        primary_source_historical_cutoff.strip()
        or str(status.get("primary_source_historical_cutoff", "")).strip()
        or str(nested.get("primary_source_historical_cutoff", "")).strip()
    )
    required = (
        required_completed_season_cutoff.strip()
        or str(status.get("required_completed_season_cutoff", "")).strip()
        or str(nested.get("required_completed_season_cutoff", "")).strip()
    )
    defects: list[dict[str, Any]] = []
    normalized: dict[str, str] = {
        "primary_source_historical_cutoff": "",
        "required_completed_season_cutoff": "",
    }
    for key, value in (
        ("primary_source_historical_cutoff", primary),
        ("required_completed_season_cutoff", required),
    ):
        if not value:
            defects.append(
                {
                    "reason": "RESEARCH_COVERAGE_DECLARATION_MISSING",
                    "field": key,
                }
            )
            continue
        try:
            normalized[key] = project_season_label(value)
        except ValueError:
            defects.append(
                {
                    "reason": "INVALID_RESEARCH_COVERAGE_SEASON",
                    "field": key,
                    "value": value,
                }
            )
    if all(normalized.values()) and int(
        normalized["required_completed_season_cutoff"][:4]
    ) < int(normalized["primary_source_historical_cutoff"][:4]):
        defects.append(
            {
                "reason": "REQUIRED_COVERAGE_PRECEDES_PRIMARY_SOURCE_CUTOFF",
                **normalized,
            }
        )
    return normalized, defects


def _manifest_names(manifest: dict[str, Any]) -> set[str]:
    files = manifest.get("files", {})
    if isinstance(files, list):
        return {
            str(item.get("name", ""))
            for item in files
            if isinstance(item, dict) and item.get("name")
        }
    if isinstance(files, dict):
        return {str(name) for name in files}
    return set()


def _table_defects(
    fields: list[str],
    rows: list[dict[str, str]],
    required: set[str],
    *,
    school_key: str,
    table: str,
) -> list[dict[str, Any]]:
    defects: list[dict[str, Any]] = []
    missing = sorted(required - set(fields))
    if missing:
        defects.append({"reason": "MISSING_COLUMNS", "table": table, "columns": missing})
    for line, row in enumerate(rows, start=2):
        owner = row.get("source_program_key", "").strip()
        if owner and owner != school_key:
            defects.append(
                {
                    "reason": "WRONG_SOURCE_PROGRAM",
                    "table": table,
                    "line": line,
                    "source_program_key": owner,
                }
            )
    return defects


def _projection(
    ledger: list[dict[str, str]],
    opponents: list[dict[str, str]],
    venues: list[dict[str, str]],
    *,
    school_key: str = "",
    opponent_home_outside_responsibility: dict[str, dict[str, str]] | None = None,
) -> tuple[list[dict[str, str]], list[dict[str, Any]]]:
    opponent_home_outside_responsibility = (
        opponent_home_outside_responsibility or {}
    )
    names: dict[str, set[str]] = defaultdict(set)
    for row in opponents:
        key = row.get("canonical_opponent_key", "").strip()
        name = row.get("canonical_opponent_name", "").strip()
        if key and name:
            names[key].add(name)

    canonical_name: dict[str, str] = {}
    defects: list[dict[str, Any]] = []
    for key, values in names.items():
        if len(values) != 1:
            defects.append(
                {
                    "reason": "OPPONENT_CANONICAL_NAME_CONFLICT",
                    "canonical_opponent_key": key,
                    "names": sorted(values),
                }
            )
        else:
            canonical_name[key] = next(iter(values))

    venues_by_key: dict[str, list[dict[str, str]]] = defaultdict(list)
    for venue in venues:
        venue_key = venue.get("venue_key", "").strip()
        if venue_key:
            venues_by_key[venue_key].append(venue)

    projected: list[dict[str, str]] = []
    seen: set[str] = set()
    for row in ledger:
        game_id = project_game_id(row)
        if not game_id:
            defects.append({"reason": "BLANK_GAME_ID"})
            continue
        if game_id in seen:
            defects.append({"reason": "DUPLICATE_GAME_ID", "source_game_id": game_id})
            continue
        seen.add(game_id)

        opponent_key = _first(
            row,
            "normalized_opponent_key",
            "opponent_program_key",
            "stage2_opponent_key",
            "opponent_key",
            "canonical_opponent_key",
        )
        opponent_name = canonical_name.get(opponent_key, "")
        if not opponent_name:
            defects.append(
                {
                    "reason": "OPPONENT_AUTHORITY_MISSING",
                    "source_game_id": game_id,
                    "canonical_opponent_key": opponent_key,
                }
            )

        research_status, research_basis = _research_accounting(row)
        source_round, curated_round, round_note = _round_projection(row)
        literal_opponent_home = explicit_opponent_home_site(row)

        projected_date, date_note, date_defects = _legacy_date_projection(row, game_id)
        defects.extend(date_defects)
        projected_site = normalize_site(_first(
            row, "curated_site_type", "stage3b_site_type", "stage3a_final_site_type",
            "stage3a_final_han", "site_type",
        ))
        accepted_venue_key = _first(row, "accepted_venue_key")
        accepted_venue: dict[str, str] = {}
        if accepted_venue_key:
            candidates = venues_by_key.get(accepted_venue_key, [])
            try:
                accepted_venue = select_physical_venue_relationship(
                    candidates, game_date=projected_date, site_type=projected_site,
                    season_label=_first(row, "season_label", "season"),
                )
            except ValueError as exc:
                defects.append(
                    {
                        "reason": "ACCEPTED_VENUE_KEY_NOT_UNIQUE",
                        "source_game_id": game_id,
                        "accepted_venue_key": accepted_venue_key,
                        "matches": len(candidates),
                        "detail": str(exc),
                    }
                )

        if not research_status:
            supplemental = opponent_home_outside_responsibility.get(game_id)
            source_token = _first(row, "source_venue_token")
            accepted_physical_venue = _first(
                row,
                "stage3b_physical_venue_name",
                "stage3b_curated_venue_name",
                "stage3a_final_physical_venue_name",
                "stage3a_final_venue_name",
                "accepted_venue_name",
                "stage3a_curated_venue_name",
                "stage3a2_physical_venue_name",
                "stage3a3_physical_venue_name",
                "curated_venue_name",
                "venue_name",
            )
            if (
                supplemental
                and source_token
                and not accepted_physical_venue
                and not accepted_venue
            ):
                research_status = "RESEARCHED_PARTIAL"
                research_basis = supplemental.get("basis", "")

        administrative_status, administrative_note = (
            project_administrative_status(row)
        )
        projected_team_score, projected_opponent_score, score_note, score_defects = (
            _legacy_score_projection(row, game_id=game_id)
        )
        defects.extend(score_defects)
        literal_type = _first(row, "game_type", "structured_game_type")
        type_note = (
            f"Accepted original postseason game type={literal_type!r}; "
            "POSTSEASON is the controlled package taxonomy."
            if literal_type.upper() in {"CBI", "CIT"} else ""
        )
        source_postseason_note = (
            f"Accepted original source_postseason_text={row['source_postseason_text']!r}."
            if row.get("source_postseason_text", "").strip() else ""
        )
        raw_score_note = (
            f"Accepted original source_score_raw={row['source_score_raw']!r}."
            if row.get("source_score_raw", "").strip() else ""
        )
        if (not raw_score_note and bool(projected_team_score) != bool(projected_opponent_score)
                and row.get("status") == "RESEARCH_ACCEPTED_EARLY_IDENTITY"
                and row.get("source_score", "").strip()):
            raw_score_note = f"Accepted original source_score={row['source_score']!r}."
        # A contested historical locality may preserve a certain state but no
        # accepted city. The package requires paired normalized city/state.
        # Keep the accepted state explicitly in notes; do not pick either city.
        location_note = ""
        provisional_city = _first(
            row, "stage3b_venue_city", "stage3b_site_city", "stage3b_city", "curated_venue_city",
            "stage3a_final_venue_city", "stage3a_final_city", "accepted_city",
            "stage3a_site_city", "stage3a2_venue_city", "stage3a3_venue_city",
            "curated_city", "city", "venue_city",
        )
        provisional_state = _first(
            row, "stage3b_venue_state", "stage3b_site_state", "stage3b_state", "curated_venue_state",
            "stage3a_final_venue_state", "stage3a_final_state", "accepted_state",
            "stage3a_site_state", "stage3a2_venue_state", "stage3a3_venue_state",
            "curated_state", "state", "venue_state",
        )
        contested_state = ""
        accepted_neutral = accepted_contested_neutral_locality(row)
        documented = accepted_documented_neutral_partial_locality(row)
        if (documented and not provisional_city and not accepted_venue
                and research_status == "RESEARCHED_UNRESOLVED"
                and (provisional_state, research_basis) == documented[:2]):
            contested_state = provisional_state
            location_note = documented_neutral_partial_locality_note(documented)
        elif (accepted_neutral and not provisional_city and not accepted_venue
                and research_status == "RESEARCHED_UNRESOLVED"
                and (provisional_state, research_basis) == accepted_neutral[:2]):
            contested_state, accepted_basis, detail = accepted_neutral
            location_note = (
                "Accepted incomplete US locality: state=" + repr(contested_state)
                + "; city remains contested; source evidence=" + accepted_basis
                + "; accepted adjudication=" + detail
                + "; normalized city/state pair left blank without resolving history."
            )
        elif (not provisional_city and provisional_state and research_status == "RESEARCHED_PARTIAL"
            and "city contested" in research_basis.casefold()
            and not accepted_venue):
            contested_state = provisional_state
            location_note = (
                "Accepted incomplete US locality: state=" + repr(provisional_state)
                + "; city remains contested; source evidence=" + research_basis
                + "; normalized city/state pair left blank without resolving history."
            )

        projected.append(
            {
                "source_game_id": game_id,
                "source_program_key": _first(row, "source_program_key") or school_key,
                "source_era": _first(row, "source_era", "season_source"),
                "season_label": project_season_label(
                    _first(row, "season_label", "season")
                ),
                "game_date": projected_date,
                "source_opponent_label": _first(
                    row,
                    "source_opponent_label",
                    "source_opponent_text",
                    "source_opponent_field",
                    "source_opponent_literal",
                    "source_opponent_raw",
                ),
                "normalized_opponent_key": opponent_key,
                "normalized_opponent_name": opponent_name,
                "team_score": projected_team_score,
                "opponent_score": projected_opponent_score,
                "played_result": accepted_played_result(row),
                "overtime_periods": _project_overtime(
                    _first(row, "overtime_periods", "overtime", "source_overtime_token", "overtime_text")
                ),
                "source_site_candidate": _first(
                    row, "source_site_candidate", "source_site_token"
                ),
                "curated_site_type": normalize_site(
                    _first(
                        row,
                        "curated_site_type",
                        "stage3b_site_type",
                        "stage3a_final_site_type",
                        "stage3a_final_han",
                        "site_type",
                    )
                ),
                "source_venue_name": _first(row, "source_venue_name", "source_venue_token"),
                "curated_venue_name": _first(
                    row,
                    "stage3b_physical_venue_name",
                    "stage3b_curated_venue_name",
                    "stage3a_final_physical_venue_name",
                    "stage3a_final_venue_name",
                    "accepted_venue_name",
                    "stage3a_curated_venue_name",
                    "stage3a2_physical_venue_name",
                    "stage3a3_physical_venue_name",
                    "curated_venue_name",
                    "venue_name",
                )
                or accepted_venue.get("canonical_name", "").strip()
                or (literal_opponent_home[0] if literal_opponent_home else ""),
                "city": _first(
                    row,
                    "stage3b_venue_city",
                    "stage3b_site_city",
                    "stage3b_city",
                    "curated_venue_city",
                    "stage3a_final_venue_city",
                    "stage3a_final_city",
                    "accepted_city",
                    "stage3a_site_city",
                    "stage3a2_venue_city",
                    "stage3a3_venue_city",
                    "curated_city",
                    "city",
                    "venue_city",
                )
                or accepted_venue.get("city", "").strip()
                or (literal_opponent_home[1] if literal_opponent_home else ""),
                "state": ("" if contested_state else _first(
                    row,
                    "stage3b_venue_state",
                    "stage3b_site_state",
                    "stage3b_state",
                    "curated_venue_state",
                    "stage3a_final_venue_state",
                    "stage3a_final_state",
                    "accepted_state",
                    "stage3a_site_state",
                    "stage3a2_venue_state",
                    "stage3a3_venue_state",
                    "curated_state",
                    "state",
                    "venue_state",
                )
                or accepted_venue.get("state", "").strip()
                or (literal_opponent_home[2] if literal_opponent_home else "")),
                "country": _first(
                    row, "stage3b_venue_country", "stage3b_site_country", "stage3b_country", "curated_venue_country", "country", "venue_country"
                ),
                "event_or_tournament": _first(
                    row, "event_or_tournament", "stage3b_event_or_tournament", "stage3b_event_name", "stage3a3_event_name", "source_postseason_text", "source_event_context", "event"
                ),
                "source_round": source_round,
                "curated_game_type": effective_parent_game_type(row),
                "curated_postseason_round": curated_round,
                "source_page": _first(row, "source_page", "source_pdf_page", "primary_source_pdf_page", "source_locator")
                or accepted_structured_source_locator(row),
                "raw_text": first_literal(
                    row, "raw_text", "source_raw_text", "source_entry_literal", "source_raw_line", "source_line_raw", "guide_literal_row", "source_result_text", "source_literal_line", "literal_source_line", "raw_source_row", "literal_source"
                ),
                "normalization_status": _first(row, "normalization_status")
                or "RESEARCH_ACCEPTED",
                "administrative_status": administrative_status,
                "administrative_note": administrative_note,
                "notes": " ".join(part for part in (
                    _first(row, "notes", "stage1_notes"), round_note, score_note,
                    date_note, raw_score_note, type_note, location_note, source_postseason_note,
                    accepted_structured_source_note(row),
                    (
                        "Accepted source locator: " + repr(_first(row, "source_locator"))
                        if _first(row, "source_locator") and (row.get("raw_source_row") or row.get("literal_source"))
                        and _first(row, "source_locator") != _first(row, "source_page", "source_pdf_page", "primary_source_pdf_page", "source_locator")
                        else ""
                    ),
                    (
                        "Accepted literal overtime token: " + repr(_first(row, "source_overtime_token", "overtime_text", "overtime_periods", "overtime")) + "."
                        if re.fullmatch(r"(?:(\d+))?OT-", _first(row, "overtime_periods", "overtime", "source_overtime_token", "overtime_text").strip().upper()) else ""
                    ),
                    (
                        "Original institutional guide venue footnote: "
                        + repr(row["guide_exact_venue_note"].strip()) + "."
                        if row.get("guide_exact_venue_note", "").strip() else ""
                    ),
                ) if part),
                "site_research_status": research_status,
                "site_research_basis": research_basis if research_status else "",
            }
        )
        defects.extend(_semantic_projection_defects(row, projected[-1]))
    return projected, defects


def _round_projection(row: dict[str, str]) -> tuple[str, str, str]:
    """Preserve accepted postseason detail without violating controlled round vocab.

    For non-NCAA tournaments only Championship belongs in the curated field;
    earlier-round detail remains in source_round and, if source wording differs,
    in notes.  First Four -> Play-in is controlled-vocabulary normalization.
    """
    game_type = effective_parent_game_type(row)
    accepted = _first(row, "curated_postseason_round",
                      "stage3b_postseason_round", "postseason_round")
    source = _first(row, "source_round", "stage3b_source_round")
    if game_type == "NCAA_TOURNAMENT":
        curated = "Play-in" if accepted == "First Four" else accepted
    elif game_type in {"CONFERENCE_TOURNAMENT", "NIT", "POSTSEASON"}:
        curated = accepted if accepted == "Championship" else ""
    else:
        curated = ""
    evidence_note = (
        f"Accepted Stage 3B postseason round: {accepted}."
        if accepted and accepted != curated and source and accepted != source
        else ""
    )
    return source or accepted, curated, evidence_note


def _semantic_projection_defects(
    parent: dict[str, str], projected: dict[str, str],
) -> list[dict[str, str]]:
    """Independent population-level anti-loss checks for accepted source facts."""
    pairs = {
        "season_label": ("season_label", "season"),
        "source_opponent_label": (
            "source_opponent_label",
            "source_opponent_text",
            "source_opponent_field",
            "source_opponent_literal",
            "source_opponent_raw",
        ),
        "normalized_opponent_key": (
            "normalized_opponent_key",
            "opponent_program_key",
            "stage2_opponent_key",
            "opponent_key",
            "canonical_opponent_key",
        ),
        "team_score": ("team_score", "new_mexico_points", "air_force_points", "wagner_points", "dayton_score", "score_for", "source_points_for", "source_score_for"),
        "opponent_score": ("opponent_score", "opponent_points", "score_against", "source_points_against", "source_score_against"),
        "played_result": (
            "played_result",
            "on_court_result",
            "source_result",
            "result",
        ),
        "source_page": ("source_page", "source_pdf_page", "primary_source_pdf_page", "source_locator"),
        "overtime_periods": ("overtime_periods", "overtime", "source_overtime_token", "overtime_text"),
        "source_venue_name": ("source_venue_name", "source_venue_token"),
        "raw_text": ("raw_text", "source_raw_text", "source_entry_literal", "source_raw_line", "source_line_raw", "guide_literal_row", "source_result_text", "source_literal_line", "literal_source_line", "raw_source_row", "literal_source"),
    }
    defects = []
    game_id = projected["source_game_id"]
    pair = accepted_structured_points(parent)
    if pair is not None:
        for field, expected in zip(("team_score", "opponent_score", "played_result"),
                                   (*pair, accepted_played_result(parent))):
            if projected.get(field, "") != expected:
                defects.append({"reason": "ACCEPTED_STRUCTURED_FIELD_LOST",
                                "source_game_id": game_id, "field": field})
            pairs.pop(field)
        source_locator = accepted_structured_source_locator(parent)
        if source_locator and projected.get("source_page", "") != (
            _first(parent, *pairs["source_page"]) or source_locator
        ):
            defects.append({"reason": "ACCEPTED_SOURCE_FIELD_LOST",
                            "source_game_id": game_id, "field": "source_page"})
        structured_note = accepted_structured_source_note(parent)
        if structured_note and structured_note not in projected.get("notes", ""):
            defects.append({"reason": "ACCEPTED_SOURCE_FIELD_LOST",
                            "source_game_id": game_id, "field": "structured_source_evidence"})
    accepted_han = accepted_stage3a_han_debt(parent)
    if accepted_han is not None and (
        not all(accepted_han) or accepted_han != (
            projected["site_research_status"], projected["site_research_basis"]
        )
    ):
        defects.append({"reason": "ACCEPTED_SITE_RESEARCH_ACCOUNTING_LOST",
                        "source_game_id": game_id, "field": "stage3a_site_research_status"})
    event = _first(parent, "event_or_tournament", "stage3b_event_or_tournament", "stage3b_event_name", "stage3a3_event_name", "source_postseason_text", "source_event_context", "event")
    if parent.get("event", "").strip() and projected["event_or_tournament"] != event:
        defects.append({"reason": "ACCEPTED_SOURCE_FIELD_LOST", "source_game_id": game_id, "field": "event_or_tournament"})
    locator = _first(parent, "source_locator")
    if locator and (parent.get("raw_source_row") or parent.get("literal_source")) and (
        locator != projected["source_page"] and "Accepted source locator: " + repr(locator) not in projected["notes"]
    ):
        defects.append({"reason": "ACCEPTED_SOURCE_FIELD_LOST", "source_game_id": game_id, "field": "source_locator"})
    for target, aliases in pairs.items():
        original = (
            first_literal(parent, *aliases)
            if target == "raw_text"
            else _first(parent, *aliases)
        )
        if not original:
            continue
        if target == "season_label":
            expected = project_season_label(original)
        elif target == "overtime_periods":
            expected = _project_overtime(original)
        else:
            expected = original
        if projected[target] != expected:
            if target in {"team_score", "opponent_score"}:
                original_team = _first(
                    parent, "team_score", "new_mexico_points", "air_force_points", "wagner_points", "dayton_score", "score_for", "source_points_for", "source_score_for"
                )
                original_opponent = _first(
                    parent, "opponent_score", "opponent_points", "score_against", "source_points_against", "source_score_against"
                )
                projected_team = projected.get("team_score", "").strip()
                projected_opponent = projected.get("opponent_score", "").strip()
                if all(value.isdigit() for value in (
                    original_team,
                    original_opponent,
                    projected_team,
                    projected_opponent,
                )):
                    unordered_preserved = sorted(
                        (int(original_team), int(original_opponent))
                    ) == sorted(
                        (int(projected_team), int(projected_opponent))
                    )
                    result = projected.get("played_result", "").strip().upper()
                    if unordered_preserved and _score_result_consistent(
                        int(projected_team), int(projected_opponent), result
                    ):
                        continue
            defects.append({"reason": "ACCEPTED_SOURCE_FIELD_LOST",
                            "source_game_id": game_id, "field": target})

    if parent.get("source_event_context", "").strip():
        expected_event = _first(parent, "event_or_tournament", "stage3b_event_or_tournament",
                                "stage3b_event_name", "stage3a3_event_name",
                                "source_postseason_text", "source_event_context")
        if projected.get("event_or_tournament") != expected_event:
            defects.append({"reason":"ACCEPTED_SOURCE_FIELD_LOST", "source_game_id":game_id,"field":"event_or_tournament"})

    accepted_source_date = accepted_source_date_iso(parent)
    if accepted_source_date and projected.get("game_date") != accepted_source_date:
        defects.append({"reason":"ACCEPTED_SOURCE_FIELD_LOST", "source_game_id":game_id,"field":"game_date"})
    source_postseason = parent.get("source_postseason_text", "").strip()
    if source_postseason and source_postseason not in (
        projected.get("event_or_tournament", "") + " " + projected.get("notes", "")
    ):
        defects.append({"reason":"ACCEPTED_SOURCE_FIELD_LOST", "source_game_id":game_id,"field":"source_postseason_text"})

    parent_state = _first(parent, "stage3b_venue_state", "stage3b_site_state", "stage3b_state", "stage3a_final_venue_state", "stage3a_final_state")
    parent_city = _first(parent, "stage3b_venue_city", "stage3b_site_city", "stage3b_city", "stage3a_final_venue_city", "stage3a_final_city")
    if parent_state and not parent_city and not projected.get("state"):
        documented = accepted_documented_neutral_partial_locality(parent)
        notes = projected.get("notes", "")
        if documented:
            locality_preserved = documented_neutral_partial_locality_note(documented) in notes
        else:
            locality_preserved = f"state={parent_state!r}" in notes and "city remains contested" in notes
        if not locality_preserved:
            defects.append({"reason": "ACCEPTED_PARTIAL_LOCALITY_LOST", "source_game_id": game_id})

    effective_game_type = effective_parent_game_type(parent)
    if projected.get("curated_game_type", "").strip() != effective_game_type:
        defects.append({
            "reason": "ACCEPTED_GAME_TYPE_LOST",
            "source_game_id": game_id,
            "parent_value": effective_game_type,
            "package_value": projected.get("curated_game_type", "").strip(),
        })

    accepted_round = _first(parent, "curated_postseason_round",
                            "stage3b_postseason_round", "postseason_round")
    if accepted_round and all(
        accepted_round not in projected[field]
        for field in ("source_round", "curated_postseason_round", "notes")
    ):
        defects.append({"reason": "ACCEPTED_POSTSEASON_ROUND_LOST",
                        "source_game_id": game_id})
    for source_status in (
        "neutral_venue_research_status", "postseason_site_research_status"
    ):
        if parent.get(source_status, "").strip().upper() in {
            "HISTORICAL_LOCATION_ACCEPTED_EXACT_BUILDING_ENRICHMENT_UNRESOLVED",
            "OPPONENT_HOME_VENUE_OUTSIDE_TARGET_RESEARCH_RESPONSIBILITY",
        } and (not projected["site_research_status"]
               or not projected["site_research_basis"]):
            defects.append({"reason": "ACCEPTED_SITE_RESEARCH_ACCOUNTING_LOST",
                            "source_game_id": game_id, "field": source_status})
    return defects


def _opponent_home_accounting_projection_defects(
    games: list[dict[str, str]],
    reconciled: dict[str, dict[str, str]],
) -> list[dict[str, str]]:
    """Guard package accounting for reconciled material opponent-home literals."""

    defects: list[dict[str, str]] = []
    for game in games:
        game_id = game.get("source_game_id", "").strip()
        item = reconciled.get(game_id)
        if not item:
            continue
        if (
            normalize_game_type(game.get("curated_game_type", "")) != "REGULAR_SEASON"
            or normalize_site(game.get("curated_site_type", "")) != "OPPONENT_HOME"
        ):
            continue
        if (
            not game.get("source_venue_name", "").strip()
            or game.get("curated_venue_name", "").strip()
        ):
            continue
        expected_basis = item.get("basis", "").strip()
        if (
            game.get("site_research_status", "").strip() != "RESEARCHED_PARTIAL"
            or game.get("site_research_basis", "").strip() != expected_basis
        ):
            defects.append(
                {
                    "reason": "STAGE3A4_OPPONENT_HOME_PACKAGE_ACCOUNTING_LOST",
                    "source_game_id": game_id,
                }
            )
    return defects


def _project_package_opponents(
    ledger: list[dict[str, str]],
    games: list[dict[str, str]],
    opponents: list[dict[str, str]],
) -> tuple[list[dict[str, str]], list[dict[str, Any]], dict[str, int]]:
    """Materialize package-ready literal mappings from accepted legacy base labels.

    Legacy ledgers may preserve a decorated source literal separately from the
    Stage 2 base label used for identity resolution. The base label is authority
    only when the row explicitly carries both stage2_opponent_base_label and
    stage2_opponent_key and that exact pair has one unambiguous mapping in the
    durable opponents capsule. No decoration parsing or stripping occurs.
    """

    package_rows = [dict(row) for row in opponents]
    by_pair: dict[tuple[str, str], list[dict[str, str]]] = defaultdict(list)
    keys_by_label: dict[str, set[str]] = defaultdict(set)
    for row in opponents:
        label = row.get("source_opponent_label", "").strip()
        key = row.get("canonical_opponent_key", "").strip()
        if label and key:
            by_pair[(label, key)].append(row)
            keys_by_label[label].add(key)

    game_by_id = {
        row.get("source_game_id", "").strip(): row
        for row in games
        if row.get("source_game_id", "").strip()
    }
    grouped: dict[
        tuple[str, str], list[tuple[dict[str, str], dict[str, str]]]
    ] = defaultdict(list)
    defects: list[dict[str, Any]] = []

    for parent in ledger:
        game_id = project_game_id(parent)
        game = game_by_id.get(game_id)
        if game is None:
            continue
        literal = game.get("source_opponent_label", "").strip()
        projected_key = game.get("normalized_opponent_key", "").strip()
        if not literal or not projected_key:
            continue
        if (literal, projected_key) in by_pair:
            continue

        base_label = _first(parent, "stage2_opponent_base_label")
        stage2_key = _first(parent, "stage2_opponent_key")
        if not base_label and not stage2_key:
            continue
        if not base_label or not stage2_key:
            defects.append(
                {
                    "reason": "LEGACY_STAGE2_BASE_LABEL_AUTHORITY_INCOMPLETE",
                    "source_game_id": game_id,
                    "stage2_opponent_base_label": base_label,
                    "stage2_opponent_key": stage2_key,
                }
            )
            continue
        if stage2_key != projected_key:
            defects.append(
                {
                    "reason": "LEGACY_STAGE2_OPPONENT_KEY_CONFLICT",
                    "source_game_id": game_id,
                    "stage2_opponent_key": stage2_key,
                    "projected_opponent_key": projected_key,
                }
            )
            continue
        label_keys = keys_by_label.get(base_label, set())
        if label_keys != {stage2_key}:
            defects.append(
                {
                    "reason": "LEGACY_STAGE2_BASE_LABEL_KEY_AMBIGUOUS",
                    "source_game_id": game_id,
                    "stage2_opponent_base_label": base_label,
                    "stage2_opponent_key": stage2_key,
                    "capsule_keys": sorted(label_keys),
                }
            )
            continue
        candidates = by_pair.get((base_label, stage2_key), [])
        if len(candidates) != 1:
            defects.append(
                {
                    "reason": "LEGACY_STAGE2_BASE_LABEL_MAPPING_NOT_UNIQUE",
                    "source_game_id": game_id,
                    "stage2_opponent_base_label": base_label,
                    "stage2_opponent_key": stage2_key,
                    "matches": len(candidates),
                }
            )
            continue
        grouped[(literal, stage2_key)].append((parent, candidates[0]))

    added = 0
    for (literal, key), records in sorted(grouped.items()):
        base_rows = [record[1] for record in records]
        identity_fields = (
            "source_program_key",
            "canonical_opponent_key",
            "canonical_opponent_name",
            "current_d1",
            "resolution_status",
            "resolution_method",
            "user_choice",
            "audit_note",
        )
        signatures = {
            tuple(row.get(field, "").strip() for field in identity_fields)
            for row in base_rows
        }
        if len(signatures) != 1:
            defects.append(
                {
                    "reason": "LEGACY_STAGE2_BASE_LABEL_MAPPING_CONFLICT",
                    "source_opponent_label": literal,
                    "canonical_opponent_key": key,
                }
            )
            continue

        clone = dict(base_rows[0])
        seasons = sorted(
            {
                _first(parent, "season_label", "season")
                for parent, _ in records
                if _first(parent, "season_label", "season")
            }
        )
        clone["source_opponent_label"] = literal
        clone["canonical_opponent_key"] = key
        clone["games_with_source_label"] = str(len(records))
        clone["first_season"] = seasons[0] if seasons else ""
        clone["last_season"] = seasons[-1] if seasons else ""
        package_rows.append(clone)
        by_pair[(literal, key)].append(clone)
        added += 1

    return package_rows, defects, {
        "authoring_opponent_rows": len(opponents),
        "package_opponent_rows": len(package_rows),
        "legacy_literal_mapping_rows_added": added,
    }


def _mapping_defects(
    games: list[dict[str, str]],
    opponents: list[dict[str, str]],
) -> list[dict[str, Any]]:
    allowed = {
        (
            row.get("source_opponent_label", "").strip(),
            row.get("canonical_opponent_key", "").strip(),
        )
        for row in opponents
    }
    return [
        {
            "reason": "SOURCE_LABEL_OPPONENT_MAPPING_MISSING",
            "source_game_id": row["source_game_id"],
            "source_opponent_label": row["source_opponent_label"],
            "canonical_opponent_key": row["normalized_opponent_key"],
        }
        for row in games
        if (
            row["source_opponent_label"],
            row["normalized_opponent_key"],
        )
        not in allowed
    ]


def _venue_defects(
    games: list[dict[str, str]],
    venues: list[dict[str, str]],
) -> list[dict[str, Any]]:
    names: set[str] = set()
    for row in venues:
        canonical = row.get("canonical_name", "").strip()
        if canonical:
            names.add(_norm_name(canonical))
        for alias in row.get("aliases", "").split(";"):
            alias = alias.strip()
            if alias:
                names.add(_norm_name(alias))
    return [
        {
            "reason": "CURATED_VENUE_NOT_IN_AUTHORING_TABLE",
            "source_game_id": row["source_game_id"],
            "curated_venue_name": row["curated_venue_name"],
        }
        for row in games
        if row["curated_venue_name"]
        and _norm_name(row["curated_venue_name"]) not in names
    ]


def _notes(
    school_key: str,
    parent_sha: str,
    status: dict[str, Any],
    games: list[dict[str, str]],
    coverage: dict[str, str],
    institutional_scope: dict[str, Any] | None = None,
) -> str:
    types = Counter(row["curated_game_type"] for row in games)
    sites = Counter(row["curated_site_type"] for row in games)
    lines = [
        f"# {school_key} research package notes",
        "",
        "## Stage 4 deterministic authoring",
        "",
        f"- Stage 3B checkpoint SHA-256: {parent_sha}",
        f"- Research base SHA: {status.get('research_base_sha', '')}",
        f"- Stage 3B status: {status.get('status', '')}",
        f"- Competitive games: {len(games):,}",
        f"- Primary-source historical results cutoff: {coverage['primary_source_historical_cutoff']}",
        f"- Required completed-season cutoff: {coverage['required_completed_season_cutoff']}",
        "- Coverage cutoffs are explicit Research declarations; media-guide titles and filenames are not coverage inference rules.",
        "- Package authoring was mechanical from durable Stage 3B state; no historical research or reinterpretation was performed by Stage 4.",
    ]
    if institutional_scope:
        lines.extend([
            "",
            "## Complete institutional Research scope",
            "",
            f"- Program inception season: {institutional_scope.get('program_inception_season', '')}",
            f"- Accepted top-level/D-I scope: {institutional_scope.get('top_level_scope', '')}",
            f"- Publication universe: {institutional_scope.get('publication_universe', '')}",
            f"- Transition mode: {institutional_scope.get('transition_mode', '')}",
        ])
        parent = str(institutional_scope.get("parent_artifact_sha256", "")).strip()
        if parent:
            lines.append(f"- Preserved parent artifact SHA-256: {parent}")
        lines.append("- Top-level scope is classification authority and does not clip this ordinary institutional game universe.")
    lines.extend(["", "## Final game census", ""])
    lines.extend(f"- {key or '[blank]'}: {count:,}" for key, count in sorted(types.items()))
    lines.extend(["", "## Final H/A/N census", ""])
    lines.extend(f"- {key or '[blank]'}: {count:,}" for key, count in sorted(sites.items()))
    return "\n".join(lines) + "\n"

def _known_result_partial_score_evidence(
    raw: bytes, *, school_key: str, research_base_sha: str, ledger: list[dict[str, str]],
) -> dict[str, Any]:
    """Carry the accepted Stage 1 evidence only if the entire partial population agrees."""
    payload = json.loads(raw)
    if (payload.get("schema_version") != 1 or payload.get("school_key") != school_key
            or payload.get("research_base_sha") != research_base_sha
            or not isinstance(payload.get("games"), list)):
        raise ValueError("known-result partial-score evidence authority mismatch")
    partial = {
        project_game_id(row): row for row in ledger
        if bool(row.get("team_score", "").strip()) != bool(row.get("opponent_score", "").strip())
    }
    seen = set()
    for item in payload["games"]:
        gid = item.get("research_game_id")
        row = partial.get(gid)
        if row is None or gid in seen:
            raise ValueError("known-result partial-score population mismatch")
        seen.add(gid)
        known = row.get("team_score") or row.get("opponent_score")
        if (not known.isdigit()
                or item.get("result") not in {"W", "L", "T"}
                or item.get("result") != row.get("played_result")
                or item.get("season") != row.get("season_label")
                or item.get("team_score") != row.get("team_score")
                or item.get("opponent_score") != row.get("opponent_score")
                or item.get("missing_field") != ("opponent_score" if row.get("team_score") else "team_score")
                or item.get("evidence_kind") != "DIRECT_OUTCOME_STATEMENT"
                or item.get("aggregate_result_allocation_used") is not False
                or item.get("competitive_inclusion") is not True
                or row.get("game_inclusion") != "INCLUDED"
                or not item.get("source_citation") or item.get("source_citation") != row.get("source_citation")
                or not item.get("literal_source_row") or item.get("literal_source_row") != row.get("raw_text")
                or not item.get("direct_outcome_excerpt")
                or item["direct_outcome_excerpt"] not in item["literal_source_row"]
                or not item.get("outcome_adjudication")):
            raise ValueError("known-result partial-score evidence disagrees with ledger: " + str(gid))
    if seen != set(partial):
        raise ValueError("known-result partial-score population mismatch")
    return payload


def _source_notes(
    school_key: str,
    ledger: list[dict[str, str]],
    archive: zipfile.ZipFile,
    prefix: str,
    coverage: dict[str, str],
    early_history: dict[str, Any] | None = None,
    aggregate_coverage: dict[str, Any] | None = None,
    institutional_scope: dict[str, Any] | None = None,
) -> str:
    kinds = Counter(
        _first(row, "source_kind")
        for row in ledger
        if _first(row, "source_kind")
    )
    urls = sorted(
        {
            url
            for row in ledger
            for field in ("source_url", "primary_source_url", "official_schedule_url")
            if (url := row.get(field, "").strip())
        }
    )
    lines = [
        f"# {school_key} source notes",
        "",
        "Generated mechanically from durable Research checkpoint evidence. Literal row-level evidence remains preserved in source-games.csv.",
        "",
        "## Research coverage declaration",
        "",
        f"- Primary-source historical results cutoff: {coverage['primary_source_historical_cutoff']}",
        f"- Required completed-season cutoff: {coverage['required_completed_season_cutoff']}",
        "- These cutoffs come from explicit Research source inventory and target coverage. A media-guide title or filename never establishes the results cutoff.",
    ]
    if institutional_scope:
        lines.extend(
            [
                "",
                "## Complete institutional Research scope",
                "",
                "The following structured scope authority was carried from the Research checkpoint.",
                "",
                "```json",
                json.dumps(institutional_scope, indent=2, sort_keys=True),
                "```",
            ]
        )
    if early_history:
        lines.extend(
            [
                "",
                "## Early-history uncertainty",
                "",
                "The following structured payload is carried unchanged from the "
                "independently verified Stage 1 terminal-debt closeout.",
                "",
                "```json",
                json.dumps(early_history, indent=2, sort_keys=True),
                "```",
            ]
        )
    if aggregate_coverage and aggregate_coverage.get("kind") == SOURCE_ACKNOWLEDGED_KIND:
        proof = json.loads(archive.read(prefix + SOURCE_ACKNOWLEDGED_PROOF))
        lines.extend([
            "", "## Source-acknowledged unidentified game coverage gap", "",
            "Explicit unidentified institutional results remain outside the identified competitive "
            "game universe. Institutional totals may include noncompetitive results or administrative "
            "awards; no aggregate difference is inferred as games.", "", "```json",
            json.dumps({"coverage": aggregate_coverage, "audit_authority": proof},
                       indent=2, sort_keys=True), "```",
        ])
    elif aggregate_coverage:
        lines.extend(
            [
                "",
                "## Research-exhausted institutional aggregate coverage gap",
                "",
                "This is season-level historical accounting, not one or more game records.",
                "The official season record and separately identified games are "
                "not interchangeable. Do not allocate unidentified games to invented "
                "dates, opponents, or scores. Any accounting_contradictions entries "
                "are diagnostic source conflicts only; their deltas must never be "
                "treated as missing-game counts, overlap identities, or result allocations.",
                "Any terminal_source_accounting_uncertainties entries preserve possible "
                "source-accounting error and an additional unidentified loss as uncertainty, "
                "not an established game count.",
                "",
                "```json",
                json.dumps(aggregate_coverage, indent=2, sort_keys=True),
                "```",
            ]
        )
    partial_member = prefix + "known-result-partial-score-evidence.json"
    if partial_member in archive.namelist():
        # The original Stage 3B manifest was already verified by the author.
        layout = resolve_stage3b_parent_layout(archive)
        status = json.loads(archive.read(layout["status_path"]))
        raw = archive.read(partial_member)
        evidence = _known_result_partial_score_evidence(
            raw, school_key=school_key, research_base_sha=status["research_base_sha"],
            ledger=ledger,
        )
        lines.extend([
            "", "## Known-result partial-score evidence", "",
            "The following accepted Stage 1 evidence is carried from the manifested parent checkpoint without filling missing scores.",
            "", "- Evidence member SHA-256: " + sha256_bytes(raw), "",
            "```json", json.dumps(evidence, indent=2, sort_keys=True), "```",
        ])
    lines.extend(["", "## Durable row-level source families", ""])
    lines.extend(f"- {key}: {count:,} game rows" for key, count in sorted(kinds.items()))
    if urls:
        lines.extend(["", "## Row-level source URLs", ""])
        lines.extend(f"- {url}" for url in urls)

    for name in sorted(archive.namelist()):
        if not name.startswith(prefix) or not name.endswith("source-register.json"):
            continue
        try:
            register = json.loads(archive.read(name))
        except (json.JSONDecodeError, UnicodeDecodeError):
            continue
        sources = register.get("sources", []) if isinstance(register, dict) else []
        if not sources:
            continue
        lines.extend(["", f"## Durable source register: {name[len(prefix):]}", ""])
        for source in sources:
            if not isinstance(source, dict):
                continue
            label = (
                source.get("title")
                or source.get("artifact")
                or source.get("path")
                or source.get("type")
                or "source"
            )
            detail = source.get("url") or source.get("use") or ""
            lines.append(f"- {label}" + (f" — {detail}" if detail else ""))
    return "\n".join(lines) + "\n"


def _institutional_scope_payload(
    archive: zipfile.ZipFile,
    prefix: str,
    manifest: dict[str, Any],
    *,
    school_key: str,
    research_base_sha: str,
) -> tuple[dict[str, Any] | None, list[dict[str, Any]], dict[str, Any]]:
    logical = AUTHORING_DIR + "/" + INSTITUTIONAL_SCOPE_AUTHORING_FILE
    member = prefix + logical
    if member not in archive.namelist():
        return None, [], {"present": False}

    defects: list[dict[str, Any]] = []
    if logical not in _manifest_names(manifest):
        defects.append({"reason": "INSTITUTIONAL_SCOPE_NOT_MANIFESTED", "name": logical})
    raw = archive.read(member)
    try:
        payload = json.loads(raw)
    except (json.JSONDecodeError, UnicodeDecodeError):
        return None, defects + [{"reason": "INSTITUTIONAL_SCOPE_INVALID_JSON"}], {
            "present": True,
            "sha256": sha256_bytes(raw),
        }

    if not isinstance(payload, dict):
        defects.append({"reason": "INSTITUTIONAL_SCOPE_INVALID_STRUCTURE"})
        return payload, defects, {"present": True, "sha256": sha256_bytes(raw)}

    if payload.get("schema_version") != 1 or payload.get("kind") != "COMPLETE_INSTITUTIONAL_RESEARCH_SCOPE_V1":
        defects.append({"reason": "INSTITUTIONAL_SCOPE_SCHEMA_INVALID"})
    if payload.get("school_key") != school_key:
        defects.append({"reason": "INSTITUTIONAL_SCOPE_SCHOOL_MISMATCH"})
    if payload.get("research_base_sha") != research_base_sha:
        defects.append({"reason": "INSTITUTIONAL_SCOPE_RESEARCH_BASE_MISMATCH"})

    inception = str(payload.get("program_inception_season", "")).strip()
    try:
        project_season_label(inception)
    except ValueError:
        defects.append({"reason": "INSTITUTIONAL_SCOPE_INCEPTION_INVALID"})

    top_level_scope = str(payload.get("top_level_scope", "")).strip()
    if not top_level_scope:
        defects.append({"reason": "INSTITUTIONAL_SCOPE_TOP_LEVEL_SCOPE_MISSING"})
    if payload.get("publication_universe") != "INCEPTION_THROUGH_PRESENT":
        defects.append({"reason": "INSTITUTIONAL_SCOPE_PUBLICATION_UNIVERSE_INVALID"})

    mode = str(payload.get("transition_mode", "")).strip()
    if mode not in {"NEW_LANE", "IN_PROGRESS_RETROFIT", "FROZEN_SUCCESSOR"}:
        defects.append({"reason": "INSTITUTIONAL_SCOPE_TRANSITION_MODE_INVALID"})
    if payload.get("preservation_rule") != "PRESERVE_ACCEPTED_PARENT_WORK_EXCEPT_GENUINE_CONTRADICTION":
        defects.append({"reason": "INSTITUTIONAL_SCOPE_PRESERVATION_RULE_INVALID"})
    parent_sha = str(payload.get("parent_artifact_sha256", "")).strip().lower()
    if mode in {"IN_PROGRESS_RETROFIT", "FROZEN_SUCCESSOR"} and not re.fullmatch(r"[0-9a-f]{64}", parent_sha):
        defects.append({"reason": "INSTITUTIONAL_SCOPE_PARENT_HASH_REQUIRED"})
    if mode == "NEW_LANE" and parent_sha and not re.fullmatch(r"[0-9a-f]{64}", parent_sha):
        defects.append({"reason": "INSTITUTIONAL_SCOPE_PARENT_HASH_INVALID"})

    return payload, defects, {
        "present": True,
        "sha256": sha256_bytes(raw),
        "program_inception_season": inception,
        "top_level_scope": top_level_scope,
        "publication_universe": payload.get("publication_universe", ""),
        "transition_mode": mode,
        "parent_artifact_sha256": parent_sha,
    }



SOURCE_ACKNOWLEDGED_KIND = "STAGE1_SEASON_COVERAGE_V1"
SOURCE_ACKNOWLEDGED_CLASS = "SOURCE_ACKNOWLEDGED_UNIDENTIFIED_GAME_GAP"
SOURCE_ACKNOWLEDGED_PROOF = "stage4-authoring/source-acknowledged-coverage-proof.json"


def _source_acknowledged_coverage(archive, prefix, manifest, payload, raw, *,
                                  school_key, research_base_sha, ledger):
    """Validate the distinct source-explicit Stage 1 exception without aggregate inference."""
    from tempfile import TemporaryDirectory
    from research_stage1_coverage_gap import audit_checkpoint, WORDS

    def require(condition, message):
        if not condition:
            raise ValueError(message)

    names = _manifest_names(manifest)
    def read(logical):
        require(logical in names and archive.namelist().count(prefix + logical) == 1,
                "unmanifested or ambiguous source-acknowledged authority: " + logical)
        return archive.read(prefix + logical)

    proof = json.loads(read(SOURCE_ACKNOWLEDGED_PROOF))
    require(proof.get("kind") == "SOURCE_ACKNOWLEDGED_COVERAGE_PROOF_V1"
            and proof.get("school_key") == school_key
            and proof.get("research_base_sha") == research_base_sha
            and proof.get("coverage_sha256") == sha256_bytes(raw),
            "source-acknowledged authority identity mismatch")
    def authority(name, digest_key):
        data = read("stage1-coverage-authority/" + name)
        require(sha256_bytes(data) == proof.get(digest_key),
                "source-acknowledged authority hash mismatch: " + name)
        return data

    parent = authority("audited-parent.zip", "audit_checkpoint_sha256")
    complete = authority("complete-checkpoint.zip", "complete_checkpoint_sha256")
    audit = json.loads(authority("audit-report.json", "audit_report_sha256"))
    close = json.loads(authority("closeout-status.json", "closeout_status_sha256"))
    require(close.get("stage1_complete") is True and close.get("status") == "COMPLETE"
            and close.get("school_key") == school_key
            and close.get("research_base_sha") == research_base_sha
            and close.get("terminal_coverage_gap_class") == SOURCE_ACKNOWLEDGED_CLASS
            and close.get("audited_parent_zip_sha256") == proof["audit_checkpoint_sha256"]
            and close.get("complete_checkpoint_zip_sha256") == proof["complete_checkpoint_sha256"]
            and close.get("audit_report_sha256") == proof["audit_report_sha256"]
            and close.get("audit_status") == "ELIGIBLE_FOR_SOURCE_ACKNOWLEDGED_COVERAGE_GAP"
            and close.get("game_rows_added_for_missing_games") == 0
            and close.get("anonymous_canonical_game_ids") == 0,
            "source-acknowledged Stage 1 closeout identity mismatch")
    with TemporaryDirectory() as directory:
        path = Path(directory) / "audited-parent.zip"
        path.write_bytes(parent)
        replay = audit_checkpoint(path, evidence_member=proof["evidence_member"],
                                  expected_sha256=proof["audit_checkpoint_sha256"])
    require(replay == audit and replay.get("status") == "ELIGIBLE_FOR_SOURCE_ACKNOWLEDGED_COVERAGE_GAP"
            and not replay.get("defects") and replay.get("school") == school_key
            and replay.get("research_base_sha") == research_base_sha,
            "source-acknowledged permanent audit replay mismatch")
    with zipfile.ZipFile(io.BytesIO(parent)) as z:
        root = next(n.rsplit("/", 1)[0] + "/" for n in z.namelist()
                    if n.endswith("/stage1-manifest.json"))
        original_ledger = z.read(root + "structured-stage1-ledger.csv")
        residuals = json.loads(z.read(root + "blocking-residuals.json"))
    with zipfile.ZipFile(io.BytesIO(complete)) as z:
        paths = z.namelist()
        require(len(paths) == len(set(paths)) and not z.testzip(),
                "invalid Stage 1 complete archive")
        manifests = [n for n in paths if n.endswith("/stage1-manifest.json")
                     and n.count("/") == 1]
        require(len(manifests) == 1, "ambiguous Stage 1 complete manifest")
        root = manifests[0].rsplit("/", 1)[0] + "/"
        cm = json.loads(z.read(manifests[0]))
        tracked = cm.get("members", {})
        require(cm.get("stage1_complete") is True and isinstance(tracked, dict)
                and set(paths) == {manifests[0]} | {root + n for n in tracked},
                "Stage 1 complete manifest population mismatch")
        for name, item in tracked.items():
            data = z.read(root + name)
            require(sha256_bytes(data) == item.get("sha256")
                    and len(data) == item.get("size", item.get("bytes")),
                    "Stage 1 complete member mismatch: " + name)
        require(z.read(root + "structured-stage1-ledger.csv") == original_ledger
                and root + "source-acknowledged-coverage-gaps.json" in paths,
                "Stage 1 closeout altered identified ledger or omitted terminal gap")
    _, old_rows = _csv_bytes(original_ledger)
    def population(rows):
        return Counter((project_game_id(r), project_season_label(r.get("season_label", "")))
                       for r in rows)
    require(ledger is not None and population(ledger) == population(old_rows)
            and len(ledger) == replay["identified_competitive_games"] == close.get("accepted_games"),
            "source-acknowledged identified game population changed")
    gaps = payload.get("gaps")
    require(isinstance(gaps, list) and gaps and all(isinstance(g, dict) for g in gaps),
            "invalid source-acknowledged gap population")
    by_season = {g["season"]: g for g in replay["source_coverage_gaps"]}
    require(len(gaps) == len(by_season) == close.get("terminal_coverage_gap_seasons")
            and {g.get("season") for g in gaps} == set(by_season),
            "source-acknowledged season population mismatch")
    for gap in gaps:
        season = gap["season"]
        audited = by_season[season]
        require(gap.get("class") == SOURCE_ACKNOWLEDGED_CLASS
                and gap.get("unidentified_games") == audited["remaining_unidentified_count"]
                and gap.get("identified_competitive_games") == audited["identified_game_rows"]
                and gap.get("source_note") == audited["source_note"]
                and gap.get("official_aggregate") == audited["source_heading"],
                "source-acknowledged season evidence mismatch: " + season)
        detail = next(r.get("detail", {}) for r in residuals if r.get("season") == season)
        outcomes = ("unidentified_wins", "unidentified_losses", "unidentified_ties")
        if any(k in gap for k in outcomes):
            actual = [gap.get(k, 0) for k in outcomes]
            require(all(type(x) is int and x >= 0 for x in actual)
                    and sum(actual) == gap["unidentified_games"],
                    "source-acknowledged outcome arithmetic mismatch: " + season)
            if any(k in detail for k in outcomes):
                expected = [int(detail.get(k, 0)) for k in outcomes]
            else:
                # Only an explicit unknown-opponent clause can supply outcomes.
                note = audited["source_note"]
                clause = re.search(
                    r"((?:\b(?:\d+|one|two|three|four|five|six|seven|eight|nine|ten)\s+"
                    r"(?:wins?|loss(?:es)?|ties?)(?:\s*,?\s*(?:and\s+)?))+)"
                    r"(?:vs\.?|versus|against)\s+(?:unknown|unidentified|unnamed)\s+"
                    r"(?:teams?|opponents?)\b", note, re.I)
                require(clause is not None and audited["identified_recovered_from_gap"] == 0,
                        "source-acknowledged outcomes lack explicit authority: " + season)
                expected = [0, 0, 0]
                for number, kind in re.findall(r"(\w+)\s+(wins?|loss(?:es)?|ties?)",
                                               clause.group(1), re.I):
                    expected[0 if kind.lower().startswith("win") else
                             1 if kind.lower().startswith("loss") else 2] += (
                        int(number) if number.isdecimal() else WORDS[number.lower()])
            require(actual == expected, "source-acknowledged outcomes differ from audit: " + season)
    return {"present": True, "sha256": sha256_bytes(raw),
            "classification": SOURCE_ACKNOWLEDGED_CLASS,
            "audit_sha256": proof["audit_report_sha256"],
            "stage1_complete_checkpoint_sha256": proof["complete_checkpoint_sha256"],
            "seasons": sorted(by_season),
            "unidentified_games": replay["unidentified_games_not_added"],
            "accounting_contradiction_seasons": []}


def _aggregate_coverage_payload(
    archive: zipfile.ZipFile,
    prefix: str,
    manifest: dict[str, Any],
    *,
    school_key: str,
    research_base_sha: str,
    ledger: list[dict[str, str]] | None = None,
) -> tuple[dict[str, Any] | None, list[dict[str, Any]], dict[str, Any]]:
    logical = AUTHORING_DIR + "/" + AGGREGATE_COVERAGE_AUTHORING_FILE
    member = prefix + logical
    # Issue #732: exact independently verified Stage 1 handoff 0036, not an
    # aggregate gap. Its original bytes and possible-loss caveat are authority.
    owner_source_accounting_case = (
        school_key == "fresno-state"
        and research_base_sha == "087ac5dedc65780b65b7ae8d61e239d2033e2eea"
    )
    if member not in archive.namelist():
        if owner_source_accounting_case:
            return None, [{"reason": "OWNER_SOURCE_ACCOUNTING_MISSING"}], {"present": False}
        return None, [], {"present": False}
    defects: list[dict[str, Any]] = []
    if logical not in _manifest_names(manifest):
        defects.append({"reason": "AGGREGATE_COVERAGE_NOT_MANIFESTED", "name": logical})
    raw = archive.read(member)
    try:
        payload = json.loads(raw)
    except (json.JSONDecodeError, UnicodeDecodeError):
        return None, [{"reason": "AGGREGATE_COVERAGE_INVALID_JSON"}], {"present": True}

    if owner_source_accounting_case or (
        isinstance(payload, dict) and "terminal_source_accounting_uncertainties" in payload
    ):
        # The fixed hash is from 0036 verify-closeout and sealed handoff, not
        # from the supplied checkpoint. Reject altered bytes, wrong base/school,
        # missing manifest, or mixed/ordinary coverage substituted for this case.
        if not owner_source_accounting_case or sha256_bytes(raw) != (
            "b492f7ee8955ce37aa34fb5330f2ed96d67247bf9e3a392a555991aa004f9278"
        ):
            defects.append({"reason": "OWNER_SOURCE_ACCOUNTING_AUTHORITY_MISMATCH"})
        return payload, defects, {
            "present": True,
            "sha256": sha256_bytes(raw),
            "seasons": [],
            "unidentified_games": 0,
            "accounting_contradiction_seasons": [],
            "terminal_source_accounting_uncertainty_seasons": ["1965-66"] if not defects else [],
            "independent_additional_loss_possible": True if not defects else None,
            "unidentified_game_count_asserted": False if not defects else None,
        }

    if isinstance(payload, dict) and payload.get("kind") == SOURCE_ACKNOWLEDGED_KIND:
        try:
            summary = _source_acknowledged_coverage(
                archive, prefix, manifest, payload, raw, school_key=school_key,
                research_base_sha=research_base_sha, ledger=ledger,
            )
            return payload, defects, summary
        except (ValueError, KeyError, TypeError, OSError, AttributeError, StopIteration,
                zipfile.BadZipFile, csv.Error) as exc:
            return payload, defects + [{"reason": "SOURCE_ACKNOWLEDGED_COVERAGE_INVALID",
                                        "detail": str(exc)}], {"present": True}

    entries = payload.get("coverage") if isinstance(payload, dict) else None
    accounting = payload.get("accounting_contradictions", []) if isinstance(payload, dict) else []
    if (
        not isinstance(payload, dict)
        or payload.get("schema_version") != 1
        or not isinstance(entries, list)
        or not isinstance(accounting, list)
        or not (entries or accounting)
        or (not entries and not all(isinstance(item, dict)
                and item.get("accounting_schema") == ACCOUNTING_SCHEMA for item in accounting))
    ):
        defects.append({"reason": "AGGREGATE_COVERAGE_INVALID_STRUCTURE"})
        entries = [] if not isinstance(entries, list) else entries
        accounting = [] if not isinstance(accounting, list) else accounting

    if isinstance(payload, dict) and ("eligibility_exclusions" in payload or "composed_component_audit_sha256" in payload):
        exclusions = payload.get("eligibility_exclusions")
        if (not isinstance(exclusions, list) or not re.fullmatch(r"[0-9a-f]{64}",str(payload.get("composed_component_audit_sha256","")))
            or ledger is None):
            defects.append({"reason": "COMPOSED_EXCLUSION_PAYLOAD_INVALID"})
        else:
            excluded_ids = set()
            included_ids = {project_game_id(row) for row in ledger}
            for item in exclusions:
                if (not isinstance(item,dict) or not item.get("candidate_id")
                    or item["candidate_id"] in excluded_ids or item["candidate_id"] in included_ids
                    or item.get("disposition") != "OWNER_APPROVED_NONADMISSION_UNRESOLVED_VARSITY_ELIGIBILITY"
                    or item.get("competitive_eligibility_established") is not False
                    or item.get("claims_game_never_played") is not False):
                    defects.append({"reason":"COMPOSED_EXCLUSION_PAYLOAD_MISMATCH"})
                else:
                    excluded_ids.add(item["candidate_id"])
    years: set[str] = set()
    for item in entries:
        if not isinstance(item, dict):
            defects.append({"reason": "AGGREGATE_COVERAGE_INVALID_ITEM"})
            continue
        season = str(item.get("season", "")).strip()
        if not season or season in years:
            defects.append({"reason": "AGGREGATE_COVERAGE_DUPLICATE_SEASON", "season": season})
        years.add(season)
        if item.get("school_key") != school_key or item.get("research_base_sha") != research_base_sha:
            defects.append({"reason": "AGGREGATE_COVERAGE_AUTHORITY_MISMATCH", "season": season})
        if item.get("terminal_classification") != "EARLY_HISTORY_AGGREGATE_RECONCILED_GAP":
            defects.append({"reason": "AGGREGATE_COVERAGE_TERMINAL_MISMATCH", "season": season})
        if not re.fullmatch(r"[0-9a-f]{64}", str(item.get("audit_sha256", ""))):
            defects.append({"reason": "AGGREGATE_COVERAGE_AUDIT_HASH_INVALID", "season": season})
        official = item.get("institutional_record", {})
        named = item.get("identified_record", {})
        missing = item.get("unidentified_record", {})
        if item.get("coverage_schema") == OVERLAP_SCHEMA:
            try:
                validate_overlap_record(item)
                uncertainty_logical = AUTHORING_DIR + "/" + EARLY_HISTORY_AUTHORING_FILE
                if uncertainty_logical not in _manifest_names(manifest) or ledger is None:
                    raise ValueError("OVERLAP_UNCERTAINTY_AUTHORITY_MISSING")
                uncertainty_payload = json.loads(archive.read(prefix + uncertainty_logical))
                if (uncertainty_payload.get("school_key") != school_key
                    or uncertainty_payload.get("research_base_sha") != research_base_sha
                    or uncertainty_payload.get("audit_sha256") != item["uncertainty_audit_sha256"]):
                    raise ValueError("OVERLAP_UNCERTAINTY_AUTHORITY_MISMATCH")
                class_b_ids = {x["research_game_id"] for x in uncertainty_payload["class_b"]}
                class_a_seasons = {project_season_label(x["season"]) for x in uncertainty_payload["class_a"]}
                target = project_season_label(season)
                season_rows = [row for row in ledger
                               if project_season_label(row.get("season_label", "")) == target]
                counts = Counter()
                unknown_ids = []
                for row in season_rows:
                    team_score, opp_score, played, known = early_history_row_result(row, school_key)
                    if known:
                        counts[played] += 1
                    elif not team_score and not opp_score:
                        unknown_ids.append(project_game_id(row))
                    else:
                        raise ValueError("OVERLAP_PARTIAL_UNKNOWN_RESULT")
                if (target in class_a_seasons
                    or sorted(unknown_ids) != item["identified_unknown_result_ids"]
                    or not set(unknown_ids) <= class_b_ids
                    or counts["T"] or counts["W"] != named["wins"]
                    or counts["L"] != named["losses"] or len(season_rows) != named["games"]):
                    raise ValueError("OVERLAP_LEDGER_OR_CLASS_B_MISMATCH")
            except (KeyError, ValueError, TypeError, AttributeError, OSError) as exc:
                defects.append({"reason": "AGGREGATE_COVERAGE_OVERLAP_INVALID", "season": season, "detail": str(exc)})
            continue
        if item.get("coverage_schema") is not None or any(
            key in item for key in ("identified_unknown_result_ids", "known_result_remainder",
                                    "uncertainty_audit_sha256")):
            defects.append({"reason": "AGGREGATE_COVERAGE_UNSUPPORTED_SCHEMA", "season": season})
        if (
            not all(isinstance(record, dict) for record in (official, named, missing))
            or any(
                not isinstance(record.get(key), int) or record[key] < 0
                for record in (official, named, missing)
                for key in ("wins", "losses", "games")
            )
            or any(
                official[key] - named[key] != missing[key]
                for key in ("wins", "losses", "games")
            )
            or official.get("wins", 0) + official.get("losses", 0) != official.get("games", -1)
            or named.get("wins", 0) + named.get("losses", 0) != named.get("games", -1)
            or missing.get("wins", 0) + missing.get("losses", 0) != missing.get("games", -1)
            or not missing.get("games", 0)
        ):
            defects.append({"reason": "AGGREGATE_COVERAGE_ARITHMETIC_INVALID", "season": season})

    accounting_years: set[str] = set()
    for item in accounting:
        if not isinstance(item, dict):
            defects.append({"reason": "ACCOUNTING_CONTRADICTION_INVALID_ITEM"})
            continue
        season = str(item.get("season", "")).strip()
        if not season or season in accounting_years:
            defects.append({"reason": "ACCOUNTING_CONTRADICTION_DUPLICATE_SEASON", "season": season})
        accounting_years.add(season)
        if season in years:
            defects.append({"reason": "HISTORICAL_ACCOUNTING_SEASON_OVERLAP", "season": season})
        if item.get("school_key") != school_key or item.get("research_base_sha") != research_base_sha:
            defects.append({"reason": "ACCOUNTING_CONTRADICTION_AUTHORITY_MISMATCH", "season": season})
        if item.get("terminal_classification") != "EARLY_HISTORY_SOURCE_ACCOUNTING_CONTRADICTION":
            defects.append({"reason": "ACCOUNTING_CONTRADICTION_TERMINAL_MISMATCH", "season": season})
        if not re.fullmatch(r"[0-9a-f]{64}", str(item.get("audit_sha256", ""))):
            defects.append({"reason": "ACCOUNTING_CONTRADICTION_AUDIT_HASH_INVALID", "season": season})
        official = item.get("institutional_record", {})
        named = item.get("identified_record", {})
        delta = item.get("mechanical_delta", {})
        if item.get("accounting_schema") == ACCOUNTING_SCHEMA:
            try:
                validate_composed_accounting_entry(item)
                if ledger is None:
                    raise ValueError("COMPOSED_ACCOUNTING_LEDGER_MISSING")
                season_rows = [r for r in ledger if project_season_label(r.get("season_label", "")) == project_season_label(season)]
                tally = Counter(early_history_row_result(r, school_key)[2] for r in season_rows)
                if (len(season_rows) != named["games"] or tally["W"] != named["wins"]
                    or tally["L"] != named["losses"] or tally["T"] != named.get("ties", 0)
                    or tally["W"] + tally["L"] + tally["T"] != len(season_rows)):
                    raise ValueError("COMPOSED_ACCOUNTING_LEDGER_MISMATCH")
            except (KeyError, ValueError, TypeError, AttributeError) as exc:
                defects.append({"reason": "COMPOSED_ACCOUNTING_INVALID", "season": season, "detail": str(exc)})
            continue
        if item.get("accounting_schema") is not None:
            defects.append({"reason": "ACCOUNTING_UNSUPPORTED_SCHEMA", "season": season})
        if (
            not all(isinstance(record, dict) for record in (official, named, delta))
            or any(
                not isinstance(record.get(key), int)
                for record in (official, named, delta)
                for key in ("wins", "losses", "games")
            )
            or official.get("wins", 0) < 0
            or official.get("losses", 0) < 0
            or official.get("games", 0) < 0
            or named.get("wins", 0) < 0
            or named.get("losses", 0) < 0
            or named.get("games", 0) < 0
            or official.get("wins", 0) + official.get("losses", 0) != official.get("games", -1)
            or named.get("wins", 0) + named.get("losses", 0) != named.get("games", -1)
            or any(
                official[key] - named[key] != delta[key]
                for key in ("wins", "losses", "games")
            )
        ):
            defects.append({"reason": "ACCOUNTING_CONTRADICTION_ARITHMETIC_INVALID", "season": season})

    return payload, defects, {
        "present": True,
        "sha256": sha256_bytes(raw),
        "seasons": sorted(years),
        "unidentified_games": sum(
            item.get("unidentified_record", {}).get("games", 0)
            for item in entries
            if isinstance(item, dict)
        ),
        "accounting_contradiction_seasons": sorted(accounting_years),
    }


def _early_history_payload(
    archive: zipfile.ZipFile,
    prefix: str,
    manifest: dict[str, Any],
    *,
    school_key: str,
    research_base_sha: str,
) -> tuple[dict[str, Any] | None, list[dict[str, Any]], dict[str, Any]]:
    logical = AUTHORING_DIR + "/" + EARLY_HISTORY_AUTHORING_FILE
    member = prefix + logical
    if member not in archive.namelist():
        return None, [], {"present": False}

    defects: list[dict[str, Any]] = []
    if logical not in _manifest_names(manifest):
        defects.append(
            {
                "reason": "EARLY_HISTORY_AUTHORING_MEMBER_NOT_MANIFESTED",
                "name": logical,
            }
        )
    data = archive.read(member)
    try:
        payload = json.loads(data)
    except (json.JSONDecodeError, UnicodeDecodeError):
        return (
            None,
            defects
            + [
                {
                    "reason": "INVALID_EARLY_HISTORY_AUTHORING_JSON",
                    "name": logical,
                }
            ],
            {"present": True, "sha256": sha256_bytes(data)},
        )
    if not isinstance(payload, dict):
        defects.append(
            {
                "reason": "INVALID_EARLY_HISTORY_AUTHORING_PAYLOAD",
                "name": logical,
            }
        )
        return payload, defects, {"present": True, "sha256": sha256_bytes(data)}

    if payload.get("school_key") != school_key:
        defects.append(
            {
                "reason": "EARLY_HISTORY_SCHOOL_KEY_MISMATCH",
                "value": payload.get("school_key"),
            }
        )
    if payload.get("research_base_sha") != research_base_sha:
        defects.append(
            {
                "reason": "EARLY_HISTORY_RESEARCH_BASE_MISMATCH",
                "value": payload.get("research_base_sha"),
            }
        )
    if payload.get("terminal_classifications") != {
        "class_a": "EARLY_HISTORY_UNQUANTIFIED_SEASON_COVERAGE",
        "class_b": "EARLY_HISTORY_IDENTIFIED_GAME_RESULT_UNKNOWN",
    }:
        defects.append({"reason": "EARLY_HISTORY_TERMINAL_CLASSIFICATIONS_INVALID"})
    audit_sha = str(payload.get("audit_sha256", "")).strip()
    if not re.fullmatch(r"[0-9a-f]{64}", audit_sha):
        defects.append({"reason": "EARLY_HISTORY_AUDIT_SHA_INVALID"})

    class_a = payload.get("class_a", [])
    class_b = payload.get("class_b", [])
    if not isinstance(class_a, list) or not isinstance(class_b, list):
        defects.append({"reason": "EARLY_HISTORY_CLASS_COLLECTION_INVALID"})
        class_a, class_b = [], []

    class_a_seasons = sorted(
        str(item.get("season", "")).strip()
        for item in class_a
        if isinstance(item, dict) and str(item.get("season", "")).strip()
    )
    class_b_game_ids = sorted(
        str(item.get("research_game_id", "")).strip()
        for item in class_b
        if isinstance(item, dict)
        and str(item.get("research_game_id", "")).strip()
    )
    if len(class_a_seasons) != len(set(class_a_seasons)):
        defects.append({"reason": "EARLY_HISTORY_DUPLICATE_CLASS_A_SEASON"})
    if len(class_b_game_ids) != len(set(class_b_game_ids)):
        defects.append({"reason": "EARLY_HISTORY_DUPLICATE_CLASS_B_GAME_ID"})

    return (
        payload,
        defects,
        {
            "present": True,
            "sha256": sha256_bytes(data),
            "audit_sha256": audit_sha,
            "class_a_seasons": class_a_seasons,
            "class_b_game_ids": class_b_game_ids,
        },
    )


def _uncertain_inception_payload(archive, prefix, manifest, *, school_key, research_base_sha, ledger, early_history, institutional_scope):
    logical = AUTHORING_DIR + "/" + COVERAGE_BASENAME
    member = prefix + logical
    proof = (early_history or {}).get("uncertain_inception_coverage")
    if proof is None and member not in archive.namelist():
        return None, [], {"present": False}
    try:
        if (proof is None or logical not in _manifest_names(manifest)
            or archive.namelist().count(member) != 1 or institutional_scope is not None):
            raise ValueError("CARRIED_UNCERTAIN_INCEPTION_MISSING_OR_CONFLICTING_AUTHORITY")
        raw = archive.read(member)
        summary = validate_carried_coverage(raw, proof=proof, school=school_key, base=research_base_sha,
            identified_games=[(project_game_id(r), project_season_label(r.get("season_label", ""))) for r in ledger])
        return raw, [], {"present": True, **summary}
    except (ValueError, TypeError, KeyError, AttributeError, UnicodeError) as exc:
        return None, [{"reason": "UNCERTAIN_INCEPTION_COVERAGE_INVALID", "detail": str(exc)}], {"present": True}


def inspect_checkpoint(
    school_key: str,
    checkpoint: Path,
    *,
    primary_source_historical_cutoff: str = "",
    required_completed_season_cutoff: str = "",
    allow_preflight_ready: bool = False,
) -> dict[str, Any]:
    parent = checkpoint.read_bytes()
    parent_sha = sha256_bytes(parent)
    with zipfile.ZipFile(io.BytesIO(parent)) as archive:
        layout = resolve_stage3b_parent_layout(
            archive,
            allow_durability_preflight_blocked=allow_preflight_ready,
        )
        manifest = validate_checkpoint_manifest(archive, layout)
        status = json.loads(archive.read(layout["status_path"]))
        _, ledger = _csv_bytes(archive.read(layout["ledger_path"]))
        coverage, coverage_defects = _coverage_declaration(
            status,
            primary_source_historical_cutoff=primary_source_historical_cutoff,
            required_completed_season_cutoff=required_completed_season_cutoff,
        )
        research_base_sha = status.get(
            "research_base_sha", manifest.get("research_base_sha", "")
        )
        (
            opponent_home_responsibility,
            opponent_home_responsibility_defects,
            opponent_home_responsibility_summary,
        ) = reconcile_opponent_home_outside_responsibility(
            archive,
            layout["prefix"],
            manifest,
            ledger,
            normalize_game_type=normalize_game_type,
            normalize_site=normalize_site,
            project_game_id=project_game_id,
        )
        (
            early_history,
            early_history_defects,
            early_history_summary,
        ) = _early_history_payload(
            archive,
            layout["prefix"],
            manifest,
            school_key=school_key,
            research_base_sha=research_base_sha,
        )
        (
            aggregate_coverage,
            aggregate_coverage_defects,
            aggregate_coverage_summary,
        ) = _aggregate_coverage_payload(
            archive, layout["prefix"], manifest,
            school_key=school_key, research_base_sha=research_base_sha, ledger=ledger,
        )
        (
            institutional_scope,
            institutional_scope_defects,
            institutional_scope_summary,
        ) = _institutional_scope_payload(
            archive, layout["prefix"], manifest,
            school_key=school_key, research_base_sha=research_base_sha,
        )

        _, uncertain_defects, uncertain_summary = _uncertain_inception_payload(
            archive, layout["prefix"], manifest, school_key=school_key,
            research_base_sha=research_base_sha, ledger=ledger,
            early_history=early_history, institutional_scope=institutional_scope,
        )
        members = {
            filename: layout["prefix"] + AUTHORING_DIR + "/" + filename
            for filename in AUTHORING_FILES
        }
        missing = [
            filename
            for filename, member in members.items()
            if member not in archive.namelist()
        ]
        continuity_defects = checkpoint_continuity_defects(archive)
        result: dict[str, Any] = {
            "schema_version": 1,
            "school_key": school_key,
            "stage": "STAGE_4_AUTHORING_PREFLIGHT",
            "status": "PASS" if not missing else "STAGE4_AUTHORING_INPUT_INCOMPLETE",
            "stage3b_checkpoint_sha256": parent_sha,
            "stage3b_parent_topology": layout["topology"],
            "stage3b_status": status.get("status", ""),
            "research_base_sha": research_base_sha,
            "ledger_rows": len(ledger),
            "authoring_members": members,
            "missing_authoring_files": missing,
            "coverage": coverage,
            "early_history_uncertainty": early_history_summary,
            **({"uncertain_inception_coverage": uncertain_summary} if uncertain_summary["present"] else {}),
            "stage3a4_opponent_home_responsibility": (
                opponent_home_responsibility_summary
            ),
            **({"historical_season_coverage": aggregate_coverage_summary}
               if aggregate_coverage else {}),
            **({"institutional_scope": institutional_scope_summary}
               if institutional_scope else {}),
            "defects": (
                list(coverage_defects)
                + early_history_defects
                + aggregate_coverage_defects
                + institutional_scope_defects
                + uncertain_defects
                + opponent_home_responsibility_defects
                + continuity_defects
            ),
        }
        if missing:
            return result

        manifest_names = _manifest_names(manifest)
        for filename in AUTHORING_FILES:
            logical = AUTHORING_DIR + "/" + filename
            if logical not in manifest_names:
                result["defects"].append(
                    {"reason": "AUTHORING_MEMBER_NOT_MANIFESTED", "name": logical}
                )

        opp_fields, opponents = _csv_bytes(archive.read(members["opponents.csv"]))
        (
            opp_fields, opponents, opponent_schema_defects,
            opponent_schema_summary,
        ) = _opponent_authoring_schema_compatibility(opp_fields, opponents)
        venue_fields, venues = _csv_bytes(archive.read(members["venues.csv"]))
        conf_fields, conferences = _csv_bytes(archive.read(members["conferences.csv"]))
        try:
            chronology = checkpoint_accounting(
                archive, layout["prefix"], manifest, school_key=school_key,
                research_base_sha=research_base_sha,
            )
            if (chronology is not None and status.get("research_base_sha")
                    and manifest.get("research_base_sha")
                    and status["research_base_sha"] != manifest["research_base_sha"]):
                raise ValueError("Stage 3B chronology Research base conflict")
            chronology_report = accounting_report(
                chronology, venues, school_key=school_key,
                research_base_sha=research_base_sha, required=True,
            )
            result["principal_chronology_accounting"] = chronology_report
            result["defects"].extend(
                {"reason": "PRINCIPAL_CHRONOLOGY_ACCOUNTING_INVALID", "detail": error}
                for error in chronology_report["errors"]
            )
        except ValueError as exc:
            result["defects"].append({"reason": "PRINCIPAL_CHRONOLOGY_ACCOUNTING_INVALID", "detail": str(exc)})
        games, projection_defects = _projection(
            ledger,
            opponents,
            venues,
            school_key=school_key,
            opponent_home_outside_responsibility=(
                opponent_home_responsibility
                if not opponent_home_responsibility_defects
                else {}
            ),
        )
        projection_defects.extend(
            _opponent_home_accounting_projection_defects(
                games,
                (
                    opponent_home_responsibility
                    if not opponent_home_responsibility_defects
                    else {}
                ),
            )
        )
        (
            package_opponents,
            opponent_compatibility_defects,
            opponent_compatibility_summary,
        ) = _project_package_opponents(ledger, games, opponents)
        projection_defects.extend(opponent_compatibility_defects)
        if early_history:
            by_game_id = {row["source_game_id"]: row for row in games}
            for game_id in early_history_summary.get("class_b_game_ids", []):
                projected = by_game_id.get(game_id)
                if projected is None:
                    result["defects"].append(
                        {
                            "reason": "EARLY_HISTORY_CLASS_B_GAME_MISSING",
                            "source_game_id": game_id,
                        }
                    )
                    continue
                if (
                    projected.get("team_score", "").strip()
                    or projected.get("opponent_score", "").strip()
                    or projected.get("played_result", "").strip()
                ):
                    result["defects"].append(
                        {
                            "reason": "EARLY_HISTORY_CLASS_B_RESULT_NOT_BLANK",
                            "source_game_id": game_id,
                        }
                    )

        result["defects"].extend(
            _table_defects(
                opp_fields,
                package_opponents,
                OPPONENT_FIELDS,
                school_key=school_key,
                table="opponents.csv",
            )
        )
        result["defects"].extend(
            _table_defects(
                venue_fields,
                venues,
                VENUE_FIELDS,
                school_key=school_key,
                table="venues.csv",
            )
        )
        result["defects"].extend(
            _table_defects(
                conf_fields,
                conferences,
                CONFERENCE_FIELDS,
                school_key=school_key,
                table="conferences.csv",
            )
        )
        result["defects"].extend(opponent_schema_defects)
        result["defects"].extend(projection_defects)
        result["defects"].extend(_mapping_defects(games, package_opponents))
        result["defects"].extend(_venue_defects(games, venues))

        for line, row in enumerate(package_opponents, start=2):
            value = row.get("current_d1", "").strip().casefold()
            if value not in D1_VALUES | NON_D1_VALUES:
                result["defects"].append(
                    {
                        "reason": "INVALID_CURRENT_D1",
                        "table": "opponents.csv",
                        "line": line,
                        "value": row.get("current_d1", ""),
                    }
                )

        if status.get("school_key") and status.get("school_key") != school_key:
            result["defects"].append(
                {
                    "reason": "SCHOOL_KEY_MISMATCH",
                    "checkpoint_school_key": status.get("school_key"),
                }
            )
        stage3b_status = str(status.get("status", "")).strip().upper()
        stage3b_ready_for_preflight = (
            allow_preflight_ready
            and stage3b_preflight_admissible_status(
                status,
                allow_durability_blocked=True,
            )
        )
        if stage3b_status != "COMPLETE" and not stage3b_ready_for_preflight:
            result["defects"].append(
                {
                    "reason": "STAGE3B_NOT_COMPLETE",
                    "status": status.get("status", ""),
                }
            )

        result.update(
            {
                "status": "PASS"
                if not result["defects"]
                else "STAGE4_AUTHORING_INPUT_INVALID",
                "opponent_rows": len(package_opponents),
                "authoring_opponent_rows": len(opponents),
                "legacy_opponent_compatibility": opponent_compatibility_summary,
                "legacy_opponent_schema_compatibility": opponent_schema_summary,
                "venue_rows": len(venues),
                "conference_rows": len(conferences),
                "projected_source_games": len(games),
            }
        )
        return result


def author(
    school_key: str,
    checkpoint: Path,
    main_sha: str,
    output_dir: Path,
    *,
    primary_source_historical_cutoff: str = "",
    required_completed_season_cutoff: str = "",
) -> dict[str, Any]:
    preflight = inspect_checkpoint(
        school_key,
        checkpoint,
        primary_source_historical_cutoff=primary_source_historical_cutoff,
        required_completed_season_cutoff=required_completed_season_cutoff,
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    write_json(output_dir / "stage4-authoring-preflight.json", preflight)
    if preflight["status"] != "PASS":
        return preflight

    parent = checkpoint.read_bytes()
    package = output_dir / "package"
    if package.exists():
        shutil.rmtree(package)
    package.mkdir(parents=True)

    with zipfile.ZipFile(io.BytesIO(parent)) as archive:
        layout = resolve_stage3b_parent_layout(archive)
        status = json.loads(archive.read(layout["status_path"]))
        _, ledger = _csv_bytes(archive.read(layout["ledger_path"]))
        manifest = validate_checkpoint_manifest(archive, layout)
        chronology = checkpoint_accounting(
            archive, layout["prefix"], manifest, school_key=school_key,
            research_base_sha=preflight["research_base_sha"], required=True,
        )
        (
            opponent_home_responsibility,
            opponent_home_responsibility_defects,
            _opponent_home_responsibility_summary,
        ) = reconcile_opponent_home_outside_responsibility(
            archive,
            layout["prefix"],
            manifest,
            ledger,
            normalize_game_type=normalize_game_type,
            normalize_site=normalize_site,
            project_game_id=project_game_id,
        )
        if opponent_home_responsibility_defects:
            raise ValueError(
                "Stage 3A-4 opponent-home accounting reconciliation defects: "
                + json.dumps(
                    opponent_home_responsibility_defects[:10],
                    sort_keys=True,
                )
            )
        early_member = (
            layout["prefix"]
            + AUTHORING_DIR
            + "/"
            + EARLY_HISTORY_AUTHORING_FILE
        )
        early_history = (
            json.loads(archive.read(early_member))
            if early_member in archive.namelist()
            else None
        )
        aggregate_member = (
            layout["prefix"] + AUTHORING_DIR + "/"
            + AGGREGATE_COVERAGE_AUTHORING_FILE
        )
        aggregate_coverage = (
            json.loads(archive.read(aggregate_member))
            if aggregate_member in archive.namelist()
            else None
        )
        institutional_scope_member = (
            layout["prefix"] + AUTHORING_DIR + "/" + INSTITUTIONAL_SCOPE_AUTHORING_FILE
        )
        institutional_scope = (
            json.loads(archive.read(institutional_scope_member))
            if institutional_scope_member in archive.namelist()
            else None
        )
        members = {
            filename: layout["prefix"] + AUTHORING_DIR + "/" + filename
            for filename in AUTHORING_FILES
        }
        opp_fields, opponents = _csv_bytes(archive.read(members["opponents.csv"]))
        (
            opp_fields, opponents, opponent_schema_defects,
            _,
        ) = _opponent_authoring_schema_compatibility(opp_fields, opponents)
        if opponent_schema_defects:
            raise ValueError(
                "Stage 4 opponent authoring schema conflict: "
                + json.dumps(opponent_schema_defects[:10], sort_keys=True)
            )
        venue_fields, venues = _csv_bytes(archive.read(members["venues.csv"]))
        games, defects = _projection(
            ledger,
            opponents,
            venues,
            school_key=school_key,
            opponent_home_outside_responsibility=opponent_home_responsibility,
        )
        defects.extend(
            _opponent_home_accounting_projection_defects(
                games,
                opponent_home_responsibility,
            )
        )
        package_opponents, opponent_compatibility_defects, _ = (
            _project_package_opponents(ledger, games, opponents)
        )
        defects.extend(opponent_compatibility_defects)
        defects.extend(_mapping_defects(games, package_opponents))
        if defects:
            raise ValueError(
                "Stage 4 source-game projection defects: "
                + json.dumps(defects[:10], sort_keys=True)
            )
        accepted_venue_keys_by_game = {
            project_game_id(row): _first(
                row, "stage3b_venue_key", "stage3a_final_venue_key", "accepted_venue_key"
            )
            for row in ledger
        }
        refreshed_venues, venue_summary_refresh = refresh_venue_assignment_summaries(
            games, venues, accepted_venue_keys_by_game=accepted_venue_keys_by_game
        )
        write_json(output_dir / "stage4-venue-summary-refresh.json", venue_summary_refresh)
        locator_evidence = boise_source_locator_evidence(
            school_key, sha256_bytes(parent), ledger, games,
        )
        _write_csv(package / "source-games.csv", SOURCE_GAME_FIELDS, games)
        _write_csv(package / "opponents.csv", opp_fields, package_opponents)
        _write_csv(package / "venues.csv", venue_fields, refreshed_venues)
        (package / "conferences.csv").write_bytes(archive.read(members["conferences.csv"]))
        from home_arena_presentation import checkpoint_card_authority, card_authority_marker, card_authority_block
        card_authority = checkpoint_card_authority(archive, layout["prefix"], manifest, school_key)
        (package / "notes.md").write_text(
            _notes(
                school_key,
                sha256_bytes(parent),
                status,
                games,
                preflight["coverage"],
                institutional_scope,
            ) + card_authority_marker(card_authority),
            encoding="utf-8",
        )
        (package / "source-notes.md").write_text(
            _source_notes(
                school_key,
                ledger,
                archive,
                layout["prefix"],
                preflight["coverage"],
                early_history,
                aggregate_coverage,
                institutional_scope,
            ) + (coverage_block(archive.read(layout["prefix"] + AUTHORING_DIR + "/" + COVERAGE_BASENAME))
                 if preflight.get("uncertain_inception_coverage", {}).get("present") else "")
              + accounting_block(chronology) + card_authority_block(card_authority) + locator_evidence,
            encoding="utf-8",
        )

    closeout_status = closeout(
        school_key,
        package,
        checkpoint,
        main_sha,
        output_dir / "closeout",
    )
    result = {
        "schema_version": 1,
        "school_key": school_key,
        "stage": "STAGE_4",
        "status": closeout_status["status"],
        "stage3b_checkpoint_sha256": sha256_bytes(parent),
        "research_base_sha": preflight["research_base_sha"],
        "coverage": preflight["coverage"],
        "early_history_uncertainty": preflight["early_history_uncertainty"],
        **({"uncertain_inception_coverage": preflight["uncertain_inception_coverage"]}
           if "uncertain_inception_coverage" in preflight else {}),
        "venue_summary_refresh": venue_summary_refresh,
        "package_dir": str(package),
        "closeout": closeout_status,
        "repository_mutations": 0,
    }
    write_json(output_dir / "stage4-status.json", result)
    return result


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Deterministic Research Stage 4 package authoring and closeout."
    )
    sub = parser.add_subparsers(dest="command", required=True)

    preflight = sub.add_parser("preflight")
    preflight.add_argument("school_key")
    preflight.add_argument("stage3b_checkpoint", type=Path)
    preflight.add_argument("--output-dir", type=Path)
    preflight.add_argument("--primary-source-historical-cutoff", default="")
    preflight.add_argument("--required-completed-season-cutoff", default="")

    author_p = sub.add_parser("author")
    author_p.add_argument("school_key")
    author_p.add_argument("stage3b_checkpoint", type=Path)
    author_p.add_argument("--main-sha", required=True)
    author_p.add_argument("--output-dir", type=Path)
    author_p.add_argument("--primary-source-historical-cutoff", default="")
    author_p.add_argument("--required-completed-season-cutoff", default="")

    args = parser.parse_args()
    output = args.output_dir or Path(".research") / args.school_key / "stage4"
    try:
        if args.command == "preflight":
            result = inspect_checkpoint(
                args.school_key,
                args.stage3b_checkpoint,
                primary_source_historical_cutoff=args.primary_source_historical_cutoff,
                required_completed_season_cutoff=args.required_completed_season_cutoff,
                allow_preflight_ready=True,
            )
            output.mkdir(parents=True, exist_ok=True)
            write_json(output / "stage4-authoring-preflight.json", result)
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["status"] == "PASS" else 2

        result = author(
            args.school_key,
            args.stage3b_checkpoint,
            args.main_sha,
            output,
            primary_source_historical_cutoff=args.primary_source_historical_cutoff,
            required_completed_season_cutoff=args.required_completed_season_cutoff,
        )
        print(json.dumps(result, indent=2, sort_keys=True))
        return (
            0
            if result["status"] == "COMPLETE_OWNER_NON_D1_SANITY_SCAN_READY"
            else 2
        )
    except (
        OSError,
        ValueError,
        KeyError,
        json.JSONDecodeError,
        zipfile.BadZipFile,
    ) as exc:
        print(f"FAIL: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
