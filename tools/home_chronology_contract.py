"""Shared physical-venue and institutional relationship identity primitives.

Legacy presentation recognition is intentionally unchanged.  New relationship
records can be identified without creating a second physical venue identity.
No function here establishes historical evidence or infers game site type.
"""
from __future__ import annotations

import hashlib
import json
import re
from collections.abc import Mapping, Iterable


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


def _field(row: Mapping[str, str], name: str) -> str:
    return (row.get(name) or "").strip()


def _bound_token(value: str) -> str:
    """Normalize equivalent season spellings, not uncertain historical dates."""
    match = re.fullmatch(r"(\d{4})-(\d{2}|\d{4})", value)
    if match:
        start = int(match[1])
        end = int(match[2])
        if len(match[2]) == 2 and end == (start + 1) % 100:
            return f"{start:04d}-{start + 1:04d}"
    return value.casefold()


def relationship_identity(row: Mapping[str, str]) -> tuple[str, ...]:
    """Local institutional relationship identity, distinct from physical ID.

    The physical key is usable before global registration.  Dates and precision
    distinguish returning tenures; descriptive notes and derived assignment
    counts do not create distinct relationships.  This is an identity token,
    not proof that the represented interval is historically valid.
    """
    school = _field(row, "source_program_key")
    key = _field(row, "venue_key")
    role = _field(row, "relationship_type").upper()
    if not school or not key or not role:
        raise ValueError("relationship identity requires school, venue key and type")
    return (school, key, role,
            _bound_token(_field(row, "relationship_start")),
            _bound_token(_field(row, "relationship_end")),
            _field(row, "relationship_date_precision").upper())


def relationship_row_sha256(row: Mapping[str, str]) -> str:
    """Exact predecessor hash, using the existing expansion canonical encoding."""
    encoded = (json.dumps(dict(row), ensure_ascii=False, sort_keys=True,
                          separators=(",", ":")) + "\n").encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def bind_inherited_relationship(rows: Iterable[Mapping[str, str]], *,
                                school_key: str, venue_key: str,
                                predecessor_sha256: str) -> Mapping[str, str]:
    """Select exactly one inherited row by physical key and exact row hash.

    A physical key by itself is insufficient when a facility has several
    tenures.  An identical duplicate is ambiguous even with a valid hash.
    """
    if not re.fullmatch(r"[0-9a-f]{64}", predecessor_sha256):
        raise ValueError("exact inherited relationship SHA-256 required")
    matches = [row for row in rows
               if _field(row, "source_program_key") == school_key
               and _field(row, "venue_key") == venue_key
               and relationship_row_sha256(row) == predecessor_sha256]
    if len(matches) != 1:
        raise ValueError("inherited relationship predecessor absent or ambiguous")
    return matches[0]


def require_distinct_relationships(rows: Iterable[Mapping[str, str]]) -> None:
    """Reject duplicate relationship identities independently of row content."""
    seen: set[tuple[str, ...]] = set()
    for row in rows:
        identity = relationship_identity(row)
        if identity in seen:
            raise ValueError(f"duplicate institutional venue relationship: {identity!r}")
        seen.add(identity)
