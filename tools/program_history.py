"""Program-perspective history scope and accomplishment helpers."""

from __future__ import annotations

import re
from collections import defaultdict
from typing import Any, Iterable


SEASON_LABEL_RE = re.compile(r"^(\d{4})-(\d{4})$")

HISTORY_SCOPE_STATUSES = {"", "OWNER_CONFIRMED", "UNDER_REVIEW"}
HISTORY_SCOPE_BASES = {
    "",
    "ALWAYS_TOP_LEVEL_FROM_INCEPTION",
    "FIRST_TOP_LEVEL_SEASON",
    "TOP_LEVEL_INTERVALS",
}

HISTORY_COVERAGE_STATUSES = {
    "UNMIGRATED",
    "LEGACY_TOP_LEVEL_ONLY",
    "COMPLETE_INSTITUTIONAL",
}

BEST_FINISH_LABELS = {
    "NATIONAL_CHAMPION": "National Champion",
    "NATIONAL_RUNNER_UP": "National Runner Up",
    "FINAL_FOUR": "Final Four",
    "ELITE_EIGHT": "Elite Eight",
    "SWEET_SIXTEEN": "Sweet Sixteen",
    "ROUND_OF_32": "Round of 32",
    "ROUND_OF_64": "Round of 64",
    "PLAY_IN_ROUND": "Play-in Round",
}

BEST_FINISH_RANK = {
    "PLAY_IN_ROUND": 1,
    "ROUND_OF_64": 2,
    "ROUND_OF_32": 3,
    "SWEET_SIXTEEN": 4,
    "ELITE_EIGHT": 5,
    "FINAL_FOUR": 6,
    "NATIONAL_RUNNER_UP": 7,
    "NATIONAL_CHAMPION": 8,
}

ROUND_TO_FINISH = {
    "Play-in": "PLAY_IN_ROUND",
    "R64": "ROUND_OF_64",
    "R32": "ROUND_OF_32",
    "Sweet Sixteen": "SWEET_SIXTEEN",
    "Elite Eight": "ELITE_EIGHT",
    "Final Four": "FINAL_FOUR",
}

NCAA_NON_APPEARANCE_QUALIFIER_MARKER = "[NCAA_NON_APPEARANCE_QUALIFIER]"
LEGACY_NCAA_NON_APPEARANCE_QUALIFIER_PHRASE = (
    "qualifier rather than a national-bracket round"
)


def source_declares_ncaa_nonappearance_qualifier(
    source: dict[str, Any],
) -> bool:
    """Return whether accepted Research explicitly classifies one NCAA row as
    a qualifier/district playoff outside the national tournament bracket.

    A blank NCAA round alone is never enough.  The source must be
    RESEARCH_ACCEPTED, remain broadly NCAA_TOURNAMENT, have no normalized
    national-bracket round, and carry either the durable marker or the exact
    accepted legacy phrase.
    """
    if str(source.get("normalization_status", "") or "").strip().upper() != "RESEARCH_ACCEPTED":
        return False
    if str(source.get("curated_game_type", "") or "").strip() != "NCAA_TOURNAMENT":
        return False
    if str(source.get("curated_postseason_round", "") or "").strip():
        return False

    notes = str(source.get("notes", "") or "")
    folded = notes.casefold()
    return (
        NCAA_NON_APPEARANCE_QUALIFIER_MARKER.casefold() in folded
        or LEGACY_NCAA_NON_APPEARANCE_QUALIFIER_PHRASE in folded
    )


def ncaa_game_counts_as_appearance(game: dict[str, Any]) -> bool:
    """Return whether one canonical/projected NCAA row counts toward an
    NCAA Tournament appearance season.

    NCAA_TOURNAMENT remains a broad provenance type.  Explicitly marked
    qualifying/district-playoff rows outside the national bracket do not count
    as appearances; ordinary blank-round historical tournament rows still do.
    """
    if str(game.get("game_type", "") or "").strip() != "NCAA_TOURNAMENT":
        return False
    notes = str(game.get("notes", "") or "")
    return NCAA_NON_APPEARANCE_QUALIFIER_MARKER not in notes


VERIFICATION_STATUSES = {
    "OWNER_BASELINE_UNVERIFIED",
    "VERIFIED",
    "UNDER_REVIEW",
}

CANONICAL_CROSSCHECK_STATUSES = {
    "MATCH",
    "EXPLAINED_ADMIN_DIFFERENCE",
    "CONFLICT",
    "NOT_CHECKED",
    "CANONICAL_INCOMPLETE",
}

ACCOMPLISHMENT_COUNT_FIELDS = (
    "conference_regular_season_championships",
    "conference_tournament_championships",
    "ncaa_tournament_appearances",
    "final_four_appearances",
    "national_championships",
)


def valid_season_label(value: str) -> bool:
    match = SEASON_LABEL_RE.fullmatch(value.strip())
    if not match:
        return False
    return int(match.group(2)) == int(match.group(1)) + 1


def normalize_scope_season(value: str) -> str:
    """Normalize YYYY-YY or YYYY-YYYY scope tokens to YYYY-YYYY."""
    text = (value or "").strip()
    match = re.fullmatch(r"(\d{4})-(\d{2}|\d{4})", text)
    if not match:
        raise ValueError(f"invalid scope season {text!r}")

    start = int(match.group(1))
    end_token = match.group(2)
    end = int(end_token) if len(end_token) == 4 else start + 1
    if len(end_token) == 2 and int(end_token) != (start + 1) % 100:
        raise ValueError(f"nonconsecutive scope season {text!r}")
    normalized = f"{start:04d}-{end:04d}"
    if not valid_season_label(normalized):
        raise ValueError(f"nonconsecutive scope season {text!r}")
    return normalized


def parse_history_scope_intervals(value: str) -> list[tuple[str, str | None]]:
    """Parse explicit accepted top-level intervals in owner-reference syntax."""
    text = (value or "").strip()
    if not text:
        return []

    intervals: list[tuple[str, str | None]] = []
    for raw_part in text.split("|"):
        part = raw_part.strip()
        if not part:
            raise ValueError("blank history-scope interval")

        if part.endswith("+"):
            if ".." in part:
                raise ValueError(f"invalid open history-scope interval {part!r}")
            start = normalize_scope_season(part[:-1])
            end = None
        else:
            if part.count("..") != 1:
                raise ValueError(f"invalid closed history-scope interval {part!r}")
            start_token, end_token = part.split("..")
            start = normalize_scope_season(start_token)
            end = normalize_scope_season(end_token)
            if end < start:
                raise ValueError(f"history-scope interval ends before it starts: {part!r}")

        if intervals:
            prior_end = intervals[-1][1]
            if prior_end is None:
                raise ValueError("open history-scope interval must be last")
            if start <= prior_end:
                raise ValueError("history-scope intervals must be ordered and non-overlapping")

        intervals.append((start, end))

    return intervals


def season_is_top_level(
    season_label: str,
    history_start_season: str,
    history_scope_intervals: str = "",
) -> bool:
    """Return whether a valid season belongs to the accepted top-level intervals."""
    if not valid_season_label(season_label):
        return False

    if history_scope_intervals.strip():
        return any(
            season_label >= start and (end is None or season_label <= end)
            for start, end in parse_history_scope_intervals(history_scope_intervals)
        )

    return (
        valid_season_label(history_start_season)
        and season_label >= history_start_season
    )


def season_is_in_scope(
    season_label: str,
    history_start_season: str,
    history_scope_intervals: str = "",
) -> bool:
    """Backward-compatible alias for top-level season membership."""
    return season_is_top_level(
        season_label,
        history_start_season,
        history_scope_intervals,
    )


def top_level_canonical_games(
    games: Iterable[dict[str, Any]],
    program_key: str,
    history_start_season: str,
    history_scope_intervals: str = "",
) -> list[dict[str, Any]]:
    """Select canonical games inside one program's accepted top-level intervals."""
    return [
        game
        for game in games
        if program_key in {game.get("team_a_key"), game.get("team_b_key")}
        and season_is_top_level(
            str(game.get("season_label", "")),
            history_start_season,
            history_scope_intervals,
        )
    ]


def scope_canonical_games(
    games: Iterable[dict[str, Any]],
    program_key: str,
    history_start_season: str,
    history_scope_intervals: str = "",
) -> list[dict[str, Any]]:
    """Backward-compatible top-level selector retained during the transition."""
    return top_level_canonical_games(
        games,
        program_key,
        history_start_season,
        history_scope_intervals,
    )


def uncertain_publication_authority(program: dict[str, str], *, repo_root=None) -> dict | None:
    """Registered coverage is not competitive inception or evidence of zero games."""
    if program.get("history_coverage_status", "").strip() != "COMPLETE_INSTITUTIONAL":
        return None
    if program.get("program_inception_season", "").strip():
        return None
    from pathlib import Path
    from research_uncertain_inception_coverage import registered_coverage_case, registered_coverage_summary
    case = registered_coverage_case(repo_root or Path(__file__).resolve().parents[1], program.get("program_key", ""))
    if case is None:
        raise ValueError("COMPLETE_INSTITUTIONAL requires valid program_inception_season or exact uncertain-inception authority")
    proof = registered_coverage_summary(case)
    a = case["uncertain_inception_coverage"]
    if (program.get("history_scope_basis") != "FIRST_TOP_LEVEL_SEASON"
        or program.get("history_scope_status") != "OWNER_CONFIRMED"
        or program.get("history_scope_intervals", "").strip()
        or program.get("history_start_season") != _next_season_label(a["supplemental_cutoff"])):
        raise ValueError("UNCERTAIN_INCEPTION_PUBLICATION_SCOPE_MISMATCH")
    return {**proof, "supplemental_cutoff": a["supplemental_cutoff"],
            "established_dormant_seasons": sorted(a["established_dormant_seasons"])}


def _uncertain_season_published(season: str, program: dict[str, str], proof: dict) -> bool:
    if not valid_season_label(season):
        return False
    if season <= proof["supplemental_cutoff"]:
        return (season >= proof["earliest_identified_competitive_season"]
                and season not in proof["unestablished_activity_seasons"]
                and season not in proof["established_dormant_seasons"])
    return season_is_top_level(season, program["history_start_season"], program.get("history_scope_intervals", ""))


def publication_history_games(
    games: Iterable[dict[str, Any]],
    program_key: str,
    program: dict[str, str],
    *, repo_root=None,
) -> list[dict[str, Any]]:
    """Select the currently authorized publication history for one program.

    COMPLETE_INSTITUTIONAL uses institutional inception. LEGACY_TOP_LEVEL_ONLY
    deliberately preserves the existing scope-based public universe until that
    program's all-history supplement is integrated. UNMIGRATED publishes nothing.
    Unknown or structurally incomplete states fail closed.
    """
    status = program.get("history_coverage_status", "").strip()
    if status == "UNMIGRATED":
        return []
    if status == "LEGACY_TOP_LEVEL_ONLY":
        return top_level_canonical_games(
            games,
            program_key,
            program.get("history_start_season", "").strip(),
            program.get("history_scope_intervals", "").strip(),
        )
    if status == "COMPLETE_INSTITUTIONAL":
        proof = uncertain_publication_authority(program, repo_root=repo_root)
        if proof is not None:
            return [game for game in games
                    if program_key in {game.get("team_a_key"), game.get("team_b_key")}
                    and _uncertain_season_published(str(game.get("season_label", "")), program, proof)]
        inception = program.get("program_inception_season", "").strip()
        if not valid_season_label(inception):
            raise ValueError(
                "COMPLETE_INSTITUTIONAL requires valid program_inception_season"
            )
        return [
            game
            for game in games
            if program_key in {game.get("team_a_key"), game.get("team_b_key")}
            and valid_season_label(str(game.get("season_label", "")))
            and str(game.get("season_label", "")) >= inception
        ]
    raise ValueError(f"unknown history_coverage_status {status!r}")


def publication_history_start(program: dict[str, str], *, repo_root=None) -> str:
    """Return the currently authorized first published season, or blank if none."""
    status = program.get("history_coverage_status", "").strip()
    if status == "UNMIGRATED":
        return ""
    if status == "LEGACY_TOP_LEVEL_ONLY":
        start = program.get("history_start_season", "").strip()
        if not valid_season_label(start):
            raise ValueError(
                "LEGACY_TOP_LEVEL_ONLY requires valid history_start_season"
            )
        return start
    if status == "COMPLETE_INSTITUTIONAL":
        proof = uncertain_publication_authority(program, repo_root=repo_root)
        if proof is not None:
            return proof["earliest_identified_competitive_season"]
        inception = program.get("program_inception_season", "").strip()
        if not valid_season_label(inception):
            raise ValueError(
                "COMPLETE_INSTITUTIONAL requires valid program_inception_season"
            )
        return inception
    raise ValueError(f"unknown history_coverage_status {status!r}")


def current_top_level_stint_start(
    history_start_season: str,
    history_scope_intervals: str = "",
) -> str:
    """Return the start of the current continuous top-level stint."""
    if history_scope_intervals.strip():
        intervals = parse_history_scope_intervals(history_scope_intervals)
        if intervals and intervals[-1][1] is None:
            return intervals[-1][0]
        return ""
    return history_start_season if valid_season_label(history_start_season) else ""


def partition_source_rows(
    rows: Iterable[dict[str, str]],
    history_start_season: str,
    history_scope_intervals: str = "",
) -> tuple[list[dict[str, str]], list[dict[str, str]]]:
    """Partition target source evidence without altering either set of rows."""
    in_scope: list[dict[str, str]] = []
    outside_scope: list[dict[str, str]] = []
    for row in rows:
        season = row.get("season_label", "").strip()
        if valid_season_label(season) and not season_is_in_scope(
            season,
            history_start_season,
            history_scope_intervals,
        ):
            outside_scope.append(row)
        else:
            in_scope.append(row)
    return in_scope, outside_scope


def partition_publication_source_rows(
    rows: Iterable[dict[str, str]],
    program: dict[str, str],
) -> tuple[list[dict[str, str]], list[dict[str, str]]]:
    """Partition source evidence by authorized publication history without rewriting it."""
    published_rows: list[dict[str, str]] = []
    unpublished_rows: list[dict[str, str]] = []
    for row in rows:
        season = row.get("season_label", "").strip()
        if season_is_published_history(season, program):
            published_rows.append(row)
        else:
            unpublished_rows.append(row)
    return published_rows, unpublished_rows


def partition_stage2_source_rows(
    rows: Iterable[dict[str, str]],
    program: dict[str, str],
) -> tuple[
    list[dict[str, str]],
    list[dict[str, str]],
    list[dict[str, str]],
]:
    """Partition Stage 2 rows by publication coverage and top-level authority.

    The first population is eligible for Stage 2 reconciliation/publication under the
    program's current history-coverage status. The second remains preserved but outside
    publication coverage. The third is the top-level/D-I-equivalent subset used for
    accomplishment and other classification-scoped authority.

    This keeps COMPLETE_INSTITUTIONAL publication coverage independent from the accepted
    top-level history scope instead of treating history_start_season as a publication
    cutoff.
    """
    materialized_rows = list(rows)
    coverage_status = program.get("history_coverage_status", "").strip()
    history_start = program.get("history_start_season", "").strip()
    history_intervals = program.get("history_scope_intervals", "").strip()
    unmigrated_inception_compat = (
        coverage_status == "UNMIGRATED"
        and program.get("public_page_enabled", "").strip() != "Yes"
        and program.get("history_scope_status", "").strip() == "OWNER_CONFIRMED"
        and program.get("history_scope_basis", "").strip()
        == "ALWAYS_TOP_LEVEL_FROM_INCEPTION"
        and not history_intervals
        and valid_season_label(history_start)
    )
    if unmigrated_inception_compat:
        # A settled INCEPTION+ scope is the narrow compatibility case where the
        # accepted top-level start is, by definition, the researched program
        # inception. Stage 2 may therefore reconcile that complete frozen
        # history before the sealed publication decision atomically migrates
        # the program registry out of UNMIGRATED.
        published_rows, unpublished_rows = partition_source_rows(
            materialized_rows,
            history_start,
            "",
        )
    elif coverage_status:
        published_rows, unpublished_rows = partition_publication_source_rows(
            materialized_rows,
            program,
        )
    else:
        # Backward-compatible support for planner fixtures and transitional callers
        # that predate history-coverage metadata. Real current program rows are
        # independently required to carry an explicit coverage status.
        published_rows, unpublished_rows = partition_source_rows(
            materialized_rows,
            history_start,
            history_intervals,
        )
    top_level_rows = [
        row
        for row in published_rows
        if season_is_top_level(
            row.get("season_label", "").strip(),
            program.get("history_start_season", "").strip(),
            program.get("history_scope_intervals", "").strip(),
        )
    ]
    return published_rows, unpublished_rows, top_level_rows


def trim_conference_history(
    history_rows: Iterable[dict[str, str]],
    history_start_season: str,
    history_scope_intervals: str = "",
) -> list[dict[str, str]]:
    """Return public conference-history copies clipped to accepted scope."""
    if not history_scope_intervals.strip():
        trimmed: list[dict[str, str]] = []
        for source in history_rows:
            start = source.get("start_season", "").strip()
            end = source.get("end_season", "").strip()
            if end and end < history_start_season:
                continue
            row = dict(source)
            if start < history_start_season:
                row["start_season"] = history_start_season
            trimmed.append(row)
        return trimmed

    accepted = parse_history_scope_intervals(history_scope_intervals)
    trimmed: list[dict[str, str]] = []
    for source in history_rows:
        source_start = source.get("start_season", "").strip()
        source_end = source.get("end_season", "").strip() or None
        if not valid_season_label(source_start):
            raise ValueError(f"invalid conference-history start season {source_start!r}")
        if source_end is not None and not valid_season_label(source_end):
            raise ValueError(f"invalid conference-history end season {source_end!r}")

        for accepted_start, accepted_end in accepted:
            start = max(source_start, accepted_start)
            ends = [value for value in (source_end, accepted_end) if value is not None]
            end = min(ends) if ends else None
            if end is not None and start > end:
                continue

            row = dict(source)
            row["start_season"] = start
            row["end_season"] = end or ""
            trimmed.append(row)

    return trimmed


def season_is_published_history(
    season_label: str,
    program: dict[str, str],
    *, repo_root=None,
) -> bool:
    """Return whether one active season is inside the authorized public history."""
    status = program.get("history_coverage_status", "").strip()
    if status == "UNMIGRATED":
        return False
    if status == "LEGACY_TOP_LEVEL_ONLY":
        return season_is_top_level(
            season_label,
            program.get("history_start_season", "").strip(),
            program.get("history_scope_intervals", "").strip(),
        )
    if status == "COMPLETE_INSTITUTIONAL":
        proof = uncertain_publication_authority(program, repo_root=repo_root)
        if proof is not None:
            return _uncertain_season_published(season_label, program, proof)
        inception = program.get("program_inception_season", "").strip()
        if not valid_season_label(inception):
            raise ValueError(
                "COMPLETE_INSTITUTIONAL requires valid program_inception_season"
            )
        return valid_season_label(season_label) and season_label >= inception
    raise ValueError(f"unknown history_coverage_status {status!r}")


def _next_season_label(season_label: str) -> str:
    """Return the next consecutive canonical season label."""
    if not valid_season_label(season_label):
        raise ValueError(f"invalid season label {season_label!r}")
    start = int(season_label[:4]) + 1
    return f"{start:04d}-{start + 1:04d}"


def publication_conference_timeline(
    history_rows: Iterable[dict[str, str]],
    program: dict[str, str],
    active_published_seasons: Iterable[str],
    *, repo_root=None,
) -> list[dict[str, str]]:
    """Project real top-level membership plus active published Non-D1 seasons."""
    history_start = program.get("history_start_season", "").strip()
    history_intervals = program.get("history_scope_intervals", "").strip()
    real_rows = trim_conference_history(
        history_rows,
        history_start,
        history_intervals,
    )

    non_d1_seasons: list[str] = []
    for raw_season in active_published_seasons:
        season = str(raw_season or "").strip()
        if not valid_season_label(season):
            raise ValueError(f"invalid active published season {season!r}")
        if (
            season_is_published_history(season, program, repo_root=repo_root)
            and not season_is_top_level(season, history_start, history_intervals)
        ):
            non_d1_seasons.append(season)

    blocks: list[dict[str, str]] = []
    for season in sorted(set(non_d1_seasons)):
        if not blocks or season != _next_season_label(blocks[-1]["end_season"]):
            blocks.append(
                {
                    "start_season": season,
                    "end_season": season,
                    "conference_key": "",
                    "conference_name": "Non-D1",
                    "membership_type": "classification",
                    "classification": "NON_D1_CLASSIFICATION",
                }
            )
        else:
            blocks[-1]["end_season"] = season

    return sorted(
        [*real_rows, *blocks],
        key=lambda row: (
            row.get("start_season", "").strip(),
            row.get("end_season", "").strip(),
            row.get("conference_name", "").strip(),
        ),
    )


def history_coverage_errors(
    program: dict[str, str],
    public: bool,
    *, repo_root=None,
) -> list[str]:
    """Validate institutional-publication coverage metadata independently of top-level scope."""
    errors: list[str] = []
    status = program.get("history_coverage_status", "").strip()
    inception = program.get("program_inception_season", "").strip()

    if status not in HISTORY_COVERAGE_STATUSES:
        errors.append(f"unknown history_coverage_status {status!r}")
        return errors

    if inception and not valid_season_label(inception):
        errors.append("program_inception_season must be a valid season")

    if status == "COMPLETE_INSTITUTIONAL":
        try:
            if not valid_season_label(inception):
                uncertain_publication_authority(program, repo_root=repo_root)
                if inception:
                    raise ValueError("invalid competitive inception")
            else:
                from pathlib import Path
                from research_uncertain_inception_coverage import registered_coverage_case
                if registered_coverage_case(repo_root or Path(__file__).resolve().parents[1], program.get("program_key", "")) is not None:
                    raise ValueError("UNCERTAIN_INCEPTION_CANNOT_ASSERT_EXACT_INCEPTION")
        except (ValueError, TypeError, KeyError, OSError) as exc:
            errors.append(str(exc))

    if public and status == "UNMIGRATED":
        errors.append("public program cannot have history_coverage_status=UNMIGRATED")

    return errors


def history_scope_errors(program: dict[str, str], required: bool) -> list[str]:
    """Validate one program's explicit owner-approved perspective boundary."""
    errors: list[str] = []
    start = program.get("history_start_season", "").strip()
    status = program.get("history_scope_status", "").strip()
    basis = program.get("history_scope_basis", "").strip()
    interval_text = program.get("history_scope_intervals", "").strip()

    if status not in HISTORY_SCOPE_STATUSES:
        errors.append(f"unknown history_scope_status {status!r}")
    if basis not in HISTORY_SCOPE_BASES:
        errors.append(f"unknown history_scope_basis {basis!r}")

    parsed_intervals: list[tuple[str, str | None]] = []
    if interval_text:
        try:
            parsed_intervals = parse_history_scope_intervals(interval_text)
        except ValueError as exc:
            errors.append(f"invalid history_scope_intervals: {exc}")
        if basis != "TOP_LEVEL_INTERVALS":
            errors.append(
                "history_scope_intervals requires history_scope_basis=TOP_LEVEL_INTERVALS"
            )
    elif basis == "TOP_LEVEL_INTERVALS":
        errors.append("TOP_LEVEL_INTERVALS requires history_scope_intervals")

    if parsed_intervals and valid_season_label(start):
        if parsed_intervals[0][0] != start:
            errors.append(
                "history_start_season must equal the first accepted interval start"
            )

    if required:
        if not valid_season_label(start):
            errors.append("valid history_start_season is required")
        if status != "OWNER_CONFIRMED":
            errors.append("history_scope_status must be OWNER_CONFIRMED")
        if basis not in HISTORY_SCOPE_BASES - {""}:
            errors.append("history_scope_basis is required")
    elif any((start, status, basis, interval_text)):
        if not valid_season_label(start):
            errors.append("partially populated history scope needs a valid season")
        if not status or not basis:
            errors.append("history scope fields must be populated together")

    return errors


def _calendar_year(game: dict[str, Any]) -> int | None:
    game_date = str(game.get("game_date", "") or "")
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", game_date):
        return int(game_date[:4])
    season = str(game.get("season_label", ""))
    if valid_season_label(season):
        return int(season.split("-")[1])
    return None


def _game_finish(game: dict[str, Any], program_key: str) -> str | None:
    round_name = str(game.get("postseason_round", "") or "")
    if round_name == "Championship":
        winner = str(game.get("result_winner_team_key", "") or "")
        if winner == program_key:
            return "NATIONAL_CHAMPION"
        if winner:
            return "NATIONAL_RUNNER_UP"
        return None
    return ROUND_TO_FINISH.get(round_name)


def derive_top_level_ncaa_accomplishments(
    canonical_games: Iterable[dict[str, Any]],
    program_key: str,
    history_start_season: str,
    history_scope_intervals: str = "",
) -> dict[str, Any]:
    """Derive accomplishments only from accepted top-level/D-I-equivalent intervals."""
    scoped = top_level_canonical_games(
        canonical_games,
        program_key,
        history_start_season,
        history_scope_intervals,
    )
    ncaa_games = [g for g in scoped if g.get("game_type") == "NCAA_TOURNAMENT"]
    appearance_games = [
        game for game in ncaa_games
        if ncaa_game_counts_as_appearance(game)
    ]
    by_season: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for game in appearance_games:
        by_season[str(game.get("season_label", ""))].append(game)

    incomplete: list[str] = []
    season_finishes: dict[str, tuple[str, int | None]] = {}
    for season, games in sorted(by_season.items()):
        candidates: list[tuple[int, str, int | None]] = []
        for game in games:
            finish = _game_finish(game, program_key)
            if finish:
                candidates.append(
                    (BEST_FINISH_RANK[finish], finish, _calendar_year(game))
                )
            elif game.get("postseason_round") == "Championship":
                incomplete.append(
                    f"{game.get('canonical_game_id', season)} championship winner is unresolved"
                )
        if not candidates:
            incomplete.append(f"{season} has no resolved NCAA round")
            continue
        best_rank = max(item[0] for item in candidates)
        best_candidates = [item for item in candidates if item[0] == best_rank]
        years = [item[2] for item in best_candidates if item[2] is not None]
        season_finishes[season] = (
            best_candidates[0][1], max(years) if years else None
        )

    final_fours = sum(
        BEST_FINISH_RANK[finish] >= BEST_FINISH_RANK["FINAL_FOUR"]
        for finish, _ in season_finishes.values()
    )
    championships = sum(
        finish == "NATIONAL_CHAMPION"
        for finish, _ in season_finishes.values()
    )

    if season_finishes:
        best_rank = max(
            BEST_FINISH_RANK[finish] for finish, _ in season_finishes.values()
        )
        best_finish = next(
            finish
            for finish, rank in BEST_FINISH_RANK.items()
            if rank == best_rank
        )
        best_years = [
            year
            for finish, year in season_finishes.values()
            if finish == best_finish and year is not None
        ]
        best_year = max(best_years) if best_years else None
        if not best_years:
            incomplete.append("best finish calendar year is unresolved")
    else:
        best_finish = None
        best_year = None

    conference_titles = 0
    for game in scoped:
        if (
            game.get("game_type") == "CONFERENCE_TOURNAMENT"
            and game.get("postseason_round") == "Championship"
            and game.get("result_winner_team_key") == program_key
        ):
            conference_titles += 1

    return {
        "ncaa_tournament_appearances": len(by_season),
        "final_four_appearances": final_fours,
        "national_championships": championships,
        "best_finish_key": best_finish,
        "best_finish_year": best_year,
        "conference_tournament_championships_supporting": conference_titles,
        "ncaa_game_count": len(ncaa_games),
        "ncaa_appearance_game_count": len(appearance_games),
        "ncaa_nonappearance_qualifier_game_count": len(ncaa_games) - len(appearance_games),
        "incomplete_reasons": incomplete,
    }



def derive_ncaa_accomplishments(
    canonical_games: Iterable[dict[str, Any]],
    program_key: str,
    history_start_season: str,
    history_scope_intervals: str = "",
) -> dict[str, Any]:
    """Backward-compatible wrapper for explicit top-level accomplishment derivation."""
    return derive_top_level_ncaa_accomplishments(
        canonical_games,
        program_key,
        history_start_season,
        history_scope_intervals,
    )

def accomplishment_row_issues(
    row: dict[str, str],
    program: dict[str, str],
    public: bool,
) -> tuple[list[str], list[str]]:
    """Validate one normalized accomplishment row."""
    errors: list[str] = []
    warnings: list[str] = []
    values: dict[str, int] = {}

    for field in ACCOMPLISHMENT_COUNT_FIELDS:
        value = row.get(field, "").strip()
        if not re.fullmatch(r"\d+", value):
            errors.append(f"{field} must be a nonnegative integer")
        else:
            values[field] = int(value)

    status = row.get("verification_status", "").strip()
    crosscheck = row.get("canonical_crosscheck_status", "").strip()
    if status not in VERIFICATION_STATUSES:
        errors.append(f"unknown verification_status {status!r}")
    if crosscheck not in CANONICAL_CROSSCHECK_STATUSES:
        errors.append(f"unknown canonical_crosscheck_status {crosscheck!r}")

    if all(field in values for field in ACCOMPLISHMENT_COUNT_FIELDS):
        appearances = values["ncaa_tournament_appearances"]
        final_fours = values["final_four_appearances"]
        championships = values["national_championships"]
        if championships > final_fours:
            errors.append("national_championships exceeds final_four_appearances")
        if final_fours > appearances:
            errors.append("final_four_appearances exceeds ncaa_tournament_appearances")

        finish = row.get("best_finish_key", "").strip()
        year = row.get("best_finish_year", "").strip()
        if finish and finish not in BEST_FINISH_LABELS:
            errors.append(f"unknown best_finish_key {finish!r}")
        if appearances == 0:
            if finish:
                errors.append("zero NCAA appearances requires blank best_finish_key")
            if year:
                errors.append("zero NCAA appearances requires blank best_finish_year")
        else:
            if not finish:
                errors.append("positive NCAA appearances requires best_finish_key")
            if not year:
                message = "positive NCAA appearances requires best_finish_year"
                if not public and status == "UNDER_REVIEW":
                    warnings.append(message)
                else:
                    errors.append(message)

        if year:
            if not re.fullmatch(r"\d{4}", year):
                errors.append("best_finish_year must be a four-digit calendar year")
            else:
                history_start = program.get("history_start_season", "").strip()
                if valid_season_label(history_start):
                    first_calendar_year = int(history_start.split("-")[1])
                    if int(year) < first_calendar_year:
                        errors.append("best_finish_year predates history_start_season")

        if championships and finish and finish != "NATIONAL_CHAMPION":
            errors.append("a national champion must have NATIONAL_CHAMPION best finish")
        if finish == "NATIONAL_CHAMPION" and championships == 0:
            errors.append("NATIONAL_CHAMPION best finish requires a championship")
        if finish and BEST_FINISH_RANK.get(finish, 0) >= BEST_FINISH_RANK["FINAL_FOUR"] and final_fours == 0:
            errors.append("Final Four-or-better finish requires a Final Four appearance")

    if public:
        if status == "UNDER_REVIEW":
            errors.append("public accomplishment row cannot be UNDER_REVIEW")
        elif status == "OWNER_BASELINE_UNVERIFIED":
            warnings.append("public accomplishment row awaits source verification")
    if status == "VERIFIED" and crosscheck in {"CONFLICT", "CANONICAL_INCOMPLETE"}:
        errors.append("VERIFIED row cannot retain unresolved canonical conflict")
    if crosscheck == "CONFLICT" and status != "UNDER_REVIEW":
        errors.append("canonical CONFLICT requires UNDER_REVIEW verification status")

    return errors, warnings
