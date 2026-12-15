#!/usr/bin/env python3
"""Audit and close out owner-authorized multi-season early-history accounting debt.

This path is for an exact owner-authorized checkpoint containing both:
- source-explicit aggregate-only seasons whose individual games remain unidentified; and
- detailed seasons whose source-internal season/cumulative accounting cannot be safely
  reconciled to the preserved row-level ledger.

The tool never invents games, removes identified games, or allocates aggregate results.

Commands:
  audit PARENT --expected-parent-sha256 SHA [--output REPORT.json]
  closeout PARENT AUDIT.json --expected-parent-sha256 SHA --expected-audit-sha256 SHA --output SUCCESSOR.zip
  verify-closeout PARENT SUCCESSOR.zip AUDIT.json --expected-parent-sha256 SHA --expected-closeout-sha256 SHA --expected-audit-sha256 SHA
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import sys
import zipfile
from pathlib import Path
from typing import Any

REGISTRY = Path(__file__).resolve().parents[1] / "data/reference/early-history-accounting-authorities.json"
ELIGIBLE = "ELIGIBLE_FOR_EARLY_HISTORY_ACCOUNTING_CLOSEOUT"
VERIFIED = "VERIFIED_EARLY_HISTORY_ACCOUNTING_CLOSEOUT"
AGGREGATE_TERMINAL = "EARLY_HISTORY_AGGREGATE_RECONCILED_GAP"
ACCOUNTING_TERMINAL = "EARLY_HISTORY_SOURCE_ACCOUNTING_CONTRADICTION"
CLOSEOUT_MEMBER = "early-history-accounting-closeout.json"
AUTHORING_MEMBER = "stage4-authoring/season-coverage.json"


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def json_bytes(value: Any) -> bytes:
    return (json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8")


def csv_rows(data: bytes) -> list[dict[str, str]]:
    return list(csv.DictReader(io.StringIO(data.decode("utf-8-sig"), newline="")))


def read_zip(path: Path, expected: str) -> tuple[dict[str, bytes], str]:
    raw = path.read_bytes()
    actual = digest(raw)
    if not expected or actual != expected:
        raise ValueError("CHECKPOINT_HASH_MISMATCH_OR_UNPINNED")
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        if archive.testzip():
            raise ValueError("INVALID_ARCHIVE_CRC")
        names = archive.namelist()
        if not names or len(names) != len(set(names)):
            raise ValueError("INVALID_ARCHIVE_NAMES")
        files = [name for name in names if not name.endswith("/")]
        if "manifest.json" in files:
            prefix = ""
        else:
            prefixes = {name.split("/", 1)[0] for name in files if "/" in name}
            if len(prefixes) != 1:
                raise ValueError("INVALID_ARCHIVE_LAYOUT")
            candidate = next(iter(prefixes)) + "/"
            if candidate + "manifest.json" not in files or not all(name.startswith(candidate) for name in files):
                raise ValueError("INVALID_ARCHIVE_LAYOUT")
            prefix = candidate
        members: dict[str, bytes] = {}
        for name in files:
            inner = name[len(prefix):]
            if not inner or inner.startswith("/") or ".." in Path(inner).parts:
                raise ValueError("UNSAFE_ARCHIVE_PATH")
            members[inner] = archive.read(name)
    return members, actual


def manifest_defects(members: dict[str, bytes]) -> list[str]:
    try:
        manifest = json.loads(members["manifest.json"])
        listed = manifest["files"]
    except (KeyError, TypeError, ValueError, json.JSONDecodeError):
        return ["INVALID_MANIFEST"]
    if not isinstance(listed, list):
        return ["INVALID_MANIFEST_FILES"]
    expected: dict[str, dict[str, Any]] = {}
    defects: list[str] = []
    for item in listed:
        if not isinstance(item, dict) or not item.get("path") or item["path"] in expected:
            defects.append("INVALID_OR_DUPLICATE_MANIFEST_ENTRY")
            continue
        expected[item["path"]] = item
    if set(expected) != set(members) - {"manifest.json"}:
        defects.append("MANIFEST_MEMBER_SET_MISMATCH")
    for name, meta in expected.items():
        data = members.get(name)
        if data is None:
            continue
        if meta.get("sha256") != digest(data) or meta.get("size") != len(data):
            defects.append("MANIFEST_HASH_OR_SIZE_MISMATCH:" + name)
    return defects


def lookup_authority(school: str, registry: Path) -> dict[str, Any] | None:
    data = json.loads(registry.read_text(encoding="utf-8"))
    if data.get("schema_version") != 1 or data.get("authority_type") != "OWNER_APPROVED_EARLY_HISTORY_ACCOUNTING_CLOSEOUT":
        raise ValueError("INVALID_OWNER_AUTHORITY_REGISTRY")
    cases = [case for case in data.get("cases", []) if case.get("school_key") == school]
    if len(cases) > 1:
        raise ValueError("DUPLICATE_OWNER_AUTHORITY")
    return cases[0] if cases else None


def record(row: dict[str, str], *, official: bool) -> dict[str, int]:
    prefix = "official_" if official else "identified_"
    return {
        "wins": int(row[prefix + "w"]),
        "losses": int(row[prefix + "l"]),
        "games": int(row["official_games"] if official else row["identified_rows"]),
    }


def authority_records(items: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    out: dict[str, dict[str, Any]] = {}
    for item in items:
        season = str(item.get("season", ""))
        if not season or season in out:
            raise ValueError("DUPLICATE_OR_BLANK_AUTHORITY_SEASON")
        out[season] = item
    return out



# The legacy mixed-accounting input is retained byte-for-byte in its original
# audit path. This explicitly selected representation supports the existing
# policy's partially identified institutional aggregate coverage as well.
PARTIAL_SCHEMA = "PARTIAL_COVERAGE_V1"
PARTIAL_AGGREGATE = "EARLY_SOURCE_EXPLICIT_AGGREGATE_COVERAGE_GAME_IDENTITIES_INCOMPLETE"
PARTIAL_ACCOUNTING = "EARLY_DETAILED_VS_INSTITUTIONAL_ACCOUNTING_CONTRADICTION"
PARTIAL_EVIDENCE = "early-history-accounting-evidence.json"
PARTIAL_OFFICIAL = "official-season-census.csv"
PARTIAL_KEYS = ("wins", "losses", "games")


# Explicit v2 composition reuses the existing accounting authority registry.
# Standalone legacy and PARTIAL_COVERAGE_V1 paths remain unchanged.
COMPOSED_SCHEMA = "COMPOSED_COVERAGE_V2"
COMPOSED_EVIDENCE = "early-history-composed-components.json"
ACCOUNTING_BLOCKER = "EARLY_DETAILED_VS_INSTITUTIONAL_ACCOUNTING_CONTRADICTION"
EXCLUSION_BLOCKER = "UNRESOLVED_COMPETITIVE_ELIGIBILITY_EXCLUSION"
ACTIVE_BLOCKER = "ACTIVE_VARSITY_SEASON_COVERAGE_UNQUANTIFIED"
ACCOUNTING_SCHEMA = "COMPOSED_ACCOUNTING_V1"


def _exact_record(record):
    if (not isinstance(record, dict)
        or set(record) not in ({"wins", "losses", "games"}, {"wins", "losses", "ties", "games"})
        or any(type(v) is not int or v < 0 for v in record.values())
        or record["wins"] + record["losses"] + record.get("ties", 0) != record["games"]):
        raise ValueError("COMPOSED_ACCOUNTING_INVALID_RECORD")
    return record


def _delta(official, named):
    return {key: official.get(key, 0) - named.get(key, 0)
            for key in sorted(set(official) | set(named))}


def validate_composed_accounting_entry(entry):
    """Diagnostic differences, including known ties, are never missing games."""
    if entry.get("accounting_schema") != ACCOUNTING_SCHEMA:
        raise ValueError("COMPOSED_ACCOUNTING_SCHEMA_INVALID")
    official = _exact_record(entry["institutional_record"])
    named = _exact_record(entry["identified_record"])
    delta = _delta(official, named)
    if (entry.get("mechanical_delta") != delta or not any(delta.values())
        or "unidentified_record" in entry):
        raise ValueError("COMPOSED_ACCOUNTING_DELTA_INVALID")
    assertions = entry.get("competing_assertions")
    if not isinstance(assertions, list) or not assertions:
        raise ValueError("COMPOSED_ACCOUNTING_ASSERTIONS_MISSING")
    records, individual_ids, identities = [], set(), set()
    official_assertion = False
    for assertion in assertions:
        if (not all(isinstance(assertion.get(k), str) and assertion[k].strip()
                    for k in ("source_member", "member_sha256", "source_citation", "literal_excerpt", "authority"))
            or len(assertion["member_sha256"]) != 64
            or any(c not in "0123456789abcdef" for c in assertion["member_sha256"])):
            raise ValueError("COMPOSED_ACCOUNTING_ASSERTION_PROVENANCE_INVALID")
        identity = (assertion["source_member"], assertion["literal_excerpt"])
        if identity in identities:
            raise ValueError("COMPOSED_ACCOUNTING_DUPLICATE_ASSERTION")
        identities.add(identity)
        kind = assertion.get("assertion_kind", "SEASON_RECORD")
        if kind == "SEASON_RECORD":
            record = _exact_record(assertion["record"])
            records.append(record)
            official_assertion |= record == official and "institutional" in assertion["authority"].lower()
        elif kind == "INDIVIDUAL_GAME":
            # An exact disputed historical assertion is not a new game row,
            # nor a synthetic alternative annual record. Its accounting
            # relevance is an explicit, registry-bound historical disposition.
            claim_id = assertion.get("assertion_id")
            if ("record" in assertion or not isinstance(claim_id, str) or not claim_id.strip()
                or claim_id in individual_ids or assertion.get("season") != entry["season"]
                or assertion.get("blocker_id") not in entry["blocker_ids"]
                or assertion.get("asserted_result") not in {"W", "L", "T"}
                or assertion.get("reconciliation_status") != "UNRESOLVED_COMPETING_ASSERTION"
                or not isinstance(assertion.get("opponent_literal"), str)
                or not assertion["opponent_literal"].strip()
                or assertion["opponent_literal"] not in assertion["literal_excerpt"]
                or not isinstance(assertion.get("accounting_conflict"), str)
                or not assertion["accounting_conflict"].strip()):
                raise ValueError("COMPOSED_ACCOUNTING_INDIVIDUAL_ASSERTION_INVALID")
            individual_ids.add(claim_id)
        else:
            raise ValueError("COMPOSED_ACCOUNTING_ASSERTION_KIND_INVALID")
    if not official_assertion:
        raise ValueError("COMPOSED_ACCOUNTING_OFFICIAL_ASSERTION_MISSING")
    if delta["games"] > 0 and min(delta.values()) >= 0:
        # A positive deficit alone is not competing accounting evidence.
        def signature(record):
            return tuple(record.get(key, 0) for key in ("wins","losses","ties","games"))
        if not individual_ids and not any(signature(record) != signature(official) for record in records):
            raise ValueError("COMPOSED_ACCOUNTING_POSITIVE_DEFICIT_WITHOUT_COMPETING_ASSERTION")


def _literal_member(members, entry):
    raw = members.get(entry.get("source_member"))
    if (not raw or digest(raw) != entry.get("member_sha256")
        or not isinstance(entry.get("literal_excerpt"), str)
        or not entry["literal_excerpt"].strip()
        or entry["literal_excerpt"].encode("utf-8") not in raw
        or not str(entry.get("source_citation", "")).strip()):
        raise ValueError("COMPOSED_LITERAL_EVIDENCE_MISMATCH")


def audit_composed_components(members, parent_sha, school, base, residuals, registry):
    """Validate additional exact components on the same full candidate."""
    try:
        raw = members[COMPOSED_EVIDENCE]
        evidence = json.loads(raw)
        authority = lookup_authority(school, registry)
        if (not authority or authority.get("input_schema") != COMPOSED_SCHEMA
            or authority.get("parent_checkpoint_sha256") != parent_sha
            or authority.get("research_base_sha") != base
            or not str(authority.get("owner_disposition", "")).startswith("https://github.com/")
            or authority.get("aggregate_only_seasons", []) != []
            or evidence.get("schema_version") != 1
            or evidence.get("school_key") != school or evidence.get("research_base_sha") != base):
            raise ValueError("COMPOSED_COMPONENT_AUTHORITY_MISMATCH")
        for member, field in (("structured-stage1-ledger.csv", "identified_ledger_sha256"),
                              ("season-census.csv", "season_census_sha256"),
                              ("blocking-residuals.json", "blocking_residuals_sha256"),
                              (COMPOSED_EVIDENCE, "component_evidence_sha256")):
            if digest(members[member]) != authority.get(field):
                raise ValueError("COMPOSED_COMPONENT_HASH_MISMATCH:" + field)
        ledger = csv_rows(members["structured-stage1-ledger.csv"])
        census = csv_rows(members["season-census.csv"])
        if authority.get("identified_rows") != len(ledger):
            raise ValueError("COMPOSED_COMPONENT_LEDGER_COUNT_MISMATCH")
        by_id = {r["research_game_id"]: r for r in ledger}
        by_blocker = {r["blocker_id"]: r for r in residuals}
        by_season = {r["season_label"]: r for r in census}
        if (len(by_id) != len(ledger) or len(by_blocker) != len(residuals)
            or len(by_season) != len(census) or any(not gid for gid in by_id)
            or any(not bid for bid in by_blocker)
            or any(row.get("game_inclusion") != "INCLUDED" for row in ledger)):
            raise ValueError("COMPOSED_COMPONENT_INVALID_POPULATION")
        partition = {
            "aggregate": sorted(k for k,v in by_blocker.items() if v["class"] == "FOUNDING_SEASON_PARTIAL_ROW_IDENTIFICATION"),
            "accounting": sorted(k for k,v in by_blocker.items() if v["class"] == ACCOUNTING_BLOCKER),
            "unquantified": sorted(k for k,v in by_blocker.items() if v["class"] in {"FOUNDING_SEASON_COVERAGE_UNQUANTIFIED", ACTIVE_BLOCKER}),
            "unknown_result": sorted(k for k,v in by_blocker.items() if v["class"] == "IDENTIFIED_GAME_RESULT_UNRESOLVED"),
            "eligibility_exclusion": sorted(k for k,v in by_blocker.items() if v["class"] == EXCLUSION_BLOCKER),
        }
        season_key = "season_population_nonadmissions"
        season_class = "UNRESOLVED_SEASON_POPULATION_ELIGIBILITY_EXCLUSION"
        season_ids = sorted(k for k,v in by_blocker.items() if v["class"] == season_class)
        if season_ids or season_key in authority or season_key in evidence:
            partition["season_population_nonadmission"] = season_ids
        coverage = None
        coverage_member = "uncertain-inception-coverage.json"
        coverage_original = "uncertain-inception-original.zip"
        coverage_authority = authority.get("uncertain_inception_coverage")
        if coverage_authority is not None or coverage_member in members or coverage_original in members:
            from research_uncertain_inception_coverage import validate_coverage
            if not isinstance(coverage_authority, dict):
                raise ValueError("UNCERTAIN_INCEPTION_EXACT_AUTHORITY_REQUIRED")
            if coverage_authority.get("owner_disposition") != authority["owner_disposition"]:
                raise ValueError("UNCERTAIN_INCEPTION_OWNER_MISMATCH")
            coverage = validate_coverage(members[coverage_member], authority=coverage_authority,
                school=school, base=base, ledger=ledger, census=census,
                original_checkpoint=members[coverage_original])
            unknown = sorted(k for k,v in by_blocker.items()
                             if v["class"] == "UNESTABLISHED_VARSITY_ACTIVITY")
            seasons = [by_blocker[k].get("season") for k in unknown]
            if (sorted(seasons) != coverage["unestablished_activity_seasons"]
                or any(by_blocker[k].get("research_game_id") for k in unknown)):
                raise ValueError("UNCERTAIN_INCEPTION_BLOCKER_POPULATION_MISMATCH")
            partition["unestablished_activity"] = unknown
        union = [gid for ids in partition.values() for gid in ids]
        if len(union) != len(by_blocker) or set(union) != set(by_blocker) or authority.get("blocker_partition") != partition:
            raise ValueError("COMPOSED_COMPONENT_BLOCKER_PARTITION_MISMATCH")
        for key in ("accounting_contradiction_seasons", "active_unquantified_seasons", "eligibility_exclusions"):
            if not isinstance(evidence.get(key), list) or evidence[key] != authority.get(key):
                raise ValueError("COMPOSED_COMPONENT_POPULATION_MISMATCH:" + key)
        contradictions, seen_accounting = [], set()
        for entry in evidence["accounting_contradiction_seasons"]:
            validate_composed_accounting_entry(entry)
            season = entry["season"]
            c = by_season[season]
            official, named = entry["institutional_record"], entry["identified_record"]
            season_rows = [row for row in ledger if row["season_label"] == season]
            tally = {r: sum(row.get("played_result") == r for row in season_rows) for r in ("W","L","T")}
            actual = {"wins": tally["W"], "losses": tally["L"], "games": len(season_rows)}
            if "ties" in named:
                actual["ties"] = tally["T"]
            if (named != actual or tally["W"] + tally["L"] + tally["T"] != len(season_rows)
                or tally["T"] != named.get("ties", 0)):
                raise ValueError("COMPOSED_ACCOUNTING_LEDGER_MISMATCH:" + season)
            for key, value in (("source_aggregate_wins", official["wins"]),
                               ("source_aggregate_losses", official["losses"]),
                               ("source_aggregate_games", official["games"]),
                               ("accepted_or_identified_rows", named["games"]),
                               ("known_played_wins", named["wins"]),
                               ("known_played_losses", named["losses"])):
                if c.get(key) != str(value):
                    raise ValueError("COMPOSED_ACCOUNTING_CENSUS_MISMATCH:" + season + ":" + key)
            if ("ties" in named and c.get("known_played_ties") != str(named["ties"])) or (
                "ties" in official and c.get("source_aggregate_ties") != str(official["ties"])):
                raise ValueError("COMPOSED_ACCOUNTING_TIE_CENSUS_MISMATCH:" + season)
            bids = entry["blocker_ids"]
            if (not isinstance(bids, list) or not bids or bids != sorted(set(bids))
                or set(bids) & seen_accounting
                or any(bid not in partition["accounting"] or by_blocker[bid].get("season") != season for bid in bids)):
                raise ValueError("COMPOSED_ACCOUNTING_BLOCKER_MISMATCH:" + season)
            seen_accounting.update(bids)
            if (entry.get("research_disposition") != "BOUNDED_SYSTEMATIC_RESEARCH_EXHAUSTED"
                or entry.get("remaining_actionable_leads") != []
                or not str(entry.get("limits", "")).strip()
                or not str(entry.get("source_note", "")).strip()
                or entry.get("inferred_game_rows_or_result_allocations") is not False):
                raise ValueError("COMPOSED_ACCOUNTING_EXHAUSTION_MISMATCH:" + season)
            refs = entry.get("evidence_members", [])
            if (not isinstance(refs, list) or len(set(refs)) < 2
                or any(not isinstance(ref,str) or not members.get(ref) for ref in refs)):
                raise ValueError("COMPOSED_ACCOUNTING_EVIDENCE_INSUFFICIENT:" + season)
            for assertion in entry["competing_assertions"]:
                if assertion["source_member"] not in refs:
                    raise ValueError("COMPOSED_ACCOUNTING_ASSERTION_NOT_BOUND")
                _literal_member(members, assertion)
            contradictions.append({**entry, "school_key": school, "season": season,
                "research_base_sha": base, "parent_checkpoint_sha256": parent_sha,
                "owner_disposition": authority["owner_disposition"],
                "source_description": entry["source_note"],
                "terminal_classification": ACCOUNTING_TERMINAL,
                "warning": "Competing historical accounting assertions preserved. Diagnostic difference only; not an unidentified-game count or result allocation."})
        if seen_accounting != set(partition["accounting"]) or len({x["season"] for x in contradictions}) != len(contradictions):
            raise ValueError("COMPOSED_ACCOUNTING_POPULATION_MISMATCH")
        active = {}
        for entry in evidence["active_unquantified_seasons"]:
            season, bid = entry["season"], entry["blocker_id"]
            if (season in active or bid not in partition["unquantified"]
                or by_blocker[bid].get("class") != ACTIVE_BLOCKER or by_blocker[bid].get("season") != season
                or entry.get("varsity_eligibility_established") is not True
                or entry.get("competitive_game_count_established") is not False
                or not isinstance(entry.get("varsity_evidence"), list)
                or not entry["varsity_evidence"]):
                raise ValueError("COMPOSED_ACTIVE_SEASON_AUTHORITY_MISMATCH")
            for source in entry["varsity_evidence"]:
                _literal_member(members, source)
            active[season] = entry
        if {x["blocker_id"] for x in active.values()} != {bid for bid in partition["unquantified"] if by_blocker[bid]["class"] == ACTIVE_BLOCKER}:
            raise ValueError("COMPOSED_ACTIVE_SEASON_POPULATION_MISMATCH")
        if coverage is not None:
            coverage_positions = json.loads(members[coverage_member])["season_positions"]
            exact_active = {r["season_label"] for r in coverage_positions
                            if r["activity_disposition"] == "ACTIVE" and r["early_source_queue_row"] is not None}
            if set(active) != exact_active or set(active) & set(coverage["unestablished_activity_seasons"]):
                raise ValueError("UNCERTAIN_INCEPTION_ACTIVE_COVERAGE_POPULATION_MISMATCH")
        exclusions = []
        seen_exclusions, candidate_ids = set(), set()
        for entry in evidence["eligibility_exclusions"]:
            bid, gid = entry["blocker_id"], entry["candidate_id"]
            if (bid not in partition["eligibility_exclusion"] or bid in seen_exclusions
                or not gid or gid in by_id or gid in candidate_ids
                or by_blocker[bid].get("research_game_id") != gid
                or by_blocker[bid].get("season") != entry["season"]
                or entry.get("disposition") != "OWNER_APPROVED_NONADMISSION_UNRESOLVED_VARSITY_ELIGIBILITY"
                or entry.get("competitive_eligibility_established") is not False
                or entry.get("claims_game_never_played") is not False
                or entry.get("remaining_actionable_leads") != []
                or not str(entry.get("historical_basis", "")).strip()):
                raise ValueError("COMPOSED_EXCLUSION_AUTHORITY_MISMATCH")
            _literal_member(members, entry)
            seen_exclusions.add(bid)
            candidate_ids.add(gid)
            exclusions.append(entry)
        if seen_exclusions != set(partition["eligibility_exclusion"]):
            raise ValueError("COMPOSED_EXCLUSION_POPULATION_MISMATCH")
        if ({x["season"] for x in contradictions} & (set(active) | {
            by_blocker[bid]["season"] for bid in partition["aggregate"] + partition["unquantified"]})):
            raise ValueError("COMPOSED_ACCOUNTING_SEASON_OVERLAP")
        populations = []
        if "season_population_nonadmission" in partition:
            entries = evidence.get(season_key)
            if not isinstance(entries, list) or not entries or entries != authority.get(season_key):
                raise ValueError("COMPOSED_SEASON_POPULATION_AUTHORITY_MISMATCH")
            seen_seasons, seen_population_ids = set(), set()
            for entry in entries:
                season, bid = entry["season"], entry["blocker_id"]
                c = by_season[season]
                originals = members["candidate-source-rows.csv"]
                original_rows = csv_rows(originals)
                approval = members[entry["owner_approval_member"]]
                if (bid not in season_ids or bid in seen_population_ids or season in seen_seasons
                    or by_blocker[bid].get("season") != season or by_blocker[bid].get("research_game_id")
                    or entry.get("owner_disposition") != authority["owner_disposition"]
                    or digest(approval) != entry.get("owner_approval_sha256")
                    or digest(originals) != entry.get("original_candidates_sha256")
                    or not original_rows or any(not r.get("season") or not r.get("research_id") for r in original_rows)
                    or any(r["season"] == season for r in original_rows)
                    or any(r["season_label"] == season for r in ledger)
                    or entry.get("original_candidate_game_ids") != []
                    or type(entry.get("identified_competitive_rows")) is not int or entry["identified_competitive_rows"] != 0
                    or entry.get("recognized_varsity_eligibility_established") is not False
                    or entry.get("competitive_game_count_established") is not False
                    or entry.get("claims_no_basketball_played") is not False
                    or entry.get("claims_zero_varsity_activity") is not False
                    or entry.get("remaining_actionable_leads") != []
                    or not str(entry.get("historical_basis", "")).strip()
                    or any(c.get(k) != "0" for k in ("accepted_or_identified_rows", "known_played_wins", "known_played_losses", "known_played_ties"))
                    or any(c.get(k) != "" for k in ("source_aggregate_wins", "source_aggregate_losses", "source_aggregate_games"))
                    or season in {v.get("season") for k,v in by_blocker.items() if k != bid}):
                    raise ValueError("COMPOSED_SEASON_POPULATION_BINDING_MISMATCH")
                assertions = entry.get("source_assertions")
                if not isinstance(assertions, list) or len({a["source_member"] for a in assertions}) < 2:
                    raise ValueError("COMPOSED_SEASON_POPULATION_EVIDENCE_INSUFFICIENT")
                for assertion in assertions:
                    _literal_member(members, assertion)
                seen_seasons.add(season)
                seen_population_ids.add(bid)
                populations.append(entry)
            if seen_population_ids != set(season_ids):
                raise ValueError("COMPOSED_SEASON_POPULATION_PARTITION_MISMATCH")
        report = {"status": "PASS", "authority_sha256": digest(json_bytes(authority)),
                "partition": partition, "accounting_contradictions": contradictions,
                "active_unquantified_seasons": active, "eligibility_exclusions": exclusions}
        if populations:
            report[season_key] = populations
        if coverage is not None:
            report["uncertain_inception_coverage"] = coverage
        return report
    except (KeyError, TypeError, ValueError, AttributeError, OSError, csv.Error, UnicodeError, zipfile.BadZipFile) as exc:
        return {"status": "FAIL", "defects": ["COMPOSED_COMPONENT_INVALID:" + str(exc)]}


def audit_partial_checkpoint(members, parent_sha, registry):
    """Validate an exact mixed population without inventing legacy club data."""
    defects = manifest_defects(members)
    required = {"stage1-status.json", "stage1-residuals.csv",
                "stage1-identified-game-ledger.csv", "stage1-season-census.csv",
                PARTIAL_EVIDENCE, PARTIAL_OFFICIAL, "manifest.json"}
    if required - set(members):
        return {"status": "FAIL", "stage1_complete": False,
                "defects": sorted(defects + ["MISSING_REQUIRED_MEMBER:" + x
                                            for x in required - set(members)])}
    try:
        status = json.loads(members["stage1-status.json"])
        manifest = json.loads(members["manifest.json"])
        evidence = json.loads(members[PARTIAL_EVIDENCE])
        ledger = csv_rows(members["stage1-identified-game-ledger.csv"])
        census = csv_rows(members["stage1-season-census.csv"])
        official_rows = csv_rows(members[PARTIAL_OFFICIAL])
        residuals = csv_rows(members["stage1-residuals.csv"])
        school = status["school_key"]
        base = status["research_base_sha"]
        authority = lookup_authority(school, registry)
        if authority is None:
            defects.append("NO_EXACT_OWNER_AUTHORITY")
            authority = {}
        elif (authority.get("input_schema") != PARTIAL_SCHEMA
              or authority.get("parent_checkpoint_sha256") != parent_sha
              or authority.get("research_base_sha") != base
              or not str(authority.get("owner_disposition", "")).startswith("https://github.com/")):
            defects.append("OWNER_AUTHORITY_BINDING_MISMATCH")
        if (status.get("stage") != "STAGE_1" or status.get("stage1_complete") is not False
                or status.get("stage2_authorized") is not False
                or status.get("accounting_input_schema") != PARTIAL_SCHEMA
                or status.get("active_individual_game_holds") != 0
                or status.get("anonymous_games_manufactured") != 0):
            defects.append("PARENT_NOT_BLOCKED_STAGE1")
        if (manifest.get("school_key") != school or manifest.get("research_base_sha") != base
                or manifest.get("accounting_input_schema") != PARTIAL_SCHEMA):
            defects.append("MANIFEST_AUTHORITY_MISMATCH")
        for member, field in (
                ("stage1-identified-game-ledger.csv", "identified_ledger_sha256"),
                ("stage1-season-census.csv", "season_census_sha256"),
                (PARTIAL_OFFICIAL, "official_season_census_sha256"),
                (PARTIAL_EVIDENCE, "research_evidence_sha256")):
            if authority.get(field) != digest(members[member]):
                defects.append("PARTIAL_AUTHORITY_HASH_MISMATCH:" + field)
        if authority.get("identified_rows") != len(ledger):
            defects.append("IDENTIFIED_LEDGER_COUNT_MISMATCH")

        def season_key(s):
            if not isinstance(s, str) or len(s) != 7 or s[4] != "-" or not (
                    s[:4].isdigit() and s[5:].isdigit()
                    and (int(s[:4]) + 1) % 100 == int(s[5:])):
                raise ValueError("INVALID_SEASON_LABEL:" + str(s))
            return s

        def rec(w, l, g):
            result = dict(zip(PARTIAL_KEYS, (int(w), int(l), int(g))))
            if min(result.values()) < 0 or result["wins"] + result["losses"] != result["games"]:
                raise ValueError("INVALID_RECORD")
            return result

        def index(rows, field):
            out = {}
            for row in rows:
                season = season_key(row[field])
                if season in out:
                    raise ValueError("DUPLICATE_SEASON:" + season)
                out[season] = row
            return out

        by_season = {}
        ids = set()
        for row in ledger:
            gid = row["research_game_id"].strip()
            season = season_key(row["season_label"])
            opponent = row["source_opponent_label"].strip()
            result = row["played_result"]
            # A literal negative provenance statement is not a manufactured game.
            # Strip only the exact terminal negation, never the identity fields or
            # any affirmative/other anonymous/placeholder marker.
            notes = row.get("notes", "").upper().removesuffix(", NO ANONYMOUS GAMES.")
            marker_fields = " ".join((gid, opponent, row.get("source_opponent_raw", ""),
                                      notes)).upper()
            if (not gid or gid in ids or not opponent or result not in {"W", "L"}
                    or not row.get("game_type", "").strip()
                    or not row.get("source", "").strip()
                    or not row.get("source_locator", "").strip()
                    or row.get("inclusion_status", "").upper() in {"EXCLUDED", "EXHIBITION", "NON_GAME"}
                    or any(x in marker_fields for x in ("PLACEHOLDER", "ANONYMOUS GAME"))):
                defects.append("INVALID_IDENTIFIED_GAME:" + gid)
            ids.add(gid)
            tally = by_season.setdefault(season, dict.fromkeys(PARTIAL_KEYS, 0))
            tally["games"] += 1
            if result in {"W", "L"}:
                tally["wins" if result == "W" else "losses"] += 1

        c = index(census, "season_label")
        # Only explicitly in-scope institutional seasons enter this parent.
        o = index([x for x in official_rows if x.get("publication_disposition")
                   == "EXPANSION_REQUIRED"], "season_label")
        if set(c) != set(o) or not c or set(by_season) - set(c):
            defects.append("SEASON_CENSUS_POPULATION_MISMATCH")
        agg_auth = authority_records(authority.get("aggregate_only_seasons", []))
        acc_auth = authority_records(authority.get("accounting_contradiction_seasons", []))
        if set(agg_auth) & set(acc_auth):
            defects.append("OVERLAPPING_TERMINAL_POPULATIONS")
        if (evidence.get("schema_version") != 1
                or evidence.get("school_key") != school
                or evidence.get("research_base_sha") != base
                or evidence.get("reconciliation_guard") != "NO_INFERRED_GAME_ROWS_OR_RESULT_ALLOCATIONS"):
            defects.append("ACCOUNTING_RECONCILIATION_GUARD_MISSING")
        evid = authority_records(evidence["seasons"])
        if set(evid) != set(c):
            defects.append("RESEARCH_EVIDENCE_POPULATION_MISMATCH")

        zero = dict.fromkeys(PARTIAL_KEYS, 0)
        coverage, contradictions = [], []
        agg_seasons, acc_seasons = set(), set()
        for season, row in sorted(c.items()):
            official = rec(row["official_wins"], row["official_losses"], row["official_games"])
            named = rec(row["identified_wins"], row["identified_losses"], row["identified_games"])
            source = o.get(season, {})
            if (not source or official != rec(source["source_aggregate_wins"],
                                               source["source_aggregate_losses"],
                                               source["source_aggregate_games"])
                    or not source.get("source_basis", "").strip()):
                defects.append("INSTITUTIONAL_RECORD_SOURCE_MISMATCH:" + season)
            if named != by_season.get(season, zero) or int(row["identified_unknown_results"]) != 0:
                defects.append("IDENTIFIED_CENSUS_LEDGER_MISMATCH:" + season)
            delta = {k: official[k] - named[k] for k in PARTIAL_KEYS}
            if delta != dict(zip(PARTIAL_KEYS, (int(row["win_arithmetic_delta"]),
                                               int(row["loss_arithmetic_delta"]),
                                               int(row["game_arithmetic_delta"])))):
                defects.append("SEASON_DELTA_MISMATCH:" + season)
            ev = evid.get(season, {})
            if not any(delta.values()):
                if ev.get("classification") != "RECONCILED":
                    defects.append("RECONCILED_SEASON_CLASS_MISMATCH:" + season)
                continue
            cls = ev.get("classification")
            refs = ev.get("evidence_members", [])
            if (ev.get("research_disposition") != "BOUNDED_SYSTEMATIC_RESEARCH_EXHAUSTED"
                    or ev.get("remaining_actionable_leads") != []
                    or not str(ev.get("bounded_scope", "")).strip()
                    or not str(ev.get("limits", "")).strip()
                    or not str(ev.get("source_note", "")).strip()
                    or not isinstance(refs, list) or len(set(refs)) < 2
                    or any(not isinstance(ref, str) or not ref.startswith("evidence/")
                           or ref not in members or not members[ref] for ref in refs)):
                defects.append("RESEARCH_EXHAUSTION_EVIDENCE_INSUFFICIENT:" + season)
            common = {"school_key": school, "season": season,
                      "institutional_record": official, "identified_record": named,
                      "source_description": ev.get("source_note"),
                      "owner_disposition": authority.get("owner_disposition"),
                      "parent_checkpoint_sha256": parent_sha, "research_base_sha": base}
            if cls == AGGREGATE_TERMINAL:
                agg_seasons.add(season)
                auth = agg_auth.get(season, {})
                if delta["games"] <= 0 or min(delta.values()) < 0:
                    defects.append("AGGREGATE_ARITHMETIC_OR_ROW_IDENTITY_INVALID:" + season)
                if (auth.get("institutional_record") != official or auth.get("identified_record") != named
                        or auth.get("unidentified_record") != delta
                        or auth.get("source_note") != ev.get("source_note")):
                    defects.append("AGGREGATE_RECORD_AUTHORITY_MISMATCH:" + season)
                coverage.append({**common, "unidentified_record": delta,
                                 "terminal_classification": AGGREGATE_TERMINAL,
                                 "warning": "Season-level aggregate difference only; no unidentified game rows or result allocations."})
            elif cls == ACCOUNTING_TERMINAL:
                acc_seasons.add(season)
                auth = acc_auth.get(season, {})
                if (auth.get("institutional_record") != official or auth.get("identified_record") != named
                        or auth.get("mechanical_delta") != delta
                        or auth.get("source_note") != ev.get("source_note")):
                    defects.append("ACCOUNTING_RECORD_AUTHORITY_MISMATCH:" + season)
                # Never relabel an ordinary positive, component-wise deficit as a
                # contradiction to bypass aggregate coverage arithmetic.
                if delta["games"] > 0 and min(delta.values()) >= 0:
                    defects.append("ACCOUNTING_CONFLICT_EVIDENCE_INSUFFICIENT:" + season)
                contradictions.append({**common, "mechanical_delta": delta,
                                       "terminal_classification": ACCOUNTING_TERMINAL,
                                       "warning": "Diagnostic difference only; never an unidentified-game count or result allocation."})
            else:
                defects.append("UNCLASSIFIED_SEASON_ACCOUNTING:" + season)
        if not agg_seasons or set(agg_auth) != agg_seasons:
            defects.append("AGGREGATE_SEASON_POPULATION_MISMATCH")
        if not acc_seasons or set(acc_auth) != acc_seasons:
            defects.append("ACCOUNTING_SEASON_POPULATION_MISMATCH")
        blocking = [row for row in residuals if str(row.get("blocking", "")).strip().upper()
                    in {"YES", "Y", "TRUE", "1"}]
        expected = {PARTIAL_AGGREGATE: agg_seasons, PARTIAL_ACCOUNTING: acc_seasons}
        if len(blocking) != 2 or {r.get("residual_class") for r in blocking} != set(expected):
            defects.append("UNRELATED_OR_MISSING_STAGE1_BLOCKER")
        else:
            for row in blocking:
                seasons = row.get("season", "").split("|")
                if (len(seasons) != len(set(seasons)) or set(seasons) != expected[row["residual_class"]]
                        or int(row["count"]) != len(seasons)):
                    defects.append("BLOCKER_SEASON_POPULATION_MISMATCH:" + row["residual_class"])
        missing_games = sum(x["unidentified_record"]["games"] for x in coverage)
        if authority.get("approved_aggregate_unidentified_games") != missing_games:
            defects.append("AGGREGATE_TOTAL_CONFLICT")
        payload = {
            "schema_version": 1, "school_key": school, "parent_checkpoint_sha256": parent_sha,
            "research_base_sha": base, "owner_disposition": authority.get("owner_disposition"),
            "identified_game_rows": len(ledger), "aggregate_coverage": coverage,
            "accounting_contradictions": contradictions,
            "aggregate_unidentified_games": missing_games,
            "accounting_contradiction_seasons": len(contradictions),
            "historical_ledger_mutation": "NONE",
        }
        return {**payload, "status": ELIGIBLE if not defects else "FAIL",
                "payload_sha256": digest(json_bytes(payload)),
                "defects": sorted(set(defects)), "stage1_complete": False}
    except (KeyError, TypeError, ValueError, UnicodeError, csv.Error, AttributeError) as exc:
        return {"status": "FAIL", "stage1_complete": False,
                "defects": sorted(set(defects + ["INVALID_PARTIAL_COVERAGE_INPUT:" + str(exc)]))}


def audit_checkpoint(parent: Path, *, expected_parent_sha256: str,
                     registry: Path = REGISTRY) -> dict[str, Any]:
    members, parent_sha = read_zip(parent, expected_parent_sha256)
    try:
        input_schema = json.loads(members.get("stage1-status.json", b"{}")).get("accounting_input_schema")
    except (ValueError, AttributeError):
        input_schema = None
    if input_schema == PARTIAL_SCHEMA:
        return audit_partial_checkpoint(members, parent_sha, registry)
    if input_schema is not None:
        return {"status": "FAIL", "stage1_complete": False,
                "defects": ["UNKNOWN_ACCOUNTING_INPUT_SCHEMA"]}
    defects = manifest_defects(members)
    required = [
        "stage1-status.json", "stage1-residuals.csv", "stage1-identified-game-ledger.csv",
        "stage1-season-census.csv", "source-explicit-aggregate-only-seasons.csv",
        "early-period-season-accounting.csv", "early-reconciliation-summary.json",
        "manifest.json",
    ]
    missing = [name for name in required if name not in members]
    if missing:
        return {"status": "FAIL", "defects": ["MISSING_REQUIRED_MEMBER:" + x for x in missing], "stage1_complete": False}
    try:
        status = json.loads(members["stage1-status.json"])
        manifest = json.loads(members["manifest.json"])
        residuals = csv_rows(members["stage1-residuals.csv"])
        ledger = csv_rows(members["stage1-identified-game-ledger.csv"])
        census = csv_rows(members["stage1-season-census.csv"])
        aggregate_rows = csv_rows(members["source-explicit-aggregate-only-seasons.csv"])
        accounting_rows = csv_rows(members["early-period-season-accounting.csv"])
        summary = json.loads(members["early-reconciliation-summary.json"])
    except (KeyError, TypeError, ValueError, UnicodeError, csv.Error, json.JSONDecodeError):
        return {"status": "FAIL", "defects": ["INVALID_SOURCE_CHECKPOINT"], "stage1_complete": False}

    school = str(status.get("school_key") or status.get("school") or "").strip()
    research_base = str(status.get("research_base_sha") or "").strip()
    authority = lookup_authority(school, registry)
    if authority is None:
        defects.append("NO_EXACT_OWNER_AUTHORITY")
        authority = {}
    elif (
        authority.get("input_schema") is not None
        or authority.get("parent_checkpoint_sha256") != parent_sha
        or authority.get("research_base_sha") != research_base
        or not str(authority.get("owner_disposition", "")).startswith("https://github.com/")
    ):
        defects.append("OWNER_AUTHORITY_BINDING_MISMATCH")

    if status.get("stage1_complete") is True or status.get("stage") != "STAGE_1":
        defects.append("PARENT_NOT_BLOCKED_STAGE1")
    if manifest.get("research_base_sha") != research_base or manifest.get("school_key") != school:
        defects.append("MANIFEST_AUTHORITY_MISMATCH")
    if authority.get("identified_ledger_sha256") != digest(members["stage1-identified-game-ledger.csv"]):
        defects.append("IDENTIFIED_LEDGER_AUTHORITY_MISMATCH")
    if authority.get("identified_rows") != len(ledger):
        defects.append("IDENTIFIED_LEDGER_COUNT_MISMATCH")

    ids = [str(row.get("research_game_id", "")).strip() for row in ledger]
    if any(not gid for gid in ids) or len(ids) != len(set(ids)):
        defects.append("MISSING_OR_DUPLICATE_GAME_IDS")
    for row in ledger:
        text = " ".join(str(row.get(key, "")) for key in ("research_game_id", "source_opponent_label", "source_opponent_raw", "notes")).upper()
        if "PLACEHOLDER" in text or "ANONYMOUS GAME" in text:
            defects.append("FABRICATED_GAME_ROW")
            break

    blocking = [row for row in residuals if str(row.get("blocking", "")).strip().upper() in {"YES", "Y", "TRUE", "1"}]
    blocking_classes = {row.get("residual_class", "") for row in blocking}
    expected_classes = {
        "EARLY_SOURCE_EXPLICIT_AGGREGATE_ONLY_GAME_IDENTITIES_UNKNOWN",
        "EARLY_DETAILED_VS_OVERALL_CLUB_ACCOUNTING_CONTRADICTION",
    }
    if len(blocking) != 2 or blocking_classes != expected_classes:
        defects.append("UNRELATED_OR_MISSING_STAGE1_BLOCKER")

    aggregate_authority = authority_records(authority.get("aggregate_only_seasons", [])) if authority else {}
    aggregate_by_season = {row.get("season", ""): row for row in aggregate_rows}
    if set(aggregate_by_season) != set(aggregate_authority):
        defects.append("AGGREGATE_SEASON_POPULATION_MISMATCH")
    coverage: list[dict[str, Any]] = []
    for season in sorted(aggregate_authority):
        row = aggregate_by_season.get(season, {})
        auth = aggregate_authority[season]
        try:
            official = {"wins": int(row.get("official_w", "")), "losses": int(row.get("official_l", "")), "games": int(row.get("official_games", ""))}
            identified = {"wins": 0, "losses": 0, "games": int(row.get("individual_game_rows_in_guide", ""))}
        except ValueError:
            defects.append("AGGREGATE_RECORD_INVALID:" + season)
            continue
        if official != auth.get("institutional_record") or identified != auth.get("identified_record"):
            defects.append("AGGREGATE_RECORD_AUTHORITY_MISMATCH:" + season)
        if official["wins"] + official["losses"] != official["games"] or identified != {"wins": 0, "losses": 0, "games": 0}:
            defects.append("AGGREGATE_ARITHMETIC_OR_ROW_IDENTITY_INVALID:" + season)
        source_note = str(row.get("source_note", "")).strip()
        if source_note != auth.get("source_note"):
            defects.append("AGGREGATE_SOURCE_NOTE_MISMATCH:" + season)
        coverage.append({
            "school_key": school,
            "season": season,
            "institutional_record": official,
            "identified_record": identified,
            "unidentified_record": official,
            "source_description": source_note,
            "owner_disposition": authority.get("owner_disposition"),
            "parent_checkpoint_sha256": parent_sha,
            "research_base_sha": research_base,
            "terminal_classification": AGGREGATE_TERMINAL,
            "warning": "Season-level institutional record only. No unidentified game rows, opponents, dates, sites, scores, or result allocations are represented.",
        })

    accounting_authority = authority_records(authority.get("accounting_contradiction_seasons", [])) if authority else {}
    accounting_by_season = {
        row.get("season", ""): row for row in accounting_rows
        if row.get("source_status") == "DETAILED"
    }
    if set(accounting_by_season) != set(accounting_authority):
        defects.append("ACCOUNTING_SEASON_POPULATION_MISMATCH")
    contradictions: list[dict[str, Any]] = []
    for season in sorted(accounting_authority):
        row = accounting_by_season.get(season, {})
        auth = accounting_authority[season]
        try:
            official = record(row, official=True)
            identified = record(row, official=False)
        except (KeyError, ValueError):
            defects.append("ACCOUNTING_RECORD_INVALID:" + season)
            continue
        if official != auth.get("institutional_record") or identified != auth.get("identified_record"):
            defects.append("ACCOUNTING_RECORD_AUTHORITY_MISMATCH:" + season)
        delta = {key: official[key] - identified[key] for key in ("wins", "losses", "games")}
        if delta != auth.get("mechanical_delta"):
            defects.append("ACCOUNTING_DELTA_AUTHORITY_MISMATCH:" + season)
        contradictions.append({
            "school_key": school,
            "season": season,
            "institutional_record": official,
            "identified_record": identified,
            "mechanical_delta": delta,
            "source_description": "Institutional detailed rows and season/cumulative accounting conflict; arithmetic fitting is prohibited.",
            "owner_disposition": authority.get("owner_disposition"),
            "parent_checkpoint_sha256": parent_sha,
            "research_base_sha": research_base,
            "terminal_classification": ACCOUNTING_TERMINAL,
            "warning": "Preserve identified game rows unchanged. This delta is diagnostic only and is never an unidentified-game count or result allocation.",
        })

    expected_summary = authority.get("accounting_summary", {}) if authority else {}
    actual_summary = {
        "official_season_aggregate": summary.get("official_season_aggregate"),
        "chronological_detail": summary.get("chronological_detail"),
        "club_high_school_aggregate": summary.get("club_high_school_aggregate"),
        "simple_union_implied_overlap_games": summary.get("simple_union_implied_overlap_games"),
    }
    if actual_summary != expected_summary:
        defects.append("ACCOUNTING_SUMMARY_AUTHORITY_MISMATCH")
    if summary.get("conclusion") != "SIMPLE_UNION_RECONCILIATION_REJECTED. Aggregate structures cannot be converted into anonymous or inferred game rows. String-similar opponent labels are review triggers only, not same-game authority.":
        defects.append("ACCOUNTING_RECONCILIATION_GUARD_MISSING")
    conflicts = summary.get("direct_candidate_result_conflicts")
    if not isinstance(conflicts, list) or len(conflicts) < int(authority.get("minimum_direct_result_conflicts", 1) or 1):
        defects.append("ACCOUNTING_CONFLICT_EVIDENCE_INSUFFICIENT")

    census_seasons = [row.get("season", row.get("season_label", "")) for row in census]
    for season in set(aggregate_authority) | set(accounting_authority):
        if census_seasons.count(season) != 1:
            defects.append("MISSING_OR_DUPLICATE_SEASON_CENSUS:" + season)

    if status.get("anonymous_games_manufactured", status.get("early_period", {}).get("anonymous_games_manufactured", 0)) not in (0, None):
        defects.append("ANONYMOUS_GAMES_PRESENT")
    early = status.get("early_archive_pass", {})
    spalding = status.get("early_spalding_pass", {})
    if early.get("new_game_identities_recovered") != 0 or spalding.get("new_game_identities_recovered") != 0:
        defects.append("RESEARCH_EXHAUSTION_STATUS_CONFLICT")
    if early.get("source_explicit_aggregate_only_games") != sum(x["unidentified_record"]["games"] for x in coverage):
        defects.append("AGGREGATE_TOTAL_CONFLICT")

    payload = {
        "schema_version": 1,
        "school_key": school,
        "parent_checkpoint_sha256": parent_sha,
        "research_base_sha": research_base,
        "owner_disposition": authority.get("owner_disposition"),
        "identified_game_rows": len(ledger),
        "aggregate_coverage": coverage,
        "accounting_contradictions": contradictions,
        "aggregate_unidentified_games": sum(x["unidentified_record"]["games"] for x in coverage),
        "accounting_contradiction_seasons": len(contradictions),
        "historical_ledger_mutation": "NONE",
    }
    return {
        **payload,
        "status": ELIGIBLE if not defects else "FAIL",
        "payload_sha256": digest(json_bytes(payload)),
        "defects": sorted(set(defects)),
        "stage1_complete": False,
    }


def render_residuals(data: bytes, *, partial: bool = False) -> bytes:
    text = data.decode("utf-8-sig")
    reader = csv.DictReader(io.StringIO(text, newline=""))
    rows = list(reader)
    fields = list(reader.fieldnames or [])
    mapping = {
        "EARLY_SOURCE_EXPLICIT_AGGREGATE_ONLY_GAME_IDENTITIES_UNKNOWN": AGGREGATE_TERMINAL,
        "EARLY_DETAILED_VS_OVERALL_CLUB_ACCOUNTING_CONTRADICTION": ACCOUNTING_TERMINAL,
    }
    # Select one exact pair; never mix legacy and partial blocker classes.
    if partial:
        mapping = {PARTIAL_AGGREGATE: AGGREGATE_TERMINAL,
                   PARTIAL_ACCOUNTING: ACCOUNTING_TERMINAL}
    seen: set[str] = set()
    for row in rows:
        cls = row.get("residual_class", "")
        if cls not in mapping:
            continue
        seen.add(cls)
        row["detail"] = f"Terminalized from {cls} under exact owner-authorized early-history accounting closeout. " + row.get("detail", "")
        row["residual_class"] = mapping[cls]
        row["blocking"] = "NO"
        row["next_evidence_family"] = "TERMINAL_RESEARCHED_HISTORICAL_DEBT; reopen only on concrete new game-level evidence"
    if seen != set(mapping):
        raise ValueError("CLOSEOUT_BLOCKER_POPULATION_MISMATCH")
    out = io.StringIO(newline="")
    writer = csv.DictWriter(out, fieldnames=fields, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue().encode("utf-8")


def expected_successor(parent_members: dict[str, bytes], report: dict[str, Any], audit_sha: str) -> dict[str, bytes]:
    result = dict(parent_members)
    status = json.loads(result["stage1-status.json"])
    manifest = json.loads(result["manifest.json"])
    aggregate = []
    for item in report["aggregate_coverage"]:
        value = dict(item)
        value["audit_sha256"] = audit_sha
        aggregate.append(value)
    contradictions = []
    for item in report["accounting_contradictions"]:
        value = dict(item)
        value["audit_sha256"] = audit_sha
        contradictions.append(value)
    capsule = {
        "schema_version": 1,
        "school_key": report["school_key"],
        "research_base_sha": report["research_base_sha"],
        "parent_checkpoint_sha256": report["parent_checkpoint_sha256"],
        "owner_disposition": report["owner_disposition"],
        "audit_sha256": audit_sha,
        "aggregate_coverage": aggregate,
        "accounting_contradictions": contradictions,
    }
    status.update({
        "state": "COMPLETE",
        "status": "COMPLETE",
        "stage1_complete": True,
        "blocking_residual_count": 0,
        "next_bounded_family": "STAGE_2_AFTER_OWNER_AUTHORIZATION",
        "next_bounded_unit": "STAGE_2_AFTER_OWNER_AUTHORIZATION",
        "next_owner_boundary": "Stage 1 early-history accounting closeout independently verified; stop for ordinary Stage 2 owner authorization.",
        "early_history_accounting_terminal": [AGGREGATE_TERMINAL, ACCOUNTING_TERMINAL],
        "early_history_accounting_audit_sha256": audit_sha,
        "early_history_accounting_parent_sha256": report["parent_checkpoint_sha256"],
    })
    partial = status.get("accounting_input_schema") == PARTIAL_SCHEMA
    if partial:
        status.update({
            "formal_terminal_acceptance": "OWNER_AUTHORIZED_TERMINAL_CLOSEOUT__VERIFY_REQUIRED",
            "stage1_closeout_eligible": True,
            "stage1_closeout_eligibility_basis": "EXACT_OWNER_AUTHORIZED_AUDIT_PASSED",
            "stage2_authorized": False,
        })
    result["stage1-status.json"] = json_bytes(status)
    result["stage1-residuals.csv"] = render_residuals(result["stage1-residuals.csv"], partial=partial)
    result[CLOSEOUT_MEMBER] = json_bytes(capsule)
    result[AUTHORING_MEMBER] = json_bytes({
        "schema_version": 1,
        "coverage": aggregate,
        "accounting_contradictions": contradictions,
    })
    manifest.update({
        "state": "COMPLETE",
        "status": "COMPLETE",
        "parent_checkpoint_sha256": report["parent_checkpoint_sha256"],
        "early_history_accounting_audit_sha256": audit_sha,
        "early_history_accounting_terminal": [AGGREGATE_TERMINAL, ACCOUNTING_TERMINAL],
    })
    manifest["files"] = [
        {"path": name, "size": len(data), "sha256": digest(data)}
        for name, data in sorted(result.items()) if name != "manifest.json"
    ]
    result["manifest.json"] = json_bytes(manifest)
    return result


def serialize_zip(members: dict[str, bytes], output: Path) -> str:
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for name in sorted(members):
            info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, members[name])
    data = buffer.getvalue()
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(data)
    return digest(data)


def verified_audit(parent: Path, audit_path: Path, parent_sha: str, audit_sha: str,
                   registry: Path) -> tuple[dict[str, Any], dict[str, bytes]]:
    raw = audit_path.read_bytes()
    if not audit_sha or digest(raw) != audit_sha:
        raise ValueError("AUDIT_HASH_MISMATCH_OR_UNPINNED")
    provided = json.loads(raw)
    computed = audit_checkpoint(parent, expected_parent_sha256=parent_sha, registry=registry)
    if computed["status"] != ELIGIBLE or provided != computed:
        raise ValueError("AUDIT_NOT_ELIGIBLE_OR_CONTENT_MISMATCH")
    members, _ = read_zip(parent, parent_sha)
    return computed, members


def closeout(parent: Path, audit_path: Path, output: Path, *, parent_sha: str,
             audit_sha: str, registry: Path = REGISTRY) -> dict[str, Any]:
    report, members = verified_audit(parent, audit_path, parent_sha, audit_sha, registry)
    successor = expected_successor(members, report, audit_sha)
    sha = serialize_zip(successor, output)
    return {
        "status": "STAGE1_CLOSEOUT_CANDIDATE_CREATED",
        "closeout_sha256": sha,
        "parent_checkpoint_sha256": parent_sha,
        "stage1_complete": False,
        "next_action": "Independently verify-closeout before declaring Stage 1 COMPLETE.",
    }


def verify_closeout(parent: Path, successor: Path, audit_path: Path, *, parent_sha: str,
                    successor_sha: str, audit_sha: str, registry: Path = REGISTRY) -> dict[str, Any]:
    try:
        report, original = verified_audit(parent, audit_path, parent_sha, audit_sha, registry)
        actual, _ = read_zip(successor, successor_sha)
        expected = expected_successor(original, report, audit_sha)
        defects = manifest_defects(actual)
        if actual != expected:
            defects.append("CLOSEOUT_CONTENT_OR_HISTORICAL_LEDGER_DRIFT")
        if actual.get("stage1-identified-game-ledger.csv") != original.get("stage1-identified-game-ledger.csv"):
            defects.append("IDENTIFIED_GAME_LEDGER_DRIFT")
        if actual.get("stage1-season-census.csv") != original.get("stage1-season-census.csv"):
            defects.append("SEASON_CENSUS_DRIFT")
    except (OSError, ValueError, TypeError, KeyError, csv.Error, json.JSONDecodeError, zipfile.BadZipFile) as exc:
        return {"status": "FAIL", "defects": [str(exc)], "stage1_complete": False}
    return {
        "schema_version": 1,
        "status": VERIFIED if not defects else "FAIL",
        "defects": defects,
        "stage1_complete": not defects,
        "parent_checkpoint_sha256": parent_sha,
        "closeout_checkpoint_sha256": successor_sha,
        "audit_sha256": audit_sha,
        "school_key": report["school_key"],
        "aggregate_coverage": report["aggregate_coverage"],
        "accounting_contradictions": report["accounting_contradictions"],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    audit_p = sub.add_parser("audit")
    audit_p.add_argument("parent", type=Path)
    audit_p.add_argument("--expected-parent-sha256", required=True)
    audit_p.add_argument("--output", type=Path)
    close_p = sub.add_parser("closeout")
    close_p.add_argument("parent", type=Path)
    close_p.add_argument("audit", type=Path)
    close_p.add_argument("--expected-parent-sha256", required=True)
    close_p.add_argument("--expected-audit-sha256", required=True)
    close_p.add_argument("--output", type=Path, required=True)
    verify_p = sub.add_parser("verify-closeout")
    verify_p.add_argument("parent", type=Path)
    verify_p.add_argument("closeout", type=Path)
    verify_p.add_argument("audit", type=Path)
    verify_p.add_argument("--expected-parent-sha256", required=True)
    verify_p.add_argument("--expected-closeout-sha256", required=True)
    verify_p.add_argument("--expected-audit-sha256", required=True)
    verify_p.add_argument("--output", type=Path)
    args = parser.parse_args(argv)
    try:
        if args.command == "audit":
            report = audit_checkpoint(args.parent, expected_parent_sha256=args.expected_parent_sha256)
            ok = report["status"] == ELIGIBLE
        elif args.command == "closeout":
            report = closeout(args.parent, args.audit, args.output,
                              parent_sha=args.expected_parent_sha256,
                              audit_sha=args.expected_audit_sha256)
            ok = True
        else:
            report = verify_closeout(args.parent, args.closeout, args.audit,
                                     parent_sha=args.expected_parent_sha256,
                                     successor_sha=args.expected_closeout_sha256,
                                     audit_sha=args.expected_audit_sha256)
            ok = report["status"] == VERIFIED
    except (OSError, ValueError, TypeError, KeyError, csv.Error, json.JSONDecodeError, zipfile.BadZipFile) as exc:
        report = {"status": "FAIL", "defects": [str(exc)]}
        ok = False
    rendered = json_bytes(report)
    if getattr(args, "output", None) and args.command != "closeout":
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_bytes(rendered)
    print(rendered.decode("utf-8"), end="")
    return 0 if ok else 2


if __name__ == "__main__":
    sys.exit(main())
