#!/usr/bin/env python3
"""
Safely ingest one curated school's source-games.csv into the global data layers.

Default mode is DRY RUN. Nothing is written unless --apply is supplied.

Usage:
    python tools/ingest_school.py missouri
    python tools/ingest_school.py missouri --apply

Optional repository root:
    python tools/ingest_school.py missouri --repo /path/to/college-basketball-history

Current responsibilities:
- Match source rows to existing canonical games conservatively.
- Create new canonical games only when no same-season team-pair candidate exists.
- Add missing source assertions.
- Detect field disagreements on confidently matched games.
- Refuse to apply if any identity matches require review.
- Preserve permanent canonical_game_id values.
- Run tools/validate_data.py after an applied write.

Important:
- A score/site/etc. disagreement does NOT create a second canonical game.
- This script does not silently overwrite canonical facts from a new source.
- Conflicting evidence is appended to discrepancies.csv for later review.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import os
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path
from game_assertion_store import append_game_assertions, read_game_assertions
from expansion_identity_dispositions import load_frozen_identity_bindings
from partial_score_authority import source_score_authority
from zero_delta_expansion_stage2 import (
    normalized_inherited_discrepancies,
    ZERO_DELTA_DISCREPANCY_AUDIT_MARKER,
)

from administrative_status import administrative_status_errors
from frozen_venue_authority import (
    SEMANTIC_PHASE_POST_RECONCILIATION,
    SEMANTIC_PHASE_PRE_INGEST,
    load_frozen_venue_split_authority,
    sealed_post_reconciliation_semantic_delta,
    sealed_pre_ingest_semantic_delta,
)
from conference_reference import history_errors, registry_by_key
from location_safety import (
    append_note,
    assertion_drift,
    atomic_location_enrichments,
    location_pair_status,
    registry_fallback_marker,
    source_location_preflight,
    venue_names_for_city_contamination,
)
from ncaa_safety import canonical_ncaa_errors
from program_history import (
    NCAA_NON_APPEARANCE_QUALIFIER_MARKER,
    history_scope_errors,
    partition_stage2_source_rows,
    source_declares_ncaa_nonappearance_qualifier,
)
from home_location_exception_authority import HOME_LOCATION_EXCEPTION_MARKER
from site_completeness import (
    has_supported_foreign_locality,
    researched_unresolved_home_location,
    researched_unresolved_home_venue,
)
from venue_reference import (
    load_global_venue_reference,
    normalized_venue_name,
    registered_opponent_home_venue,
    school_venue_reference_errors,
)


CONFIDENT = "CONFIDENT_MATCH"
REVIEW = "REVIEW"
NEW_GAME = "NEW_GAME"

# Reserved internal metadata channel. NUL cannot occur in a CSV venue label, so
# ordinary name lookup can never collide with this key.
FROZEN_VENUE_SPLIT_AUTHORITY_KEY = "\x00frozen-source-game-venue-authority"
REGISTERED_VENUE_NAME_PERIODS_FIELD = "\x00registered-venue-name-periods"
REGISTERED_OPPONENT_HOME_GLOBAL_VENUES_KEY = "\x00registered-opponent-home-global-venues"

CANONICAL_FIELDS = [
    "canonical_game_id",
    "season_label",
    "game_date",
    "date_precision",
    "team_a_key",
    "team_b_key",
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
]

ASSERTION_FIELDS = [
    "assertion_id",
    "canonical_game_id",
    "source_program_key",
    "source_game_id",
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
    "match_status",
    "match_method",
]

DISCREPANCY_FIELDS = [
    "discrepancy_id",
    "canonical_game_id",
    "field_name",
    "source_a_program_key",
    "source_a_value",
    "source_b_program_key",
    "source_b_value",
    "canonical_value",
    "status",
    "resolution_basis",
    "notes",
]


def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        raise FileNotFoundError(path)
    with path.open(newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def write_csv(path: Path, fieldnames: list[str], rows: list[dict[str, str]]) -> None:
    tmp = path.with_suffix(path.suffix + ".tmp")
    with tmp.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow({field: row.get(field, "") for field in fieldnames})
    tmp.replace(path)


def ordered_pair(a: str, b: str) -> tuple[str, str]:
    return tuple(sorted((a.strip(), b.strip())))


def source_scores_in_canonical_orientation(row: dict[str, str]) -> tuple[str, str]:
    school = row.get("source_program_key", "").strip()
    opp = row.get("normalized_opponent_key", "").strip()
    team_a, _ = ordered_pair(school, opp)
    school_score = row.get("team_score", "").strip()
    opp_score = row.get("opponent_score", "").strip()
    return (school_score, opp_score) if team_a == school else (opp_score, school_score)


def source_result_winner(
    row: dict[str, str],
) -> tuple[bool, str]:
    """
    Return (result_is_known, winner_team_key).

    Scores are authoritative for played on-court results when both are known.
    If scores are unknown, a curated W/L/T result can still preserve a known
    historical outcome, including a scoreless administrative forfeit.
    """
    school = row.get("source_program_key", "").strip()
    opp = row.get("normalized_opponent_key", "").strip()
    school_score = row.get("team_score", "").strip()
    opp_score = row.get("opponent_score", "").strip()

    if school_score and opp_score:
        school_score_int = int(school_score)
        opp_score_int = int(opp_score)
        if school_score_int > opp_score_int:
            return True, school
        if opp_score_int > school_score_int:
            return True, opp
        return True, ""

    played_result = row.get("played_result", "").strip().upper()
    if played_result == "W":
        return True, school
    if played_result == "L":
        return True, opp
    if played_result == "T":
        return True, ""

    if (
        row.get("administrative_status", "").strip() == "FORFEIT"
        and not played_result
    ):
        # Derive an administrative winner only from explicit literal evidence.
        # Do not convert this into a completed on-court W/L or invent scores.
        awards = {
            label.upper()
            for label in re.findall(
                r"\b([WL])\s+by\s+forfeit\b",
                row.get("raw_text", ""),
                re.IGNORECASE,
            )
        }
        if awards == {"W"}:
            return True, school
        if awards == {"L"}:
            return True, opp

    return False, ""


def source_site_to_canonical(row: dict[str, str]) -> tuple[str, str]:
    school = row.get("source_program_key", "").strip()
    opp = row.get("normalized_opponent_key", "").strip()
    team_a, team_b = ordered_pair(school, opp)
    site = row.get("curated_site_type", "").strip()

    if site == "SOURCE_PROGRAM_HOME":
        return ("TEAM_A_HOME" if team_a == school else "TEAM_B_HOME", school)
    if site == "OPPONENT_HOME":
        return ("TEAM_A_HOME" if team_a == opp else "TEAM_B_HOME", opp)
    if site == "NEUTRAL":
        return ("NEUTRAL", "")
    return ("UNKNOWN", "")


def scores_match(source: dict[str, str], canonical: dict[str, str]) -> bool:
    src_a, src_b = source_scores_in_canonical_orientation(source)
    return (
        src_a != ""
        and src_b != ""
        and src_a == canonical.get("team_a_score", "").strip()
        and src_b == canonical.get("team_b_score", "").strip()
    )


def identify_game(
    source: dict[str, str],
    candidates: list[dict[str, str]],
) -> tuple[str, str, str]:
    if not candidates:
        return NEW_GAME, "", "NO_SAME_SEASON_TEAM_PAIR"

    src_date = source.get("game_date", "").strip()

    same_score = [c for c in candidates if scores_match(source, c)]

    if src_date:
        same_date = [c for c in candidates if c.get("game_date", "").strip() == src_date]

        if len(same_date) == 1:
            dated = same_date[0]
            if scores_match(source, dated):
                return CONFIDENT, dated["canonical_game_id"], "UNIQUE_PAIR_SEASON_DATE_SCORE"

            # Historical official sources can shift dates by a day. Preserve that
            # useful behavior, but never let a same-season score collision many
            # days away override a real exact-date candidate.
            if (
                len(same_score) == 1
                and same_score[0]["canonical_game_id"] != dated["canonical_game_id"]
            ):
                score_date = same_score[0].get("game_date", "").strip()
                day_gap = None
                if score_date:
                    try:
                        day_gap = abs(
                            (
                                dt.date.fromisoformat(src_date)
                                - dt.date.fromisoformat(score_date)
                            ).days
                        )
                    except ValueError:
                        day_gap = None

                if day_gap is not None and day_gap <= 1:
                    return (
                        CONFIDENT,
                        same_score[0]["canonical_game_id"],
                        "UNIQUE_PAIR_SEASON_SCORE_OVERRIDES_CONFLICTING_EXACT_DATE",
                    )

            return CONFIDENT, dated["canonical_game_id"], "UNIQUE_PAIR_SEASON_DATE"

        if len(same_date) > 1:
            same_date_score = [c for c in same_date if scores_match(source, c)]
            if len(same_date_score) == 1:
                return (
                    CONFIDENT,
                    same_date_score[0]["canonical_game_id"],
                    "PAIR_SEASON_DATE_PLUS_SCORE_DISAMBIGUATION",
                )
            return REVIEW, "", "MULTIPLE_PAIR_SEASON_DATE_CANDIDATES"

    if len(same_score) == 1:
        candidate = same_score[0]
        can_date = candidate.get("game_date", "").strip()

        if not src_date or not can_date:
            return (
                CONFIDENT,
                candidate["canonical_game_id"],
                "UNIQUE_PAIR_SEASON_SCORE_DATE_INCOMPLETE",
            )

        if src_date != can_date:
            try:
                day_gap = abs(
                    (
                        dt.date.fromisoformat(src_date)
                        - dt.date.fromisoformat(can_date)
                    ).days
                )
            except ValueError:
                day_gap = None

            if day_gap is not None and day_gap <= 1:
                return (
                    CONFIDENT,
                    candidate["canonical_game_id"],
                    "UNIQUE_PAIR_SEASON_SCORE_DATE_CONFLICT",
                )

            return (
                REVIEW,
                "",
                "UNIQUE_PAIR_SEASON_SCORE_DATE_CONFLICT_REQUIRES_REVIEW",
            )

    if len(same_score) > 1:
        return REVIEW, "", "MULTIPLE_PAIR_SEASON_SCORE_CANDIDATES"

    if len(candidates) == 1:
        return REVIEW, candidates[0]["canonical_game_id"], "UNIQUE_PAIR_SEASON_ONLY"

    return REVIEW, "", "MULTIPLE_SAME_SEASON_CANDIDATES"


def discrepancy_candidates(
    source: dict[str, str],
    canonical: dict[str, str],
) -> list[tuple[str, str, str]]:
    """
    Return (field_name, source_value, canonical_value) for material disagreements.
    Blank source values do not overwrite or conflict with known canonical values.
    """
    result = []

    src_date = source.get("game_date", "").strip()
    can_date = canonical.get("game_date", "").strip()
    if src_date and can_date and src_date != can_date:
        result.append(("game_date", src_date, can_date))

    src_a, src_b = source_scores_in_canonical_orientation(source)
    can_a = canonical.get("team_a_score", "").strip()
    can_b = canonical.get("team_b_score", "").strip()
    if src_a and src_b and can_a and can_b and (src_a != can_a or src_b != can_b):
        result.append(("score", f"{src_a}-{src_b}", f"{can_a}-{can_b}"))

    src_ot = source.get("overtime_periods", "").strip()
    can_ot = canonical.get("overtime_periods", "").strip()
    if src_ot and can_ot and src_ot != can_ot:
        result.append(("overtime_periods", src_ot, can_ot))

    src_site, _ = source_site_to_canonical(source)
    can_site = canonical.get("site_type", "").strip()
    researched_unknown_site = (
        source.get("curated_site_type", "").strip().upper() == "UNKNOWN"
        and source.get("site_research_status", "").strip().upper()
        == "RESEARCHED_UNRESOLVED"
        and bool(source.get("site_research_basis", "").strip())
    )
    if src_site != "UNKNOWN":
        if not can_site or can_site == "UNKNOWN":
            result.append(("site_type", src_site, can_site or "UNKNOWN"))
        elif src_site != can_site:
            result.append(("site_type", src_site, can_site))
    elif researched_unknown_site and can_site not in {"", "UNKNOWN"}:
        # A deliberately researched unresolved H/A/N conclusion is historical
        # evidence, not an absent value. Surface it for Gate 1 instead of
        # silently inheriting a known canonical site classification.
        result.append(("site_type", "UNKNOWN", can_site))

    src_game_type = source.get("curated_game_type", "").strip()
    can_game_type = canonical.get("game_type", "").strip()
    if src_game_type and can_game_type and src_game_type != can_game_type:
        result.append(("game_type", src_game_type, can_game_type))

    src_round = source.get("curated_postseason_round", "").strip()
    can_round = canonical.get("postseason_round", "").strip()
    if src_round and can_round and src_round != can_round:
        result.append(("postseason_round", src_round, can_round))
    elif source_declares_ncaa_nonappearance_qualifier(source) and can_round:
        result.append(
            (
                "postseason_round",
                NCAA_NON_APPEARANCE_QUALIFIER_MARKER,
                can_round,
            )
        )

    src_result_known, src_winner = source_result_winner(source)
    can_winner = canonical.get("result_winner_team_key", "").strip()
    if src_result_known and src_winner != can_winner:
        result.append(
            (
                "result_winner_team_key",
                src_winner or "[TIE]",
                can_winner or "[TIE/UNKNOWN]",
            )
        )

    return result


def numeric_suffix(value: str, prefix: str) -> int:
    match = re.fullmatch(re.escape(prefix) + r"(\d+)", value or "")
    return int(match.group(1)) if match else 0


def next_canonical_number(rows: list[dict[str, str]]) -> int:
    return max((numeric_suffix(r.get("canonical_game_id", ""), "CBBG-") for r in rows), default=0) + 1


def next_discrepancy_number(rows: list[dict[str, str]]) -> int:
    return max((numeric_suffix(r.get("discrepancy_id", ""), "DISC-") for r in rows), default=0) + 1


def assertion_id_for(source: dict[str, str]) -> str:
    school = re.sub(r"[^A-Za-z0-9]+", "-", source.get("source_program_key", "").strip()).strip("-").upper()
    source_game = re.sub(r"[^A-Za-z0-9._-]+", "-", source.get("source_game_id", "").strip()).strip("-")
    return f"ASRT-{school}-{source_game}"


def resolve_identity_override(
    source: dict[str, str],
    candidates: list[dict[str, str]],
    assertions_by_source: dict[tuple[str, str], list[dict[str, str]]],
    canonical_by_id: dict[str, dict[str, str]],
) -> tuple[str, str, str] | None:
    """Apply an optional curated identity override from a school source row.

    Supported values in source-games.csv:
    - FORCE_NEW: create a distinct canonical game even though same-season team-pair rows exist.
      This is accepted only when the normal matcher does NOT already find a confident match.
    - MATCH_SOURCE_ASSERTION: link to the canonical game already used by a named source assertion.
      This avoids hard-coding global canonical IDs into a school package.

    On re-ingestion, an existing assertion for the source row always wins, preserving idempotence.
    """
    override = source.get("identity_override", "").strip().upper()
    if not override:
        return None

    if override == "FORCE_NEW":
        normal_status, normal_id, normal_method = identify_game(source, candidates)
        if normal_status == CONFIDENT:
            return (REVIEW, "", f"FORCE_NEW_CONFLICTS_WITH_{normal_method}")
        basis = source.get("identity_override_basis", "").strip()
        return (NEW_GAME, "", f"CURATED_FORCE_NEW:{basis}" if basis else "CURATED_FORCE_NEW")

    if override == "MATCH_SOURCE_ASSERTION":
        program = source.get("identity_match_program_key", "").strip()
        source_game_id = source.get("identity_match_source_game_id", "").strip()
        target_rows = assertions_by_source.get((program, source_game_id), [])
        target_ids = sorted({r.get("canonical_game_id", "").strip() for r in target_rows if r.get("canonical_game_id", "").strip()})
        if len(target_ids) != 1:
            return (REVIEW, "", f"MATCH_SOURCE_ASSERTION_TARGET_COUNT_{len(target_ids)}")
        target_id = target_ids[0]
        target = canonical_by_id.get(target_id)
        if not target:
            return (REVIEW, "", "MATCH_SOURCE_ASSERTION_CANONICAL_NOT_FOUND")

        school = source.get("source_program_key", "").strip()
        opp = source.get("normalized_opponent_key", "").strip()
        team_a, team_b = ordered_pair(school, opp)
        if (target.get("team_a_key", ""), target.get("team_b_key", ""), target.get("season_label", "")) != (team_a, team_b, source.get("season_label", "")):
            return (REVIEW, "", "MATCH_SOURCE_ASSERTION_IDENTITY_MISMATCH")

        basis = source.get("identity_override_basis", "").strip()
        method = f"CURATED_MATCH_SOURCE_ASSERTION:{program}:{source_game_id}"
        if basis:
            method += f":{basis}"
        return (CONFIDENT, target_id, method)

    return (REVIEW, "", f"UNKNOWN_IDENTITY_OVERRIDE:{override}")


def load_sealed_plan_context(
    path: Path | None,
    school_key: str,
) -> dict[str, Any] | None:
    """Load one wrapper-authenticated sealed onboarding plan context."""

    if path is None:
        return None
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read sealed onboarding plan {path}: {exc}") from exc
    if payload.get("school_key") != school_key:
        raise ValueError(
            "sealed onboarding plan school_key does not match the ingestion target"
        )
    if not re.fullmatch(
        r"[0-9a-f]{64}",
        str(payload.get("approved_plan_hash", "")).strip(),
    ):
        raise ValueError("sealed onboarding plan has no valid approved_plan_hash")
    if not isinstance(payload.get("decisions"), list):
        raise ValueError("sealed onboarding plan has no decision list")
    return payload


def identity_decisions_from_sealed_plan(
    payload: dict[str, Any] | None,
) -> dict[str, str]:
    """Extract identity decisions from an already-loaded sealed plan."""

    if payload is None:
        return {}
    result: dict[str, str] = {}
    for item in payload.get("decisions", []):
        if item.get("category") != "identity":
            continue
        source_game_id = item.get("source_game_id", "").strip()
        decision = item.get("decision", "").strip()
        if not source_game_id or not decision or decision == "PENDING":
            raise ValueError("identity decision plan contains an incomplete item")
        if source_game_id in result:
            raise ValueError(
                f"identity decision plan repeats source_game_id {source_game_id!r}"
            )
        if decision != "FORCE_NEW" and not decision.startswith("MATCH_CANONICAL:"):
            raise ValueError(
                f"unsupported sealed identity decision for {source_game_id}: {decision}"
            )
        result[source_game_id] = decision
    return result



def confident_collision_force_new_authority_from_sealed_plan(
    payload: dict[str, Any] | None,
) -> dict[str, str]:
    """Return source→canonical authority for collision-bound confident FORCE_NEW."""
    if payload is None:
        return {}
    result: dict[str, str] = {}
    for item in payload.get("decisions", []):
        if item.get("category") != "identity":
            continue
        if str(item.get("decision", "")).strip() != "FORCE_NEW":
            continue
        canonical_game_id = str(
            item.get("confident_collision_canonical_game_id", "")
        ).strip()
        if not canonical_game_id:
            continue
        source_game_id = str(item.get("source_game_id", "")).strip()
        group_source_ids = {
            str(value).strip()
            for value in item.get(
                "confident_collision_group_source_game_ids", []
            )
            if str(value).strip()
        }
        if (
            not source_game_id
            or source_game_id not in group_source_ids
            or len(group_source_ids) < 2
        ):
            raise ValueError(
                "confident collision FORCE_NEW authority is incomplete"
            )
        if source_game_id in result:
            raise ValueError(
                f"confident collision FORCE_NEW authority repeats {source_game_id!r}"
            )
        result[source_game_id] = canonical_game_id
    return result


def load_sealed_identity_decisions(
    path: Path | None,
    school_key: str,
) -> dict[str, str]:
    """Backward-compatible identity-only wrapper for tests and callers."""

    return identity_decisions_from_sealed_plan(
        load_sealed_plan_context(path, school_key)
    )


def resolve_sealed_identity_decision(
    source: dict[str, str],
    decision: str,
    candidates: list[dict[str, str]],
    canonical_by_id: dict[str, dict[str, str]],
    confident_force_new_canonical_game_id: str = "",
) -> tuple[str, str, str]:
    """Resolve one sealed decision with the same defensive checks as normal matching."""
    if decision == "FORCE_NEW":
        normal_status, normal_id, normal_method = identify_game(source, candidates)
        if normal_status == CONFIDENT:
            authorized_id = (confident_force_new_canonical_game_id or "").strip()
            if authorized_id and normal_id == authorized_id:
                return (
                    NEW_GAME,
                    "",
                    "SEALED_OWNER_FORCE_NEW_CONFIDENT_CANONICAL_COLLISION",
                )
            return REVIEW, "", f"SEALED_FORCE_NEW_CONFLICTS_WITH_{normal_method}"
        return NEW_GAME, "", "SEALED_OWNER_FORCE_NEW"

    canonical_game_id = decision.split(":", 1)[1]
    canonical = canonical_by_id.get(canonical_game_id)
    if canonical is None:
        return REVIEW, "", "SEALED_MATCH_CANONICAL_NOT_FOUND"
    school = source.get("source_program_key", "").strip()
    opponent = source.get("normalized_opponent_key", "").strip()
    team_a, team_b = ordered_pair(school, opponent)
    expected_identity = (team_a, team_b, source.get("season_label", "").strip())
    actual_identity = (
        canonical.get("team_a_key", ""),
        canonical.get("team_b_key", ""),
        canonical.get("season_label", ""),
    )
    if actual_identity != expected_identity:
        return REVIEW, "", "SEALED_MATCH_CANONICAL_IDENTITY_MISMATCH"
    return CONFIDENT, canonical_game_id, "SEALED_OWNER_MATCH_CANONICAL"


def build_assertion(
    source: dict[str, str],
    canonical_game_id: str,
    match_method: str,
) -> dict[str, str]:
    row = {field: source.get(field, "") for field in ASSERTION_FIELDS}
    row["assertion_id"] = assertion_id_for(source)
    row["canonical_game_id"] = canonical_game_id
    row["match_status"] = "MATCHED"
    row["match_method"] = match_method
    return row


def load_venue_name_map(path: Path) -> dict[str, str]:
    """Map canonical venue names and optional semicolon-delimited aliases to venue_key."""
    if not path.exists():
        return {}
    rows = read_csv(path)
    result: dict[str, str] = {}
    for row in rows:
        name = row.get("canonical_name", "").strip()
        key = row.get("venue_key", "").strip()
        if not key:
            continue
        if name:
            result[name.casefold()] = key
        aliases = row.get("aliases", "").strip()
        if aliases:
            for alias in aliases.split(";"):
                alias = alias.strip()
                if alias:
                    result[alias.casefold()] = key
    return result


def _venue_bound_date(value: str, *, is_end: bool) -> dt.date | None:
    text = (value or "").strip()
    if not text:
        return None
    try:
        return dt.date.fromisoformat(text)
    except ValueError:
        pass
    if re.fullmatch(r"\d{4}", text):
        year = int(text)
        return dt.date(year, 12, 31) if is_end else dt.date(year, 1, 1)
    return None


def load_venue_metadata_map(
    path: Path,
    global_venues_by_id: dict[str, dict[str, str]],
) -> dict[str, list[dict[str, str]]]:
    # Preserve reused textual names as multiple physical candidates.
    if not path.exists():
        return {}

    rows = read_csv(path)
    result: dict[str, list[dict[str, str]]] = defaultdict(list)

    for row in rows:
        name = row.get("canonical_name", "").strip()
        key = row.get("venue_key", "").strip()
        venue_id = row.get("venue_id", "").strip()

        if not key:
            continue
        if not venue_id:
            raise ValueError(f"{path}: venue_key {key!r} is missing venue_id")

        global_venue = global_venues_by_id.get(venue_id)
        if global_venue is None:
            raise ValueError(
                f"{path}: venue_id {venue_id!r} is absent from global venues.csv"
            )

        local_valid_from = (
            row.get("first_assigned_game", "").strip()
            or row.get("relationship_start", "").strip()
        )
        local_valid_to = (
            row.get("last_assigned_game", "").strip()
            or row.get("relationship_end", "").strip()
        )
        physical_opened = (
            global_venue.get("opened", "").strip()
            or row.get("known_opened", "").strip()
        )
        physical_closed = (
            global_venue.get("closed", "").strip()
            or row.get("known_closed", "").strip()
        )

        metadata = {
            "venue_key": key,
            "venue_id": venue_id,
            "city": global_venue.get("city", "").strip(),
            "state": global_venue.get("state", "").strip(),
            "local_valid_from": local_valid_from,
            "local_valid_to": local_valid_to,
            "physical_opened": physical_opened,
            "physical_closed": physical_closed,
        }

        def register(source_name: str) -> None:
            folded = source_name.casefold()
            existing_ids = {item.get("venue_id", "") for item in result.get(folded, [])}
            if venue_id not in existing_ids:
                result[folded].append(dict(metadata))

        if name:
            register(name)
        aliases = row.get("aliases", "").strip()
        if aliases:
            for alias in aliases.split(";"):
                alias = alias.strip()
                if alias:
                    register(alias)

    return dict(result)


def bind_registered_venue_name_periods(
    venue_metadata_map: dict[str, list[dict[str, str]]],
    name_rows: list[dict[str, str]],
) -> None:
    """Attach dated global naming periods to existing runtime venue candidates.

    This is representation authority only. It does not create venue identity or
    infer a site from geography. Only dated rows for the exact textual venue
    name are useful; undated aliases cannot disambiguate a reused name.
    """
    periods_by_name_and_id: dict[
        tuple[str, str], list[dict[str, str]]
    ] = defaultdict(list)
    for row in name_rows:
        venue_id = row.get("venue_id", "").strip()
        venue_name = row.get("venue_name", "").strip()
        valid_from = row.get("valid_from", "").strip()
        valid_to = row.get("valid_to", "").strip()
        if not venue_id or not venue_name or (not valid_from and not valid_to):
            continue
        periods_by_name_and_id[(venue_name.casefold(), venue_id)].append(
            {"valid_from": valid_from, "valid_to": valid_to}
        )

    for folded_name, candidates in venue_metadata_map.items():
        if not isinstance(candidates, list):
            continue
        for candidate in candidates:
            venue_id = candidate.get("venue_id", "").strip()
            periods = periods_by_name_and_id.get((folded_name, venue_id), [])
            if periods:
                candidate[REGISTERED_VENUE_NAME_PERIODS_FIELD] = json.dumps(
                    periods,
                    sort_keys=True,
                    separators=(",", ":"),
                )


def bind_frozen_venue_split_authority(
    venue_metadata_map: dict[str, list[dict[str, str]]],
    authority: dict[str, dict[str, str]],
) -> None:
    """Attach already-authenticated per-source-game split authority.

    This channel is representation authority only. Callers must derive it from a
    verified Integration Freeze; this helper deliberately does not infer or
    research venue identity.
    """
    normalized: dict[str, dict[str, str]] = {}
    for source_id, row in authority.items():
        source_id = str(source_id).strip()
        venue_id = str(row.get("venue_id", "")).strip()
        venue_key = str(row.get("venue_key", "")).strip()
        venue_name = str(row.get("curated_venue_name", "")).strip()
        if not source_id or not venue_id or not venue_key or not venue_name:
            raise ValueError("frozen venue split authority is incomplete")
        normalized[source_id] = {
            "venue_id": venue_id,
            "venue_key": venue_key,
            "curated_venue_name": venue_name,
        }
    venue_metadata_map[FROZEN_VENUE_SPLIT_AUTHORITY_KEY] = normalized  # type: ignore[assignment]


def load_venue_metadata_map_with_name_periods(
    repo_root: Path,
    venue_path: Path,
    global_venues_by_id: dict[str, dict[str, str]],
) -> dict[str, list[dict[str, str]]]:
    """Load ordinary venue metadata plus dated exact-name registry authority.

    This helper is intentionally dependency-light: it does not authenticate or
    bind Integration-Freeze per-game split authority. Planning paths that need
    stronger frozen authority must bind that separately, while generic marker
    support checks may safely consume the shared name-period registry alone.
    """

    venue_metadata_map = load_venue_metadata_map(
        venue_path,
        global_venues_by_id,
    )
    name_period_path = repo_root / "data/reference/venue-names.csv"
    if name_period_path.is_file():
        name_rows = read_csv(name_period_path)
        bind_registered_venue_name_periods(
            venue_metadata_map,
            name_rows,
        )
        # This is a read-only reference channel, not an invented local
        # venue relationship. The source-scoped resolver below checks exact
        # opponent-host classification, registered name, locality and date.
        name_ids: dict[str, set[str]] = defaultdict(set)
        for name_row in name_rows:
            venue_id = name_row.get("venue_id", "").strip()
            label = name_row.get("venue_name", "").strip()
            normalized = normalized_venue_name(label)
            if (
                venue_id in global_venues_by_id
                and normalized
                and name_row.get("normalized_name", "").strip() == normalized
            ):
                name_ids[normalized].add(venue_id)
        venue_metadata_map[REGISTERED_OPPONENT_HOME_GLOBAL_VENUES_KEY] = {
            "global_venues_by_id": global_venues_by_id,
            "global_name_ids": name_ids,
            "local_venues": read_csv(venue_path),
        }
    return venue_metadata_map


def load_runtime_venue_metadata_map(
    repo_root: Path,
    school_key: str,
    venue_path: Path,
    global_venues_by_id: dict[str, dict[str, str]],
    *,
    sealed_plan_context: dict[str, Any] | None = None,
    post_reconciliation_semantics: bool = False,
    post_reconciliation_venue_relationships: bool = False,
) -> dict[str, list[dict[str, str]]]:
    """Load venue metadata plus authenticated frozen per-game split authority.

    Ordinary runtime callers authenticate the exact pre-ingest source semantics
    and frozen venue bytes. Final package/no-op verification authenticates both
    source and venue state after sealed reconciliation. During generic
    reconciliation itself, sealed GAME_SITE rows are written before source rows
    are persisted, so callers may authenticate only that exact venue suffix while
    retaining the exact pre-ingest source-semantic boundary.
    """

    venue_metadata_map = load_venue_metadata_map_with_name_periods(
        repo_root,
        venue_path,
        global_venues_by_id,
    )
    allowed_semantic_delta = (
        sealed_post_reconciliation_semantic_delta(
            repo_root,
            school_key,
            sealed_plan_context,
        )
        if post_reconciliation_semantics
        else sealed_pre_ingest_semantic_delta(sealed_plan_context)
    )
    venue_is_post_reconciliation = (
        post_reconciliation_semantics
        or post_reconciliation_venue_relationships
    )
    frozen_split_authority = load_frozen_venue_split_authority(
        repo_root,
        school_key,
        allowed_semantic_delta=allowed_semantic_delta,
        sealed_plan_context=(
            sealed_plan_context if venue_is_post_reconciliation else None
        ),
        semantic_phase=(
            SEMANTIC_PHASE_POST_RECONCILIATION
            if post_reconciliation_semantics
            else SEMANTIC_PHASE_PRE_INGEST
        ),
        venue_semantic_phase=(
            SEMANTIC_PHASE_POST_RECONCILIATION
            if venue_is_post_reconciliation
            else SEMANTIC_PHASE_PRE_INGEST
        ),
    )
    if frozen_split_authority:
        bind_frozen_venue_split_authority(
            venue_metadata_map,
            frozen_split_authority,
        )
    return venue_metadata_map


def resolve_venue_metadata(
    source: dict[str, str],
    venue_metadata_map: dict[str, list[dict[str, str]]],
) -> dict[str, str]:
    # Unique names resolve directly; reused names require one exact-date match
    # unless a verified Integration Freeze already assigned this exact source row.
    venue_name = source.get("curated_venue_name", "").strip()
    if not venue_name:
        return {}
    source_id = source.get("source_game_id", "").strip()
    authority_map = venue_metadata_map.get(FROZEN_VENUE_SPLIT_AUTHORITY_KEY, {})
    frozen_authority = (
        authority_map.get(source_id) if isinstance(authority_map, dict) and source_id else None
    )
    raw_candidates = venue_metadata_map.get(venue_name.casefold(), [])
    # Backward-compatible support for existing unit fixtures and callers that
    # provide the pre-hardening unique-name shape: name -> metadata dict.
    if isinstance(raw_candidates, dict):
        return raw_candidates

    candidates = list(raw_candidates)
    if frozen_authority is not None:
        expected_name = str(frozen_authority.get("curated_venue_name", "")).strip()
        expected_id = str(frozen_authority.get("venue_id", "")).strip()
        expected_key = str(frozen_authority.get("venue_key", "")).strip()
        if venue_name.casefold() != expected_name.casefold():
            raise ValueError(
                f"source game {source_id}: frozen venue split authority expects "
                f"{expected_name!r}, found {venue_name!r}"
            )
        matching = [
            candidate
            for candidate in candidates
            if candidate.get("venue_id", "").strip() == expected_id
            and candidate.get("venue_key", "").strip() == expected_key
        ]
        if len(matching) != 1:
            raise ValueError(
                f"source game {source_id}: frozen venue split authority "
                f"{expected_key}/{expected_id} does not match exactly one current "
                "venue candidate"
            )
        return matching[0]

    if not candidates:
        global_context = venue_metadata_map.get(
            REGISTERED_OPPONENT_HOME_GLOBAL_VENUES_KEY, {}
        )
        if isinstance(global_context, dict):
            external = registered_opponent_home_venue(
                source,
                global_context.get("local_venues", []),
                global_context.get("global_venues_by_id", {}),
                global_context.get("global_name_ids", {}),
            )
            if external is not None:
                return {
                    "venue_key": external["venue_key"],
                    "venue_id": external["venue_id"],
                    "city": external["city"],
                    "state": external["state"],
                    "local_valid_from": "",
                    "local_valid_to": "",
                    "physical_opened": external.get("opened", "").strip(),
                    "physical_closed": external.get("closed", "").strip(),
                }
        return {}
    if len(candidates) == 1:
        return candidates[0]

    # A reused textual venue name may identify unrelated physical buildings in
    # different cities. Complete researched source geography may narrow that
    # physical-identity population before date/season resolution. If multiple
    # buildings share the same geography, retain the existing date-aware rule.
    source_city = source.get("city", "").strip()
    source_state = source.get("state", "").strip()
    if location_pair_status(source_city, source_state) == "complete":
        geography_matching = [
            candidate
            for candidate in candidates
            if candidate.get("city", "").strip().casefold()
            == source_city.casefold()
            and candidate.get("state", "").strip().casefold()
            == source_state.casefold()
        ]
        geography_ids = {
            candidate.get("venue_id", "")
            for candidate in geography_matching
            if candidate.get("venue_id", "")
        }
        if len(geography_ids) == 1 and geography_matching:
            return geography_matching[0]
        if not geography_matching:
            candidate_locations = ", ".join(
                sorted(
                    {
                        (
                            candidate.get("city", "").strip()
                            + ", "
                            + candidate.get("state", "").strip()
                        ).strip(", ")
                        for candidate in candidates
                        if candidate.get("city", "").strip()
                        or candidate.get("state", "").strip()
                    }
                )
            ) or "[unknown]"
            raise ValueError(
                f"source game {source.get('source_game_id','[unknown]')}: venue name "
                f"{venue_name!r} has complete source geography "
                f"{source_city}, {source_state} that does not match any registered "
                f"physical candidate ({candidate_locations}); explicit "
                "venue-identity research is required"
            )
        candidates = geography_matching

    game_date_text = source.get("game_date", "").strip()
    try:
        game_date = dt.date.fromisoformat(game_date_text)
    except ValueError:
        game_date = None

    def matching_on_date(
        target_date: dt.date,
        start_field: str,
        end_field: str,
    ) -> list[dict[str, str]]:
        matching: list[dict[str, str]] = []
        for candidate in candidates:
            start = _venue_bound_date(
                candidate.get(start_field, ""),
                is_end=False,
            )
            end = _venue_bound_date(
                candidate.get(end_field, ""),
                is_end=True,
            )
            if start is None and end is None:
                continue
            if start is not None and target_date < start:
                continue
            if end is not None and target_date > end:
                continue
            matching.append(candidate)
        return matching

    if game_date is not None:
        # School-assignment evidence is most specific when it yields one result.
        local_matching = matching_on_date(
            game_date,
            "local_valid_from",
            "local_valid_to",
        )
        local_ids = {
            row.get("venue_id", "")
            for row in local_matching
            if row.get("venue_id", "")
        }
        if len(local_ids) == 1 and local_matching:
            return local_matching[0]

        # Otherwise use global physical-lifetime evidence, but only if unique.
        physical_matching = matching_on_date(
            game_date,
            "physical_opened",
            "physical_closed",
        )
        physical_ids = {
            row.get("venue_id", "")
            for row in physical_matching
            if row.get("venue_id", "")
        }
        if len(physical_ids) == 1 and physical_matching:
            return physical_matching[0]

        # A reused exact textual name can move to another physical building
        # while the earlier building remains open. If every competing
        # candidate carries dated registered authority for this exact name,
        # use that authority for the exact game date. This is deliberately
        # positive-only: overlapping periods or incomplete authority do not
        # disambiguate.
        registered_period_candidates: list[dict[str, str]] = []
        registered_period_authority_complete = True
        for candidate in candidates:
            serialized_periods = candidate.get(
                REGISTERED_VENUE_NAME_PERIODS_FIELD, ""
            ).strip()
            if not serialized_periods:
                registered_period_authority_complete = False
                break
            try:
                registered_periods = json.loads(serialized_periods)
            except json.JSONDecodeError:
                registered_period_authority_complete = False
                break
            if not isinstance(registered_periods, list) or not registered_periods:
                registered_period_authority_complete = False
                break

            matches_registered_period = False
            for period in registered_periods:
                if not isinstance(period, dict):
                    continue
                start = _venue_bound_date(
                    str(period.get("valid_from", "")),
                    is_end=False,
                )
                end = _venue_bound_date(
                    str(period.get("valid_to", "")),
                    is_end=True,
                )
                if start is None and end is None:
                    continue
                if start is not None and game_date < start:
                    continue
                if end is not None and game_date > end:
                    continue
                matches_registered_period = True
                break
            if matches_registered_period:
                registered_period_candidates.append(candidate)

        if registered_period_authority_complete:
            registered_period_ids = {
                row.get("venue_id", "")
                for row in registered_period_candidates
                if row.get("venue_id", "")
            }
            if len(registered_period_ids) == 1 and registered_period_candidates:
                return registered_period_candidates[0]

        candidate_ids = ", ".join(
            sorted(
                {
                    row.get("venue_id", "")
                    for row in candidates
                    if row.get("venue_id", "")
                }
            )
        )
        raise ValueError(
            f"source game {source.get('source_game_id','[unknown]')}: venue name "
            f"{venue_name!r} maps to multiple physical venue IDs ({candidate_ids}) "
            f"and exact date {game_date_text} does not resolve exactly one candidate; "
            "explicit date-aware research is required"
        )

    # Exact date can remain historically unresolved. A season-only fallback is
    # permitted only when the entire broad basketball season window intersects
    # exactly one physical venue lifetime. This deliberately refuses transition
    # seasons such as MSG's 1967-68 overlap.
    season = source.get("season_label", "").strip()
    match = re.fullmatch(r"(\d{4})-(\d{4})", season)
    if match and int(match.group(2)) == int(match.group(1)) + 1:
        season_start = dt.date(int(match.group(1)), 7, 1)
        season_end = dt.date(int(match.group(2)), 6, 30)

        # A reused venue name can move to a different physical building while
        # the older building remains open. When every competing candidate has
        # dated authority for this exact textual name, use those registered
        # naming periods before broad physical-lifetime fallback. This is a
        # positive-only disambiguation rule: overlap, transition seasons, or
        # incomplete competing period authority continue to fail closed below.
        registered_period_candidates: list[dict[str, str]] = []
        registered_period_authority_complete = True
        for candidate in candidates:
            serialized_periods = candidate.get(
                REGISTERED_VENUE_NAME_PERIODS_FIELD, ""
            ).strip()
            if not serialized_periods:
                registered_period_authority_complete = False
                break
            try:
                registered_periods = json.loads(serialized_periods)
            except json.JSONDecodeError:
                registered_period_authority_complete = False
                break
            if not isinstance(registered_periods, list) or not registered_periods:
                registered_period_authority_complete = False
                break

            intersects = False
            for period in registered_periods:
                if not isinstance(period, dict):
                    continue
                start = _venue_bound_date(
                    str(period.get("valid_from", "")),
                    is_end=False,
                )
                end = _venue_bound_date(
                    str(period.get("valid_to", "")),
                    is_end=True,
                )
                if start is None and end is None:
                    continue
                if start is not None and start > season_end:
                    continue
                if end is not None and end < season_start:
                    continue
                intersects = True
                break
            if intersects:
                registered_period_candidates.append(candidate)

        if registered_period_authority_complete:
            registered_period_ids = {
                row.get("venue_id", "")
                for row in registered_period_candidates
                if row.get("venue_id", "")
            }
            if len(registered_period_ids) == 1 and registered_period_candidates:
                return registered_period_candidates[0]

        season_candidates: list[dict[str, str]] = []
        for candidate in candidates:
            opened = _venue_bound_date(
                candidate.get("physical_opened", ""),
                is_end=False,
            )
            closed = _venue_bound_date(
                candidate.get("physical_closed", ""),
                is_end=True,
            )
            if opened is None and closed is None:
                continue
            if opened is not None and opened > season_end:
                continue
            if closed is not None and closed < season_start:
                continue
            season_candidates.append(candidate)

        season_ids = {
            row.get("venue_id", "")
            for row in season_candidates
            if row.get("venue_id", "")
        }
        if len(season_ids) == 1 and season_candidates:
            return season_candidates[0]

    candidate_ids = ", ".join(
        sorted(
            {
                row.get("venue_id", "")
                for row in candidates
                if row.get("venue_id", "")
            }
        )
    )
    raise ValueError(
        f"source game {source.get('source_game_id','[unknown]')}: venue name "
        f"{venue_name!r} maps to multiple physical venue IDs ({candidate_ids}) "
        f"and available date/season evidence does not resolve exactly one candidate; "
        "explicit date-aware research is required"
    )



def registry_backed_geography_correction(
    source: dict[str, str],
    canonical: dict[str, str],
    venue_metadata_map: dict[str, list[dict[str, str]]],
) -> dict[str, str] | None:
    # Narrow deterministic correction for coarse canonical geography.
    src_site, _ = source_site_to_canonical(source)
    can_site = canonical.get("site_type", "").strip()
    if (
        src_site == "UNKNOWN"
        or not can_site
        or can_site == "UNKNOWN"
        or src_site != can_site
    ):
        return None

    if (
        canonical.get("venue_key", "").strip()
        or canonical.get("venue_id", "").strip()
    ):
        return None

    venue_name = source.get("curated_venue_name", "").strip()
    if not venue_name:
        return None

    venue_metadata = resolve_venue_metadata(source, venue_metadata_map)
    venue_key = venue_metadata.get("venue_key", "").strip()
    venue_id = venue_metadata.get("venue_id", "").strip()
    if not venue_key or not venue_id:
        return None

    source_city = source.get("city", "").strip()
    source_state = source.get("state", "").strip()
    registry_city = venue_metadata.get("city", "").strip()
    registry_state = venue_metadata.get("state", "").strip()
    canonical_city = canonical.get("site_city", "").strip()
    canonical_state = canonical.get("site_state", "").strip()

    source_location_status = location_pair_status(source_city, source_state)
    if (
        source_location_status not in {"blank", "complete"}
        and not has_supported_foreign_locality(source)
    ):
        return None
    if location_pair_status(registry_city, registry_state) != "complete":
        return None
    canonical_location_status = location_pair_status(canonical_city, canonical_state)
    if canonical_location_status not in {"partial", "complete"}:
        return None
    if (canonical_city, canonical_state) == (registry_city, registry_state):
        return None

    return {
        "venue_name": venue_name,
        "venue_key": venue_key,
        "venue_id": venue_id,
        "canonical_city": canonical_city,
        "canonical_state": canonical_state,
        "registry_city": registry_city,
        "registry_state": registry_state,
    }


def venue_geography_enrichment_conflict(
    source: dict[str, str],
    canonical: dict[str, str],
    venue_metadata_map: dict[str, list[dict[str, str]]],
) -> dict[str, str] | None:
    """Return details when a proposed venue fill conflicts with known canonical geography."""

    src_site, _ = source_site_to_canonical(source)
    can_site = canonical.get("site_type", "").strip()

    # This is only about safe enrichment after independently established
    # source/canonical site classifications agree.
    if (
        src_site == "UNKNOWN"
        or not can_site
        or can_site == "UNKNOWN"
        or src_site != can_site
    ):
        return None

    # No venue enrichment is being proposed if canonical venue identity
    # already exists.
    if (
        canonical.get("venue_key", "").strip()
        or canonical.get("venue_id", "").strip()
    ):
        return None

    venue_name = source.get("curated_venue_name", "").strip()
    if not venue_name:
        return None

    venue_metadata = resolve_venue_metadata(source, venue_metadata_map)
    venue_key = venue_metadata.get("venue_key", "").strip()
    venue_id = venue_metadata.get("venue_id", "").strip()
    if not venue_key or not venue_id:
        return None

    if registry_backed_geography_correction(
        source,
        canonical,
        venue_metadata_map,
    ) is not None:
        return None

    canonical_city = canonical.get("site_city", "").strip()
    canonical_state = canonical.get("site_state", "").strip()
    registry_city = venue_metadata.get("city", "").strip()
    registry_state = venue_metadata.get("state", "").strip()

    if (
        location_pair_status(canonical_city, canonical_state) == "complete"
        and location_pair_status(registry_city, registry_state) == "complete"
        and (canonical_city, canonical_state) != (registry_city, registry_state)
    ):
        return {
            "venue_name": venue_name,
            "venue_key": venue_key,
            "venue_id": venue_id,
            "canonical_city": canonical_city,
            "canonical_state": canonical_state,
            "registry_city": registry_city,
            "registry_state": registry_state,
        }

    return None


def canonical_enrichment_candidates(
    source: dict[str, str],
    canonical: dict[str, str],
    venue_metadata_map: dict[str, list[dict[str, str]]],
) -> list[tuple[str, str]]:
    """
    Return safe blank-field enrichments for a matched canonical game.

    Rules:
    - Never change site_type here.
    - Source and canonical site classifications must independently agree.
    - Only blank canonical fields may be filled.
    - Venue must resolve through the curated school venue registry.
    - Game-level city/state evidence wins; venue metadata is only fallback.
    """
    result: list[tuple[str, str]] = []

    src_date = source.get("game_date", "").strip()
    can_date = canonical.get("game_date", "").strip()
    if src_date and not can_date:
        result.append(("game_date", src_date))
        if canonical.get("date_precision", "").strip() in {"", "SEASON"}:
            result.append(("date_precision", "EXACT"))

    # This helper is invoked only for confidently matched games. Preserve an
    # accepted target NCAA round when the existing canonical game has not yet
    # recorded one. This is fill-only: established canonical rounds still flow
    # through discrepancy/reconciliation handling and are never overwritten here.
    src_game_type = source.get("curated_game_type", "").strip()
    can_game_type = canonical.get("game_type", "").strip()
    src_round = source.get("curated_postseason_round", "").strip()
    can_round = canonical.get("postseason_round", "").strip()
    if (
        src_game_type == "NCAA_TOURNAMENT"
        and can_game_type == "NCAA_TOURNAMENT"
        and src_round
        and not can_round
    ):
        result.append(("postseason_round", src_round))

    src_site, src_home_key = source_site_to_canonical(source)
    can_site = canonical.get("site_type", "").strip()

    if (
        src_site == "UNKNOWN"
        or not can_site
        or can_site == "UNKNOWN"
        or src_site != can_site
    ):
        return result

    venue_name = source.get("curated_venue_name", "").strip()
    venue_metadata = (
        resolve_venue_metadata(source, venue_metadata_map)
        if venue_name
        else {}
    )

    venue_key = venue_metadata.get("venue_key", "").strip()
    venue_id = venue_metadata.get("venue_id", "").strip()

    registry_fields: list[str] = []

    registry_correction = registry_backed_geography_correction(
        source,
        canonical,
        venue_metadata_map,
    )
    venue_geography_conflict = (
        venue_geography_enrichment_conflict(
            source,
            canonical,
            venue_metadata_map,
        )
        is not None
    )

    if (
        not canonical.get("venue_key", "").strip()
        and not canonical.get("venue_id", "").strip()
        and venue_key
        and venue_id
        and not venue_geography_conflict
    ):
        result.append(("venue_key", venue_key))
        result.append(("venue_id", venue_id))
        registry_fields.extend(("venue_key", "venue_id"))

    source_city = source.get("city", "").strip()
    source_state = source.get("state", "").strip()
    source_location_status = location_pair_status(source_city, source_state)
    registry_location_status = location_pair_status(
        venue_metadata.get("city", ""),
        venue_metadata.get("state", ""),
    )

    canonical_venue_key = canonical.get("venue_key", "").strip()
    canonical_venue_id = canonical.get("venue_id", "").strip()
    venue_identity_compatible = bool(
        venue_key
        and venue_id
        and (not canonical_venue_key or canonical_venue_key == venue_key)
        and (not canonical_venue_id or canonical_venue_id == venue_id)
    )

    # Source assertions preserve their own normalized location. Canonical
    # geography, however, follows the global physical venue registry once
    # that venue identity is resolved. This prevents one school's mailing,
    # event, or locality convention from changing project-wide venue geography.
    if (
        venue_identity_compatible
        and registry_location_status == "complete"
        and (
            source_location_status in {"blank", "complete"}
            or has_supported_foreign_locality(source)
        )
    ):
        candidate_city = venue_metadata["city"].strip()
        candidate_state = venue_metadata["state"].strip()
        registry_fields.extend(("site_city", "site_state"))
    elif source_location_status == "complete":
        candidate_city, candidate_state = source_city, source_state
    else:
        candidate_city = candidate_state = ""

    if registry_correction is not None:
        location_fills = [
            ("site_city", registry_correction["registry_city"]),
            ("site_state", registry_correction["registry_state"]),
        ]
    else:
        location_fills = atomic_location_enrichments(
            canonical.get("site_city", ""),
            canonical.get("site_state", ""),
            candidate_city,
            candidate_state,
        )
    result.extend(location_fills)

    used_registry_fields = [
        field
        for field in registry_fields
        if field in {"venue_key", "venue_id"}
        or any(name == field for name, _ in location_fills)
    ]
    if used_registry_fields:
        marker = registry_fallback_marker(
            source.get("source_program_key", "").strip(),
            source.get("source_game_id", "").strip(),
            venue_key,
            can_site,
            used_registry_fields,
        )
        new_notes = append_note(canonical.get("notes", ""), marker)
        if new_notes != canonical.get("notes", ""):
            result.append(("notes", new_notes))

    # A researched-unresolved HOME venue exception must survive matching only
    # while the matched canonical game still lacks a physical venue identity.
    # If reciprocal or previously published evidence already supplies a venue,
    # the source research debt remains preserved on the source row but must not
    # become contradictory canonical provenance.
    if (
        researched_unresolved_home_venue(source)
        and not canonical.get("venue_key", "").strip()
        and not canonical.get("venue_id", "").strip()
    ):
        marker = (
            "[RESEARCHED_UNRESOLVED_HOME_VENUE "
            f"source={source.get('source_program_key', '').strip()}/"
            f"{source.get('source_game_id', '').strip()}]"
        )
        new_notes = append_note(canonical.get("notes", ""), marker)
        if new_notes != canonical.get("notes", ""):
            result.append(("notes", new_notes))

    if (
        researched_unresolved_home_location(source)
        and not canonical.get("venue_key", "").strip()
        and not canonical.get("venue_id", "").strip()
    ):
        city = canonical.get("site_city", "").strip()
        state = canonical.get("site_state", "").strip()
        marker = ""
        if city and state:
            marker = (
                "[RESEARCHED_UNRESOLVED_HOME_VENUE "
                f"source={source.get('source_program_key', '').strip()}/"
                f"{source.get('source_game_id', '').strip()}]"
            )
        elif not city and not state:
            marker = (
                f"{HOME_LOCATION_EXCEPTION_MARKER} "
                f"source={source.get('source_program_key', '').strip()}/"
                f"{source.get('source_game_id', '').strip()}]"
            )
        if marker:
            new_notes = append_note(canonical.get("notes", ""), marker)
            if new_notes != canonical.get("notes", ""):
                result.append(("notes", new_notes))

    if (
        source_declares_ncaa_nonappearance_qualifier(source)
        and not canonical.get("postseason_round", "").strip()
    ):
        marker = (
            NCAA_NON_APPEARANCE_QUALIFIER_MARKER
            + " source="
            + source.get("source_program_key", "").strip()
            + "/"
            + source.get("source_game_id", "").strip()
        )
        new_notes = append_note(canonical.get("notes", ""), marker)
        if new_notes != canonical.get("notes", ""):
            result.append(("notes", new_notes))

    if (
        not canonical.get("designated_home_team_key", "").strip()
        and src_home_key
        and can_site in {"TEAM_A_HOME", "TEAM_B_HOME"}
    ):
        result.append(
            ("designated_home_team_key", src_home_key)
        )

    return result


def apply_canonical_enrichment_candidates(
    source: dict[str, str],
    canonical: dict[str, str],
    venue_metadata_map: dict[str, list[dict[str, str]]],
) -> list[tuple[str, str]]:
    """Apply only safe enrichments, including proven registry geography corrections."""
    registry_correction = registry_backed_geography_correction(
        source,
        canonical,
        venue_metadata_map,
    )
    applied: list[tuple[str, str]] = []
    for field_name, source_value in canonical_enrichment_candidates(
        source,
        canonical,
        venue_metadata_map,
    ):
        if field_name == "notes":
            if canonical.get("notes", "") == source_value:
                continue
        elif canonical.get(field_name, "").strip():
            safe_date_precision_upgrade = (
                field_name == "date_precision"
                and canonical.get("date_precision", "").strip() == "SEASON"
                and source_value == "EXACT"
                and source.get("game_date", "").strip()
                and canonical.get("game_date", "").strip()
                == source.get("game_date", "").strip()
            )
            safe_registry_geography_replacement = bool(
                registry_correction
                and field_name in {"site_city", "site_state"}
                and source_value
                == registry_correction[
                    "registry_city" if field_name == "site_city" else "registry_state"
                ]
            )
            if not safe_date_precision_upgrade and not safe_registry_geography_replacement:
                continue

        canonical[field_name] = source_value
        applied.append((field_name, source_value))
    return applied


def build_new_canonical(
    source: dict[str, str],
    game_id: str,
    venue_name_map: dict[str, str],
    venue_metadata_map: dict[str, list[dict[str, str]]],
) -> dict[str, str]:
    school = source["source_program_key"].strip()
    opp = source["normalized_opponent_key"].strip()
    team_a, team_b = ordered_pair(school, opp)
    score_a, score_b = source_scores_in_canonical_orientation(source)
    _, result_winner = source_result_winner(source)
    site_type, home_key = source_site_to_canonical(source)

    venue_name = source.get("curated_venue_name", "").strip()
    venue_metadata = (
        resolve_venue_metadata(source, venue_metadata_map)
        if venue_name
        else {}
    )
    venue_key = venue_metadata.get("venue_key", "").strip()
    venue_id = venue_metadata.get("venue_id", "").strip()

    # Source assertions keep their own normalized city/state. For canonical
    # games, once a permanent physical venue identity resolves, the global
    # venue registry owns project geography. This keeps canonical venue_id and
    # canonical site geography internally consistent without rewriting source
    # evidence.
    source_city = source.get("city", "").strip()
    source_state = source.get("state", "").strip()
    source_location_status = location_pair_status(source_city, source_state)
    registry_location_status = location_pair_status(
        venue_metadata.get("city", ""),
        venue_metadata.get("state", ""),
    )
    registry_fields: list[str] = []

    resolved_venue_identity = bool(
        venue_key
        and venue_id
        and site_type != "UNKNOWN"
    )

    if (
        resolved_venue_identity
        and registry_location_status == "complete"
        and (
            source_location_status in {"blank", "complete"}
            or has_supported_foreign_locality(source)
        )
    ):
        site_city = venue_metadata["city"].strip()
        site_state = venue_metadata["state"].strip()
        registry_fields.extend(("site_city", "site_state"))
    elif source_location_status == "complete":
        site_city, site_state = source_city, source_state
    else:
        site_city = site_state = ""

    if venue_key and venue_id and site_type != "UNKNOWN":
        registry_fields.extend(("venue_key", "venue_id"))
    elif site_type == "UNKNOWN":
        venue_key = ""
        venue_id = ""
    elif bool(venue_key) != bool(venue_id):
        venue_key = ""
        venue_id = ""

    notes = ""
    if registry_fields:
        notes = registry_fallback_marker(
            source.get("source_program_key", "").strip(),
            source.get("source_game_id", "").strip(),
            venue_key,
            site_type,
            registry_fields,
        )

    if researched_unresolved_home_venue(source):
        notes = append_note(
            notes,
            "[RESEARCHED_UNRESOLVED_HOME_VENUE "
            f"source={source.get('source_program_key', '').strip()}/"
            f"{source.get('source_game_id', '').strip()}]",
        )

    if researched_unresolved_home_location(source):
        notes = append_note(
            notes,
            f"{HOME_LOCATION_EXCEPTION_MARKER} "
            f"source={source.get('source_program_key', '').strip()}/"
            f"{source.get('source_game_id', '').strip()}]",
        )

    if source_declares_ncaa_nonappearance_qualifier(source):
        notes = append_note(
            notes,
            NCAA_NON_APPEARANCE_QUALIFIER_MARKER
            + " source="
            + source.get("source_program_key", "").strip()
            + "/"
            + source.get("source_game_id", "").strip(),
        )

    return {
        "canonical_game_id": game_id,
        "season_label": source.get("season_label", ""),
        "game_date": source.get("game_date", ""),
        "date_precision": "EXACT" if source.get("game_date", "").strip() else "SEASON",
        "team_a_key": team_a,
        "team_b_key": team_b,
        "team_a_score": score_a,
        "team_b_score": score_b,
        "result_winner_team_key": result_winner,
        "overtime_periods": source.get("overtime_periods", ""),
        "site_type": site_type,
        "designated_home_team_key": home_key,
        "venue_key": venue_key,
        "venue_id": venue_id,
        "site_city": site_city,
        "site_state": site_state,
        "game_type": source.get("curated_game_type", "") or "REGULAR_SEASON",
        "postseason_round": source.get("curated_postseason_round", ""),
        "administrative_status": source.get("administrative_status", ""),
        "administrative_note": source.get("administrative_note", ""),
        "canonical_status": "PROVISIONAL",
        "notes": notes,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("school_key")
    parser.add_argument("--apply", action="store_true")
    parser.add_argument(
        "--check-package",
        action="store_true",
        help=(
            "Fail when this target package has source/assertion drift. "
            "Use for final onboarding proof; legacy drift is otherwise warned."
        ),
    )
    parser.add_argument(
        "--source-game-id",
        action="append",
        default=[],
        help=(
            "Limit --check-package dry-run/no-op verification to one or more existing "
            "source-game IDs; repeat the flag for multiple IDs. Never supported for --apply."
        ),
    )
    parser.add_argument(
        "--identity-decisions",
        type=Path,
        default=None,
        help=(
            "Owner-approved onboarding plan containing sealed identity decisions. "
            "Use only through tools/onboard_school.py."
        ),
    )
    parser.add_argument(
        "--sealed-plan-context",
        type=Path,
        default=None,
        help=(
            "Internal sealed-plan context for post-apply package verification. "
            "Restricted to --check-package through permanent onboarding/release tooling."
        ),
    )
    parser.add_argument(
        "--zero-delta-discrepancy-audit", action="store_true",
        help="Emit exact read-only candidate discrepancy identities for sealed zero-delta auditing.",
    )
    parser.add_argument("--repo", type=Path, default=None)
    args = parser.parse_args()
    if args.zero_delta_discrepancy_audit and (not args.check_package or args.apply):
        parser.error("--zero-delta-discrepancy-audit requires read-only --check-package")
    if args.source_game_id and (not args.check_package or args.apply):
        parser.error("--source-game-id is restricted to --check-package without --apply")
    if len(set(args.source_game_id)) != len(args.source_game_id):
        parser.error("--source-game-id values must be unique")
    if args.sealed_plan_context is not None and (
        not args.check_package or args.apply
    ):
        parser.error("--sealed-plan-context is restricted to --check-package without --apply")

    repo_root = args.repo.resolve() if args.repo else Path(__file__).resolve().parents[1]
    source_path = repo_root / "schools" / args.school_key / "source-games.csv"
    programs_path = repo_root / "data" / "reference" / "programs.csv"
    venue_path = repo_root / "schools" / args.school_key / "venues.csv"
    conference_history_path = (
        repo_root / "schools" / args.school_key / "conferences.csv"
    )
    conference_registry_path = repo_root / "data" / "reference" / "conferences.csv"
    canonical_path = repo_root / "data" / "canonical" / "games.csv"
    assertions_path = repo_root / "data" / "evidence" / "game-assertions.csv"
    local_assertions_path = (
        repo_root / "schools" / args.school_key / "game-assertions.csv"
    )
    discrepancies_path = repo_root / "data" / "reconciliation" / "discrepancies.csv"

    try:
        sealed_identity_plan = load_sealed_plan_context(
            args.identity_decisions,
            args.school_key,
        )
        sealed_verification_plan = load_sealed_plan_context(
            args.sealed_plan_context,
            args.school_key,
        )
        sealed_identity_decisions = identity_decisions_from_sealed_plan(
            sealed_identity_plan
        )
        confident_collision_force_new_authority = (
            confident_collision_force_new_authority_from_sealed_plan(
                sealed_identity_plan
            )
        )
        if sealed_identity_plan is not None and sealed_verification_plan is not None:
            raise ValueError(
                "identity decisions and post-apply sealed-plan verification context "
                "cannot be combined"
            )
        semantic_plan_context = sealed_identity_plan or sealed_verification_plan
        all_sources = read_csv(source_path)
        _, partial_score_errors = source_score_authority(repo_root, args.school_key, all_sources)
        if partial_score_errors:
            raise ValueError("; ".join(partial_score_errors))
        program_rows = read_csv(programs_path)
        venue_rows = read_csv(venue_path)
        conference_history = read_csv(conference_history_path)
        conference_registry_rows = read_csv(conference_registry_path)
        (
            global_venues_by_id,
            global_venues_by_key,
            global_venue_name_ids,
        ) = load_global_venue_reference(repo_root)
        venue_name_map = load_venue_name_map(venue_path)
        venue_metadata_map = load_runtime_venue_metadata_map(
            repo_root,
            args.school_key,
            venue_path,
            global_venues_by_id,
            sealed_plan_context=semantic_plan_context,
            post_reconciliation_semantics=sealed_verification_plan is not None,
        )
        canonical = read_csv(canonical_path)
        _, assertions = read_game_assertions(repo_root)
        frozen_identity_bindings = load_frozen_identity_bindings(
            repo_root, args.school_key, all_sources, canonical, assertions)
        discrepancies = read_csv(discrepancies_path)
    except (FileNotFoundError, ValueError) as exc:
        print(f"FAIL: invalid ingestion inputs: {exc}")
        return 1

    target_programs = [
        row for row in program_rows if row.get("program_key", "") == args.school_key
    ]
    if len(target_programs) != 1:
        print(
            "FAIL: target program must have exactly one data/reference/programs.csv row."
        )
        return 1
    target_program = target_programs[0]
    scope_problems = history_scope_errors(target_program, required=True)
    if scope_problems:
        print("FAIL: target history-scope preflight failed:")
        print(
            "  Obtain Elliott's required statement: either the program has always "
            "been D1/top-level for site purposes, or its first top-level season is YYYY-YY."
        )
        for problem in scope_problems:
            print(f"  - {args.school_key}: {problem}")
        return 1

    sources, pre_cutoff_sources, top_level_sources = partition_stage2_source_rows(
        all_sources,
        target_program,
    )
    if args.source_game_id:
        wanted = set(args.source_game_id)
        matches = [
            row for row in sources
            if row.get("source_game_id", "").strip() in wanted
        ]
        if (
            len(matches) != len(wanted)
            or {row.get("source_game_id", "").strip() for row in matches} != wanted
        ):
            print("FAIL: scoped no-op requires every requested publication-eligible source-game ID exactly once")
            return 1
        sources = matches

    index: dict[tuple[str, str, str], list[dict[str, str]]] = defaultdict(list)
    canonical_by_id = {}
    for row in canonical:
        index[(row["team_a_key"], row["team_b_key"], row["season_label"])].append(row)
        canonical_by_id[row["canonical_game_id"]] = row

    existing_source_pairs = {
        (r.get("source_program_key", ""), r.get("source_game_id", ""))
        for r in assertions
    }
    assertions_by_source: dict[tuple[str, str], list[dict[str, str]]] = defaultdict(list)
    for row in assertions:
        assertions_by_source[(row.get("source_program_key", ""), row.get("source_game_id", ""))].append(row)

    registry_venue_names = venue_names_for_city_contamination(venue_rows)
    preflight_errors, legacy_location_warnings = source_location_preflight(
        sources,
        existing_source_pairs,
        registry_venue_names,
    )
    for source in sources:
        label = source.get("source_game_id", "").strip() or "[unknown source row]"
        preflight_errors.extend(administrative_status_errors(source, label))
    conference_registry = registry_by_key(conference_registry_rows)
    preflight_errors.extend(
        f"conferences.csv {problem}"
        for problem in history_errors(
            conference_history,
            set(conference_registry),
            expected_program_key=args.school_key,
        )
    )
    preflight_errors.extend(
        f"venues.csv {problem}"
        for problem in school_venue_reference_errors(
            venue_path,
            venue_rows,
            global_venues_by_id,
            global_venue_name_ids,
        )
    )

    for line_number, venue in enumerate(venue_rows, start=2):
        if location_pair_status(
            venue.get("city", ""), venue.get("state", "")
        ) == "partial":
            preflight_errors.append(
                f"venues.csv line {line_number}: venue city/state must be "
                "both populated or both blank"
            )

    sync_problems: list[str] = []
    for source in sources:
        pair = (
            source.get("source_program_key", "").strip(),
            source.get("source_game_id", "").strip(),
        )
        linked = assertions_by_source.get(pair, [])
        if len(linked) == 1:
            drift = assertion_drift(source, linked[0])
            if drift:
                sync_problems.append(
                    f"{pair[1]}: global assertion differs in "
                    + ", ".join(sorted(drift))
                )
        elif len(linked) > 1:
            sync_problems.append(f"{pair[1]}: multiple global assertions exist")
        elif args.check_package:
            sync_problems.append(f"{pair[1]}: global assertion is missing")

    local_sync_problems: list[str] = []
    local_assertions: list[dict[str, str]] = []
    local_source_pairs: set[tuple[str, str]] = set()
    if local_assertions_path.exists():
        local_by_source = defaultdict(list)
        local_assertions = read_csv(local_assertions_path)
        for assertion in local_assertions:
            pair = (
                assertion.get("source_program_key", "").strip(),
                assertion.get("source_game_id", "").strip(),
            )
            local_source_pairs.add(pair)
            local_by_source[
                pair
            ].append(assertion)
        for source in sources:
            pair = (
                source.get("source_program_key", "").strip(),
                source.get("source_game_id", "").strip(),
            )
            linked = local_by_source.get(pair, [])
            if len(linked) == 1:
                drift = assertion_drift(source, linked[0])
                if drift:
                    local_sync_problems.append(
                        f"{pair[1]}: local assertion differs in "
                        + ", ".join(sorted(drift))
                    )
            elif len(linked) > 1:
                local_sync_problems.append(f"{pair[1]}: multiple local assertions exist")
            elif args.check_package:
                local_sync_problems.append(f"{pair[1]}: local assertion is missing")

    if preflight_errors:
        print("FAIL: source package location preflight failed:")
        for error in preflight_errors[:50]:
            print(f"  - {error}")
        if len(preflight_errors) > 50:
            print(f"  ... {len(preflight_errors) - 50} more")
        return 1

    if legacy_location_warnings:
        print(
            "WARNING: grandfathered legacy source-location issues: "
            f"{len(legacy_location_warnings):,} rows"
        )

    if sync_problems or local_sync_problems:
        label = "FAIL" if args.check_package else "WARNING"
        print(
            f"{label}: source/assertion synchronization drift: "
            f"{len(sync_problems):,} global, {len(local_sync_problems):,} local"
        )
        for problem in (sync_problems + local_sync_problems)[:20]:
            print(f"  - {problem}")
        if args.check_package:
            return 1
        print("  Run with --check-package to make target-package drift fatal.")

    # Deduplicate discrepancy records by game + field + source program.
    # The same underlying disagreement may be written in different human-readable
    # formats, so value formatting must not create a duplicate record.
    existing_discrepancy_keys = {
        (
            r.get("canonical_game_id", ""),
            r.get("field_name", ""),
            r.get("source_a_program_key", ""),
        )
        for r in discrepancies
    }

    planned = []
    identity_counts = Counter()
    next_game_num = next_canonical_number(canonical)

    for source in sources:
        school = source.get("source_program_key", "").strip()
        opp = source.get("normalized_opponent_key", "").strip()
        season = source.get("season_label", "").strip()

        if not school or not opp or not season or not source.get("source_game_id", "").strip():
            planned.append((source, REVIEW, "", "MISSING_REQUIRED_SOURCE_IDENTITY"))
            identity_counts[REVIEW] += 1
            continue

        team_a, team_b = ordered_pair(school, opp)
        candidates = index.get((team_a, team_b, season), [])

        # Idempotence first: a source row already represented in assertions must keep its canonical link.
        source_pair = (source.get("source_program_key", ""), source.get("source_game_id", ""))
        prior_rows = assertions_by_source.get(source_pair, [])
        prior_ids = sorted({r.get("canonical_game_id", "").strip() for r in prior_rows if r.get("canonical_game_id", "").strip()})
        if len(prior_ids) == 1:
            status, game_id, method = CONFIDENT, prior_ids[0], "EXISTING_SOURCE_ASSERTION"
        elif len(prior_ids) > 1:
            status, game_id, method = REVIEW, "", "SOURCE_ASSERTION_LINKS_MULTIPLE_CANONICAL_GAMES"
        elif source_pair[1] in frozen_identity_bindings:
            if args.apply and sealed_identity_plan is None:
                raise ValueError("Expansion identity bindings require sealed Gate 1 ingestion")
            game_id = frozen_identity_bindings[source_pair[1]]
            sealed_decision = sealed_identity_decisions.get(source_pair[1])
            if sealed_decision and sealed_decision != "MATCH_CANONICAL:" + game_id:
                raise ValueError("Sealed identity conflicts with approved expansion binding: " + source_pair[1])
            status, method = CONFIDENT, "OWNER_APPROVED_EXPANSION_IDENTITY_ONLY"
        else:
            sealed_decision = sealed_identity_decisions.get(
                source.get("source_game_id", "").strip()
            )
            if sealed_decision:
                status, game_id, method = resolve_sealed_identity_decision(
                    source,
                    sealed_decision,
                    candidates,
                    canonical_by_id,
                    confident_collision_force_new_authority.get(
                        source.get("source_game_id", "").strip(),
                        "",
                    ),
                )
                if status == NEW_GAME:
                    game_id = f"CBBG-{next_game_num:07d}"
                    next_game_num += 1
                planned.append((source, status, game_id, method))
                identity_counts[status] += 1
                continue
            override_result = resolve_identity_override(source, candidates, assertions_by_source, canonical_by_id)
            if override_result is not None:
                status, game_id, method = override_result
            else:
                status, game_id, method = identify_game(source, candidates)

        if status == NEW_GAME:
            game_id = f"CBBG-{next_game_num:07d}"
            next_game_num += 1

        planned.append((source, status, game_id, method))
        identity_counts[status] += 1

    print("College Basketball History — school ingestion")
    print(f"Repository: {repo_root}")
    print(f"School:     {args.school_key}")
    print(f"Mode:       {'APPLY' if args.apply else 'DRY RUN'}")
    print()
    print(f"Source rows:                         {len(all_sources):,}")
    print(f"Publication-eligible source rows:   {len(sources):,}")
    print(f"Top-level source rows:              {len(top_level_sources):,}")
    print(f"Publication-excluded rows preserved:{len(pre_cutoff_sources):>7,}")
    if pre_cutoff_sources:
        excluded_seasons = sorted(
            source.get("season_label", "").strip()
            for source in pre_cutoff_sources
        )
        print(
            "Publication-excluded season range: "
            f"{excluded_seasons[0]} through {excluded_seasons[-1]} "
            "(excluded from target ingestion)"
        )
    print(f"Existing-game matches:      {identity_counts[CONFIDENT]:,}")
    print(f"New canonical games:        {identity_counts[NEW_GAME]:,}")
    print(f"Identity review required:   {identity_counts[REVIEW]:,}")

    if identity_counts[REVIEW]:
        print()
        print("STOP: review-required identities exist. No files will be changed.")
        for source, status, game_id, method in [x for x in planned if x[1] == REVIEW][:20]:
            print(
                f"  - {source.get('source_game_id','')} | "
                f"{source.get('season_label','')} | "
                f"{source.get('game_date','') or '[no exact date]'} | "
                f"{source.get('normalized_opponent_name','')} | {method}"
            )
        return 0

    new_assertions = []
    new_local_assertions = []
    new_canonical = []
    new_discrepancies = []
    zero_delta_discrepancy_audit = []
    canonical_enrichments = []
    canonical_enrichment_game_ids = set()
    next_disc_num = next_discrepancy_number(discrepancies)

    # Temporary lookup includes newly planned canonical games so assertions can link immediately.
    temp_canonical_by_id = dict(canonical_by_id)

    for source, status, game_id, method in planned:
        if status == NEW_GAME:
            row = build_new_canonical(
                source,
                game_id,
                venue_name_map,
                venue_metadata_map,
            )
            new_canonical.append(row)
            temp_canonical_by_id[game_id] = row

        source_pair = (source.get("source_program_key", ""), source.get("source_game_id", ""))
        if source_pair not in existing_source_pairs:
            assertion = build_assertion(source, game_id, method)
            new_assertions.append(assertion)
            existing_source_pairs.add(source_pair)
        if (
            local_assertions_path.exists()
            and source_pair not in local_source_pairs
        ):
            new_local_assertions.append(
                build_assertion(source, game_id, method)
            )
            local_source_pairs.add(source_pair)

        if status == CONFIDENT:
            can = temp_canonical_by_id[game_id]
            for field_name, source_value, canonical_value in discrepancy_candidates(source, can):
                discrepancy_key = (
                    game_id,
                    field_name,
                    source.get("source_program_key", ""),
                )
                if discrepancy_key in existing_discrepancy_keys:
                    continue

                zero_delta_discrepancy_audit.append({
                    "source_game_id": source.get("source_game_id", ""),
                    "canonical_game_id": game_id,
                    "field_name": field_name,
                    "source_value": source_value,
                    "canonical_value": canonical_value,
                })
                new_discrepancies.append({
                    "discrepancy_id": f"DISC-{next_disc_num:06d}",
                    "canonical_game_id": game_id,
                    "field_name": field_name,
                    "source_a_program_key": source.get("source_program_key", ""),
                    "source_a_value": source_value,
                    "source_b_program_key": "",
                    "source_b_value": "",
                    "canonical_value": canonical_value,
                    "status": "UNDER_REVIEW",
                    "resolution_basis": "",
                    "notes": "Automatically detected during school ingestion; canonical value was not overwritten.",
                })
                next_disc_num += 1
                existing_discrepancy_keys.add(discrepancy_key)

            # A matched source may add supported metadata that the
            # canonical game does not yet know. Registry-backed physical-venue
            # geography corrections are the one intentional nonblank replacement.
            for field_name, source_value in apply_canonical_enrichment_candidates(
                source,
                can,
                venue_metadata_map,
            ):
                canonical_enrichments.append(
                    (game_id, field_name, source_value)
                )
                canonical_enrichment_game_ids.add(game_id)

    planned_ncaa_errors = canonical_ncaa_errors(
        canonical + new_canonical,
        global_venues_by_id,
    )
    if planned_ncaa_errors:
        print("FAIL: planned ingestion would violate permanent NCAA safety:")
        for problem in planned_ncaa_errors[:50]:
            print(f"  - {problem}")
        if len(planned_ncaa_errors) > 50:
            print(f"  ... {len(planned_ncaa_errors) - 50} more")
        print("No files were written.")
        return 1

    print(
        f"Canonical enrichments:       "
        f"{len(canonical_enrichment_game_ids):,} games / "
        f"{len(canonical_enrichments):,} fields"
    )
    print(f"Assertions to add:           {len(new_assertions):,}")
    if local_assertions_path.exists():
        print(f"Local assertion mirrors:     {len(new_local_assertions):,}")
    print(f"Discrepancies to add:        {len(new_discrepancies):,}")
    print()

    if not args.apply:
        if args.zero_delta_discrepancy_audit:
            print(
                ZERO_DELTA_DISCREPANCY_AUDIT_MARKER
                + json.dumps(
                    normalized_inherited_discrepancies(zero_delta_discrepancy_audit),
                    sort_keys=True, separators=(",", ":"),
                )
            )
        print("DRY RUN COMPLETE: no files changed.")
        if (
            not new_canonical
            and not new_assertions
            and not new_local_assertions
            and not new_discrepancies
            and not canonical_enrichments
        ):
            print("NO-OP: this school is already fully represented in the current global layers.")
        else:
            print("Re-run with --apply only after reviewing these counts.")
        return 0

    if (
        not new_canonical
        and not new_assertions
        and not new_local_assertions
        and not new_discrepancies
        and not canonical_enrichments
    ):
        print("NO-OP: nothing to apply.")
        return 0

    write_csv(canonical_path, CANONICAL_FIELDS, canonical + new_canonical)
    append_game_assertions(repo_root, ASSERTION_FIELDS, new_assertions)
    if local_assertions_path.exists() and new_local_assertions:
        write_csv(
            local_assertions_path,
            ASSERTION_FIELDS,
            local_assertions + new_local_assertions,
        )
    write_csv(discrepancies_path, DISCREPANCY_FIELDS, discrepancies + new_discrepancies)

    print("Applied updates:")
    print(f"  canonical games:   +{len(new_canonical):,}")
    print(
        f"  enrichments:       "
        f"{len(canonical_enrichment_game_ids):,} games / "
        f"{len(canonical_enrichments):,} fields"
    )
    print(f"  source assertions: +{len(new_assertions):,}")
    if local_assertions_path.exists():
        print(f"  local mirrors:     +{len(new_local_assertions):,}")
    print(f"  discrepancies:     +{len(new_discrepancies):,}")
    print()

    # Ordinary ingestion validates with the repository-local validator. Exact
    # remote/candidate orchestration may bind an authenticated validator from
    # the same external tooling runtime; this keeps pre-merge candidate proof
    # faithful without changing normal repository-local execution semantics.
    validator_override = os.environ.get("CBB_VALIDATE_DATA_TOOL_OVERRIDE", "").strip()
    validator = (
        Path(validator_override).resolve()
        if validator_override
        else repo_root / "tools" / "validate_data.py"
    )
    if validator.exists():
        validation_command = [sys.executable, str(validator), str(repo_root)]
        # A sealed apply validates the freshly written historical layers before
        # the permanent coordinator regenerates the public projection. The
        # validator independently restricts this to exact receipt-bound evidence.
        if sealed_identity_plan is not None:
            validation_command.extend(["--post-ingestion-school", args.school_key,
                                       "--post-ingestion-plan", str(args.identity_decisions.resolve())])
        result = subprocess.run(validation_command)
        if result.returncode != 0:
            print()
            print("FAIL: files were written, but post-write validation failed.")
            return result.returncode
        print()
        print("PASS: ingestion applied and post-write validation succeeded.")
    else:
        print("WARNING: validate_data.py not found; post-write validation was skipped.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
