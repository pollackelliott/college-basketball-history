#!/usr/bin/env python3
"""Deterministic public primary-home history from accepted school venue ledgers.

Only documented principal home relationships are represented. Exactly three
owner-designated schools may display additional simultaneous home facilities.
This is *presentation* metadata; no site/H-A-N historical claim is inferred.
"""
from __future__ import annotations

import csv
import datetime as dt
import json
import re
import subprocess
from pathlib import Path
from home_arena_annotation_overrides import (
    build_annotation_overrides, build_annotation_note,
    ANNOTATION_EXPANSION_SUCCESSOR_GUARDS,
)
from home_chronology_accounting import KIND as CHRONOLOGY_CONTRACT, accounting_report



from home_chronology_contract import (
    CONCURRENT_HOME_EXCEPTIONS,
    EXACT_DATED_PRINCIPAL_ADDITIONS,
    PRIMARY_RELATIONSHIP_TYPES,
    ST_JOHNS_PRINCIPAL_IDS,
    presentation_role,
    PUBLIC_FIELDS,
    project_primary_rows,
    relationship_identity,
    _tenure_bounds,
)


# Exact, owner-directed website presentation chronologies (December 2026).
# These are display selections only. The original school venue ledgers retain
# their full evidence, aliases, game-specific HOME sites, and chronology limits.
# Each tuple is (existing physical VEN ID, public display name, year-range text,
# former-name annotation). A semicolon denotes separated tenures of ONE building.
# UCF is corroborated by the 2007 UCF athletics permanent-home retrospective;
# Miami's earlier home sites are not represented as a continuous primary arena.
PRIMARY_HOME_DISPLAY_OVERRIDES = {
    # Accepted Air Force legacy chronology; the frozen ledger and seal stay unchanged.
    "air-force": (
        ("VEN-001194", "Cadet Gymnasium", "1958–1968", ""),
        ("VEN-000497", "Clune Arena", "1968–Present", "Cadet Field House"),
    ),
    "california": (
        ("VEN-000635", "Old Harmon Gymnasium", "1908–1933", ""),
        ("VEN-000393", "Haas Pavilion", "1933–1997; 1999–Present",
         "Men’s Gym (1933–1959); Harmon Gym (1959–1997)"),
        ("VEN-000153", "Oakland Coliseum Arena", "1997–1999", ""),
    ),
    "utah": (
        ("VEN-000595", "Deseret Gymnasium", "1910–1939", ""),
        ("VEN-000582", "Einar Nielsen Fieldhouse", "1940–1969", ""),
        ("VEN-000097", "Jon M. Huntsman Center", "1969–Present", ""),
    ),
    "saint-louis": (
        ("VEN-001022", "St. Louis Armory", "1914–1919", ""),
        ("VEN-001016", "First Regiment Armory", "1920–1925", ""),
        ("VEN-001026", "West Pine Gym", "1925–1945", ""),
        ("VEN-000500", "Kiel Auditorium", "1945–1968; 1973–1978; 1982–1991", ""),
        ("VEN-000193", "St. Louis Arena", "1968–1973; 1978–1982; 1991–1994", ""),
        ("VEN-000060", "Scottrade Center", "1994–2008",
         "Kiel Center; Savvis Center"),
        ("VEN-001014", "Chaifetz Arena", "2008–Present", ""),
    ),
    "miami": (
        ("VEN-000539", "James L. Knight Center", "1985–1988", ""),
        ("VEN-000134", "Miami Arena", "1988–2003", ""),
        ("VEN-000457", "Watsco Center", "2003–Present", ""),
    ),
    "ucf": (
        ("VEN-000691", "Education Gym", "1976–1991", "UCF Gym"),
        ("VEN-000694", "Original UCF Arena", "1991–2007", "The Venue at UCF"),
        ("VEN-000038", "Addition Financial Arena", "2007–Present",
         "New UCF Arena; CFE Arena"),
    ),
    "fordham": (
        ("VEN-000748", "Rose Hill Gymnasium", "1925–Present", ""),
    ),
    "tennessee": (
        ("VEN-000223", "UT YMCA Gymnasium", "1908–1912", ""),
        ("VEN-000106", "Knoxville YMCA Gymnasium", "1912–1922", ""),
        ("VEN-000092", "Jefferson Hall", "1922–1932", ""),
        ("VEN-000007", "Alumni Memorial Auditorium-Gymnasium", "1932–1958", ""),
        ("VEN-000199", "Stokely Athletics Center", "1958–1987",
         "Armory-Fieldhouse (1958–1966)"),
        ("VEN-000211", "Thompson-Boling Arena", "1987–Present", ""),
    ),
}


def curated_primary_home_rows(program_key: str, rows: list[dict[str, str]],
                              fields: tuple[str, ...]) -> list[dict[str, str]] | None:
    specification = PRIMARY_HOME_DISPLAY_OVERRIDES.get(program_key)
    if specification is None:
        return None
    ledger_by_id: dict[str, list[dict[str, str]]] = {}
    for row in rows:
        venue_id = (row.get("venue_id") or "").strip()
        if venue_id:
            ledger_by_id.setdefault(venue_id, []).append(row)

    result = []
    for venue_id, display_name, years, former in specification:
        matches = ledger_by_id.get(venue_id, [])
        if not matches:
            raise ValueError(
                f"{program_key}: owner display references absent physical venue {venue_id}"
            )
        row = matches[0]
        if row.get("source_program_key", "").strip() != program_key:
            raise ValueError(f"{program_key}: misbound owner display venue {venue_id}")
        result.append({
            **{field: (row.get(field) or "").strip() for field in fields},
            "venue_id": venue_id,
            "canonical_name": display_name,
            "display_role": "primary",
            "display_years": years,
            "display_start_year": int(years[:4]),
            "former_names": [part.strip() for part in former.split(";") if part.strip()],
        })
    if len({row["venue_id"] for row in result}) != len(result):
        raise ValueError(f"{program_key}: same venue repeated in curated chronology")
    return result


def project_accounted_team(root: Path, program_key: str, rows: list[dict[str, str]],
                           resolved_accounting: dict, *, research_base_sha: str) -> list[dict]:
    """Project an independently authenticated, identity-resolved declaration.

    The caller must verify the frozen Research authority and every physical-key
    rebase before passing the resolved declaration. This is a publication
    projection, not a mechanism for authenticating arbitrary declarations or
    certifying historical source exhaustion. Never derive expected relationships
    from the final ledger or game assignments.
    """
    if not research_base_sha:
        raise ValueError(f"{program_key}: authenticated chronology Research base required")
    report = accounting_report(resolved_accounting, rows, school_key=program_key,
                               research_base_sha=research_base_sha, required=True,
                               require_registered=True)
    if report["status"] != "MECHANICALLY_READY" or report["errors"]:
        raise ValueError(f"{program_key}: principal chronology blocked: " + "; ".join(report["errors"]))
    expected = set(map(tuple, report["principal_relationships"]))
    with (root / "data/reference/venues.csv").open(encoding="utf-8-sig", newline="") as handle:
        registry = list(csv.DictReader(handle))
    by_key, by_id = {}, {}
    for registered in registry:
        key = registered.get("venue_key", "").strip()
        venue_id = registered.get("venue_id", "").strip()
        by_key.setdefault(key, []).append(registered)
        by_id.setdefault(venue_id, []).append(registered)
    for row in rows:
        if not project_primary_rows(program_key, [row], strict=True, require_registered=True):
            continue
        identity = relationship_identity(row)
        key = row["venue_key"].strip()
        venue_id = row["venue_id"].strip()
        matches = by_key.get(key, [])
        if (identity not in expected or len(matches) != 1 or len(by_id.get(venue_id, [])) != 1
                or matches[0]["venue_id"].strip() != venue_id):
            raise ValueError(f"{program_key}: principal relationship lacks exact registered physical identity: {key}")
    def order(row):
        start, end = _tenure_bounds(row)
        return (start[0] if start else dt.date.min, end[1] if end else dt.date.max,
                relationship_identity(row), row["venue_id"])

    ordered = sorted((row for row in rows if project_primary_rows(
        program_key, [row], strict=True, require_registered=True)), key=order)
    return [dict(row, display_contract=CHRONOLOGY_CONTRACT) for row in
            project_primary_rows(program_key, ordered, strict=True, require_registered=True)]


def verify_accounted_team_projection(payload, program_key, expected_rows):
    """Require the exact expected feed, including an explicitly empty team.

    This compares generated or deployment JSON to a projection already
    established from authenticated authority. It never grants release approval.
    """
    if (not isinstance(payload, dict) or payload.get("schema_version") != 1
            or not isinstance(payload.get("teams"), dict)
            or program_key not in payload["teams"]
            or payload["teams"][program_key] != expected_rows
            or program_key in payload.get("annotation_overrides", {})
            or program_key in payload.get("annotation_notes", {})):
        raise ValueError(f"{program_key}: public principal chronology differs from authenticated projection")
    return {"status": "PASS", "principal_relationship_count": len(expected_rows)}


def _approved_current_tenure_display(key, ledger, matches, patch):
    """Apply the exact display-only successor of the accepted Strahan tenure.

    Owner direction 897bae5c4afa6335c159936abc529671f3f7b224 explicitly
    requires 1982–Present. The independently authenticated relationship
    remains 1982-83 through the frozen 2025-26 cutoff. Do not generalize
    this exception to other schools, tenures, or multi-interval selections.
    """
    if (key != "texas-state" or patch != {
            "venue_id": "VEN-001008",
            "name": "Strahan Arena at the University Events Center",
            "role": "primary", "display_years": "1982–Present",
            "start_year": 1982, "former_names": ["Strahan Coliseum"],
        } or len(matches) != 1):
        return None
    expected = ANNOTATION_EXPANSION_SUCCESSOR_GUARDS[(key, patch["venue_id"])]
    candidates = [
        row for row in ledger
        if row.get("source_program_key") == key
        and row.get("venue_id") == patch["venue_id"]
        and all(value in (row.get(field[:-9]) or "") if field.endswith("_contains")
                else (row.get(field) or "") == value
                for field, value in expected.items())
    ]
    row = matches[0]
    if (len(candidates) != 1
            or row.get("display_contract") != CHRONOLOGY_CONTRACT
            or row.get("display_role") != "primary"
            or row.get("display_years") != "1982–2026"
            or row.get("display_start_year") != 1982
            or any(row.get(field) != (candidates[0].get(field) or "").strip()
                   for field in PUBLIC_FIELDS)):
        return None
    return row


def reconcile_accounted_presentation(key, ledger, projected, patches, note, naming_periods):
    """Carry exact compatible display decisions; never turn them into tenure evidence."""
    def blocked():
        raise ValueError(f"{key}: accounted chronology needs owner-presentation compatibility proof")

    by_id = {}
    for row in projected:
        by_id.setdefault(row["venue_id"], []).append(row)
        # Use independently accepted official naming periods, not unordered
        # aliases or game assignments. Preserve an explicitly empty annotation.
        periods = naming_periods.get(row["venue_id"], [])
        name = row["canonical_name"]
        matching = [period["valid_from"] for period in periods if period["venue_name"] == name]
        prior = [period["venue_name"] for period in periods
                 if period["venue_name"] != name and period.get("valid_to")
                 and (not matching or period["valid_to"] < min(matching))]
        row["former_names"] = list(dict.fromkeys(prior))[:2]
    if note:
        # Existing historical context prose is not new principal authority.
        # Do not silently delete an owner-approved note or add it to the new card.
        blocked()
    curated = curated_primary_home_rows(key, ledger, PUBLIC_FIELDS)
    if curated is not None:
        if not curated:
            blocked()
        for display in curated:
            matches = by_id.get(display["venue_id"], [])
            spans = display["display_years"].split("; ")
            selected = [row for row in matches if row["display_years"] in spans]
            if sorted(row["display_years"] for row in selected) != sorted(spans):
                blocked()
            if any(row["display_role"] != "primary" for row in selected):
                blocked()
            for row in selected:
                row["canonical_name"] = display["canonical_name"]
                row["former_names"] = display["former_names"]
    for patch in patches:
        matches = by_id.get(patch["venue_id"], [])
        if not matches:
            blocked()
        spans = patch.get("display_years")
        selected = matches if spans is None else [row for row in matches if row["display_years"] in spans.split("; ")]
        if spans is not None and sorted(row["display_years"] for row in selected) != sorted(spans.split("; ")):
            current = _approved_current_tenure_display(key, ledger, matches, patch)
            if current is None:
                blocked()
            # Display only: the relationship and date precision remain exact.
            current["display_years"] = spans
            selected = [current]
        if any(patch["role"] != row["display_role"] for row in selected):
            blocked()
        # Do not coalesce returning intervals. Only carry compatible approved
        # display names and annotations on the already established intervals.
        for row in selected:
            if "rename" in patch:
                row["canonical_name"] = patch["rename"]
            if "former_names" in patch:
                row["former_names"] = patch["former_names"]
            if "alternate_names" in patch:
                row["alternate_names"] = patch["alternate_names"]
    return projected


def build_payload(root: Path, published_keys: list[str], *, authenticated_accounting=None,
                  naming_periods=None) -> dict:
    # Explicit activation only. A lifecycle caller must supply the original
    # Research base and identity-resolved accounting after verifying lineage.
    # Existing published ledgers retain their original presentation semantics.
    authenticated_accounting = {} if authenticated_accounting is None else authenticated_accounting
    if set(authenticated_accounting) - set(published_keys):
        raise ValueError("accounted chronology supplied for unpublished school")
    teams = {}
    annotation_overrides = {}
    annotation_notes = {}
    fields = PUBLIC_FIELDS
    for key in sorted(set(published_keys)):
        ledger_path = root / "schools" / key / "venues.csv"
        if not ledger_path.exists():
            if key in authenticated_accounting:
                raise ValueError(f"{key}: accounted chronology ledger absent")
            continue
        with ledger_path.open(encoding="utf-8-sig", newline="") as handle:
            rows = list(csv.DictReader(handle))
        note = build_annotation_note(key, rows)
        if note:
            annotation_notes[key] = note
        patches = build_annotation_overrides(key, rows)
        if patches:
            annotation_overrides[key] = patches
        if key in authenticated_accounting:
            # Never discard or overwrite an existing exact owner display rule.
            # Reconcile it against the accepted combined chronology before
            # activating this projection for a school carrying such a rule.
            authority = authenticated_accounting[key]
            if not isinstance(authority, dict) or set(authority) != {"research_base_sha", "resolved_accounting"}:
                raise ValueError(f"{key}: invalid accounted chronology projection authority")
            projected = project_accounted_team(root, key, rows, authority["resolved_accounting"],
                                               research_base_sha=authority["research_base_sha"])
            teams[key] = reconcile_accounted_presentation(key, rows, projected, patches, note,
                                                          naming_periods or {})
            annotation_overrides.pop(key, None)
            annotation_notes.pop(key, None)
            continue
        curated = curated_primary_home_rows(key, rows, fields)
        if curated is not None:
            if curated:
                teams[key] = curated
            continue
        primaries = project_primary_rows(key, rows)
        if primaries:
            teams[key] = primaries
    payload = {"schema_version": 1, "teams": teams}
    if annotation_overrides:
        payload["annotation_overrides"] = annotation_overrides
    if annotation_notes:
        payload["annotation_notes"] = annotation_notes
    return payload



FEED_PATH = "site/data/primary-home-history.json"


def build_lifecycle_payload(root: Path, published_keys, *, pending_school=None):
    """Automatic generation from durable sealed authority; legacy stays legacy."""
    from home_chronology_accounting import read_accounting_block
    from home_chronology_publication_authority import archived_publication_accounting
    keys = sorted(set(published_keys))
    prior_path = root / FEED_PATH
    prior = json.loads(prior_path.read_text(encoding="utf-8")) if prior_path.is_file() else {}
    accounting = {}
    deferred = False
    for key in keys:
        authority = archived_publication_accounting(root, key, allow_unsealed=key == pending_school)
        if authority is not None:
            accounting[key] = authority
        else:
            old_rows = prior.get("teams", {}).get(key)
            if old_rows == [] or (isinstance(old_rows, list) and any(
                    row.get("display_contract") == CHRONOLOGY_CONTRACT for row in old_rows)):
                raise ValueError(f"{key}: previously accounted chronology lost its sealed authority")
            if key == pending_school:
                notes = root / "schools" / key / "source-notes.md"
                deferred = notes.is_file() and read_accounting_block(notes.read_text(encoding="utf-8-sig")) is not None
    payload = build_payload(root, [key for key in keys if not (deferred and key == pending_school)],
                            authenticated_accounting=accounting,
                            naming_periods=registered_naming_periods(root) if accounting else {})
    if deferred:
        # Scope-only expansion Phase 0 has no Gate 1 authority yet. Retain the
        # exact prior public entry and overlays, including their absence.
        if prior.get("schema_version") != 1 or not isinstance(prior.get("teams"), dict):
            raise ValueError("invalid inherited principal history feed")
        for section in ("teams", "annotation_overrides", "annotation_notes"):
            previous = prior.get(section, {})
            if not isinstance(previous, dict):
                raise ValueError("invalid inherited principal history section")
            if pending_school in previous:
                payload.setdefault(section, {})[pending_school] = previous[pending_school]
            if section in payload:
                payload[section] = dict(sorted(payload[section].items()))
    return payload


def verify_lifecycle_feed(root: Path, school_key, *, approved_plan=None, payload=None):
    """Independent target verification from the archive, not generated JSON."""
    from home_chronology_publication_authority import archived_publication_accounting
    authority = archived_publication_accounting(root, school_key, approved_plan=approved_plan)
    programs = root / "data/reference/programs.csv"
    if programs.is_file():
        with programs.open(encoding="utf-8-sig", newline="") as handle:
            matches = [row for row in csv.DictReader(handle) if row["program_key"] == school_key]
        if not matches and authority is None:
            return None
        if len(matches) != 1:
            raise ValueError(f"{school_key}: publication registry identity absent or ambiguous")
        if matches[0]["public_page_enabled"].strip().casefold() not in {"yes", "true", "1", "y"}:
            # A sealed KEEP_DISABLED decision does not publish a school.
            return None
    if authority is None:
        # Legacy publication is unchanged. For real published programs verify
        # the existing deterministic target entry and owner overlays as well.
        # Do not grant a legacy exemption here; Freeze applicability was
        # authenticated earlier, independently of the presentation generator.
        if not programs.is_file():
            return None
        expected = build_payload(root, [school_key])
        if payload is None:
            payload = json.loads((root / FEED_PATH).read_text(encoding="utf-8"))
        if not isinstance(payload, dict) or payload.get("schema_version") != 1:
            raise ValueError(f"{school_key}: invalid legacy principal history feed")
        for section in ("teams", "annotation_overrides", "annotation_notes"):
            actual = payload.get(section, {})
            prior = expected.get(section, {})
            if (not isinstance(actual, dict)
                    or (school_key in actual) != (school_key in prior)
                    or actual.get(school_key) != prior.get(school_key)):
                raise ValueError(f"{school_key}: public legacy principal chronology differs from deterministic projection")
        return {"status": "PASS", "mode": "LEGACY_PROJECTION",
                "principal_relationship_count": len(expected["teams"].get(school_key, []))}
    expected = build_payload(root, [school_key], authenticated_accounting={school_key: authority},
                             naming_periods=registered_naming_periods(root))
    if payload is None:
        payload = json.loads((root / FEED_PATH).read_text(encoding="utf-8"))
    result = verify_accounted_team_projection(payload, school_key, expected["teams"][school_key])
    return dict(result, mode="ACCOUNTED_PROJECTION")


def registered_naming_periods(root):
    from build_site_data import official_venue_name_periods
    path = root / "data/reference/venue-names.csv"
    return official_venue_name_periods(root)["venues"] if path.is_file() else {}


def verify_zero_delta_feed_boundary(root, school_key, approved_plan):
    """The existing metadata-only release can change only its own arena entry."""
    proof = verify_lifecycle_feed(root, school_key, approved_plan=approved_plan)
    if not proof or proof["mode"] != "ACCOUNTED_PROJECTION":
        raise ValueError("zero-delta arena feed requires authenticated publication authority")
    base = approved_plan["input_fingerprint"]["git_head"]
    if not re.fullmatch(r"[0-9a-f]{40}", base):
        raise ValueError("zero-delta arena feed requires exact sealed predecessor")
    before = json.loads(subprocess.check_output(
        ["git", "show", f"{base}:{FEED_PATH}"], cwd=root))
    after = json.loads((root / FEED_PATH).read_bytes())
    for doc in (before, after):
        for section in ("teams", "annotation_overrides", "annotation_notes"):
            if section in doc:
                doc[section].pop(school_key, None)
                if section != "teams" and not doc[section]:
                    del doc[section]
    if before != after:
        raise ValueError("zero-delta arena feed changed another school or global metadata")
