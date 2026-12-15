#!/usr/bin/env python3
"""
Build deterministic public website JSON from the repository's curated data.

Default mode is DRY RUN. Use --apply to write site/data/.

Usage:
    python tools/build_site_data.py
    python tools/build_site_data.py --apply
    python tools/build_site_data.py /path/to/repository
    python tools/build_site_data.py /path/to/repository --apply
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import unicodedata
from collections import defaultdict
from datetime import date
from pathlib import Path
from game_assertion_store import read_game_assertions
from typing import Any

from research_stage1_aggregate_coverage import OVERLAP_SCHEMA, validate_overlap_record
from publish_historical_season_coverage import terminal_accounting_for_publication
from research_stage1_early_accounting_closeout import ACCOUNTING_SCHEMA, validate_composed_accounting_entry

from conference_reference import (
    explicit_tournament_conference_keys,
    history_errors,
    registry_by_key,
    resolved_history_key,
)
from location_safety import public_location_pair
from ncaa_safety import canonical_ncaa_errors
from program_history import (
    current_top_level_stint_start,
    normalize_scope_season,
    publication_history_games,
    publication_history_start,
    publication_conference_timeline,
    uncertain_publication_authority,
)
from research_uncertain_inception_coverage import verify_published_coverage
from primary_home_history import build_lifecycle_payload as build_primary_home_history
from venue_reference import (
    canonical_venue_geography_errors,
    load_global_venue_reference,
)


def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        raise FileNotFoundError(path)
    with path.open(newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def public_program_display_labels(
    program_rows: list[dict[str, str]],
    display_rows: list[dict[str, str]],
) -> dict[str, Any]:
    """Publish visual labels without changing registered program identity."""
    program_keys = {row["program_key"] for row in program_rows}
    labels: dict[str, dict[str, str]] = {}
    for row in display_rows:
        key = row.get("program_key", "").strip()
        header = row.get("header_short", "").strip()
        badge = row.get("badge_initialism", "").strip()
        if not key or key in labels or not header or not badge:
            raise ValueError(f"Missing/duplicate program display label or empty field: {key!r}")
        if len(header) > 16 or len(badge) > 8:
            raise ValueError(f"Program display labels exceed supported lengths: {key}")
        labels[key] = {"header_short": header, "badge_initialism": badge}
    if set(labels) != program_keys:
        raise ValueError(
            "program-display-labels.csv must cover current programs exactly; "
            f"missing={sorted(program_keys - set(labels))}, "
            f"unknown={sorted(set(labels) - program_keys)}"
        )
    return {"schema_version": 1, "programs": labels}


def yes(value: str) -> bool:
    return value.strip().lower() == "yes"


def public_accomplishments(row: dict[str, str]) -> dict[str, Any]:
    """Convert one normalized reference row to public scalar values."""
    integer_fields = (
        "conference_regular_season_championships",
        "conference_tournament_championships",
        "ncaa_tournament_appearances",
        "final_four_appearances",
        "national_championships",
    )
    payload: dict[str, Any] = {
        field: int(row[field]) if row.get(field, "").strip() else None
        for field in integer_fields
    }
    payload["best_finish_key"] = row.get("best_finish_key", "").strip() or None
    payload["best_finish_year"] = (
        int(row["best_finish_year"])
        if row.get("best_finish_year", "").strip()
        else None
    )
    return payload


def conference_publication_metadata(
    program_key: str,
    history_rows: list[dict[str, str]],
    registry: dict[str, dict[str, str]],
    games: list[dict[str, Any]],
    assertion_rows: list[dict[str, str]],
) -> dict[str, Any]:
    """Publish one conference timeline plus event/membership review flags."""
    events_by_game: dict[str, list[str]] = defaultdict(list)
    for assertion in assertion_rows:
        if assertion.get("source_program_key", "").strip() != program_key:
            continue
        if assertion.get("curated_game_type", "").strip() != "CONFERENCE_TOURNAMENT":
            continue
        game_id = assertion.get("canonical_game_id", "").strip()
        event = assertion.get("event_or_tournament", "").strip()
        if game_id and event:
            events_by_game[game_id].append(event)

    review_flags: list[dict[str, Any]] = []
    for game in games:
        if game["game_type"] != "CONFERENCE_TOURNAMENT":
            continue
        game_id = game["canonical_game_id"]
        membership_key = resolved_history_key(history_rows, game["season_label"])
        explicit_keys = explicit_tournament_conference_keys(
            events_by_game.get(game_id, []), registry
        )
        conflicting_keys = sorted(explicit_keys - {membership_key})
        if membership_key and conflicting_keys:
            review_flags.append(
                {
                    "canonical_game_id": game_id,
                    "membership_conference_key": membership_key,
                    "conflicting_event_conference_keys": conflicting_keys,
                    "source_events": sorted(set(events_by_game[game_id])),
                }
            )

    used_keys = {
        row.get("conference_key", "").strip()
        for row in history_rows
        if row.get("conference_key", "").strip()
    }
    labels = {
        key: registry[key].get("tournament_label", "").strip()
        for key in sorted(used_keys)
        if key in registry and registry[key].get("tournament_label", "").strip()
    }
    names = {
        key: registry[key].get("conference_name", "").strip()
        for key in sorted(used_keys)
        if key in registry and registry[key].get("conference_name", "").strip()
    }

    return {
        "conference_history": [
            {
                "start_season": row.get("start_season", "").strip(),
                "end_season": row.get("end_season", "").strip() or None,
                "conference_key": row.get("conference_key", "").strip(),
                "conference_name": row.get("conference_name", "").strip(),
                "membership_type": row.get("membership_type", "").strip(),
                **(
                    {
                        "classification": row.get("classification", "").strip(),
                    }
                    if row.get("classification", "").strip()
                    else {}
                ),
            }
            for row in history_rows
        ],
        "conference_names": names,
        "conference_tournament_labels": labels,
        "conference_tournament_review_flags": review_flags,
    }


def record_from_games(games: list[dict[str, Any]]) -> dict[str, int]:
    wins = sum(1 for game in games if game["result"] == "W")
    losses = sum(1 for game in games if game["result"] == "L")
    ties = sum(1 for game in games if game["result"] == "T")
    return {
        "games": len(games),
        "wins": wins,
        "losses": losses,
        "ties": ties,
    }



def require_uncertain_publication_game_counts(program_key, positions, seasons, assertion_rows):
    """Fail closed with the complete count-mismatch census, not just its first season.

    This is diagnostic only: no publication membership or coverage authority is
    altered. Distinguish target-linked identities from reciprocal-only candidates
    so a later disposition never treats an unexplained numerical delta as games.
    """
    mismatches = []
    for position in positions:
        season = position["season_label"]
        games = seasons.get(season, [])
        expected = position["identified_game_count"]
        if len(games) == expected:
            continue
        ids = {g["canonical_game_id"] for g in games}
        mismatches.append((season, expected, games, ids))
    if not mismatches:
        return
    affected_ids = set().union(*(ids for _, _, _, ids in mismatches))
    linked = defaultdict(list)
    target_by_season = defaultdict(list)
    mismatch_seasons = {season for season, _, _, _ in mismatches}
    for row in assertion_rows:
        if row.get("canonical_game_id") in affected_ids:
            linked[row["canonical_game_id"]].append(row)
        if (row.get("source_program_key") == program_key
                and row.get("season_label") in mismatch_seasons):
            target_by_season[row["season_label"]].append(row)
    census = []
    for season, expected, games, ids in mismatches:
        target = target_by_season[season]
        target_ids = {row.get("canonical_game_id") for row in target}
        extras = []
        for game in games:
            gid = game["canonical_game_id"]
            if gid in target_ids:
                continue
            extras.append({
                "canonical_game_id": gid,
                "opponent_key": game.get("opponent_key"),
                "game_date": game.get("game_date"),
                "team_score": game.get("team_score"),
                "opponent_score": game.get("opponent_score"),
                "result": game.get("result"),
                "assertions": sorted(
                    [[row.get("source_program_key", ""), row.get("source_game_id", ""),
                      row.get("assertion_id", ""), row.get("season_label", "")]
                     for row in linked[gid]]),
            })
        census.append({
            "season_label": season, "expected": expected, "actual": len(games),
            "target_assertion_count": len(target), "target_canonical_count": len(target_ids),
            "target_ids_absent_from_publication": sorted(target_ids - ids),
            "unmatched_publication_games": sorted(extras, key=lambda g: g["canonical_game_id"]),
        })
    raise ValueError("UNCERTAIN_INCEPTION_PUBLICATION_GAME_COUNT_MISMATCH:"
                     + mismatches[0][0] + "\\n" + json.dumps(census, sort_keys=True))


def proven_reciprocal_coverage_extension(
    program_key, season, named, unidentified, games, source_rows, assertion_rows,
):
    """Prove the frozen source population is a strict subset of the canonical union.

    Never infer that reciprocal-only games belong to the institutional remainder.
    Only accept complete, one-to-one source bindings with unchanged known results
    and fields, and independently asserted additional canonical games.
    """
    if source_rows is None or assertion_rows is None:
        return False
    sources = [
        row for row in source_rows
        if row.get("source_program_key") == program_key
        and normalize_scope_season(row["season_label"]) == season
    ]
    source_ids = [row.get("source_game_id") for row in sources]
    game_by_id = {game.get("canonical_game_id"): game for game in games}
    if (len(sources) != named["games"] or not all(source_ids)
        or len(set(source_ids)) != len(source_ids)
        or len(game_by_id) != len(games) or not all(game_by_id)
        or len(games) <= len(sources)):
        return False
    if record_from_games([{"result": row.get("played_result")} for row in sources]) != {
        **named, "ties": 0
    }:
        return False

    target_links = defaultdict(list)
    links_by_game = defaultdict(list)
    for assertion in assertion_rows:
        game_id = assertion.get("canonical_game_id")
        if assertion.get("source_program_key") == program_key:
            target_links[assertion.get("source_game_id")].append(game_id)
        if game_id in game_by_id:
            links_by_game[game_id].append(assertion)
    matched = set()
    for row in sources:
        links = target_links[row["source_game_id"]]
        if len(links) != 1 or links[0] not in game_by_id or links[0] in matched:
            return False
        game = game_by_id[links[0]]
        if (game.get("result") != row.get("played_result")
            or game.get("opponent_key") != row.get("normalized_opponent_key")
            or (row.get("game_date") and game.get("game_date") != row["game_date"])):
            return False
        for field in ("team_score", "opponent_score"):
            if row.get(field) not in (None, "") and str(game.get(field)) != str(row[field]):
                return False
        matched.add(links[0])

    extras = [game for game_id, game in game_by_id.items() if game_id not in matched]
    for game in extras:
        links = links_by_game[game["canonical_game_id"]]
        if (game.get("result") not in {"W", "L"}
            or any(link.get("source_program_key") == program_key for link in links)
            or not any(link.get("source_program_key") == game.get("opponent_key")
                       and link.get("source_game_id") for link in links)):
            return False
    extra_record = record_from_games(extras)
    return all(extra_record[key] <= unidentified[key] for key in ("wins", "losses", "games"))


def validated_historical_coverage(
    rows: list[dict[str, str]],
    program_key: str,
    seasons: dict[str, list[dict[str, Any]]],
    authority_cases: dict[tuple[str, str], dict[str, Any]],
    *,
    source_rows: list[dict[str, str]] | None = None,
    assertion_rows: list[dict[str, str]] | None = None,
) -> list[dict[str, Any]]:
    """Season notes are separate from canonical games and never alter opponent series."""
    result = []
    used = set()
    mismatches = []

    def coverage_mismatch(season, canonical_season, official, named, unidentified, authority, documented):
        # Diagnostic only: census exact discrepant populations; never admit a game.
        games = seasons.get(canonical_season, [])
        sources = [
            row for row in (source_rows or [])
            if row.get("season_label") in {season, canonical_season}
        ]
        source_ids = {row.get("source_game_id") for row in sources}
        canonical_ids = {row.get("canonical_game_id") for row in games}
        bindings = [
            [row.get("source_program_key"), row.get("source_game_id"), row.get("canonical_game_id")]
            for row in (assertion_rows or [])
            if row.get("canonical_game_id") in canonical_ids
            or (row.get("source_program_key") == program_key and row.get("source_game_id") in source_ids)
        ]
        mismatches.append({
            "season": season, "official": official, "identified": named,
            "unidentified": unidentified, "canonical": documented,
            "authority_records": {key: authority.get(key) for key in (
                "institutional_record", "identified_record", "unidentified_record")},
            "canonical_games": [
                [game.get(key) for key in ("canonical_game_id", "game_date", "opponent_key", "result",
                                           "team_score", "opponent_score")]
                for game in games
            ],
            "source_games": [
                [row.get(key) for key in ("source_game_id", "game_date", "normalized_opponent_key",
                                          "played_result", "team_score", "opponent_score")]
                for row in sources
            ],
            "assertion_bindings": bindings,
        })

    normalized_authority_cases: dict[tuple[str, str], dict[str, Any]] = {}
    for (authority_program, authority_season), authority in authority_cases.items():
        try:
            normalized_authority_season = normalize_scope_season(authority_season)
        except ValueError as exc:
            raise ValueError(
                "Historical coverage owner authority season invalid: "
                f"{authority_program}/{authority_season}"
            ) from exc
        authority_key = (authority_program, normalized_authority_season)
        if authority_key in normalized_authority_cases:
            raise ValueError(
                "Historical coverage owner authority keys duplicated after season "
                f"normalization: {authority_program}/{normalized_authority_season}"
            )
        normalized_authority_cases[authority_key] = authority

    for row in rows:
        if row.get("program_key") != program_key:
            continue
        season = row.get("season_label", "").strip()
        if not season:
            raise ValueError(
                f"Duplicate or blank historical coverage season: {program_key}/{season}"
            )
        try:
            canonical_season = normalize_scope_season(season)
        except ValueError as exc:
            raise ValueError(
                f"Historical coverage season invalid: {program_key}/{season}"
            ) from exc
        if canonical_season in used:
            raise ValueError(
                f"Duplicate or blank historical coverage season: {program_key}/{season}"
            )
        used.add(canonical_season)
        authority = normalized_authority_cases.get((program_key, canonical_season))
        if authority is None:
            raise ValueError(
                f"Historical coverage lacks owner authority: {program_key}/{season}"
            )
        if row.get("owner_disposition") != authority.get("owner_disposition"):
            raise ValueError(
                f"Historical coverage owner authority mismatch: {program_key}/{season}"
            )
        closeout_sha = row.get("stage1_audit_sha256", "").strip()
        if not re.fullmatch(r"[a-f0-9]{64}", closeout_sha):
            raise ValueError(
                f"Historical coverage audit SHA-256 required: {program_key}/{season}"
            )
        documented = record_from_games(seasons.get(canonical_season, []))
        if documented["ties"]:
            raise ValueError(
                f"Historical coverage cannot infer tie outcome: {program_key}/{season}"
            )

        def record(prefix: str) -> dict[str, int]:
            try:
                return {
                    key: int(row[f"{prefix}_{key}"])
                    for key in ("wins", "losses", "games")
                }
            except (KeyError, TypeError, ValueError) as exc:
                raise ValueError(
                    f"Historical coverage record is incomplete: {program_key}/{season}"
                ) from exc

        official = record("official")
        named = record("documented")
        if authority.get("source_equivalence") is not None and row.get("source_label") != authority.get("source_description"):
            raise ValueError("Historical coverage source equivalence mismatch")
        if authority.get("coverage_schema") == OVERLAP_SCHEMA:
            validate_overlap_record(authority, require_audit=False)
            try:
                unidentified = {"games": int(row["unidentified_games"])}
            except (TypeError, ValueError, KeyError) as exc:
                raise ValueError("Historical coverage overlap game count invalid") from exc
            named["unknown_results"] = named["games"] - named["wins"] - named["losses"]
            canonical_named = {k: documented[k] for k in ("wins", "losses", "games")}
            canonical_named["unknown_results"] = documented["games"] - documented["wins"] - documented["losses"]
            if (row.get("unidentified_wins") != "" or row.get("unidentified_losses") != ""
                or official != authority["institutional_record"]
                or named != authority["identified_record"] or named != canonical_named
                or unidentified != authority["unidentified_record"]):
                coverage_mismatch(season, canonical_season, official, named, unidentified, authority, documented)
                continue
            source = row.get("source_label", "").strip()
            if not source:
                raise ValueError("Historical coverage requires institutional source")
            result.append({
                "season_label": canonical_season, "official_record": official,
                "documented_record": named, "unidentified_record": unidentified,
                "coverage_schema": OVERLAP_SCHEMA,
                "known_result_remainder": authority["known_result_remainder"],
                "source_label": source,
                "note": (f"Institutional records give {official['wins']}-{official['losses']} across "
                         f"{official['games']} games. {named['games']} games are identified here "
                         f"({named['wins']} wins, {named['losses']} losses, "
                         f"{named['unknown_results']} unknown results). "
                         f"{unidentified['games']} game identities remain unrecovered. "
                         "The aggregate does not establish the unidentified games' W/L split "
                         "or any identified game's unknown result."),
                "terminal_classification": "EARLY_HISTORY_AGGREGATE_RECONCILED_GAP",
                "stage1_audit_sha256": closeout_sha, "owner_disposition": row["owner_disposition"],
            })
            continue
        if authority.get("coverage_schema") is not None:
            raise ValueError("Historical coverage unsupported schema")
        unidentified = record("unidentified")
        canonical_record = {k: documented[k] for k in ("wins", "losses", "games")}
        reciprocal_extension = False
        if named != canonical_record and named == authority.get("identified_record") and unidentified == authority.get("unidentified_record"):
            reciprocal_extension = proven_reciprocal_coverage_extension(
                program_key, canonical_season, named, unidentified,
                seasons.get(canonical_season, []), source_rows, assertion_rows,
            )
        if (
            official != authority.get("institutional_record")
            or named != authority.get("identified_record")
            or unidentified != authority.get("unidentified_record")
            or (named != canonical_record and not reciprocal_extension)
            or official["wins"] + official["losses"] != official["games"]
            or named["wins"] + named["losses"] != named["games"]
            or unidentified["wins"] + unidentified["losses"]
            != unidentified["games"]
            or unidentified["games"] <= 0
            or any(
                official[k] - named[k] != unidentified[k]
                for k in ("wins", "losses", "games")
            )
        ):
            coverage_mismatch(season, canonical_season, official, named, unidentified, authority, documented)
            continue
        source = row.get("source_label", "").strip()
        if not source:
            raise ValueError(
                f"Historical coverage requires institutional source: "
                f"{program_key}/{season}"
            )
        note = (
            f"Institutional records give {official['wins']}-{official['losses']} across "
            f"{official['games']} games. {named['games']} individual game results "
            f"({named['wins']}-{named['losses']}) are documented here. "
            f"The remaining {unidentified['games']} games collectively account for "
            f"{unidentified['wins']} wins and {unidentified['losses']} losses; "
            "their opponents, dates, and scores remain unidentified in available sources."
        )
        if reciprocal_extension:
            note = (
                f"Institutional record: {official['wins']}-{official['losses']} "
                f"({official['games']} games). Frozen identified-source record: "
                f"{named['wins']}-{named['losses']} ({named['games']} games). "
                f"Canonical game record: {canonical_record['wins']}-{canonical_record['losses']} "
                f"({canonical_record['games']} games), including independently asserted reciprocal games. "
                f"The frozen source-accounting remainder was {unidentified['wins']}-{unidentified['losses']} "
                f"({unidentified['games']} games); it is not a current count of unidentified canonical games. "
                "No overlap with the institutional aggregate or remaining game identities is inferred."
            )
        result.append(
            {
                "season_label": canonical_season,
                "official_record": official,
                "documented_record": named,
                "unidentified_record": unidentified,
                **({"canonical_record": canonical_record,
                    "source_accounting_basis": "FROZEN_IDENTIFIED_SOURCE_WITH_RECIPROCAL_EXTENSION"}
                   if reciprocal_extension else {}),
                "source_label": source,
                "note": note,
                "terminal_classification": "EARLY_HISTORY_AGGREGATE_RECONCILED_GAP",
                "stage1_audit_sha256": closeout_sha,
                "owner_disposition": row["owner_disposition"],
            }
        )
    if mismatches:
        raise ValueError(
            "Historical coverage arithmetic/canonical discrepancy: "
            + program_key + "/" + ",".join(item["season"] for item in mismatches)
            + "\nHISTORICAL_COVERAGE_MISMATCH_DETAILS="
            + json.dumps(mismatches, sort_keys=True, separators=(",", ":"))
        )
    return sorted(result, key=lambda item: item["season_label"])


def validated_historical_accounting(
    rows: list[dict[str, str]],
    program_key: str,
    seasons: dict[str, list[dict[str, Any]]],
    authority_cases: dict[tuple[str, str], dict[str, Any]],
) -> list[dict[str, Any]]:
    """Preserve source-accounting contradictions without changing canonical games."""

    result = []
    used = set()
    normalized_authority_cases: dict[tuple[str, str], dict[str, Any]] = {}
    for (authority_program, authority_season), authority in authority_cases.items():
        try:
            normalized_authority_season = normalize_scope_season(authority_season)
        except ValueError as exc:
            raise ValueError(
                "Historical accounting owner authority season invalid: "
                f"{authority_program}/{authority_season}"
            ) from exc
        authority_key = (authority_program, normalized_authority_season)
        if authority_key in normalized_authority_cases:
            raise ValueError(
                "Historical accounting owner authority keys duplicated after season "
                f"normalization: {authority_program}/{normalized_authority_season}"
            )
        normalized_authority_cases[authority_key] = authority

    for row in rows:
        if row.get("program_key") != program_key:
            continue
        season = row.get("season_label", "").strip()
        if not season:
            raise ValueError(
                f"Duplicate or blank historical accounting season: {program_key}/{season}"
            )
        try:
            canonical_season = normalize_scope_season(season)
        except ValueError as exc:
            raise ValueError(
                f"Historical accounting season invalid: {program_key}/{season}"
            ) from exc
        if canonical_season in used:
            raise ValueError(
                f"Duplicate or blank historical accounting season: {program_key}/{season}"
            )
        used.add(canonical_season)
        authority = normalized_authority_cases.get((program_key, canonical_season))
        if authority is None:
            raise ValueError(
                f"Historical accounting lacks owner authority: {program_key}/{season}"
            )
        if (
            row.get("classification")
            != "EARLY_HISTORY_SOURCE_ACCOUNTING_CONTRADICTION"
            or row.get("owner_disposition") != authority.get("owner_disposition")
        ):
            raise ValueError(
                f"Historical accounting owner authority mismatch: {program_key}/{season}"
            )
        audit_sha = row.get("stage1_audit_sha256", "").strip()
        if not re.fullmatch(r"[a-f0-9]{64}", audit_sha):
            raise ValueError(
                f"Historical accounting audit SHA-256 required: {program_key}/{season}"
            )
        if canonical_season not in seasons:
            raise ValueError(
                "Historical accounting season has no documented canonical games: "
                f"{program_key}/{season}"
            )

        def record(prefix: str) -> dict[str, int]:
            try:
                return {
                    key: int(row[f"{prefix}_{key}"])
                    for key in ("wins", "losses", "games")
                }
            except (KeyError, TypeError, ValueError) as exc:
                raise ValueError(
                    f"Historical accounting record is incomplete: {program_key}/{season}"
                ) from exc

        official = record("official")
        documented = record("documented")
        try:
            delta = {
                key: int(row[f"delta_{key}"])
                for key in ("wins", "losses", "games")
            }
        except (KeyError, TypeError, ValueError) as exc:
            raise ValueError(
                f"Historical accounting delta is incomplete: {program_key}/{season}"
            ) from exc

        composed_accounting = authority.get("accounting_schema") == ACCOUNTING_SCHEMA
        if composed_accounting:
            validate_composed_accounting_entry(authority)
            for record, key in ((official, "institutional_record"), (documented, "identified_record")):
                if "ties" in authority[key]:
                    record["ties"] = record["games"] - record["wins"] - record["losses"]
            if "ties" in authority["mechanical_delta"]:
                delta["ties"] = official.get("ties", 0) - documented.get("ties", 0)
        elif authority.get("accounting_schema") is not None:
            raise ValueError("ACCOUNTING_UNSUPPORTED_SCHEMA")

        # This authority describes the frozen target-source identified ledger,
        # not the later reciprocal-enriched canonical union for the season. Canonical
        # publication state must contain the season, but its W/L/tie composition is
        # intentionally not used to rewrite or invalidate the authenticated source
        # accounting record.
        if (
            official != authority.get("institutional_record")
            or documented != authority.get("identified_record")
            or delta != authority.get("mechanical_delta")
            or official["wins"] + official["losses"] + official.get("ties", 0) != official["games"]
            or documented["wins"] + documented["losses"] + documented.get("ties", 0) != documented["games"]
            or any(
                official[key] - documented[key] != delta[key]
                for key in ("wins", "losses", "games")
            )
        ):
            raise ValueError(
                f"Historical accounting arithmetic/authority discrepancy: "
                f"{program_key}/{season}"
            )
        result.append(
            {
                "season_label": canonical_season,
                "official_record": official,
                "documented_record": documented,
                "mechanical_delta": delta,
                **({"accounting_schema": ACCOUNTING_SCHEMA,
                    "competing_assertions": authority["competing_assertions"]} if composed_accounting else {}),
                "source_label": row.get("source_label", "").strip(),
                "note": row.get("public_note", "").strip()
                or (
                    "Institutional season/cumulative accounting conflicts with the "
                    "preserved identified game list. The diagnostic delta is not a "
                    "missing-game count and is not used to add, remove, or reclassify games."
                ),
                "terminal_classification":
                    "EARLY_HISTORY_SOURCE_ACCOUNTING_CONTRADICTION",
                "stage1_audit_sha256": audit_sha,
                "owner_disposition": row["owner_disposition"],
            }
        )
    return sorted(result, key=lambda item: item["season_label"])


def validated_terminal_accounting(repo_root: Path, program_key: str, seasons: dict) -> list[dict]:
    """Publish diagnostic source accounting without treating it as game counts."""
    result = []
    for record in terminal_accounting_for_publication(repo_root, program_key):
        season = normalize_scope_season(record["season"])
        if season not in seasons:
            raise ValueError(
                "Terminal source accounting season lacks documented canonical games: "
                + program_key + "/" + season
            )
        result.append({
            "season_label": season,
            "terminal_classification": record["terminal_class"],
            "reported_institutional_record": record["reported_institutional"],
            "identified_source_record": record["identified_competitive"],
            "independent_additional_loss_possible": True,
            "unidentified_game_count_asserted": False,
            "note": record["publication_caveat"],
            "owner_disposition": record["owner_disposition"],
        })
    return result


def json_text(payload: Any) -> str:
    return json.dumps(
        payload,
        ensure_ascii=False,
        indent=2,
        sort_keys=False,
    ) + "\n"


def perspective_game(
    row: dict[str, str],
    program_key: str,
    opponent_names: dict[str, str],
    venue_names: dict[str, str],
    programs: dict[str, dict[str, str]],
) -> dict[str, Any]:
    team_a = row["team_a_key"]
    team_b = row["team_b_key"]

    score_a = row["team_a_score"].strip()
    score_b = row["team_b_score"].strip()

    if program_key == team_a:
        opponent_key = team_b
        team_score = int(score_a) if score_a else None
        opponent_score = int(score_b) if score_b else None
    elif program_key == team_b:
        opponent_key = team_a
        team_score = int(score_b) if score_b else None
        opponent_score = int(score_a) if score_a else None
    else:
        raise ValueError(
            f'{row["canonical_game_id"]}: {program_key!r} is not a participant.'
        )

    result_winner = row["result_winner_team_key"].strip()
    if result_winner == program_key:
        result = "W"
    elif result_winner == opponent_key:
        result = "L"
    elif team_score is not None and opponent_score is not None and team_score == opponent_score:
        result = "T"
    else:
        result = None

    site_type = row["site_type"]
    designated_home = row["designated_home_team_key"]

    if site_type == "NEUTRAL":
        site = "NEUTRAL"
    elif site_type == "UNKNOWN":
        site = "UNKNOWN"
    elif designated_home == program_key:
        site = "HOME"
    else:
        site = "AWAY"

    opponent_program = programs.get(opponent_key)

    public_city, public_state = public_location_pair(
        row.get("site_city", ""), row.get("site_state", "")
    )

    return {
        "canonical_game_id": row["canonical_game_id"],
        "season_label": row["season_label"],
        "game_date": row["game_date"] or None,
        "date_precision": row["date_precision"],
        "opponent_key": opponent_key,
        "opponent_name": opponent_names[opponent_key],
        "opponent_current_d1": (
            yes(opponent_program["current_d1"]) if opponent_program else False
        ),
        "opponent_public_page_enabled": (
            yes(opponent_program["public_page_enabled"]) if opponent_program else False
        ),
        "team_score": team_score,
        "opponent_score": opponent_score,
        "score_known": team_score is not None and opponent_score is not None,
        "result": result,
        "overtime_periods": int(row["overtime_periods"] or 0),
        "site": site,
        "venue_key": row["venue_key"] or None,
        "venue_id": row.get("venue_id", "").strip() or None,
        "venue_name": (
            venue_names.get(row.get("venue_id", "").strip())
            if row.get("venue_id", "").strip()
            else None
        ),
        "site_city": public_city,
        "site_state": public_state,
        "game_type": row["game_type"],
        "postseason_round": row["postseason_round"] or None,
        "administrative_status": row["administrative_status"] or None,
        "administrative_note": row["administrative_note"] or None,
    }


def game_sort_key(game: dict[str, Any]) -> tuple[str, str, str]:
    return (
        game["season_label"],
        game["game_date"] or "9999-99-99",
        game["canonical_game_id"],
    )


def normalized_name_signature(value: str) -> str:
    """
    Compare display-name variants while ignoring harmless punctuation/footnote residue.

    This is intentionally conservative: it only treats names as equivalent when their
    letters and numbers reduce to the same sequence. Truly different names still fail
    the build and require explicit reconciliation.
    """
    value = unicodedata.normalize("NFKD", value)
    value = "".join(ch for ch in value if not unicodedata.combining(ch))
    return re.sub(r"[^a-z0-9]+", "", value.casefold())


def preferred_display_name(names: set[str]) -> str:
    """
    Pick a deterministic clean display form among equivalent variants.

    Preference:
    1. no leading footnote/symbol residue;
    2. shorter cleaned label;
    3. ordinary lexical order for stable ties.
    """
    cleaned = []
    for name in names:
        candidate = re.sub(r"^[^A-Za-z0-9]+\s*", "", name).strip()
        cleaned.append(candidate)

    return sorted(
        set(cleaned),
        key=lambda value: (
            len(value),
            value.casefold(),
            value,
        ),
    )[0]


def opponent_names_by_key(
    repo_root: Path,
    programs: dict[str, dict[str, str]],
    *,
    exclude_school: str | None = None,
) -> dict[str, set[str]]:
    """Collect every registered/source display label for each opponent key."""
    names_by_key: dict[str, set[str]] = defaultdict(set)

    for key, program in programs.items():
        names_by_key[key].add(program["program_name"].strip())

    schools_dir = repo_root / "schools"
    if schools_dir.exists():
        for path in sorted(schools_dir.glob("*/opponents.csv")):
            if exclude_school and path.parent.name == exclude_school:
                continue
            for row in read_csv(path):
                key = row.get("canonical_opponent_key", "").strip()
                name = row.get("canonical_opponent_name", "").strip()
                if key and name:
                    names_by_key[key].add(name)

    return names_by_key


def historical_opponent_display_conflicts(
    repo_root: Path,
    programs: dict[str, dict[str, str]],
) -> dict[str, list[str]]:
    """Return true historical display-name collisions using publication semantics."""
    conflicts: dict[str, list[str]] = {}
    for key, names in opponent_names_by_key(repo_root, programs).items():
        if key in programs:
            continue
        signatures = {normalized_name_signature(name) for name in names}
        if len(signatures) > 1:
            conflicts[key] = sorted(names)
    return dict(sorted(conflicts.items()))


def load_opponent_names(
    repo_root: Path,
    programs: dict[str, dict[str, str]],
    *,
    pending_opponent_display_school: str | None = None,
) -> dict[str, str]:
    """Resolve public opponent displays, with one fail-closed pre-Stage-2 mode.

    Normal publication remains strict: every historical opponent key must have one
    normalized display identity project-wide.

    A scope-mutating expansion may need to regenerate derived public JSON before
    Stage 2 can perform its existing target-package display normalization. When
    pending_opponent_display_school is supplied, tolerate only conflicts caused
    by that exact target school and only when the rest of the repository already
    supplies one unambiguous display identity. The target package is never changed;
    this affects derived JSON display selection only.
    """
    names_by_key = opponent_names_by_key(repo_root, programs)
    true_conflicts = historical_opponent_display_conflicts(repo_root, programs)

    pending_school = str(pending_opponent_display_school or "").strip()
    target_names_by_key: dict[str, set[str]] = defaultdict(set)
    external_names_by_key: dict[str, set[str]] = {}
    if pending_school:
        target_path = repo_root / "schools" / pending_school / "opponents.csv"
        if not target_path.is_file():
            raise ValueError(
                "Pending opponent-display school has no opponents.csv: "
                + pending_school
            )
        for row in read_csv(target_path):
            key = row.get("canonical_opponent_key", "").strip()
            name = row.get("canonical_opponent_name", "").strip()
            if key and name:
                target_names_by_key[key].add(name)
        external_names_by_key = opponent_names_by_key(
            repo_root,
            programs,
            exclude_school=pending_school,
        )

    unresolved_conflicts: dict[str, list[str]] = {}
    resolved_names: dict[str, str] = {}
    for key, names in names_by_key.items():
        if key in programs:
            resolved_names[key] = (
                programs[key].get("display_name", "").strip()
                or programs[key]["program_name"].strip()
            )
            continue
        if key not in true_conflicts:
            resolved_names[key] = preferred_display_name(names)
            continue

        if not pending_school:
            unresolved_conflicts[key] = true_conflicts[key]
            continue

        target_names = set(target_names_by_key.get(key, set()))
        external_names = set(external_names_by_key.get(key, set()))
        target_signatures = {
            normalized_name_signature(name)
            for name in target_names
            if normalized_name_signature(name)
        }
        external_signatures = {
            normalized_name_signature(name)
            for name in external_names
            if normalized_name_signature(name)
        }

        target_causes_conflict = bool(
            target_names
            and external_names
            and target_signatures - external_signatures
        )
        if not target_causes_conflict or len(external_signatures) != 1:
            unresolved_conflicts[key] = true_conflicts[key]
            continue

        resolved_names[key] = preferred_display_name(external_names)

    if unresolved_conflicts:
        sample = "; ".join(
            f"{key}: {names}"
            for key, names in list(unresolved_conflicts.items())[:10]
        )
        raise ValueError(
            "Conflicting historical opponent display names found after "
            "punctuation/footnote normalization. Resolve before publishing. "
            + sample
        )

    return resolved_names

def load_venue_names(repo_root: Path) -> dict[str, str]:
    """Map permanent venue_id to project-stable display_name."""
    path = repo_root / "data" / "reference" / "venues.csv"
    rows = read_csv(path)

    result: dict[str, str] = {}
    for line_number, row in enumerate(rows, start=2):
        venue_id = row.get("venue_id", "").strip()
        display_name = row.get("display_name", "").strip()

        if not venue_id or not display_name:
            raise ValueError(
                f"data/reference/venues.csv line {line_number}: "
                "venue_id and display_name are required."
            )
        if venue_id in result:
            raise ValueError(f"Duplicate global venue_id: {venue_id}")

        result[venue_id] = display_name

    return result


def official_venue_name_periods(repo_root: Path) -> dict[str, Any]:
    """Publish only independently sourced official naming periods.

    Aliases and PROJECT_DISPLAY names are lookup/fallback identities, never
    automatically authoritative date spans. Intervals are inclusive.
    """
    rows = read_csv(repo_root / "data/reference/venue-names.csv")
    names_by_id: dict[str, list[dict[str, str]]] = defaultdict(list)
    for line_number, row in enumerate(rows, start=2):
        if row.get("name_type", "").strip() != "OFFICIAL_NAMING_PERIOD":
            continue
        venue_id = row.get("venue_id", "").strip()
        name = row.get("venue_name", "").strip()
        first = row.get("valid_from", "").strip()
        last = row.get("valid_to", "").strip()
        precision = row.get("date_precision", "").strip()
        source = row.get("source_basis", "").strip()
        if not venue_id or not name or not source or precision != "EXACT":
            raise ValueError(
                f"venue-names.csv line {line_number}: official naming "
                "period requires venue ID, name, source, and EXACT precision"
            )
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", first) or (
            last and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", last)
        ):
            raise ValueError(
                f"venue-names.csv line {line_number}: expected exact ISO date interval"
            )
        try:
            start_day = date.fromisoformat(first)
            end_day = date.fromisoformat(last) if last else date.max
        except ValueError as exc:
            raise ValueError(
                f"venue-names.csv line {line_number}: invalid exact naming date"
            ) from exc
        if start_day > end_day:
            raise ValueError(
                f"venue-names.csv line {line_number}: naming period ends before start"
            )
        names_by_id[venue_id].append({
            "venue_name": name, "valid_from": first, "valid_to": last,
        })

    result: dict[str, list[dict[str, str]]] = {}
    for venue_id, periods in sorted(names_by_id.items()):
        periods.sort(key=lambda row: row["valid_from"])
        for previous, current in zip(periods, periods[1:]):
            if not previous["valid_to"] or previous["valid_to"] >= current["valid_from"]:
                raise ValueError(
                    f"{venue_id}: overlapping official venue naming periods: "
                    f"{previous['venue_name']} / {current['venue_name']}"
                )
        result[venue_id] = periods
    return {"schema_version": 1, "venues": result}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "repository_root",
        nargs="?",
        default=None,
        help="Repository root; defaults to the parent of tools/.",
    )
    parser.add_argument(
        "--apply",
        action="store_true",
        help="Write generated JSON to site/data/.",
    )
    parser.add_argument(
        "--pending-opponent-display-school",
        default=None,
        help=(
            "Pre-Stage-2 expansion projection only: for historical display "
            "conflicts caused by this target school, use one unambiguous "
            "external project display in generated JSON without mutating "
            "the target package."
        ),
    )
    args = parser.parse_args()

    repo_root = (
        Path(args.repository_root).resolve()
        if args.repository_root
        else Path(__file__).resolve().parents[1]
    )

    programs_path = repo_root / "data" / "reference" / "programs.csv"
    accomplishments_path = (
        repo_root / "data" / "reference" / "program-accomplishments.csv"
    )
    memberships_path = (
        repo_root / "data" / "reference" / "conference-membership.csv"
    )
    conferences_path = repo_root / "data" / "reference" / "conferences.csv"
    games_path = repo_root / "data" / "canonical" / "games.csv"
    assertions_path = repo_root / "data" / "evidence" / "game-assertions.csv"

    program_rows = read_csv(programs_path)
    venue_naming_periods = official_venue_name_periods(repo_root)
    display_labels = public_program_display_labels(
        program_rows,
        read_csv(repo_root / "data" / "reference" / "program-display-labels.csv"),
    )
    accomplishment_rows = read_csv(accomplishments_path)
    membership_rows = read_csv(memberships_path)
    conference_rows = read_csv(conferences_path)
    canonical_rows = read_csv(games_path)
    _, assertion_rows = read_game_assertions(repo_root)
    coverage_path = repo_root / "data" / "reference" / "historical-season-coverage.csv"
    accounting_path = (
        repo_root / "data" / "reference" / "historical-season-accounting.csv"
    )
    historical_coverage_rows = read_csv(coverage_path) if coverage_path.exists() else []
    historical_accounting_rows = (
        read_csv(accounting_path) if accounting_path.exists() else []
    )

    authority_cases: dict[tuple[str, str], dict[str, Any]] = {}
    legacy_authority_path = (
        repo_root / "data" / "reference" / "early-aggregate-coverage-authorities.json"
    )
    if legacy_authority_path.exists():
        authority_registry = json.loads(
            legacy_authority_path.read_text(encoding="utf-8")
        )
        if (
            authority_registry.get("authority_type")
            != "OWNER_APPROVED_EARLY_AGGREGATE_COVERAGE"
        ):
            raise ValueError("Historical coverage owner authority registry invalid")
        for item in authority_registry.get("cases", []):
            key = (item["school_key"], item["season"])
            if key in authority_cases:
                raise ValueError("Historical coverage owner authority keys duplicated")
            authority_cases[key] = item

    accounting_authority_cases: dict[tuple[str, str], dict[str, Any]] = {}
    mixed_authority_path = (
        repo_root / "data" / "reference" / "early-history-accounting-authorities.json"
    )
    if mixed_authority_path.exists():
        mixed_registry = json.loads(mixed_authority_path.read_text(encoding="utf-8"))
        if (
            mixed_registry.get("authority_type")
            != "OWNER_APPROVED_EARLY_HISTORY_ACCOUNTING_CLOSEOUT"
        ):
            raise ValueError("Historical accounting owner authority registry invalid")
        for case in mixed_registry.get("cases", []):
            school = case.get("school_key", "")
            for item in case.get("aggregate_only_seasons", []):
                key = (school, item.get("season", ""))
                if not all(key) or key in authority_cases:
                    raise ValueError(
                        "Historical coverage owner authority keys duplicated"
                    )
                authority_cases[key] = {
                    **item,
                    "school_key": school,
                    "season": item.get("season"),
                    "parent_checkpoint_sha256":
                        case.get("parent_checkpoint_sha256"),
                    "research_base_sha": case.get("research_base_sha"),
                    "owner_disposition": case.get("owner_disposition"),
                    "unidentified_record": {
                        field: (
                            item["institutional_record"][field]
                            - item["identified_record"][field]
                        )
                        for field in ("wins", "losses", "games")
                    },
                }
            for item in case.get("accounting_contradiction_seasons", []):
                key = (school, item.get("season", ""))
                if not all(key) or key in accounting_authority_cases:
                    raise ValueError(
                        "Historical accounting owner authority keys duplicated"
                    )
                accounting_authority_cases[key] = {
                    **item,
                    "school_key": school,
                    "season": item.get("season"),
                    "parent_checkpoint_sha256":
                        case.get("parent_checkpoint_sha256"),
                    "research_base_sha": case.get("research_base_sha"),
                    "owner_disposition": case.get("owner_disposition"),
                }

    global_venues_by_id, _, _ = load_global_venue_reference(repo_root)
    venue_geo_errors = canonical_venue_geography_errors(
        canonical_rows,
        global_venues_by_id,
    )
    if venue_geo_errors:
        raise ValueError(
            "Global physical-venue geography safety gate failed:\n- "
            + "\n- ".join(venue_geo_errors[:50])
        )
    ncaa_errors = canonical_ncaa_errors(canonical_rows, global_venues_by_id)
    if ncaa_errors:
        raise ValueError(
            "NCAA Tournament publication safety gate failed:\n- "
            + "\n- ".join(ncaa_errors[:50])
        )

    programs = {row["program_key"]: row for row in program_rows}
    if len(programs) != len(program_rows):
        raise ValueError("Duplicate program_key values in programs.csv.")
    accomplishments = {
        row["program_key"]: row for row in accomplishment_rows
    }
    if len(accomplishments) != len(accomplishment_rows):
        raise ValueError(
            "Duplicate program_key values in program-accomplishments.csv."
        )
    if set(accomplishments) != set(programs):
        raise ValueError(
            "program-accomplishments.csv must contain exactly one row for every program."
        )

    if not membership_rows:
        raise ValueError("conference-membership.csv is empty.")

    conference_registry = registry_by_key(conference_rows)
    if len(conference_registry) != len(conference_rows):
        raise ValueError("conferences.csv contains blank or duplicate conference_key values.")
    unknown_current_conferences = sorted(
        {
            row["conference_key"]
            for row in membership_rows
            if row["conference_key"] not in conference_registry
        }
    )
    if unknown_current_conferences:
        raise ValueError(
            "conference-membership.csv uses unregistered conference keys: "
            + ", ".join(unknown_current_conferences)
        )

    reference_season = max(row["season_label"] for row in membership_rows)

    current_memberships = {
        row["program_key"]: row
        for row in membership_rows
        if row["season_label"] == reference_season
    }

    opponent_names = load_opponent_names(
        repo_root,
        programs,
        pending_opponent_display_school=args.pending_opponent_display_school,
    )
    venue_names = load_venue_names(repo_root)

    enabled_keys = sorted(
        row["program_key"]
        for row in program_rows
        if yes(row["public_page_enabled"])
    )

    invalid_coverage_programs = sorted({
        row.get("program_key", "")
        for row in historical_coverage_rows + historical_accounting_rows
        if row.get("program_key", "") not in enabled_keys
    })
    if invalid_coverage_programs:
        raise ValueError(
            "Historical coverage/accounting rows require enabled published programs: "
            + ", ".join(invalid_coverage_programs)
        )

    canonical_keys_for_enabled: set[str] = set()
    for row in canonical_rows:
        if row["team_a_key"] in enabled_keys or row["team_b_key"] in enabled_keys:
            canonical_keys_for_enabled.add(row["team_a_key"])
            canonical_keys_for_enabled.add(row["team_b_key"])

    missing_names = sorted(canonical_keys_for_enabled - set(opponent_names))
    if missing_names:
        raise ValueError(
            "Public-team games contain opponent keys with no known display name: "
            + ", ".join(missing_names[:20])
        )

    public_programs = []
    for row in sorted(
        program_rows,
        key=lambda r: (r["display_name"].casefold(), r["program_key"]),
    ):
        membership = current_memberships.get(row["program_key"])
        accomplishment = accomplishments[row["program_key"]]
        public_programs.append(
            {
                "program_key": row["program_key"],
                "program_name": row["program_name"],
                "display_name": row["display_name"],
                "nickname": row["nickname"],
                "city": row.get("city", ""),
                "state": row.get("state", ""),
                "primary_hex": row.get("primary_hex", ""),
                "secondary_hex": row.get("secondary_hex", ""),
                "history_start_season": (
                    row.get("history_start_season", "").strip() or None
                ),
                "published_history_start_season": (
                    publication_history_start(row, repo_root=repo_root) or None
                    if yes(row["public_page_enabled"])
                    else None
                ),
                "d1_since_season": (
                    current_top_level_stint_start(
                        row.get("history_start_season", "").strip(),
                        row.get("history_scope_intervals", "").strip(),
                    ) or None
                ),
                "history_coverage_status": row.get("history_coverage_status", "").strip(),
                **public_accomplishments(accomplishment),
                "current_d1": yes(row["current_d1"]),
                "public_page_enabled": yes(row["public_page_enabled"]),
                "current_conference": (
                    {
                        "conference_key": membership["conference_key"],
                        "conference_name": membership["conference_name"],
                    }
                    if membership
                    else None
                ),
            }
        )

    team_payloads: dict[str, dict[str, Any]] = {}
    scope_exclusion_counts: dict[str, int] = {}

    for program_key in enabled_keys:
        program = programs[program_key]
        membership = current_memberships.get(program_key)
        conference_history_path = (
            repo_root / "schools" / program_key / "conferences.csv"
        )
        conference_history = read_csv(conference_history_path)
        conference_problems = history_errors(
            conference_history,
            set(conference_registry),
            expected_program_key=program_key,
        )
        if conference_problems:
            raise ValueError(
                f"{program_key}/conferences.csv is not publishable: "
                + "; ".join(conference_problems[:10])
            )

        history_start = program.get("history_start_season", "").strip()
        history_intervals = program.get("history_scope_intervals", "").strip()
        if not history_start:
            raise ValueError(
                f"{program_key}: public program has no history_start_season."
            )
        all_program_games = [
            row
            for row in canonical_rows
            if program_key in {row["team_a_key"], row["team_b_key"]}
        ]
        uncertain_authority = uncertain_publication_authority(program, repo_root=repo_root)
        uncertain_coverage = (verify_published_coverage(
            repo_root, program_key, required=True, assertion_rows=assertion_rows)
                              if uncertain_authority is not None else None)
        scoped_canonical = publication_history_games(
            all_program_games,
            program_key,
            program, repo_root=repo_root,
        )
        scope_exclusion_counts[program_key] = (
            len(all_program_games) - len(scoped_canonical)
        )
        perspective_games = [
            perspective_game(
                row,
                program_key,
                opponent_names,
                venue_names,
                programs,
            )
            for row in scoped_canonical
        ]
        partial_public_locations = [
            game["canonical_game_id"]
            for game in perspective_games
            if bool(game["site_city"]) != bool(game["site_state"])
        ]
        if partial_public_locations:
            raise ValueError(
                "Public game data contains partial city/state geography: "
                + ", ".join(partial_public_locations[:20])
            )
        perspective_games.sort(key=game_sort_key)

        seasons: dict[str, list[dict[str, Any]]] = defaultdict(list)
        opponents: dict[str, list[dict[str, Any]]] = defaultdict(list)

        for game in perspective_games:
            seasons[game["season_label"]].append(game)
            opponents[game["opponent_key"]].append(game)

        if uncertain_coverage is not None:
            require_uncertain_publication_game_counts(
                program_key, uncertain_coverage["season_positions"], seasons, assertion_rows)
        coverage_source_path = repo_root / "schools" / program_key / "source-games.csv"
        coverage = validated_historical_coverage(
            historical_coverage_rows, program_key, seasons, authority_cases,
            source_rows=(read_csv(coverage_source_path)
                         if coverage_source_path.is_file() and any(
                             row.get("program_key") == program_key
                             for row in historical_coverage_rows) else None),
            assertion_rows=assertion_rows,
        )
        accounting = validated_historical_accounting(
            historical_accounting_rows,
            program_key,
            seasons,
            accounting_authority_cases,
        )
        terminal_accounting = validated_terminal_accounting(repo_root, program_key, seasons)
        terminal_accounting_by_season = {
            item["season_label"]: item for item in terminal_accounting
        }
        coverage_by_season = {item["season_label"]: item for item in coverage}
        accounting_by_season = {
            item["season_label"]: item for item in accounting
        }
        season_labels = (
            set(seasons) | set(coverage_by_season) | set(accounting_by_season)
        )
        public_conference_history = publication_conference_timeline(
            conference_history,
            program,
            season_labels, repo_root=repo_root,
        )
        season_summaries = []
        for season_label in sorted(season_labels, reverse=True):
            season_games = seasons.get(season_label, [])
            season_summaries.append(
                {
                    "season_label": season_label,
                    **record_from_games(season_games),
                    **({"historical_coverage": coverage_by_season[season_label]}
                       if season_label in coverage_by_season else {}),
                    **({"historical_accounting": accounting_by_season[season_label]}
                       if season_label in accounting_by_season else {}),
                    **({"terminal_source_accounting_uncertainty":
                        terminal_accounting_by_season[season_label]}
                       if season_label in terminal_accounting_by_season else {}),
                }
            )

        opponent_summaries = []
        for opponent_key, opponent_games in opponents.items():
            opponent_program = programs.get(opponent_key)
            opponent_membership = current_memberships.get(opponent_key)
            opponent_summaries.append(
                {
                    "opponent_key": opponent_key,
                    "opponent_name": opponent_names[opponent_key],
                    "current_d1": (
                        yes(opponent_program["current_d1"])
                        if opponent_program
                        else False
                    ),
                    "public_page_enabled": (
                        yes(opponent_program["public_page_enabled"])
                        if opponent_program
                        else False
                    ),
                    "current_conference": (
                        {
                            "conference_key": opponent_membership["conference_key"],
                            "conference_name": opponent_membership["conference_name"],
                        }
                        if opponent_membership
                        else None
                    ),
                    "first_season": min(
                        game["season_label"] for game in opponent_games
                    ),
                    "last_season": max(
                        game["season_label"] for game in opponent_games
                    ),
                    **record_from_games(opponent_games),
                }
            )

        opponent_summaries.sort(
            key=lambda row: (row["opponent_name"].casefold(), row["opponent_key"])
        )

        overall = record_from_games(perspective_games)
        conference_metadata = conference_publication_metadata(
            program_key,
            public_conference_history,
            conference_registry,
            perspective_games,
            assertion_rows,
        )

        team_payloads[program_key] = {
            "schema_version": 1,
            "reference_season": reference_season,
            "program": {
                "program_key": program_key,
                "program_name": program["program_name"],
                "display_name": program["display_name"],
                "nickname": program["nickname"],
                "city": program.get("city", ""),
                "state": program.get("state", ""),
                "primary_hex": program.get("primary_hex", ""),
                "secondary_hex": program.get("secondary_hex", ""),
                "history_start_season": history_start,
                "published_history_start_season": publication_history_start(program, repo_root=repo_root),
                "d1_since_season": (
                    current_top_level_stint_start(history_start, history_intervals) or None
                ),
                "history_coverage_status": program.get("history_coverage_status", "").strip(),
                **public_accomplishments(accomplishments[program_key]),
                "current_conference": (
                    {
                        "conference_key": membership["conference_key"],
                        "conference_name": membership["conference_name"],
                    }
                    if membership
                    else None
                ),
            },
            "summary": {
                **overall,
                "first_season": min(season_labels) if season_labels else None,
                "last_season": max(season_labels) if season_labels else None,
                "opponents": len(opponents),
            },
            "seasons": season_summaries,
            **({"institutional_coverage_uncertainty": uncertain_coverage} if uncertain_coverage is not None else {}),
            **({"historical_season_coverage": coverage} if coverage else {}),
            **({"historical_season_accounting": accounting} if accounting else {}),
            **({"terminal_source_accounting_uncertainties": terminal_accounting}
               if terminal_accounting else {}),
            "opponents": opponent_summaries,
            "games": perspective_games,
            **conference_metadata,
        }

    manifest = {
        "schema_version": 1,
        "reference_season": reference_season,
        "program_count": len(program_rows),
        "public_page_count": len(enabled_keys),
        "canonical_game_count": len(canonical_rows),
        "files": {
            "programs": "programs.json",
            "display_labels": "program-display-labels.json",
            "venue_name_periods": "venue-name-periods.json",
            "primary_home_history": "primary-home-history.json",
            "teams_root": "teams/",
        },
    }

    programs_payload = {
        "schema_version": 1,
        "reference_season": reference_season,
        "programs": public_programs,
    }

    planned = {
        repo_root / "site" / "data" / "manifest.json": json_text(manifest),
        repo_root / "site" / "data" / "programs.json": json_text(programs_payload),
        repo_root / "site" / "data" / "program-display-labels.json": json_text(display_labels),
        repo_root / "site" / "data" / "venue-name-periods.json": json_text(venue_naming_periods),
        repo_root / "site" / "data" / "primary-home-history.json": json_text(
            build_primary_home_history(repo_root, enabled_keys, pending_school=args.pending_opponent_display_school)
        ),
    }
    for program_key, payload in team_payloads.items():
        planned[
            repo_root / "site" / "data" / "teams" / f"{program_key}.json"
        ] = json_text(payload)

    teams_dir = repo_root / "site" / "data" / "teams"
    expected_team_files = {
        path.resolve()
        for path in planned
        if path.parent.resolve() == teams_dir.resolve()
    }
    stale_team_files = (
        sorted(
            path
            for path in teams_dir.glob("*.json")
            if path.resolve() not in expected_team_files
        )
        if teams_dir.exists()
        else []
    )

    print("College Basketball History — public site-data build")
    print(f"Repository:          {repo_root}")
    print(f"Mode:                {'APPLY' if args.apply else 'DRY RUN'}")
    print()
    print(f"Reference season:    {reference_season}")
    print(f"Programs:            {len(program_rows):,}")
    print(f"Public pages:        {len(enabled_keys):,}")
    print(f"Canonical games:     {len(canonical_rows):,}")
    print(f"Team JSON files:     {len(team_payloads):,}")
    print(f"Stale team files:    {len(stale_team_files):,}")
    print()

    for program_key in enabled_keys:
        payload = team_payloads[program_key]
        summary = payload["summary"]
        print(
            f"- {program_key}: "
            f'{summary["games"]:,} games, '
            f'{summary["wins"]:,}-{summary["losses"]:,}'
            + (f'-{summary["ties"]:,}' if summary["ties"] else "")
            + f', {summary["opponents"]:,} opponents, '
            + f'{scope_exclusion_counts[program_key]:,} pre-scope excluded'
        )

    if not args.apply:
        print()
        print("DRY RUN COMPLETE: no files changed.")
        return 0

    for path, contents in planned.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(contents, encoding="utf-8")

    for path in stale_team_files:
        path.unlink()

    print()
    print(f"PASS: wrote {len(planned):,} deterministic JSON files under site/data/.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
