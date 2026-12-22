#!/usr/bin/env python3
"""Sealed transaction for duplicate merges and in-place venue geography corrections."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import subprocess
import sys
from pathlib import Path


class TransactionError(RuntimeError):
    pass


def clean(value):
    return "" if value is None else str(value).strip()


def stable(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def htext(value):
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def hfile(path: Path):
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def git_head(repo: Path):
    result = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=repo,
        text=True,
        capture_output=True,
    )
    return result.stdout.strip() if result.returncode == 0 else ""


def read_csv(path: Path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        return list(reader.fieldnames or []), list(reader)


def write_csv(path: Path, fields, rows):
    raw = path.read_bytes()
    bom = raw.startswith(b"\xef\xbb\xbf")
    newline = "\r\n" if b"\r\n" in raw else "\n"
    encoding = "utf-8-sig" if bom else "utf-8"
    temporary = path.with_suffix(path.suffix + ".tmp")
    with temporary.open("w", encoding=encoding, newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator=newline)
        writer.writeheader()
        writer.writerows({field: row.get(field, "") for field in fields} for row in rows)
    temporary.replace(path)


def merge_text(left: str, right: str) -> str:
    parts = []
    for value in (left, right):
        for part in clean(value).split(" | "):
            part = part.strip()
            if part and part not in parts:
                parts.append(part)
    return " | ".join(parts)


def registry_marker_token(venue_key: str) -> str:
    return f";venue_key={venue_key};"


def rewrite_registry_marker_keys(notes: str, absorbed_key: str, survivor_key: str):
    old = registry_marker_token(absorbed_key)
    new = registry_marker_token(survivor_key)
    count = (notes or "").count(old)
    return (notes or "").replace(old, new), count


def load_spec(path: Path):
    doc = json.loads(path.read_text(encoding="utf-8"))
    if doc.get("schema_version") != 1:
        raise TransactionError("spec must use schema_version 1")

    raw_merges = doc.get("merges", [])
    raw_corrections = doc.get("geography_corrections", [])
    if not isinstance(raw_merges, list) or not isinstance(raw_corrections, list):
        raise TransactionError(
            "spec merges and geography_corrections must both be lists"
        )
    if not raw_merges and not raw_corrections:
        raise TransactionError(
            "spec must contain at least one merge or geography correction"
        )

    merges = []
    used_absorbed = set()
    merge_ids = set()
    for raw in raw_merges:
        survivor = clean(raw.get("survivor_venue_id"))
        absorbed = clean(raw.get("absorbed_venue_id"))
        basis = clean(raw.get("resolution_basis"))
        if not survivor or not absorbed or survivor == absorbed or not basis:
            raise TransactionError(
                "each merge requires survivor, absorbed, and resolution_basis"
            )
        if absorbed in used_absorbed:
            raise TransactionError(f"absorbed venue listed twice: {absorbed}")
        used_absorbed.add(absorbed)
        merge_ids.update({survivor, absorbed})
        merges.append(
            {
                "survivor_venue_id": survivor,
                "absorbed_venue_id": absorbed,
                "resolution_basis": basis,
                "expected_canonical_rows": raw.get("expected_canonical_rows"),
                "expected_school_rows": raw.get("expected_school_rows"),
            }
        )

    geography_corrections = []
    used_correction_ids = set()
    for raw in raw_corrections:
        venue_id = clean(raw.get("venue_id"))
        venue_key = clean(raw.get("venue_key"))
        from_city = clean(raw.get("from_city"))
        from_state = clean(raw.get("from_state"))
        to_city = clean(raw.get("to_city"))
        to_state = clean(raw.get("to_state"))
        basis = clean(raw.get("resolution_basis"))
        if not all(
            (
                venue_id,
                venue_key,
                from_city,
                from_state,
                to_city,
                to_state,
                basis,
            )
        ):
            raise TransactionError(
                "each geography correction requires venue_id, venue_key, "
                "from_city, from_state, to_city, to_state, and resolution_basis"
            )
        if (from_city, from_state) == (to_city, to_state):
            raise TransactionError(
                f"{venue_id}: geography correction must change city/state"
            )
        if venue_id in used_correction_ids:
            raise TransactionError(
                f"geography correction venue listed twice: {venue_id}"
            )
        used_correction_ids.add(venue_id)
        geography_corrections.append(
            {
                "venue_id": venue_id,
                "venue_key": venue_key,
                "from_city": from_city,
                "from_state": from_state,
                "to_city": to_city,
                "to_state": to_state,
                "resolution_basis": basis,
                "expected_canonical_rows": raw.get("expected_canonical_rows"),
                "expected_school_rows": raw.get("expected_school_rows"),
            }
        )

    return {
        "merges": merges,
        "geography_corrections": geography_corrections,
    }


def structured_school_paths(repo: Path):
    return sorted((repo / "schools").glob("*/venues.csv"))


def _assert_expected(label: str, expected, actual: int, blockers: list[str]):
    if expected is None:
        return
    try:
        expected_int = int(expected)
    except (TypeError, ValueError):
        blockers.append(f"{label}: invalid expected count {expected!r}")
        return
    if expected_int != actual:
        blockers.append(f"{label}: expected {expected_int}, found {actual}")


def build_plan(repo: Path, spec_path: Path):
    repo = repo.resolve()
    spec_path = spec_path.resolve()
    spec = load_spec(spec_path)
    merges = spec["merges"]
    geography_corrections = spec["geography_corrections"]

    venue_path = repo / "data/reference/venues.csv"
    names_path = repo / "data/reference/venue-names.csv"
    canonical_path = repo / "data/canonical/games.csv"
    assertions_path = repo / "data/evidence/game-assertions.csv"
    ncaa_path = repo / "data/evidence/ncaa-tournament-sites.csv"

    _, venues = read_csv(venue_path)
    _, names = read_csv(names_path)
    cfields, canonical = read_csv(canonical_path)
    if assertions_path.exists():
        afields, assertions = read_csv(assertions_path)
    else:
        afields, assertions = [], []
    _, ncaa_evidence = read_csv(ncaa_path) if ncaa_path.exists() else ([], [])

    by_id = {clean(row.get("venue_id")): row for row in venues}
    blockers = []
    rows = []
    touched_school_paths = set()

    planned_geography = {
        venue_id: (
            clean(row.get("city")),
            clean(row.get("state")),
        )
        for venue_id, row in by_id.items()
    }
    for correction in geography_corrections:
        venue = by_id.get(correction["venue_id"])
        if venue is None:
            continue
        if clean(venue.get("venue_key")) != correction["venue_key"]:
            continue
        current_geography = (
            clean(venue.get("city")),
            clean(venue.get("state")),
        )
        if current_geography != (
            correction["from_city"],
            correction["from_state"],
        ):
            continue
        planned_geography[correction["venue_id"]] = (
            correction["to_city"],
            correction["to_state"],
        )

    for merge in merges:
        survivor_id = merge["survivor_venue_id"]
        absorbed_id = merge["absorbed_venue_id"]
        survivor = by_id.get(survivor_id)
        absorbed = by_id.get(absorbed_id)
        if survivor is None or absorbed is None:
            blockers.append(
                f"{survivor_id}<-{absorbed_id}: survivor or absorbed venue missing"
            )
            continue
        survivor_geography = planned_geography.get(
            survivor_id,
            (clean(survivor.get("city")), clean(survivor.get("state"))),
        )
        absorbed_geography = planned_geography.get(
            absorbed_id,
            (clean(absorbed.get("city")), clean(absorbed.get("state"))),
        )
        if (
            survivor_geography[0].casefold() != absorbed_geography[0].casefold()
            or survivor_geography[1].upper() != absorbed_geography[1].upper()
        ):
            blockers.append(
                f"{survivor_id}<-{absorbed_id}: geography differs after planned "
                "corrections; not a mechanical duplicate"
            )

        canonical_count = sum(
            1 for row in canonical if clean(row.get("venue_id")) == absorbed_id
        )
        provenance_marker_count = sum(
            clean(row.get("notes")).count(registry_marker_token(clean(absorbed.get("venue_key"))))
            for row in canonical
            if clean(row.get("venue_id")) == absorbed_id
        )
        assertion_count = sum(
            1
            for row in assertions
            if clean(row.get("venue_id")) == absorbed_id
            or clean(row.get("venue_key")) == clean(absorbed.get("venue_key"))
        )
        school_refs = []
        for path in structured_school_paths(repo):
            _, school_rows = read_csv(path)
            count = sum(
                1 for row in school_rows if clean(row.get("venue_id")) == absorbed_id
            )
            if count:
                touched_school_paths.add(path)
                school_refs.append(
                    {"path": str(path.relative_to(repo)), "row_count": count}
                )
        school_count = sum(item["row_count"] for item in school_refs)
        name_count = sum(
            1 for row in names if clean(row.get("venue_id")) == absorbed_id
        )
        absorbed_key = clean(absorbed.get("venue_key"))
        affected_canonical_ids = {
            clean(row.get("canonical_game_id"))
            for row in canonical
            if clean(row.get("venue_id")) == absorbed_id
        }
        ncaa_matches = [
            row for row in ncaa_evidence
            if clean(row.get("venue_id")) == absorbed_id
            or clean(row.get("venue_key")) == absorbed_key
        ]
        for evidence in ncaa_matches:
            game_id = clean(evidence.get("canonical_game_id"))
            if (
                clean(evidence.get("venue_id")) != absorbed_id
                or clean(evidence.get("venue_key")) != absorbed_key
                or game_id not in affected_canonical_ids
            ):
                blockers.append(
                    f"{survivor_id}<-{absorbed_id}: NCAA site evidence {game_id} "
                    "disagrees with the absorbed canonical venue identity"
                )

        _assert_expected(
            f"{survivor_id}<-{absorbed_id} canonical rows",
            merge.get("expected_canonical_rows"),
            canonical_count,
            blockers,
        )
        _assert_expected(
            f"{survivor_id}<-{absorbed_id} school venue rows",
            merge.get("expected_school_rows"),
            school_count,
            blockers,
        )

        rows.append(
            {
                **merge,
                "survivor_venue_key": clean(survivor.get("venue_key")),
                "absorbed_venue_key": clean(absorbed.get("venue_key")),
                "city": survivor_geography[0],
                "state": survivor_geography[1],
                "canonical_rows": canonical_count,
                "provenance_markers": provenance_marker_count,
                "assertion_rows": assertion_count,
                "ncaa_evidence_rows": len(ncaa_matches),
                "school_rows": school_count,
                "school_files": school_refs,
                "venue_name_rows": name_count,
            }
        )


    correction_rows = []
    for correction in geography_corrections:
        venue_id = correction["venue_id"]
        venue_key = correction["venue_key"]
        venue = by_id.get(venue_id)
        if venue is None:
            blockers.append(f"{venue_id}: geography correction venue missing")
            continue

        actual_key = clean(venue.get("venue_key"))
        if actual_key != venue_key:
            blockers.append(
                f"{venue_id}: expected venue_key {venue_key!r}, found {actual_key!r}"
            )

        actual_geography = (
            clean(venue.get("city")),
            clean(venue.get("state")),
        )
        expected_geography = (
            correction["from_city"],
            correction["from_state"],
        )
        if actual_geography != expected_geography:
            blockers.append(
                f"{venue_id}: expected current geography "
                f"{expected_geography[0]!r}, {expected_geography[1]!r}; found "
                f"{actual_geography[0]!r}, {actual_geography[1]!r}"
            )

        canonical_matches = []
        for row in canonical:
            row_id = clean(row.get("venue_id"))
            row_key = clean(row.get("venue_key"))
            if row_id == venue_id:
                if row_key and row_key != venue_key:
                    blockers.append(
                        f"{venue_id}: canonical game "
                        f"{clean(row.get('canonical_game_id')) or '[unknown game]'} "
                        f"has conflicting venue_key {row_key!r}"
                    )
                canonical_matches.append(row)
            elif row_key == venue_key:
                blockers.append(
                    f"{venue_id}: canonical game "
                    f"{clean(row.get('canonical_game_id')) or '[unknown game]'} "
                    "references the venue_key without the matching venue_id"
                )

        school_refs = []
        for path in structured_school_paths(repo):
            _, school_rows = read_csv(path)
            count = 0
            for row in school_rows:
                row_id = clean(row.get("venue_id"))
                row_key = clean(row.get("venue_key"))
                if row_id == venue_id:
                    if row_key and row_key != venue_key:
                        blockers.append(
                            f"{venue_id}: {path.relative_to(repo)} has conflicting "
                            f"venue_key {row_key!r}"
                        )
                    count += 1
                elif row_key == venue_key:
                    blockers.append(
                        f"{venue_id}: {path.relative_to(repo)} references the "
                        "venue_key without the matching venue_id"
                    )
            if count:
                touched_school_paths.add(path)
                school_refs.append(
                    {"path": str(path.relative_to(repo)), "row_count": count}
                )

        canonical_count = len(canonical_matches)
        school_count = sum(item["row_count"] for item in school_refs)
        source_assertion_count = sum(
            1
            for row in assertions
            if clean(row.get("venue_id")) == venue_id
            or clean(row.get("venue_key")) == venue_key
        )
        ncaa_evidence_count = sum(
            1
            for row in ncaa_evidence
            if clean(row.get("venue_id")) == venue_id
            or clean(row.get("venue_key")) == venue_key
        )

        _assert_expected(
            f"{venue_id} geography canonical rows",
            correction.get("expected_canonical_rows"),
            canonical_count,
            blockers,
        )
        _assert_expected(
            f"{venue_id} geography school venue rows",
            correction.get("expected_school_rows"),
            school_count,
            blockers,
        )

        correction_rows.append(
            {
                **correction,
                "canonical_rows": canonical_count,
                "source_assertion_rows": source_assertion_count,
                "ncaa_evidence_rows": ncaa_evidence_count,
                "school_rows": school_count,
                "school_files": school_refs,
            }
        )

    fingerprint_paths = [
        venue_path,
        names_path,
        canonical_path,
        spec_path,
    ]
    if assertions_path.exists():
        fingerprint_paths.append(assertions_path)
    if ncaa_path.exists():
        fingerprint_paths.append(ncaa_path)
    fingerprint_paths.extend(sorted(touched_school_paths))
    fingerprints = {
        str(path.relative_to(repo)) if path.is_relative_to(repo) else str(path): hfile(path)
        for path in fingerprint_paths
    }

    core = {
        "schema_version": 1,
        "git_head": git_head(repo),
        "spec": str(spec_path.relative_to(repo)) if spec_path.is_relative_to(repo) else str(spec_path),
        "merges": rows,
        "geography_corrections": correction_rows,
        "blockers": sorted(set(blockers)),
        "fingerprints": fingerprints,
    }
    core["plan_sha256"] = htext(stable(core))
    return core


def assert_ready(plan):
    if plan["blockers"]:
        raise TransactionError("plan blockers: " + " | ".join(plan["blockers"][:8]))


def _dedupe_names(rows):
    output = []
    seen = {}
    key_fields = (
        "venue_id",
        "normalized_name",
        "name_type",
        "valid_from",
        "valid_to",
        "date_precision",
    )
    for row in rows:
        key = tuple(clean(row.get(field)) for field in key_fields)
        prior = seen.get(key)
        if prior is None:
            copy = dict(row)
            seen[key] = copy
            output.append(copy)
            continue
        prior["source_basis"] = merge_text(prior.get("source_basis", ""), row.get("source_basis", ""))
        prior["notes"] = merge_text(prior.get("notes", ""), row.get("notes", ""))
    return output


def _run_validation(repo: Path):
    result = subprocess.run([sys.executable, "tools/validate_data.py"], cwd=repo)
    if result.returncode:
        raise TransactionError("validate_data failed")


def _site_json_paths(repo: Path) -> set[Path]:
    site_data = repo / "site" / "data"
    if not site_data.exists():
        return set()
    return {path for path in site_data.rglob("*.json") if path.is_file()}


def _snapshot_site_data(repo: Path) -> dict[Path, bytes]:
    return {path: path.read_bytes() for path in _site_json_paths(repo)}


def _restore_site_data(repo: Path, snapshot: dict[Path, bytes]) -> None:
    before_paths = set(snapshot)
    for path in _site_json_paths(repo) - before_paths:
        path.unlink()
    for path, payload in snapshot.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(payload)


def _run_site_refresh(repo: Path) -> None:
    commands = (
        [sys.executable, "tools/build_site_data.py", "--apply"],
        [sys.executable, "tools/check_site_data_freshness.py"],
    )
    for command in commands:
        result = subprocess.run(command, cwd=repo)
        if result.returncode:
            raise TransactionError(
                "derived site refresh failed: " + " ".join(command[1:])
            )


def _changed_site_file_count(
    repo: Path,
    snapshot: dict[Path, bytes],
) -> int:
    paths = set(snapshot) | _site_json_paths(repo)
    changed = 0
    for path in paths:
        before = snapshot.get(path)
        after = path.read_bytes() if path.is_file() else None
        if before != after:
            changed += 1
    return changed


def apply_transaction(
    repo: Path,
    spec_path: Path,
    expected_plan_sha256: str,
    *,
    run_validation: bool = True,
):
    repo = repo.resolve()
    spec_path = spec_path.resolve()
    plan = build_plan(repo, spec_path)
    assert_ready(plan)
    if clean(expected_plan_sha256) != plan["plan_sha256"]:
        raise TransactionError(
            "sealed plan hash mismatch: "
            f"expected {expected_plan_sha256}, actual {plan['plan_sha256']}"
        )

    venue_path = repo / "data/reference/venues.csv"
    names_path = repo / "data/reference/venue-names.csv"
    canonical_path = repo / "data/canonical/games.csv"
    assertions_path = repo / "data/evidence/game-assertions.csv"
    ncaa_path = repo / "data/evidence/ncaa-tournament-sites.csv"

    paths = {venue_path, names_path, canonical_path}
    if assertions_path.exists():
        paths.add(assertions_path)
    if ncaa_path.exists():
        paths.add(ncaa_path)
    for merge in plan["merges"]:
        for item in merge["school_files"]:
            paths.add(repo / item["path"])
    for correction in plan["geography_corrections"]:
        for item in correction["school_files"]:
            paths.add(repo / item["path"])

    originals = {path: path.read_bytes() for path in paths}
    site_originals = _snapshot_site_data(repo) if run_validation else {}
    site_files_refreshed = 0
    chronology_receipt = None

    try:
        vfields, venues = read_csv(venue_path)
        nfields, names = read_csv(names_path)
        cfields, canonical = read_csv(canonical_path)
        if assertions_path.exists():
            afields, assertions = read_csv(assertions_path)
        else:
            afields, assertions = [], []
        ncaa_fields, ncaa_evidence = (
            read_csv(ncaa_path) if ncaa_path.exists() else ([], [])
        )

        canonical_updates = 0
        provenance_marker_updates = 0
        assertion_updates = 0
        ncaa_evidence_updates = 0
        school_updates = 0
        names_reassigned = 0
        venue_geography_corrections = 0
        canonical_geography_updates = 0
        school_geography_updates = 0

        for correction in plan["geography_corrections"]:
            venue_id = correction["venue_id"]
            venue_key = correction["venue_key"]
            by_id = {clean(row.get("venue_id")): row for row in venues}
            venue = by_id[venue_id]
            venue["city"] = correction["to_city"]
            venue["state"] = correction["to_state"]

            if "site_city" not in cfields or "site_state" not in cfields:
                raise TransactionError(
                    "canonical games lack site_city/site_state required for "
                    "venue geography correction"
                )
            canonical_changed = 0
            for row in canonical:
                if clean(row.get("venue_id")) != venue_id:
                    continue
                if "venue_key" in cfields and clean(row.get("venue_key")) not in {
                    "",
                    venue_key,
                }:
                    raise TransactionError(
                        f"{venue_id}: canonical venue_key changed after planning"
                    )
                row["site_city"] = correction["to_city"]
                row["site_state"] = correction["to_state"]
                canonical_changed += 1
            if canonical_changed != correction["canonical_rows"]:
                raise TransactionError(
                    f"{venue_id}: planned {correction['canonical_rows']} canonical "
                    f"geography updates, found {canonical_changed}"
                )
            canonical_geography_updates += canonical_changed

            for item in correction["school_files"]:
                path = repo / item["path"]
                fields, rows = read_csv(path)
                if "city" not in fields or "state" not in fields:
                    raise TransactionError(
                        f"{item['path']}: school venue rows lack city/state"
                    )
                changed = 0
                for row in rows:
                    if clean(row.get("venue_id")) != venue_id:
                        continue
                    if "venue_key" in fields and clean(row.get("venue_key")) not in {
                        "",
                        venue_key,
                    }:
                        raise TransactionError(
                            f"{item['path']}: venue_key changed after planning"
                        )
                    row["city"] = correction["to_city"]
                    row["state"] = correction["to_state"]
                    changed += 1
                if changed != item["row_count"]:
                    raise TransactionError(
                        f"{item['path']}: planned {item['row_count']} geography "
                        f"updates, found {changed}"
                    )
                write_csv(path, fields, rows)
                school_geography_updates += changed

            venue_geography_corrections += 1

        for merge in plan["merges"]:
            survivor_id = merge["survivor_venue_id"]
            absorbed_id = merge["absorbed_venue_id"]
            by_id = {clean(row.get("venue_id")): row for row in venues}
            survivor = by_id[survivor_id]
            absorbed = by_id[absorbed_id]
            survivor_key = clean(survivor.get("venue_key"))
            absorbed_key = clean(absorbed.get("venue_key"))

            retirement_note = (
                f"{absorbed_id} retired during shared-reference reconciliation after "
                f"determining {clean(absorbed.get('display_name'))} and "
                f"{clean(survivor.get('display_name'))} are the same physical venue; "
                f"{absorbed_id} must not be reused."
            )
            survivor["source_basis"] = merge_text(
                survivor.get("source_basis", ""), absorbed.get("source_basis", "")
            )
            survivor["notes"] = merge_text(
                survivor.get("notes", ""), retirement_note
            )
            venues = [
                row for row in venues if clean(row.get("venue_id")) != absorbed_id
            ]

            for row in names:
                if clean(row.get("venue_id")) != absorbed_id:
                    continue
                row["venue_id"] = survivor_id
                if clean(row.get("name_type")) == "PROJECT_DISPLAY":
                    row["name_type"] = "HISTORICAL_OR_ALIAS"
                row["notes"] = merge_text(
                    row.get("notes", ""),
                    f"Reassigned from retired {absorbed_id} to {survivor_id}.",
                )
                names_reassigned += 1
            names = _dedupe_names(names)

            for row in canonical:
                if clean(row.get("venue_id")) != absorbed_id:
                    continue
                row["venue_id"] = survivor_id
                if "venue_key" in cfields:
                    row["venue_key"] = survivor_key
                if "site_city" in cfields:
                    row["site_city"] = clean(survivor.get("city"))
                if "site_state" in cfields:
                    row["site_state"] = clean(survivor.get("state"))
                if "notes" in cfields:
                    rewritten, marker_count = rewrite_registry_marker_keys(
                        row.get("notes", ""),
                        absorbed_key,
                        survivor_key,
                    )
                    row["notes"] = rewritten
                    provenance_marker_updates += marker_count
                canonical_updates += 1

            for row in assertions:
                matched = False
                if "venue_id" in afields and clean(row.get("venue_id")) == absorbed_id:
                    row["venue_id"] = survivor_id
                    matched = True
                if "venue_key" in afields and clean(row.get("venue_key")) == absorbed_key:
                    row["venue_key"] = survivor_key
                    matched = True
                if matched:
                    if "site_city" in afields:
                        row["site_city"] = clean(survivor.get("city"))
                    if "site_state" in afields:
                        row["site_state"] = clean(survivor.get("state"))
                    assertion_updates += 1

            ncaa_changed = 0
            for row in ncaa_evidence:
                if (
                    clean(row.get("venue_id")) == absorbed_id
                    or clean(row.get("venue_key")) == absorbed_key
                ):
                    row["venue_id"] = survivor_id
                    row["venue_key"] = survivor_key
                    ncaa_changed += 1
            if ncaa_changed != merge["ncaa_evidence_rows"]:
                raise TransactionError(
                    "planned NCAA site-evidence updates differ from applied updates"
                )
            ncaa_evidence_updates += ncaa_changed

            for item in merge["school_files"]:
                path = repo / item["path"]
                fields, rows = read_csv(path)
                changed = 0
                for row in rows:
                    if clean(row.get("venue_id")) != absorbed_id:
                        continue
                    row["venue_id"] = survivor_id
                    if "venue_key" in fields:
                        row["venue_key"] = survivor_key
                    if "city" in fields:
                        row["city"] = clean(survivor.get("city"))
                    if "state" in fields:
                        row["state"] = clean(survivor.get("state"))
                    if "notes" in fields:
                        row["notes"] = merge_text(
                            row.get("notes", ""),
                            f"Shared-reference reconciliation remapped retired "
                            f"{absorbed_id} to {survivor_id}.",
                        )
                    changed += 1
                if changed != item["row_count"]:
                    raise TransactionError(
                        f"{item['path']}: planned {item['row_count']} updates, found {changed}"
                    )
                write_csv(path, fields, rows)
                school_updates += changed



        write_csv(venue_path, vfields, venues)
        if plan["merges"]:
            write_csv(names_path, nfields, names)
        if canonical_updates or canonical_geography_updates:
            write_csv(canonical_path, cfields, canonical)
        if assertions_path.exists() and assertion_updates:
            write_csv(assertions_path, afields, assertions)
        if ncaa_path.exists() and ncaa_evidence_updates:
            write_csv(ncaa_path, ncaa_fields, ncaa_evidence)

        absorbed_ids = {merge["absorbed_venue_id"] for merge in plan["merges"]}
        _, venues_check = read_csv(venue_path)
        _, names_check = read_csv(names_path)
        _, canonical_check = read_csv(canonical_path)
        if any(clean(row.get("venue_id")) in absorbed_ids for row in venues_check):
            raise TransactionError("postcondition: absorbed venue remains in venues.csv")
        if any(clean(row.get("venue_id")) in absorbed_ids for row in names_check):
            raise TransactionError("postcondition: absorbed venue remains in venue-names.csv")
        if any(clean(row.get("venue_id")) in absorbed_ids for row in canonical_check):
            raise TransactionError("postcondition: absorbed venue remains in canonical games")
        absorbed_keys = {
            merge["absorbed_venue_key"]
            for merge in plan["merges"]
        }
        if any(
            registry_marker_token(key) in clean(row.get("notes"))
            for row in canonical_check
            for key in absorbed_keys
        ):
            raise TransactionError(
                "postcondition: absorbed venue_key remains in canonical provenance marker"
            )
        for path in structured_school_paths(repo):
            _, rows = read_csv(path)
            if any(clean(row.get("venue_id")) in absorbed_ids for row in rows):
                raise TransactionError(
                    f"postcondition: absorbed venue remains active in {path.relative_to(repo)}"
                )
        if assertions_path.exists():
            _, assertion_check = read_csv(assertions_path)
            if "venue_id" in afields and any(
                clean(row.get("venue_id")) in absorbed_ids for row in assertion_check
            ):
                raise TransactionError("postcondition: absorbed venue remains in assertions")

        if ncaa_path.exists():
            _, ncaa_check = read_csv(ncaa_path)
            if any(
                clean(row.get("venue_id")) in absorbed_ids
                or clean(row.get("venue_key")) in absorbed_keys
                for row in ncaa_check
            ):
                raise TransactionError("postcondition: retired identity remains in NCAA site evidence")


        venues_by_id_check = {
            clean(row.get("venue_id")): row for row in venues_check
        }
        absorbed_to_survivor = {
            merge["absorbed_venue_id"]: merge["survivor_venue_id"]
            for merge in plan["merges"]
        }
        survivor_keys = {
            merge["survivor_venue_id"]: merge["survivor_venue_key"]
            for merge in plan["merges"]
        }
        for correction in plan["geography_corrections"]:
            venue_id = correction["venue_id"]
            venue_key = correction["venue_key"]
            postcondition_id = absorbed_to_survivor.get(venue_id, venue_id)
            venue = venues_by_id_check.get(postcondition_id)
            if venue is None:
                raise TransactionError(
                    f"postcondition: geography-corrected venue {venue_id} missing"
                )
            expected_key = (
                survivor_keys[postcondition_id]
                if venue_id in absorbed_to_survivor
                else venue_key
            )
            if clean(venue.get("venue_key")) != expected_key:
                raise TransactionError(
                    f"postcondition: geography correction changed venue_key for {venue_id}"
                )
            expected_geo = (
                correction["to_city"],
                correction["to_state"],
            )
            if (
                clean(venue.get("city")),
                clean(venue.get("state")),
            ) != expected_geo:
                raise TransactionError(
                    f"postcondition: venue registry geography not corrected for {venue_id}"
                )
            for row in canonical_check:
                if clean(row.get("venue_id")) != postcondition_id:
                    continue
                if (
                    clean(row.get("site_city")),
                    clean(row.get("site_state")),
                ) != expected_geo:
                    raise TransactionError(
                        f"postcondition: canonical geography not corrected for {venue_id}"
                    )
            for item in correction["school_files"]:
                _, school_rows = read_csv(repo / item["path"])
                for row in school_rows:
                    if clean(row.get("venue_id")) != postcondition_id:
                        continue
                    if (
                        clean(row.get("city")),
                        clean(row.get("state")),
                    ) != expected_geo:
                        raise TransactionError(
                            f"postcondition: school venue geography not corrected in "
                            f"{item['path']}"
                        )

        if plan["geography_corrections"] and not plan["merges"]:
            for preserved_path in (names_path, assertions_path, ncaa_path):
                if preserved_path.exists() and preserved_path.read_bytes() != originals[preserved_path]:
                    raise TransactionError(
                        "postcondition: geography-only correction modified source/identity "
                        f"evidence surface {preserved_path.relative_to(repo)}"
                    )

        from venue_maintenance_chronology import prepare_receipt
        receipt = prepare_receipt(repo, plan, originals)
        if receipt is not None:
            target, payload = receipt
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(payload)
            chronology_receipt = target

        if run_validation:
            _run_validation(repo)
            _run_site_refresh(repo)
            site_files_refreshed = _changed_site_file_count(
                repo,
                site_originals,
            )

    except Exception:
        if chronology_receipt is not None:
            chronology_receipt.unlink(missing_ok=True)
        for path, data in originals.items():
            path.write_bytes(data)
        if run_validation:
            _restore_site_data(repo, site_originals)
        raise

    return {
        "plan_sha256": plan["plan_sha256"],
        "canonical_rows_updated": canonical_updates + canonical_geography_updates,
        "canonical_identity_rows_updated": canonical_updates,
        "canonical_geography_rows_updated": canonical_geography_updates,
        "provenance_markers_updated": provenance_marker_updates,
        "assertion_rows_updated": assertion_updates,
        "ncaa_evidence_rows_updated": ncaa_evidence_updates,
        "school_rows_updated": school_updates + school_geography_updates,
        "school_identity_rows_updated": school_updates,
        "school_geography_rows_updated": school_geography_updates,
        "venue_name_rows_reassigned": names_reassigned,
        "venues_retired": len(plan["merges"]),
        "venue_geography_corrections": venue_geography_corrections,
        "site_files_refreshed": site_files_refreshed,
    }


def main():
    parser = argparse.ArgumentParser(
        description=(
            "Plan/apply exact venue geography corrections followed by duplicate "
            "venue identity reconciliation."
        )
    )
    parser.add_argument(
        "--repo",
        type=Path,
        default=Path(__file__).resolve().parents[1],
    )
    sub = parser.add_subparsers(dest="command", required=True)

    plan_parser = sub.add_parser("plan")
    plan_parser.add_argument("spec", type=Path)
    plan_parser.add_argument("--output", type=Path)
    plan_parser.add_argument("--json", action="store_true")

    apply_parser = sub.add_parser("apply")
    apply_parser.add_argument("spec", type=Path)
    apply_parser.add_argument("--expected-plan-sha256", required=True)
    apply_parser.add_argument("--apply", action="store_true")

    args = parser.parse_args()
    repo = args.repo.resolve()

    try:
        if args.command == "plan":
            plan = build_plan(repo, args.spec)
            if args.output:
                args.output.parent.mkdir(parents=True, exist_ok=True)
                args.output.write_text(
                    json.dumps(plan, indent=2, sort_keys=True) + "\n",
                    encoding="utf-8",
                )
            if args.json:
                print(json.dumps(plan, indent=2, sort_keys=True))
            else:
                print("VENUE IDENTITY TRANSACTION PLAN")
                for merge in plan["merges"]:
                    print(
                        f"{merge['survivor_venue_id']} <- {merge['absorbed_venue_id']}: "
                        f"canonical={merge['canonical_rows']} "
                        f"markers={merge['provenance_markers']} "
                        f"assertions={merge['assertion_rows']} "
                        f"ncaa={merge['ncaa_evidence_rows']} "
                        f"school={merge['school_rows']} names={merge['venue_name_rows']}"
                    )
                for correction in plan["geography_corrections"]:
                    print(
                        f"{correction['venue_id']} geography: "
                        f"{correction['from_city']}, {correction['from_state']} -> "
                        f"{correction['to_city']}, {correction['to_state']} "
                        f"canonical={correction['canonical_rows']} "
                        f"source_assertions={correction['source_assertion_rows']} "
                        f"ncaa={correction['ncaa_evidence_rows']} "
                        f"school={correction['school_rows']}"
                    )
                print(f"blockers={len(plan['blockers'])}")
                print(f"plan sha256: {plan['plan_sha256']}")
            return 2 if plan["blockers"] else 0

        if not args.apply:
            raise TransactionError("apply command requires explicit --apply")
        result = apply_transaction(
            repo,
            args.spec,
            args.expected_plan_sha256,
        )
        print("PASS: " + stable(result))
        return 0
    except (
        TransactionError,
        FileNotFoundError,
        ValueError,
        KeyError,
        json.JSONDecodeError,
    ) as exc:
        print("FAIL:", exc)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
