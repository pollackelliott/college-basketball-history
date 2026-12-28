#!/usr/bin/env python3
"""Generic hardening helpers for the permanent school-onboarding workflow.

The sealed-plan authority remains ``tools/onboard_school.py``. This companion moves
repeatable work earlier and makes it executable:

- ``research-check``: accept/reject a six-file portfolio before RESEARCH_FROZEN;
- ``freeze-drift``: verify that substantive historical meaning still matches
  INTEGRATION_FROZEN before Gate 1;
- ``fill-review``: expand one compact Gate 1 decision map, including optional
  owner-reviewed source/canonical patches and decision-bound accomplishment value
  corrections, into review.csv;
- ``carry-forward``: reuse prior owner decisions only when the decision universe is
  substantively identical after a purely technical repair;
- ``rehearse-review``: run the complete disposable transaction and automated gate
  suite before Gate 1; with ``--map``, rehearse an agent recommendation map without
  mutating the real review or implying owner approval;
- ``diagnose-reconciliation``: reproduce one exact recommendation map in a disposable
  repository and persist a compact trace for one canonical game's reconciliation path.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import json
import re
import shutil
import tempfile
import zipfile
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

import onboard_school
from home_chronology_accounting import accounting_report, read_accounting_block
from home_chronology_contract import is_physical_only_assignment, select_physical_venue_relationship
from home_chronology_applicability import ORDINARY, chronology_applicability
from administrative_status import administrative_status_errors
from integration_freeze_guard import (
    assert_no_unapproved_semantic_drift,
    print_semantic_drift_report,
    semantic_drift_report,
)
from reconciliation_trace import ReconciliationTrace
from onboarding_plan import (
    ACCOMPLISHMENT_PATCH_FIELDS,
    CANONICAL_PATCH_FIELDS,
    PATCH_CAPABLE_DECISION_CATEGORIES,
    REQUIRED_PACKAGE_FILES,
    SOURCE_PATCH_FIELDS,
    VENUE_RELATIONSHIP_PATCH_FIELDS,
    WorkflowError,
    approve_plan,
)
from venue_geography import normalize_jurisdiction
from site_completeness import (
    has_supported_foreign_locality,
    source_home_chronology_report,
    source_site_completeness_report,
)


SUBSTANTIVE_REVIEW_FIELDS = (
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
)

# These fields are owner-controlled decision payloads, not regenerated
# preflight inputs.  If the underlying substantive review row is unchanged,
# carry-forward must preserve them exactly from the previously approved review.
OWNER_REVIEW_PAYLOAD_FIELDS = (
    "canonical_patch_json",
    "source_patch_json",
    "venue_relationship_patch_json",
    "notes",
)

TECHNICAL_PREVIEW_APPROVED_BY = "technical-readiness-preview"
TECHNICAL_PREVIEW_APPROVED_AT = "1970-01-01T00:00:00+00:00"

ALLOWED_SITES = {
    "SOURCE_PROGRAM_HOME",
    "OPPONENT_HOME",
    "NEUTRAL",
    "UNKNOWN",
}
ALLOWED_GAME_TYPES = {
    "REGULAR_SEASON",
    "CONFERENCE_TOURNAMENT",
    "NCAA_TOURNAMENT",
    "NIT",
    "POSTSEASON",
}
ALLOWED_NCAA_ROUNDS = {
    "Play-in",
    "R64",
    "R32",
    "Sweet Sixteen",
    "Elite Eight",
    "Final Four",
    "Championship",
}

def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _read_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        return list(reader.fieldnames or []), list(reader)


def _write_review(
    path: Path,
    fieldnames: list[str],
    rows: list[dict[str, str]],
) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def _allowed_actions(row: dict[str, str]) -> set[str]:
    return {
        value.strip()
        for value in row.get("allowed_actions", "").split("|")
        if value.strip()
    }


def _normalize_name(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", (value or "").casefold())


def _valid_season(value: str) -> bool:
    match = re.fullmatch(r"(\d{4})-(\d{4})", value or "")
    return bool(match and int(match.group(2)) == int(match.group(1)) + 1)


def refresh_venue_assignment_summaries(
    games: list[dict[str, str]],
    venues: list[dict[str, str]],
    *,
    accepted_venue_keys_by_game: dict[str, str] | None = None,
) -> tuple[list[dict[str, str]], dict[str, Any]]:
    """Refresh only derived venue assignment summaries from exact final games.

    Historical venue identity, locality, aliases, relationship chronology and
    provenance are never inferred or changed. Matching uses the same exact
    normalized venue-name + locality model as the permanent consistency gate.
    Any game that can match more than one physical venue group fails closed.
    """

    refreshed = [dict(row) for row in venues]
    groups: dict[tuple[str, str, str], list[int]] = defaultdict(list)
    labels_to_groups: dict[
        tuple[str, str, str], set[tuple[str, str, str]]
    ] = defaultdict(set)

    for index, row in enumerate(venues):
        canonical = row.get("canonical_name", "").strip()
        if not canonical:
            continue
        city = row.get("city", "").strip()
        state = row.get("state", "").strip()
        group = (
            _normalize_name(canonical),
            city.casefold(),
            normalize_jurisdiction(state),
        )
        groups[group].append(index)
        labels = [canonical]
        labels.extend(
            alias.strip()
            for alias in row.get("aliases", "").split(";")
            if alias.strip()
        )
        for label in labels:
            normalized = _normalize_name(label)
            if normalized:
                labels_to_groups[(normalized, group[1], group[2])].add(group)

    assignments: dict[tuple[str, str, str], list[dict[str, str]]] = defaultdict(list)
    ambiguous_games: list[dict[str, Any]] = []
    for game in games:
        venue_name = game.get("curated_venue_name", "").strip()
        if not venue_name:
            continue
        lookup = (
            _normalize_name(venue_name),
            game.get("city", "").strip().casefold(),
            normalize_jurisdiction(game.get("state", "")),
        )
        matches = labels_to_groups.get(lookup, set())
        if len(matches) > 1:
            ambiguous_games.append(
                {
                    "source_game_id": game.get("source_game_id", "").strip(),
                    "curated_venue_name": venue_name,
                    "city": game.get("city", "").strip(),
                    "state": game.get("state", "").strip(),
                    "group_count": len(matches),
                }
            )
            continue
        if len(matches) == 1:
            assignments[next(iter(matches))].append(game)

    if ambiguous_games:
        raise WorkflowError(
            "venue summary refresh found ambiguous venue/locality game matches: "
            + json.dumps(ambiguous_games[:25], sort_keys=True)
        )

    # Names are not physical identities: two generations of an arena can share
    # the same name and locality.  Only split a group when the authoritative
    # parent ledger supplies an exact physical venue key for every game.
    split_assignments: dict[
        tuple[str, str, str], dict[str, list[dict[str, str]]]
    ] = {}
    for group, indexes in groups.items():
        venue_keys = {
            venues[index].get("venue_key", "").strip()
            for index in indexes
        }
        if len(venue_keys) <= 1:
            continue
        if "" in venue_keys:
            raise WorkflowError(
                "venue summary refresh found multiple physical venue identities "
                "with a blank venue key for " + repr(group)
            )
        keyed: dict[str, list[dict[str, str]]] = defaultdict(list)
        uncertain = []
        for game in assignments.get(group, []):
            game_id = game.get("source_game_id", "").strip()
            key = (accepted_venue_keys_by_game or {}).get(game_id, "").strip()
            if key not in venue_keys:
                uncertain.append({"source_game_id": game_id, "accepted_venue_key": key})
            else:
                keyed[key].append(game)
        if uncertain:
            raise WorkflowError(
                "venue summary refresh cannot disambiguate accepted physical venue keys: "
                + json.dumps(uncertain[:25], sort_keys=True)
            )
        split_assignments[group] = keyed

    # With authoritative game keys, distinguish repeated relationships for
    # the same physical building rather than crediting all games to one row.
    relationship_assignments: dict[int, list[dict[str, str]]] = defaultdict(list)
    relationship_indexes: set[int] = set()
    if accepted_venue_keys_by_game is not None or any(is_physical_only_assignment(row) for row in venues):
        for group, indexes in groups.items():
            by_key: dict[str, list[int]] = defaultdict(list)
            for index in indexes:
                by_key[venues[index].get("venue_key", "").strip()].append(index)
            for key, repeated in by_key.items():
                candidates = [venues[index] for index in repeated]
                physical_only = any(is_physical_only_assignment(row) for row in candidates)
                if not physical_only and (not key or len(repeated) < 2 or accepted_venue_keys_by_game is None):
                    continue
                if not key:
                    raise WorkflowError("physical-only assignment requires accepted venue key")
                relationship_indexes.update(repeated)
                for game in assignments.get(group, []):
                    game_id = game.get("source_game_id", "").strip()
                    game_key = (accepted_venue_keys_by_game.get(game_id, "").strip()
                                if accepted_venue_keys_by_game is not None else key)
                    if not game_key:
                        raise WorkflowError("repeated venue relationship requires accepted game key: " + game_id)
                    if game_key != key:
                        continue
                    try:
                        chosen = select_physical_venue_relationship(
                            candidates, game_date=game.get("game_date", "").strip(),
                            site_type=game.get("curated_site_type", "").strip(),
                            season_label=game.get("season_label", "").strip(),
                        )
                    except ValueError as exc:
                        raise WorkflowError(f"venue relationship assignment {game_id}: {exc}") from exc
                    index = next(i for i in repeated if venues[i] is chosen)
                    relationship_assignments[index].append(game)

    changed_fields = {
        "games_currently_assigned",
        "first_assigned_game",
        "last_assigned_game",
    }
    changed_groups: list[dict[str, Any]] = []
    changed_row_count = 0
    for group, indexes in sorted(groups.items()):
        group_games = assignments.get(group, [])
        count = len(group_games)
        dates = [game.get("game_date", "").strip() for game in group_games]
        all_dated = bool(group_games) and all(dates)
        first = min(dates) if all_dated else ""
        last = max(dates) if all_dated else ""

        owner_index = indexes[0]
        keyed_owners: set[str] = set()
        for index in indexes:
            row = refreshed[index]
            before = {field: row.get(field, "") for field in changed_fields}
            current_games = group_games if index == owner_index else []
            if group in split_assignments:
                key = venues[index].get("venue_key", "").strip()
                if key not in keyed_owners:
                    current_games = split_assignments[group].get(key, [])
                    keyed_owners.add(key)
                else:
                    current_games = []
            if index in relationship_indexes:
                current_games = relationship_assignments[index]
            current_dates = [game.get("game_date", "").strip() for game in current_games]
            complete_dates = bool(current_games) and all(current_dates)
            row["games_currently_assigned"] = str(len(current_games))
            row["first_assigned_game"] = min(current_dates) if complete_dates else ""
            row["last_assigned_game"] = max(current_dates) if complete_dates else ""
            after = {field: row.get(field, "") for field in changed_fields}
            if before != after:
                changed_row_count += 1

        original_group = [venues[index] for index in indexes]
        refreshed_group = [refreshed[index] for index in indexes]
        group_changed = any(
            any(
                original.get(field, "") != updated.get(field, "")
                for field in changed_fields
            )
            for original, updated in zip(original_group, refreshed_group)
        )
        if group_changed:
            changed_groups.append(
                {
                    "canonical_name": venues[owner_index].get("canonical_name", ""),
                    "city": venues[owner_index].get("city", ""),
                    "state": venues[owner_index].get("state", ""),
                    "venue_rows": len(indexes),
                    "games_currently_assigned": count,
                    "first_assigned_game": first,
                    "last_assigned_game": last,
                }
            )

    # Prove that no non-derived field changed.
    for original, updated in zip(venues, refreshed):
        keys = set(original) | set(updated)
        for field in keys - changed_fields:
            if original.get(field, "") != updated.get(field, ""):
                raise WorkflowError(
                    "venue summary refresh altered non-derived field "
                    f"{field!r}"
                )

    report = {
        "status": "PASS",
        "venue_rows": len(venues),
        "game_rows": len(games),
        "changed_row_count": changed_row_count,
        "changed_group_count": len(changed_groups),
        "changed_groups": changed_groups,
        "ambiguous_game_count": 0,
        "refreshed_fields": sorted(changed_fields),
    }
    return refreshed, report


def venue_summary_consistency_report(
    games: list[dict[str, str]],
    venues: list[dict[str, str]],
    *,
    source_match_venues: list[dict[str, str]] | None = None,
) -> dict[str, Any]:
    """Check package venue assignment summaries against frozen game rows.

    This is deliberately representation-only.  It does not decide which physical
    building a reused venue name means.  Instead it groups venue rows by exact
    normalized canonical name + geography and compares their declared assignment
    totals with source-game rows that resolve unambiguously to that local group
    through the group's canonical name/aliases.

    Ambiguous labels are reported but are not guessed.  Exact first/last summary
    bounds are checked only when every matching game has an exact date.

    source_match_venues may carry an authenticated pre-canonical locality for
    source matching while declared summaries are still read from the corresponding
    staged venue rows.  The lists must align one-to-one.
    """
    if source_match_venues is None:
        source_match_venues = venues
    if len(source_match_venues) != len(venues):
        raise WorkflowError(
            "venue summary consistency source-match rows must align exactly "
            "with staged venue rows"
        )

    groups: dict[tuple[str, str, str], list[int]] = defaultdict(list)
    labels_to_groups: dict[
        tuple[str, str, str], set[tuple[str, str, str]]
    ] = defaultdict(set)

    for index, match_row in enumerate(source_match_venues):
        canonical = match_row.get("canonical_name", "").strip()
        if not canonical:
            continue
        city = match_row.get("city", "").strip()
        state = match_row.get("state", "").strip()
        group = (_normalize_name(canonical), city.casefold(), normalize_jurisdiction(state))
        groups[group].append(index)
        labels = [canonical]
        labels.extend(
            alias.strip()
            for alias in match_row.get("aliases", "").split(";")
            if alias.strip()
        )
        for label in labels:
            normalized = _normalize_name(label)
            if normalized:
                labels_to_groups[
                    (normalized, city.casefold(), normalize_jurisdiction(state))
                ].add(group)

    expected_counts: Counter[tuple[str, str, str]] = Counter()
    exact_dates: dict[tuple[str, str, str], list[str]] = defaultdict(list)
    undated_counts: Counter[tuple[str, str, str]] = Counter()
    ambiguous_games: list[dict[str, Any]] = []

    for game in games:
        venue_name = game.get("curated_venue_name", "").strip()
        if not venue_name:
            continue
        lookup = (
            _normalize_name(venue_name),
            game.get("city", "").strip().casefold(),
            normalize_jurisdiction(game.get("state", "")),
        )
        matches = labels_to_groups.get(lookup, set())
        if len(matches) != 1:
            if len(matches) > 1:
                ambiguous_games.append(
                    {
                        "source_game_id": game.get("source_game_id", "").strip(),
                        "curated_venue_name": venue_name,
                        "city": game.get("city", "").strip(),
                        "state": game.get("state", "").strip(),
                        "group_count": len(matches),
                    }
                )
            continue
        group = next(iter(matches))
        expected_counts[group] += 1
        date = game.get("game_date", "").strip()
        if date:
            exact_dates[group].append(date)
        else:
            undated_counts[group] += 1

    errors: list[str] = []
    warnings: list[str] = []
    checked_groups = 0
    mismatch_groups = 0
    details: list[dict[str, Any]] = []

    for group, row_indexes in sorted(groups.items()):
        rows = [venues[index] for index in row_indexes]
        match_rows = [source_match_venues[index] for index in row_indexes]
        raw_counts = [
            row.get("games_currently_assigned", "").strip()
            for row in rows
        ]
        if not raw_counts or not all(value.isdigit() for value in raw_counts):
            if any(raw_counts):
                warnings.append(
                    "venue summary count is partially/non-numerically populated "
                    f"for {match_rows[0].get('canonical_name','[blank]')!r} "
                    f"{match_rows[0].get('city','')}, {match_rows[0].get('state','')}"
                )
            continue

        checked_groups += 1
        declared = sum(int(value) for value in raw_counts)
        expected = expected_counts.get(group, 0)
        group_errors: list[str] = []
        if declared != expected:
            group_errors.append(
                f"games_currently_assigned total {declared} != "
                f"{expected} source-game assignments"
            )

        if expected and not undated_counts.get(group):
            dates = sorted(exact_dates.get(group, []))
            declared_first = sorted(
                value
                for row in rows
                if (value := row.get("first_assigned_game", "").strip())
            )
            declared_last = sorted(
                value
                for row in rows
                if (value := row.get("last_assigned_game", "").strip())
            )
            if declared_first and min(declared_first) != dates[0]:
                group_errors.append(
                    f"first_assigned_game summary {min(declared_first)} != "
                    f"earliest source-game date {dates[0]}"
                )
            if declared_last and max(declared_last) != dates[-1]:
                group_errors.append(
                    f"last_assigned_game summary {max(declared_last)} != "
                    f"latest source-game date {dates[-1]}"
                )

        if group_errors:
            mismatch_groups += 1
            name = match_rows[0].get("canonical_name", "[blank]")
            locality = (
                match_rows[0].get("city", "").strip()
                + ", "
                + match_rows[0].get("state", "").strip()
            ).strip(", ")
            for issue in group_errors:
                errors.append(
                    f"venue summary {name!r} {locality}: {issue}"
                )

        details.append(
            {
                "canonical_name": match_rows[0].get("canonical_name", "").strip(),
                "city": match_rows[0].get("city", "").strip(),
                "state": match_rows[0].get("state", "").strip(),
                "staged_city": rows[0].get("city", "").strip(),
                "staged_state": rows[0].get("state", "").strip(),
                "venue_rows": len(rows),
                "declared_games_currently_assigned": declared,
                "source_game_assignments": expected,
                "undated_source_games": undated_counts.get(group, 0),
                "errors": group_errors,
            }
        )

    if ambiguous_games:
        warnings.append(
            f"{len(ambiguous_games)} source-game venue label(s) match more "
            "than one local venue-summary group; summary arithmetic was not "
            "guessed for those rows"
        )

    return {
        "status": "PASS" if not errors else "FAIL",
        "errors": errors,
        "warnings": warnings,
        "checked_groups": checked_groups,
        "mismatch_groups": mismatch_groups,
        "ambiguous_game_count": len(ambiguous_games),
        "ambiguous_game_examples": ambiguous_games[:25],
        "groups": details,
    }


PRIMARY_SOURCE_CUTOFF_LABEL = "Primary-source historical results cutoff"
REQUIRED_COMPLETED_CUTOFF_LABEL = "Required completed-season cutoff"


def _coverage_note_value(text: str, label: str) -> str:
    match = re.search(
        rf"(?mi)^\s*-\s*{re.escape(label)}:\s*(\S+)\s*$",
        text or "",
    )
    return match.group(1).strip() if match else ""


def _research_coverage_report(
    source_notes: str,
    games: list[dict[str, str]],
) -> dict[str, Any]:
    """Validate the explicit Research coverage declaration.

    Coverage is never inferred from a media-guide filename/title. Legacy frozen
    packages that predate the declaration remain readable, but every package that
    supplies either marker must supply and satisfy both.
    """

    primary = _coverage_note_value(source_notes, PRIMARY_SOURCE_CUTOFF_LABEL)
    required = _coverage_note_value(
        source_notes, REQUIRED_COMPLETED_CUTOFF_LABEL
    )
    errors: list[str] = []
    warnings: list[str] = []
    season_counts = Counter(
        row.get("season_label", "").strip()
        for row in games
        if row.get("season_label", "").strip()
    )

    if not primary and not required:
        warnings.append(
            "research package predates the explicit completed-season coverage "
            "declaration; accepted for legacy compatibility only"
        )
        return {
            "errors": errors,
            "warnings": warnings,
            "primary_source_historical_cutoff": "",
            "required_completed_season_cutoff": "",
            "required_season_rows": 0,
            "latest_package_season": max(
                (season for season in season_counts if _valid_season(season)),
                key=lambda value: int(value[:4]),
                default="",
            ),
            "legacy_coverage_declaration_missing": True,
        }

    if not primary or not required:
        errors.append(
            "source-notes.md coverage declaration must contain both "
            f"{PRIMARY_SOURCE_CUTOFF_LABEL!r} and "
            f"{REQUIRED_COMPLETED_CUTOFF_LABEL!r}"
        )

    for label, value in (
        (PRIMARY_SOURCE_CUTOFF_LABEL, primary),
        (REQUIRED_COMPLETED_CUTOFF_LABEL, required),
    ):
        if value and not _valid_season(value):
            errors.append(
                f"source-notes.md {label} must use YYYY-YYYY with consecutive "
                f"years; found {value!r}"
            )

    if _valid_season(primary) and _valid_season(required):
        if int(required[:4]) < int(primary[:4]):
            errors.append(
                "required completed-season cutoff cannot precede the primary-source "
                f"historical results cutoff: {required} < {primary}"
            )

    required_rows = season_counts.get(required, 0) if _valid_season(required) else 0
    if _valid_season(required) and required_rows == 0:
        errors.append(
            f"research package declares required completed-season cutoff {required} "
            "but contains zero competitive target-school rows for that season"
        )

    latest = max(
        (season for season in season_counts if _valid_season(season)),
        key=lambda value: int(value[:4]),
        default="",
    )
    return {
        "errors": errors,
        "warnings": warnings,
        "primary_source_historical_cutoff": primary,
        "required_completed_season_cutoff": required,
        "required_season_rows": required_rows,
        "latest_package_season": latest,
        "legacy_coverage_declaration_missing": False,
    }


def _package_root(
    package: Path,
    *,
    expected_sha256: str = "",
) -> tuple[tempfile.TemporaryDirectory[str] | None, Path]:
    expected = sorted(REQUIRED_PACKAGE_FILES)
    if package.is_dir():
        names = sorted(p.name for p in package.iterdir() if p.is_file())
        extras = sorted(p.name for p in package.iterdir() if not p.is_file())
        if names != expected or extras:
            raise WorkflowError(
                "research package directory must contain exactly the six required "
                f"flat files; files={names}, extra_entries={extras}"
            )
        return None, package

    if not package.is_file():
        raise WorkflowError(f"research package not found: {package}")
    if package.suffix.lower() != ".zip":
        raise WorkflowError("research package must be a directory or .zip file")

    actual = sha256_file(package)
    if expected_sha256 and actual.lower() != expected_sha256.lower():
        raise WorkflowError(
            f"research ZIP SHA-256 mismatch: expected {expected_sha256}, found {actual}"
        )

    temporary = tempfile.TemporaryDirectory(prefix="research-portfolio-")
    root = Path(temporary.name)
    with zipfile.ZipFile(package) as archive:
        names = archive.namelist()
        if sorted(names) != expected or any("/" in name or "\\" in name for name in names):
            temporary.cleanup()
            raise WorkflowError(
                "research ZIP must contain exactly the six required flat members; "
                f"found {names}"
            )
        archive.extractall(root)
    return temporary, root


def frozen_home_exception_keys(
    package: Path,
    *,
    school_key: str,
    games: list[dict[str, str]],
    registry_path: Path | None = None,
) -> set[tuple[str, str, str]]:
    """Load explicitly reviewed, frozen-package-specific HOME chronology exceptions.

    The authority is a protected-main register bound to an exact Research ZIP
    SHA-256, school, source game ID, game date, and venue. The frozen six-file
    archive is never rewritten. Ordinary or modified Research packages never
    acquire exemptions from shared venue names or unstructured notes.
    """
    if not package.is_file():
        return set()
    if registry_path is None:
        registry_path = (
            Path(__file__).resolve().parents[1]
            / "data/reference/frozen-home-venue-exceptions.csv"
        )
    if not registry_path.is_file():
        return set()

    package_sha = sha256_file(package).lower()
    by_id = {
        row.get("source_game_id", "").strip(): row
        for row in games
        if row.get("source_game_id", "").strip()
    }
    approved: set[tuple[str, str, str]] = set()
    with registry_path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        required = {
            "school_key",
            "research_zip_sha256",
            "source_game_id",
            "game_date",
            "curated_venue_name",
            "authority_basis",
        }
        if not required.issubset(set(reader.fieldnames or [])):
            raise WorkflowError(
                "frozen HOME exception register has missing required columns"
            )
        for entry in reader:
            if (
                entry.get("school_key", "").strip() != school_key
                or entry.get("research_zip_sha256", "").strip().lower()
                != package_sha
            ):
                continue
            source_game_id = entry.get("source_game_id", "").strip()
            game_date = entry.get("game_date", "").strip()
            venue_name = entry.get("curated_venue_name", "").strip()
            basis = entry.get("authority_basis", "").strip()
            key = (source_game_id, game_date, venue_name)
            game = by_id.get(source_game_id)
            if (
                not all(key)
                or not basis
                or key in approved
                or game is None
                or game.get("source_program_key", "").strip() != school_key
                or game.get("game_date", "").strip() != game_date
                or game.get("curated_venue_name", "").strip() != venue_name
                or game.get("curated_site_type", "").strip() != "SOURCE_PROGRAM_HOME"
                or game.get("normalization_status", "").strip()
                != "RESEARCH_ACCEPTED"
            ):
                raise WorkflowError(
                    "invalid frozen HOME exception for "
                    f"{school_key} / {source_game_id or '[blank]'}: "
                    "registered tuple must exactly match accepted Research evidence"
                )
            approved.add(key)
    return approved



_RAW_TEXT_SCORE_RE = re.compile(
    r"(?<![0-9-])(?P<a>[0-9]{1,3})\s*[-–—]\s*(?P<b>[0-9]{1,3})(?![0-9-])"
)


def _raw_text_score_match_is_series_record(
    raw_text: str,
    match: re.Match[str],
) -> bool:
    """Return True for a score-like pair that is explicitly series metadata."""
    tail = raw_text[match.end():match.end() + 40]
    return bool(re.match(r"\s*;\s*first\s+met\b", tail, re.IGNORECASE))


def _raw_text_score_tokens(raw_text: str) -> list[tuple[int, int]]:
    """Return explicit game-score-like pairs without dates or series records."""
    return [
        (int(match.group("a")), int(match.group("b")))
        for match in _RAW_TEXT_SCORE_RE.finditer(raw_text)
        if not _raw_text_score_match_is_series_record(raw_text, match)
    ]

def _score_pair_agrees_with_result(
    team_score: int,
    opponent_score: int,
    played_result: str,
) -> bool:
    result = (played_result or "").strip().upper()
    if result == "W":
        return team_score > opponent_score
    if result == "L":
        return team_score < opponent_score
    if result == "T":
        return team_score == opponent_score
    return False


_RAW_TEXT_RESULT_SCORE_RE = re.compile(
    r"\b(?P<result>[WLT])\b[^0-9\n]{0,16}"
    r"(?P<a>[0-9]{1,3})\s*[-–—]\s*(?P<b>[0-9]{1,3})(?![0-9-])",
    re.IGNORECASE,
)


def _raw_text_documents_unassignable_score(
    raw_text: str,
    played_result: str,
) -> bool:
    """Return True only for one explicit score pair that conflicts with the
    source's own explicit W/L/T result, so team/opponent orientation is unsafe.
    """
    result = (played_result or "").strip().upper()
    if result not in {"W", "L", "T"}:
        return False

    pairs = _raw_text_score_tokens(raw_text)
    if len(pairs) != 1:
        return False
    pair = pairs[0]
    if _score_pair_agrees_with_result(pair[0], pair[1], result):
        return False

    for match in _RAW_TEXT_RESULT_SCORE_RE.finditer(raw_text):
        tagged_result = match.group("result").upper()
        tagged_pair = (
            int(match.group("a")),
            int(match.group("b")),
        )
        if tagged_result == result and tagged_pair == pair:
            return True
    return False



# Owner-authorized exact pre-Freeze compatibility, Gonzaga checkpoint 0112.
# The deterministic Stage 4 package's SHA binds ALL six members, including the
# accepted score alternatives, source notes, venue chronology and 568 games.
# Only these exact reviewed packages are eligible, never arbitrary changes.
_GONZAGA_REVIEWED_PACKAGE_SHA256 = "b381f695be214779e9617ca5c561c13e2d9593f79feeb5edec6f6b5ef18d7658"
# Stage 6 checkpoint 0120: exactly three supported blank-to-date additions,
# append-only citations, and mechanical parent-hash note update. No other
# historical fields or exception evidence changed. Original authority remains.
_GONZAGA_REVIEWED_DATE_SUCCESSOR_SHA256 = "808e7a987c0362ed91a390c527d530a86ac704b5caa14dacce013bad64c5ac73"
_GONZAGA_REVIEWED_PARTIAL_SCORES = {
    "GONZAGA-EXP-SF4752-013": ("W", "65", ""),
    "GONZAGA-EXP-SF4752-032": ("W", "90", ""),
    "GONZAGA-EXP-SF4147-011": ("W", "", "47"),
    "GONZAGA-EXP-NW5558-004": ("L", "", "80"),
    "GONZAGA-EXP-PLU-195657-001": ("L", "68", ""),
    "GONZAGA-EXP-OWNER-194243-002": ("W", "", "48"),
    "GONZAGA-EXP-OWNER-193738-001": ("W", "", "38"),
    "GONZAGA-EXP-OWNER-193738-002": ("L", "", "53"),
    "GONZAGA-EXP-OWNER-193738-003": ("L", "27", ""),
}
_GONZAGA_REVIEWED_HOME = ("GONZAGA-EXP-MSU-020", "1956-01-13", "Administration Building Gymnasium")


# Exact Texas State Stage 3B checkpoint 0040 and carried Stage 1 partial evidence.
# Original parent SHA-256 a7f3047b3c739b767d561dbe1e9d3f55bda286620c874486ed67900e68e306a7.
# Evidence member SHA-256 426b84dc73ff89baff9d3be8994e0d2d512ab085bd4243b3fdbc4df9c0e60c53.
# The deterministic six-file package binds both, all 1462 games and all other evidence.
_TEXAS_STATE_REVIEWED_PACKAGE_SHA256 = "00373b8289d31c97c22bf8674fb53d44ee2c66f9196f308d50ecb3f1783f3e9d"
# Stage 6 checkpoint 0055: 103 exact blank-date recoveries; original partial rows
# unchanged. Evidence sidecar SHA-256 9fdbb6eab52626f7678776922c930dc4e28ab6a5806c0f181d865931308b0eac.
_TEXAS_STATE_REVIEWED_DATE_SUCCESSOR_SHA256 = "663ed3f63654e4f10976b6319e2a5c6d13830e3e2c8430aaada786318811d9d7"
_TEXAS_STATE_REVIEWED_PARTIAL_SCORES = {
    "TXST-EXP-S1-001461": ("L", "14", ""),
    "TXST-EXP-S1-001462": ("L", "6", ""),
}


def reviewed_stage4_acceptance_exceptions(package: Path, *, school_key: str,
                                          games: list[dict[str, str]]) -> tuple[set[str], set[tuple[str, str, str]]]:
    """Exact accepted evidence only; nonmatching packages retain ordinary gates.

    The accepted pre-Freeze package is authenticated by the same immutable ZIP
    hash principle as the frozen HOME exception register. No dates, scores, or
    principal tenures are inferred or edited. Require the complete known partial
    population and exact HOME exception, not independent per-row exemptions.
    """
    if (school_key == "texas-state" and package.is_file()
            and sha256_file(package) in (_TEXAS_STATE_REVIEWED_PACKAGE_SHA256,
                                         _TEXAS_STATE_REVIEWED_DATE_SUCCESSOR_SHA256)):
        by_id = {row.get("source_game_id", ""): row for row in games}
        if (len(games) != 1462 or len(by_id) != 1462 or "" in by_id
                or any(row.get("source_program_key") != school_key for row in games)):
            raise WorkflowError("reviewed Texas State Stage 4 population mismatch")
        partial = {gid: (row.get("played_result", ""), row.get("team_score", ""), row.get("opponent_score", ""))
                   for gid, row in by_id.items()
                   if bool(row.get("team_score", "").strip()) != bool(row.get("opponent_score", "").strip())}
        if (partial != _TEXAS_STATE_REVIEWED_PARTIAL_SCORES
                or any(by_id[gid].get("normalization_status") != "RESEARCH_ACCEPTED"
                       or not by_id[gid].get("source_page", "").strip()
                       or not by_id[gid].get("notes", "").startswith("Accepted original source_score=")
                       or not by_id[gid].get("raw_text", "").strip() for gid in partial)):
            raise WorkflowError("reviewed Texas State partial score authority mismatch")
        return set(partial), set()
    if (school_key != "gonzaga" or not package.is_file()
            or sha256_file(package) not in (_GONZAGA_REVIEWED_PACKAGE_SHA256,
                                            _GONZAGA_REVIEWED_DATE_SUCCESSOR_SHA256)):
        return set(), set()
    by_id = {row.get("source_game_id", ""): row for row in games}
    if (len(games) != 568 or len(by_id) != 568 or "" in by_id
            or any(row.get("source_program_key") != school_key for row in games)):
        raise WorkflowError("reviewed Gonzaga Stage 4 population mismatch")
    partial = {gid: (row.get("played_result", ""), row.get("team_score", ""), row.get("opponent_score", ""))
               for gid, row in by_id.items()
               if bool(row.get("team_score", "").strip()) != bool(row.get("opponent_score", "").strip())}
    if (partial != _GONZAGA_REVIEWED_PARTIAL_SCORES
            or any(by_id[gid].get("normalization_status") != "RESEARCH_ACCEPTED"
                   or not by_id[gid].get("source_page", "").strip()
                   or not by_id[gid].get("notes", "").strip() for gid in partial)):
        raise WorkflowError("reviewed Gonzaga partial score authority mismatch")
    gid, date, venue = _GONZAGA_REVIEWED_HOME
    row = by_id.get(gid, {})
    if tuple(row.get(key, "") for key in (
            "game_date", "curated_venue_name", "curated_site_type", "normalized_opponent_key",
            "team_score", "opponent_score", "played_result", "normalization_status")) != (
            date, venue, "SOURCE_PROGRAM_HOME", "montana-state", "70", "66", "W", "RESEARCH_ACCEPTED"):
        raise WorkflowError("reviewed Gonzaga HOME exception authority mismatch")
    return set(partial), {_GONZAGA_REVIEWED_HOME}



# Boise State checkpoint 0083, independently authenticated in checkpoint 0087.
# The exact deterministic six-file package binds the original parent SHA,
# accepted literal evidence, all 254 games and both distinct February games.
_BOISE_REVIEWED_PARENT_SHA256 = "78b7bd60c3f7f9632f4bd24751745ca09150a88dfe28f34845257bdb73ab75d0"
_BOISE_REVIEWED_PACKAGE_SHA256 = "15a59fccfa22ed84af2797ed0cede718b6318800b9de6011afe4336105664bf5"
_BOISE_REVIEWED_LOCATOR_SUCCESSOR_SHA256 = "5de1b107352fff956176030f333d299dd5e707391c1ad8194c9c109592512e92"
_BOISE_REVIEWED_SCORE_ROWS = {
    "BOISE-EXP-S1-ORE-1939-002": (
        "1940-02-19", "college-of-idaho", "W", "", "",
        "Boise made it two in a row over College of Idaho last night; last night score 47-37"),
    "BOISE-EXP-S1-ORE-1939-003": (
        "1940-02-20", "college-of-idaho", "W", "47", "37",
        "Boise defeated College of Idaho 47-37 last night, second straight win"),
    "BOISE-EXP-S1-ORE-1949-004": (
        "1950-01-17", "eastern-oregon", "W", "", "34",
        "Two Eastern Oregon defeats at Boise this week; Tuesday Mountaineers scored only 34 points"),
}


def reviewed_boise_score_exceptions(package: Path, *, school_key: str,
                                    games: list[dict[str, str]], notes: str) -> tuple[set[str], set[str]]:
    """Admit only the hash-bound partial and separately attributed score token."""
    if (school_key != "boise-state" or not package.is_file()
            or sha256_file(package) not in (_BOISE_REVIEWED_PACKAGE_SHA256,
                                            _BOISE_REVIEWED_LOCATOR_SUCCESSOR_SHA256)):
        return set(), set()
    parent_line = "- Stage 3B checkpoint SHA-256: " + _BOISE_REVIEWED_PARENT_SHA256
    if notes.splitlines().count(parent_line) != 1:
        raise WorkflowError("reviewed Boise State parent identity mismatch")
    by_id = {row.get("source_game_id", ""): row for row in games}
    if (len(games) != 254 or len(by_id) != 254 or "" in by_id
            or any(row.get("source_program_key") != school_key for row in games)):
        raise WorkflowError("reviewed Boise State Stage 4 population mismatch")
    partial = {gid for gid, row in by_id.items()
               if bool(row.get("team_score", "").strip()) != bool(row.get("opponent_score", "").strip())}
    if partial != {"BOISE-EXP-S1-ORE-1949-004"}:
        raise WorkflowError("reviewed Boise State partial score population mismatch")
    fields = ("game_date", "normalized_opponent_key", "played_result",
              "team_score", "opponent_score", "raw_text")
    for gid, expected in _BOISE_REVIEWED_SCORE_ROWS.items():
        row = by_id.get(gid, {})
        if (tuple(row.get(field, "") for field in fields) != expected
                or row.get("normalization_status") != "RESEARCH_ACCEPTED"):
            raise WorkflowError("reviewed Boise State score authority mismatch: " + gid)
    # Feb 19's literal reports Feb 20's score, not a score for Feb 19.
    # The independent exact-parent reconciliation and ordinary score checks remain.
    return partial, {"BOISE-EXP-S1-ORE-1939-002"}


def research_portfolio_report(
    package: Path,
    *,
    school_key: str,
    expected_sha256: str = "",
    allow_venue_summary_reconciliation: bool = False,
    require_home_chronology_accounting: bool = False,
    chronology_research_base_sha: str | None = None,
) -> dict[str, Any]:
    """Return the permanent pre-RESEARCH_FROZEN acceptance report."""

    temporary, root = _package_root(package, expected_sha256=expected_sha256)
    try:
        game_fields, games = _read_csv(root / "source-games.csv")
        _, opponents = _read_csv(root / "opponents.csv")
        _, venues = _read_csv(root / "venues.csv")
        _, conferences = _read_csv(root / "conferences.csv")

        errors: list[str] = []
        warnings: list[str] = []
        required_game_fields = {
            "source_game_id",
            "source_program_key",
            "season_label",
            "game_date",
            "normalized_opponent_key",
            "team_score",
            "opponent_score",
            "played_result",
            "overtime_periods",
            "curated_site_type",
            "curated_venue_name",
            "city",
            "state",
            "curated_game_type",
            "curated_postseason_round",
            "raw_text",
        }
        for field in sorted(required_game_fields - set(game_fields)):
            errors.append(f"source-games.csv missing column: {field}")

        site_completeness = source_site_completeness_report(game_fields, games)
        errors.extend(site_completeness["errors"])
        warnings.extend(site_completeness["warnings"])

        source_notes = (root / "source-notes.md").read_text(encoding="utf-8")
        try:
            principal_accounting = accounting_report(
                read_accounting_block(source_notes), venues, school_key=school_key,
                research_base_sha=chronology_research_base_sha,
                required=require_home_chronology_accounting,
            )
        except ValueError as exc:
            principal_accounting = {"status": "BLOCKED", "errors": [str(exc)],
                                    "historical_source_exhaustion_verified": False}
        errors.extend(principal_accounting["errors"])
        from home_arena_presentation import read_card_authority
        try:
            read_card_authority(source_notes, school_key, notes=(root / "notes.md").read_text(encoding="utf-8"))
        except (ValueError, KeyError, TypeError, AttributeError) as exc:
            errors.append(f"approved arena presentation authority: {exc}")
        coverage = _research_coverage_report(source_notes, games)
        errors.extend(coverage["errors"])
        warnings.extend(coverage["warnings"])

        accepted_partial_scores, reviewed_home_exceptions = reviewed_stage4_acceptance_exceptions(
            package, school_key=school_key, games=games,
        )
        boise_partial_scores, accepted_separately_attributed_scores = reviewed_boise_score_exceptions(
            package, school_key=school_key, games=games,
            notes=(root / "notes.md").read_text(encoding="utf-8"),
        )
        accepted_partial_scores |= boise_partial_scores
        accepted_home_exceptions = frozen_home_exception_keys(
            package,
            school_key=school_key,
            games=games,
        )
        home_chronology = source_home_chronology_report(
            games,
            venues,
            school_key=school_key,
            accepted_game_exceptions=accepted_home_exceptions | reviewed_home_exceptions,
        )
        errors.extend(home_chronology["errors"])
        warnings.extend(home_chronology["warnings"])

        venue_summary = venue_summary_consistency_report(games, venues)
        if venue_summary["errors"]:
            if allow_venue_summary_reconciliation:
                warnings.extend(
                    "integration-reconcilable frozen " + error
                    for error in venue_summary["errors"]
                )
            else:
                errors.extend(venue_summary["errors"])
        warnings.extend(venue_summary["warnings"])

        opponent_keys = {
            row.get("canonical_opponent_key", "").strip()
            for row in opponents
            if row.get("canonical_opponent_key", "").strip()
        }

        # A foreign city-only venue must match an explicitly country-qualified
        # game at the same physical venue; an arbitrary venue note is insufficient.
        foreign_venue_city = {
            (
                _normalize_name(game.get("curated_venue_name", "")),
                game.get("city", "").strip(),
            )
            for game in games
            if has_supported_foreign_locality(game)
        }
        venue_names: set[str] = set()
        for row in venues:
            owner = row.get("source_program_key", "").strip()
            if owner not in {"", school_key}:
                errors.append(
                    "venues.csv contains row for another source program: " + owner
                )
            city = row.get("city", "").strip()
            state = row.get("state", "").strip()
            venue_labels = [row.get("canonical_name", "")]
            venue_labels.extend(row.get("aliases", "").split(";"))
            supported_foreign_venue = bool(city and not state) and any(
                (_normalize_name(name), city) in foreign_venue_city
                for name in venue_labels if name.strip()
            )
            if bool(city) != bool(state) and not supported_foreign_venue:
                errors.append(
                    f"venue {row.get('venue_key', '[blank]')}: city/state must be both populated or both blank"
                )
            canonical = row.get("canonical_name", "").strip()
            if canonical:
                venue_names.add(_normalize_name(canonical))
            for alias in row.get("aliases", "").split(";"):
                alias = alias.strip()
                if alias:
                    venue_names.add(_normalize_name(alias))

        source_ids = [row.get("source_game_id", "").strip() for row in games]
        duplicates = sorted(
            value
            for value, count in Counter(source_ids).items()
            if value and count > 1
        )
        if any(not value for value in source_ids):
            errors.append("source-games.csv contains blank source_game_id")
        if duplicates:
            errors.append(
                "duplicate source_game_id values: " + ", ".join(duplicates[:10])
            )

        site_counts: Counter[str] = Counter()
        type_counts: Counter[str] = Counter()
        unknown_dates = 0
        unknown_scores = 0
        unresolved_opponents = 0
        ncaa_rows = 0

        for line_number, row in enumerate(games, start=2):
            label = row.get("source_game_id", "").strip() or f"line {line_number}"
            if row.get("source_program_key", "").strip() != school_key:
                errors.append(f"{label}: wrong source_program_key")

            errors.extend(administrative_status_errors(row, label))

            season = row.get("season_label", "").strip()
            if not _valid_season(season):
                errors.append(f"{label}: invalid season_label {season!r}")
            game_date = row.get("game_date", "").strip()
            if not game_date:
                unknown_dates += 1
            else:
                try:
                    dt.date.fromisoformat(game_date)
                except ValueError:
                    errors.append(f"{label}: invalid ISO game_date {game_date!r}")

            team_score = row.get("team_score", "").strip()
            opp_score = row.get("opponent_score", "").strip()
            if bool(team_score) != bool(opp_score):
                if label not in accepted_partial_scores:
                    errors.append(f"{label}: only one score is populated")
            if not team_score and not opp_score:
                unknown_scores += 1
                raw_text = row.get("raw_text", "")
                raw_score_tokens = _raw_text_score_tokens(raw_text)
                played_result = row.get("played_result", "").strip().upper()
                if (
                    raw_score_tokens
                    and label not in accepted_separately_attributed_scores
                    and not _raw_text_documents_unassignable_score(
                        raw_text,
                        played_result,
                    )
                ):
                    rendered = ", ".join(
                        f"{team}-{opponent}" for team, opponent in raw_score_tokens[:3]
                    )
                    errors.append(
                        f"{label}: structured scores are blank but raw_text contains "
                        f"explicit score-like evidence ({rendered}); preserve or resolve "
                        "the score fields before RESEARCH_FROZEN"
                    )
            elif team_score and opp_score:
                try:
                    team_score_value = int(team_score)
                    opp_score_value = int(opp_score)
                except ValueError:
                    errors.append(f"{label}: score is not an integer")
                else:
                    played_result = row.get("played_result", "").strip().upper()
                    inconsistent_result = (
                        (played_result == "W" and team_score_value <= opp_score_value)
                        or (played_result == "L" and team_score_value >= opp_score_value)
                        or (played_result == "T" and team_score_value != opp_score_value)
                    )
                    if inconsistent_result:
                        errors.append(
                            f"{label}: structured score {team_score_value}-"
                            f"{opp_score_value} conflicts with played_result "
                            f"{played_result!r}"
                        )

            overtime = row.get("overtime_periods", "").strip()
            if overtime:
                try:
                    overtime_value = int(overtime)
                except ValueError:
                    errors.append(
                        f"{label}: overtime_periods must be blank or a nonnegative integer"
                    )
                else:
                    if overtime_value < 0:
                        errors.append(
                            f"{label}: overtime_periods must be blank or a nonnegative integer"
                        )

            opponent = row.get("normalized_opponent_key", "").strip()
            if not opponent or opponent not in opponent_keys:
                unresolved_opponents += 1
                detail = "blank" if not opponent else repr(opponent)
                errors.append(
                    f"{label}: normalized opponent {detail} is not resolved in opponents.csv"
                )

            site = row.get("curated_site_type", "").strip().upper()
            site_counts[site] += 1
            if site not in ALLOWED_SITES:
                errors.append(f"{label}: invalid curated_site_type {site!r}")

            city = row.get("city", "").strip()
            state = row.get("state", "").strip()
            if bool(city) != bool(state) and not has_supported_foreign_locality(row):
                errors.append(
                    f"{label}: normalized city/state must be both populated or both blank"
                )

            game_type = row.get("curated_game_type", "").strip()
            type_counts[game_type] += 1
            if game_type not in ALLOWED_GAME_TYPES:
                errors.append(f"{label}: invalid curated_game_type {game_type!r}")

            round_name = row.get("curated_postseason_round", "").strip()
            venue = row.get("curated_venue_name", "").strip()
            if venue and _normalize_name(venue) not in venue_names:
                errors.append(f"{label}: curated venue {venue!r} absent from venues.csv")

            if game_type == "NCAA_TOURNAMENT":
                ncaa_rows += 1
                for field, value in (
                    ("curated_venue_name", venue),
                    ("city", city),
                    ("state", state),
                ):
                    if not value:
                        errors.append(
                            f"{label}: NCAA Tournament research freeze requires {field}"
                        )
                if round_name and round_name not in ALLOWED_NCAA_ROUNDS:
                    errors.append(
                        f"{label}: invalid NCAA curated_postseason_round {round_name!r}"
                    )
            elif game_type == "REGULAR_SEASON" and round_name:
                errors.append(
                    f"{label}: regular-season game has postseason round {round_name!r}"
                )
            elif game_type in {"CONFERENCE_TOURNAMENT", "NIT", "POSTSEASON"}:
                if round_name not in {"", "Championship"}:
                    errors.append(
                        f"{label}: {game_type} round must be blank or Championship"
                    )

            exhibition_text = " ".join(
                [
                    row.get("raw_text", ""),
                    row.get("event_or_tournament", ""),
                    row.get("source_opponent_label", ""),
                ]
            ).casefold()
            if "exhib" in exhibition_text:
                errors.append(
                    f"{label}: exhibition-like wording remains in competitive research package"
                )

        return {
            "status": "PASS" if not errors else "FAIL",
            "school_key": school_key,
            "package": str(package),
            "zip_sha256": sha256_file(package) if package.is_file() else "",
            "errors": errors,
            "warnings": warnings,
            "principal_chronology_accounting": principal_accounting,
            "counts": {
                "competitive_games": len(games),
                "opponent_rows": len(opponents),
                "venue_rows": len(venues),
                "conference_rows": len(conferences),
                "unresolved_opponents": unresolved_opponents,
                "unknown_exact_dates": unknown_dates,
                "unknown_played_scores": unknown_scores,
                "reviewed_partial_score_rows": len(accepted_partial_scores),
                "reviewed_separately_attributed_score_rows": len(accepted_separately_attributed_scores),
                "ncaa_rows": ncaa_rows,
                "site_types": dict(sorted(site_counts.items())),
                "game_types": dict(sorted(type_counts.items())),
                "site_completeness": site_completeness["counts"],
                "site_gap_decades": site_completeness["by_decade"],
                "site_gap_seasons": site_completeness["by_season"],
                "coverage": {
                    key: value
                    for key, value in coverage.items()
                    if key not in {"errors", "warnings"}
                },
                "home_chronology": home_chronology["counts"],
                "venue_summary_consistency": {
                    key: value
                    for key, value in venue_summary.items()
                    if key not in {"errors", "warnings", "groups"}
                },
            },
        }
    finally:
        if temporary is not None:
            temporary.cleanup()


def chronology_bound_research_report(
    package: Path,
    *,
    school_key: str,
    expected_sha256: str = "",
    research_base_sha: str | None = None,
    allow_venue_summary_reconciliation: bool = False,
    scope_successor_replay: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Ordinary freeze/intake acceptance with mandatory exact-lineage policy.

    Recompute the actual ZIP digest; a caller-supplied digest alone cannot
    select a legacy exception. Keep the original acceptance checks in force.
    """
    actual_sha = sha256_file(package) if package.is_file() else None
    if expected_sha256 and actual_sha != expected_sha256.lower():
        raise WorkflowError("research ZIP SHA-256 mismatch at chronology intake")
    try:
        applicability = chronology_applicability(
            school_key=school_key, workflow_kind=ORDINARY,
            actual_zip_sha256=actual_sha, research_base_sha=research_base_sha,
        )
    except ValueError as exc:
        raise WorkflowError(str(exc)) from exc
    if scope_successor_replay is not None:
        if actual_sha is None or research_base_sha is None:
            raise WorkflowError("scope successor requires an exact archive and Research base")
        from remote_implementation_scope_supersession import verify_scope_successor_chronology_lineage
        from remote_implementation_io import Stop
        try:
            lineage = verify_scope_successor_chronology_lineage(
                **scope_successor_replay, candidate_zip=package.read_bytes(),
                school_key=school_key, research_base_sha=research_base_sha,
            )
        except (Stop, TypeError) as exc:
            raise WorkflowError(str(exc)) from exc
        if lineage["candidate_zip_sha256"] != actual_sha:
            raise WorkflowError("scope successor chronology candidate hash changed")
        applicability = dict(lineage["original_applicability"])
        applicability["status"] = "AUTHENTICATED_SCOPE_SUCCESSOR"
        applicability["scope_successor_lineage"] = lineage
    report = research_portfolio_report(
        package, school_key=school_key, expected_sha256=actual_sha or "",
        allow_venue_summary_reconciliation=allow_venue_summary_reconciliation,
        require_home_chronology_accounting=applicability["accounting_required"],
        chronology_research_base_sha=applicability["research_base_sha"],
    )
    report["principal_chronology_applicability"] = applicability
    return report


def print_research_report(report: dict[str, Any]) -> None:
    counts = report["counts"]
    print("College Basketball History — research portfolio acceptance")
    print(f"School:               {report['school_key']}")
    print(f"Status:               {report['status']}")
    print(f"Competitive games:    {counts['competitive_games']:,}")
    print(f"Opponent rows:        {counts['opponent_rows']:,}")
    print(f"Venue rows:           {counts['venue_rows']:,}")
    print(f"NCAA rows:            {counts['ncaa_rows']:,}")
    print(f"Unresolved opponents: {counts['unresolved_opponents']:,}")
    print(f"Unknown exact dates:  {counts['unknown_exact_dates']:,}")
    print(f"Unknown scores:       {counts['unknown_played_scores']:,}")
    print("Site types:           " + json.dumps(counts["site_types"], sort_keys=True))
    print("Game types:           " + json.dumps(counts["game_types"], sort_keys=True))
    print(
        "Site completeness:   "
        + json.dumps(counts["site_completeness"], sort_keys=True)
    )
    print(
        "Research coverage:    "
        + json.dumps(counts.get("coverage", {}), sort_keys=True)
    )
    print(
        "HOME chronology:      "
        + json.dumps(counts.get("home_chronology", {}), sort_keys=True)
    )
    if "principal_chronology_applicability" in report:
        print("Chronology applicability: " + report["principal_chronology_applicability"]["status"])
        print("Chronology accounting: " + report["principal_chronology_accounting"]["status"])
    if counts["site_gap_decades"]:
        print(
            "Site gaps by decade: "
            + json.dumps(counts["site_gap_decades"], sort_keys=True)
        )
    if report.get("zip_sha256"):
        print(f"ZIP SHA-256:          {report['zip_sha256']}")
    if report["errors"]:
        print(f"\nFAIL ({len(report['errors'])} errors):")
        for error in report["errors"]:
            print("  - " + error)
    else:
        print("\nPASS: portfolio satisfies the permanent RESEARCH_FROZEN acceptance gate.")


def _decision_map(path: Path) -> dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise WorkflowError("decision map must be a JSON object")
    return data


def fill_review_from_map(review_path: Path, map_path: Path) -> Counter[str]:
    """Fill review.csv from one compact decision map."""

    with review_path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        fieldnames = list(reader.fieldnames or [])
        rows = list(reader)

    decision_map = _decision_map(map_path)
    identities = decision_map.get("identity", {})
    explicit = decision_map.get("decisions", {})
    bases = decision_map.get("basis_by_decision", {})
    defaults = decision_map.get("defaults", {})
    canonical_patches = decision_map.get("canonical_patch_by_decision", {})
    source_patches = decision_map.get("source_patch_by_decision", {})
    venue_relationship_patches = decision_map.get(
        "venue_relationship_patch_by_decision", {}
    )
    notes_by_decision = decision_map.get("notes_by_decision", {})
    site_gap_provenance_supplied = "site_gap_provenance" in decision_map
    site_gap_provenance = decision_map.get("site_gap_provenance", [])
    if not isinstance(site_gap_provenance, list) or any(
        not isinstance(item, dict) for item in site_gap_provenance
    ):
        raise WorkflowError("site_gap_provenance must be a JSON array of objects")
    objects = (
        identities,
        explicit,
        bases,
        defaults,
        canonical_patches,
        source_patches,
        venue_relationship_patches,
        notes_by_decision,
    )
    if not all(isinstance(value, dict) for value in objects):
        raise WorkflowError(
            "identity, decisions, basis_by_decision, defaults, patch maps, "
            "venue_relationship_patch_by_decision, and notes_by_decision "
            "must be JSON objects"
        )

    known_decision_ids = {row.get("decision_id", "") for row in rows}
    for label, mapping in (
        ("canonical_patch_by_decision", canonical_patches),
        ("source_patch_by_decision", source_patches),
        ("venue_relationship_patch_by_decision", venue_relationship_patches),
        ("notes_by_decision", notes_by_decision),
    ):
        unknown = sorted(set(mapping) - known_decision_ids)
        if unknown:
            raise WorkflowError(
                f"{label} contains unknown decision IDs: {unknown[:10]}"
            )

    default_discrepancy = str(defaults.get("discrepancy", "")).strip()
    default_selected_conditional = str(
        defaults.get("selected_conditional", "")
    ).strip()
    default_basis = str(defaults.get("basis", "")).strip()
    identity_basis = str(defaults.get("identity_basis", default_basis)).strip()
    not_applicable_basis = str(
        defaults.get(
            "not_applicable_basis",
            "This conditional discrepancy belongs to an unselected canonical identity candidate, or the source game is proposed/approved as FORCE_NEW.",
        )
    ).strip()

    selected_by_source: dict[str, str | None] = {}
    for row in rows:
        if row.get("category") != "identity":
            continue
        did = row["decision_id"]
        sid = row["source_game_id"]
        action = str(
            explicit.get(did, identities.get(sid, identities.get(did, "")))
        ).strip()
        if action == "FORCE_NEW":
            selected_by_source[sid] = None
        elif action.startswith("MATCH_CANONICAL:"):
            selected_by_source[sid] = action.split(":", 1)[1]
        else:
            raise WorkflowError(
                f"decision map is missing or has invalid identity action for {did}: {action!r}"
            )
        if action not in _allowed_actions(row):
            raise WorkflowError(
                f"{action} is not allowed for {did}; allowed={row['allowed_actions']}"
            )
        basis = str(bases.get(did, identity_basis)).strip()
        if not basis:
            raise WorkflowError(f"missing resolution basis for {did}")
        row["decision"] = action
        row["resolution_basis"] = basis

    selected_match_sources: dict[str, list[str]] = defaultdict(list)
    for source_game_id, selected in selected_by_source.items():
        if selected:
            selected_match_sources[selected].append(source_game_id)
    duplicate_matches = {
        canonical_game_id: sorted(source_game_ids)
        for canonical_game_id, source_game_ids in selected_match_sources.items()
        if len(source_game_ids) > 1
    }
    if duplicate_matches:
        raise WorkflowError(
            "decision map selects the same canonical identity for multiple distinct "
            "target source rows: "
            + json.dumps(duplicate_matches, sort_keys=True)
        )

    for row in rows:
        category = row.get("category", "")
        did = row.get("decision_id", "")
        if category == "identity":
            continue

        action = str(explicit.get(did, "")).strip()
        basis = str(bases.get(did, "")).strip()
        if category == "conditional_discrepancy":
            sid = row.get("source_game_id", "")
            if sid not in selected_by_source:
                raise WorkflowError(
                    f"{did}: conditional discrepancy has no corresponding identity decision"
                )
            match = re.search(r"(CBBG-\d+)", did)
            if not match:
                raise WorkflowError(
                    f"{did}: cannot parse canonical candidate from decision_id"
                )
            candidate = match.group(1)
            selected = selected_by_source[sid]
            if selected is None or candidate != selected:
                action = "NOT_APPLICABLE"
                basis = basis or not_applicable_basis
            elif not action:
                action = default_selected_conditional
                basis = basis or default_basis
        elif category == "discrepancy" and not action:
            action = default_discrepancy
            basis = basis or default_basis
        elif category not in {"discrepancy", "conditional_discrepancy"} and not action:
            raise WorkflowError(
                f"decision map requires explicit action for {did} ({category})"
            )

        if not action:
            raise WorkflowError(f"decision map leaves {did} without an action")
        if action not in _allowed_actions(row):
            raise WorkflowError(
                f"{action} is not allowed for {did}; allowed={row['allowed_actions']}"
            )
        basis = basis or default_basis
        if not basis:
            raise WorkflowError(f"missing resolution basis for {did}")
        row["decision"] = action
        row["resolution_basis"] = basis

    for row in rows:
        if not row.get("decision", "").strip():
            raise WorkflowError(f"blank decision remains for {row['decision_id']}")
        if not row.get("resolution_basis", "").strip():
            raise WorkflowError(
                f"blank resolution_basis remains for {row['decision_id']}"
            )

        did = row["decision_id"]
        category = row.get("category", "").strip()
        if (
            did in canonical_patches
            or did in source_patches
            or did in venue_relationship_patches
        ):
            if category not in PATCH_CAPABLE_DECISION_CATEGORIES:
                raise WorkflowError(
                    f"{did}: historical patches are not valid on {category} decisions"
                )
            if category in {"canonical_site_patch", "correction_site_patch"} and did in source_patches:
                raise WorkflowError(
                    f"{did}: canonical-only site review may not patch target source evidence"
                )
            if category == "accomplishments" and did in source_patches:
                raise WorkflowError(
                    f"{did}: accomplishment review may not carry a source patch"
                )

        if did in canonical_patches:
            patch = canonical_patches[did]
            if not isinstance(patch, dict):
                raise WorkflowError(f"{did}: canonical patch must be a JSON object")
            allowed_patch_fields = (
                ACCOMPLISHMENT_PATCH_FIELDS
                if category == "accomplishments"
                else CANONICAL_PATCH_FIELDS
            )
            unknown_fields = sorted(set(patch) - allowed_patch_fields)
            if unknown_fields:
                label = (
                    "accomplishment"
                    if category == "accomplishments"
                    else "canonical"
                )
                raise WorkflowError(
                    f"{did}: forbidden {label} patch fields: "
                    + ", ".join(unknown_fields)
                )
            row["canonical_patch_json"] = json.dumps(
                patch, ensure_ascii=False, sort_keys=True
            )

        if did in source_patches:
            patch = source_patches[did]
            if not isinstance(patch, dict):
                raise WorkflowError(f"{did}: source patch must be a JSON object")
            unknown_fields = sorted(set(patch) - SOURCE_PATCH_FIELDS)
            if unknown_fields:
                raise WorkflowError(
                    f"{did}: forbidden source patch fields: "
                    + ", ".join(unknown_fields)
                )
            row["source_patch_json"] = json.dumps(
                patch, ensure_ascii=False, sort_keys=True
            )

        if did in venue_relationship_patches:
            patch = venue_relationship_patches[did]
            if not isinstance(patch, dict):
                raise WorkflowError(
                    f"{did}: venue relationship patch must be a JSON object"
                )
            unknown_fields = sorted(
                set(patch) - VENUE_RELATIONSHIP_PATCH_FIELDS
            )
            if unknown_fields:
                raise WorkflowError(
                    f"{did}: forbidden venue relationship patch fields: "
                    + ", ".join(unknown_fields)
                )
            if category not in {"discrepancy", "conditional_discrepancy"}:
                raise WorkflowError(
                    f"{did}: venue relationship patch is valid only on "
                    "discrepancy decisions"
                )
            row["venue_relationship_patch_json"] = json.dumps(
                patch, ensure_ascii=False, sort_keys=True
            )

        if did in notes_by_decision:
            note = notes_by_decision[did]
            if not isinstance(note, str):
                raise WorkflowError(f"{did}: notes_by_decision value must be a string")
            row["notes"] = note

    if site_gap_provenance_supplied:
        publication_rows = [
            row for row in rows if row.get("category", "").strip() == "publication"
        ]
        if len(publication_rows) != 1:
            raise WorkflowError(
                "site_gap_provenance requires exactly one publication decision row"
            )
        if "site_gap_provenance_json" not in fieldnames:
            raise WorkflowError(
                "review schema lacks site_gap_provenance_json; regenerate Stage 2 "
                "with the current runtime"
            )
        publication_rows[0]["site_gap_provenance_json"] = json.dumps(
            site_gap_provenance,
            ensure_ascii=False,
            sort_keys=True,
            separators=(",", ":"),
        )

    _write_review(review_path, fieldnames, rows)
    return Counter(row["decision"] for row in rows)


def validate_decision_map(
    repo: Path,
    school_key: str,
    *,
    plan_path: Path,
    review_path: Path,
    map_path: Path,
) -> dict[str, Any]:
    """Validate one compact recommendation map with the authoritative review parser."""

    onboard_school.ensure_package_checkpoint(repo)
    assert_no_unapproved_semantic_drift(repo, school_key)
    with tempfile.TemporaryDirectory(prefix=f"validate-map-{school_key}-") as temporary:
        proposal_review = Path(temporary) / "review.csv"
        proposal_review.write_bytes(review_path.read_bytes())
        counts = fill_review_from_map(proposal_review, map_path)
        _, approved_hash = approve_plan(
            repo,
            plan_path,
            proposal_review,
            TECHNICAL_PREVIEW_APPROVED_BY,
            approved_at=TECHNICAL_PREVIEW_APPROVED_AT,
        )
    return {
        "action_counts": dict(sorted(counts.items())),
        "decision_count": sum(counts.values()),
        "approved_plan_hash_preview": approved_hash,
    }


def rehearse_decision_map(
    repo: Path,
    school_key: str,
    *,
    plan_path: Path,
    review_path: Path,
    map_path: Path,
) -> dict[str, Any]:
    """Rehearse one recommendation map without mutating the real owner review."""

    with tempfile.TemporaryDirectory(prefix=f"proposal-review-{school_key}-") as temporary:
        proposal_review = Path(temporary) / "review.csv"
        proposal_review.write_bytes(review_path.read_bytes())
        counts = fill_review_from_map(proposal_review, map_path)
        result = rehearse_review(
            repo,
            school_key,
            plan_path=plan_path,
            review_path=proposal_review,
        )
    result["action_counts"] = dict(sorted(counts.items()))
    return result


def carry_forward_review(
    old_path: Path,
    new_path: Path,
    *,
    plan_path: Path | None = None,
) -> Counter[str]:
    """Carry owner decisions forward only across a substantively identical review.

    Conditional discrepancy rows have one additional rule: ``approve_plan`` seals
    a row ``NOT_APPLICABLE`` automatically when the owner-selected identity points
    at a different canonical candidate.  A historically valid review.csv may
    therefore leave those rejected conditional rows PENDING.  Carry-forward must
    reproduce the same deterministic applicability rule rather than demanding an
    owner decision that approval never required.
    """

    with old_path.open(encoding="utf-8-sig", newline="") as handle:
        old_rows = list(csv.DictReader(handle))
    with new_path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        fieldnames = list(reader.fieldnames or [])
        new_rows = list(reader)

    if any(not row.get("decision_id", "").strip() for row in old_rows + new_rows):
        raise WorkflowError("review contains blank decision_id values")
    old = {row["decision_id"]: row for row in old_rows}
    new = {row["decision_id"]: row for row in new_rows}
    if len(old) != len(old_rows) or len(new) != len(new_rows):
        raise WorkflowError("review contains duplicate decision_id values")
    if set(old) != set(new):
        missing = sorted(set(old) - set(new))
        added = sorted(set(new) - set(old))
        raise WorkflowError(
            "Gate 1 decision universe changed; "
            + (f"missing={missing[:10]} " if missing else "")
            + (f"added={added[:10]}" if added else "")
        )

    plan_by_id: dict[str, dict[str, Any]] = {}
    if plan_path is not None:
        if not plan_path.is_file():
            raise WorkflowError(f"carry-forward plan not found: {plan_path}")
        plan = json.loads(plan_path.read_text(encoding="utf-8"))
        plan_items = list(plan.get("decisions", []))
        plan_by_id = {
            item.get("decision_id", ""): item
            for item in plan_items
            if item.get("decision_id", "")
        }
        if len(plan_by_id) != len(plan_items):
            raise WorkflowError(
                "carry-forward plan contains blank or duplicate decision_id values"
            )
        if set(plan_by_id) != set(new):
            raise WorkflowError(
                "carry-forward plan decision universe differs from regenerated review"
            )

    for did in sorted(old):
        for field in SUBSTANTIVE_REVIEW_FIELDS:
            if old[did].get(field, "") != new[did].get(field, ""):
                raise WorkflowError(
                    f"Gate 1 substantive input changed for {did}: {field}"
                )

    # Identity choices control which conditional discrepancy rows were genuinely
    # owner-applicable. These decisions must themselves have been fully approved.
    identity_choices: dict[str, str] = {}
    for did in sorted(old):
        row = old[did]
        if row.get("category", "").strip() != "identity":
            continue
        decision = row.get("decision", "").strip()
        basis = row.get("resolution_basis", "").strip()
        if not decision or decision == "PENDING" or not basis:
            raise WorkflowError(f"prior review is not fully approved at {did}")
        if decision not in _allowed_actions(new[did]):
            raise WorkflowError(
                f"prior decision no longer allowed for {did}: {decision}"
            )
        source_game_id = row.get("source_game_id", "").strip()
        if not source_game_id:
            raise WorkflowError(f"identity row {did} has no source_game_id")
        identity_choices[source_game_id] = decision

    for did in sorted(old):
        old_row = old[did]
        new_row = new[did]
        category = old_row.get("category", "").strip()

        if category == "conditional_discrepancy" and plan_by_id:
            plan_item = plan_by_id[did]
            applies_if = plan_item.get("applies_if_identity_decision", "")
            if not applies_if:
                raise WorkflowError(
                    f"conditional discrepancy {did} has no applicability identity in plan"
                )

            source_game_id = old_row.get("source_game_id", "").strip()
            selected_identity = identity_choices.get(source_game_id)
            applies = selected_identity == applies_if

            if not applies:
                if "NOT_APPLICABLE" not in _allowed_actions(new_row):
                    raise WorkflowError(
                        f"NOT_APPLICABLE is no longer allowed for {did}"
                    )
                new_row["decision"] = "NOT_APPLICABLE"
                new_row["resolution_basis"] = (
                    "Not applicable because the sealed identity decision was "
                    f"{selected_identity or '[missing]'}"
                )
                continue

        decision = old_row.get("decision", "").strip()
        basis = old_row.get("resolution_basis", "").strip()
        if not decision or decision == "PENDING" or not basis:
            raise WorkflowError(f"prior review is not fully approved at {did}")

        if (
            category == "conditional_discrepancy"
            and plan_by_id
            and decision == "NOT_APPLICABLE"
        ):
            raise WorkflowError(
                f"{did}: selected identity makes this discrepancy applicable"
            )

        if decision not in _allowed_actions(new_row):
            raise WorkflowError(
                f"prior decision no longer allowed for {did}: {decision}"
            )
        new_row["decision"] = decision
        new_row["resolution_basis"] = basis
        for field in OWNER_REVIEW_PAYLOAD_FIELDS:
            new_row[field] = old_row.get(field, "")

    _write_review(new_path, fieldnames, new_rows)
    return Counter(row["decision"] for row in new_rows)


def rehearse_review(
    repo: Path,
    school_key: str,
    *,
    plan_path: Path,
    review_path: Path,
) -> dict[str, Any]:
    """Run the exact disposable apply transaction before cryptographic sealing."""

    onboard_school.ensure_package_checkpoint(repo)
    assert_no_unapproved_semantic_drift(repo, school_key)
    approved, approved_hash = approve_plan(
        repo,
        plan_path,
        review_path,
        TECHNICAL_PREVIEW_APPROVED_BY,
        approved_at=TECHNICAL_PREVIEW_APPROVED_AT,
    )
    before = onboard_school.tree_hashes(repo)
    with tempfile.TemporaryDirectory(prefix=f"preseal-{school_key}-") as temporary:
        rehearsal = Path(temporary) / "repository"
        print(f"Rehearsing filled review in {rehearsal}")
        onboard_school.copy_repository(repo, rehearsal, school_key=school_key)
        execution = onboard_school.execute_approved_in_place(rehearsal, approved)
        after = onboard_school.tree_hashes(rehearsal)
        changed = onboard_school.changed_paths(before, after)
        forbidden = [
            path
            for path in changed
            if not onboard_school.allowed_apply_path(
                path,
                school_key,
                approved_hash,
                allow_school_venues=any(
                    bool(item.get("venue_relationship_patch"))
                    for item in approved.get("decisions", [])
                ),
            )
        ]
        if forbidden:
            raise WorkflowError(
                "pre-seal rehearsal attempted files outside the apply allow-list:\n  "
                + "\n  ".join(forbidden)
            )
        try:
            gates = onboard_school.run_gates(
                rehearsal,
                school_key,
                changed,
                include_tests=True,
                approved_plan=approved,
                **onboard_school.correction_gate_kwargs_from_approved(
                    approved, execution
                ),
            )
        finally:
            source_diagnostic = (
                rehearsal
                / ".onboarding"
                / school_key
                / "implementation-site-gate.json"
            )
            if source_diagnostic.is_file():
                target_diagnostic = (
                    repo
                    / ".onboarding"
                    / school_key
                    / "last-rehearsal-site-gate.json"
                )
                target_diagnostic.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(source_diagnostic, target_diagnostic)
    return {
        "approved_plan_hash_preview": approved_hash,
        "changed_paths": changed,
        "execution": execution,
        "gates": gates,
    }


class _ReconciliationDiagnosticComplete(Exception):
    """Internal stop after generic reconciliation succeeds in a disposable copy."""

    def __init__(self, counts: dict[str, int]):
        super().__init__("reconciliation diagnostic complete")
        self.counts = counts


def diagnose_reconciliation(
    repo: Path,
    school_key: str,
    *,
    plan_path: Path,
    review_path: Path,
    map_path: Path,
    canonical_game_id: str,
) -> dict[str, Any]:
    """Trace one canonical game through the real disposable reconciliation path.

    This command intentionally stops immediately after generic reconciliation.  It
    never mutates the caller's tracked repository and never substitutes diagnostic
    logic for the permanent reconciliation implementation.
    """

    canonical_game_id = canonical_game_id.strip()
    if not canonical_game_id:
        raise WorkflowError("--canonical-game-id must be nonblank")

    onboard_school.ensure_package_checkpoint(repo)
    assert_no_unapproved_semantic_drift(repo, school_key)
    if not plan_path.is_file():
        raise WorkflowError(f"reconciliation diagnostic plan not found: {plan_path}")
    if not review_path.is_file():
        raise WorkflowError(f"reconciliation diagnostic review not found: {review_path}")
    if not map_path.is_file():
        raise WorkflowError(f"reconciliation diagnostic map not found: {map_path}")

    output_dir = repo / ".onboarding" / school_key
    output_dir.mkdir(parents=True, exist_ok=True)
    trace_path = output_dir / "last-rehearsal-reconciliation-trace.json"

    with tempfile.TemporaryDirectory(prefix=f"diagnose-review-{school_key}-") as temporary:
        proposal_review = Path(temporary) / "review.csv"
        proposal_review.write_bytes(review_path.read_bytes())
        action_counts = fill_review_from_map(proposal_review, map_path)
        approved, approved_hash = approve_plan(
            repo,
            plan_path,
            proposal_review,
            TECHNICAL_PREVIEW_APPROVED_BY,
            approved_at=TECHNICAL_PREVIEW_APPROVED_AT,
        )

        integration_freeze = output_dir / "integration-freeze.json"
        authority: dict[str, Any] = {
            "head_sha": onboard_school.git(repo, "rev-parse", "HEAD").strip(),
            "plan_sha256": sha256_file(plan_path),
            "review_sha256": sha256_file(review_path),
            "recommendation_map_sha256": sha256_file(map_path),
            "approved_plan_hash_preview": approved_hash,
            "decision_count": sum(action_counts.values()),
            "action_counts": dict(sorted(action_counts.items())),
        }
        if integration_freeze.is_file():
            authority["integration_freeze_sha256"] = sha256_file(integration_freeze)
            try:
                freeze = json.loads(integration_freeze.read_text(encoding="utf-8"))
                semantic = freeze.get("source_game_semantic_guard", {})
                if isinstance(semantic, dict) and semantic.get("snapshot_sha256"):
                    authority["semantic_snapshot_sha256"] = semantic["snapshot_sha256"]
            except (UnicodeError, json.JSONDecodeError):
                authority["integration_freeze_parse_status"] = "UNREADABLE"

        before_real = onboard_school.tree_hashes(repo)
        tracer = ReconciliationTrace(canonical_game_id)
        tracer.document.update(
            {
                "school_key": school_key,
                "authority": authority,
            }
        )

        execution_status = ""
        execution_error = ""
        reconciliation_counts: dict[str, int] = {}

        with tempfile.TemporaryDirectory(
            prefix=f"reconciliation-diagnostic-{school_key}-"
        ) as rehearsal_temp:
            rehearsal = Path(rehearsal_temp) / "repository"
            onboard_school.copy_repository(repo, rehearsal, school_key=school_key)

            original_apply = onboard_school.apply_reconciliation_decisions

            def diagnostic_apply(*args: Any, **kwargs: Any) -> dict[str, int]:
                result = original_apply(*args, **kwargs)
                raise _ReconciliationDiagnosticComplete(result)

            onboard_school.apply_reconciliation_decisions = diagnostic_apply
            try:
                with tracer:
                    try:
                        onboard_school.execute_approved_in_place(rehearsal, approved)
                    except _ReconciliationDiagnosticComplete as completed:
                        execution_status = "RECONCILIATION_COMPLETED"
                        reconciliation_counts = completed.counts
                    except WorkflowError as exc:
                        execution_status = "RECONCILIATION_BLOCKED"
                        execution_error = str(exc)
            finally:
                onboard_school.apply_reconciliation_decisions = original_apply

        after_real = onboard_school.tree_hashes(repo)
        unchanged = before_real == after_real
        tracer.document["execution_status"] = execution_status
        tracer.document["execution_error"] = execution_error
        tracer.document["reconciliation_counts"] = reconciliation_counts
        tracer.document["real_tracked_repository_unchanged"] = unchanged
        tracer.document["real_changed_paths"] = onboard_school.changed_paths(
            before_real, after_real
        )

        target_observed = bool(tracer.document.get("canonical_before"))
        tracer.document["diagnostic_status"] = (
            "PASS" if target_observed and unchanged else "FAIL"
        )
        if not target_observed:
            tracer.document.setdefault(
                "diagnostic_error",
                f"canonical target {canonical_game_id} was not observed during reconciliation",
            )
        if not unchanged:
            tracer.document.setdefault(
                "diagnostic_error",
                "diagnostic mutated the real tracked repository",
            )

        trace_path.write_text(
            json.dumps(tracer.document, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )

    return {
        "status": tracer.document["diagnostic_status"],
        "execution_status": execution_status,
        "execution_error": execution_error,
        "partial_location_classification": tracer.document.get(
            "partial_location_classification", ""
        ),
        "decision_count": len(tracer.document.get("decision_order", [])),
        "mutation_count": len(tracer.document.get("mutations", [])),
        "site_sync_count": len(tracer.document.get("site_sync_events", [])),
        "trace_path": trace_path,
        "real_tracked_repository_unchanged": unchanged,
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Research-freeze and pre-seal hardening helpers for school onboarding."
    )
    sub = parser.add_subparsers(dest="command", required=True)

    research = sub.add_parser(
        "research-check",
        help="Validate a six-file research portfolio before RESEARCH_FROZEN.",
    )
    research.add_argument("school_key")
    research.add_argument("package", type=Path)
    research.add_argument("--expected-sha256", default="")
    research.add_argument("--research-base-sha", default=None)

    drift = sub.add_parser(
        "freeze-drift",
        help=(
            "Compare tracked source-game historical meaning with the "
            "INTEGRATION_FROZEN baseline."
        ),
    )
    drift.add_argument("school_key")
    drift.add_argument("--repo", type=Path, default=None)

    fill = sub.add_parser(
        "fill-review",
        help="Expand a compact Gate 1 decision map into review.csv.",
    )
    fill.add_argument("school_key")
    fill.add_argument("--map", dest="map_path", type=Path, required=True)
    fill.add_argument("--repo", type=Path, default=None)
    fill.add_argument("--review-file", type=Path, default=None)

    validate_map = sub.add_parser(
        "validate-map",
        help="Validate one compact Gate 1 recommendation map without mutating review.csv.",
    )
    validate_map.add_argument("school_key")
    validate_map.add_argument("--map", dest="map_path", type=Path, required=True)
    validate_map.add_argument("--repo", type=Path, default=None)
    validate_map.add_argument("--review-file", type=Path, default=None)
    validate_map.add_argument("--plan-file", type=Path, default=None)

    carry = sub.add_parser(
        "carry-forward",
        help="Carry prior approved decisions only if the decision universe is unchanged.",
    )
    carry.add_argument("school_key")
    carry.add_argument("--from-review", type=Path, required=True)
    carry.add_argument("--repo", type=Path, default=None)
    carry.add_argument("--review-file", type=Path, default=None)
    carry.add_argument(
        "--plan-file",
        type=Path,
        default=None,
        help=(
            "Regenerated preflight plan used to reproduce conditional "
            "identity applicability exactly."
        ),
    )


    diagnose = sub.add_parser(
        "diagnose-reconciliation",
        help=(
            "Trace one canonical game through the exact disposable Stage 2 "
            "reconciliation path without mutating tracked repository state."
        ),
    )
    diagnose.add_argument("school_key")
    diagnose.add_argument("--repo", type=Path, default=None)
    diagnose.add_argument("--plan-file", type=Path, default=None)
    diagnose.add_argument("--review-file", type=Path, default=None)
    diagnose.add_argument("--map", dest="map_path", type=Path, required=True)
    diagnose.add_argument("--canonical-game-id", required=True)

    rehearse = sub.add_parser(
        "rehearse-review",
        help="Run the full disposable transaction before Gate 1 is sealed.",
    )
    rehearse.add_argument("school_key")
    rehearse.add_argument("--repo", type=Path, default=None)
    rehearse.add_argument("--plan-file", type=Path, default=None)
    rehearse.add_argument("--review-file", type=Path, default=None)
    rehearse.add_argument(
        "--map",
        dest="map_path",
        type=Path,
        default=None,
        help=(
            "Optional compact recommendation map. When supplied, fill a temporary "
            "copy of review.csv and rehearse that proposal without mutating the real "
            "review or implying owner approval."
        ),
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        if args.command == "research-check":
            report = chronology_bound_research_report(
                args.package.resolve(),
                school_key=args.school_key,
                expected_sha256=args.expected_sha256,
                research_base_sha=args.research_base_sha,
            )
            print_research_report(report)
            return 0 if report["status"] == "PASS" else 1

        repo = args.repo.resolve() if args.repo else Path(__file__).resolve().parents[1]

        if args.command == "freeze-drift":
            report = semantic_drift_report(repo, args.school_key)
            print_semantic_drift_report(report)
            return 0 if report["status"] == "PASS" else 1

        output_dir = repo / ".onboarding" / args.school_key
        review_path = (
            args.review_file.resolve()
            if args.review_file
            else output_dir / "review.csv"
        )

        if args.command == "fill-review":
            counts = fill_review_from_map(review_path, args.map_path.resolve())
            print("PASS: Gate 1 review filled from compact decision map.")
            print("Action counts:")
            for action, count in sorted(counts.items()):
                print(f"  {action}: {count}")
            print("Next: run rehearse-review before sealing Gate 1.")
            return 0

        if args.command == "validate-map":
            plan_path = (
                args.plan_file.resolve()
                if args.plan_file
                else output_dir / "plan.json"
            )
            result = validate_decision_map(
                repo,
                args.school_key,
                plan_path=plan_path,
                review_path=review_path,
                map_path=args.map_path.resolve(),
            )
            print("PASS: Gate 1 recommendation map is valid.")
            print("Action counts:")
            for action, count in sorted(result["action_counts"].items()):
                print(f"  {action}: {count}")
            print(
                "Preview approved-plan hash: "
                + result["approved_plan_hash_preview"]
            )
            print("Next: run rehearse-review --map before Owner Gate 1.")
            return 0

        if args.command == "carry-forward":
            carry_plan_path = (
                args.plan_file.resolve()
                if args.plan_file
                else output_dir / "plan.json"
            )
            counts = carry_forward_review(
                args.from_review.resolve(),
                review_path,
                plan_path=carry_plan_path,
            )
            print(
                "PASS: prior Gate 1 decisions carried forward; decision IDs and "
                "substantive preflight inputs are unchanged, and owner decision "
                "payloads were preserved."
            )
            print("Action counts:")
            for action, count in sorted(counts.items()):
                print(f"  {action}: {count}")
            print("Next: rerun rehearse-review before resealing Gate 1.")
            return 0


        if args.command == "diagnose-reconciliation":
            plan_path = (
                args.plan_file.resolve()
                if args.plan_file
                else output_dir / "plan.json"
            )
            result = diagnose_reconciliation(
                repo,
                args.school_key,
                plan_path=plan_path,
                review_path=review_path,
                map_path=args.map_path.resolve(),
                canonical_game_id=args.canonical_game_id,
            )
            print("RECONCILIATION DIAGNOSTIC: " + result["status"])
            print("Execution:         " + result["execution_status"])
            if result["execution_error"]:
                print("Permanent error:   " + result["execution_error"].splitlines()[0])
            print(
                "Classification:    "
                + (result["partial_location_classification"] or "[not partial]")
            )
            print(f"Decisions traced:  {result['decision_count']}")
            print(f"Mutations traced:  {result['mutation_count']}")
            print(f"Site sync events:  {result['site_sync_count']}")
            print(
                "Tracked repo:      "
                + ("UNCHANGED" if result["real_tracked_repository_unchanged"] else "CHANGED")
            )
            print("Trace artifact:    " + str(result["trace_path"].relative_to(repo)))
            return 0 if result["status"] == "PASS" else 1

        if args.command == "rehearse-review":
            plan_path = (
                args.plan_file.resolve()
                if args.plan_file
                else output_dir / "plan.json"
            )
            if args.map_path:
                print("Rehearsing agent recommendation map (owner not yet approved).")
                result = rehearse_decision_map(
                    repo,
                    args.school_key,
                    plan_path=plan_path,
                    review_path=review_path,
                    map_path=args.map_path.resolve(),
                )
                print("Proposed action counts:")
                for action, count in sorted(result["action_counts"].items()):
                    print(f"  {action}: {count}")
                print("\nPROPOSED RECOMMENDATION REHEARSAL PASSED")
                print(
                    "Preview approved-plan hash: "
                    + result["approved_plan_hash_preview"]
                )
                print(f"Changed paths: {len(result['changed_paths']):,}")
                print(
                    "The real review.csv and tracked repository were not changed. "
                    "This is technical proof of the agent proposal, not Owner Gate 1 approval."
                )
                return 0

            result = rehearse_review(
                repo,
                args.school_key,
                plan_path=plan_path,
                review_path=review_path,
            )
            print("\nTECHNICAL READINESS PASSED")
            print("Preview approved-plan hash: " + result["approved_plan_hash_preview"])
            print(f"Changed paths: {len(result['changed_paths']):,}")
            print(
                "The real tracked repository was not changed. Owner Gate 1 may now be sealed with onboard_school.py --approve."
            )
            return 0

        raise WorkflowError(f"unsupported command: {args.command}")
    except (
        WorkflowError,
        FileNotFoundError,
        KeyError,
        ValueError,
        json.JSONDecodeError,
        zipfile.BadZipFile,
    ) as exc:
        print(f"FAIL: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
