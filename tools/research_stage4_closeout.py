#!/usr/bin/env python3
"""Research Stage 4 deterministic mechanical closeout.

This command does not research or alter historical meaning. It consumes an already
assembled six-file package plus the completed Stage 3B checkpoint and owns the
mechanical closeout work that follows package authoring:

- validate the Stage 3B checkpoint manifest/status;
- reconcile the exact game-ID population and core historical meaning;
- run the permanent research portfolio acceptance gate;
- generate the complete NON_D1 owner-scan presentation;
- write deterministic package/QA/status/checkpoint artifacts.

If any of the six package files are missing, the command stops immediately with an
explicit authoring-incomplete status instead of attempting research or repository
reconstruction.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import re
import zipfile
from collections import defaultdict
from pathlib import Path, PurePosixPath
from typing import Any

from onboarding_hardening import research_portfolio_report
from home_chronology_accounting import checkpoint_accounting, verify_package_accounting
from home_chronology_contract import select_physical_venue_relationship
from expansion_stage4_coverage import (
    ExpansionStage4CoverageError,
    prove_expansion_stage4_coverage,
    reconcile_stage4_research_report,
)
from research_stage3a4_accounting import (
    reconcile_opponent_home_outside_responsibility,
)

REQUIRED_PACKAGE_FILES = (
    "conferences.csv",
    "notes.md",
    "opponents.csv",
    "source-games.csv",
    "source-notes.md",
    "venues.csv",
)
FIXED_ZIP_TIME = (1980, 1, 1, 0, 0, 0)
FALSE_VALUES = {"no", "false", "0", "n", "non_d1", "non-d1", "non d1"}
TRUE_VALUES = {"yes", "true", "1", "y", "d1", "current_d1", "current-d1"}


def _expansion_stage3b_required_cutoff(
    parent_status: dict[str, Any], report_cutoff: str
) -> str:
    """Read the authenticated Stage 3B cutoff without rewriting parent bytes.

    Existing Stage 3B checkpoints may serialize research coverage under
    ``research_coverage`` rather than at the top level. Both declarations, if
    present, must be identical; neither may override a conflicting value.
    The projected package's independently checked cutoff must also agree.
    """
    coverage = parent_status.get("research_coverage", {})
    if not isinstance(coverage, dict):
        raise ExpansionStage4CoverageError(
            "expansion Stage 3B research_coverage is not an object"
        )

    declared = []
    for record in (parent_status, coverage):
        if "required_completed_season_cutoff" in record:
            declared.append(str(
                record["required_completed_season_cutoff"] or ""
            ).strip())
    if not declared or any(not value for value in declared):
        raise ExpansionStage4CoverageError(
            "expansion Stage 3B completed-season declaration missing"
        )
    if len(set(declared)) != 1:
        raise ExpansionStage4CoverageError(
            "conflicting expansion Stage 3B completed-season declarations"
        )

    required = declared[0]
    if required != str(report_cutoff or "").strip():
        raise ExpansionStage4CoverageError(
            "expansion Stage 3B completed-season declaration changed"
        )
    return required


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def read_csv_bytes(data: bytes) -> tuple[list[str], list[dict[str, str]]]:
    text = data.decode("utf-8-sig")
    handle = io.StringIO(text, newline="")
    reader = csv.DictReader(handle)
    return list(reader.fieldnames or []), list(reader)


def read_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    return read_csv_bytes(path.read_bytes())


def write_json(path: Path, payload: Any) -> None:
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def write_csv(path: Path, fieldnames: list[str], rows: list[dict[str, Any]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({key: row.get(key, "") for key in fieldnames})


def write_deterministic_zip(path: Path, members: dict[str, bytes]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_STORED) as archive:
        for name in sorted(members):
            info = zipfile.ZipInfo(name, FIXED_ZIP_TIME)
            info.compress_type = zipfile.ZIP_STORED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, members[name])


CURRENT_STAGE3B_PARENT_MEMBERS = {
    "checkpoint-manifest.json",
    "stage3b-status.json",
    "stage3b-working-ledger.csv",
}
LEGACY_STAGE3B_PARENT_MEMBERS = {
    "manifest.json",
    "stage3b-status.json",
    "stage3b-ledger.csv",
}


def _safe_relative_member(name: str) -> str:
    path = PurePosixPath(name)
    if (
        not name
        or path.is_absolute()
        or ".." in path.parts
        or name.startswith("./")
    ):
        raise ValueError(
            f"unsafe Stage 3B manifest member name: {name!r}"
        )
    return path.as_posix()



def _manifest_records(
    manifest: dict[str, Any],
) -> list[dict[str, Any]]:
    """Normalize both supported manifest file-record encodings."""

    files = manifest.get("files", {})
    if isinstance(files, dict):
        records: list[dict[str, Any]] = []
        for name, metadata in files.items():
            if not isinstance(metadata, dict):
                raise ValueError(
                    "Stage 3B manifest file metadata must be an object: "
                    f"{name!r}"
                )
            record = dict(metadata)
            record["name"] = str(name)
            records.append(record)
        return records

    if isinstance(files, list):
        records = []
        for item in files:
            if not isinstance(item, dict):
                raise ValueError(
                    "Stage 3B manifest file records must be objects"
                )
            records.append(dict(item))
        return records

    raise ValueError(
        "Stage 3B manifest files must be a filename-keyed object "
        "or a list of file records"
    )


def _stage3b_terminal_status(payload: dict[str, Any]) -> bool:
    """Return whether a Stage 3B status is terminal or explicitly preflight-ready."""

    if str(payload.get("stage", "")).strip().upper() != "STAGE_3B":
        return False
    status = str(payload.get("status", "")).strip().upper()
    if status == "COMPLETE":
        return True
    if status.endswith("PREFLIGHT_READY"):
        return True
    return payload.get("durable_stage3b_complete") is True


def _stage3b_durability_preflight_blocked_status(
    payload: dict[str, Any],
) -> bool:
    """Return whether an honest durability-preflight blocker may re-enter preflight.

    This state is deliberately narrower than ordinary BLOCKED/IN_PROGRESS. Historical
    Stage 3B must already be complete, durable Stage 3B must remain incomplete, Stage 4
    must not have started, and the checkpoint must preserve explicit non-PASS preflight
    blocker accounting. The state creates no Stage 3B completion authority.
    """

    if str(payload.get("stage", "")).strip().upper() != "STAGE_3B":
        return False
    if (
        str(payload.get("status", "")).strip().upper()
        != "STAGE3B_DURABILITY_PREFLIGHT_BLOCKED"
    ):
        return False
    if payload.get("stage3b_historical_research_complete") is not True:
        return False
    if payload.get("stage3b_complete") is not False:
        return False
    if payload.get("stage4_started") is not False:
        return False
    if payload.get("stage4_preflight_ready") is not False:
        return False

    preflight_status = str(
        payload.get("stage4_preflight_status", "")
    ).strip().upper()
    if not preflight_status or preflight_status == "PASS":
        return False
    if not str(payload.get("stage4_preflight_blocker", "")).strip():
        return False

    defect_count = payload.get("stage4_preflight_defect_count")
    defect_counts = payload.get("stage4_preflight_defect_counts")
    if (
        isinstance(defect_count, bool)
        or not isinstance(defect_count, int)
        or defect_count <= 0
        or not isinstance(defect_counts, dict)
        or not defect_counts
    ):
        return False
    classified_count = sum(
        value
        for value in defect_counts.values()
        if isinstance(value, int) and not isinstance(value, bool) and value > 0
    )
    return classified_count == defect_count


def stage3b_preflight_admissible_status(
    payload: dict[str, Any],
    *,
    allow_durability_blocked: bool = False,
) -> bool:
    """Return whether a status may be inspected by Stage 4 preflight."""

    if _stage3b_terminal_status(payload):
        return True
    return (
        allow_durability_blocked
        and _stage3b_durability_preflight_blocked_status(payload)
    )


def _manifest_names_for_layout(manifest: dict[str, Any]) -> set[str]:
    return {
        _safe_relative_member(str(item.get("name", "")))
        for item in _manifest_records(manifest)
        if item.get("name")
    }


def _descriptive_root_layout(
    archive: zipfile.ZipFile,
    names: set[str],
    *,
    allow_durability_blocked: bool = False,
) -> dict[str, str] | None:
    """Resolve a manifested root checkpoint with descriptive Stage 3B names.

    The root manifest, admissible Stage 3B status, and authoritative working
    ledger must all be manifested. The status owns the ledger pointer; file
    names themselves are not treated as authority. The optional durability-blocked
    path exists only for explicit Stage 4 preflight re-entry and does not create
    Stage 3B completion authority. Ambiguous statuses or broken/unmanifested
    pointers are explicit stops.
    """

    if "manifest.json" not in names:
        return None

    try:
        manifest = json.loads(archive.read("manifest.json"))
    except (json.JSONDecodeError, UnicodeDecodeError) as exc:
        raise ValueError(
            "descriptive-root Stage 3B manifest.json is not valid JSON"
        ) from exc

    manifest_names = _manifest_names_for_layout(manifest)
    candidates: list[tuple[str, str]] = []

    for status_path in sorted(manifest_names):
        if "/" in status_path or not status_path.endswith(".json"):
            continue
        if status_path not in names:
            continue
        try:
            payload = json.loads(archive.read(status_path))
        except (json.JSONDecodeError, UnicodeDecodeError):
            continue
        if not isinstance(payload, dict) or not stage3b_preflight_admissible_status(
            payload,
            allow_durability_blocked=allow_durability_blocked,
        ):
            continue

        authoritative = payload.get("authoritative_working_ledger")
        if not isinstance(authoritative, dict):
            continue
        ledger_path = _safe_relative_member(
            str(authoritative.get("path", "")).strip()
        )
        if "/" in ledger_path:
            raise ValueError(
                "descriptive-root authoritative Stage 3B ledger must be "
                f"root-level: {ledger_path!r}"
            )
        if ledger_path not in manifest_names:
            raise ValueError(
                "descriptive-root authoritative Stage 3B ledger is not "
                f"manifested: {ledger_path}"
            )
        if ledger_path not in names:
            raise ValueError(
                "descriptive-root authoritative Stage 3B ledger is missing: "
                + ledger_path
            )
        expected_sha = str(authoritative.get("sha256", "")).strip()
        if expected_sha and sha256_bytes(archive.read(ledger_path)) != expected_sha:
            raise ValueError(
                "descriptive-root authoritative Stage 3B ledger hash "
                f"mismatch: {ledger_path}"
            )
        candidates.append((status_path, ledger_path))

    if not candidates:
        return None
    if len(candidates) > 1:
        raise ValueError(
            "Stage 3B checkpoint has multiple terminal descriptive-root "
            "status/ledger candidates: "
            + ", ".join(status for status, _ in candidates)
        )

    status_path, ledger_path = candidates[0]
    return {
        "topology": "MANIFESTED_DESCRIPTIVE_ROOT",
        "prefix": "",
        "manifest_path": "manifest.json",
        "status_path": status_path,
        "ledger_path": ledger_path,
    }


def resolve_stage3b_parent_layout(
    archive: zipfile.ZipFile,
    *,
    allow_durability_preflight_blocked: bool = False,
) -> dict[str, str]:
    names = {
        name for name in archive.namelist()
        if name and not name.endswith("/")
    }

    current_complete = CURRENT_STAGE3B_PARENT_MEMBERS.issubset(
        names
    )

    legacy_candidates: list[str] = []
    prefixes = {
        name.split("/", 1)[0]
        for name in names
        if "/" in name
    }
    for prefix in sorted(prefixes):
        required = {
            f"{prefix}/{name}"
            for name in LEGACY_STAGE3B_PARENT_MEMBERS
        }
        if required.issubset(names):
            legacy_candidates.append(prefix)

    descriptive = _descriptive_root_layout(
        archive,
        names,
        allow_durability_blocked=allow_durability_preflight_blocked,
    )

    resolved_count = (
        int(current_complete)
        + int(bool(legacy_candidates))
        + int(descriptive is not None)
    )
    if resolved_count > 1:
        raise ValueError(
            "Stage 3B checkpoint has ambiguous mixed current/legacy/"
            "descriptive parent layouts"
        )
    if len(legacy_candidates) > 1:
        raise ValueError(
            "Stage 3B checkpoint has multiple legacy parent directories: "
            + ", ".join(legacy_candidates)
        )

    if current_complete:
        return {
            "topology": "CURRENT_ROOT",
            "prefix": "",
            "manifest_path": "checkpoint-manifest.json",
            "status_path": "stage3b-status.json",
            "ledger_path": "stage3b-working-ledger.csv",
        }

    if len(legacy_candidates) == 1:
        prefix = legacy_candidates[0]
        outside = sorted(
            name
            for name in names
            if not name.startswith(prefix + "/")
        )
        if outside:
            raise ValueError(
                "legacy Stage 3B checkpoint must contain exactly one "
                "containing directory; outside members: "
                + ", ".join(outside[:10])
            )
        return {
            "topology": "LEGACY_SINGLE_DIRECTORY",
            "prefix": prefix + "/",
            "manifest_path": f"{prefix}/manifest.json",
            "status_path": f"{prefix}/stage3b-status.json",
            "ledger_path": f"{prefix}/stage3b-ledger.csv",
        }

    if descriptive is not None:
        return descriptive

    raise ValueError(
        "Stage 3B checkpoint does not match the current root layout, "
        "the supported single-directory legacy layout, or a manifested "
        "descriptive-root Stage 3B layout"
    )

def validate_checkpoint_manifest(
    archive: zipfile.ZipFile,
    layout: dict[str, str],
) -> dict[str, Any]:
    names = set(archive.namelist())
    manifest_path = layout["manifest_path"]
    if manifest_path not in names:
        raise ValueError(
            "Stage 3B checkpoint is missing "
            + manifest_path
        )

    manifest = json.loads(archive.read(manifest_path))
    records = _manifest_records(manifest)

    defects: list[dict[str, Any]] = []
    for item in records:
        logical_name = _safe_relative_member(
            str(item.get("name", ""))
        )
        if logical_name in {
            "checkpoint-manifest.json",
            "manifest.json",
        }:
            continue
        member_name = layout["prefix"] + logical_name
        if member_name not in names:
            defects.append(
                {
                    "reason": "MISSING_MEMBER",
                    "name": logical_name,
                }
            )
            continue
        data = archive.read(member_name)
        expected_sha = item.get("sha256")
        expected_size = item.get(
            "bytes",
            item.get("size_bytes", item.get("size")),
        )
        if expected_sha and sha256_bytes(data) != expected_sha:
            defects.append(
                {
                    "reason": "HASH_MISMATCH",
                    "name": logical_name,
                }
            )
        if (
            expected_size is not None
            and len(data) != int(expected_size)
        ):
            defects.append(
                {
                    "reason": "SIZE_MISMATCH",
                    "name": logical_name,
                }
            )
    if defects:
        raise ValueError(
            "Stage 3B checkpoint manifest validation failed: "
            + json.dumps(defects[:10], sort_keys=True)
        )
    return manifest


def normalize_site(value: str) -> str:
    folded = (value or "").strip().upper()
    return {
        "HOME": "SOURCE_PROGRAM_HOME",
        "SOURCE_PROGRAM_HOME": "SOURCE_PROGRAM_HOME",
        "AWAY": "OPPONENT_HOME",
        "OPPONENT_HOME": "OPPONENT_HOME",
        "NEUTRAL": "NEUTRAL",
        "N": "NEUTRAL",
    }.get(folded, folded)


def season_start(value: str) -> str:
    match = re.match(r"^(\d{4})-", (value or "").strip())
    return match.group(1) if match else (value or "").strip()


def _first_parent_value(row: dict[str, str], *fields: str) -> str:
    for field in fields:
        value = row.get(field, "").strip()
        if value:
            return value
    return ""


def accepted_structured_points(row: dict[str, str]) -> tuple[str, str] | None:
    """Read the accepted points_for/points_against pair, including explicit blanks.

    Captured and literal source scores are provenance, not accepted corrections.
    Presence of the accepted schema (not truthiness of its values) controls.
    """
    fields = ("points_for", "points_against")
    present = [field in row for field in fields]
    if not any(present):
        return None
    if not all(present):
        raise ValueError("incomplete accepted structured score schema")
    pair = tuple(row[field].strip() for field in fields)
    for field, value in zip(("team_score", "opponent_score"), pair):
        if row.get(field, "").strip() and row[field].strip() != value:
            raise ValueError("conflicting accepted structured and canonical score fields")
    return pair


def accepted_played_result(row: dict[str, str]) -> str:
    if accepted_structured_points(row) is not None and "result" in row:
        accepted = row["result"].strip()
        for field in ("played_result", "on_court_result"):
            if row.get(field, "").strip() and row[field].strip() != accepted:
                raise ValueError("conflicting accepted result fields")
        return accepted
    return _first_parent_value(
        row, "played_result", "on_court_result", "source_result", "result"
    )


def accepted_structured_source_locator(row: dict[str, str]) -> str:
    """Source-line references are locators, not literal text or PDF pages."""
    if accepted_structured_points(row) is None:
        return ""
    url, line = row.get("source_url", ""), row.get("source_line", "")
    return f"{url} (source line {line})" if url and line else url


def accepted_structured_source_note(row: dict[str, str]) -> str:
    """Retain original structured evidence as named literal fields; invent no raw row."""
    if accepted_structured_points(row) is None:
        return ""
    fields = (
        "source_url", "source_line", "source_date", "source_opponent",
        "source_result", "source_score", "source_overtime_marker", "source_note",
        "captured_game_date", "captured_points_for", "captured_points_against",
        "captured_game_type", "correction_fields", "accepted_event_note",
        "site_resolution_method", "site_evidence", "home_venue_resolution_method",
        "home_venue_evidence", "neutral_venue_resolution_method", "neutral_venue_evidence",
        "stage3b_site_research_basis", "stage3b_research_status",
    )
    evidence = {field: row[field] for field in fields if row.get(field, "") != ""}
    return ("Accepted structured source evidence: " +
            json.dumps(evidence, sort_keys=True, ensure_ascii=False)) if evidence else ""


def first_literal(row: dict[str, str], *fields: str) -> str:
    """Return the first populated literal field without normalizing its bytes."""

    for field in fields:
        value = row.get(field)
        if value is not None and value != "":
            return value
    return ""


def project_game_id(row: dict[str, str]) -> str:
    """Project one accepted stable game ID across Research/Stage 4 namespaces."""

    for field in ("source_game_id", "research_game_id"):
        value = str(row.get(field, "") or "").strip()
        if value:
            return value
    return ""


def project_season_label(value: str) -> str:
    """Project accepted season labels into the six-file YYYY-YYYY form."""

    label = (value or "").strip()
    if not label:
        return ""

    full = re.fullmatch(r"(\d{4})-(\d{4})", label)
    compact = re.fullmatch(r"(\d{4})-(\d{2})", label)
    if full:
        start = int(full.group(1))
        end = int(full.group(2))
        if end != start + 1:
            raise ValueError(
                f"inconsistent full season_label {label!r}; expected "
                f"{start:04d}-{start + 1:04d}"
            )
        return label
    if compact:
        start = int(compact.group(1))
        suffix = int(compact.group(2))
        expected_suffix = (start + 1) % 100
        if suffix != expected_suffix:
            raise ValueError(
                f"inconsistent compact season_label {label!r}; expected "
                f"{start:04d}-{expected_suffix:02d}"
            )
        return f"{start:04d}-{start + 1:04d}"

    raise ValueError(
        f"unsupported season_label {label!r}; expected YYYY-YY or YYYY-YYYY"
    )


def _legacy_research_topology(row: dict[str, str]) -> bool:
    """Return whether a row uses the accepted legacy Research ledger shape."""

    return (
        bool(row.get("research_game_id", "").strip())
        and bool(row.get("season", "").strip())
        and not row.get("season_label", "").strip()
        and not row.get("source_program_key", "").strip()
    )


def _administrative_representation_note(
    row: dict[str, str],
    *,
    source_status: str,
    target_status: str,
    retained: bool = False,
) -> str:
    played = _first_parent_value(
        row, "played_result", "on_court_result", "source_result", "result"
    )
    team = _first_parent_value(
        row, "team_score", "new_mexico_points", "air_force_points", "wagner_points", "dayton_score", "score_for",
        "source_points_for"
    )
    opponent = _first_parent_value(
        row, "opponent_score", "opponent_points", "score_against",
        "source_points_against"
    )
    score = f" and score={team}-{opponent}" if team and opponent else ""
    action = "retained" if retained else f"projected to {target_status}"
    return (
        "Stage 4 representation normalization: accepted legacy "
        f"administrative_status {source_status} {action}; "
        f"on-court played_result={played or '[blank]'}{score} unchanged."
    )


def project_administrative_status(
    row: dict[str, str],
) -> tuple[str, str]:
    """Project accepted legacy administrative vocabulary without changing play."""

    status = row.get("administrative_status", "").strip()
    note = row.get("administrative_note", "").strip()
    # The explicit opponent-forfeit vocabulary records a later award, not the
    # on-court result. Require the original literal and exact award/play note.
    if status == "OPPONENT_FORFEIT":
        score = row.get("source_score", "").strip()
        team = row.get("team_score", "").strip()
        opp = row.get("opponent_score", "").strip()
        literal = row.get("raw_text", "").strip()
        expected_note = (
            f"Institutional {score.replace('-', '–')} W is later award; "
            f"played result L {team}–{opp}."
        )
        if (row.get("source_result") == "W" and row.get("played_result") == "L"
                and re.fullmatch(r"\d{1,3}-\d{1,3}", score)
                and team.isdigit() and opp.isdigit() and int(team) < int(opp)
                and int(score.split("-")[0]) > int(score.split("-")[1])
                and literal == row.get("raw_source_row", "").strip()
                and literal.endswith(" W " + score)
                and note == expected_note):
            provenance = _administrative_representation_note(
                row, source_status=status, target_status="FORFEIT"
            )
            return "FORFEIT", f"{note} {provenance}"
        return status, note
    target = {
        "FORFEIT_LOSS": "FORFEIT",
        "FORFEIT_WIN": "FORFEIT",
        "FORFEITED_AFTER_PLAY": "FORFEIT",
        "LATER_FORFEITED": "FORFEIT",
        "ADMIN_FORFEIT_BY_SOURCE_PROGRAM": "FORFEIT",
        "ADMIN_FORFEIT_TO_SOURCE_PROGRAM": "FORFEIT",
        "VACATED": "VACATED_GAME",
    }.get(status)
    if target is not None:
        provenance = _administrative_representation_note(
            row, source_status=status, target_status=target
        )
        return target, f"{note} {provenance}".strip()

    if (
        status == "VACATED_WIN"
        and not note
        and _legacy_research_topology(row)
    ):
        return status, _administrative_representation_note(
            row,
            source_status=status,
            target_status=status,
            retained=True,
        )

    return status, note


def normalize_game_type(value: str) -> str:
    folded = (value or "").strip().upper()
    return {
        "NCAA": "NCAA_TOURNAMENT",
        "NCAA_TOURNAMENT": "NCAA_TOURNAMENT",
        "REGULAR": "REGULAR_SEASON",
        "REGULAR_SEASON": "REGULAR_SEASON",
        "CONFERENCE_TOURNAMENT": "CONFERENCE_TOURNAMENT",
        "NIT": "NIT",
        "CIT": "POSTSEASON",
        "CBI": "POSTSEASON",
        "POSTSEASON": "POSTSEASON",
        "OTHER_POSTSEASON": "POSTSEASON",
    }.get(folded, folded)


POSTSEASON_SUBTYPE_COMPATIBILITY = {
    "CONFERENCE_TOURNAMENT": "CONFERENCE_TOURNAMENT",
    "NIT": "NIT",
    "NCAA": "NCAA_TOURNAMENT",
    "NCAA_TOURNAMENT": "NCAA_TOURNAMENT",
    "CIT": "POSTSEASON",
    "CBI": "POSTSEASON",
}
_POSTSEASON_GAME_TYPES = {
    "POSTSEASON",
    "CONFERENCE_TOURNAMENT",
    "NIT",
    "NCAA_TOURNAMENT",
}


def effective_parent_game_type(row: dict[str, str]) -> str:
    """Resolve accepted current/legacy game-type authority without inference.

    A supported legacy ``postseason_type`` may refine only a generic
    ``POSTSEASON`` umbrella. Specific current-schema or legacy game types retain
    precedence when compatible. Contradictory accepted authorities fail closed.
    """

    curated_raw = row.get("curated_game_type", "").strip()
    game_raw = _first_parent_value(row, "game_type", "structured_game_type")
    curated = normalize_game_type(curated_raw) if curated_raw else ""
    game = normalize_game_type(game_raw) if game_raw else ""

    if curated and game and curated != game:
        compatible_generic_pair = (
            curated == "POSTSEASON" and game in _POSTSEASON_GAME_TYPES
        ) or (
            game == "POSTSEASON" and curated in _POSTSEASON_GAME_TYPES
        )
        if not compatible_generic_pair:
            raise ValueError(
                "CONTRADICTORY_ACCEPTED_GAME_TYPE: "
                f"curated_game_type={curated_raw!r} game_type={game_raw!r}"
            )

    postseason_raw = row.get("postseason_type", "").strip()
    subtype = ""
    if postseason_raw:
        key = postseason_raw.upper()
        if key not in POSTSEASON_SUBTYPE_COMPATIBILITY:
            raise ValueError(
                "UNSUPPORTED_ACCEPTED_POSTSEASON_TYPE: " + postseason_raw
            )
        subtype = POSTSEASON_SUBTYPE_COMPATIBILITY[key]
        for authority_name, authority in (
            ("curated_game_type", curated),
            ("game_type", game),
        ):
            if not authority or authority == "POSTSEASON":
                continue
            if authority != subtype:
                raise ValueError(
                    "CONTRADICTORY_ACCEPTED_POSTSEASON_TYPE: "
                    f"{authority_name}={authority!r} "
                    f"postseason_type={postseason_raw!r}"
                )

    if curated and curated != "POSTSEASON":
        return curated
    if game and game != "POSTSEASON":
        return game

    if subtype:
        if curated == "POSTSEASON" or game == "POSTSEASON":
            if (
                row.get("top_level_classification", "").strip()
                == "OUTSIDE_ACCEPTED_TOP_LEVEL_SCOPE"
            ):
                return "POSTSEASON"
            return subtype
        raise ValueError(
            "POSTSEASON_SUBTYPE_WITHOUT_ACCEPTED_POSTSEASON_UMBRELLA: "
            + postseason_raw
        )

    return curated or game


def explicit_opponent_home_site(row: dict[str, str]) -> tuple[str, str, str] | None:
    """Parse exact literal 'building | city, state' opponent-home source evidence.

    This is source-text representation, not venue archaeology or registry matching.
    Parenthesized shorthand and unsupported localities fail closed.
    """
    site = _first_parent_value(
        row, "curated_site_type", "stage3b_site_type",
        "stage3a_final_site_type", "stage3a_final_han", "site_type",
    )
    if normalize_site(site) != "OPPONENT_HOME":
        return None
    literal = row.get("source_venue_name", "").strip()
    if literal.count(" | ") != 1:
        return None
    building, location = (part.strip() for part in literal.split(" | ", 1))
    if not building or building.startswith("(") or not location:
        return None
    location = location.split(" / ", 1)[0].strip()
    match = re.fullmatch(r"([A-Za-z][A-Za-z .'-]*),\s*([A-Za-z. ]+)", location)
    if not match:
        return None
    city, state_literal = match.groups()
    states = {
        "Pa.": "PA", "Mich.": "MI", "N.J.": "NJ",
        "Ind.": "IN", "Wis.": "WI", "R.I.": "RI",
        "Conn.": "CT", "D.C.": "DC", "Neb.": "NE",
        "Ohio": "OH", "N.Y.": "NY", "Ill.": "IL",
    }
    state = states.get(state_literal.strip())
    if not state:
        return None
    return building, city.strip(), state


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


def expected_parent_values(row: dict[str, str]) -> dict[str, str]:
    stage3b_status = row.get("stage3b_status", "").strip()
    stage3b_payload_present = any(
        row.get(field, "").strip()
        for field in (
            "stage3b_physical_venue_name",
            "stage3b_curated_venue_name",
            "stage3b_venue_city",
            "stage3b_site_city",
            "stage3b_city",
            "stage3b_venue_state",
            "stage3b_site_state",
            "stage3b_state",
            "stage3b_venue_country",
            "stage3b_site_country",
            "stage3b_country",
            "stage3b_current_main_venue_key",
            "stage3b_curated_venue_key",
            "stage3a_final_venue_name",
            "stage3a_final_city",
            "stage3a_final_state",
            "accepted_venue_name",
            "accepted_city",
            "accepted_state",
            "accepted_venue_key",
        )
    )
    stage3b_active = (
        stage3b_status != "NOT_APPLICABLE_REGULAR_SEASON"
        and (bool(stage3b_status) or stage3b_payload_present)
    )

    site = _first_parent_value(
        row,
        "stage3b_site_type",
        "stage3a_final_site_type",
        "stage3a_final_han",
        "curated_site_type",
        "site_type",
    )
    if stage3b_active:
        venue = _first_parent_value(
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
        city = _first_parent_value(
            row,
            "stage3b_venue_city",
            "stage3b_site_city",
            "stage3b_city",
            "stage3a_final_venue_city",
            "stage3a_final_city",
            "accepted_city",
            "curated_venue_city",
            "curated_city",
            "stage3a_site_city",
            "stage3a2_venue_city",
            "stage3a3_venue_city",
            "city",
            "venue_city",
        )
        state = _first_parent_value(
            row,
            "stage3b_venue_state",
            "stage3b_site_state",
            "stage3b_state",
            "stage3a_final_venue_state",
            "stage3a_final_state",
            "accepted_state",
            "curated_venue_state",
            "curated_state",
            "stage3a_site_state",
            "stage3a2_venue_state",
            "stage3a3_venue_state",
            "state",
            "venue_state",
        )
        venue_key = _first_parent_value(
            row,
            "stage3b_current_main_venue_key",
            "stage3b_curated_venue_key",
            "stage3a_final_current_main_venue_key",
            "accepted_venue_key",
            "stage3a_curated_venue_key",
        )
    else:
        venue = _first_parent_value(
            row,
            "stage3a_final_physical_venue_name",
            "stage3a_final_venue_name",
            "accepted_venue_name",
            "stage3a_curated_venue_name",
            "stage3a2_physical_venue_name",
            "stage3a3_physical_venue_name",
            "curated_venue_name",
            "venue_name",
        )
        city = _first_parent_value(
            row,
            "stage3a_final_venue_city",
            "stage3a_final_city",
            "accepted_city",
            "curated_venue_city",
            "curated_city",
            "stage3a_site_city",
            "stage3a2_venue_city",
            "stage3a3_venue_city",
            "city",
            "venue_city",
        )
        state = _first_parent_value(
            row,
            "stage3a_final_venue_state",
            "stage3a_final_state",
            "accepted_state",
            "curated_venue_state",
            "curated_state",
            "stage3a_site_state",
            "stage3a2_venue_state",
            "stage3a3_venue_state",
            "state",
            "venue_state",
        )
        venue_key = _first_parent_value(
            row,
            "stage3a_final_current_main_venue_key",
            "accepted_venue_key",
            "stage3a_curated_venue_key",
            "stage3a2_current_main_venue_key",
            "stage3a3_current_main_venue_key",
        )

    parsed_source_site = explicit_opponent_home_site(row)
    original_venue_present = bool(venue.strip())
    if parsed_source_site:
        venue = venue or parsed_source_site[0]
        city = city or parsed_source_site[1]
        state = state or parsed_source_site[2]

    expected = {
        "source_program_key": row.get("source_program_key", "").strip(),
        "season_start": season_start(_first_parent_value(row, "season_label", "season")),
        "game_date": row.get("game_date", "").strip() or accepted_source_date_iso(row),
        "normalized_opponent_key": _first_parent_value(
            row,
            "opponent_program_key",
            "stage2_opponent_key",
            "normalized_opponent_key",
            "opponent_key",
            "canonical_opponent_key",
        ),
        "team_score": _first_parent_value(
            row, "team_score", "new_mexico_points", "air_force_points", "wagner_points", "dayton_score", "score_for", "source_points_for", "source_score_for"
        ),
        "opponent_score": _first_parent_value(row, "opponent_score", "opponent_points", "score_against", "source_points_against", "source_score_against"),
        "played_result": _first_parent_value(
            row, "played_result", "on_court_result", "source_result", "result"
        ),
        "overtime_periods": _project_overtime(
            _first_parent_value(row, "overtime_periods", "overtime", "source_overtime_token", "overtime_text")
        ),
        "curated_site_type": normalize_site(site),
        "source_venue_name": _first_parent_value(
            row, "source_venue_name", "source_venue_token"
        ),
        "venue_present": "1" if venue.strip() else "0",
        "venue_key": venue_key,
        "city": city.strip(),
        "state": state.strip(),
        "country": _first_parent_value(
            row, "stage3b_venue_country", "stage3b_site_country", "stage3b_country",
            "curated_venue_country", "country", "venue_country"
        ),
        "curated_game_type": effective_parent_game_type(row),
        "raw_text": first_literal(row, "raw_text", "source_raw_text", "source_entry_literal", "source_raw_line", "source_result_text", "guide_literal_row", "source_literal_line", "literal_source_line", "raw_source_row", "literal_source"),
    }
    pair = accepted_structured_points(row)
    if pair is not None:
        expected["team_score"], expected["opponent_score"] = pair
        expected["played_result"] = accepted_played_result(row)
        locator = accepted_structured_source_locator(row)
        if locator:
            expected["source_page"] = _first_parent_value(
                row, "source_page", "source_pdf_page", "primary_source_pdf_page", "source_locator"
            ) or locator
    if row.get("source_event_context", "").strip() or row.get("event", "").strip():
        expected["event_or_tournament"] = _first_parent_value(
            row, "event_or_tournament", "stage3b_event_or_tournament",
            "stage3b_event_name", "stage3a3_event_name", "source_postseason_text", "source_event_context", "event"
        )
    expected["administrative_status"], expected["administrative_note"] = (
        project_administrative_status(row)
    )
    source_opponent_label = _first_parent_value(
        row,
        "source_opponent_label",
        "source_opponent_text",
        "source_opponent_field",
        "source_opponent_literal",
    )
    if source_opponent_label:
        expected["source_opponent_label"] = source_opponent_label
    if parsed_source_site and not original_venue_present:
        # Guard the exact source building, not just venue presence.
        expected["curated_venue_name"] = parsed_source_site[0]
    return expected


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


def accepted_dotted_source_date_iso(row: dict[str, str]) -> str:
    """Project a literal, leading dotted month/day token within its recorded season."""
    token = row.get("source_date_token", "").strip()
    m = re.fullmatch(r"([NDJFMA])\.(\d{1,2})", token)
    if not m:
        return ""
    literals = [row.get(field, "") for field in ("source_literal_line", "literal_source_line")
                if row.get(field, "")]
    if not literals or len(set(literals)) != 1 or not re.match(
        r"^" + re.escape(token) + r"\s", literals[0]
    ):
        return ""
    try:
        from datetime import date
        start, end = map(int, project_season_label(
            _first_parent_value(row, "season_label", "season")
        ).split("-"))
        month = {"N": 11, "D": 12, "J": 1, "F": 2, "M": 3, "A": 4}[m.group(1)]
        return date(start if month >= 9 else end, month, int(m.group(2))).isoformat()
    except (ValueError, TypeError):
        return ""


def accepted_source_date_iso(row: dict[str, str]) -> str:
    """Project only an exact m/d/yy source date within its recorded season.

    The explicit source year must match exactly one season year. This refuses
    geographic, source-order, century, or seasonal-date inference.
    """
    # Legacy institutional ledgers may carry a researched exact ISO date
    # together with the original month/day token and its explicit accepted
    # evidence status. Project only when all three independently agree with
    # the recorded season. Never invent a date from season order.
    institutional_iso = row.get("source_game_date", "").strip()
    if institutional_iso:
        from datetime import date
        try:
            value = date.fromisoformat(institutional_iso)
            assert value.isoformat() == institutional_iso
            season = project_season_label(
                _first_parent_value(row, "season_label", "season")
            )
            start, end = (int(x) for x in season.split("-"))
            expected_year = start if value.month >= 9 else end
            assert value.year == expected_year
            token = row.get("source_date_token", "").strip().upper()
            m = re.fullmatch(r"([NDJFMA])(\d{1,2})", token)
            assert m is not None
            months = {"N": 11, "D": 12, "J": 1, "F": 2, "M": 3, "A": 4}
            assert (value.month, value.day) == (
                months[m.group(1)], int(m.group(2))
            )
            assert row.get("date_evidence_status", "").strip() == (
                "EXACT_DATE_FROM_SOURCE_TOKEN"
            )
            return institutional_iso
        except (AssertionError, ValueError, TypeError):
            return ""

    raw = row.get("source_date", "").strip()
    if not raw:
        return accepted_dotted_source_date_iso(row)
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{2})", raw)
    if not m:
        return ""
    try:
        mm, dd, yy = (int(x) for x in m.groups())
        season = project_season_label(_first_parent_value(row, "season_label", "season"))
        start, end = (int(x) for x in season.split("-"))
        eligible_years = [year for year in (start, end) if year % 100 == yy]
        if len(eligible_years) != 1:
            return ""
        from datetime import date
        return date(eligible_years[0], mm, dd).isoformat()
    except (ValueError, TypeError):
        return ""


def _legacy_score_orientation_equivalent(
    parent_row: dict[str, str],
    package_row: dict[str, str],
) -> bool:
    """Recognize only the accepted legacy score-orientation translation.

    The parent may carry an accepted score pair in legacy positional order.
    Stage 4 may orient that same unordered pair into package team/opponent
    columns only when the parent itself proves the older topology and preserves
    one unambiguous terminal literal pair plus the same accepted W/L result.
    Current-schema, ambiguous, changed-pair, or result-changing cases remain
    strict semantic mismatches.
    """

    if accepted_structured_points(parent_row) is not None:
        return False
    parent_team = _first_parent_value(
        parent_row, "team_score", "new_mexico_points", "air_force_points", "wagner_points", "dayton_score", "score_for", "source_points_for", "source_score_for"
    )
    parent_opponent = _first_parent_value(
        parent_row, "opponent_score", "opponent_points", "score_against", "source_points_against", "source_score_against"
    )
    parent_result = _first_parent_value(
        parent_row, "played_result", "on_court_result", "source_result", "result"
    ).upper()
    package_team = package_row.get("team_score", "").strip()
    package_opponent = package_row.get("opponent_score", "").strip()
    package_result = package_row.get("played_result", "").strip().upper()

    if not all(
        value.isdigit()
        for value in (parent_team, parent_opponent, package_team, package_opponent)
    ):
        return False
    if parent_result not in {"W", "L"} or package_result != parent_result:
        return False
    if _score_result_consistent(
        int(parent_team), int(parent_opponent), parent_result
    ):
        return False

    legacy_topology = _legacy_research_topology(parent_row)
    if not legacy_topology:
        return False

    raw_text = first_literal(parent_row, "raw_text", "source_raw_text", "source_entry_literal", "source_raw_line")
    literal = _LEGACY_LITERAL_SCORE_RESULT_RE.search(raw_text)
    literal_pairs = [
        (int(match.group("a")), int(match.group("b")))
        for match in _LEGACY_LITERAL_SCORE_PAIR_RE.finditer(raw_text)
    ]
    parent_pair = sorted((int(parent_team), int(parent_opponent)))
    package_pair = sorted((int(package_team), int(package_opponent)))
    if (
        literal is None
        or literal.group("result").upper() != parent_result
        or sorted(
            (int(literal.group("a")), int(literal.group("b")))
        ) != parent_pair
        or len(literal_pairs) != 1
        or sorted(literal_pairs[0]) != parent_pair
        or package_pair != parent_pair
    ):
        return False

    return _score_result_consistent(
        int(package_team), int(package_opponent), package_result
    )


def _normalized_venue_name(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", (value or "").casefold())


def _package_venue_matches_parent_key(
    package_row: dict[str, str],
    expected_venue_key: str,
    venue_rows_by_key: dict[str, list[dict[str, str]]],
    venue_rows: list[dict[str, str]],
) -> bool:
    candidates = venue_rows_by_key.get(expected_venue_key, [])
    try:
        venue_row = select_physical_venue_relationship(
            candidates, game_date=package_row.get("game_date", "").strip(),
            site_type=package_row.get("curated_site_type", "").strip(),
            season_label=package_row.get("season_label", "").strip(),
        )
    except ValueError:
        return False
    package_name = _normalized_venue_name(
        package_row.get("curated_venue_name", "")
    )
    accepted_names = {
        _normalized_venue_name(name)
        for name in (
            [venue_row.get("canonical_name", "").strip()]
            + [
                alias.strip()
                for alias in venue_row.get("aliases", "").split(";")
            ]
        )
        if name.strip()
    }
    if not package_name or package_name not in accepted_names:
        return False

    locality_conflict = False
    for game_field, venue_field in (("city", "city"), ("state", "state")):
        game_value = package_row.get(game_field, "").strip()
        venue_value = venue_row.get(venue_field, "").strip()
        if (
            game_value
            and venue_value
            and game_value.casefold() != venue_value.casefold()
        ):
            locality_conflict = True
            break

    if not locality_conflict:
        return True

    # A game may preserve an accepted locality label that differs from the
    # canonical locality stored for the same physical venue. Venue-key
    # identity is ambiguous only when another same-name venue row is
    # compatible with the accepted game locality. The game city/state fields
    # are compared separately against the Stage 3B parent and remain strict.
    package_city = package_row.get("city", "").strip()
    package_state = package_row.get("state", "").strip()
    for other in venue_rows:
        other_key = other.get("venue_key", "").strip()
        if not other_key or other_key == expected_venue_key:
            continue
        other_names = {
            _normalized_venue_name(name)
            for name in (
                [other.get("canonical_name", "").strip()]
                + [
                    alias.strip()
                    for alias in other.get("aliases", "").split(";")
                ]
            )
            if name.strip()
        }
        if package_name not in other_names:
            continue

        other_city = other.get("city", "").strip()
        other_state = other.get("state", "").strip()
        city_matches = (
            not package_city
            or not other_city
            or package_city.casefold() == other_city.casefold()
        )
        state_matches = (
            not package_state
            or not other_state
            or package_state.casefold() == other_state.casefold()
        )
        if city_matches and state_matches:
            return False

    return True


def accepted_legacy_source_score_alias(row: dict[str, str]) -> tuple[str, str] | None:
    """Only an unambiguous, source-team-first accepted literal alias."""
    if accepted_structured_points(row) is not None:
        return None
    score = row.get("source_score", "").strip()
    literal = row.get("raw_text", "").strip()
    result = row.get("played_result", "").strip()
    match = re.fullmatch(r"(\d{1,3})-(\d{1,3})", score)
    if (not match or row.get("source_score_raw", "").strip()
            or row.get("source_line_raw", "").strip()
            or not row.get("research_game_id", "").strip()
            or not row.get("source_citation", "").strip()
            or row.get("game_inclusion") != "INCLUDED"
            or row.get("game_universe_state") != "IDENTIFIED_COMPETITIVE_GAME"
            or row.get("source_result") != result
            or row.get("administrative_status", "").strip()
            or not literal or literal != row.get("raw_source_row", "").strip()
            or not literal.endswith(" " + result + " " + score)
            or len(re.findall(r"(?<!\d)\d{1,3}\s*-\s*\d{1,3}(?!\d)", literal)) != 1):
        return None
    if any(row.get(field, "").strip() for field in (
        "team_score", "opponent_score", "new_mexico_points", "air_force_points",
        "wagner_points", "dayton_score", "score_for", "score_against",
        "opponent_points", "source_points_for", "source_points_against",
        "source_score_for", "source_score_against",
    )):
        return None
    if not _score_result_consistent(int(match[1]), int(match[2]), result):
        return None
    return score, literal


def accepted_contested_neutral_locality(row: dict[str, str]) -> tuple[str, str, str] | None:
    """Read an exact terminal unresolved-neutral locality, never choose a city."""
    terminal = "RESEARCHED_UNRESOLVED_NEUTRAL_LOCATION"
    state = row.get("stage3a_final_venue_state", "").strip()
    basis = row.get("stage3a_site_research_basis", "").strip()
    detail = row.get("stage3a3_historical_notes", "").strip()
    if (normalize_site(row.get("stage3a_final_site_type", "")) != "NEUTRAL"
            or row.get("stage3a_final_disposition") != terminal
            or row.get("stage3a3_historical_status") != terminal
            or row.get("site_research_status") != terminal
            or row.get("stage3a_site_research_status") != "RESEARCHED_UNRESOLVED"
            or not re.fullmatch(r"[A-Z]{2}", state)
            or row.get("stage3a3_venue_state") != state
            or not basis or row.get("stage3a3_historical_evidence_basis") != basis
            or row.get("stage3a_final_research_basis") != basis
            or not detail or not re.search(r"\b(?:competing|conflicting)\b", detail, re.I)
            or row.get("site_research_basis") != basis + "; " + detail):
        return None
    if any(row.get(field, "").strip() for field in (
        "stage3b_venue_key", "stage3a_final_venue_key", "accepted_venue_key",
        "stage3b_physical_venue_name", "stage3b_curated_venue_name",
        "stage3a_final_physical_venue_name", "stage3a_final_venue_name",
        "accepted_venue_name", "stage3a_curated_venue_name",
        "stage3a2_physical_venue_name", "stage3a3_physical_venue_name",
        "curated_venue_name", "venue_name", "stage3b_venue_city",
        "stage3b_site_city", "stage3b_city", "curated_venue_city",
        "stage3a_final_venue_city", "stage3a_final_city", "accepted_city",
        "stage3a_site_city", "stage3a2_venue_city", "stage3a3_venue_city",
        "curated_city", "city", "venue_city",
    )):
        return None
    if any(row.get(field, "").strip() not in ("", state) for field in (
        "stage3b_venue_state", "stage3b_site_state", "stage3b_state",
        "curated_venue_state", "stage3a_final_state", "accepted_state",
        "stage3a_site_state", "stage3a2_venue_state", "curated_state",
        "state", "venue_state",
    )):
        return None
    if row.get("stage3b_site_type", "").strip() not in ("", "NEUTRAL"):
        return None
    return state, basis, detail


def accepted_documented_neutral_partial_locality(row: dict[str, str]) -> tuple[str, str, str] | None:
    """Recognize terminal historical neutral state-only evidence in compact ledgers.

    The normalized pair stays blank; the exact state and accepted evidence must
    survive in notes. This is not authority to resolve a city or waive site gates.
    """
    state = row.get("stage3a_final_venue_state", "").strip()
    detail = row.get("venue_evidence_basis", "").strip()
    basis = row.get("stage3a_site_research_basis", "").strip()
    season = _first_parent_value(row, "season_label", "season")
    if (row.get("stage3a_population") != "REGULAR_SEASON"
            or effective_parent_game_type(row) != "REGULAR_SEASON"
            or normalize_site(row.get("site_type", "")) != "NEUTRAL"
            or not season[:4].isdigit() or int(season[:4]) > 1995
            or row.get("venue_resolution_status") != "RESEARCHED_UNRESOLVED_HISTORICAL_LOCALITY"
            or row.get("stage3a_site_research_status") != "RESEARCHED_UNRESOLVED"
            or state not in "AL AK AZ AR CA CO CT DE DC FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY".split()
            or row.get("venue_state", "").strip() != state
            or row.get("venue_country", "").strip().upper() not in {"US", "USA"}
            or not detail or basis != detail + " | Bounded Stage 3A-3 research completed; remaining locality or modern building fact not established."):
        return None
    if any(normalize_site(row[field]) != "NEUTRAL" for field in (
        "curated_site_type", "stage3b_site_type", "stage3a_final_site_type", "stage3a_final_han",
    ) if row.get(field, "").strip()):
        return None
    if any(row.get(field, "").strip() for field in (
        "venue_key", "stage3b_venue_key", "stage3a_final_venue_key", "accepted_venue_key",
        "stage3b_physical_venue_name", "stage3b_curated_venue_name",
        "stage3a_final_physical_venue_name", "stage3a_final_venue_name",
        "accepted_venue_name", "stage3a_curated_venue_name",
        "stage3a2_physical_venue_name", "stage3a3_physical_venue_name",
        "curated_venue_name", "venue_name", "stage3b_venue_city",
        "stage3b_site_city", "stage3b_city", "curated_venue_city",
        "stage3a_final_venue_city", "stage3a_final_city", "accepted_city",
        "stage3a_site_city", "stage3a2_venue_city", "stage3a3_venue_city",
        "curated_city", "city", "venue_city", "stage3b_site_research_status",
        "stage3b_postseason_han_status", "postseason_site_research_status",
    )):
        return None
    if any(row.get(field, "").strip() not in ("", state) for field in (
        "stage3b_venue_state", "stage3b_site_state", "stage3b_state",
        "curated_venue_state", "stage3a_final_state", "accepted_state",
        "stage3a_site_state", "stage3a2_venue_state", "stage3a3_venue_state", "curated_state", "state",
    )) or any(row.get(field, "").strip().upper() not in ("", "US", "USA") for field in (
        "stage3b_venue_country", "stage3b_site_country", "stage3b_country", "curated_venue_country", "country",
    )):
        return None
    return state, basis, detail


def documented_neutral_partial_locality_note(accepted: tuple[str, str, str]) -> str:
    state, basis, detail = accepted
    return (
        "Accepted incomplete US locality: state=" + repr(state)
        + "; municipality unresolved; source evidence=" + basis
        + "; accepted adjudication=" + detail
        + "; normalized city/state pair left blank without resolving history."
    )


def _accepted_legacy_literal_enrichment_equivalent(
    parent: dict[str, str], package: dict[str, str], field: str,
) -> bool:
    """Prove Stage 4 legacy source token enrichment without reopening history.

    The original accepted source token and whole raw line are immutable. A
    derived exact date or team/opponent score is admissible only when those
    literal tokens establish the values and accepted result unambiguously.
    """
    raw_line = parent.get("source_line_raw", "").strip()
    if field == "raw_text":
        return bool(raw_line and package.get("raw_text", "") == raw_line)
    if field == "game_date":
        token = parent.get("source_date_raw", "").strip()
        m = re.fullmatch(r"([NDJFMA])\s*(\d{1,2})", token.upper())
        if not m or not raw_line:
            return False
        try:
            season = project_season_label(_first_parent_value(parent, "season", "season_label"))
            a, b = [int(x) for x in season.split("-")]
            month = {"N": 11, "D": 12, "J": 1, "F": 2, "M": 3, "A": 4}[m.group(1)]
            day = int(m.group(2))
            import datetime as _datetime
            date_value = _datetime.date(a if month >= 9 else b, month, day).isoformat()
        except (ValueError, TypeError):
            return False
        return package.get("game_date", "") == date_value
    if field in {"team_score", "opponent_score"}:
        if accepted_structured_points(parent) is not None:
            return False
        raw_score = parent.get("source_score_raw", "").strip()
        alias = accepted_legacy_source_score_alias(parent)
        if alias:
            raw_score, raw_line = alias
        match = re.fullmatch(r"(\d{1,3})\s*-\s*(\d{1,3})(?:\s*\(ot\))?", raw_score, re.I)
        result = _first_parent_value(parent, "played_result", "on_court_result", "source_result", "result").upper()
        if (not match or not raw_line or result not in {"W", "L", "T"}
            or package.get("played_result", "").strip().upper() != result):
            return False
        literal_hits = re.findall(
            r"\b" + re.escape(result) + r"\s+" + re.escape(raw_score) + r"(?=\s|$)",
            raw_line, re.I,
        )
        if len(literal_hits) != 1:
            return False
        a, b = map(int, match.groups())
        if result == "W" and a == b or result == "L" and a == b or result == "T" and a != b:
            return False
        school_score = max(a, b) if result == "W" else min(a, b) if result == "L" else a
        other_score = min(a, b) if result == "W" else max(a, b) if result == "L" else b
        return (package.get("team_score", "") == str(school_score)
            and package.get("opponent_score", "") == str(other_score))
    if field == "state":
        source_state = _first_parent_value(
            parent, "stage3b_venue_state", "stage3b_site_state", "stage3b_state",
            "stage3a_final_venue_state", "stage3a_final_state"
        )
        source_city = _first_parent_value(
            parent, "stage3b_venue_city", "stage3b_site_city", "stage3b_city",
            "stage3a_final_venue_city", "stage3a_final_city"
        )
        research_status = _first_parent_value(parent, "stage3a_site_research_status", "site_research_status")
        basis = _first_parent_value(parent, "stage3a_site_research_basis", "site_research_basis")
        notes = package.get("notes", "")
        documented = accepted_documented_neutral_partial_locality(parent)
        if documented:
            state, accepted_basis, _ = documented
            return bool(
                source_state == state and not source_city
                and package.get("city", "") == "" and package.get("state", "") == ""
                and package.get("curated_site_type") == "NEUTRAL"
                and package.get("curated_game_type") == "REGULAR_SEASON"
                and not package.get("curated_venue_name")
                and package.get("site_research_status") == "RESEARCHED_UNRESOLVED"
                and package.get("site_research_basis") == accepted_basis
                and documented_neutral_partial_locality_note(documented) in notes
            )
        neutral = accepted_contested_neutral_locality(parent)
        if neutral:
            state, accepted_basis, detail = neutral
            return bool(
                source_state == state and not source_city
                and package.get("city", "") == "" and package.get("state", "") == ""
                and package.get("curated_site_type") == "NEUTRAL"
                and not package.get("curated_venue_name")
                and package.get("site_research_status") == "RESEARCHED_UNRESOLVED"
                and package.get("site_research_basis") == accepted_basis
                and f"state={state!r}" in notes and accepted_basis in notes
                and "accepted adjudication=" + detail in notes
            )
        return bool(
            source_state and not source_city and research_status == "RESEARCHED_PARTIAL"
            and "city contested" in basis.casefold()
            and package.get("city", "") == "" and package.get("state", "") == ""
            and f"state={source_state!r}" in notes and basis in notes
        )
    return False


def accepted_stage3a_han_debt(row: dict[str, str]) -> tuple[str, str] | None:
    """Recognize the exact terminal Stage 3A H/A/N accounting vocabulary.

    None means unrelated vocabulary; an empty pair means an invalid shape.
    Preserve the accepted research basis verbatim and never infer a site.
    """
    if row.get("stage3a_site_research_status", "").strip().upper() != "RESEARCHED_UNRESOLVED_HAN":
        return None
    site = normalize_site(_first_parent_value(
        row, "curated_site_type", "stage3b_site_type", "stage3a_final_site_type",
        "stage3a_final_han", "site_type",
    ))
    basis = row.get("stage3a_site_research_basis", "").strip()
    venue = _first_parent_value(
        row, "stage3b_venue_key", "stage3a_final_venue_key", "accepted_venue_key",
        "stage3b_physical_venue_name", "stage3b_curated_venue_name",
        "stage3a_final_physical_venue_name", "stage3a_final_venue_name",
        "accepted_venue_name", "stage3a_curated_venue_name",
        "stage3a2_physical_venue_name", "stage3a3_physical_venue_name",
        "curated_venue_name", "venue_name",
    )
    if effective_parent_game_type(row) == "REGULAR_SEASON" and site == "UNKNOWN" and not venue and basis:
        return "RESEARCHED_UNRESOLVED", basis
    return "", ""


def compare_parent_semantics(
    parent_rows: list[dict[str, str]],
    package_rows: list[dict[str, str]],
    venue_rows: list[dict[str, str]],
    *,
    school_key: str = "",
) -> list[dict[str, str]]:
    parent = {
        project_game_id(r): r
        for r in parent_rows
    }
    package = {
        str(r.get("source_game_id") or "").strip(): r
        for r in package_rows
    }
    venue_rows_by_key: dict[str, list[dict[str, str]]] = defaultdict(list)
    for venue_row in venue_rows:
        key = venue_row.get("venue_key", "").strip()
        if key:
            venue_rows_by_key[key].append(venue_row)

    mismatches: list[dict[str, str]] = []
    for game_id in sorted(parent):
        if game_id not in package:
            continue
        expected = expected_parent_values(parent[game_id])
        if not expected["source_program_key"] and school_key:
            expected["source_program_key"] = school_key
        actual_row = package[game_id]
        actual = {
            "source_program_key": actual_row.get("source_program_key", "").strip(),
            "season_start": season_start(actual_row.get("season_label", "")),
            "game_date": actual_row.get("game_date", "").strip(),
            "source_opponent_label": actual_row.get(
                "source_opponent_label", ""
            ).strip(),
            "normalized_opponent_key": actual_row.get(
                "normalized_opponent_key", ""
            ).strip(),
            "team_score": actual_row.get("team_score", "").strip(),
            "opponent_score": actual_row.get("opponent_score", "").strip(),
            "played_result": actual_row.get("played_result", "").strip(),
            "curated_venue_name": actual_row.get("curated_venue_name", "").strip(),
            "source_venue_name": actual_row.get("source_venue_name", "").strip(),
            "overtime_periods": actual_row.get("overtime_periods", "").strip(),
            "curated_site_type": normalize_site(
                actual_row.get("curated_site_type", "")
            ),
            "venue_present": (
                "1" if actual_row.get("curated_venue_name", "").strip() else "0"
            ),
            "city": actual_row.get("city", "").strip(),
            "state": actual_row.get("state", "").strip(),
            "country": actual_row.get("country", "").strip(),
            "curated_game_type": actual_row.get(
                "curated_game_type", ""
            ).strip(),
            "raw_text": actual_row.get("raw_text", ""),
            "source_page": actual_row.get("source_page", "").strip(),
            "event_or_tournament": actual_row.get("event_or_tournament", "").strip(),
            "administrative_status": actual_row.get("administrative_status", "").strip(),
            "administrative_note": actual_row.get("administrative_note", ""),
        }
        structured_note = accepted_structured_source_note(parent[game_id])
        if structured_note and structured_note not in actual_row.get("notes", ""):
            mismatches.append({"source_game_id": game_id, "field": "structured_source_evidence",
                               "parent_value": structured_note, "package_value": actual_row.get("notes", "")})
        han_debt = accepted_stage3a_han_debt(parent[game_id])
        if han_debt is not None:
            if not all(han_debt):
                mismatches.append({"source_game_id": game_id, "field": "site_research_status",
                                   "parent_value": "invalid accepted H/A/N research accounting shape",
                                   "package_value": actual_row.get("site_research_status", "")})
            else:
                for field, value in zip(("site_research_status", "site_research_basis"), han_debt):
                    if actual_row.get(field, "").strip() != value:
                        mismatches.append({"source_game_id": game_id, "field": field,
                                           "parent_value": value, "package_value": actual_row.get(field, "")})
        locator = parent[game_id].get("source_locator", "").strip()
        if locator and (parent[game_id].get("raw_source_row") or parent[game_id].get("literal_source")):
            if locator != actual_row.get("source_page", "") and (
                "Accepted source locator: " + repr(locator) not in actual_row.get("notes", "")
            ):
                mismatches.append({"source_game_id": game_id, "field": "source_locator",
                                   "parent_value": locator, "package_value": actual_row.get("notes", "")})
        for field in expected:
            if field == "venue_key":
                if not expected[field]:
                    continue
                package_value = (
                    expected[field]
                    if _package_venue_matches_parent_key(
                        actual_row,
                        expected[field],
                        venue_rows_by_key,
                        venue_rows,
                    )
                    else ""
                )
            else:
                package_value = actual[field]

            if expected[field] != package_value:
                if (
                    field in {"team_score", "opponent_score"}
                    and _legacy_score_orientation_equivalent(
                        parent[game_id], actual_row
                    )
                ):
                    continue
                if not expected[field] and _accepted_legacy_literal_enrichment_equivalent(
                    parent[game_id], actual_row, field
                ):
                    continue
                if (field == "state" and _accepted_legacy_literal_enrichment_equivalent(
                    parent[game_id], actual_row, field
                )):
                    continue
                mismatches.append(
                    {
                        "source_game_id": game_id,
                        "field": field,
                        "parent_value": expected[field],
                        "package_value": package_value,
                    }
                )
    return mismatches

def compare_opponent_home_responsibility_accounting(
    package_rows: list[dict[str, str]],
    reconciled: dict[str, dict[str, str]],
) -> list[dict[str, str]]:
    """Independently guard package accounting for material sidecar-backed rows."""

    package = {
        str(row.get("source_game_id") or "").strip(): row
        for row in package_rows
        if str(row.get("source_game_id") or "").strip()
    }
    mismatches: list[dict[str, str]] = []
    for game_id, item in sorted(reconciled.items()):
        row = package.get(game_id)
        if row is None:
            continue
        if (
            normalize_game_type(row.get("curated_game_type", "")) != "REGULAR_SEASON"
            or normalize_site(row.get("curated_site_type", "")) != "OPPONENT_HOME"
        ):
            continue
        if (
            not row.get("source_venue_name", "").strip()
            or row.get("curated_venue_name", "").strip()
        ):
            continue
        expected_basis = str(item.get("basis", "") or "").strip()
        expected = {
            "site_research_status": "RESEARCHED_PARTIAL",
            "site_research_basis": expected_basis,
        }
        for field, value in expected.items():
            actual = row.get(field, "").strip()
            if actual != value:
                mismatches.append(
                    {
                        "source_game_id": game_id,
                        "field": field,
                        "parent_value": value,
                        "package_value": actual,
                    }
                )
    return mismatches


def current_d1_flag(value: str) -> bool | None:
    folded = (value or "").strip().casefold()
    if folded in TRUE_VALUES:
        return True
    if folded in FALSE_VALUES:
        return False
    return None


def generate_non_d1_scan(
    package_dir: Path,
) -> tuple[list[dict[str, str]], dict[str, Any]]:
    _, opponents = read_csv(package_dir / "opponents.csv")
    _, games = read_csv(package_dir / "source-games.csv")
    by_key: dict[str, list[dict[str, str]]] = defaultdict(list)
    invalid_flags: list[dict[str, str]] = []

    for row in opponents:
        key = row.get("canonical_opponent_key", "").strip()
        flag = current_d1_flag(row.get("current_d1", ""))
        if flag is None:
            invalid_flags.append(
                {
                    "source_opponent_label": row.get(
                        "source_opponent_label", ""
                    ),
                    "canonical_opponent_key": key,
                    "current_d1": row.get("current_d1", ""),
                }
            )
        elif flag is False:
            by_key[key].append(row)

    if invalid_flags:
        raise ValueError(
            "opponents.csv has non-boolean current_d1 classifications: "
            + json.dumps(invalid_flags[:10], sort_keys=True)
        )

    games_by_key: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in games:
        games_by_key[
            row.get("normalized_opponent_key", "").strip()
        ].append(row)

    rows: list[dict[str, str]] = []
    for key in sorted(by_key):
        mapping_rows = by_key[key]
        names = sorted(
            {
                r.get("canonical_opponent_name", "").strip()
                for r in mapping_rows
                if r.get("canonical_opponent_name", "").strip()
            }
        )
        if len(names) > 1:
            raise ValueError(
                f"NON_D1 key {key!r} has multiple canonical names: {names}"
            )
        game_rows = games_by_key.get(key, [])
        labels = sorted(
            {
                r.get("source_opponent_label", "").strip()
                for r in game_rows
                if r.get("source_opponent_label", "").strip()
            }
        )
        seasons = sorted(
            {
                r.get("season_label", "").strip()
                for r in game_rows
                if r.get("season_label", "").strip()
            }
        )
        display = names[0] if names else key
        folded_display = re.sub(
            r"[^a-z0-9]+", "", display.casefold()
        )
        differing = [
            label
            for label in labels
            if re.sub(r"[^a-z0-9]+", "", label.casefold())
            != folded_display
        ]
        note = (
            "Representative source label differs from canonical display."
            if differing
            else ""
        )
        rows.append(
            {
                "canonical_opponent_key": key,
                "canonical_opponent_name": display,
                "game_count": str(len(game_rows)),
                "first_season": seasons[0] if seasons else "",
                "last_season": seasons[-1] if seasons else "",
                "representative_source_labels": "; ".join(labels[:5]),
                "additional_source_label_count": str(
                    max(0, len(labels) - 5)
                ),
                "note": note,
            }
        )

    return rows, {
        "distinct_identities": len(rows),
        "games": sum(int(r["game_count"]) for r in rows),
    }


def render_non_d1_markdown(
    school_key: str,
    rows: list[dict[str, str]],
    summary: dict[str, Any],
) -> str:
    lines = [
        f"# {school_key} NON_D1 owner sanity scan",
        "",
        f"Distinct NON_D1 identities: {summary['distinct_identities']}",
        f"Games represented: {summary['games']}",
        "",
        "| Opponent | Key | Games | Seasons | Representative source labels | Note |",
        "| --- | --- | ---: | --- | --- | --- |",
    ]
    for row in rows:
        seasons = (
            row["first_season"]
            if row["first_season"] == row["last_season"]
            else f"{row['first_season']}–{row['last_season']}"
        )
        labels = row["representative_source_labels"]
        if row["additional_source_label_count"] != "0":
            labels += (
                f" (+{row['additional_source_label_count']} more)"
            )
        cells = [
            row["canonical_opponent_name"],
            row["canonical_opponent_key"],
            row["game_count"],
            seasons,
            labels,
            row["note"],
        ]
        cells = [
            cell.replace("|", "\\|").replace("\n", " ")
            for cell in cells
        ]
        lines.append("| " + " | ".join(cells) + " |")
    lines.extend(
        [
            "",
            (
                "Owner action: rapid sanity scan only. Flag only entries "
                "that appear misclassified or otherwise suspicious."
            ),
            "",
        ]
    )
    return "\n".join(lines)


def manifest_for_members(
    members: dict[str, bytes],
) -> dict[str, Any]:
    return {
        "files": [
            {
                "name": name,
                "bytes": len(data),
                "sha256": sha256_bytes(data),
            }
            for name, data in sorted(members.items())
        ]
    }



# Exact Boise State Stage 3B parent (checkpoint 0083), and source-locator audit
# checkpoint 0093. The historical package predecessor remains immutable.
BOISE_LOCATOR_PARENT_SHA256 = "78b7bd60c3f7f9632f4bd24751745ca09150a88dfe28f34845257bdb73ab75d0"
BOISE_LOCATOR_LEDGER_SHA256 = "8ec02f5e1db9ae5506434e2bc22d9142c110087fe18e2167899f3629d95891e1"
BOISE_LOCATOR_PACKAGE_SHA256 = "5de1b107352fff956176030f333d299dd5e707391c1ad8194c9c109592512e92"
BOISE_LOCATOR_SCAN_SHA256 = "8c72cfe6c81d86b29791e442d3b7a5b99b89e8c6a54bb3d51ea54d2981f9402f"
BOISE_LOCATOR_RESEARCH_BASE = "1c3bb7f1d3231c604c413ed75a4afc17b0388089"


def boise_source_locator_evidence(school_key, parent_sha, parent_rows, package_rows, *, verify=False):
    """Mechanical source_citation projection for one exact authenticated parent.

    In authoring mode only source_page may change. Independent closeout checks
    every locator and literal against the original parent and recomputes the
    missing-literal sidecar. No source excerpt is reconstructed.
    """
    if school_key != "boise-state" or parent_sha != BOISE_LOCATOR_PARENT_SHA256:
        return ""
    by_id = {project_game_id(row): row for row in parent_rows}
    package_ids = [row.get("source_game_id", "") for row in package_rows]
    if (len(parent_rows) != 254 or len(by_id) != 254 or "" in by_id
            or len(package_ids) != 254 or set(package_ids) != set(by_id)
            or any(row.get("source_program_key") != school_key for row in package_rows)):
        raise ValueError("Boise source-locator population mismatch")

    def canonical(value):
        return (json.dumps(value, sort_keys=True, ensure_ascii=False,
                           separators=(",", ":")) + "\n").encode("utf-8")

    records = []
    for row in package_rows:
        accepted = by_id[row["source_game_id"]]
        locator = accepted.get("source_citation", "")
        literal = accepted.get("raw_source_row", "")
        if (not locator.strip() or row.get("raw_text", "") != literal
                or row.get("source_page", "") != (locator if verify else "")):
            raise ValueError("Boise source-locator authority mismatch: " + row["source_game_id"])
        if not verify:
            row["source_page"] = locator
        if not literal.strip():
            records.append({
                "source_game_id": row["source_game_id"],
                "representation": "LEGACY_SOURCE_LOCATOR",
                "source": locator,
                "locator": locator,
                "source_row_sha256": sha256_bytes(canonical(row)),
                "parent_row_sha256": sha256_bytes(canonical(accepted)),
            })
    if len(records) != 62:
        raise ValueError("Boise missing-literal population mismatch")
    evidence = canonical({
        "schema_version": 1, "school_key": school_key,
        "research_base_sha": BOISE_LOCATOR_RESEARCH_BASE,
        "parent_checkpoint_sha256": parent_sha,
        "parent_ledger_sha256": BOISE_LOCATOR_LEDGER_SHA256,
        "rows": records,
    }).decode("utf-8")
    return "\n\n## Authenticated legacy source-locator evidence\n\n```json\n" + evidence + "```\n"


def closeout(
    school_key: str,
    package_dir: Path,
    stage3b_checkpoint: Path,
    main_sha: str,
    output_dir: Path,
) -> dict[str, Any]:
    package_dir = package_dir.resolve()
    stage3b_checkpoint = stage3b_checkpoint.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    missing = [
        name
        for name in REQUIRED_PACKAGE_FILES
        if not (package_dir / name).is_file()
    ]
    empty_markdown = [
        name
        for name in ("notes.md", "source-notes.md")
        if (package_dir / name).is_file()
        and not (package_dir / name).read_text(
            encoding="utf-8"
        ).strip()
    ]
    if missing or empty_markdown:
        status = {
            "schema_version": 1,
            "school_key": school_key,
            "stage": "STAGE_4",
            "status": "PACKAGE_AUTHORING_INCOMPLETE",
            "protected_main_sha": main_sha,
            "missing_required_files": missing,
            "empty_markdown_files": empty_markdown,
            "repository_mutations": 0,
            "next_bounded_assignment": (
                "Finish only the listed Stage 4 package-authoring files, "
                "then rerun this permanent closeout command. Do not open "
                "new historical research merely because closeout is incomplete."
            ),
        }
        write_json(output_dir / "stage4-status.json", status)
        return status

    parent_bytes = stage3b_checkpoint.read_bytes()
    parent_sha = sha256_bytes(parent_bytes)
    with zipfile.ZipFile(io.BytesIO(parent_bytes)) as parent_zip:
        parent_layout = resolve_stage3b_parent_layout(
            parent_zip
        )
        parent_manifest = validate_checkpoint_manifest(
            parent_zip,
            parent_layout,
        )
        parent_status = json.loads(
            parent_zip.read(parent_layout["status_path"])
        )
        if str(parent_status.get("status", "")).upper() != "COMPLETE":
            raise ValueError(
                "Stage 3B checkpoint is not COMPLETE: "
                f"{parent_status.get('status')!r}"
            )
        if (
            parent_status.get("school_key")
            and parent_status.get("school_key") != school_key
        ):
            raise ValueError(
                "Stage 3B checkpoint school_key mismatch: "
                f"expected {school_key!r}, "
                f"found {parent_status.get('school_key')!r}"
            )
        chronology_base = parent_status.get("research_base_sha", parent_manifest.get("research_base_sha", ""))
        chronology = checkpoint_accounting(
            parent_zip, parent_layout["prefix"], parent_manifest, school_key=school_key,
            research_base_sha=chronology_base, required=True,
        )
        if (parent_status.get("research_base_sha")
                and parent_manifest.get("research_base_sha")
                and parent_status["research_base_sha"] != parent_manifest["research_base_sha"]):
            raise ValueError("Stage 3B chronology Research base conflict")
        verify_package_accounting((package_dir / "source-notes.md").read_text(encoding="utf-8"), chronology)
        from home_arena_presentation import checkpoint_card_authority, read_card_authority
        expected_card = checkpoint_card_authority(parent_zip, parent_layout["prefix"], parent_manifest, school_key)
        actual_card = read_card_authority((package_dir / "source-notes.md").read_text(encoding="utf-8"),
                                          school_key, notes=(package_dir / "notes.md").read_text(encoding="utf-8"))
        if actual_card != expected_card:
            raise ValueError("Stage 4 changed or omitted the exact approved arena presentation authority")
        _, parent_rows = read_csv_bytes(
            parent_zip.read(parent_layout["ledger_path"])
        )
        (
            opponent_home_responsibility,
            opponent_home_responsibility_defects,
            opponent_home_responsibility_summary,
        ) = reconcile_opponent_home_outside_responsibility(
            parent_zip,
            parent_layout["prefix"],
            parent_manifest,
            parent_rows,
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

    package_members = {
        name: (package_dir / name).read_bytes()
        for name in REQUIRED_PACKAGE_FILES
    }
    package_zip = output_dir / "stage4-research-package.zip"
    write_deterministic_zip(package_zip, package_members)
    package_sha = sha256_file(package_zip)

    _, package_rows = read_csv(
        package_dir / "source-games.csv"
    )
    locator_evidence = boise_source_locator_evidence(
        school_key, parent_sha, parent_rows, package_rows, verify=True,
    )
    if locator_evidence and (
        not package_members["source-notes.md"].decode("utf-8").endswith(locator_evidence)
        or package_sha != BOISE_LOCATOR_PACKAGE_SHA256
    ):
        raise ValueError("Boise source-locator successor package identity mismatch")
    _, venue_rows = read_csv(package_dir / "venues.csv")
    package_ids = [
        r.get("source_game_id", "").strip()
        for r in package_rows
    ]
    parent_ids = [project_game_id(r) for r in parent_rows]
    parent_sanity = {
        "status": "PASS",
        "stage3b_checkpoint_sha256": parent_sha,
        "stage3b_manifest_validation": "PASS",
        "stage3b_parent_topology": parent_layout["topology"],
        "stage3b_manifest_member": parent_layout["manifest_path"],
        "stage3b_status_member": parent_layout["status_path"],
        "stage3b_ledger_member": parent_layout["ledger_path"],
        "stage3b_parent_rows": len(parent_rows),
        "package_source_game_rows": len(package_rows),
        "stage3b_parent_game_ids_unique": (
            len(parent_ids) == len(set(parent_ids))
            and all(parent_ids)
        ),
        "package_game_ids_unique": (
            len(package_ids) == len(set(package_ids))
            and all(package_ids)
        ),
        "source_game_id_population_exact_match": (
            set(parent_ids) == set(package_ids)
            and len(parent_ids) == len(package_ids)
        ),
        "protected_main_sha": main_sha,
        "research_base_sha": parent_status.get(
            "research_base_sha",
            parent_manifest.get("research_base_sha", ""),
        ),
        "stage3a4_opponent_home_responsibility": (
            opponent_home_responsibility_summary
        ),
    }
    if (
        not parent_sanity["stage3b_parent_game_ids_unique"]
        or not parent_sanity["package_game_ids_unique"]
        or not parent_sanity[
            "source_game_id_population_exact_match"
        ]
    ):
        parent_sanity["status"] = "FAIL"
        write_json(
            output_dir / "stage4-parent-sanity-check.json",
            parent_sanity,
        )
        raise ValueError(
            "Stage 4 package game-ID population does not exactly "
            "match the Stage 3B parent"
        )

    mismatches = compare_parent_semantics(
        parent_rows,
        package_rows,
        venue_rows,
        school_key=school_key,
    )
    mismatches.extend(
        compare_opponent_home_responsibility_accounting(
            package_rows,
            opponent_home_responsibility,
        )
    )
    parent_sanity[
        "semantic_comparison_unexpected_mismatches"
    ] = len(mismatches)
    parent_sanity["semantic_comparison_examples"] = mismatches[:25]
    if mismatches:
        parent_sanity["status"] = "FAIL"
        write_json(
            output_dir / "stage4-parent-sanity-check.json",
            parent_sanity,
        )
        raise ValueError(
            "Stage 4 package changed "
            f"{len(mismatches)} accepted Stage 3B semantic "
            "field value(s)"
        )
    write_json(
        output_dir / "stage4-parent-sanity-check.json",
        parent_sanity,
    )

    research_check = research_portfolio_report(
        package_zip,
        school_key=school_key,
        expected_sha256=package_sha,
        require_home_chronology_accounting=True,
        chronology_research_base_sha=chronology_base or None,
    )
    write_json(
        output_dir / "stage4-research-check.json",
        research_check,
    )
    expansion_proof: dict[str, Any] | None = None
    if parent_status.get("workflow_kind", "") == "ALL_HISTORY_EXPANSION":
        # Only the *manifest-authenticated* Stage 3B owner can claim expansion
        # scope; a six-file package or notes.md phrase is not authority.
        parent_base = str(parent_status.get("research_base_sha", "")).strip()
        manifest_base = str(parent_manifest.get("research_base_sha", "")).strip()
        if not parent_base or parent_base != manifest_base:
            raise ExpansionStage4CoverageError(
                "expansion Stage 3B research_base_sha/manifest mismatch"
            )
        if parent_status.get("school_key") != school_key:
            raise ExpansionStage4CoverageError(
                "expansion Stage 3B school_key mismatch"
            )
        coverage_cutoff = research_check.get("counts", {}).get(
            "coverage", {}
        ).get("required_completed_season_cutoff", "")
        required_cutoff = _expansion_stage3b_required_cutoff(
            parent_status, coverage_cutoff
        )
        declared_supplemental = parent_status.get("supplemental_game_population")
        declared_supplemental_count = None
        if declared_supplemental is not None:
            try:
                declared_supplemental_count = int(declared_supplemental)
            except (TypeError, ValueError) as exc:
                raise ExpansionStage4CoverageError(
                    "expansion Stage 3B supplemental_game_population is invalid"
                ) from exc
            if declared_supplemental_count != len(package_rows):
                raise ExpansionStage4CoverageError(
                    "expansion Stage 3B supplemental_game_population does not match "
                    "the exact Stage 4 supplemental package row count"
                )
        allow_empty_supplemental = (
            not package_rows and declared_supplemental_count == 0
        )
        expansion_proof = prove_expansion_stage4_coverage(
            repo=Path(__file__).resolve().parents[1],
            school_key=school_key,
            research_base_sha=parent_base,
            required_completed_season_cutoff=required_cutoff,
            supplemental_rows=package_rows,
            allow_empty_supplemental=allow_empty_supplemental,
        )
        write_json(output_dir / "stage4-expansion-coverage-proof.json",
                   expansion_proof)
        research_check = reconcile_stage4_research_report(
            research_check, expansion_proof
        )
        write_json(output_dir / "stage4-research-check.json",
                   research_check)
    if research_check["status"] != "PASS":
        raise ValueError(
            "Stage 4 research acceptance failed with "
            f"{len(research_check['errors'])} error(s)"
        )

    scan_rows, scan_summary = generate_non_d1_scan(package_dir)
    scan_fields = [
        "canonical_opponent_key",
        "canonical_opponent_name",
        "game_count",
        "first_season",
        "last_season",
        "representative_source_labels",
        "additional_source_label_count",
        "note",
    ]
    write_csv(
        output_dir / "non-d1-owner-scan.csv",
        scan_fields,
        scan_rows,
    )
    (output_dir / "non-d1-owner-scan.md").write_text(
        render_non_d1_markdown(
            school_key,
            scan_rows,
            scan_summary,
        ),
        encoding="utf-8",
    )

    if locator_evidence and sha256_file(output_dir / "non-d1-owner-scan.csv") != BOISE_LOCATOR_SCAN_SHA256:
        raise ValueError("Boise source-locator successor owner scan mismatch")
    counts = research_check["counts"]
    package_qa = {
        "status": "PASS",
        "protected_main_sha": main_sha,
        "research_base_sha": parent_sanity["research_base_sha"],
        "stage3b_parent_sha256": parent_sha,
        "six_file_package_sha256": package_sha,
        "six_file_package_exact_flat_members": list(
            REQUIRED_PACKAGE_FILES
        ),
        "stage3b_game_id_population_exact_match": True,
        "stage3b_semantic_comparison_unexpected_mismatches": 0,
        "research_acceptance_contract_check": "PASS",
        "research_acceptance_contract_errors": 0,
        "research_acceptance_contract_warnings": len(
            research_check.get("warnings", [])
        ),
        "research_coverage": counts.get("coverage", {}),
        "expansion_coverage_proof": (
            "PASS" if expansion_proof is not None else "NOT_APPLICABLE"
        ),
        "home_chronology": counts.get("home_chronology", {}),
        "owner_scan": scan_summary,
        "mechanical_stage4_csv_repairs_required": 0,
        "mechanical_stage4_csv_repairs_applied": 0,
    }
    write_json(
        output_dir / "stage4-package-qa.json",
        package_qa,
    )

    status = {
        "schema_version": 1,
        "school_key": school_key,
        "stage": "STAGE_4",
        "status": "COMPLETE_OWNER_NON_D1_SANITY_SCAN_READY",
        "terminal_label": (
            "STAGE 4: COMPLETE — OWNER NON_D1 SANITY SCAN READY"
        ),
        "protected_main_sha": main_sha,
        "research_base_sha": parent_sanity["research_base_sha"],
        "source_stage3b_complete_checkpoint_sha256": parent_sha,
        "six_file_package_sha256": package_sha,
        "source_games_rows": counts["competitive_games"],
        "opponent_rows": counts["opponent_rows"],
        "venue_rows": counts["venue_rows"],
        "conference_rows": counts["conference_rows"],
        "package_qa": "PASS",
        "research_acceptance_contract_qa": "PASS",
        "workflow_kind": (
            "ALL_HISTORY_EXPANSION" if expansion_proof is not None else
            "ORDINARY_SCHOOL_RESEARCH"
        ),
        "expansion_coverage_proof": (
            "PASS" if expansion_proof is not None else "NOT_APPLICABLE"
        ),
        "unresolved_opponent_identities": counts[
            "unresolved_opponents"
        ],
        "unknown_han_rows": counts["site_types"].get(
            "UNKNOWN", 0
        ),
        "home_publication_blocker_rows": counts[
            "site_completeness"
        ].get("home_publication_blocker_rows", 0),
        "material_site_gap_rows": counts["site_completeness"].get(
            "material_gap_rows", 0
        ),
        "researched_site_gap_rows": counts[
            "site_completeness"
        ].get("researched_gap_rows", 0),
        "unaccounted_site_gap_rows": counts[
            "site_completeness"
        ].get("unaccounted_gap_rows", 0),
        "ncaa_rows": counts["ncaa_rows"],
        "primary_source_historical_cutoff": counts.get("coverage", {}).get(
            "primary_source_historical_cutoff", ""
        ),
        "required_completed_season_cutoff": counts.get("coverage", {}).get(
            "required_completed_season_cutoff", ""
        ),
        "home_chronology_conflicts": counts.get("home_chronology", {}).get(
            "home_chronology_conflicts", 0
        ),
        "non_d1_owner_scan_distinct_identities": scan_summary[
            "distinct_identities"
        ],
        "non_d1_owner_scan_games": scan_summary["games"],
        "owner_non_d1_scan_ready": True,
        "owner_non_d1_scan_approved": False,
        "stage5_started": False,
        "repository_mutations": 0,
        "mechanical_stage4_csv_repairs_applied": 0,
        "next_bounded_assignment": (
            "Stage 5 only after a new owner continuation: present "
            "the complete NON_D1 owner-scan population and stop for "
            "actual owner disposition. Do not begin Stage 6 automatically."
        ),
    }
    write_json(output_dir / "stage4-status.json", status)

    checkpoint_members: dict[str, bytes] = {
        "README.txt": (
            "Research Stage 4 deterministic closeout checkpoint.\n"
            "Historical meaning is inherited from the completed "
            "Stage 3B parent; this checkpoint records only mechanical "
            "Stage 4 assembly/QA and owner-scan readiness.\n"
        ).encode(),
        "stage3b-complete-checkpoint.zip": parent_bytes,
        "stage4-research-package.zip": package_zip.read_bytes(),
    }
    for name in REQUIRED_PACKAGE_FILES:
        checkpoint_members[name] = package_members[name]
    for name in (
        "stage4-parent-sanity-check.json",
        "stage4-research-check.json",
        "stage4-package-qa.json",
        "stage4-status.json",
        "non-d1-owner-scan.csv",
        "non-d1-owner-scan.md",
    ):
        checkpoint_members[name] = (
            output_dir / name
        ).read_bytes()

    if expansion_proof is not None:
        checkpoint_members["stage4-expansion-coverage-proof.json"] = (
            output_dir / "stage4-expansion-coverage-proof.json"
        ).read_bytes()
    checkpoint_manifest = manifest_for_members(
        checkpoint_members
    )
    checkpoint_manifest.update(
        {
            "protected_main_sha": main_sha,
            "research_base_sha": parent_sanity[
                "research_base_sha"
            ],
            "school_key": school_key,
            "stage": "STAGE_4",
            "status": (
                "COMPLETE_OWNER_NON_D1_SANITY_SCAN_READY"
            ),
            "stage3b_parent_sha256": parent_sha,
            "six_file_package_sha256": package_sha,
        }
    )

    checkpoint_members["checkpoint-manifest.json"] = (
        json.dumps(
            checkpoint_manifest,
            indent=2,
            sort_keys=True,
        )
        + "\n"
    ).encode()

    checkpoint_path = (
        output_dir
        / f"{school_key}-stage4-complete-checkpoint.zip"
    )
    write_deterministic_zip(
        checkpoint_path,
        checkpoint_members,
    )
    status["checkpoint_path"] = str(checkpoint_path)
    status["checkpoint_sha256"] = sha256_file(
        checkpoint_path
    )
    write_json(output_dir / "stage4-status.json", status)
    return status


def main() -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Deterministic Research Stage 4 mechanical closeout "
            "and owner-scan preparation."
        )
    )
    parser.add_argument("school_key")
    parser.add_argument("package_dir", type=Path)
    parser.add_argument("stage3b_checkpoint", type=Path)
    parser.add_argument("--main-sha", required=True)
    parser.add_argument("--output-dir", type=Path)
    args = parser.parse_args()
    output = (
        args.output_dir
        or Path(".research")
        / args.school_key
        / "stage4-closeout"
    )
    try:
        status = closeout(
            args.school_key,
            args.package_dir,
            args.stage3b_checkpoint,
            args.main_sha,
            output,
        )
        print(
            "College Basketball History — Research Stage 4 closeout"
        )
        print(f"School:               {args.school_key}")
        print(f"Status:               {status['status']}")
        if status["status"] == "PACKAGE_AUTHORING_INCOMPLETE":
            print(
                "Missing files:        "
                + ", ".join(status["missing_required_files"])
            )
            print(
                "Empty markdown files: "
                + ", ".join(status["empty_markdown_files"])
            )
            print(
                "STAGE 4: INCOMPLETE — PACKAGE AUTHORING REQUIRED"
            )
            return 2
        print(
            f"Games:                {status['source_games_rows']:,}"
        )
        print(
            "NON_D1 identities:    "
            f"{status['non_d1_owner_scan_distinct_identities']:,}"
        )
        print(
            "NON_D1 games:         "
            f"{status['non_d1_owner_scan_games']:,}"
        )
        print(
            "Package SHA-256:      "
            f"{status['six_file_package_sha256']}"
        )
        print(
            "Checkpoint SHA-256:   "
            f"{status['checkpoint_sha256']}"
        )
        print(
            "STAGE 4: COMPLETE — OWNER NON_D1 SANITY SCAN READY"
        )
        return 0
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
