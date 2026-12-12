"""Exact, evidence-bound coverage positions, not a claim of varsity inception.

A caller must authenticate the owner authority and supply the independent ledger
and season population. This validator neither authorizes a closeout nor projects
publication metadata. In particular, zero observed rows is not a zero-game fact.
"""
from __future__ import annotations

import csv
import hashlib
import io
import json
import re
import zipfile
from collections import Counter, defaultdict
from typing import Mapping, Sequence

UNESTABLISHED = "UNESTABLISHED_VARSITY_ACTIVITY"
ACTIVE = "ACTIVE"
DORMANT = "DORMANT_OR_NO_TEAM"


def _sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def _year(season: str) -> int:
    if not isinstance(season, str) or not re.fullmatch(r"\d{4}-\d{4}", season):
        raise ValueError("INVALID_COVERAGE_SEASON")
    y, end = map(int, season.split("-"))
    if end != y + 1:
        raise ValueError("INVALID_COVERAGE_SEASON")
    return y


def validate_coverage(raw: bytes, *, authority: Mapping, school: str, base: str,
                      ledger: Sequence[Mapping], census: Sequence[Mapping],
                      original_checkpoint: bytes) -> dict:
    """Validate a complete proposed position set against exact bound evidence.

    The registry must bind the full payload SHA and original input hashes. No
    permission to accept arbitrary unestablished activity is derived from this
    module or from a season's absence in a game ledger.
    """
    p = json.loads(raw)
    if (authority.get("coverage_schema") != "UNCERTAIN_COMPETITIVE_INCEPTION_V1"
        or authority.get("school_key") != school or authority.get("research_base_sha") != base
        or authority.get("coverage_payload_sha256") != _sha(raw)
        or p.get("schema_version") != 1 or p.get("school_key") != school
        or p.get("research_base_sha") != base
        or p.get("competitive_varsity_inception_season", "missing") is not None):
        raise ValueError("UNCERTAIN_INCEPTION_AUTHORITY_MISMATCH")
    for key in ("original_checkpoint_sha256", "original_ledger_sha256", "original_census_sha256",
                "original_queue_sha256", "owner_approval_sha256", "owner_disposition",
                "organizational_origin_season", "earliest_identified_competitive_season"):
        if not p.get(key) or p[key] != authority.get(key):
            raise ValueError("UNCERTAIN_INCEPTION_BINDING_MISMATCH:" + key)
    if _sha(original_checkpoint) != p["original_checkpoint_sha256"]:
        raise ValueError("UNCERTAIN_INCEPTION_ORIGINAL_CHECKPOINT_MISMATCH")
    with zipfile.ZipFile(io.BytesIO(original_checkpoint)) as z:
        names = z.namelist()
        if len(names) != len(set(names)) or z.testzip() is not None:
            raise ValueError("UNCERTAIN_INCEPTION_ORIGINAL_ARCHIVE_INVALID")
        source_members = {n: z.read(n) for n in names}
    manifest_name = authority["original_manifest_member"]
    manifest_raw = source_members[manifest_name]
    manifest = json.loads(manifest_raw)
    if (_sha(manifest_raw) != authority["original_manifest_sha256"]
        or manifest.get("research_base_sha") != base
        or set(manifest["members"]) != set(source_members) - {manifest_name}
        or any(_sha(source_members[n]) != h for n, h in manifest["members"].items())):
        raise ValueError("UNCERTAIN_INCEPTION_ORIGINAL_MANIFEST_INVALID")
    fields = ("original_ledger_sha256", "original_census_sha256",
              "original_queue_sha256", "owner_approval_sha256")
    member_names = authority["original_source_members"]
    if set(member_names) != set(fields):
        raise ValueError("UNCERTAIN_INCEPTION_SOURCE_BINDINGS_INVALID")
    for field in fields:
        name = member_names[field]
        if name not in source_members or _sha(source_members[name]) != p[field]:
            raise ValueError("UNCERTAIN_INCEPTION_SOURCE_MISMATCH:" + field)
    def rows(field):
        return list(csv.DictReader(io.StringIO(source_members[member_names[field]].decode("utf-8-sig"))))
    original_ledger = rows("original_ledger_sha256")
    original_census = rows("original_census_sha256")
    original_queue = rows("original_queue_sha256")
    # Permit an additive normalized projection only; every original field,
    # row identity and order must survive byte-authenticated source recovery.
    for original, projected in ((original_ledger, ledger), (original_census, census)):
        if len(original) != len(projected) or any(
            any(new.get(k) != v for k, v in old.items()) for old, new in zip(original, projected)
        ):
            raise ValueError("UNCERTAIN_INCEPTION_HISTORICAL_PROJECTION_DRIFT")
    original_by_season = {r["season_label"]: r for r in original_census}
    queue_by_season = {r["season_label"]: r for r in original_queue}
    if len(queue_by_season) != len(original_queue):
        raise ValueError("UNCERTAIN_INCEPTION_SOURCE_QUEUE_DUPLICATE")
    origin = p["organization_evidence"]
    source = source_members.get(origin.get("source_member"), b"")
    if (not source or _sha(source) != origin.get("member_sha256")
        or not origin.get("literal_excerpt") or origin["literal_excerpt"].encode() not in source
        or not origin.get("source_citation")):
        raise ValueError("UNCERTAIN_INCEPTION_ORGANIZATION_EVIDENCE_MISMATCH")
    lo = _year(p["organizational_origin_season"])
    first = _year(p["earliest_identified_competitive_season"])
    end = _year(authority["supplemental_cutoff"])
    if not lo < first <= end:
        raise ValueError("UNCERTAIN_INCEPTION_RANGE_INVALID")
    expected = {f"{y:04d}-{y+1:04d}" for y in range(lo, end + 1)}
    positions = p["season_positions"]
    if not isinstance(positions, list) or len(positions) != len(expected):
        raise ValueError("UNCERTAIN_INCEPTION_POSITION_COUNT_MISMATCH")
    by_season = {r["season_label"]: r for r in census}
    if len(by_season) != len(census) or set(by_season) != expected:
        raise ValueError("UNCERTAIN_INCEPTION_CENSUS_POPULATION_MISMATCH")
    ids = defaultdict(list)
    seen_ids = set()
    for row in ledger:
        gid, season = row["research_game_id"], row["season_label"]
        if not gid or gid in seen_ids or season not in expected:
            raise ValueError("UNCERTAIN_INCEPTION_LEDGER_POPULATION_MISMATCH")
        seen_ids.add(gid)
        ids[season].append(gid)
    if not seen_ids or min(_year(s) for s in ids) != first:
        raise ValueError("UNCERTAIN_INCEPTION_FIRST_IDENTIFIED_SEASON_MISMATCH")
    seen_seasons, unknown, dormant = set(), [], []
    counts = Counter()
    for entry in positions:
        season = entry["season_label"]
        if season not in expected or season in seen_seasons:
            raise ValueError("UNCERTAIN_INCEPTION_DUPLICATE_OR_EXTRA_POSITION")
        seen_seasons.add(season)
        c = by_season[season]
        if (entry.get("source_census_row") != original_by_season[season]
            or entry.get("early_source_queue_row") != queue_by_season.get(season)):
            raise ValueError("UNCERTAIN_INCEPTION_CENSUS_ROW_DRIFT")
        observed = ids.get(season, [])
        if (entry.get("observed_identified_game_ids") != observed
            or int(c["candidate_games"]) != len(observed)):
            raise ValueError("UNCERTAIN_INCEPTION_OBSERVED_IDS_MISMATCH")
        state = entry["activity_disposition"]
        total = entry.get("competitive_game_count", "missing")
        if state == UNESTABLISHED:
            if (observed or total is not None or c["active_status"] != "UNRESOLVED"
                or c["reported_games"] or c["reported_record"]):
                raise ValueError("UNESTABLISHED_ACTIVITY_CANNOT_ASSERT_COMPETITION_OR_ZERO")
            if not entry.get("early_source_queue_row"):
                raise ValueError("UNESTABLISHED_ACTIVITY_EVIDENCE_MISSING")
            unknown.append(season)
        elif state == DORMANT:
            if observed or type(total) is not int or total != 0 or c["active_status"] != DORMANT:
                raise ValueError("DORMANT_ACTIVITY_NOT_ESTABLISHED")
            dormant.append(season)
        elif state == ACTIVE:
            if not observed or c["active_status"] != ACTIVE or total is not None:
                raise ValueError("ACTIVE_ACTIVITY_NOT_ESTABLISHED")
        else:
            raise ValueError("INVALID_VARSITY_ACTIVITY_DISPOSITION")
        counts[state] += 1
    if (seen_seasons != expected or sorted(unknown) != authority.get("unestablished_activity_seasons")
        or sorted(dormant) != authority.get("established_dormant_seasons")):
        raise ValueError("UNCERTAIN_INCEPTION_EXACT_ACTIVITY_POPULATION_MISMATCH")
    return {"status": "PASS", "coverage_payload_sha256": _sha(raw),
            "organizational_origin_season": p["organizational_origin_season"],
            "competitive_varsity_inception_season": None,
            "earliest_identified_competitive_season": p["earliest_identified_competitive_season"],
            "activity_counts": dict(counts), "identified_game_count": len(seen_ids),
            "unestablished_activity_seasons": sorted(unknown)}
