#!/usr/bin/env python3
"""
Validate the college-basketball-history repository's core data layers.

Usage:
    python tools/validate_data.py

Optional:
    python tools/validate_data.py /path/to/college-basketball-history
"""

from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from game_assertion_store import read_game_assertions
from typing import Any

import ingest_school
from partial_score_authority import canonical_score_errors
from administrative_status import ALLOWED_ADMINISTRATIVE_STATUSES

from conference_reference import (
    REQUIRED_HISTORY_COLUMNS,
    REQUIRED_REGISTRY_COLUMNS,
    history_errors,
    registry_by_key,
)
from location_safety import (
    REGISTRY_FALLBACK_PREFIX,
    assertion_drift,
    location_pair_status,
    parse_registry_fallback_markers,
    source_site_agrees_with_canonical,
    venue_location_conflicts,
)
from ncaa_safety import canonical_ncaa_errors, ncaa_evidence_errors
from program_history import (
    CANONICAL_CROSSCHECK_STATUSES,
    HISTORY_SCOPE_BASES,
    HISTORY_SCOPE_STATUSES,
    VERIFICATION_STATUSES,
    accomplishment_row_issues,
    history_coverage_errors,
    history_scope_errors,
    publication_history_start,
    season_is_published_history,
    valid_season_label,
)
from venue_reference import (
    canonical_venue_geography_errors,
    load_global_venue_reference,
    registered_opponent_home_venue,
    school_venue_reference_errors,
)


ALLOWED_SITE_TYPES = {
    "TEAM_A_HOME",
    "TEAM_B_HOME",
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

ALLOWED_POSTSEASON_ROUNDS = {
    "",
    "Play-in",
    "R64",
    "R32",
    "Sweet Sixteen",
    "Elite Eight",
    "Final Four",
    "Championship",
}

ALLOWED_CANONICAL_STATUSES = {
    "PROVISIONAL",
    "VERIFIED",
    "UNDER_REVIEW",
}

REQUIRED_CANONICAL_COLUMNS = {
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
}

REQUIRED_ASSERTION_COLUMNS = {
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
    "notes",
    "match_status",
    "match_method",
}

REQUIRED_DISCREPANCY_COLUMNS = {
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
}


ALLOWED_YES_NO = {"Yes", "No"}

REQUIRED_PROGRAM_COLUMNS = {
    "program_key",
    "program_name",
    "display_name",
    "nickname",
    "current_d1",
    "public_page_enabled",
    "program_inception_season",
    "history_coverage_status",
    "history_start_season",
    "history_scope_status",
    "history_scope_basis",
    "history_scope_notes",
}

REQUIRED_ACCOMPLISHMENT_COLUMNS = {
    "program_key",
    "conference_regular_season_championships",
    "conference_tournament_championships",
    "ncaa_tournament_appearances",
    "final_four_appearances",
    "national_championships",
    "best_finish_key",
    "best_finish_year",
    "verification_status",
    "verification_basis",
    "canonical_crosscheck_status",
    "notes",
}

REQUIRED_CONFERENCE_MEMBERSHIP_COLUMNS = {
    "program_key",
    "season_label",
    "conference_key",
    "conference_name",
}

def read_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    if not path.exists():
        raise FileNotFoundError(path)

    with path.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        return (reader.fieldnames or []), list(reader)


def require_columns(path: Path, actual: list[str], required: set[str], errors: list[str]) -> None:
    missing = sorted(required - set(actual))
    if missing:
        errors.append(f"{path}: missing required columns: {', '.join(missing)}")


def duplicates(values: list[str]) -> set[str]:
    seen = set()
    dupes = set()
    for value in values:
        if value in seen:
            dupes.add(value)
        seen.add(value)
    return dupes


def resolved_assertion_venue_key(
    assertion: dict[str, str],
    venue_metadata_map: dict[str, list[dict[str, str]]],
) -> str:
    """Resolve one assertion's curated venue identity with reused-name safety."""
    return ingest_school.resolve_venue_metadata(
        assertion,
        venue_metadata_map,
    ).get("venue_key", "").strip()


def registry_fallback_reference_rows(
    canonical: dict[str, str],
    marker: dict[str, str],
    linked: list[dict[str, str]],
    local_entries: list[dict[str, str]],
    venue_metadata_map: dict[str, Any],
) -> list[dict[str, str]]:
    """Resolve provenance using local relationships or exact opponent-home authority.

    Keep local relationships authoritative. The existing global resolver checks
    exact date, physical identity, locality, and absence of local name conflict.
    This only supplies registry evidence; ordinary marker checks still apply.
    """
    if local_entries or len(linked) != 1:
        return local_entries
    assertion = linked[0]
    if not source_site_agrees_with_canonical(assertion, canonical):
        return []
    context = venue_metadata_map.get(
        ingest_school.REGISTERED_OPPONENT_HOME_GLOBAL_VENUES_KEY, {}
    )
    if not isinstance(context, dict):
        return []
    external = registered_opponent_home_venue(
        assertion,
        context.get("local_venues", []),
        context.get("global_venues_by_id", {}),
        context.get("global_name_ids", {}),
    )
    if external is None or external.get("venue_key", "").strip() != marker["venue_key"]:
        return []
    return [external]


def generated_publication_scope_errors(
    program: dict[str, str],
    document: dict[str, Any],
    *, repo_root=None, assertion_rows=None, post_ingestion_school=None,
) -> list[str]:
    """Validate generated team JSON against publication and top-level authority.

    history_start_season remains the accepted top-level/D-I-equivalent boundary.
    Publication eligibility is separately controlled by history_coverage_status and,
    for COMPLETE_INSTITUTIONAL, program_inception_season.
    """
    errors: list[str] = []
    program_key = program.get("program_key", "")
    top_level_start = program.get("history_start_season", "").strip()
    generated_top_level_start = (
        document.get("program", {}).get("history_start_season")
    )
    if generated_top_level_start != top_level_start:
        errors.append(
            f"{program_key}: generated history_start_season does not match programs.csv."
        )

    invalid_game_ids = [
        game.get("canonical_game_id", "")
        for game in document.get("games", [])
        if not season_is_published_history(
            str(game.get("season_label", "")),
            program, repo_root=repo_root,
        )
    ]
    if invalid_game_ids:
        errors.append(
            f"{program_key}: generated public games precede publication coverage: "
            + ", ".join(invalid_game_ids[:10])
        )

    published_start = publication_history_start(program, repo_root=repo_root)
    from program_history import uncertain_publication_authority
    authority = uncertain_publication_authority(program, repo_root=repo_root)
    if authority is not None:
        from pathlib import Path
        from research_uncertain_inception_coverage import (
            verify_published_coverage, pending_coverage_projection_matches,
            require_uncertain_publication_game_counts,
        )
        root = repo_root or Path(__file__).resolve().parents[1]
        proof = verify_published_coverage(root, program_key, required=True,
                                          assertion_rows=assertion_rows)
        if (document.get("institutional_coverage_uncertainty") != proof
                and not pending_coverage_projection_matches(
                    root, program_key, program, document, proof, assertion_rows=assertion_rows,
                    post_ingestion=post_ingestion_school == program_key)):
            errors.append(f"{program_key}: generated uncertain inception coverage differs from exact authority.")
        if (document.get("institutional_coverage_uncertainty") == proof
                and "reciprocal_publication_authority_sha256" in proof):
            # A generated document cannot self-authorize an alternative union,
            # even if its counts match. Final validation rebinds exact assertions.
            try:
                if assertion_rows is None:
                    _, assertion_rows = read_game_assertions(root)
                verify_published_coverage(root, program_key, required=True,
                                          assertion_rows=assertion_rows, require_asserted=True)
                seasons = defaultdict(list)
                for game in document.get("games", []):
                    seasons[game["season_label"]].append(game)
                require_uncertain_publication_game_counts(
                    program_key, proof["season_positions"], seasons, assertion_rows)
            except ValueError as exc:
                errors.append(str(exc))
        nonactive = set(proof["unestablished_activity_seasons"]) | set(proof["established_dormant_seasons"])
        if any(s.get("season_label") in nonactive for s in document.get("seasons", [])):
            errors.append(f"{program_key}: nonactive or unestablished position represented as a season record.")
    elif "institutional_coverage_uncertainty" in document:
        errors.append(f"{program_key}: unexpected generated uncertain inception authority.")
    invalid_intervals = [
        row.get("conference_key", "")
        for row in document.get("conference_history", [])
        if str(row.get("start_season", "")) < published_start
    ]
    if invalid_intervals:
        errors.append(
            f"{program_key}: generated conference history precedes publication coverage."
        )
    return errors


def main() -> int:
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("repository_root", nargs="?", type=Path,
                        default=Path(__file__).resolve().parents[1])
    parser.add_argument("--post-ingestion-school", help=argparse.SUPPRESS)
    parser.add_argument("--post-ingestion-plan", type=Path, help=argparse.SUPPRESS)
    args = parser.parse_args()
    if bool(args.post_ingestion_school) != bool(args.post_ingestion_plan):
        parser.error("post-ingestion validation requires both target and sealed plan")
    if args.post_ingestion_school:
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", args.post_ingestion_school):
            parser.error("invalid post-ingestion target")
        try:
            ingest_school.load_sealed_plan_context(args.post_ingestion_plan, args.post_ingestion_school)
        except ValueError as exc:
            parser.error(str(exc))
    repo_root = args.repository_root.resolve()

    canonical_path = repo_root / "data" / "canonical" / "games.csv"
    assertions_path = repo_root / "data" / "evidence" / "game-assertions.csv"
    discrepancies_path = repo_root / "data" / "reconciliation" / "discrepancies.csv"
    programs_path = repo_root / "data" / "reference" / "programs.csv"
    accomplishments_path = (
        repo_root / "data" / "reference" / "program-accomplishments.csv"
    )
    conference_membership_path = (
        repo_root / "data" / "reference" / "conference-membership.csv"
    )
    conferences_path = repo_root / "data" / "reference" / "conferences.csv"

    errors: list[str] = []
    warnings: list[str] = []

    try:
        canonical_columns, canonical_rows = read_csv(canonical_path)
        assertion_columns, assertion_rows = read_game_assertions(repo_root)
        discrepancy_columns, discrepancy_rows = read_csv(discrepancies_path)
        program_columns, program_rows = read_csv(programs_path)
        accomplishment_columns, accomplishment_rows = read_csv(
            accomplishments_path
        )
        membership_columns, membership_rows = read_csv(conference_membership_path)
        conference_columns, conference_rows = read_csv(conferences_path)
        (
            global_venues_by_id,
            global_venues_by_key,
            global_venue_name_ids,
        ) = load_global_venue_reference(repo_root)
    except (FileNotFoundError, ValueError) as exc:
        print(f"FAIL: required reference input is invalid: {exc}")
        return 1

    errors.extend(canonical_score_errors(repo_root, canonical_rows, assertion_rows))
    require_columns(canonical_path, canonical_columns, REQUIRED_CANONICAL_COLUMNS, errors)
    require_columns(assertions_path, assertion_columns, REQUIRED_ASSERTION_COLUMNS, errors)
    require_columns(discrepancies_path, discrepancy_columns, REQUIRED_DISCREPANCY_COLUMNS, errors)
    require_columns(programs_path, program_columns, REQUIRED_PROGRAM_COLUMNS, errors)
    require_columns(
        accomplishments_path,
        accomplishment_columns,
        REQUIRED_ACCOMPLISHMENT_COLUMNS,
        errors,
    )
    require_columns(
        conference_membership_path,
        membership_columns,
        REQUIRED_CONFERENCE_MEMBERSHIP_COLUMNS,
        errors,
    )
    require_columns(
        conferences_path,
        conference_columns,
        REQUIRED_REGISTRY_COLUMNS,
        errors,
    )

    errors.extend(
        "Global venue geography: " + problem
        for problem in canonical_venue_geography_errors(
            canonical_rows,
            global_venues_by_id,
        )
    )
    errors.extend(
        "NCAA safety: " + problem
        for problem in canonical_ncaa_errors(
            canonical_rows,
            global_venues_by_id,
        )
    )
    errors.extend(
        "NCAA site evidence: " + problem
        for problem in ncaa_evidence_errors(
            repo_root,
            canonical_rows,
            global_venues_by_id,
        )
    )

    conference_keys = [row.get("conference_key", "").strip() for row in conference_rows]
    if "" in conference_keys:
        errors.append("conferences.csv contains a blank conference_key.")
    duplicate_conference_keys = duplicates(conference_keys)
    if duplicate_conference_keys:
        errors.append(
            "conferences.csv contains duplicate conference_key values: "
            + ", ".join(sorted(duplicate_conference_keys))
        )
    conference_registry = registry_by_key(conference_rows)
    for line_number, row in enumerate(conference_rows, start=2):
        key = row.get("conference_key", "").strip()
        if not row.get("conference_name", "").strip():
            errors.append(f"conferences.csv line {line_number}: conference_name is required.")
        if key != "independent" and not row.get("tournament_label", "").strip():
            errors.append(
                f"conferences.csv line {line_number}: owner-approved "
                "tournament_label is required."
            )

    for line_number, row in enumerate(membership_rows, start=2):
        key = row.get("conference_key", "").strip()
        if key not in conference_registry:
            errors.append(
                f"conference-membership.csv line {line_number}: conference_key "
                f"{key!r} is absent from conferences.csv."
            )

    for history_path in sorted((repo_root / "schools").glob("*/conferences.csv")):
        history_columns, history_rows = read_csv(history_path)
        require_columns(history_path, history_columns, REQUIRED_HISTORY_COLUMNS, errors)
        expected_program_key = history_path.parent.name
        for problem in history_errors(
            history_rows,
            set(conference_registry),
            expected_program_key=expected_program_key,
        ):
            errors.append(f"{history_path}: {problem}")

    canonical_ids = [r.get("canonical_game_id", "") for r in canonical_rows]
    canonical_id_set = set(canonical_ids)

    if "" in canonical_id_set:
        errors.append("Canonical games contain blank canonical_game_id values.")

    dupes = duplicates(canonical_ids)
    if dupes:
        errors.append(f"Duplicate canonical_game_id values: {', '.join(sorted(dupes)[:10])}")

    for line_num, row in enumerate(canonical_rows, start=2):
        game_id = row.get("canonical_game_id", f"row {line_num}")
        team_a = row.get("team_a_key", "")
        team_b = row.get("team_b_key", "")

        if not team_a or not team_b:
            errors.append(f"{game_id}: team_a_key and team_b_key are required.")
        elif team_a >= team_b:
            errors.append(
                f"{game_id}: team keys must be alphabetically ordered and distinct "
                f"(got {team_a!r}, {team_b!r})."
            )

        site_type = row.get("site_type", "")
        if site_type not in ALLOWED_SITE_TYPES:
            errors.append(f"{game_id}: invalid site_type {site_type!r}.")

        venue_key = row.get("venue_key", "").strip()
        venue_id = row.get("venue_id", "").strip()
        if bool(venue_key) != bool(venue_id):
            errors.append(
                f"{game_id}: venue_key and venue_id must either both be populated "
                "or both blank."
            )
        if venue_id and venue_id not in global_venues_by_id:
            errors.append(f"{game_id}: unknown venue_id {venue_id!r}.")

        game_type = row.get("game_type", "")
        if game_type not in ALLOWED_GAME_TYPES:
            errors.append(f"{game_id}: invalid game_type {game_type!r}.")

        postseason_round = row.get("postseason_round", "")
        if postseason_round not in ALLOWED_POSTSEASON_ROUNDS:
            errors.append(f"{game_id}: invalid postseason_round {postseason_round!r}.")

        status = row.get("canonical_status", "")
        if status not in ALLOWED_CANONICAL_STATUSES:
            errors.append(f"{game_id}: invalid canonical_status {status!r}.")

        administrative_status = row.get("administrative_status", "")
        if administrative_status not in ALLOWED_ADMINISTRATIVE_STATUSES:
            errors.append(
                f"{game_id}: invalid administrative_status {administrative_status!r}."
            )

        score_a = row.get("team_a_score", "").strip()
        score_b = row.get("team_b_score", "").strip()
        result_winner = row.get("result_winner_team_key", "").strip()

        # The shared evidence-bound partial-score check above is fail-closed.
        if result_winner and result_winner not in {team_a, team_b}:
            errors.append(
                f"{game_id}: result_winner_team_key must be blank or one of the two "
                f"participants (got {result_winner!r})."
            )

        if score_a and score_b:
            try:
                score_a_int = int(score_a)
                score_b_int = int(score_b)
            except ValueError:
                errors.append(
                    f"{game_id}: scores must be integer values or blank "
                    f"(got {score_a!r}-{score_b!r})."
                )
            else:
                expected_winner = (
                    team_a
                    if score_a_int > score_b_int
                    else team_b
                    if score_b_int > score_a_int
                    else ""
                )
                if result_winner != expected_winner:
                    errors.append(
                        f"{game_id}: result_winner_team_key={result_winner!r} does not "
                        f"match the scored result {score_a}-{score_b}; expected "
                        f"{expected_winner!r}."
                    )
        elif administrative_status == "FORFEIT" and not result_winner:
            errors.append(
                f"{game_id}: a scoreless FORFEIT requires result_winner_team_key."
            )

        designated_home = row.get("designated_home_team_key", "")
        if site_type == "TEAM_A_HOME" and designated_home != team_a:
            errors.append(
                f"{game_id}: TEAM_A_HOME requires designated_home_team_key={team_a!r}."
            )
        elif site_type == "TEAM_B_HOME" and designated_home != team_b:
            errors.append(
                f"{game_id}: TEAM_B_HOME requires designated_home_team_key={team_b!r}."
            )
        elif site_type in {"NEUTRAL", "UNKNOWN"} and designated_home:
            warnings.append(
                f"{game_id}: {site_type} has designated_home_team_key={designated_home!r}."
            )

        if game_type == "REGULAR_SEASON" and postseason_round:
            errors.append(
                f"{game_id}: REGULAR_SEASON must not have postseason_round={postseason_round!r}."
            )

        if game_type in {"CONFERENCE_TOURNAMENT", "NIT", "POSTSEASON"} and postseason_round not in {"", "Championship"}:
            errors.append(
                f"{game_id}: {game_type} round must be blank or Championship."
            )

    assertion_ids = [r.get("assertion_id", "") for r in assertion_rows]
    if "" in set(assertion_ids):
        errors.append("Evidence contains blank assertion_id values.")
    dupes = duplicates(assertion_ids)
    if dupes:
        errors.append(f"Duplicate assertion_id values: {', '.join(sorted(dupes)[:10])}")

    source_identity_pairs = [
        (r.get("source_program_key", ""), r.get("source_game_id", ""))
        for r in assertion_rows
    ]
    dupes_source = duplicates([f"{a}::{b}" for a, b in source_identity_pairs])
    if dupes_source:
        errors.append(
            "Duplicate source_program_key/source_game_id evidence pairs: "
            + ", ".join(sorted(dupes_source)[:10])
        )

    missing_assertion_refs = sorted({
        r.get("canonical_game_id", "")
        for r in assertion_rows
        if r.get("canonical_game_id", "") not in canonical_id_set
    })
    if missing_assertion_refs:
        errors.append(
            "Evidence references missing canonical games: "
            + ", ".join(missing_assertion_refs[:10])
        )

    assertions_by_source = defaultdict(list)
    assertions_by_game = defaultdict(list)
    for row in assertion_rows:
        assertions_by_source[
            (
                row.get("source_program_key", "").strip(),
                row.get("source_game_id", "").strip(),
            )
        ].append(row)
        assertions_by_game[row.get("canonical_game_id", "").strip()].append(row)

    # Source packages are curated inputs; global assertions are deterministic
    # evidence copies. Legacy drift is summarized rather than made fatal.
    schools_root = repo_root / "schools"
    if schools_root.exists():
        for source_path in sorted(schools_root.glob("*/source-games.csv")):
            program = source_path.parent.name
            _, source_rows = read_csv(source_path)
            drift_rows = 0
            drift_fields = Counter()
            for source in source_rows:
                pair = (
                    source.get("source_program_key", "").strip(),
                    source.get("source_game_id", "").strip(),
                )
                linked = assertions_by_source.get(pair, [])
                if len(linked) != 1:
                    continue
                drift = assertion_drift(source, linked[0])
                if drift:
                    drift_rows += 1
                    drift_fields.update(drift.keys())
            if drift_rows:
                warnings.append(
                    f"{program}: {drift_rows:,} legacy source/assertion rows drift "
                    f"({', '.join(f'{field}={count:,}' for field, count in sorted(drift_fields.items()))}); "
                    "run ingest_school.py --check-package for target-team enforcement."
                )

            local_assertions_path = source_path.parent / "game-assertions.csv"
            if local_assertions_path.exists():
                _, local_rows = read_csv(local_assertions_path)
                local_by_source = defaultdict(list)
                for assertion in local_rows:
                    local_by_source[
                        (
                            assertion.get("source_program_key", "").strip(),
                            assertion.get("source_game_id", "").strip(),
                        )
                    ].append(assertion)
                local_drift_rows = 0
                local_drift_fields = Counter()
                for source in source_rows:
                    pair = (
                        source.get("source_program_key", "").strip(),
                        source.get("source_game_id", "").strip(),
                    )
                    linked = local_by_source.get(pair, [])
                    if len(linked) != 1:
                        continue
                    drift = assertion_drift(source, linked[0])
                    if drift:
                        local_drift_rows += 1
                        local_drift_fields.update(drift.keys())
                if local_drift_rows:
                    warnings.append(
                        f"{program}: {local_drift_rows:,} legacy source/local-assertion "
                        f"rows drift ({', '.join(f'{field}={count:,}' for field, count in sorted(local_drift_fields.items()))}); "
                        "run ingest_school.py --check-package for target-team enforcement."
                    )

    discrepancy_ids = [r.get("discrepancy_id", "") for r in discrepancy_rows]
    if "" in set(discrepancy_ids):
        errors.append("Reconciliation data contains blank discrepancy_id values.")
    dupes = duplicates(discrepancy_ids)
    if dupes:
        errors.append(f"Duplicate discrepancy_id values: {', '.join(sorted(dupes)[:10])}")

    missing_discrepancy_refs = sorted({
        r.get("canonical_game_id", "")
        for r in discrepancy_rows
        if r.get("canonical_game_id", "") not in canonical_id_set
    })
    if missing_discrepancy_refs:
        errors.append(
            "Discrepancies reference missing canonical games: "
            + ", ".join(missing_discrepancy_refs[:10])
        )

    # Reference-layer validation
    program_keys = [r.get("program_key", "") for r in program_rows]
    program_key_set = set(program_keys)

    if "" in program_key_set:
        errors.append("Reference programs contain blank program_key values.")

    dupes = duplicates(program_keys)
    if dupes:
        errors.append(
            f"Duplicate program_key values: {', '.join(sorted(dupes)[:10])}"
        )

    canonical_team_keys = {
        key
        for row in canonical_rows
        for key in (row.get("team_a_key", ""), row.get("team_b_key", ""))
        if key
    }

    for line_num, row in enumerate(program_rows, start=2):
        program_key = row.get("program_key", "")
        label = program_key or f"programs.csv row {line_num}"

        for field in ("program_name", "display_name", "nickname"):
            if not row.get(field, "").strip():
                errors.append(f"{label}: {field} is required.")

        current_d1 = row.get("current_d1", "")
        public_page_enabled = row.get("public_page_enabled", "")

        if current_d1 not in ALLOWED_YES_NO:
            errors.append(
                f"{label}: current_d1 must be Yes or No "
                f"(got {current_d1!r})."
            )

        if public_page_enabled not in ALLOWED_YES_NO:
            errors.append(
                f"{label}: public_page_enabled must be Yes or No "
                f"(got {public_page_enabled!r})."
            )

        if public_page_enabled == "Yes" and current_d1 != "Yes":
            errors.append(
                f"{label}: public_page_enabled=Yes requires current_d1=Yes."
            )

        for problem in history_coverage_errors(
            row, public=public_page_enabled == "Yes", repo_root=repo_root,
        ):
            errors.append(f"{label}: {problem}.")

        for problem in history_scope_errors(
            row, required=public_page_enabled == "Yes"
        ):
            errors.append(f"{label}: {problem}.")
        if (
            row.get("history_scope_status", "").strip() == "OWNER_CONFIRMED"
            and not row.get("history_scope_notes", "").strip()
        ):
            errors.append(f"{label}: owner-confirmed history scope requires notes.")

        if public_page_enabled == "Yes" and program_key not in canonical_team_keys:
            errors.append(
                f"{label}: public page is enabled but program does not appear "
                "in canonical games."
            )

    accomplishment_keys = [
        row.get("program_key", "").strip() for row in accomplishment_rows
    ]
    duplicate_accomplishment_keys = duplicates(accomplishment_keys)
    if duplicate_accomplishment_keys:
        errors.append(
            "Duplicate program-accomplishments program_key values: "
            + ", ".join(sorted(duplicate_accomplishment_keys)[:10])
        )
    unknown_accomplishment_keys = sorted(set(accomplishment_keys) - program_key_set)
    missing_accomplishment_keys = sorted(program_key_set - set(accomplishment_keys))
    if unknown_accomplishment_keys:
        errors.append(
            "program-accomplishments.csv contains unknown program keys: "
            + ", ".join(unknown_accomplishment_keys[:10])
        )
    if missing_accomplishment_keys:
        errors.append(
            "program-accomplishments.csv is missing program keys: "
            + ", ".join(missing_accomplishment_keys[:10])
        )

    programs_by_key = {
        row.get("program_key", "").strip(): row for row in program_rows
    }
    for line_num, row in enumerate(accomplishment_rows, start=2):
        program_key = row.get("program_key", "").strip()
        if program_key not in programs_by_key:
            continue
        program = programs_by_key[program_key]
        public = program.get("public_page_enabled", "") == "Yes"
        row_errors, row_warnings = accomplishment_row_issues(
            row, program, public
        )
        errors.extend(
            f"{program_key} accomplishments: {problem}."
            for problem in row_errors
        )
        warnings.extend(
            f"{program_key} accomplishments: {problem}."
            for problem in row_warnings
        )
        if not row.get("verification_basis", "").strip():
            errors.append(
                f"{program_key} accomplishments: verification_basis is required."
            )

    # Generated public data must respect publication coverage independently from
    # the accepted top-level/D-I-equivalent history boundary.
    for program in program_rows:
        if program.get("public_page_enabled", "") != "Yes":
            continue
        program_key = program.get("program_key", "")
        team_json_path = repo_root / "site" / "data" / "teams" / f"{program_key}.json"
        if not team_json_path.exists():
            continue
        try:
            document = json.loads(team_json_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"{team_json_path}: cannot validate generated scope: {exc}")
            continue
        errors.extend(generated_publication_scope_errors(
            program, document, repo_root=repo_root, assertion_rows=assertion_rows,
            post_ingestion_school=args.post_ingestion_school))

    membership_keys = [
        f"{r.get('program_key', '')}::{r.get('season_label', '')}"
        for r in membership_rows
    ]
    dupes = duplicates(membership_keys)
    if dupes:
        errors.append(
            "Duplicate program/season conference memberships: "
            + ", ".join(sorted(dupes)[:10])
        )

    memberships_by_season_program: dict[tuple[str, str], dict[str, str]] = {}

    for line_num, row in enumerate(membership_rows, start=2):
        program_key = row.get("program_key", "")
        season_label = row.get("season_label", "")
        conference_key = row.get("conference_key", "")
        conference_name = row.get("conference_name", "")
        label = (
            f"{program_key}/{season_label}"
            if program_key or season_label
            else f"conference-membership.csv row {line_num}"
        )

        if not program_key:
            errors.append(f"{label}: program_key is required.")
        elif program_key not in program_key_set:
            errors.append(
                f"{label}: program_key {program_key!r} does not exist "
                "in programs.csv."
            )

        if not valid_season_label(season_label):
            errors.append(
                f"{label}: invalid season_label {season_label!r}; "
                "expected consecutive YYYY-YYYY."
            )

        if not conference_key:
            errors.append(f"{label}: conference_key is required.")
        if not conference_name:
            errors.append(f"{label}: conference_name is required.")

        if program_key and season_label:
            memberships_by_season_program[(program_key, season_label)] = row

    # The reference registry is presently a 2026-2027 current-D1 snapshot.
    # Every current D1 program must have exactly one conference row for that season.
    CURRENT_REFERENCE_SEASON = "2026-2027"
    for row in program_rows:
        program_key = row.get("program_key", "")
        if row.get("current_d1", "") == "Yes":
            if (program_key, CURRENT_REFERENCE_SEASON) not in memberships_by_season_program:
                errors.append(
                    f"{program_key}: current_d1=Yes requires a "
                    f"{CURRENT_REFERENCE_SEASON} conference membership."
                )

    # Venue registries must use atomic locations, and a stable venue identity
    # must not silently acquire incompatible public geography across packages.
    registry_rows: list[tuple[str, dict[str, str]]] = []
    registry_rows_by_program_key: dict[
        tuple[str, str], list[dict[str, str]]
    ] = defaultdict(list)
    registry_venue_metadata_by_program: dict[
        str, dict[str, list[dict[str, str]]]
    ] = {}
    if schools_root.exists():
        for venue_path in sorted(schools_root.glob("*/venues.csv")):
            venue_columns, venue_rows = read_csv(venue_path)
            program = venue_path.parent.name
            try:
                registry_venue_metadata_by_program[program] = (
                    ingest_school.load_venue_metadata_map_with_name_periods(
                        repo_root,
                        venue_path,
                        global_venues_by_id,
                    )
                )
            except ValueError as exc:
                errors.append(f"{venue_path}: cannot build date-aware venue metadata: {exc}")
                registry_venue_metadata_by_program[program] = {}
            if "venue_id" not in venue_columns:
                errors.append(
                    f"{venue_path.relative_to(repo_root)}: venue_id column is required."
                )
            errors.extend(
                f"{venue_path.relative_to(repo_root)}: {problem}"
                for problem in school_venue_reference_errors(
                    venue_path,
                    venue_rows,
                    global_venues_by_id,
                    global_venue_name_ids,
                )
            )
            for line_number, row in enumerate(venue_rows, start=2):
                registry_rows.append((str(venue_path.relative_to(repo_root)), row))
                key = row.get("venue_key", "").strip()
                if key:
                    registry_rows_by_program_key[(program, key)].append(row)
                if location_pair_status(
                    row.get("city", ""), row.get("state", "")
                ) == "partial":
                    errors.append(
                        f"{venue_path.relative_to(repo_root)}:{line_number}: "
                        "venue city/state must be both populated or both blank."
                    )
    errors.extend(venue_location_conflicts(registry_rows))

    # Future registry-derived enrichment records an auditable marker in the
    # existing canonical notes field. Validate all such markers end to end.
    for row in canonical_rows:
        game_id = row.get("canonical_game_id", "")
        notes = row.get("notes", "")
        markers = parse_registry_fallback_markers(notes)
        if notes.count(REGISTRY_FALLBACK_PREFIX) != len(markers):
            errors.append(
                f"{game_id}: malformed VENUE_REGISTRY_FALLBACK marker in notes."
            )
        for marker in markers:
            source_pair = (
                marker["source_program_key"], marker["source_game_id"]
            )
            linked = [
                assertion
                for assertion in assertions_by_source.get(source_pair, [])
                if assertion.get("canonical_game_id", "") == game_id
            ]
            if len(linked) != 1:
                errors.append(
                    f"{game_id}: registry fallback marker does not resolve to "
                    f"one linked assertion for {source_pair[0]}/{source_pair[1]}."
                )
            else:
                curated_venue = linked[0].get("curated_venue_name", "").strip()
                try:
                    resolved_key = resolved_assertion_venue_key(
                        linked[0],
                        registry_venue_metadata_by_program.get(
                            marker["source_program_key"], {}
                        ),
                    )
                except ValueError as exc:
                    resolved_key = ""
                    errors.append(
                        f"{game_id}: registry fallback marker venue identity cannot "
                        f"be resolved date-safely from its linked assertion: {exc}"
                    )
                if not curated_venue or resolved_key != marker["venue_key"]:
                    errors.append(
                        f"{game_id}: registry fallback marker is not backed by "
                        "the linked assertion's date-resolved curated venue identity."
                    )
                if not source_site_agrees_with_canonical(linked[0], row):
                    errors.append(
                        f"{game_id}: registry fallback marker lacks independent "
                        "source/canonical site-type agreement."
                    )
            registry_entries = registry_fallback_reference_rows(
                row,
                marker,
                linked,
                registry_rows_by_program_key.get(
                    (marker["source_program_key"], marker["venue_key"]), []
                ),
                registry_venue_metadata_by_program.get(
                    marker["source_program_key"], {}
                ),
            )
            if not registry_entries:
                errors.append(
                    f"{game_id}: registry fallback marker venue_key "
                    f"{marker['venue_key']!r} is absent from "
                    f"schools/{marker['source_program_key']}/venues.csv."
                )
            if marker["site_type"] == "UNKNOWN":
                errors.append(
                    f"{game_id}: registry fallback marker cannot use UNKNOWN site_type."
                )
            elif marker["site_type"] != row.get("site_type", "").strip():
                errors.append(
                    f"{game_id}: registry fallback marker site_type "
                    f"{marker['site_type']!r} does not match canonical site_type."
                )
            allowed_fields = {"venue_key", "venue_id", "site_city", "site_state"}
            fields = set(marker["fields"].split(","))
            if not fields or not fields <= allowed_fields:
                errors.append(
                    f"{game_id}: registry fallback marker has invalid fields "
                    f"{marker['fields']!r}."
                )
                continue
            if (
                "venue_key" in fields
                and row.get("venue_key", "").strip() != marker["venue_key"]
            ):
                errors.append(
                    f"{game_id}: registry-derived canonical venue_key no longer "
                    "matches its provenance marker."
                )
            if "venue_id" in fields:
                registry_ids = {
                    entry.get("venue_id", "").strip()
                    for entry in registry_entries
                    if entry.get("venue_id", "").strip()
                }
                if (
                    len(registry_ids) != 1
                    or row.get("venue_id", "").strip() not in registry_ids
                ):
                    errors.append(
                        f"{game_id}: registry-derived canonical venue_id is not "
                        "traceable to one matching school or eligible global opponent-home venue row."
                    )
            if fields & {"site_city", "site_state"}:
                registry_locations = {
                    (
                        entry.get("city", "").strip(),
                        entry.get("state", "").strip(),
                    )
                    for entry in registry_entries
                    if location_pair_status(
                        entry.get("city", ""), entry.get("state", "")
                    ) == "complete"
                }
                canonical_location = (
                    row.get("site_city", "").strip(),
                    row.get("site_state", "").strip(),
                )
                if len(registry_locations) != 1 or canonical_location not in registry_locations:
                    errors.append(
                        f"{game_id}: registry-derived canonical location is not "
                        "traceable to one complete matching registry row."
                    )

    # Report
    print("College Basketball History — data validation")
    print(f"Repository: {repo_root}")
    print()
    print(f"Canonical games:      {len(canonical_rows):,}")
    print(f"Source assertions:    {len(assertion_rows):,}")
    print(f"Discrepancies:        {len(discrepancy_rows):,}")
    print(f"Reference programs:   {len(program_rows):,}")
    print(f"Accomplishment rows:  {len(accomplishment_rows):,}")
    print(f"Conference rows:      {len(membership_rows):,}")
    print(f"Reference venues:     {len(global_venues_by_id):,}")
    print()

    if warnings:
        print(f"WARNINGS ({len(warnings)}):")
        for warning in warnings[:20]:
            print(f"  - {warning}")
        if len(warnings) > 20:
            print(f"  ... {len(warnings) - 20} more")
        print()

    if errors:
        print(f"FAIL ({len(errors)} errors):")
        for error in errors[:50]:
            print(f"  - {error}")
        if len(errors) > 50:
            print(f"  ... {len(errors) - 50} more")
        return 1

    print("PASS: core canonical, evidence, reconciliation, and reference layers are structurally valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
