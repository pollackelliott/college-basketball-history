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


COVERAGE_BASENAME = "uncertain-inception-coverage.json"
COVERAGE_HEADING = "## Uncertain competitive varsity inception and season activity"
COVERAGE_PREFIX = COVERAGE_HEADING + "\n\n```json\n"


def validate_carried_coverage(raw: bytes, *, proof: Mapping, school: str, base: str,
                              identified_games: Sequence[tuple[str, str]]) -> dict:
    """Check Stage 1's exact payload and game population, not new historical authority.

    The caller authenticates the manifested Stage 1 proof via the checkpoint chain.
    Later Freeze validation must also bind the payload to the installed registry.
    """
    p = json.loads(raw)
    if (not isinstance(proof, dict) or proof.get("status") != "PASS"
        or proof.get("coverage_payload_sha256") != _sha(raw)
        or p.get("schema_version") != 1 or p.get("school_key") != school
        or p.get("research_base_sha") != base
        or p.get("competitive_varsity_inception_season", "missing") is not None
        or proof.get("competitive_varsity_inception_season", "missing") is not None):
        raise ValueError("CARRIED_UNCERTAIN_INCEPTION_AUTHORITY_MISMATCH")
    for key in ("organizational_origin_season", "earliest_identified_competitive_season"):
        if p[key] != proof.get(key):
            raise ValueError("CARRIED_UNCERTAIN_INCEPTION_MILESTONE_MISMATCH")
    origin = _year(p["organizational_origin_season"])
    first = _year(p["earliest_identified_competitive_season"])
    positions = p["season_positions"]
    if not isinstance(positions, list) or not positions or not origin < first:
        raise ValueError("CARRIED_UNCERTAIN_INCEPTION_RANGE_INVALID")
    years = [_year(r["season_label"]) for r in positions]
    if years != list(range(origin, max(years) + 1)):
        raise ValueError("CARRIED_UNCERTAIN_INCEPTION_POSITION_POPULATION_MISMATCH")
    counts, unknown, expected = Counter(), [], []
    for row in positions:
        season, state = row["season_label"], row["activity_disposition"]
        ids, total = row["observed_identified_game_ids"], row["competitive_game_count"]
        if not isinstance(ids, list) or any(not isinstance(i, str) or not i for i in ids):
            raise ValueError("CARRIED_UNCERTAIN_INCEPTION_IDENTITY_INVALID")
        if state == UNESTABLISHED and not ids and total is None:
            unknown.append(season)
        elif state == ACTIVE and ids and total is None:
            expected.extend((i, season) for i in ids)
        elif not (state == DORMANT and not ids and type(total) is int and total == 0):
            raise ValueError("CARRIED_UNCERTAIN_INCEPTION_ACTIVITY_INVALID")
        counts[state] += 1
    if (not expected or min(_year(s) for _, s in expected) != first
        or len({i for i, _ in expected}) != len(expected)
        or Counter(expected) != Counter(identified_games)
        or len(expected) != proof.get("identified_game_count")
        or dict(counts) != proof.get("activity_counts")
        or sorted(unknown) != proof.get("unestablished_activity_seasons")):
        raise ValueError("CARRIED_UNCERTAIN_INCEPTION_GAME_OR_ACTIVITY_POPULATION_MISMATCH")
    return dict(proof)


def coverage_block(raw: bytes) -> str:
    """Embed exact UTF-8 bytes in the existing source-notes package member."""
    text = raw.decode("utf-8")
    if not text.endswith("\n") or "\n```" in text or COVERAGE_HEADING in text:
        raise ValueError("UNCERTAIN_INCEPTION_UNSAFE_NOTES_ENCODING")
    return "\n" + COVERAGE_PREFIX + text + "```\n"


def extract_coverage_block(notes: str) -> bytes | None:
    if COVERAGE_HEADING not in notes:
        return None
    if notes.count(COVERAGE_HEADING) != 1 or notes.count(COVERAGE_PREFIX) != 1:
        raise ValueError("UNCERTAIN_INCEPTION_AMBIGUOUS_NOTES_BLOCK")
    raw, sep, _ = notes.split(COVERAGE_PREFIX, 1)[1].partition("\n```\n")
    if not sep:
        raise ValueError("UNCERTAIN_INCEPTION_UNTERMINATED_NOTES_BLOCK")
    return (raw + "\n").encode("utf-8")


AUTHORITY_PATH = "data/reference/early-history-accounting-authorities.json"


def registered_coverage_case(repo, school: str, base: str | None = None) -> dict | None:
    """Read exact school authority from the authenticated repository snapshot."""
    from pathlib import Path
    if repo is None:
        return None
    path = Path(repo) / AUTHORITY_PATH
    if not path.is_file():
        return None
    registry = json.loads(path.read_bytes())
    if (registry.get("schema_version") != 1
        or registry.get("authority_type") != "OWNER_APPROVED_EARLY_HISTORY_ACCOUNTING_CLOSEOUT"):
        raise ValueError("UNCERTAIN_INCEPTION_INVALID_REGISTRY")
    cases = [c for c in registry["cases"] if c.get("school_key") == school]
    if not any("uncertain_inception_coverage" in c for c in cases):
        return None
    if len(cases) > 1:
        raise ValueError("UNCERTAIN_INCEPTION_DUPLICATE_REGISTRY_CASE")
    if not cases or "uncertain_inception_coverage" not in cases[0]:
        return None
    case = cases[0]
    a = case["uncertain_inception_coverage"]
    if (case.get("input_schema") != "COMPOSED_COVERAGE_V2"
        or a.get("coverage_schema") != "UNCERTAIN_COMPETITIVE_INCEPTION_V1"
        or a.get("school_key") != school
        or a.get("research_base_sha") != case.get("research_base_sha")
        or not case.get("owner_disposition") or a.get("owner_disposition") != case["owner_disposition"]
        or not re.fullmatch(r"[0-9a-f]{64}", a.get("coverage_payload_sha256", ""))
        or not re.fullmatch(r"[0-9a-f]{64}", case.get("parent_checkpoint_sha256", ""))):
        raise ValueError("UNCERTAIN_INCEPTION_INVALID_REGISTRY_CASE")
    if base is not None and case.get("research_base_sha") != base:
        raise ValueError("UNCERTAIN_INCEPTION_REGISTRY_BASE_MISMATCH")
    return case


def registered_coverage_summary(case: Mapping) -> dict:
    """Derive only the exact approved coverage positions, never an inception."""
    a = case["uncertain_inception_coverage"]
    origin, first, end = (_year(a[k]) for k in ("organizational_origin_season",
                       "earliest_identified_competitive_season", "supplemental_cutoff"))
    unknown, dormant = a["unestablished_activity_seasons"], a["established_dormant_seasons"]
    positions = {f"{y:04d}-{y+1:04d}" for y in range(origin, end + 1)}
    if (not origin < first <= end or not unknown
        or len(set(unknown)) != len(unknown) or len(set(dormant)) != len(dormant)
        or set(unknown) & set(dormant) or not set(unknown + dormant) <= positions
        or a["earliest_identified_competitive_season"] in unknown + dormant
        or type(case.get("identified_rows")) is not int or case["identified_rows"] <= 0):
        raise ValueError("UNCERTAIN_INCEPTION_INVALID_REGISTERED_POPULATION")
    counts = {ACTIVE: len(positions)-len(unknown)-len(dormant), UNESTABLISHED:len(unknown)}
    if dormant:
        counts[DORMANT] = len(dormant)
    return {"status":"PASS", "coverage_payload_sha256":a["coverage_payload_sha256"],
            "organizational_origin_season":a["organizational_origin_season"],
            "competitive_varsity_inception_season":None,
            "earliest_identified_competitive_season":a["earliest_identified_competitive_season"],
            "identified_game_count":case["identified_rows"], "activity_counts":counts,
            "unestablished_activity_seasons":sorted(unknown)}


def validate_registered_coverage(raw: bytes, *, case: Mapping, school: str, base: str,
                                 identified_games: Sequence[tuple[str,str]]) -> dict:
    """Rebind the carried payload to installed authority at Freeze and publication."""
    a = case["uncertain_inception_coverage"]
    proof = registered_coverage_summary(case)
    result = validate_carried_coverage(raw, proof=proof, school=school, base=base,
                                      identified_games=identified_games)
    p = json.loads(raw)
    if (case.get("school_key") != school or case.get("research_base_sha") != base
        or p["season_positions"][-1]["season_label"] != a["supplemental_cutoff"]
        or sorted(r["season_label"] for r in p["season_positions"] if r["activity_disposition"] == DORMANT)
            != sorted(a["established_dormant_seasons"])):
        raise ValueError("UNCERTAIN_INCEPTION_REGISTERED_RANGE_MISMATCH")
    for key in ("original_checkpoint_sha256", "original_ledger_sha256", "original_census_sha256",
                "original_queue_sha256", "owner_approval_sha256", "owner_disposition"):
        if p.get(key) != a.get(key):
            raise ValueError("UNCERTAIN_INCEPTION_REGISTERED_BINDING_MISMATCH:" + key)
    return {**result, "supplemental_cutoff":a["supplemental_cutoff"],
            "established_dormant_seasons":sorted(a["established_dormant_seasons"]),
            "registry_case_sha256":_sha(json.dumps(case,sort_keys=True,separators=(",", ":"),ensure_ascii=False).encode())}


def validate_composed_notes(notes: str, *, case: Mapping, coverage: bytes) -> None:
    """Preserve the independently accepted companion dispositions in package notes."""
    def read(heading):
        if notes.count(heading) != 1:
            raise ValueError("UNCERTAIN_INCEPTION_COMPANION_AUTHORITY_MISSING_OR_DUPLICATE")
        section = notes.split(heading,1)[1].split("\n## ",1)[0]
        fence = "```json\n"
        if section.count(fence) != 1:
            raise ValueError("UNCERTAIN_INCEPTION_COMPANION_JSON_MISSING_OR_DUPLICATE")
        raw, sep, _ = section.split(fence,1)[1].partition("\n```")
        if not sep:
            raise ValueError("UNCERTAIN_INCEPTION_COMPANION_JSON_UNTERMINATED")
        return json.loads(raw)
    early = read("## Early-history uncertainty")
    accounting = read("## Research-exhausted institutional aggregate coverage gap")
    proof = registered_coverage_summary(case)
    if (early.get("uncertain_inception_coverage") != proof
        or early.get("school_key") != case["school_key"]
        or early.get("research_base_sha") != case["research_base_sha"]
        or not re.fullmatch(r"[0-9a-f]{64}", early.get("parent_checkpoint_sha256", ""))
        or early.get("eligibility_exclusions") != case["eligibility_exclusions"]
        or accounting.get("eligibility_exclusions") != case["eligibility_exclusions"]
        or accounting.get("coverage") != []
        or early.get("class_b") != []
        or not re.fullmatch(r"[0-9a-f]{64}", early.get("composed_component_audit_sha256", ""))
        or accounting.get("composed_component_audit_sha256") != early["composed_component_audit_sha256"]):
        raise ValueError("UNCERTAIN_INCEPTION_COMPANION_AUTHORITY_MISMATCH")
    approved = case["accounting_contradiction_seasons"]
    carried = accounting.get("accounting_contradictions", [])
    if (len(carried) != len(approved)
        or any(any(actual.get(k) != v for k,v in expected.items())
               or actual.get("owner_disposition") != case["owner_disposition"]
               or actual.get("parent_checkpoint_sha256") != case["parent_checkpoint_sha256"]
               for actual, expected in zip(carried,approved))):
        raise ValueError("UNCERTAIN_INCEPTION_ACCOUNTING_ASSERTION_DRIFT")
    approved_active = {x["season"]:x for x in case["active_unquantified_seasons"]}
    class_a = early.get("class_a", [])
    observed = {x["season_label"]:x["observed_identified_game_ids"] for x in json.loads(coverage)["season_positions"]}
    if (len(class_a) != len(approved_active) or {x["season"] for x in class_a} != set(approved_active)
        or any(x.get("program_inception_season", "missing") is not None
               or x.get("competitive_game_count_established") is not False
               or x.get("zero_competitive_games_established") is not False
               or x.get("varsity_eligibility_established") is not True
               or x.get("varsity_evidence") != approved_active[x["season"]]["varsity_evidence"]
               or x.get("observed_identified_game_ids") != observed[x["season"]] for x in class_a)):
        raise ValueError("UNCERTAIN_INCEPTION_ACTIVE_UNQUANTIFIED_COVERAGE_DRIFT")


def verify_published_coverage(repo, school: str, *, required: bool = False) -> dict | None:
    """Independently rebind carried notes and all supplemental source identities."""
    from pathlib import Path
    package = Path(repo) / "schools" / school
    notes = (package / "source-notes.md").read_text(encoding="utf-8")
    raw = extract_coverage_block(notes)
    case = registered_coverage_case(repo, school)
    if raw is None and not required:
        return None
    if raw is None or case is None:
        raise ValueError("UNCERTAIN_INCEPTION_PUBLICATION_AUTHORITY_MISSING")
    a = case["uncertain_inception_coverage"]
    with (package / "source-games.csv").open(encoding="utf-8-sig", newline="") as f:
        pairs = [(r["source_game_id"], r["season_label"]) for r in csv.DictReader(f)
                 if r["season_label"] <= a["supplemental_cutoff"]]
    proof = validate_registered_coverage(raw, case=case, school=school,
        base=case["research_base_sha"], identified_games=pairs)
    validate_composed_notes(notes, case=case, coverage=raw)
    p = json.loads(raw)
    return {**proof, "season_positions": [
        {"season_label": r["season_label"], "activity_disposition": r["activity_disposition"],
         "competitive_game_count": r["competitive_game_count"],
         "identified_game_count": len(r["observed_identified_game_ids"])}
        for r in p["season_positions"]]}
