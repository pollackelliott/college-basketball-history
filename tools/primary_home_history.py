#!/usr/bin/env python3
"""Deterministic public primary-home history from accepted school venue ledgers.

Only documented principal home relationships are represented. Exactly three
owner-designated schools may display additional simultaneous home facilities.
This is *presentation* metadata; no site/H-A-N historical claim is inferred.
"""
from __future__ import annotations

import csv
from pathlib import Path
from home_arena_annotation_overrides import build_annotation_overrides, build_annotation_note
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
)


# Exact, owner-directed website presentation chronologies (December 2026).
# These are display selections only. The original school venue ledgers retain
# their full evidence, aliases, game-specific HOME sites, and chronology limits.
# Each tuple is (existing physical VEN ID, public display name, year-range text,
# former-name annotation). A semicolon denotes separated tenures of ONE building.
# UCF is corroborated by the 2007 UCF athletics permanent-home retrospective;
# Miami's earlier home sites are not represented as a continuous primary arena.
PRIMARY_HOME_DISPLAY_OVERRIDES = {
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
    return [dict(row, display_contract=CHRONOLOGY_CONTRACT) for row in report["projection"]]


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


def build_payload(root: Path, published_keys: list[str], *, authenticated_accounting=None) -> dict:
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
            if key in PRIMARY_HOME_DISPLAY_OVERRIDES or patches or note:
                raise ValueError(f"{key}: accounted chronology needs owner-presentation compatibility proof")
            authority = authenticated_accounting[key]
            if not isinstance(authority, dict) or set(authority) != {"research_base_sha", "resolved_accounting"}:
                raise ValueError(f"{key}: invalid accounted chronology projection authority")
            teams[key] = project_accounted_team(root, key, rows, authority["resolved_accounting"],
                                               research_base_sha=authority["research_base_sha"])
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

