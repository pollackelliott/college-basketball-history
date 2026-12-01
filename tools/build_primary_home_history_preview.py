#!/usr/bin/env python3
"""Build a presentation-only index of explicitly documented primary home venues.

Source authority is each published school's existing schools/<key>/venues.csv.
Do not infer primary tenure from game totals, geography, or unnamed alternates.
The standalone index is generated only for the unmerged website Preview.
"""
from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "site" / "data" / "primary-home-history.json"


def build_payload(root: Path = ROOT) -> dict:
    teams = {}
    published = sorted((root / "site" / "data" / "teams").glob("*.json"))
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
    for team_path in published:
        key = team_path.stem
        ledger_path = root / "schools" / key / "venues.csv"
        if not ledger_path.exists():
            continue
        with ledger_path.open(encoding="utf-8-sig", newline="") as handle:
            rows = list(csv.DictReader(handle))
        primaries = []
        for row in rows:
            if (row.get("relationship_type") or "").strip().lower() != "primary_home":
                continue
            if (row.get("source_program_key") or "").strip() != key:
                raise ValueError(f"{key}: primary-home row belongs to another school")
            if not (row.get("venue_id") or "").strip():
                raise ValueError(f"{key}: primary-home record has no physical venue identity")
            primaries.append({field: (row.get(field) or "").strip() for field in fields})
        if primaries:
            teams[key] = primaries
    return {"schema_version": 1, "teams": teams}


def main() -> int:
    payload = build_payload()
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(
        f"Primary-home Preview index: {len(payload['teams'])} teams, "
        f"{sum(len(rows) for rows in payload['teams'].values())} historical venue records"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
