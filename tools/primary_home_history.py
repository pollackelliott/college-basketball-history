#!/usr/bin/env python3
"""Deterministic public primary-home history from accepted school venue ledgers.

Only documented principal home relationships are represented. Exactly three
owner-designated schools may display additional simultaneous home facilities.
This is *presentation* metadata; no site/H-A-N historical claim is inferred.
"""
from __future__ import annotations

import csv
from pathlib import Path



# These supported relationship labels identify a principal facility, including
# documented game-specific exceptions after an otherwise fixed primary era.
PRIMARY_RELATIONSHIP_TYPES = frozenset({
    "PRIMARY_HOME",
    "PRIMARY_HOME_THEN_SPECIAL_HOME",
    "PRIMARY_HOME_WITH_DOCUMENTED_ALTERNATES_AND_POSTSEASON",
    "PRIMARY_ON_CAMPUS_HOME_AND_POSTSEASON_NIT",
})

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


def build_payload(root: Path, published_keys: list[str]) -> dict:
    teams = {}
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
    return {"schema_version": 1, "teams": teams}

