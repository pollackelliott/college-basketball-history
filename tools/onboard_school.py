#!/usr/bin/env python3
"""Permanent two-gate onboarding workflow for one school.

Examples:
    python tools/onboard_school.py vanderbilt --preflight
    python tools/onboard_school.py vanderbilt --approve --approved-by Elliott
    python tools/onboard_school.py vanderbilt --apply --approved-plan <sha256>
    python tools/onboard_school.py vanderbilt --verify

``--preflight`` and ``--approve`` never alter tracked repository data.
``--apply`` rehearses the complete mutation and verification in a disposable
copy, then copies only the allow-listed, already-validated files into the real
working tree.  A failure leaves the real working tree untouched.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from contextlib import contextmanager
from pathlib import Path
from game_assertion_store import read_game_assertions
from typing import Any

import ingest_school
from frozen_venue_authority import (
    FrozenVenueSplitAuthorityError,
    frozen_venue_split_freeze_bytes,
    load_frozen_venue_split_authority,
    sealed_pre_ingest_semantic_delta,
)
from publish_historical_season_coverage import integrate_approved_coverage
from zero_delta_expansion_stage2 import (
    ZeroDeltaExpansionError,
    authenticate_zero_delta_expansion,
    normalized_inherited_discrepancies,
    ZERO_DELTA_DISCREPANCY_AUDIT_MARKER,
)

from correction_site_nonregression import (
    EXPANSION_MODE,
    PACKAGE_ONLY_MODE,
    capture as capture_correction_site_report,
    prove as prove_correction_site_nonregression,
    prove_expansion as prove_expansion_site_nonregression,
    prove_package_only as prove_package_only_site_nonregression,
    verify_current as verify_correction_site_report,
    verify_expansion_current as verify_expansion_site_report,
    verify_package_only_current as verify_package_only_site_report,
)
from integration_freeze_guard import (
    SEMANTIC_SOURCE_GAME_FIELDS,
    assert_no_unapproved_semantic_drift,
    build_source_game_semantic_snapshot,
    semantic_snapshot_sha256,
)
from onboarding_plan import (
    REQUIRED_PACKAGE_FILES,
    WorkflowError,
    approve_plan,
    apply_pre_ingest_correction_identity_patches,
    apply_pre_ingest_source_patches,
    prepare_pre_ingest_complete_institutional_coverage,
    apply_publication_decisions,
    apply_reconciliation_decisions,
    archive_approved_plan,
    build_plan,
    verify_approved_plan,
    write_approved_plan,
    write_csv_preserving_format,
    write_preflight_artifacts,
    read_csv_table,
)
from plan_home_chronology_remediation import (
    _dedupe_relationships,
    _home_relationships,
    _registry_identity,
    clean as chronology_clean,
    parse_boundary,
    parse_game_date,
    read_csv as chronology_read_csv,
    relationship_covers,
)


TEXT_SUFFIXES = {".csv", ".py", ".html", ".json", ".md", ".txt"}
RUNTIME_ROOT = Path(__file__).resolve().parents[1]


def _runtime_tool(name: str) -> Path:
    """Return one executable tool from this onboard_school.py runtime checkout."""

    path = RUNTIME_ROOT / "tools" / name
    if not path.is_file():
        raise WorkflowError(f"runtime tool is missing: {path}")
    return path


SINGLE_GAME_CORRECTION_KINDS = frozenset({
    "SINGLE_GAME_IDENTITY",
    "SINGLE_GAME_IDENTITY_SITE",
})
MULTI_GAME_IDENTITY_CORRECTION_KIND = "MULTI_GAME_IDENTITY_ONLY"
PACKAGE_ONLY_CORRECTION_KIND = "PACKAGE_ONLY_FIELD_CORRECTION"
PACKAGE_ONLY_CORRECTION_MODE = "PACKAGE_ONLY_FIELD"
PACKAGE_ONLY_CORRECTION_MEMBERS = ("conferences.csv",)
BOUNDED_CORRECTION_KINDS = SINGLE_GAME_CORRECTION_KINDS | frozenset({
    MULTI_GAME_IDENTITY_CORRECTION_KIND,
})
ZERO_DELTA_METADATA_ONLY_KIND = "ZERO_DELTA_METADATA_ONLY"
ZERO_DELTA_REQUIRED_ZERO_SUMMARY_FIELDS = (
    "new_canonical_games",
    "identity_review_required",
    "assertions_to_add",
    "canonical_enrichment_games",
    "canonical_enrichment_fields",
    "conditional_discrepancies",
    "canonical_site_patch_reviews",
)
ZERO_DELTA_HISTORICAL_GLOBAL_PATHS = (
    "data/canonical/games.csv",
    "data/evidence/game-assertions.csv",
    "data/reconciliation/discrepancies.csv",
    "data/reference/program-accomplishments.csv",
    "data/reference/venues.csv",
)

_PRESERVE_CANDIDATE_VALIDATOR_OVERRIDE = False


@contextmanager
def _candidate_validator_override_for_ingestion():
    """Preserve the authenticated candidate validator for ingestion only."""

    global _PRESERVE_CANDIDATE_VALIDATOR_OVERRIDE
    previous = _PRESERVE_CANDIDATE_VALIDATOR_OVERRIDE
    _PRESERVE_CANDIDATE_VALIDATOR_OVERRIDE = True
    try:
        yield
    finally:
        _PRESERVE_CANDIDATE_VALIDATOR_OVERRIDE = previous


def run(
    command: list[str],
    *,
    cwd: Path,
    label: str,
    echo: bool = True,
) -> str:
    environment = dict(os.environ)
    environment["PYTHONDONTWRITEBYTECODE"] = "1"
    # Candidate-runtime validation is an orchestration-only exception.  It must
    # reach the exact ingestion-apply subprocess, but it must not leak into
    # later gates or the nested unit-test process where temporary repository
    # fixtures intentionally rely on their normal repository-local semantics.
    if not _PRESERVE_CANDIDATE_VALIDATOR_OVERRIDE:
        environment.pop("CBB_VALIDATE_DATA_TOOL_OVERRIDE", None)
    result = subprocess.run(
        command,
        cwd=cwd,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        env=environment,
    )
    output = result.stdout.rstrip()
    if echo and output:
        print(output)
    if result.returncode:
        raise WorkflowError(
            f"{label} failed with exit code {result.returncode}"
            + (f"\n{output}" if not echo and output else "")
        )
    return output


def git(repo: Path, *args: str, echo: bool = False) -> str:
    return run(["git", *args], cwd=repo, label="git " + " ".join(args), echo=echo)


def ensure_clean_worktree(repo: Path) -> None:
    status = git(repo, "status", "--porcelain", "--untracked-files=all")
    if status.strip():
        raise WorkflowError(
            "--apply requires a clean tracked working tree. Commit the six-file "
            "package checkpoint first; leave .onboarding artifacts ignored.\n" + status
        )
    branch = git(repo, "branch", "--show-current").strip()
    if branch in {"", "main", "master"}:
        raise WorkflowError("--apply must run on a dedicated onboarding branch, never main")


def ensure_package_checkpoint(repo: Path) -> None:
    """Preflight/approval begin only from the committed six-file checkpoint."""
    branch = git(repo, "branch", "--show-current").strip()
    if branch in {"", "main", "master"}:
        raise WorkflowError(
            "preflight and approval must run on data/<school>-onboarding, never main"
        )
    status = git(repo, "status", "--porcelain", "--untracked-files=all")
    if status.strip():
        raise WorkflowError(
            "commit the complete six-file package and approved scope metadata before "
            "preflight/approval; tracked worktree changes remain:\n" + status
        )


def file_sha(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def tree_hashes(root: Path) -> dict[str, str]:
    result: dict[str, str] = {}
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        relative = path.relative_to(root)
        if any(part in {".git", ".onboarding", "__pycache__"} for part in relative.parts):
            continue
        if path.suffix == ".pyc":
            continue
        result[relative.as_posix()] = file_sha(path)
    return result


def site_hashes(repo: Path) -> dict[str, str]:
    root = repo / "site/data"
    return {
        path.relative_to(repo).as_posix(): file_sha(path)
        for path in sorted(root.rglob("*.json"))
    }


def changed_paths(before: dict[str, str], after: dict[str, str]) -> list[str]:
    return sorted(
        path
        for path in set(before) | set(after)
        if before.get(path) != after.get(path)
    )


def allowed_apply_path(
    path: str,
    school_key: str,
    approved_hash: str,
    *,
    allow_school_venues: bool = False,
) -> bool:
    exact = {
        "data/canonical/games.csv",
        "data/evidence/game-assertions.csv",
        "data/reconciliation/discrepancies.csv",
        "data/reference/programs.csv",
        "data/reference/program-accomplishments.csv",
        "data/reference/historical-season-coverage.csv",
        "data/reference/historical-season-accounting.csv",
        f"schools/{school_key}/source-games.csv",
        f"data/reconciliation/onboarding-decisions/{school_key}-{approved_hash[:12]}.json",
    }
    if allow_school_venues:
        exact.add(f"schools/{school_key}/venues.csv")
    return (
        path in exact
        or (
            path.startswith("data/evidence/game-assertions-")
            and path.endswith(".csv")
        )
        or path.startswith("site/data/")
    )


def _correction_summary_bindings(summary: dict[str, Any]) -> list[tuple[str, str]]:
    kind = summary.get("correction_transaction_kind")
    if kind in SINGLE_GAME_CORRECTION_KINDS:
        source_id = str(summary.get("correction_source_game_id", "")).strip()
        game_id = str(summary.get("correction_canonical_game_id", "")).strip()
        if not source_id or not game_id:
            raise WorkflowError("invalid sealed single-game correction summary")
        return [(source_id, game_id)]
    if kind != MULTI_GAME_IDENTITY_CORRECTION_KIND:
        return []
    raw = summary.get("correction_game_bindings")
    source_ids = summary.get("correction_source_game_ids")
    game_ids = summary.get("correction_canonical_game_ids")
    if (not isinstance(raw, list) or not isinstance(source_ids, list)
        or not isinstance(game_ids, list) or len(raw) < 2):
        raise WorkflowError("invalid sealed multi-game correction summary")
    bindings: list[tuple[str, str]] = []
    for item in raw:
        if not isinstance(item, dict):
            raise WorkflowError("invalid sealed multi-game correction binding")
        source_id = str(item.get("source_game_id", "")).strip()
        game_id = str(item.get("canonical_game_id", "")).strip()
        if not source_id or not game_id:
            raise WorkflowError("invalid sealed multi-game correction binding")
        bindings.append((source_id, game_id))
    if (len(set(bindings)) != len(bindings)
        or len({source_id for source_id, _ in bindings}) != len(bindings)
        or len({game_id for _, game_id in bindings}) != len(bindings)
        or sorted(source_ids) != sorted(source_id for source_id, _ in bindings)
        or sorted(game_ids) != sorted(game_id for _, game_id in bindings)):
        raise WorkflowError("invalid sealed multi-game correction binding population")
    return sorted(bindings)


def _all_history_expansion_integration_freeze(
    repo: Path, school_key: str,
) -> dict[str, Any] | None:
    """Return authenticated expansion Integration Freeze metadata when present."""
    path = repo / ".onboarding" / school_key / "integration-freeze.json"
    if not path.is_file():
        return None
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise WorkflowError("invalid Integration Freeze JSON") from exc
    if value.get("kind") != "ALL_HISTORY_EXPANSION_INTEGRATION_FREEZE":
        return None
    if (
        value.get("status") != "INTEGRATION_FROZEN"
        or value.get("school_key") != school_key
        or not str(value.get("research_base_sha") or "").strip()
    ):
        raise WorkflowError("invalid All-History expansion Integration Freeze")
    return value


def correction_gate_kwargs_from_manifest(
    manifest: dict[str, Any], school_key: str,
) -> dict[str, Any]:
    """Carry exact sealed site nonregression proof into later gates."""
    summary = manifest.get("summary", {})
    execution = manifest.get("execution", {})
    expansion_proof = execution.get("expansion_site_nonregression")
    zero_delta_kwargs = {}
    if summary.get("expansion_transaction_kind") == ZERO_DELTA_METADATA_ONLY_KIND:
        historical_proof = execution.get("zero_delta_historical_state_proof")
        if not isinstance(historical_proof, dict) or not isinstance(expansion_proof, dict):
            raise WorkflowError("zero-delta release manifest lacks sealed proofs")
        zero_delta_kwargs = {
            "zero_delta_summary": summary,
            "zero_delta_historical_state_proof": historical_proof,
            "zero_delta_approved_plan_hash": manifest.get("approved_plan_hash"),
        }
    if expansion_proof is not None:
        if (
            summary.get("correction_transaction_kind") in BOUNDED_CORRECTION_KINDS
            or summary.get("correction_transaction_kind") == PACKAGE_ONLY_CORRECTION_KIND
            or summary.get("already_public") is not True
            or not isinstance(expansion_proof, dict)
            or expansion_proof.get("mode") != EXPANSION_MODE
            or expansion_proof.get("school_key") != school_key
            or manifest.get("school_key") != school_key
        ):
            raise WorkflowError("invalid sealed expansion site proof in release manifest")
        return {"expansion_site_proof": expansion_proof, **zero_delta_kwargs}
    kind = summary.get("correction_transaction_kind")
    if kind == PACKAGE_ONLY_CORRECTION_KIND:
        proof = execution.get("correction_site_nonregression", {})
        if (
            manifest.get("school_key") != school_key
            or not isinstance(proof, dict)
            or proof.get("mode") != PACKAGE_ONLY_MODE
            or proof.get("school_key") != school_key
            or summary.get("correction_package_members")
            != list(PACKAGE_ONLY_CORRECTION_MEMBERS)
        ):
            raise WorkflowError(
                "invalid sealed package-only correction proof in release manifest"
            )
        return {"correction_site_proof": proof}
    if kind not in BOUNDED_CORRECTION_KINDS:
        return zero_delta_kwargs
    proof = execution.get("correction_site_nonregression", {})
    if not isinstance(proof, dict):
        raise WorkflowError("invalid sealed correction site proof in release manifest")
    bindings = _correction_summary_bindings(summary)
    source_ids = [source_id for source_id, _ in bindings]
    game_ids = sorted(game_id for _, game_id in bindings)
    proof_matches = (
        proof.get("mode") == "SINGLE_GAME_CORRECTION_NONREGRESSION"
        and len(game_ids) == 1
        and proof.get("target_game_id") == game_ids[0]
    ) or (
        proof.get("mode") == "MULTI_GAME_CORRECTION_NONREGRESSION"
        and len(game_ids) >= 2
        and proof.get("target_game_ids") == game_ids
    )
    if (manifest.get("school_key") != school_key
        or proof.get("school_key") != school_key or not proof_matches):
        raise WorkflowError("invalid sealed correction site proof in release manifest")
    if len(source_ids) == 1:
        return {"correction_source_id": source_ids[0], "correction_site_proof": proof}
    return {"correction_source_ids": source_ids, "correction_site_proof": proof}


def correction_gate_kwargs_from_approved(
    approved: dict[str, Any], execution: dict[str, Any],
) -> dict[str, Any]:
    return correction_gate_kwargs_from_manifest(
        {"school_key": approved.get("school_key"),
         "summary": approved.get("summary", {}), "execution": execution},
        str(approved.get("school_key", "")),
    )


def _literal_assertion_whitespace(
    repo: Path, path: Path, lines: list[bytes], flagged: set[int],
) -> set[int]:
    """Recognize only internal raw_text newlines copied exactly from source CSV.

    Assertion CSV serialization may preserve tabs/spaces immediately before a
    literal newline inside a quoted evidence field. A physical-line check
    cannot distinguish that evidence from actual trailing record whitespace.
    Keep the existing check everywhere else, including other assertion fields.
    Source/package and seal authentication remain separate mandatory gates.
    """
    source_cache: dict[str, dict[str, str | None]] = {}
    exempt: set[int] = set()

    def source_literals(program: str) -> dict[str, str | None]:
        if program not in source_cache:
            literals: dict[str, str | None] = {}
            if re.fullmatch(r"[a-z0-9][a-z0-9-]*", program):
                source = repo / "schools" / program / "source-games.csv"
                try:
                    with source.open(encoding="utf-8-sig", newline="") as handle:
                        reader = csv.DictReader(handle, strict=True)
                        fields = reader.fieldnames or []
                        required = {"source_program_key", "source_game_id", "raw_text"}
                        if required <= set(fields) and len(fields) == len(set(fields)):
                            for row in reader:
                                if None in row or any(value is None for value in row.values()):
                                    literals.clear()
                                    break
                                if row["source_program_key"] != program:
                                    continue
                                key = row["source_game_id"]
                                literals[key] = (
                                    None if key in literals else row["raw_text"]
                                )
                except (OSError, UnicodeError, csv.Error):
                    literals.clear()
            source_cache[program] = literals
        return source_cache[program]

    def serialized(values: list[str], ending: str) -> bytes:
        stream = io.StringIO(newline="")
        csv.writer(stream, lineterminator=ending).writerow(values)
        return stream.getvalue().encode("utf-8")

    try:
        with path.open(encoding="utf-8-sig", newline="") as handle:
            reader = csv.reader(handle, strict=True)
            fields = next(reader, [])
            required = {"source_program_key", "source_game_id", "raw_text"}
            if not required <= set(fields) or len(fields) != len(set(fields)):
                return set()
            raw_index = fields.index("raw_text")
            program_index = fields.index("source_program_key")
            id_index = fields.index("source_game_id")
            previous = reader.line_num
            for row in reader:
                first, last = previous + 1, reader.line_num
                previous = last
                candidates = flagged.intersection(range(first, last + 1))
                if not candidates or len(row) != len(fields) or first == last:
                    continue
                literal = row[raw_index]
                if source_literals(row[program_index]).get(row[id_index]) != literal:
                    continue
                # Require the complete record to match the permanent CSV
                # writer, so malformed/noncanonical quoting cannot hide
                # genuine trailing whitespace after a field or record.
                record = b"".join(lines[first - 1:last])
                ending = "\r\n" if record.endswith(b"\r\n") else "\n"
                if record != serialized(row, ending):
                    continue
                suffix_len = len(ending)
                prefix = (
                    serialized(row[:raw_index], ending)[:-suffix_len] + b","
                    if raw_index else b""
                )
                field = serialized([literal], ending)[:-suffix_len]
                if not field.startswith(b'"'):
                    continue
                # Only physical lines ending inside the raw_text field
                # qualify, never the last line of that field or the record.
                field_start = first + max(0, len(prefix.splitlines()) - 1)
                internal_lines = field.splitlines()[:-1]
                exempt.update(
                    field_start + offset
                    for offset, line in enumerate(internal_lines)
                    if line.endswith((b" ", b"\t"))
                    and field_start + offset in candidates
                )
    except (OSError, UnicodeError, csv.Error):
        return set()
    return exempt


def _literal_source_whitespace(
    path: Path, program: str, lines: list[bytes], flagged: set[int],
) -> set[int]:
    """Recognize internal newlines in explicit frozen package evidence fields.

    This is CSV syntax classification, not evidence authentication. Package,
    Integration Freeze, and sealed semantic-delta checks still authenticate
    the evidence. Require strict, canonical complete records and school-local
    identities; never exempt record boundaries or other fields. Source games
    require unique IDs; venue relationship rows may share a physical identity.
    """
    def serialized(values: list[str], ending: str) -> bytes:
        stream = io.StringIO(newline="")
        csv.writer(stream, lineterminator=ending).writerow(values)
        return stream.getvalue().encode("utf-8")

    exempt: set[int] = set()
    seen: set[str] = set()
    try:
        with path.open(encoding="utf-8-sig", newline="") as handle:
            reader = csv.reader(handle, strict=True)
            fields = next(reader, [])
            if path.name == "source-games.csv":
                required = {"source_program_key", "source_game_id", "raw_text"}
                identity_fields = ("source_game_id",)
                evidence_fields = ("raw_text", "site_research_basis")
                unique_id = True
            elif path.name == "venues.csv":
                required = {
                    "source_program_key", "venue_key", "venue_id", "source_basis",
                }
                identity_fields = ("venue_key", "venue_id")
                evidence_fields = ("source_basis",)
                unique_id = False
            else:
                return set()
            if not required <= set(fields) or len(fields) != len(set(fields)):
                return set()
            literal_indices = [
                fields.index(name) for name in evidence_fields if name in fields
            ]
            program_index = fields.index("source_program_key")
            identity_indices = [fields.index(name) for name in identity_fields]
            previous = reader.line_num
            for row in reader:
                first, last = previous + 1, reader.line_num
                previous = last
                if (
                    len(row) != len(fields)
                    or row[program_index] != program
                    or any(not row[index].strip() for index in identity_indices)
                    or (unique_id and row[identity_indices[0]] in seen)
                ):
                    return set()
                if unique_id:
                    seen.add(row[identity_indices[0]])
                candidates = flagged.intersection(range(first, last + 1))
                if not candidates or first == last:
                    continue
                record = b"".join(lines[first - 1:last])
                ending = "\r\n" if record.endswith(b"\r\n") else "\n"
                if record != serialized(row, ending):
                    continue
                suffix_len = len(ending)
                for index in literal_indices:
                    prefix = (
                        serialized(row[:index], ending)[:-suffix_len] + b","
                        if index else b""
                    )
                    field = serialized([row[index]], ending)[:-suffix_len]
                    if not field.startswith(b'"'):
                        continue
                    field_start = first + max(0, len(prefix.splitlines()) - 1)
                    exempt.update(
                        field_start + offset
                        for offset, line in enumerate(field.splitlines()[:-1])
                        if line.endswith((b" ", b"\t"))
                        and field_start + offset in candidates
                    )
    except (OSError, UnicodeError, csv.Error):
        return set()
    return exempt


def whitespace_errors(repo: Path, paths: list[str]) -> list[str]:
    errors: list[str] = []
    for relative in paths:
        path = repo / relative
        if not path.is_file() or path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        lines = path.read_bytes().splitlines(keepends=True)
        flagged = {
            number for number, line in enumerate(lines, start=1)
            if line.rstrip(b"\r\n").endswith((b" ", b"\t"))
        }
        if flagged and re.fullmatch(
            r"data/evidence/game-assertions(?:-[0-9]{4})?\.csv", relative
        ):
            flagged -= _literal_assertion_whitespace(repo, path, lines, flagged)
        elif flagged:
            source = re.fullmatch(
                r"schools/([a-z0-9][a-z0-9-]*)/(?:source-games|venues)\.csv",
                relative
            )
            if source:
                flagged -= _literal_source_whitespace(
                    path, source.group(1), lines, flagged
                )
        errors.extend(f"{relative}:{number}" for number in sorted(flagged))
    return errors


def run_gates(
    repo: Path,
    school_key: str,
    changed: list[str] | None = None,
    *,
    include_tests: bool = True,
    correction_source_id: str = "",
    correction_source_ids: list[str] | None = None,
    correction_site_proof: dict[str, Any] | None = None,
    expansion_site_proof: dict[str, Any] | None = None,
    approved_plan: dict[str, Any] | None = None,
    zero_delta_summary: dict[str, Any] | None = None,
    zero_delta_historical_state_proof: dict[str, Any] | None = None,
    zero_delta_approved_plan_hash: str | None = None,
) -> dict[str, str]:
    python = sys.executable
    zero_delta = _zero_delta_gate_context(
        repo, school_key, approved_plan, zero_delta_summary,
        zero_delta_historical_state_proof,
    )
    if zero_delta is not None and changed:
        approved_hash = str((approved_plan or {}).get("approved_plan_hash", "") or zero_delta_approved_plan_hash or "")
        if not re.fullmatch(r"[0-9a-f]{64}", approved_hash):
            raise WorkflowError("zero-delta gate needs exact approved plan hash")
        _assert_zero_delta_apply_paths(changed, school_key, approved_hash,
                                       repo=repo, approved_plan=approved_plan)
    outputs: dict[str, str] = {}
    if correction_site_proof is not None and expansion_site_proof is not None:
        raise WorkflowError("site gate cannot combine correction and expansion proofs")
    scoped_correction_source_ids = list(correction_source_ids or [])
    if correction_source_id:
        if scoped_correction_source_ids and correction_source_id not in scoped_correction_source_ids:
            raise WorkflowError("conflicting correction source identities for gate scope")
        if not scoped_correction_source_ids:
            scoped_correction_source_ids = [correction_source_id]
    if (any(not str(source_id).strip() for source_id in scoped_correction_source_ids)
        or len(set(scoped_correction_source_ids)) != len(scoped_correction_source_ids)):
        raise WorkflowError("correction gate source identities must be unique and nonblank")
    gate_context_temp = None
    sealed_context_path = None
    if approved_plan is not None and sealed_pre_ingest_semantic_delta(approved_plan):
        gate_context_temp = tempfile.TemporaryDirectory(
            prefix=f"sealed-gate-context-{school_key}-"
        )
        sealed_context_path = Path(gate_context_temp.name) / "approved-plan.json"
        sealed_context_path.write_text(
            json.dumps(approved_plan, indent=2) + "\n",
            encoding="utf-8",
        )
    commands = [
        (
            "validation",
            [python, str(_runtime_tool("validate_data.py")), str(repo)],
            repo,
        ),
        (
            "target_no_op",
            [
                python,
                str(_runtime_tool("ingest_school.py")),
                school_key,
                "--check-package",
                "--repo",
                str(repo),
                *[
                    argument
                    for source_id in scoped_correction_source_ids
                    for argument in ("--source-game-id", source_id)
                ],
                *(
                    ["--sealed-plan-context", str(sealed_context_path)]
                    if sealed_context_path is not None else []
                ),
            ],
            repo,
        ),
        (
            "site_completeness",
            [
                python,
                str(_runtime_tool("implementation_site_gate.py")),
                school_key,
                "--repo",
                str(repo),
                "--json-output",
                str(
                    repo
                    / ".onboarding"
                    / school_key
                    / "implementation-site-gate.json"
                ),
            ],
            repo,
        ),
        (
            "accomplishments",
            [
                python,
                str(_runtime_tool("verify_program_accomplishments.py")),
                school_key,
                "--repo",
                str(repo),
            ],
            repo,
        ),
        (
            "site_dry_run",
            [python, str(_runtime_tool("build_site_data.py")), str(repo)],
            repo,
        ),
    ]
    if include_tests:
        commands.append(
            (
                "unit_tests",
                [
                    python,
                    "-m",
                    "unittest",
                    "discover",
                    "-s",
                    "tests",
                    "-p",
                    "test_*.py",
                ],
                RUNTIME_ROOT,
            )
        )
    for label, command, command_cwd in commands:
        print(f"\n=== {label} ===")
        if label == "site_completeness" and (
            correction_site_proof is not None or expansion_site_proof is not None
        ):
            package_only_site_proof = (
                correction_site_proof is not None
                and correction_site_proof.get("mode") == PACKAGE_ONLY_MODE
            )
            if (
                correction_site_proof is not None
                and not scoped_correction_source_ids
                and not package_only_site_proof
            ):
                raise WorkflowError("correction site proof lacks source identity")
            # The independent full gate STILL runs and emits its complete report.
            failure = None
            try:
                run(command, cwd=command_cwd, label=label, echo=False)
            except WorkflowError as exc:
                failure = str(exc)
            report_path = (
                repo / ".onboarding" / school_key / "implementation-site-gate.json"
            )
            if not report_path.is_file():
                raise WorkflowError("independent site gate produced no durable report")
            independent = json.loads(report_path.read_text(encoding="utf-8"))
            full = capture_correction_site_report(repo, school_key)
            if correction_site_proof is not None:
                if package_only_site_proof:
                    verify_package_only_site_report(
                        full, correction_site_proof, school_key
                    )
                    prefix = "PACKAGE-ONLY CORRECTION NONREGRESSION PASS"
                else:
                    verify_correction_site_report(
                        full, correction_site_proof, school_key
                    )
                    prefix = "CORRECTION NONREGRESSION PASS"
            else:
                verify_expansion_site_report(full, expansion_site_proof or {}, school_key)
                prefix = "ALL-HISTORY EXPANSION NONREGRESSION PASS"
            if independent["status"] != full["status"] or (
                (failure is None) != (full["status"] == "PASS")
            ):
                raise WorkflowError("independent site gate status conflicts with proof")
            outputs[label] = (
                prefix + "; independent full site gate " + full["status"]
                + "; inherited published debt remains visible."
            )
            print(outputs[label])
        elif label == "target_no_op" and zero_delta is not None:
            command.append("--zero-delta-discrepancy-audit")
            output = run(command, cwd=command_cwd, label=label)
            audit = _assert_zero_delta_ingestion_dry_run(
                output,
                {"summary": zero_delta[0], "decisions": []},
                zero_delta[1],
            )
            outputs[label] = "EXACT_ZERO_DELTA_TARGET_AUDIT_PASS:" + audit[
                "discrepancy_population_sha256"
            ]
        elif label == "accomplishments" and zero_delta is not None and (
            zero_delta[0]["inherited_stale_accomplishment_blockers_excluded"] == 1
        ):
            try:
                output = run(command, cwd=command_cwd, label=label, echo=False)
            except WorkflowError as exc:
                details = str(exc).partition("\n")[2]
                outputs[label] = _assert_inherited_stale_accomplishment(
                    repo, school_key, details
                )
                print(details)
                print(outputs[label])
            else:
                raise WorkflowError(
                    "zero-delta inherited accomplishment verdict unexpectedly changed: "
                    + output[-500:]
                )
        else:
            outputs[label] = run(command, cwd=command_cwd, label=label)
    if zero_delta is not None:
        # Validate the immutable state again after every gate/test subprocess.
        _zero_delta_gate_context(
            repo, school_key, approved_plan, zero_delta_summary,
            zero_delta_historical_state_proof,
        )
    if changed is not None:
        bad = whitespace_errors(repo, changed)
        if bad:
            raise WorkflowError(
                "genuine trailing spaces/tabs in changed text files:\n  "
                + "\n  ".join(bad[:50])
            )
        outputs["whitespace"] = "PASS: no genuine trailing spaces/tabs in changed text files."
        print("\n" + outputs["whitespace"])
    if gate_context_temp is not None:
        gate_context_temp.cleanup()
    # The dry-run validates the inputs but does not compare the emitted feed.
    # This same gate runs after apply, copied-state, release readiness and merge.
    from primary_home_history import verify_lifecycle_feed
    try:
        chronology = verify_lifecycle_feed(repo, school_key, approved_plan=approved_plan)
    except (ValueError, KeyError, TypeError, OSError) as exc:
        raise WorkflowError(f"principal chronology publication blocked: {exc}") from exc
    if chronology is not None:
        outputs["principal_chronology_publication"] = json.dumps(chronology, sort_keys=True)
    return outputs


def write_plan_for_ingest(repo: Path, approved: dict[str, Any]) -> Path:
    path = repo / ".approved-onboarding-plan.json"
    path.write_text(json.dumps(approved, indent=2) + "\n", encoding="utf-8")
    return path


def backfill_reciprocal_only_home_chronology(
    repo: Path,
    school_key: str,
) -> dict[str, int]:
    """Fill reciprocal-only canonical HOME site data without inventing history.

    A unique documented HOME relationship may still supply exact venue/location.
    When exact venue is not uniquely supportable, a narrower locality-only path is
    allowed only for a canonical target-HOME game with no target assertion, explicit
    reciprocal HOME support, no agreeing reciprocal venue, and one unanimous complete
    locality across the target program's accepted HOME rows for that season.  That
    path leaves venue blank and emits the existing reciprocal-only unresolved-HOME
    provenance marker consumed by the permanent implementation site gate.
    """

    canonical_path = repo / "data/canonical/games.csv"
    assertions_path = repo / "data/evidence/game-assertions.csv"
    source_games_path = repo / "schools" / school_key / "source-games.csv"
    school_venues_path = repo / "schools" / school_key / "venues.csv"
    global_venues_path = repo / "data/reference/venues.csv"

    canonical_fields, canonical_rows = read_csv_table(canonical_path)
    _, assertions = read_game_assertions(repo)
    source_games = (
        chronology_read_csv(source_games_path)
        if source_games_path.is_file()
        else []
    )
    school_venues = chronology_read_csv(school_venues_path)
    global_venues = chronology_read_csv(global_venues_path)

    assertions_by_game: dict[str, list[dict[str, str]]] = {}
    for assertion in assertions:
        game_id = chronology_clean(assertion.get("canonical_game_id"))
        if game_id:
            assertions_by_game.setdefault(game_id, []).append(assertion)

    target_assertion_games = {
        chronology_clean(row.get("canonical_game_id"))
        for row in assertions
        if chronology_clean(row.get("source_program_key")) == school_key
        and chronology_clean(row.get("canonical_game_id"))
        and chronology_clean(row.get("curated_site_type")) not in {"", "UNKNOWN"}
    }

    relationships = _home_relationships(school_venues)
    venues_by_id = {
        chronology_clean(row.get("venue_id")): row
        for row in global_venues
        if chronology_clean(row.get("venue_id"))
    }
    venues_by_key = {
        chronology_clean(row.get("venue_key")): row
        for row in global_venues
        if chronology_clean(row.get("venue_key"))
    }

    applied = 0
    exact_date_matches = 0
    season_only_matches = 0
    locality_only_matches = 0
    skipped_no_reciprocal_home_support = 0
    skipped_no_unique_relationship = 0
    skipped_no_unique_home_locality = 0
    skipped_conflicting_reciprocal_locality = 0
    skipped_reciprocal_known_venue = 0
    skipped_ncaa = 0

    def canonical_home(row: dict[str, str]) -> str:
        site = chronology_clean(row.get("site_type"))
        if site == "TEAM_A_HOME":
            return chronology_clean(row.get("team_a_key"))
        if site == "TEAM_B_HOME":
            return chronology_clean(row.get("team_b_key"))
        return ""

    def full_season_covered(rel: dict[str, str], season_label: str) -> bool:
        if not season_label:
            return False
        season_start = parse_boundary(season_label, end=False)
        season_end = parse_boundary(season_label, end=True)
        rel_start = parse_boundary(rel.get("relationship_start", ""), end=False)
        rel_end = parse_boundary(rel.get("relationship_end", ""), end=True)
        if season_start is None or season_end is None:
            return False
        if rel_start is None and rel_end is None:
            return False
        if rel_start is not None and rel_start > season_start:
            return False
        if rel_end is not None and rel_end < season_end:
            return False
        return True

    for game in canonical_rows:
        if canonical_home(game) != school_key:
            continue

        venue_missing = not (
            chronology_clean(game.get("venue_id"))
            or chronology_clean(game.get("venue_key"))
        )
        location_missing = not (
            chronology_clean(game.get("site_city"))
            and chronology_clean(game.get("site_state"))
        )
        if not (venue_missing or location_missing):
            continue

        game_id = chronology_clean(game.get("canonical_game_id"))
        if not game_id or game_id in target_assertion_games:
            continue

        game_assertions = assertions_by_game.get(game_id, [])
        canonical_site = chronology_clean(game.get("site_type"))
        reciprocal_support: list[dict[str, str]] = []
        for assertion in game_assertions:
            if chronology_clean(assertion.get("source_program_key")) == school_key:
                continue
            if chronology_clean(assertion.get("normalized_opponent_key")) != school_key:
                continue
            _, assertion_home = ingest_school.source_site_to_canonical(assertion)
            if assertion_home != school_key:
                continue
            if not chronology_clean(assertion.get("source_game_id")):
                continue
            reciprocal_support.append(assertion)

        reciprocal_support.sort(
            key=lambda row: (
                chronology_clean(row.get("source_program_key")),
                chronology_clean(row.get("source_game_id")),
            )
        )
        if not reciprocal_support:
            skipped_no_reciprocal_home_support += 1
            continue

        game_day = parse_game_date(game.get("game_date", ""))
        if game_day is not None:
            matches = _dedupe_relationships(
                [rel for rel in relationships if relationship_covers(rel, game_day)]
            )
            match_kind = "exact_date"
        else:
            season_label = chronology_clean(game.get("season_label"))
            matches = _dedupe_relationships(
                [
                    rel
                    for rel in relationships
                    if full_season_covered(rel, season_label)
                ]
            )
            match_kind = "season_only"

        if len(matches) == 1:
            rel = matches[0]
            if not chronology_clean(rel.get("source_basis")):
                raise WorkflowError(
                    f"{game_id}: reciprocal-only HOME chronology relationship lacks source_basis"
                )

            registry, registry_error = _registry_identity(
                rel,
                venues_by_id,
                venues_by_key,
            )
            if registry_error or registry is None:
                raise WorkflowError(
                    f"{game_id}: reciprocal-only HOME chronology registry error: "
                    f"{registry_error or 'unknown'}"
                )

            desired = {
                "venue_id": chronology_clean(registry.get("venue_id")),
                "venue_key": chronology_clean(registry.get("venue_key")),
                "site_city": chronology_clean(registry.get("city")),
                "site_state": chronology_clean(registry.get("state")),
            }
            for field, proposed in desired.items():
                current = chronology_clean(game.get(field))
                if current and current != proposed:
                    raise WorkflowError(
                        f"{game_id}: reciprocal-only HOME chronology refuses to overwrite "
                        f"{field}={current!r} with {proposed!r}"
                    )
                if not current:
                    game[field] = proposed

            marker = (
                "[RECIPROCAL_ONLY_HOME_CHRONOLOGY_BACKFILL "
                f"target={school_key} venue_key={desired['venue_key']}; "
                "canonical HOME supplied by reciprocal evidence; venue/location supplied "
                "by documented target-school HOME chronology]"
            )
            notes = game.get("notes", "")
            if marker not in notes:
                game["notes"] = (
                    notes.rstrip()
                    + (" | " if notes.strip() else "")
                    + marker
                )

            applied += 1
            if match_kind == "exact_date":
                exact_date_matches += 1
            else:
                season_only_matches += 1
            continue

        # The unresolved-HOME venue exception is reciprocal-only: a target assertion
        # (including UNKNOWN H/A/N) must use its own reconciliation-backed path.
        if any(
            chronology_clean(assertion.get("source_program_key")) == school_key
            for assertion in game_assertions
        ):
            skipped_no_unique_relationship += 1
            continue

        if chronology_clean(game.get("game_type")).upper() == "NCAA_TOURNAMENT":
            skipped_ncaa += 1
            continue

        if any(
            chronology_clean(assertion.get("curated_venue_name"))
            for assertion in reciprocal_support
        ):
            skipped_reciprocal_known_venue += 1
            continue

        season_label = chronology_clean(game.get("season_label"))
        season_home_rows = [
            row
            for row in source_games
            if chronology_clean(row.get("season_label")) == season_label
            and chronology_clean(row.get("curated_site_type")).upper()
            == "SOURCE_PROGRAM_HOME"
        ]
        if not season_home_rows:
            skipped_no_unique_relationship += 1
            continue

        if any(
            not chronology_clean(row.get("city"))
            or not chronology_clean(row.get("state"))
            for row in season_home_rows
        ):
            skipped_no_unique_home_locality += 1
            continue

        home_localities = {
            (
                chronology_clean(row.get("city")),
                chronology_clean(row.get("state")),
            )
            for row in season_home_rows
        }
        if len(home_localities) != 1:
            skipped_no_unique_home_locality += 1
            continue

        locality = next(iter(home_localities))
        reciprocal_localities = {
            (
                chronology_clean(assertion.get("city")),
                chronology_clean(assertion.get("state")),
            )
            for assertion in reciprocal_support
            if chronology_clean(assertion.get("city"))
            and chronology_clean(assertion.get("state"))
        }
        if reciprocal_localities and reciprocal_localities != {locality}:
            skipped_conflicting_reciprocal_locality += 1
            continue

        for field, proposed in (
            ("site_city", locality[0]),
            ("site_state", locality[1]),
        ):
            current = chronology_clean(game.get(field))
            if current and current != proposed:
                raise WorkflowError(
                    f"{game_id}: reciprocal-only HOME locality refuses to overwrite "
                    f"{field}={current!r} with {proposed!r}"
                )
            if not current:
                game[field] = proposed

        reciprocal = reciprocal_support[0]
        marker = (
            "[RECIPROCAL_ONLY_UNRESOLVED_HOME_VENUE "
            f"target={school_key} "
            f"reciprocal={chronology_clean(reciprocal.get('source_program_key'))}/"
            f"{chronology_clean(reciprocal.get('source_game_id'))}]"
        )
        notes = game.get("notes", "")
        if marker not in notes:
            game["notes"] = (
                notes.rstrip()
                + (" | " if notes.strip() else "")
                + marker
            )

        applied += 1
        locality_only_matches += 1

    if applied:
        write_csv_preserving_format(canonical_path, canonical_fields, canonical_rows)

    return {
        "applied_games": applied,
        "exact_date_matches": exact_date_matches,
        "season_only_matches": season_only_matches,
        "locality_only_matches": locality_only_matches,
        "skipped_no_reciprocal_home_support": skipped_no_reciprocal_home_support,
        "skipped_no_unique_relationship": skipped_no_unique_relationship,
        "skipped_no_unique_home_locality": skipped_no_unique_home_locality,
        "skipped_conflicting_reciprocal_locality": skipped_conflicting_reciprocal_locality,
        "skipped_reciprocal_known_venue": skipped_reciprocal_known_venue,
        "skipped_ncaa": skipped_ncaa,
    }


def backfill_resolved_target_home_chronology(
    repo: Path,
    school_key: str,
) -> dict[str, int]:
    """Fill canonical HOME venue/location after a resolved target-source H/A/N conflict.

    This path is deliberately canonical-only. It applies when the canonical game
    already identifies the target school as HOME, exactly one target assertion
    disagrees with that canonical H/A/N, and a durable resolved site_type
    discrepancy preserves the canonical value. Exactly one documented target HOME
    relationship must cover the game date/season and resolve to complete global
    venue geography. Source and assertion evidence remain unchanged.
    """

    canonical_path = repo / "data/canonical/games.csv"
    assertions_path = repo / "data/evidence/game-assertions.csv"
    discrepancies_path = repo / "data/reconciliation/discrepancies.csv"
    school_venues_path = repo / "schools" / school_key / "venues.csv"
    global_venues_path = repo / "data/reference/venues.csv"

    canonical_fields, canonical_rows = read_csv_table(canonical_path)
    _, assertions = read_game_assertions(repo)
    discrepancies = chronology_read_csv(discrepancies_path)
    school_venues = chronology_read_csv(school_venues_path)
    global_venues = chronology_read_csv(global_venues_path)

    assertions_by_game: dict[str, list[dict[str, str]]] = {}
    for assertion in assertions:
        game_id = chronology_clean(assertion.get("canonical_game_id"))
        if game_id:
            assertions_by_game.setdefault(game_id, []).append(assertion)

    discrepancies_by_game: dict[str, list[dict[str, str]]] = {}
    for discrepancy in discrepancies:
        game_id = chronology_clean(discrepancy.get("canonical_game_id"))
        if game_id:
            discrepancies_by_game.setdefault(game_id, []).append(discrepancy)

    relationships = _home_relationships(school_venues)
    venues_by_id = {
        chronology_clean(row.get("venue_id")): row
        for row in global_venues
        if chronology_clean(row.get("venue_id"))
    }
    venues_by_key = {
        chronology_clean(row.get("venue_key")): row
        for row in global_venues
        if chronology_clean(row.get("venue_key"))
    }

    applied = 0
    exact_date_matches = 0
    season_only_matches = 0
    skipped_no_resolved_site_conflict = 0
    skipped_agreeing_site_evidence = 0
    skipped_conflicting_target_site_evidence = 0
    skipped_no_unique_relationship = 0

    def canonical_home(row: dict[str, str]) -> str:
        site = chronology_clean(row.get("site_type"))
        if site == "TEAM_A_HOME":
            return chronology_clean(row.get("team_a_key"))
        if site == "TEAM_B_HOME":
            return chronology_clean(row.get("team_b_key"))
        return ""

    def full_season_covered(rel: dict[str, str], season_label: str) -> bool:
        if not season_label:
            return False
        season_start = parse_boundary(season_label, end=False)
        season_end = parse_boundary(season_label, end=True)
        rel_start = parse_boundary(rel.get("relationship_start", ""), end=False)
        rel_end = parse_boundary(rel.get("relationship_end", ""), end=True)
        if season_start is None or season_end is None:
            return False
        if rel_start is None and rel_end is None:
            return False
        if rel_start is not None and rel_start > season_start:
            return False
        if rel_end is not None and rel_end < season_end:
            return False
        return True

    for game in canonical_rows:
        if canonical_home(game) != school_key:
            continue

        venue_missing = not (
            chronology_clean(game.get("venue_id"))
            or chronology_clean(game.get("venue_key"))
        )
        location_missing = not (
            chronology_clean(game.get("site_city"))
            and chronology_clean(game.get("site_state"))
        )
        if not (venue_missing or location_missing):
            continue

        game_id = chronology_clean(game.get("canonical_game_id"))
        if not game_id:
            continue

        game_assertions = assertions_by_game.get(game_id, [])
        target_assertions = [
            row
            for row in game_assertions
            if chronology_clean(row.get("source_program_key")) == school_key
        ]
        if len(target_assertions) != 1:
            continue

        target_assertion = target_assertions[0]
        target_site, _ = ingest_school.source_site_to_canonical(target_assertion)
        canonical_site = chronology_clean(game.get("site_type"))
        if target_site in {"", "UNKNOWN", canonical_site}:
            continue

        resolved_conflicts = [
            row
            for row in discrepancies_by_game.get(game_id, [])
            if chronology_clean(row.get("field_name")) == "site_type"
            and chronology_clean(row.get("source_a_program_key")) == school_key
            and chronology_clean(row.get("source_a_value")) == target_site
            and chronology_clean(row.get("canonical_value")) == canonical_site
            and chronology_clean(row.get("status")).upper() == "RESOLVED"
            and chronology_clean(row.get("resolution_basis"))
        ]
        if len(resolved_conflicts) != 1:
            skipped_no_resolved_site_conflict += 1
            continue

        agreeing_site_evidence = False
        for assertion in game_assertions:
            assertion_site, _ = ingest_school.source_site_to_canonical(assertion)
            if assertion_site != canonical_site:
                continue
            if chronology_clean(assertion.get("curated_venue_name")):
                agreeing_site_evidence = True
                break
            if (
                chronology_clean(assertion.get("city"))
                and chronology_clean(assertion.get("state"))
            ):
                agreeing_site_evidence = True
                break
        if agreeing_site_evidence:
            skipped_agreeing_site_evidence += 1
            continue

        game_day = parse_game_date(game.get("game_date", ""))
        if game_day is not None:
            matches = _dedupe_relationships(
                [rel for rel in relationships if relationship_covers(rel, game_day)]
            )
            match_kind = "exact_date"
        else:
            season_label = chronology_clean(game.get("season_label"))
            matches = _dedupe_relationships(
                [
                    rel
                    for rel in relationships
                    if full_season_covered(rel, season_label)
                ]
            )
            match_kind = "season_only"

        if len(matches) != 1:
            skipped_no_unique_relationship += 1
            continue

        rel = matches[0]
        if not chronology_clean(rel.get("source_basis")):
            raise WorkflowError(
                f"{game_id}: resolved-target HOME chronology relationship lacks source_basis"
            )

        registry, registry_error = _registry_identity(
            rel,
            venues_by_id,
            venues_by_key,
        )
        if registry_error or registry is None:
            raise WorkflowError(
                f"{game_id}: resolved-target HOME chronology registry error: "
                f"{registry_error or 'unknown'}"
            )

        desired = {
            "venue_id": chronology_clean(registry.get("venue_id")),
            "venue_key": chronology_clean(registry.get("venue_key")),
            "site_city": chronology_clean(registry.get("city")),
            "site_state": chronology_clean(registry.get("state")),
        }

        # A resolved H/A/N decision does not erase preserved exact-game physical-site
        # evidence from the losing target assertion.  HOME chronology may fill only
        # when that evidence does not contradict the proposed venue/locality.
        target_city = chronology_clean(target_assertion.get("city"))
        target_state = chronology_clean(target_assertion.get("state"))
        if (
            (target_city and target_city != desired["site_city"])
            or (target_state and target_state != desired["site_state"])
        ):
            skipped_conflicting_target_site_evidence += 1
            continue

        target_venue = chronology_clean(
            target_assertion.get("curated_venue_name")
        )
        if target_venue:
            def venue_label(value: str) -> str:
                return re.sub(r"[^a-z0-9]+", "", chronology_clean(value).casefold())

            accepted_labels = {
                venue_label(value)
                for value in (
                    rel.get("canonical_name", ""),
                    rel.get("venue_key", ""),
                    registry.get("display_name", ""),
                    registry.get("venue_key", ""),
                )
                if chronology_clean(value)
            }
            for alias in re.split(r"[|;]", chronology_clean(rel.get("aliases", ""))):
                if chronology_clean(alias):
                    accepted_labels.add(venue_label(alias))
            if venue_label(target_venue) not in accepted_labels:
                skipped_conflicting_target_site_evidence += 1
                continue

        for field, proposed in desired.items():
            current = chronology_clean(game.get(field))
            if current and current != proposed:
                raise WorkflowError(
                    f"{game_id}: resolved-target HOME chronology refuses to overwrite "
                    f"{field}={current!r} with {proposed!r}"
                )
            if not current:
                game[field] = proposed

        marker = (
            "[RESOLVED_TARGET_HOME_CHRONOLOGY_BACKFILL "
            f"target={school_key} "
            f"source_game_id={chronology_clean(target_assertion.get('source_game_id'))} "
            f"venue_key={desired['venue_key']}; "
            "canonical HOME preserved by resolved target-source site discrepancy; "
            "venue/location supplied by documented target-school HOME chronology]"
        )
        notes = game.get("notes", "")
        if marker not in notes:
            game["notes"] = (
                notes.rstrip()
                + (" | " if notes.strip() else "")
                + marker
            )

        applied += 1
        if match_kind == "exact_date":
            exact_date_matches += 1
        else:
            season_only_matches += 1

    if applied:
        write_csv_preserving_format(canonical_path, canonical_fields, canonical_rows)

    return {
        "applied_games": applied,
        "exact_date_matches": exact_date_matches,
        "season_only_matches": season_only_matches,
        "skipped_no_resolved_site_conflict": skipped_no_resolved_site_conflict,
        "skipped_agreeing_site_evidence": skipped_agreeing_site_evidence,
        "skipped_conflicting_target_site_evidence": (
            skipped_conflicting_target_site_evidence
        ),
        "skipped_no_unique_relationship": skipped_no_unique_relationship,
    }



def annotate_reciprocal_only_unknown_site_provenance(
    repo: Path,
    school_key: str,
) -> dict[str, int]:
    """Record provenance for canonical UNKNOWN site rows backed only by reciprocal evidence.

    This does not infer or change H/A/N, venue, or location. It applies only when the
    target school has no assertion for the canonical game, exactly one reciprocal
    assertion exists, and that reciprocal assertion itself carries no usable H/A/N
    classification. The marker makes the preserved canonical UNKNOWN explicit rather
    than silent.
    """

    canonical_path = repo / "data/canonical/games.csv"
    assertions_path = repo / "data/evidence/game-assertions.csv"

    canonical_fields, canonical_rows = read_csv_table(canonical_path)
    _, assertions = read_game_assertions(repo)

    assertions_by_game: dict[str, list[dict[str, str]]] = {}
    for assertion in assertions:
        game_id = chronology_clean(assertion.get("canonical_game_id"))
        if game_id:
            assertions_by_game.setdefault(game_id, []).append(assertion)

    annotated_games = 0
    already_annotated = 0

    for game in canonical_rows:
        if school_key not in {
            chronology_clean(game.get("team_a_key")),
            chronology_clean(game.get("team_b_key")),
        }:
            continue

        if chronology_clean(game.get("site_type")).upper() not in {"", "UNKNOWN"}:
            continue

        game_id = chronology_clean(game.get("canonical_game_id"))
        if not game_id:
            continue

        game_assertions = assertions_by_game.get(game_id, [])
        if any(
            chronology_clean(assertion.get("source_program_key")) == school_key
            for assertion in game_assertions
        ):
            continue

        reciprocal = [
            assertion
            for assertion in game_assertions
            if chronology_clean(assertion.get("source_program_key"))
            and chronology_clean(assertion.get("source_program_key")) != school_key
        ]
        if len(reciprocal) != 1:
            continue

        assertion = reciprocal[0]
        if chronology_clean(assertion.get("curated_site_type")).upper() not in {
            "",
            "UNKNOWN",
        }:
            continue

        reciprocal_program = chronology_clean(assertion.get("source_program_key"))
        reciprocal_game_id = chronology_clean(assertion.get("source_game_id"))
        if not reciprocal_program or not reciprocal_game_id:
            continue

        provenance = (
            "[RECIPROCAL_ONLY_UNKNOWN_SITE_PROVENANCE "
            f"target={school_key} "
            f"reciprocal={reciprocal_program}/{reciprocal_game_id}]"
        )

        notes = game.get("notes", "")
        if provenance in notes:
            already_annotated += 1
            continue

        game["notes"] = (
            notes.rstrip()
            + (" | " if notes.strip() else "")
            + provenance
        )
        annotated_games += 1

    if annotated_games:
        write_csv_preserving_format(
            canonical_path,
            canonical_fields,
            canonical_rows,
        )

    return {
        "annotated_games": annotated_games,
        "already_annotated": already_annotated,
    }


def _single_game_correction_snapshot(
    repo: Path, school: str,
) -> dict[str, tuple[list[str], list[dict[str, str]]]]:
    paths = {
        "source": repo / "schools" / school / "source-games.csv",
        "canonical": repo / "data/canonical/games.csv",
        "assertion": repo / "data/evidence/game-assertions.csv",
        "discrepancy": repo / "data/reconciliation/discrepancies.csv",
    }
    return {key: read_csv_table(path) for key, path in paths.items()}


def _prove_single_game_correction_boundary(
    before: dict[str, tuple[list[str], list[dict[str, str]]]],
    after: dict[str, tuple[list[str], list[dict[str, str]]]],
    *,
    source_id: str, game_id: str, school: str,
    expect_source_change: bool = True,
) -> None:
    """Reject additions/deletions or changes to ANY other canonical/source evidence."""
    keys = {
        "canonical": "canonical_game_id",
        "discrepancy": "discrepancy_id",
        "source": "source_game_id",
        "assertion": "assertion_id",
    }
    changed_counts: dict[str, int] = {}
    for kind, field in keys.items():
        old_fields, old_rows = before[kind]
        new_fields, new_rows = after[kind]
        old_ids = [row.get(field, "") for row in old_rows]
        new_ids = [row.get(field, "") for row in new_rows]
        if (
            old_fields != new_fields or old_ids != new_ids
            or not all(old_ids) or len(set(old_ids)) != len(old_ids)
        ):
            raise WorkflowError(
                f"single-game correction changed {kind} row IDs/order/schema"
            )
        altered = [
            (prior, current) for prior, current in zip(old_rows, new_rows)
            if prior != current
        ]
        if kind == "discrepancy":
            if altered:
                raise WorkflowError(
                    "single-game correction created/changed unrelated discrepancies"
                )
            continue
        changed_counts[kind] = len(altered)
        if not altered:
            continue
        if len(altered) != 1:
            raise WorkflowError(
                f"single-game correction changed multiple {kind} rows"
            )
        prior, current = altered[0]
        if kind == "source":
            if not expect_source_change:
                raise WorkflowError(
                    "single-game identity-only correction changed staged source row"
                )
            authorized = (
                prior.get(field) == current.get(field) == source_id
                and prior.get("raw_text") == current.get("raw_text")
                and prior.get("source_opponent_label")
                    == current.get("source_opponent_label")
                and all(
                    prior.get(key) == current.get(key)
                    for key in set(old_fields) - {"notes"}
                )
            )
        elif kind == "canonical":
            # Identity repointing may reverse lexicographic teams/scores and
            # home designations; the reviewed site patch controls geography.
            allowed = {
                "team_a_key", "team_b_key", "team_a_score", "team_b_score",
                "result_winner_team_key", "site_type",
                "designated_home_team_key", "site_city", "site_state",
                "venue_key", "venue_id", "notes",
            }
            authorized = (
                prior.get(field) == current.get(field) == game_id
                and all(
                    prior.get(key) == current.get(key)
                    for key in set(old_fields) - allowed
                )
            )
        else:
            # Only metadata copied from the frozen changed source and the
            # owner-reviewed site outcome may change in the linked assertion.
            allowed = {
                "normalized_opponent_key", "normalized_opponent_name",
                "opponent_current_d1", "state", "notes",
            }
            authorized = (
                prior.get("source_program_key") == school
                and current.get("source_program_key") == school
                and prior.get("source_game_id")
                    == current.get("source_game_id") == source_id
                and prior.get("canonical_game_id")
                    == current.get("canonical_game_id") == game_id
                and all(
                    prior.get(key) == current.get(key)
                    for key in set(old_fields) - allowed
                )
            )
        if not authorized:
            raise WorkflowError(
                f"single-game correction changed unauthorized {kind} evidence"
            )
    for kind in ("source", "canonical", "assertion"):
        expected = 0 if kind == "source" and not expect_source_change else 1
        if changed_counts.get(kind, 0) != expected:
            raise WorkflowError(
                f"single-game correction requires {expected} changed {kind} row(s), "
                f"got {changed_counts.get(kind, 0)}"
            )


def _prove_multi_game_identity_correction_boundary(
    before: dict[str, tuple[list[str], list[dict[str, str]]]],
    after: dict[str, tuple[list[str], list[dict[str, str]]]],
    *, bindings: dict[str, str], school: str,
) -> None:
    """Reject any change outside the exact multi-game identity-only population."""
    if len(bindings) < 2 or len(set(bindings.values())) != len(bindings):
        raise WorkflowError("multi-game identity correction requires unique source/game bindings")
    target_sources=set(bindings); target_games=set(bindings.values())
    keys={"canonical":"canonical_game_id","discrepancy":"discrepancy_id","source":"source_game_id","assertion":"assertion_id"}
    changed_canonical:set[str]=set(); changed_assertions:set[str]=set()
    for kind, field in keys.items():
        old_fields, old_rows = before[kind]; new_fields, new_rows = after[kind]
        old_ids=[row.get(field,"") for row in old_rows]; new_ids=[row.get(field,"") for row in new_rows]
        if old_fields != new_fields or old_ids != new_ids or not all(old_ids) or len(set(old_ids)) != len(old_ids):
            raise WorkflowError(f"multi-game identity correction changed {kind} row IDs/order/schema")
        altered=[(prior,current) for prior,current in zip(old_rows,new_rows) if prior != current]
        if kind in {"source","discrepancy"}:
            if altered: raise WorkflowError(f"multi-game identity correction changed unauthorized {kind} rows")
            continue
        for prior,current in altered:
            if kind == "canonical":
                game_id=current.get("canonical_game_id","")
                allowed={"team_a_key","team_b_key","team_a_score","team_b_score","result_winner_team_key","site_type","designated_home_team_key","notes"}
                authorized=(prior.get("canonical_game_id") == game_id and game_id in target_games and all(prior.get(key)==current.get(key) for key in set(old_fields)-allowed))
                if authorized: changed_canonical.add(game_id)
            else:
                source_id=current.get("source_game_id",""); game_id=current.get("canonical_game_id","")
                allowed={"normalized_opponent_key","normalized_opponent_name"}
                authorized=(prior.get("source_program_key")==school and current.get("source_program_key")==school
                    and prior.get("source_game_id")==source_id and source_id in target_sources
                    and prior.get("canonical_game_id")==game_id and bindings.get(source_id)==game_id
                    and all(prior.get(key)==current.get(key) for key in set(old_fields)-allowed))
                if authorized: changed_assertions.add(source_id)
            if not authorized: raise WorkflowError(f"multi-game identity correction changed unauthorized {kind} evidence")
    if changed_canonical != target_games or changed_assertions != target_sources:
        raise WorkflowError("multi-game identity correction did not change exactly the sealed target rows")


def _execute_single_game_correction(
    repo: Path,
    approved: dict[str, Any],
) -> dict[str, Any]:
    school = approved["school_key"]
    if _validated_correction_freeze_bytes(repo, school) is None:
        raise WorkflowError("single-game correction lacks trusted Integration Freeze")
    summary = approved.get("summary", {})
    transaction_kind = summary.get("correction_transaction_kind", "")
    if transaction_kind not in SINGLE_GAME_CORRECTION_KINDS:
        raise WorkflowError("invalid sealed single-game correction transaction kind")
    requires_site = transaction_kind == "SINGLE_GAME_IDENTITY_SITE"
    sid = summary.get("correction_source_game_id", "")
    gid = summary.get("correction_canonical_game_id", "")
    items = approved.get("decisions", [])
    expected_categories = {"correction_identity_patch"}
    if requires_site:
        expected_categories.add("correction_site_patch")
    if (
        not sid or not gid
        or len(items) != (2 if requires_site else 1)
        or {row.get("category") for row in items} != expected_categories
        or any(
            row.get("source_game_id") != sid
            or row.get("canonical_game_id") != gid
            for row in items
        )
        or any(
            row.get("decision") != (
                "APPLY_CORRECTION_IDENTITY_PATCH"
                if row.get("category") == "correction_identity_patch"
                else "APPLY_CANONICAL_PATCH"
            )
            for row in items
        )
    ):
        raise WorkflowError("invalid sealed single-game correction-only scope")

    before = _single_game_correction_snapshot(repo, school)
    before_site = capture_correction_site_report(repo, school)
    print("\n=== correction-only identity retarget ===")
    identity = apply_pre_ingest_correction_identity_patches(repo, approved)
    print(json.dumps(identity, sort_keys=True))
    print("\n=== correction-only canonical site and assertion reconciliation ===")
    reconciliation = apply_reconciliation_decisions(repo, approved)
    print(json.dumps(reconciliation, sort_keys=True))
    expected_site_patches = 1 if requires_site else 0
    if (
        identity.get("correction_identity_patches") != 1
        or reconciliation.get("correction_site_patches", 0) != expected_site_patches
    ):
        raise WorkflowError(
            "single-game correction did not apply the exact sealed correction patches"
        )
    after = _single_game_correction_snapshot(repo, school)
    _prove_single_game_correction_boundary(
        before,
        after,
        source_id=sid,
        game_id=gid,
        school=school,
        expect_source_change=requires_site,
    )
    print("PASS: exact one-game correction delta; no other rows changed")

    archive = archive_approved_plan(repo, approved)
    print(f"Archived sealed decisions: {archive.relative_to(repo)}")
    print("\n=== deterministic site build ===")
    site_output = run(
        [sys.executable, str(_runtime_tool("build_site_data.py")), str(repo), "--apply"],
        cwd=repo, label="site build apply",
    )
    first = site_hashes(repo)
    run(
        [sys.executable, str(_runtime_tool("build_site_data.py")), str(repo), "--apply"],
        cwd=repo, label="site build determinism replay", echo=False,
    )
    if first != site_hashes(repo):
        raise WorkflowError("correction site build was not deterministic")
    site_proof = prove_correction_site_nonregression(
        before_site, capture_correction_site_report(repo, school), gid,
    )
    print(
        "PASS: correction site nonregression; inherited full-gate status: "
        + site_proof["corrected_site_status"]
    )
    return {
        "correction_site_nonregression": site_proof,
        "correction_identity_patches": identity,
        "reconciliation": reconciliation,
        "transaction_kind": transaction_kind,
        "archive": archive.relative_to(repo).as_posix(),
        "site_output": site_output,
    }


def _execute_multi_game_identity_correction(
    repo: Path, approved: dict[str, Any],
) -> dict[str, Any]:
    school=approved["school_key"]
    if _validated_correction_freeze_bytes(repo, school) is None:
        raise WorkflowError("multi-game correction lacks trusted Integration Freeze")
    summary=approved.get("summary", {})
    if summary.get("correction_transaction_kind") != MULTI_GAME_IDENTITY_CORRECTION_KIND:
        raise WorkflowError("invalid sealed multi-game correction transaction kind")
    binding_rows=_correction_summary_bindings(summary); bindings=dict(binding_rows); items=approved.get("decisions", [])
    if (len(items) != len(bindings)
        or any(item.get("category") != "correction_identity_patch" for item in items)
        or any(item.get("decision") != "APPLY_CORRECTION_IDENTITY_PATCH" for item in items)
        or {(str(item.get("source_game_id","")).strip(),str(item.get("canonical_game_id","")).strip()) for item in items} != set(binding_rows)):
        raise WorkflowError("invalid sealed multi-game identity-only correction scope")
    before=_single_game_correction_snapshot(repo, school); before_site=capture_correction_site_report(repo, school)
    print("\n=== bounded multi-game correction identity retarget ===")
    identity=apply_pre_ingest_correction_identity_patches(repo, approved); print(json.dumps(identity, sort_keys=True))
    print("\n=== bounded multi-game correction reconciliation ===")
    reconciliation=apply_reconciliation_decisions(repo, approved); print(json.dumps(reconciliation, sort_keys=True))
    if identity.get("correction_identity_patches") != len(bindings) or reconciliation.get("correction_site_patches",0) != 0:
        raise WorkflowError("multi-game correction did not apply the exact sealed identity population")
    after=_single_game_correction_snapshot(repo, school)
    _prove_multi_game_identity_correction_boundary(before, after, bindings=bindings, school=school)
    print("PASS: exact multi-game identity-only delta; no unrelated rows changed")
    archive=archive_approved_plan(repo, approved); print(f"Archived sealed decisions: {archive.relative_to(repo)}")
    print("\n=== deterministic site build ===")
    site_output=run([sys.executable,str(_runtime_tool("build_site_data.py")),str(repo),"--apply"],cwd=repo,label="site build apply")
    first=site_hashes(repo)
    run([sys.executable,str(_runtime_tool("build_site_data.py")),str(repo),"--apply"],cwd=repo,label="site build determinism replay",echo=False)
    if first != site_hashes(repo): raise WorkflowError("correction site build was not deterministic")
    site_proof=prove_correction_site_nonregression(before_site,capture_correction_site_report(repo,school),sorted(bindings.values()))
    print("PASS: correction site nonregression; inherited full-gate status: "+site_proof["corrected_site_status"])
    return {"correction_site_nonregression":site_proof,"correction_identity_patches":identity,"reconciliation":reconciliation,"transaction_kind":MULTI_GAME_IDENTITY_CORRECTION_KIND,"archive":archive.relative_to(repo).as_posix(),"site_output":site_output}



def _git_show_package_member(
    repo: Path,
    commit: str,
    school: str,
    name: str,
) -> bytes:
    result = subprocess.run(
        ["git", "show", f"{commit}:schools/{school}/{name}"],
        cwd=repo,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if result.returncode:
        raise WorkflowError(
            "cannot read immutable package-only correction baseline: "
            + result.stderr.decode("utf-8", "replace").strip()
        )
    return result.stdout


def _execute_package_only_correction(
    repo: Path,
    approved: dict[str, Any],
) -> dict[str, Any]:
    """Verify and release one zero-source package-only conference correction."""

    school = approved["school_key"]
    payload = _validated_correction_freeze_bytes(repo, school)
    if payload is None:
        raise WorkflowError(
            "package-only correction lacks trusted Integration Freeze"
        )
    manifest = json.loads(payload)
    summary = approved.get("summary", {})
    if (
        summary.get("correction_transaction_kind")
        != PACKAGE_ONLY_CORRECTION_KIND
        or summary.get("correction_package_members")
        != list(PACKAGE_ONLY_CORRECTION_MEMBERS)
        or manifest.get("correction_mode") != PACKAGE_ONLY_CORRECTION_MODE
        or manifest.get("correction_package_members")
        != list(PACKAGE_ONLY_CORRECTION_MEMBERS)
        or manifest.get("correction_source_game_ids") != []
        or approved.get("decisions") != []
    ):
        raise WorkflowError("invalid sealed package-only correction scope")
    if (
        summary.get("correction_diff_sha256")
        != manifest.get("correction_diff_sha256")
    ):
        raise WorkflowError(
            "package-only correction diff authority changed before sealed apply"
        )

    research_base = str(manifest.get("research_base_sha", "")).strip()
    school_dir = repo / "schools" / school
    changed_members: list[str] = []
    for name in REQUIRED_PACKAGE_FILES:
        current = (school_dir / name).read_bytes()
        baseline = _git_show_package_member(
            repo, research_base, school, name
        )
        if current != baseline:
            changed_members.append(name)
    if changed_members != list(PACKAGE_ONLY_CORRECTION_MEMBERS):
        raise WorkflowError(
            "package-only correction baseline delta changed: "
            + json.dumps(changed_members)
        )

    before_games = _single_game_correction_snapshot(repo, school)
    before_site = capture_correction_site_report(repo, school)

    archive = archive_approved_plan(repo, approved)
    print(f"Archived sealed decisions: {archive.relative_to(repo)}")

    print("\n=== deterministic site build ===")
    site_output = run(
        [
            sys.executable,
            str(_runtime_tool("build_site_data.py")),
            str(repo),
            "--apply",
        ],
        cwd=repo,
        label="site build apply",
    )
    first = site_hashes(repo)
    run(
        [
            sys.executable,
            str(_runtime_tool("build_site_data.py")),
            str(repo),
            "--apply",
        ],
        cwd=repo,
        label="site build determinism replay",
        echo=False,
    )
    if first != site_hashes(repo):
        raise WorkflowError(
            "package-only correction site build was not deterministic"
        )

    after_games = _single_game_correction_snapshot(repo, school)
    if before_games != after_games:
        raise WorkflowError(
            "package-only correction changed source/canonical/assertion/discrepancy state"
        )
    site_proof = prove_package_only_site_nonregression(
        before_site,
        capture_correction_site_report(repo, school),
    )
    print(
        "PASS: package-only correction changed no game/site-bearing state; "
        "inherited full-gate status: "
        + site_proof["corrected_site_status"]
    )
    return {
        "correction_site_nonregression": site_proof,
        "transaction_kind": PACKAGE_ONLY_CORRECTION_KIND,
        "correction_package_members": list(PACKAGE_ONLY_CORRECTION_MEMBERS),
        "archive": archive.relative_to(repo).as_posix(),
        "site_output": site_output,
    }


def _authenticated_zero_delta_execution_context(
    repo: Path,
    approved: dict[str, Any],
) -> dict[str, Any] | None:
    """Authenticate the narrow metadata-only execution exception fail-closed."""

    summary = approved.get("summary")
    if not isinstance(summary, dict) or (
        summary.get("expansion_transaction_kind") != ZERO_DELTA_METADATA_ONLY_KIND
    ):
        return None
    if approved.get("decisions"):
        raise WorkflowError(
            "zero-delta metadata-only execution unexpectedly carries decisions"
        )
    unexpected = {
        field: int(summary.get(field, 0) or 0)
        for field in ZERO_DELTA_REQUIRED_ZERO_SUMMARY_FIELDS
        if int(summary.get(field, 0) or 0) != 0
    }
    if unexpected:
        raise WorkflowError(
            "zero-delta metadata-only execution surfaced historical work: "
            + json.dumps(unexpected, sort_keys=True)
        )
    try:
        context = authenticate_zero_delta_expansion(repo, approved["school_key"])
    except ZeroDeltaExpansionError as exc:
        raise WorkflowError(str(exc)) from exc
    if context is None or context.get("kind") != ZERO_DELTA_METADATA_ONLY_KIND:
        raise WorkflowError(
            "zero-delta metadata-only plan lacks authenticated zero-delta authority"
        )
    expected_count = int(summary.get("zero_delta_inherited_source_game_count", -1))
    if expected_count != int(context.get("inherited_source_game_count", -2)):
        raise WorkflowError(
            "zero-delta metadata-only inherited source population changed"
        )
    try:
        population = normalized_inherited_discrepancies(
            summary["zero_delta_excluded_discrepancy_population"]
        )
        if len(population) != int(summary["inherited_unrelated_reviews_excluded"]):
            raise ValueError("inherited discrepancy population count differs")
        if summary.get("inherited_stale_accomplishment_blockers_excluded") not in (0, 1):
            raise ValueError("unexpected inherited accomplishment blocker count")
        if int(summary.get("inherited_accomplishment_decisions_excluded", -1)) != 0:
            raise ValueError("unapproved inherited accomplishment decision")
    except (KeyError, ValueError, TypeError, ZeroDeltaExpansionError) as exc:
        raise WorkflowError("zero-delta execution lacks exact inherited-debt authority") from exc
    return context


def _zero_delta_historical_state_snapshot(
    repo: Path,
    school_key: str,
) -> dict[str, str]:
    """Hash historical/shared rows that a metadata-only expansion may not mutate."""

    # Protect the complete tracked shared-data and target-package surfaces,
    # including coverage/accounting, registry rows, and local assertion mirrors.
    # The sole explicitly administrative exception is the approved-plan archive,
    # which is separately constrained by the transactional changed-path guard.
    tracked = [
        name for name in git(
            repo, "ls-files", "-z", "--cached", "--", "data", f"schools/{school_key}"
        ).split("\0") if name
    ]
    paths = sorted(
        name for name in tracked
        if not name.startswith("data/reconciliation/onboarding-decisions/")
    )
    required = set(ZERO_DELTA_HISTORICAL_GLOBAL_PATHS) | {
        f"schools/{school_key}/{name}" for name in REQUIRED_PACKAGE_FILES
    }
    if not required.issubset(paths):
        raise WorkflowError("zero-delta historical-state proof lacks required files")
    snapshot: dict[str, str] = {}
    for relative in paths:
        path = repo / relative
        if not path.is_file():
            raise WorkflowError(
                "zero-delta historical-state proof is missing tracked path: " + relative
            )
        snapshot[relative] = file_sha(path)
    return snapshot


def _assert_zero_delta_historical_state_unchanged(
    before: dict[str, str],
    after: dict[str, str],
) -> dict[str, Any]:
    """Reject any historical/shared mutation hidden behind zero-delta compatibility."""

    changed = sorted(
        path for path in set(before) | set(after)
        if before.get(path) != after.get(path)
    )
    if changed:
        raise WorkflowError(
            "zero-delta metadata-only execution changed inherited historical state: "
            + ", ".join(changed)
        )
    payload = json.dumps(before, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return {
        "status": "PASS",
        "tracked_path_count": len(before),
        "snapshot_sha256": hashlib.sha256(payload).hexdigest(),
    }



def _assert_zero_delta_ingestion_dry_run(
    output: str,
    approved: dict[str, Any],
    context: dict[str, Any],
) -> dict[str, Any]:
    """Prove ingestion has only the inherited reviews excluded by Stage 2."""

    summary = approved.get("summary")
    if (
        not isinstance(summary, dict)
        or summary.get("expansion_transaction_kind") != ZERO_DELTA_METADATA_ONLY_KIND
        or context.get("kind") != ZERO_DELTA_METADATA_ONLY_KIND
        or approved.get("decisions")
        or int(summary.get("discrepancies_to_add", -1)) != 0
    ):
        raise WorkflowError("zero-delta ingestion audit lacks projected no-work authority")

    if (
        "DRY RUN COMPLETE: no files changed." not in output
        or not re.search(r"(?m)^Mode:\s+DRY RUN\s*$", output)
    ):
        raise WorkflowError("zero-delta ingestion audit did not complete a dry run")

    def count(label: str) -> int:
        matches = re.findall(
            rf"(?m)^{re.escape(label)}:\s*([0-9][0-9,]*)\s*$",
            output,
        )
        if len(matches) != 1:
            raise WorkflowError(
                "zero-delta ingestion audit has missing/ambiguous count: " + label
            )
        return int(matches[0].replace(",", ""))

    expected = {
        "Source rows": int(summary.get("source_rows", -1)),
        "Publication-eligible source rows": int(
            summary.get("in_scope_source_rows", -1)
        ),
        "Existing-game matches": int(context["inherited_source_game_count"]),
        "New canonical games": 0,
        "Identity review required": 0,
        "Assertions to add": 0,
        "Discrepancies to add": int(
            summary.get("inherited_unrelated_reviews_excluded", -1)
        ),
    }
    if (
        any(value < 0 for value in expected.values())
        or int(summary.get("existing_game_matches", -1))
        != expected["Existing-game matches"]
    ):
        raise WorkflowError("zero-delta ingestion audit has inconsistent plan counts")

    actual = {label: count(label) for label in expected}
    if actual != expected:
        raise WorkflowError(
            "zero-delta ingestion audit detected unapproved work: "
            + json.dumps({"expected": expected, "actual": actual}, sort_keys=True)
        )

    enrichment = re.findall(
        r"(?m)^Canonical enrichments:\s*([0-9][0-9,]*) games / "
        r"([0-9][0-9,]*) fields\s*$",
        output,
    )
    if len(enrichment) != 1 or any(
        int(value.replace(",", "")) != 0 for value in enrichment[0]
    ):
        raise WorkflowError(
            "zero-delta ingestion audit detected canonical enrichment work"
        )

    audit_lines = re.findall(
        rf"(?m)^{re.escape(ZERO_DELTA_DISCREPANCY_AUDIT_MARKER)}([^\n]+)$",
        output,
    )
    if len(audit_lines) != 1:
        raise WorkflowError("zero-delta ingestion audit lacks exact discrepancy population")
    try:
        actual_population = normalized_inherited_discrepancies(
            json.loads(audit_lines[0])
        )
        expected_population = normalized_inherited_discrepancies(
            summary["zero_delta_excluded_discrepancy_population"]
        )
    except (KeyError, TypeError, ValueError, ZeroDeltaExpansionError) as exc:
        raise WorkflowError("zero-delta ingestion discrepancy proof is invalid") from exc
    if (
        actual_population != expected_population
        or len(actual_population) != actual["Discrepancies to add"]
    ):
        raise WorkflowError("zero-delta inherited discrepancy identities changed")

    mirrors = re.findall(
        r"(?m)^Local assertion mirrors:\s*([0-9][0-9,]*)\s*$",
        output,
    )
    if len(mirrors) > 1 or (
        mirrors and int(mirrors[0].replace(",", "")) != 0
    ):
        raise WorkflowError(
            "zero-delta ingestion audit detected local assertion mirror work"
        )

    return {
        "status": "PASS",
        "kind": ZERO_DELTA_METADATA_ONLY_KIND,
        "mode": "CHECK_PACKAGE_DRY_RUN",
        "existing_game_matches": actual["Existing-game matches"],
        "inherited_discrepancies_preserved": actual["Discrepancies to add"],
        "discrepancy_population_sha256": hashlib.sha256(
            json.dumps(actual_population, sort_keys=True, separators=(",", ":")).encode()
        ).hexdigest(),
        "tracked_historical_write": "NONE",
    }


def _run_approved_ingestion(
    repo: Path,
    school_key: str,
    plan_path: Path,
    approved: dict[str, Any],
    zero_delta_context: dict[str, Any] | None,
) -> tuple[str, dict[str, Any] | None]:
    """Use strict read-only ingestion for authenticated zero historical delta."""

    command = [
        sys.executable,
        str(_runtime_tool("ingest_school.py")),
        school_key,
        "--identity-decisions",
        str(plan_path),
        "--repo",
        str(repo),
    ]
    if zero_delta_context is not None:
        command.insert(3, "--check-package")
        command.insert(4, "--zero-delta-discrepancy-audit")
        output = run(command, cwd=repo, label="zero-delta ingestion audit")
        return output, _assert_zero_delta_ingestion_dry_run(
            output, approved, zero_delta_context
        )

    command.insert(3, "--apply")
    with _candidate_validator_override_for_ingestion():
        return run(command, cwd=repo, label="ingestion apply"), None




def _zero_delta_gate_context(
    repo: Path,
    school_key: str,
    approved_plan: dict[str, Any] | None,
    zero_delta_summary: dict[str, Any] | None,
    zero_delta_historical_state_proof: dict[str, Any] | None,
) -> tuple[dict[str, Any], dict[str, Any]] | None:
    """Authenticate one immutable zero-delta transaction at every gate."""

    summary = (approved_plan or {}).get("summary")
    if summary is None:
        summary = zero_delta_summary
    if not isinstance(summary, dict) or (
        summary.get("expansion_transaction_kind") != ZERO_DELTA_METADATA_ONLY_KIND
    ):
        if zero_delta_summary is not None or zero_delta_historical_state_proof is not None:
            raise WorkflowError("untrusted zero-delta gate proof on ordinary transaction")
        return None
    if zero_delta_summary is not None and summary != zero_delta_summary:
        raise WorkflowError("zero-delta gate summary differs from sealed transaction")
    if approved_plan is not None and approved_plan.get("decisions"):
        raise WorkflowError("zero-delta gate unexpectedly contains decisions")
    context = _authenticated_zero_delta_execution_context(
        repo, {"school_key": school_key, "summary": summary, "decisions": []}
    )
    if context is None or not isinstance(zero_delta_historical_state_proof, dict):
        raise WorkflowError("zero-delta gate requires authenticated immutable proof")
    current_snapshot = _zero_delta_historical_state_snapshot(repo, school_key)
    current = _assert_zero_delta_historical_state_unchanged(
        current_snapshot, current_snapshot
    )
    if (
        zero_delta_historical_state_proof.get("status") != "PASS"
        or zero_delta_historical_state_proof.get("snapshot_sha256")
        != current["snapshot_sha256"]
        or zero_delta_historical_state_proof.get("tracked_path_count")
        != current["tracked_path_count"]
    ):
        raise WorkflowError("zero-delta inherited historical state drifted at gate")
    return summary, context


def _assert_zero_delta_apply_paths(
    changed: list[str],
    school_key: str,
    approved_plan_hash: str,
    *, repo: Path | None = None, approved_plan: dict[str, Any] | None = None,
) -> None:
    """Only administrative plan evidence and target-derived JSON may change."""

    archive = (
        "data/reconciliation/onboarding-decisions/"
        f"{school_key}-{approved_plan_hash[:12]}.json"
    )
    permitted = {
        archive,
        "site/data/manifest.json",
        "site/data/programs.json",
        f"site/data/teams/{school_key}.json",
    }
    from primary_home_history import FEED_PATH, verify_zero_delta_feed_boundary
    if FEED_PATH in changed and repo is not None and approved_plan is not None:
        try:
            verify_zero_delta_feed_boundary(repo, school_key, approved_plan)
        except (ValueError, KeyError, TypeError, OSError, subprocess.CalledProcessError) as exc:
            raise WorkflowError(f"zero-delta principal chronology publication blocked: {exc}") from exc
        permitted.add(FEED_PATH)
    bad = sorted(set(changed) - permitted)
    if bad:
        raise WorkflowError(
            "zero-delta execution changed unauthorized tracked paths: "
            + ", ".join(bad)
        )


def _assert_inherited_stale_accomplishment(
    repo: Path,
    school_key: str,
    verifier_output: str,
) -> str:
    """Retain the ordinary verifier failure as exact, unverified baseline debt."""

    header = re.findall(
        rf"(?m)^{re.escape(school_key)}: ([A-Z_]+) \|",
        verifier_output,
    )
    if header != ["STALE_ADMIN_DIFFERENCE"] or (
        verifier_output.count("FAIL: 1 program cross-check(s) need review.") != 1
    ):
        raise WorkflowError(
            "zero-delta accomplishment verifier has a different failure"
        )
    from program_history import (
        derive_top_level_ncaa_accomplishments,
        history_scope_errors,
    )

    programs = [
        row for row in read_csv_table(repo / "data/reference/programs.csv")[1]
        if row.get("program_key") == school_key
    ]
    references = [
        row for row in read_csv_table(
            repo / "data/reference/program-accomplishments.csv"
        )[1]
        if row.get("program_key") == school_key
    ]
    if len(programs) != 1 or len(references) != 1:
        raise WorkflowError("zero-delta accomplishment authority is missing/ambiguous")
    program, reference = programs[0], references[0]
    if (
        reference.get("verification_status", "").strip() != "OWNER_BASELINE_UNVERIFIED"
        or reference.get("canonical_crosscheck_status", "").strip()
        != "EXPLAINED_ADMIN_DIFFERENCE"
        or history_scope_errors(program, required=True)
    ):
        raise WorkflowError("zero-delta accomplishment is not the approved baseline state")
    canonical = read_csv_table(repo / "data/canonical/games.csv")[1]
    derived = derive_top_level_ncaa_accomplishments(
        canonical, school_key, program.get("history_start_season", "").strip(),
        program.get("history_scope_intervals", "").strip(),
    )
    comparisons = {
        "ncaa_tournament_appearances": derived["ncaa_tournament_appearances"],
        "final_four_appearances": derived["final_four_appearances"],
        "national_championships": derived["national_championships"],
        "best_finish_key": derived["best_finish_key"] or "",
        "best_finish_year": (
            str(derived["best_finish_year"])
            if derived["best_finish_year"] is not None else ""
        ),
    }
    if any(
        str(reference.get(field, "")).strip() != str(value)
        for field, value in comparisons.items()
    ):
        raise WorkflowError(
            "zero-delta accomplishment has a newly introduced canonical conflict"
        )
    return (
        "INHERITED_BASELINE_UNVERIFIED: ordinary verifier "
        "STALE_ADMIN_DIFFERENCE retained; exact canonical aggregates MATCH"
    )


def _run_inherited_baseline_site_compatibility(
    repo: Path,
    school_key: str,
    *,
    zero_delta_context: dict[str, Any] | None,
) -> tuple[dict[str, Any], dict[str, Any], dict[str, Any]]:
    """Run site remediation only when this transaction can contain changed/new games."""

    if zero_delta_context is not None:
        skipped = {
            "skipped_zero_delta_inherited_baseline": True,
            "transaction_kind": ZERO_DELTA_METADATA_ONLY_KIND,
        }
        return dict(skipped), dict(skipped), dict(skipped)
    return (
        backfill_reciprocal_only_home_chronology(repo, school_key),
        backfill_resolved_target_home_chronology(repo, school_key),
        annotate_reciprocal_only_unknown_site_provenance(repo, school_key),
    )


def execute_approved_in_place(
    repo: Path,
    approved: dict[str, Any],
) -> dict[str, Any]:
    school_key = approved["school_key"]
    from home_chronology_publication_authority import SEALED_FIELD, ordinary_seal_authority, verify_archived_chronology
    chronology_preapply_venues = None
    if SEALED_FIELD in approved:
        # Authenticate the exact staged members before any sealed mutation.
        if ordinary_seal_authority(repo, school_key) != approved[SEALED_FIELD]:
            raise WorkflowError("sealed chronology authority differs from Phase 0 proof")
        chronology_preapply_venues = (repo / "schools" / school_key / "venues.csv").read_bytes()
    correction_kind = approved.get("summary", {}).get(
        "correction_transaction_kind"
    )
    if correction_kind in SINGLE_GAME_CORRECTION_KINDS:
        return _execute_single_game_correction(repo, approved)
    if correction_kind == MULTI_GAME_IDENTITY_CORRECTION_KIND:
        return _execute_multi_game_identity_correction(repo, approved)
    if correction_kind == PACKAGE_ONLY_CORRECTION_KIND:
        return _execute_package_only_correction(repo, approved)

    try:
        load_frozen_venue_split_authority(repo, school_key)
    except FrozenVenueSplitAuthorityError as exc:
        raise WorkflowError(str(exc)) from exc

    expansion_freeze = _all_history_expansion_integration_freeze(repo, school_key)
    zero_delta_context = (
        _authenticated_zero_delta_execution_context(repo, approved)
        if expansion_freeze is not None
        else None
    )
    zero_delta_historical_before = (
        _zero_delta_historical_state_snapshot(repo, school_key)
        if zero_delta_context is not None
        else None
    )
    expansion_site_before = (
        capture_correction_site_report(repo, school_key)
        if expansion_freeze is not None
        else None
    )

    print("\n=== sealed correction-only identity retarget ===")
    correction_identity_patches = apply_pre_ingest_correction_identity_patches(
        repo, approved
    )
    print(json.dumps(correction_identity_patches, sort_keys=True))

    print("\n=== owner-approved pre-ingest source patches ===")
    pre_ingest_source_patches = apply_pre_ingest_source_patches(repo, approved)
    print(json.dumps(pre_ingest_source_patches, sort_keys=True))

    print("\n=== pre-ingest complete-institutional coverage ===")
    pre_ingest_coverage = prepare_pre_ingest_complete_institutional_coverage(
        repo,
        approved,
    )
    print(json.dumps(pre_ingest_coverage, sort_keys=True))

    plan_path = write_plan_for_ingest(repo, approved)
    try:
        print(
            "\n=== authenticated zero-delta ingestion audit ==="
            if zero_delta_context is not None
            else "\n=== ingestion apply ==="
        )
        ingestion_output, zero_delta_ingestion_audit = _run_approved_ingestion(
            repo, school_key, plan_path, approved, zero_delta_context
        )
    finally:
        plan_path.unlink(missing_ok=True)

    print("\n=== generic reconciliation ===")
    reconciliation = apply_reconciliation_decisions(repo, approved)
    print(json.dumps(reconciliation, sort_keys=True))

    (
        reciprocal_home_chronology,
        resolved_target_home_chronology,
        reciprocal_unknown_site_provenance,
    ) = _run_inherited_baseline_site_compatibility(
        repo,
        school_key,
        zero_delta_context=zero_delta_context,
    )
    print("\n=== reciprocal-only HOME chronology ===")
    print(json.dumps(reciprocal_home_chronology, sort_keys=True))
    print("\n=== resolved target-conflict HOME chronology ===")
    print(json.dumps(resolved_target_home_chronology, sort_keys=True))
    print("\n=== reciprocal-only UNKNOWN site provenance ===")
    print(json.dumps(reciprocal_unknown_site_provenance, sort_keys=True))

    print("\n=== publication metadata ===")
    publication = apply_publication_decisions(repo, approved)
    print(json.dumps(publication, sort_keys=True))

    print("\n=== independently audited historical season coverage ===")
    historical_coverage = integrate_approved_coverage(repo, school_key)
    print(json.dumps(historical_coverage, sort_keys=True))

    zero_delta_historical_state_proof = None
    if zero_delta_historical_before is not None:
        zero_delta_historical_state_proof = (
            _assert_zero_delta_historical_state_unchanged(
                zero_delta_historical_before,
                _zero_delta_historical_state_snapshot(repo, school_key),
            )
        )
        print("\n=== zero-delta inherited historical-state proof ===")
        print(json.dumps(zero_delta_historical_state_proof, sort_keys=True))

    archive = (
        archive_approved_plan(repo, approved, chronology_preapply_venues=chronology_preapply_venues)
        if chronology_preapply_venues is not None else archive_approved_plan(repo, approved)
    )
    print(f"Archived sealed decisions: {archive.relative_to(repo)}")

    print("\n=== deterministic site build ===")
    site_output = run(
        [sys.executable, str(_runtime_tool("build_site_data.py")), str(repo), "--apply"],
        cwd=repo,
        label="site build apply",
    )
    first_site_hashes = site_hashes(repo)
    run(
        [sys.executable, str(_runtime_tool("build_site_data.py")), str(repo), "--apply"],
        cwd=repo,
        label="site build determinism replay",
        echo=False,
    )
    second_site_hashes = site_hashes(repo)
    if first_site_hashes != second_site_hashes:
        raise WorkflowError("site/data changed during the deterministic replay")
    print("PASS: repeated site build produced identical JSON hashes.")

    expansion_site_nonregression = None
    if expansion_site_before is not None:
        expansion_site_nonregression = prove_expansion_site_nonregression(
            expansion_site_before,
            capture_correction_site_report(repo, school_key),
        )
        print(
            "PASS: All-History expansion site nonregression; inherited full-gate "
            "status: " + expansion_site_nonregression["expanded_site_status"]
        )
    chronology_proof = (
        verify_archived_chronology(repo, approved, staged_venues_bytes=chronology_preapply_venues)
        if chronology_preapply_venues is not None else None
    )
    return {
        **({"principal_chronology_preservation": chronology_proof} if chronology_proof is not None else {}),
        "correction_identity_patches": correction_identity_patches,
        "pre_ingest_source_patches": pre_ingest_source_patches,
        "pre_ingest_coverage": pre_ingest_coverage,
        "ingestion_output": ingestion_output,
        "zero_delta_ingestion_audit": zero_delta_ingestion_audit,
        "reconciliation": reconciliation,
        "reciprocal_home_chronology": reciprocal_home_chronology,
        "resolved_target_home_chronology": resolved_target_home_chronology,
        "reciprocal_unknown_site_provenance": reciprocal_unknown_site_provenance,
        "publication": publication,
        "historical_coverage": historical_coverage,
        "zero_delta_execution_context": zero_delta_context,
        "zero_delta_historical_state_proof": zero_delta_historical_state_proof,
        "expansion_site_nonregression": expansion_site_nonregression,
        "site_output": site_output,
        "archive": archive.relative_to(repo).as_posix(),
    }


def _validated_correction_freeze_bytes(source: Path, school_key: str) -> bytes | None:
    """Authorize only an exact correction Integration Freeze for disposable execution.

    Source-game corrections retain their exact authorized-ID semantics. Package-only
    corrections carry no source-game authority and may transport only one exact
    conferences.csv correction with an unchanged source semantic snapshot.
    """

    path = source / ".onboarding" / school_key / "integration-freeze.json"
    if not path.is_file():
        return None
    payload = path.read_bytes()
    try:
        manifest = json.loads(payload)
    except (UnicodeError, json.JSONDecodeError) as exc:
        raise WorkflowError(f"invalid Integration Freeze manifest: {path}") from exc
    if not isinstance(manifest, dict):
        raise WorkflowError("Integration Freeze manifest must be an object")
    if manifest.get("workflow_kind") != "POST_PUBLICATION_CORRECTION":
        return None
    if (
        manifest.get("schema_version") != 2
        or manifest.get("status") != "INTEGRATION_FROZEN"
        or manifest.get("school_key") != school_key
    ):
        raise WorkflowError("invalid correction Integration Freeze identity/status")

    package_only = (
        manifest.get("correction_mode") == PACKAGE_ONLY_CORRECTION_MODE
    )
    ids = manifest.get("correction_source_game_ids")
    members = manifest.get("correction_package_members", [])
    if package_only:
        if ids != [] or members != list(PACKAGE_ONLY_CORRECTION_MEMBERS):
            raise WorkflowError(
                "invalid package-only correction Integration Freeze scope"
            )
    elif (
        not isinstance(ids, list)
        or not ids
        or any(not isinstance(i, str) or not i.strip() for i in ids)
        or len(set(ids)) != len(ids)
    ):
        raise WorkflowError("invalid correction Integration Freeze source IDs")

    snapshots = []
    for name in (
        "pre_correction_source_semantic_guard",
        "source_game_semantic_guard",
    ):
        guard = manifest.get(name)
        if not isinstance(guard, dict) or guard.get("schema_version") != 1:
            raise WorkflowError(f"invalid correction Integration Freeze {name}")
        snapshot = guard.get("snapshot")
        if (
            not isinstance(snapshot, dict)
            or snapshot.get("schema_version") != 1
            or snapshot.get("fields") != list(SEMANTIC_SOURCE_GAME_FIELDS)
            or not isinstance(snapshot.get("rows"), dict)
            or not all(
                isinstance(v, dict) for v in snapshot["rows"].values()
            )
            or guard.get("snapshot_sha256")
            != semantic_snapshot_sha256(snapshot)
        ):
            raise WorkflowError(
                f"untrusted correction Integration Freeze {name}"
            )
        snapshots.append(snapshot)

    before, after = (snap["rows"] for snap in snapshots)
    changed_ids = {
        i for i in set(before) | set(after) if before.get(i) != after.get(i)
    }
    if package_only:
        if changed_ids or snapshots[0] != snapshots[1]:
            raise WorkflowError(
                "package-only correction may not change source-game semantics"
            )
    else:
        if not changed_ids.issubset(set(ids)):
            raise WorkflowError(
                "correction semantic delta exceeds authorized source IDs"
            )
        if not set(ids).issubset(set(after)):
            raise WorkflowError(
                "correction source IDs missing from frozen post-correction state"
            )

    member_hashes = manifest.get("package_member_sha256")
    if not isinstance(member_hashes, dict):
        raise WorkflowError(
            "correction Integration Freeze lacks package member hashes"
        )
    if package_only:
        for name in REQUIRED_PACKAGE_FILES:
            member = source / "schools" / school_key / name
            expected = str(member_hashes.get(name, "")).strip()
            if (
                not re.fullmatch(r"[0-9a-f]{64}", expected)
                or not member.is_file()
                or file_sha(member) != expected
            ):
                raise WorkflowError(
                    f"package-only correction package member changed: {name}"
                )
    else:
        source_games = source / "schools" / school_key / "source-games.csv"
        if member_hashes.get("source-games.csv") != file_sha(source_games):
            raise WorkflowError(
                "tracked source does not match correction Integration Freeze"
            )

    source_games = source / "schools" / school_key / "source-games.csv"
    if build_source_game_semantic_snapshot(source_games) != snapshots[1]:
        raise WorkflowError(
            "tracked source does not match correction Integration Freeze"
        )
    return payload


def _validated_expansion_freeze_bytes(source: Path, school_key: str) -> bytes | None:
    """Transport only a self-consistent, exact-package expansion Freeze.

    The guarded outer runner separately authenticates the Freeze's SHA-256
    against its control/write-ahead authority. This inner disposable boundary
    must independently recheck the bytes and current school package instead
    of copying arbitrary ignored .onboarding state.
    """
    path = source / ".onboarding" / school_key / "integration-freeze.json"
    if not path.is_file():
        return None
    payload = path.read_bytes()
    try:
        manifest = json.loads(payload)
    except (UnicodeError, json.JSONDecodeError) as exc:
        raise WorkflowError("invalid All-History expansion Integration Freeze JSON") from exc
    if not isinstance(manifest, dict):
        raise WorkflowError("invalid All-History expansion Integration Freeze object")
    if manifest.get("kind") != "ALL_HISTORY_EXPANSION_INTEGRATION_FREEZE":
        return None

    if (
        manifest.get("schema_version") != 1
        or manifest.get("status") != "INTEGRATION_FROZEN"
        or manifest.get("school_key") != school_key
        or manifest.get("tracked_mutation") != "NONE"
        or manifest.get("release_authority") is not False
        or any(
            not re.fullmatch(r"[0-9a-f]{40}", str(manifest.get(name) or ""))
            for name in ("research_base_sha", "protected_main_sha", "integration_base_sha")
        )
    ):
        raise WorkflowError("invalid All-History expansion Integration Freeze identity/status")

    fingerprint = manifest.get("manifest_self_fingerprint_sha256")
    canonical = dict(manifest, manifest_self_fingerprint_sha256="")
    expected_fingerprint = hashlib.sha256(
        (json.dumps(canonical, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
         + "\n").encode("utf-8")
    ).hexdigest()
    if fingerprint != expected_fingerprint:
        raise WorkflowError("All-History expansion Integration Freeze fingerprint mismatch")

    names = {
        "conferences.csv", "notes.md", "opponents.csv",
        "source-games.csv", "source-notes.md", "venues.csv",
    }
    candidate_hashes = manifest.get("candidate_member_sha256")
    package_hashes = manifest.get("package_member_sha256")
    if (
        not isinstance(candidate_hashes, dict)
        or not isinstance(package_hashes, dict)
        or set(candidate_hashes) != names
        or candidate_hashes != package_hashes
        or any(
            not isinstance(digest, str)
            or not re.fullmatch(r"[0-9a-f]{64}", digest)
            or not (source / "schools" / school_key / name).is_file()
            for name, digest in candidate_hashes.items()
        )
    ):
        raise WorkflowError("All-History expansion Integration Freeze package mismatch")

    current_matches_freeze = all(
        file_sha(source / "schools" / school_key / name) == digest
        for name, digest in candidate_hashes.items()
    )
    from expansion_venue_phase0_contract import validate_relationship_rebase_inputs
    try:
        restoration = validate_relationship_rebase_inputs(manifest)
        if restoration is not None and current_matches_freeze:
            with (source / "schools" / school_key / "venues.csv").open(
                    encoding="utf-8-sig", newline="") as handle:
                validate_relationship_rebase_inputs(manifest, rows=list(csv.DictReader(handle)))
    except (ValueError, KeyError, TypeError, IndexError) as exc:
        raise WorkflowError(f"All-History expansion relationship restoration invalid: {exc}") from exc
    if not current_matches_freeze:
        # The original six-file Freeze is immutable. A guarded, committed
        # Stage-2 historical opponent-display normalization is a later
        # representation-only successor, not a new Integration Freeze.
        # Prove its exact Git ancestry, field-level delta and project identity
        # before transporting the original frozen evidence to a rehearsal.
        from all_history_expansion_display_successor_guard import (
            permits_authenticated_display_successor,
        )

        diagnostics: list[str] = []
        if not permits_authenticated_display_successor(
            source,
            school_key,
            candidate_hashes,
            integration_freeze=manifest,
            diagnostics=diagnostics,
        ):
            raise WorkflowError(
                "All-History expansion Integration Freeze package mismatch"
                + (f" [display-successor:{diagnostics[-1]}]" if diagnostics else "")
            )

    guard = manifest.get("source_game_semantic_guard")
    if not isinstance(guard, dict) or not isinstance(guard.get("snapshot"), dict):
        raise WorkflowError("All-History expansion Integration Freeze semantic guard missing")
    snapshot = guard["snapshot"]
    if (
        snapshot.get("schema_version") != 1
        or snapshot.get("fields") != list(SEMANTIC_SOURCE_GAME_FIELDS)
        or not isinstance(snapshot.get("rows"), dict)
        or guard.get("snapshot_sha256") != semantic_snapshot_sha256(snapshot)
        or build_source_game_semantic_snapshot(
            source / "schools" / school_key / "source-games.csv"
        ) != snapshot
    ):
        raise WorkflowError("All-History expansion Integration Freeze semantic guard mismatch")

    reconciliation = manifest.get("venue_reconciliation")
    reconciliation_hash = manifest.get("venue_reconciliation_sha256")
    if reconciliation is None:
        if reconciliation_hash != "":
            raise WorkflowError("unexpected All-History expansion venue-reconciliation hash")
    else:
        if (
            not isinstance(reconciliation, dict)
            or not isinstance(reconciliation_hash, str)
            or not re.fullmatch(r"[0-9a-f]{64}", reconciliation_hash)
            or reconciliation.get("spec_sha256") != reconciliation_hash
        ):
            raise WorkflowError("invalid All-History expansion venue reconciliation")
        sidecar = source / ".onboarding" / school_key / "venue-reconciliation.json"
        if not sidecar.is_file() or file_sha(sidecar) != reconciliation_hash:
            raise WorkflowError("All-History expansion venue reconciliation changed")
        # Retain the existing physical-venue split authority validator.
        try:
            frozen_venue_split_freeze_bytes(source, school_key)
        except FrozenVenueSplitAuthorityError as exc:
            raise WorkflowError(str(exc)) from exc

    return payload



def _validated_ordinary_integration_freeze_bytes(
    source: Path,
    school_key: str,
) -> bytes | None:
    """Transport one authenticated ordinary pre-publication Integration Freeze.

    Ordinary Phase-0 authority is positively identified by its ordinary topology,
    not merely by the absence of another workflow kind.  Unrelated/wrong-kind
    manifests therefore decline ordinary authority and preserve normal copy
    behavior.  Once ordinary topology is established, validation remains
    fail-closed.
    """

    path = source / ".onboarding" / school_key / "integration-freeze.json"
    if not path.is_file():
        return None
    payload = path.read_bytes()
    try:
        manifest = json.loads(payload)
    except (UnicodeError, json.JSONDecodeError) as exc:
        raise WorkflowError("invalid Integration Freeze JSON") from exc
    if not isinstance(manifest, dict):
        raise WorkflowError("Integration Freeze manifest must be an object")

    # Only the exact authenticated scope-successor envelope can extend the
    # ordinary topology. Other specialized/unknown kinds keep their existing
    # routing. The same lineage checker runs at approval and seal verification.
    from home_chronology_publication_authority import validate_scope_successor_freeze
    try:
        scope_successor = validate_scope_successor_freeze(manifest, school_key)
    except (ValueError, TypeError, KeyError) as exc:
        raise WorkflowError(str(exc)) from exc
    if "kind" in manifest or ("workflow_kind" in manifest and not scope_successor):
        return None
    ordinary_identity_markers = {
        "origin_main_sha",
        "research_zip_sha256",
        "history_scope",
    }
    if not ordinary_identity_markers.issubset(manifest):
        return None

    if (
        manifest.get("schema_version") != 2
        or manifest.get("status") != "INTEGRATION_FROZEN"
        or manifest.get("school_key") != school_key
        or not re.fullmatch(
            r"[0-9a-f]{40}",
            str(manifest.get("research_base_sha") or ""),
        )
        or not re.fullmatch(
            r"[0-9a-f]{40}",
            str(manifest.get("integration_base_sha") or ""),
        )
        or not re.fullmatch(
            r"[0-9a-f]{40}",
            str(manifest.get("origin_main_sha") or ""),
        )
        or not re.fullmatch(
            r"[0-9a-f]{64}",
            str(manifest.get("research_zip_sha256") or ""),
        )
    ):
        raise WorkflowError("invalid ordinary Integration Freeze identity/status")

    history_scope = manifest.get("history_scope")
    if (
        not isinstance(history_scope, dict)
        or history_scope.get("history_scope_status") != "OWNER_CONFIRMED"
        or not isinstance(history_scope.get("history_start_season"), str)
        or not isinstance(history_scope.get("history_scope_basis"), str)
        or not isinstance(history_scope.get("history_scope_intervals"), str)
        or not isinstance(history_scope.get("history_scope_notes"), str)
        or not isinstance(history_scope.get("top_level_scope_reference"), dict)
        or not isinstance(manifest.get("venue_mapping"), list)
        or not isinstance(manifest.get("program_alias_mapping"), list)
        or not isinstance(manifest.get("conference_mapping"), list)
    ):
        raise WorkflowError("invalid ordinary Integration Freeze topology")

    required_members = {
        "conferences.csv",
        "notes.md",
        "opponents.csv",
        "source-games.csv",
        "source-notes.md",
        "venues.csv",
    }
    member_hashes = manifest.get("package_member_sha256")
    if (
        not isinstance(member_hashes, dict)
        or set(member_hashes) != required_members
        or any(
            not isinstance(digest, str)
            or not re.fullmatch(r"[0-9a-f]{64}", digest)
            for digest in member_hashes.values()
        )
    ):
        raise WorkflowError("invalid ordinary Integration Freeze package-member hashes")

    school_dir = source / "schools" / school_key
    # Opponent/source-game display representation may have an authenticated
    # Stage-2 successor.  Preserve strict byte identity for the other frozen
    # package members, then use the semantic guard below for source-games.
    for name in ("conferences.csv", "notes.md", "source-notes.md", "venues.csv"):
        member = school_dir / name
        if not member.is_file() or file_sha(member) != member_hashes[name]:
            raise WorkflowError(
                f"ordinary Integration Freeze package member changed: {name}"
            )

    assert_no_unapproved_semantic_drift(source, school_key)
    return payload


def copy_repository(
    source: Path, destination: Path, *, school_key: str | None = None
) -> None:
    # Verify the exceptional ignored authority BEFORE constructing the copy.
    correction_freeze = (
        _validated_correction_freeze_bytes(source, school_key)
        if school_key is not None
        else None
    )
    expansion_freeze = (
        _validated_expansion_freeze_bytes(source, school_key)
        if school_key is not None and correction_freeze is None
        else None
    )
    split_authority_freeze = None
    if (
        school_key is not None
        and correction_freeze is None
        and expansion_freeze is None
    ):
        try:
            split_authority_freeze = frozen_venue_split_freeze_bytes(
                source,
                school_key,
            )
        except FrozenVenueSplitAuthorityError as exc:
            raise WorkflowError(str(exc)) from exc
    ordinary_freeze = None
    if (
        school_key is not None
        and correction_freeze is None
        and expansion_freeze is None
        and split_authority_freeze is None
    ):
        ordinary_freeze = _validated_ordinary_integration_freeze_bytes(
            source,
            school_key,
        )
    runtime_freeze = (
        correction_freeze
        or expansion_freeze
        or split_authority_freeze
        or ordinary_freeze
    )
    runtime_expansion_venue_reconciliation = None
    runtime_chronology_preview = None
    if expansion_freeze is not None:
        expansion_manifest = json.loads(expansion_freeze)
        if "venue_relationship_contract" in expansion_manifest:
            from home_chronology_publication_authority import PREVIEW_NAME, expansion_seal_authority
            sidecar = source / ".onboarding" / school_key / PREVIEW_NAME
            try:
                runtime_chronology_preview = sidecar.read_bytes()
                expansion_seal_authority(source, school_key, expansion_freeze, runtime_chronology_preview)
            except (ValueError, TypeError, KeyError, IndexError, OSError) as exc:
                raise WorkflowError(f"expansion chronology preview transport blocked: {exc}") from exc
        if expansion_manifest.get("venue_reconciliation") is not None:
            expected = str(
                expansion_manifest.get("venue_reconciliation_sha256") or ""
            )
            sidecar = source / ".onboarding" / school_key / "venue-reconciliation.json"
            if (
                not re.fullmatch(r"[0-9a-f]{64}", expected)
                or not sidecar.is_file()
                or file_sha(sidecar) != expected
            ):
                raise WorkflowError(
                    "All-History expansion venue reconciliation changed during transport"
                )
            runtime_expansion_venue_reconciliation = sidecar.read_bytes()

    def ignore(_directory: str, names: list[str]) -> set[str]:
        return {
            name
            for name in names
            if name in {".git", ".onboarding", "__pycache__"} or name.endswith(".pyc")
        }

    # A real disposable repository must retain readable Git history. Correction
    # Stage 2 validates unchanged published rows against research_base_sha, and
    # the full rehearsal test suite may make the same immutable-baseline reads.
    # Use an isolated local clone so refs/index/worktree mutations stay inside
    # the disposable copy; --shared only borrows immutable object storage for
    # this short-lived checkout. Then overlay the exact source worktree bytes so
    # callers using synthetic/uncommitted fixtures retain their current state.
    probe = subprocess.run(
        ["git", "rev-parse", "--verify", "HEAD"],
        cwd=source,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    if probe.returncode == 0:
        source_head = probe.stdout.strip()
        clone = subprocess.run(
            [
                "git", "clone", "--shared", "--no-checkout", "--quiet",
                str(source), str(destination),
            ],
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
        )
        if clone.returncode:
            raise WorkflowError(
                "cannot construct history-preserving disposable repository copy"
                + (f"\n{clone.stdout.rstrip()}" if clone.stdout else "")
            )
        checkout = subprocess.run(
            ["git", "checkout", "--detach", "--quiet", source_head],
            cwd=destination,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
        )
        if checkout.returncode:
            raise WorkflowError(
                "cannot checkout source HEAD in disposable repository copy"
                + (f"\n{checkout.stdout.rstrip()}" if checkout.stdout else "")
            )
        shutil.copytree(source, destination, dirs_exist_ok=True, ignore=ignore)
    else:
        shutil.copytree(source, destination, ignore=ignore)

    if runtime_freeze is not None:
        target = destination / ".onboarding" / school_key / "integration-freeze.json"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(runtime_freeze)
    if runtime_chronology_preview is not None:
        target = destination / ".onboarding" / school_key / "phase0-preview.json"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(runtime_chronology_preview)
    if runtime_expansion_venue_reconciliation is not None:
        target = destination / ".onboarding" / school_key / "venue-reconciliation.json"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(runtime_expansion_venue_reconciliation)


def copy_validated_changes(
    rehearsal: Path,
    repo: Path,
    after: dict[str, str],
    paths: list[str],
) -> None:
    for relative in paths:
        source = rehearsal / relative
        destination = repo / relative
        if relative not in after:
            if not relative.startswith("site/data/teams/"):
                raise WorkflowError(f"refusing unexpected deletion outside site teams: {relative}")
            destination.unlink(missing_ok=True)
            continue
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, destination)


def visual_qa_markdown(repo: Path, school_key: str) -> str:
    payload_path = repo / "site/data/teams" / f"{school_key}.json"
    if not payload_path.is_file():
        return (
            f"# {school_key} visual QA\n\nThe page remains disabled by the approved plan.\n"
        )
    payload = json.loads(payload_path.read_text(encoding="utf-8"))
    games = payload.get("games", [])
    samples: list[dict[str, Any]] = []
    selectors = [
        lambda game: True,
        lambda game: game.get("overtime_periods", 0) > 0,
        lambda game: game.get("game_type") != "REGULAR_SEASON",
        lambda game: game.get("site") == "NEUTRAL",
    ]
    for selector in selectors:
        match = next((game for game in games if selector(game)), None)
        if match and match not in samples:
            samples.append(match)
    if games and games[-1] not in samples:
        samples.append(games[-1])
    summary = payload.get("summary", {})
    lines = [
        f"# {school_key} preview QA",
        "",
        "Approve merge only after checking the PR preview, not a local or production URL.",
        "",
        "## Expected headline",
        "",
        f"- Games: {summary.get('games', 0):,}",
        f"- Record: {summary.get('wins', 0):,}-{summary.get('losses', 0):,}"
        + (f"-{summary.get('ties', 0):,}" if summary.get("ties") else ""),
        f"- Opponents: {summary.get('opponents', 0):,}",
        f"- Seasons: {summary.get('first_season')} through {summary.get('last_season')}",
        "",
        "## Representative filters",
        "",
    ]
    for game in samples:
        lines.append(
            "- "
            + f"{game.get('game_date') or game.get('season_label')} vs. "
            + f"{game.get('opponent_name')}: {game.get('result')} "
            + f"{game.get('team_score')}-{game.get('opponent_score')}, "
            + f"{game.get('site')}, {game.get('venue_name') or '[venue unknown]'}"
        )
    lines.extend(
        [
            "",
            "## Existing-page smoke test",
            "",
            "Open every existing public program listed as affected in review.md, plus one unaffected page.",
            "Confirm routing, record totals, opponent links, and any approved reciprocal change.",
        ]
    )
    return "\n".join(lines) + "\n"


def pr_body(
    approved: dict[str, Any], changed: list[str], *, execution: dict[str, Any] | None = None
) -> str:
    summary = approved.get("summary", {})
    decisions = approved.get("decisions", [])
    discrepancy_decisions = [item for item in decisions if item["category"] == "discrepancy"]
    identity_decisions = [item for item in decisions if item["category"] == "identity"]
    package_only = (
        summary.get("correction_transaction_kind")
        == PACKAGE_ONLY_CORRECTION_KIND
    )
    dispositions = {}
    for item in discrepancy_decisions:
        dispositions[item["decision"]] = dispositions.get(item["decision"], 0) + 1
    if package_only:
        lines = [
            "## Summary",
            "",
            (
                f"- applies one bounded post-publication package-only correction "
                f"for `{approved['school_key']}`"
            ),
            "- changes only the frozen, hash-bound `conferences.csv` package member",
            "- changes zero source-game, canonical-game, assertion, or discrepancy rows",
            "- carries zero new historical Gate 1 decisions",
            f"- approved plan `{approved['approved_plan_hash']}`",
        ]
    else:
        lines = [
            "## Summary",
            "",
            f"- onboards `{approved['school_key']}` through the permanent sealed-plan workflow",
            f"- preserves {summary.get('source_rows', 0):,} source rows ({summary.get('pre_cutoff_rows', 0):,} pre-cutoff)",
            f"- matches {summary.get('existing_game_matches', 0):,} existing games and creates {summary.get('new_canonical_games', 0):,}",
            f"- applies {len(identity_decisions):,} owner-approved identity decisions",
            f"- records {len(discrepancy_decisions):,} dated discrepancy decisions",
            f"- approved plan `{approved['approved_plan_hash']}`",
        ]
    if dispositions:
        lines.append(
            "- discrepancy dispositions: "
            + ", ".join(f"{key}={value}" for key, value in sorted(dispositions.items()))
        )
    site_validation_line = (
        "- package-only correction site nonregression — PASS; inherited full-gate "
        "failures remain reported"
        if package_only
        else (
            "- correction-only site nonregression — PASS; inherited full-gate "
            "failures remain reported"
            if summary.get("correction_transaction_kind")
            in BOUNDED_CORRECTION_KINDS
            else (
                "- All-History expansion site nonregression — PASS; inherited "
                "full-gate failures remain reported"
                if (execution or {}).get("expansion_site_nonregression")
                else "- implementation site completeness — PASS"
            )
        )
    )
    lines.extend(
        [
            "",
            "## Validation",
            "",
            "- repository validation — PASS",
            "- target package no-op — PASS",
            site_validation_line,
            (
                "- accomplishment cross-check — inherited baseline remains "
                "OWNER_BASELINE_UNVERIFIED; unchanged STALE_ADMIN_DIFFERENCE accepted "
                "by exact zero-delta compatibility proof"
                if summary.get("expansion_transaction_kind") == ZERO_DELTA_METADATA_ONLY_KIND
                and summary.get("inherited_stale_accomplishment_blockers_excluded") == 1
                else "- accomplishment cross-check — PASS"
            ),
            "- deterministic site build — PASS",
            "- unit tests — PASS",
            "- changed-file whitespace check — PASS",
            "",
            "## Sealed apply boundary",
            "",
            (
                "The paths below are the transactional sealed-plan mutation boundary. "
                "The full PR diff also includes committed Phase 0 package/reference "
                "changes already present on the onboarding branch."
                if not package_only
                else (
                    "The paths below are the sealed package-only verification/output "
                    "boundary. The corrected conferences.csv member was already staged "
                    "from the exact frozen correction package before Stage 2."
                )
            ),
            "",
        ]
    )
    lines.extend(f"- `{path}`" for path in changed)
    return "\n".join(lines) + "\n"

def transactional_apply(
    repo: Path,
    approved: dict[str, Any],
    output_dir: Path,
) -> dict[str, Any]:
    ensure_clean_worktree(repo)
    from home_chronology_publication_authority import SEALED_FIELD, verify_archived_chronology
    chronology_preapply_venues = (
        (repo / "schools" / approved["school_key"] / "venues.csv").read_bytes()
        if SEALED_FIELD in approved else None
    )
    before = tree_hashes(repo)
    with tempfile.TemporaryDirectory(prefix=f"onboard-{approved['school_key']}-") as temporary:
        rehearsal = Path(temporary) / "repository"
        print(f"Rehearsing the sealed plan in {rehearsal}")
        copy_repository(repo, rehearsal, school_key=approved["school_key"])
        execution = execute_approved_in_place(rehearsal, approved)
        after = tree_hashes(rehearsal)
        changed = changed_paths(before, after)
        forbidden = [
            path
            for path in changed
            if not allowed_apply_path(
                path,
                approved["school_key"],
                approved["approved_plan_hash"],
                allow_school_venues=any(
                    bool(item.get("venue_relationship_patch"))
                    for item in approved.get("decisions", [])
                ),
            )
        ]
        if forbidden:
            raise WorkflowError(
                "sealed apply attempted files outside the allow-list:\n  "
                + "\n  ".join(forbidden)
            )
        run_gates(
            rehearsal, approved["school_key"], changed, include_tests=True,
            approved_plan=approved,
            **correction_gate_kwargs_from_approved(approved, execution),
        )
        copy_validated_changes(rehearsal, repo, after, changed)

    print("\n=== copied-state verification ===")
    copied_outputs = run_gates(
        repo,
        approved["school_key"],
        changed,
        include_tests=False,
        approved_plan=approved,
        **correction_gate_kwargs_from_approved(approved, execution),
    )
    if chronology_preapply_venues is not None:
        copied_proof = verify_archived_chronology(repo, approved, staged_venues_bytes=chronology_preapply_venues)
        if copied_proof != execution.get("principal_chronology_preservation"):
            raise WorkflowError("copied chronology authority differs from validated rehearsal")
    output_dir.mkdir(parents=True, exist_ok=True)
    manifest = {
        "schema_version": 1,
        "school_key": approved["school_key"],
        "approved_plan_hash": approved["approved_plan_hash"],
        "base_commit": git(repo, "rev-parse", "HEAD").strip(),
        "branch": git(repo, "branch", "--show-current").strip(),
        "changed_paths": changed,
        "summary": approved.get("summary", {}),
        "execution": execution,
        "copied_state_gates": copied_outputs,
    }
    (output_dir / "release-manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    (output_dir / "pr-body.md").write_text(
        pr_body(approved, changed, execution=execution),
        encoding="utf-8",
    )
    (output_dir / "visual-qa.md").write_text(
        visual_qa_markdown(repo, approved["school_key"]),
        encoding="utf-8",
    )
    return manifest


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Preflight, approve, transactionally apply, or verify one school onboarding."
    )
    parser.add_argument("school_key")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--preflight", action="store_true")
    mode.add_argument("--approve", action="store_true")
    mode.add_argument("--apply", action="store_true")
    mode.add_argument("--verify", action="store_true")
    parser.add_argument("--repo", type=Path, default=None)
    parser.add_argument("--output-dir", type=Path, default=None)
    parser.add_argument("--approved-by", default="project-owner")
    parser.add_argument(
        "--approved-plan",
        default="",
        help="Exact SHA-256 emitted by --approve; required by --apply.",
    )
    parser.add_argument("--plan-file", type=Path, default=None)
    parser.add_argument("--review-file", type=Path, default=None)
    parser.add_argument("--approved-plan-file", type=Path, default=None)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    repo = args.repo.resolve() if args.repo else Path(__file__).resolve().parents[1]
    output_dir = (
        args.output_dir.resolve()
        if args.output_dir
        else repo / ".onboarding" / args.school_key
    )
    plan_path = args.plan_file.resolve() if args.plan_file else output_dir / "plan.json"
    review_path = args.review_file.resolve() if args.review_file else output_dir / "review.csv"
    approved_path = (
        args.approved_plan_file.resolve()
        if args.approved_plan_file
        else output_dir / "approved-plan.json"
    )

    try:
        if args.preflight:
            ensure_package_checkpoint(repo)
            assert_no_unapproved_semantic_drift(repo, args.school_key)
            plan = build_plan(repo, args.school_key)
            paths = write_preflight_artifacts(plan, output_dir)
            summary = plan.get("summary", {})
            print("College Basketball History — sealed onboarding preflight")
            print(f"School:      {args.school_key}")
            print(f"Blockers:    {len(plan.get('blockers', [])):,}")
            print(f"Warnings:    {len(plan.get('warnings', [])):,}")
            print(f"Decisions:   {len(plan.get('decisions', [])):,}")
            if summary:
                print(
                    "Prediction:  "
                    f"{summary.get('existing_game_matches', 0):,} matches, "
                    f"{summary.get('new_canonical_games', 0):,} new, "
                    f"{summary.get('discrepancies_to_add', 0):,} definite / "
                    f"{summary.get('conditional_discrepancies', 0):,} conditional discrepancies"
                )
                if summary.get("pre_cutoff_rows", 0):
                    print(
                        "PUBLIC SCOPE: published history begins with "
                        f"{summary.get('history_start_season') or '[unknown]'}; "
                        f"{summary.get('pre_cutoff_rows', 0):,} researched rows from "
                        f"{summary.get('pre_cutoff_first_season') or '[unknown]'} through "
                        f"{summary.get('pre_cutoff_last_season') or '[unknown]'} "
                        "will remain outside the public page unless history scope changes."
                    )
            print(f"Review:      {paths['report']}")
            print(f"Decision CSV:{paths['review']}")
            if plan.get("blockers"):
                print("\nSTOP: clear every blocker, then rerun --preflight.")
                return 1
            if plan.get("decisions"):
                print(
                    "\nOWNER GATE 1: fill decision and resolution_basis in review.csv, "
                    "then run --approve."
                )
            else:
                print("\nPASS: no owner decisions are pending for this already-complete state.")
            return 0

        if args.approve:
            ensure_package_checkpoint(repo)
            assert_no_unapproved_semantic_drift(repo, args.school_key)
            approved, approved_hash = approve_plan(
                repo,
                plan_path,
                review_path,
                args.approved_by,
            )
            path = write_approved_plan(approved, output_dir)
            print("OWNER GATE 1 SEALED")
            print(f"Approved plan: {approved_hash}")
            print(f"File:          {path}")
            print(
                "Apply exactly this reviewed state with:\n"
                f"python tools/onboard_school.py {args.school_key} --apply "
                f"--approved-plan {approved_hash}"
            )
            return 0

        if args.apply:
            assert_no_unapproved_semantic_drift(repo, args.school_key)
            if not approved_path.is_file():
                raise WorkflowError(f"approved plan file not found: {approved_path}")
            approved = json.loads(approved_path.read_text(encoding="utf-8"))
            verify_approved_plan(repo, approved, args.approved_plan)
            manifest = transactional_apply(repo, approved, output_dir)
            print("\nPASS: sealed plan applied transactionally and every automated gate passed.")
            print(f"Changed files: {len(manifest['changed_paths']):,}")
            print(f"Release manifest: {output_dir / 'release-manifest.json'}")
            print(
                "Next: python tools/release_school.py "
                f"{args.school_key} --prepare"
            )
            return 0

        changed = [
            line.strip()
            for line in git(repo, "diff", "--name-only", "HEAD").splitlines()
            if line.strip()
        ]
        manifest_path = output_dir / "release-manifest.json"
        gate_kwargs = {}
        if manifest_path.is_file():
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            if manifest.get("school_key") != args.school_key:
                raise WorkflowError("verification manifest belongs to another school")
            gate_kwargs = correction_gate_kwargs_from_manifest(
                manifest, args.school_key,
            )
        run_gates(
            repo, args.school_key, changed, include_tests=True, **gate_kwargs
        )
        print("\nPASS: verification suite completed.")
        return 0
    except (WorkflowError, FileNotFoundError, KeyError, ValueError) as exc:
        print(f"FAIL: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
