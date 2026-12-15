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


def _receipt_display_reconstruction(root, school, initial, source_raw, receipt, notes, manifest):
    """Rebind the original receipt population through the exact display-only delta.

    A reachable historical source ledger is evidence only after its original
    receipt hashes (and, before publication, both frozen member hashes) match.
    No current row may supply its own original value or historical authority.
    """
    import subprocess
    from expansion_identity_dispositions import digest, validate_receipt_population
    from normalize_historical_opponent_displays import (
        authority_names_by_key, project_program_keys,
    )
    from build_site_data import normalized_name_signature, preferred_display_name

    def parse(raw):
        reader = csv.DictReader(io.StringIO(raw.decode("utf-8-sig"), newline=""))
        return list(reader.fieldnames or []), list(reader)

    def show(commit, path):
        cp = subprocess.run(["git", "-C", str(root), "show", commit + ":" + path],
                            capture_output=True, check=False)
        return cp.stdout if cp.returncode == 0 else None

    source_path = "schools/" + school + "/source-games.csv"
    opponent_path = "schools/" + school + "/opponents.csv"
    members = manifest.get("package_member_sha256", {})
    if manifest and any(not re.fullmatch(r"[0-9a-f]{64}", str(members.get(p, "")))
                        for p in ("source-games.csv", "opponents.csv")):
        raise ValueError("UNCERTAIN_INCEPTION_DISPLAY_FREEZE_HASH_MISSING")
    history = subprocess.run(
        ["git", "-C", str(root), "log", "--full-history", "--format=%H", "HEAD", "--", source_path],
        capture_output=True, check=False, text=True)
    if history.returncode != 0:
        raise ValueError("UNCERTAIN_INCEPTION_DISPLAY_ORIGINAL_UNAVAILABLE")
    original = None
    for commit in history.stdout.splitlines():
        if not re.fullmatch(r"[0-9a-f]{40}", commit):
            raise ValueError("UNCERTAIN_INCEPTION_DISPLAY_HISTORY_INVALID")
        old_raw = show(commit, source_path)
        if old_raw is None or (manifest and digest(old_raw) != members["source-games.csv"]):
            continue
        fields, rows = parse(old_raw)
        try:
            bindings = validate_receipt_population(receipt, school, rows, notes, exact=True)
        except ValueError:
            continue
        old_opponents = show(commit, opponent_path)
        if old_opponents is None or (manifest and digest(old_opponents) != members["opponents.csv"]):
            continue
        original = (old_raw, fields, rows, old_opponents, bindings)
        break
    if original is None:
        raise ValueError("UNCERTAIN_INCEPTION_DISPLAY_ORIGINAL_UNAVAILABLE")
    old_raw, fields, rows, old_opponents, bindings = original
    current_fields, _ = parse(source_raw)
    if (fields != current_fields or "normalized_opponent_name" not in fields
            or len(rows) != len(initial)):
        raise ValueError("UNCERTAIN_INCEPTION_DISPLAY_POPULATION_DRIFT")

    # Published coverage already permits subsequent inherited/top-level history.
    # Before publication the entire frozen ledger is protected, including inherited rows.
    start = 0 if manifest else receipt["counts"]["inherited_source_games"]
    changed_keys = set()
    for old, current in zip(rows[start:], initial[start:]):
        if old == current:
            continue
        if ({k: v for k, v in old.items() if k != "normalized_opponent_name"}
                != {k: v for k, v in current.items() if k != "normalized_opponent_name"}):
            raise ValueError("UNCERTAIN_INCEPTION_DISPLAY_NON_NAME_DRIFT")
        changed_keys.add(old["normalized_opponent_key"])
    if not changed_keys:
        raise ValueError("UNCERTAIN_INCEPTION_DISPLAY_NO_EXACT_DELTA")

    def names(raw):
        result = defaultdict(set)
        for row in parse(raw)[1]:
            key = row.get("canonical_opponent_key", "").strip()
            name = row.get("canonical_opponent_name", "").strip()
            if key and name:
                result[key].add(name)
        return result

    old_names = names(old_opponents)
    current_names = names((root / opponent_path).read_bytes())
    programs = project_program_keys(root)
    authority = authority_names_by_key(root, school, program_keys=programs)
    targets = {}
    for key in changed_keys:
        external = authority.get(key, set())
        signatures = {normalized_name_signature(n) for n in external if normalized_name_signature(n)}
        if key in programs or len(signatures) != 1 or len(current_names[key]) != 1 or not old_names[key]:
            raise ValueError("UNCERTAIN_INCEPTION_DISPLAY_AUTHORITY_DRIFT:" + key)
        target = next(iter(current_names[key]))
        signature = next(iter(signatures))
        if (target != preferred_display_name(external)
                or normalized_name_signature(target) != signature
                or not any(normalized_name_signature(n) != signature for n in old_names[key])):
            raise ValueError("UNCERTAIN_INCEPTION_DISPLAY_NOT_NORMALIZER_DELTA:" + key)
        targets[key] = target
    expected = [dict(row, normalized_opponent_name=targets[row["normalized_opponent_key"]])
                if row["normalized_opponent_key"] in targets else row for row in rows[start:]]
    if expected != initial[start:]:
        raise ValueError("UNCERTAIN_INCEPTION_DISPLAY_INCOMPLETE_OR_UNRELATED_DELTA")
    if manifest:
        # Match the permanent normalizer's exact serialization as well as all rows.
        stream = io.StringIO(newline="")
        writer = csv.DictWriter(stream, fieldnames=fields,
                                lineterminator="\r\n" if b"\r\n" in old_raw else "\n")
        writer.writeheader()
        writer.writerows(expected)
        encoding = "utf-8-sig" if old_raw.startswith(b"\xef\xbb\xbf") else "utf-8"
        if stream.getvalue().encode(encoding) != source_raw:
            raise ValueError("UNCERTAIN_INCEPTION_DISPLAY_SERIALIZATION_DRIFT")
    return bindings


def reconcile_identity_disposition_coverage(repo, school, notes, source_raw, sources,
                                            cutoff, *, assertion_rows=None, require_asserted=False):
    """Reconstruct the exact original evidence population, not competitive games.

    Before publication the independently verified Integration Freeze binds
    the receipt and exact package. After publication the durable notes
    receipt and existing assertions are retained authority, not a new
    admission mechanism. Later top-level additions cannot change the
    original admitted supplemental population.
    """
    from pathlib import Path
    from expansion_identity_dispositions import (
        RECEIPT_KIND, BLOCKED, DEFER, FROZEN_FIELDS, digest, notes_receipt,
        validate_receipt_population, unique_index,
    )
    root = Path(repo)
    receipt = notes_receipt(notes)
    manifest_path = root / ".onboarding" / school / "integration-freeze.json"
    manifest = json.loads(manifest_path.read_bytes()) if manifest_path.is_file() else {}
    frozen = manifest.get("owner_preintegration_correction")
    active = [r for r in sources if r["season_label"] <= cutoff]
    active_pairs = [(r["source_game_id"], r["season_label"]) for r in active]
    if receipt is None:
        if isinstance(frozen, dict) and frozen.get("kind") == RECEIPT_KIND:
            raise ValueError("UNCERTAIN_INCEPTION_MISSING_DISPOSITION_RECEIPT")
        return active_pairs, active_pairs, None
    if (receipt.get("schema_version") != 1 or receipt.get("kind") != RECEIPT_KIND
            or receipt.get("original_source_population_sha256") != receipt.get("effective_source_population_sha256")
            or any(not re.fullmatch(r"[0-9a-f]{64}", str(receipt.get(k, "")))
                   for k in ("artifact_sha256", "freeze_sha256", "original_source_population_sha256",
                             "admitted_source_population_sha256"))
            or any(not re.fullmatch(r"[0-9a-f]{40}", str(receipt.get(k, "")))
                   for k in ("approval_main_sha", "approval_checkpoint_commit", "approval_checkpoint_git_blob"))):
        raise ValueError("UNCERTAIN_INCEPTION_INVALID_DISPOSITION_AUTHORITY")
    counts = receipt["counts"]
    if (any(type(n) is not int or n < 0 for n in counts.values())
            or not counts["admitted_supplemental_claims"]):
        raise ValueError("UNCERTAIN_INCEPTION_INVALID_DISPOSITION_COUNTS")
    unique_index(sources, "source_game_id")
    if manifest:
        if (manifest.get("kind") != "ALL_HISTORY_EXPANSION_INTEGRATION_FREEZE"
                or manifest.get("status") != "INTEGRATION_FROZEN"
                or manifest.get("school_key") != school
                or manifest.get("release_authority") is not False
                or manifest.get("research_freeze_zip_sha256") != receipt["freeze_sha256"]
                or frozen != receipt
                or manifest.get("owner_preintegration_correction_sha256") != receipt["artifact_sha256"]
                or manifest.get("package_member_sha256", {}).get("source-notes.md") != digest(notes)):
            raise ValueError("UNCERTAIN_INCEPTION_DISPOSITION_FREEZE_MISMATCH")
        initial = sources
    else:
        inherited = [r for r in sources if r["season_label"] > cutoff]
        if len(inherited) < counts["inherited_source_games"]:
            raise ValueError("UNCERTAIN_INCEPTION_INHERITED_POPULATION_MISSING")
        initial = inherited[:counts["inherited_source_games"]] + active
    if manifest and manifest.get("package_member_sha256", {}).get("source-games.csv") != digest(source_raw):
        admitted, deferred = _receipt_display_reconstruction(
            root, school, initial, source_raw, receipt, notes, manifest)
    else:
        try:
            admitted, deferred = validate_receipt_population(receipt, school, initial, notes, exact=True)
        except ValueError:
            if manifest:
                raise
            admitted, deferred = _receipt_display_reconstruction(
                root, school, initial, source_raw, receipt, notes, manifest)
    if (len(active) != counts["admitted_supplemental_claims"]
            or not set(admitted) <= {sid for sid, _ in active_pairs}):
        raise ValueError("UNCERTAIN_INCEPTION_ADMITTED_COVERAGE_MISMATCH")
    original_pairs = list(active_pairs)
    for sid, claim in deferred.items():
        row = claim["immutable_frozen_source_row"]
        evidence = claim["approved_evidence"]
        original_census = claim["original_identity_census_row"]
        if (row["season_label"] > cutoff or evidence.get("source_game_id") != sid
                or evidence.get("season") != row["season_label"]
                or evidence.get("opponent") != row.get("normalized_opponent_key")
                or evidence.get("disposition") != DEFER
                or evidence.get("approved_canonical_game_id") is not None
                or evidence.get("historical_field_changes") != []
                or evidence.get("frozen") != {k: row.get(f, "") for k, f in FROZEN_FIELDS.items()}
                or evidence.get("verified_stage1_row") != original_census
                or original_census.get("source_game_id") != sid
                or original_census.get("classification") != BLOCKED):
            raise ValueError("UNCERTAIN_INCEPTION_UNAUTHORIZED_DEFERRED_CLAIM:" + sid)
        original_pairs.append((sid, row["season_label"]))
    if assertion_rows is None:
        from game_assertion_store import read_game_assertions
        _, assertion_rows = read_game_assertions(root)
    reciprocal_keys = {(b["opponent_key"], b["reciprocal_source_game_id"]) for b in admitted.values()}
    index = defaultdict(list)
    for assertion in assertion_rows:
        key = (assertion.get("source_program_key"), assertion.get("source_game_id"))
        if key[0] == school or key in reciprocal_keys:
            index[key].append(assertion)
    if any(index[(school, sid)] for sid in deferred):
        raise ValueError("UNCERTAIN_INCEPTION_DEFERRED_CLAIM_ASSERTED")
    if not manifest or require_asserted:
        # Published notes alone cannot authorize a new assertion. Every
        # admitted supplemental row must already have its own assertion.
        if require_asserted:
            # The post-write transaction must contain exactly the admitted
            # supplemental assertion population, not merely a subset.
            actual = Counter((a.get("source_game_id"), a.get("season_label"))
                             for a in assertion_rows
                             if a.get("source_program_key") == school
                             and str(a.get("season_label", "")) <= cutoff)
            if actual != Counter(active_pairs):
                raise ValueError("UNCERTAIN_INCEPTION_POST_INGESTION_ASSERTION_POPULATION_MISMATCH")
        asserted = []
        for sid, season in active_pairs:
            hits = index[(school, sid)]
            if (len(hits) != 1 or hits[0].get("season_label") != season
                    or not hits[0].get("canonical_game_id")):
                raise ValueError("UNCERTAIN_INCEPTION_UNAUTHENTICATED_PUBLISHED_ADMISSION:" + sid)
            asserted.append(hits[0]["canonical_game_id"])
        if len(set(asserted)) != len(asserted):
            raise ValueError("UNCERTAIN_INCEPTION_DUPLICATE_PUBLISHED_CANONICAL")
        for sid, binding in admitted.items():
            hits = index[(binding["opponent_key"], binding["reciprocal_source_game_id"])]
            if (index[(school, sid)][0]["canonical_game_id"] != binding["canonical_game_id"]
                    or len(hits) != 1
                    or hits[0].get("canonical_game_id") != binding["canonical_game_id"]
                    or hits[0].get("assertion_id") != binding["reciprocal_assertion_id"]
                    or hits[0].get("season_label") != binding["season_label"]
                    or hits[0].get("normalized_opponent_key") != school):
                raise ValueError("UNCERTAIN_INCEPTION_PUBLISHED_RECIPROCAL_BINDING_DRIFT:" + sid)
    if len(original_pairs) != counts["original_supplemental_claims"]:
        raise ValueError("UNCERTAIN_INCEPTION_ORIGINAL_CLAIM_COUNT_MISMATCH")
    return original_pairs, active_pairs, receipt


def pending_coverage_projection_matches(repo, school, program, document, proof, *,
                                        assertion_rows=None, post_ingestion=False):
    """Permit only the exact predecessor JSON at an explicit transaction boundary.

    Normal validation requires equality after supplemental ingestion. Only the
    sealed ingestion subprocess can request the post-write/pre-build boundary;
    that boundary also proves every admitted assertion and reciprocal binding.
    Final gates never request it.
    """
    from pathlib import Path
    import subprocess
    from expansion_identity_dispositions import canonical_bytes, digest, notes_receipt
    root = Path(repo)
    manifest_path = root / ".onboarding" / school / "integration-freeze.json"
    if not manifest_path.is_file() or not proof.get("identity_disposition_receipt_sha256"):
        return False
    manifest = json.loads(manifest_path.read_bytes())
    notes = (root / "schools" / school / "source-notes.md").read_bytes()
    receipt = notes_receipt(notes)
    if (receipt is None or digest(canonical_bytes(receipt)) != proof["identity_disposition_receipt_sha256"]
            or manifest.get("owner_preintegration_correction") != receipt
            or manifest.get("frozen_program_projection") != program
            or manifest.get("scope_mutation_authorized") is not False
            or "institutional_coverage_uncertainty" in document
            or document.get("program", {}).get("history_coverage_status") != "LEGACY_TOP_LEVEL_ONLY"):
        return False
    cutoff = proof["supplemental_cutoff"]
    with (root / "schools" / school / "source-games.csv").open(encoding="utf-8-sig", newline="") as f:
        supplemental = {r["source_game_id"] for r in csv.DictReader(f)
                        if r["season_label"] <= cutoff}
    if assertion_rows is None:
        from game_assertion_store import read_game_assertions
        _, assertion_rows = read_game_assertions(root)
    if post_ingestion:
        source_raw = (root / "schools" / school / "source-games.csv").read_bytes()
        sources = list(csv.DictReader(io.StringIO(source_raw.decode("utf-8-sig"), newline="")))
        try:
            reconcile_identity_disposition_coverage(
                root, school, notes, source_raw, sources, cutoff,
                assertion_rows=assertion_rows, require_asserted=True)
        except ValueError:
            return False
    elif any(a.get("source_program_key") == school and a.get("source_game_id") in supplemental
             for a in assertion_rows):
        return False
    base = manifest.get("protected_main_sha", "")
    if not re.fullmatch(r"[0-9a-f]{40}", base):
        return False
    relative = "site/data/teams/" + school + ".json"
    cp = subprocess.run(["git", "-C", str(root), "show", base + ":" + relative],
                        capture_output=True, check=False)
    if cp.returncode != 0:
        return False
    return ((root / relative).read_bytes() == cp.stdout
            and json.loads(cp.stdout) == document)


# Owner-approved reciprocal-only publication accounting, Texas State Stage 2
# checkpoint 1039. Exact candidate diagnostic: run 49623984575, artifact
# 16919876631, ZIP SHA-256 e7e3f37a89d646c385916288877124ae0069973ab1559d0a5806709cbbcbd4b6.
# This registry adds no institutional claim or canonical admission. The receipt
# remains immutable, including all four deferred claims and five candidate IDs.
# Tuple: season, canonical ID, opponent, date, target score, opponent score,
# target result, reciprocal source ID, reciprocal assertion ID.
RECIPROCAL_PUBLICATION_AUTHORITY = {
    "texas-state": {
        "coverage_payload_sha256": "eccb9206e0d17571cfbba47b758ccdace9219160ba76bfe517ad772c5d89842c",
        "identity_disposition_receipt_sha256": "75f9579aaa40c9056252a48ead8f08a6c5aafc7118f077c2245766568877757f",
        "games": (
            ("1919-1920", "CBBG-0058821", "texas", "1920-01-10", 11, 31, "L", "TEXRAW-00154", "ASRT-TEXAS-TEXRAW-00154"),
            ("1919-1920", "CBBG-0099104", "baylor", None, 28, 49, "L", "BAYRAW-00185", "ASRT-BAYLOR-BAYRAW-00185"),
            ("1919-1920", "CBBG-0225408", "rice", "1920-01-02", 6, 33, "L", "rice-1919-20-001", "ASRT-RICE-rice-1919-20-001"),
            ("1919-1920", "CBBG-0225410", "rice", "1920-02-05", 6, 36, "L", "rice-1919-20-007", "ASRT-RICE-rice-1919-20-007"),
            ("1919-1920", "CBBG-0225411", "rice", "1920-02-06", 13, 30, "L", "rice-1919-20-008", "ASRT-RICE-rice-1919-20-008"),
            ("1921-1922", "CBBG-0228584", "north-texas", "1922-01-20", 8, 48, "L", "UNT-1921-22-004", "ASRT-NORTH-TEXAS-UNT-1921-22-004"),
            ("1921-1922", "CBBG-0228591", "north-texas", None, 12, 50, "L", "UNT-1921-22-011", "ASRT-NORTH-TEXAS-UNT-1921-22-011"),
            ("1921-1922", "CBBG-0228592", "north-texas", None, 16, 46, "L", "UNT-1921-22-012", "ASRT-NORTH-TEXAS-UNT-1921-22-012"),
            ("1928-1929", "CBBG-0228694", "north-texas", None, 21, 29, "L", "UNT-1928-29-013", "ASRT-NORTH-TEXAS-UNT-1928-29-013"),
            ("1928-1929", "CBBG-0228695", "north-texas", None, 18, 25, "L", "UNT-1928-29-014", "ASRT-NORTH-TEXAS-UNT-1928-29-014"),
            ("1930-1931", "CBBG-0228734", "north-texas", None, 31, 16, "W", "UNT-1930-31-021", "ASRT-NORTH-TEXAS-UNT-1930-31-021"),
        ),
    },
}


def bind_reciprocal_publication_accounting(school, proof, assertion_rows):
    """Keep institutional coverage immutable; bind the exact canonical extension."""
    case = RECIPROCAL_PUBLICATION_AUTHORITY.get(school)
    if case is None:
        return proof
    from expansion_identity_dispositions import canonical_bytes, digest
    for key in ("coverage_payload_sha256", "identity_disposition_receipt_sha256"):
        if proof.get(key) != case[key]:
            raise ValueError("UNCERTAIN_INCEPTION_RECIPROCAL_AUTHORITY_MISMATCH:" + key)
    by_season = defaultdict(list)
    by_game = defaultdict(list)
    by_source = defaultdict(list)
    ids = {row[1] for row in case["games"]}
    sources = {(row[2], row[7]) for row in case["games"]}
    if len(ids) != len(case["games"]) or len(sources) != len(ids):
        raise ValueError("UNCERTAIN_INCEPTION_DUPLICATE_RECIPROCAL_AUTHORITY")
    for row in assertion_rows:
        if row.get("canonical_game_id") in ids:
            by_game[row["canonical_game_id"]].append(row)
        key = (row.get("source_program_key"), row.get("source_game_id"))
        if key in sources:
            by_source[key].append(row)
    for season, gid, opponent, _, _, _, _, source_id, assertion_id in case["games"]:
        links = by_source[(opponent, source_id)]
        if (len(links) != 1 or by_game[gid] != links
                or links[0].get("canonical_game_id") != gid
                or links[0].get("assertion_id") != assertion_id
                or links[0].get("season_label") != season
                or links[0].get("normalized_opponent_key") != school):
            raise ValueError("UNCERTAIN_INCEPTION_RECIPROCAL_BINDING_MISMATCH:" + gid)
        by_season[season].append(gid)
    positions = proof["season_positions"]
    active = {p["season_label"] for p in positions if p["activity_disposition"] == ACTIVE}
    if not set(by_season) <= active:
        raise ValueError("UNCERTAIN_INCEPTION_RECIPROCAL_NONACTIVE_SEASON")
    return {
        **proof,
        "reciprocal_publication_authority_sha256": digest(canonical_bytes(case)),
        "reciprocal_only_game_count": len(ids),
        "canonical_publication_game_count": proof["identified_game_count"] + len(ids),
        "season_positions": [
            {**p, "reciprocal_only_game_count": len(by_season[p["season_label"]]),
             "reciprocal_only_canonical_game_ids": sorted(by_season[p["season_label"]]),
             "canonical_publication_game_count": p["identified_game_count"] + len(by_season[p["season_label"]])}
            for p in positions
        ],
    }


def require_uncertain_publication_game_counts(program_key, positions, seasons, assertion_rows):
    """Prove exact publication population; report every unauthorized mismatch.

    The registered extension is an exact union of target-asserted identities
    and the owner-approved reciprocal-only identities, never a count tolerance.
    Other registered coverage retains the existing strict count equality.
    """
    mismatches = []
    case = RECIPROCAL_PUBLICATION_AUTHORITY.get(program_key)
    registered = case is not None and any("canonical_publication_game_count" in p for p in positions)
    target_by_season = defaultdict(list)
    if registered:
        for row in assertion_rows:
            if row.get("source_program_key") == program_key:
                target_by_season[row.get("season_label")].append(row)
        approved = {row[1]: row for row in case["games"]}
        by_season = defaultdict(set)
        for row in case["games"]:
            by_season[row[0]].add(row[1])
    for position in positions:
        season = position["season_label"]
        games = seasons.get(season, [])
        expected = position["identified_game_count"]
        ids = {g["canonical_game_id"] for g in games}
        valid = len(games) == expected
        if registered:
            extra_ids = by_season[season]
            target = target_by_season[season]
            target_ids = {row.get("canonical_game_id") for row in target}
            source_ids = {row.get("source_game_id") for row in target}
            count = expected + len(extra_ids)
            valid = (
                position.get("canonical_publication_game_count") == count
                and position.get("reciprocal_only_canonical_game_ids") == sorted(extra_ids)
                and position.get("reciprocal_only_game_count") == len(extra_ids)
                and len(target) == len(target_ids) == len(source_ids) == expected
                and all(target_ids) and all(source_ids)
                and not target_ids & extra_ids
                and len(games) == len(ids) == count
                and ids == target_ids | extra_ids
                and all(
                    (g.get("opponent_key"), g.get("game_date"), g.get("team_score"),
                     g.get("opponent_score"), g.get("result")) == approved[g["canonical_game_id"]][2:7]
                    for g in games if g["canonical_game_id"] in extra_ids
                )
            )
            expected = count
        if valid:
            continue
        mismatches.append((season, expected, games, ids))
    if not mismatches:
        return
    affected_ids = set().union(*(ids for _, _, _, ids in mismatches))
    linked = defaultdict(list)
    target_by_season = defaultdict(list)
    mismatch_seasons = {season for season, _, _, _ in mismatches}
    for row in assertion_rows:
        if row.get("canonical_game_id") in affected_ids:
            linked[row["canonical_game_id"]].append(row)
        if (row.get("source_program_key") == program_key
                and row.get("season_label") in mismatch_seasons):
            target_by_season[row["season_label"]].append(row)
    census = []
    for season, expected, games, ids in mismatches:
        target = target_by_season[season]
        target_ids = {row.get("canonical_game_id") for row in target}
        extras = []
        for game in games:
            gid = game["canonical_game_id"]
            if gid in target_ids:
                continue
            extras.append({
                "canonical_game_id": gid,
                "opponent_key": game.get("opponent_key"),
                "game_date": game.get("game_date"),
                "team_score": game.get("team_score"),
                "opponent_score": game.get("opponent_score"),
                "result": game.get("result"),
                "assertions": sorted(
                    [[row.get("source_program_key", ""), row.get("source_game_id", ""),
                      row.get("assertion_id", ""), row.get("season_label", "")]
                     for row in linked[gid]]),
            })
        census.append({
            "season_label": season, "expected": expected, "actual": len(games),
            "target_assertion_count": len(target), "target_canonical_count": len(target_ids),
            "target_ids_absent_from_publication": sorted(target_ids - ids),
            "unmatched_publication_games": sorted(extras, key=lambda g: g["canonical_game_id"]),
        })
    raise ValueError("UNCERTAIN_INCEPTION_PUBLICATION_GAME_COUNT_MISMATCH:"
                     + mismatches[0][0] + "\n" + json.dumps(census, sort_keys=True))


def verify_published_coverage(repo, school: str, *, required: bool = False,
                              assertion_rows=None, require_asserted=False) -> dict | None:
    """Rebind original coverage evidence, then project only admitted claims."""
    from pathlib import Path
    from expansion_identity_dispositions import canonical_bytes, digest
    package = Path(repo) / "schools" / school
    notes_raw = (package / "source-notes.md").read_bytes()
    notes = notes_raw.decode("utf-8")
    raw = extract_coverage_block(notes)
    case = registered_coverage_case(repo, school)
    if raw is None and not required:
        return None
    if raw is None or case is None:
        raise ValueError("UNCERTAIN_INCEPTION_PUBLICATION_AUTHORITY_MISSING")
    a = case["uncertain_inception_coverage"]
    source_raw = (package / "source-games.csv").read_bytes()
    sources = list(csv.DictReader(io.StringIO(source_raw.decode("utf-8-sig"), newline="")))
    # Only the exact registered reciprocal-publication extension requires the
    # assertion store unconditionally. Preserve the ordinary no-receipt path,
    # including synthetic and Research-phase repositories without assertions.
    if assertion_rows is None and school in RECIPROCAL_PUBLICATION_AUTHORITY:
        from game_assertion_store import read_game_assertions
        _, assertion_rows = read_game_assertions(repo)
    original_pairs, admitted_pairs, receipt = reconcile_identity_disposition_coverage(
        repo, school, notes_raw, source_raw, sources, a["supplemental_cutoff"],
        assertion_rows=assertion_rows,
        require_asserted=require_asserted and school in RECIPROCAL_PUBLICATION_AUTHORITY)
    proof = validate_registered_coverage(raw, case=case, school=school,
        base=case["research_base_sha"], identified_games=original_pairs)
    validate_composed_notes(notes, case=case, coverage=raw)
    p = json.loads(raw)
    admitted_counts = Counter(s for _, s in admitted_pairs)
    if receipt is not None:
        if proof["identified_game_count"] != receipt["counts"]["original_supplemental_claims"]:
            raise ValueError("UNCERTAIN_INCEPTION_REGISTERED_CLAIM_COUNT_MISMATCH")
        proof = {**proof,
                 "original_identified_game_count": proof["identified_game_count"],
                 "identified_game_count": len(admitted_pairs),
                 "deferred_evidence_claim_count": receipt["counts"]["deferred_claims"],
                 "identity_disposition_receipt_sha256": digest(canonical_bytes(receipt))}
    projection = {**proof, "season_positions": [
        {"season_label": r["season_label"], "activity_disposition": r["activity_disposition"],
         "competitive_game_count": r["competitive_game_count"],
         "identified_game_count": admitted_counts[r["season_label"]],
         **({"original_identified_game_count": len(r["observed_identified_game_ids"]),
             "deferred_evidence_claim_count": len(r["observed_identified_game_ids"]) - admitted_counts[r["season_label"]]}
            if receipt is not None else {})}
        for r in p["season_positions"]]}
    return bind_reciprocal_publication_accounting(school, projection, assertion_rows)
