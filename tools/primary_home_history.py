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



# These supported relationship labels identify a principal facility, including
# documented game-specific exceptions after an otherwise fixed primary era.
PRIMARY_RELATIONSHIP_TYPES = frozenset({
    "PRIMARY_HOME",
    "PRIMARY_HOME_THEN_SPECIAL_HOME",
    "PRIMARY_HOME_WITH_DOCUMENTED_ALTERNATES_AND_POSTSEASON",
    "PRIMARY_ON_CAMPUS_HOME_AND_POSTSEASON_NIT",
})


# Exactly 13 owner-reviewed, source-dated PRINCIPAL relationship rows. An
# unrelated use of the same venue remains a per-game assignment, not a tenure.
# Match physical ID, exact typed relationship, and exact accepted date bounds.
EXACT_DATED_PRINCIPAL_ADDITIONS = {
    "chicago-state": {
        "VEN-000936": ("PRIMARY_HOME_WITH_EXACT_DATE_EXCEPTIONS", "1972", "2007"),
    },
    "duquesne": {
        "VEN-000241": ("PRIMARY_HOME_WITH_PER_GAME_ACCEPTED_EXCEPTIONS", "1964-1965", "1987-1988"),
        "VEN-000437": ("PRIMARY_HOME_WITH_PER_GAME_ACCEPTED_EXCEPTIONS", "1956-1957", "1963-1964"),
        "VEN-001061": ("PRIMARY_HOME_WITH_PER_GAME_ACCEPTED_EXCEPTIONS", "1948-1949", "1955-1956"),
    },
    "grand-canyon": {
        "VEN-001152": ("PRIMARY_HOME_WITH_EXCEPTION", "1994-12-22", "2011-02-21"),
    },
    "hawai-i": {
        "VEN-000149": ("PRIMARY_HOME_WITH_EXCEPTIONS", "1967-68", "1993-94"),
        "VEN-001124": ("PRIMARY_HOME_WITH_EXCEPTIONS", "1958-01-31", "1966-67"),
    },
    "la-salle": {
        "VEN-000159": ("PRIMARY_HOME_WITH_PER_GAME_EXCEPTIONS", "1955-56", "1988-89"),
        "VEN-000209": ("PRIMARY_HOME_WITH_PER_GAME_EXCEPTIONS", "1996-97", "1997-98"),
    },
    "long-island-university": {
        "VEN-000953": ("PRIMARY_HOME_WITH_MARKED_NEUTRAL_EXCEPTIONS", "1931-32", "1950-51"),
    },
    "nc-state": {
        "VEN-000174": ("PRIMARY_HOME_WITH_LATER_EXCEPTIONS", "1949-12-02", "1999-03-15"),
    },
    "providence": {
        "VEN-000838": ("PRIMARY_HOME_WITH_DATED_EXCEPTIONS", "1955-1956", "1971-1972"),
    },
    "richmond": {
        "VEN-000175": ("PRIMARY_HOME_WITH_EXACT_HOME_EXCEPTION", "1971-12-02", "1972-02-19"),
    },
}


# Owner-approved PRESENTATION exception: only these three schools can show
# simultaneous campus/major second-home arenas. These are exact venue identities;
# do not interpret the broader per-game HOME class as permission for more venues.
CONCURRENT_HOME_EXCEPTIONS = {
    "st-john-s": {
        "VEN-000123": "PER_GAME_ACCEPTED_HOME_ASSIGNMENT",  # historic MSG physical building
        "VEN-000124": "PER_GAME_ACCEPTED_HOME_ASSIGNMENT",  # current MSG building
    },
    "villanova": {"VEN-000237": "SECONDARY_HOME"},
    "uconn": {"VEN-000257": "SECOND_HOME_AND_POSTSEASON"},
}
ST_JOHNS_PRINCIPAL_IDS = frozenset({
    "VEN-000839",  # original campus gym
    "VEN-000840",  # DeGray
    "VEN-000456",  # Carnesecca / Alumni Hall
})


def presentation_role(program_key: str, row: dict[str, str]) -> str | None:
    venue_id = (row.get("venue_id") or "").strip()
    relationship = (row.get("relationship_type") or "").strip().upper()
    if relationship in PRIMARY_RELATIONSHIP_TYPES:
        return "primary"
    exact = EXACT_DATED_PRINCIPAL_ADDITIONS.get(program_key, {}).get(venue_id)
    if exact and relationship == exact[0]:
        actual_dates = (
            (row.get("relationship_start") or "").strip(),
            (row.get("relationship_end") or "").strip(),
        )
        if actual_dates != exact[1:]:
            raise ValueError(
                f"{program_key}: dated principal relationship changed for {venue_id}"
            )
        return "primary"
    if (
        program_key == "st-john-s"
        and venue_id in ST_JOHNS_PRINCIPAL_IDS
        and relationship == "PRIMARY_HOME_WITH_DOCUMENTED_EXCEPTIONS"
    ):
        return "primary"
    exact_concurrent = CONCURRENT_HOME_EXCEPTIONS.get(program_key, {})
    if venue_id in exact_concurrent and relationship == exact_concurrent[venue_id]:
        return "concurrent"
    return None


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


def build_payload(root: Path, published_keys: list[str]) -> dict:
    teams = {}
    annotation_overrides = {}
    annotation_notes = {}
    fields = (
        "venue_id",
        "canonical_name",
        "aliases",
        "relationship_start",
        "relationship_end",
        "relationship_date_precision",
        "first_assigned_game",
        "last_assigned_game",
    )
    for key in sorted(set(published_keys)):
        ledger_path = root / "schools" / key / "venues.csv"
        if not ledger_path.exists():
            continue
        with ledger_path.open(encoding="utf-8-sig", newline="") as handle:
            rows = list(csv.DictReader(handle))
        note = build_annotation_note(key, rows)
        if note:
            annotation_notes[key] = note
        patches = build_annotation_overrides(key, rows)
        if patches:
            annotation_overrides[key] = patches
        curated = curated_primary_home_rows(key, rows, fields)
        if curated is not None:
            if curated:
                teams[key] = curated
            continue
        primaries = []
        for row in rows:
            role = presentation_role(key, row)
            if role is None:
                continue
            if (row.get("source_program_key") or "").strip() != key:
                raise ValueError(f"{key}: accepted home-venue row belongs to another school")
            if not (row.get("venue_id") or "").strip():
                raise ValueError(f"{key}: accepted home-venue record has no physical identity")
            primaries.append({
                **{field: (row.get(field) or "").strip() for field in fields},
                "display_role": role,
            })
        if primaries:
            teams[key] = primaries
    payload = {"schema_version": 1, "teams": teams}
    if annotation_overrides:
        payload["annotation_overrides"] = annotation_overrides
    if annotation_notes:
        payload["annotation_notes"] = annotation_notes
    return payload

