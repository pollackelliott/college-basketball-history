"""Evidence-bound known-result partial scores; no score inference.

The registered legacy locator population was already authenticated by the
immutable Gonzaga Research Freeze 0133 and its independent Stage 7 proof.
Control Center authorized its downstream representation at recovery 0002.
This is not a general incomplete-score exception. A new evidence population
requires its own accepted, exact authority. Ordinary identity/owner gates
remain unchanged.
"""
from __future__ import annotations

import csv
import hashlib
import json
import re
from collections import defaultdict
from pathlib import Path

LEDGER_HEADING = "## Authenticated legacy source-locator evidence"
# The exact existing Freeze evidence block, not a new historical registry.
LEDGER_BINDINGS = {
    "gonzaga": (
        "5d75bb6226d9a597f106d24270bc709eff3f22583ca862aadd011c3bb421db94",
        "197932b06b5b3bfa776045945146e277d544a16b",
        "dea45f07b20d9654ae0346e0ab5a294fc0d3ebd2",
        "39fe3a5e923b8e6580d7ae6321fec06e12b3368246d2ea75163a3bd403d67a52",
        568,
    ),
}
# Exact accepted identity, date precision, two score components, independent
# played result, and original frozen row digest. The complete source evidence
# remains in the original Freeze and authenticated locator ledger.
SCORE_BINDINGS = {
    ("gonzaga", "GONZAGA-EXP-SF4752-013"): (
        "1949-1950", "", "whitman", "65", "", "W", "9994855b0e4b22e94f908cf574062409aa69b65d16ae8eb7639cea35a9ca27ae",
    ),
    ("gonzaga", "GONZAGA-EXP-SF4752-032"): (
        "1951-1952", "1952-01-14", "eastern-oregon", "90", "", "W", "bcfc20e5ec4ca077842cb422338cd7d9ee67d2b0effef186935ad0d872b2795a",
    ),
    ("gonzaga", "GONZAGA-EXP-SF4147-011"): (
        "1943-1944", "1944-02-06", "albina-shipyards", "", "47", "W", "6a40359e048c65116e08beb499bfea2c09ead5f8107321f1c6ed3c6494f26654",
    ),
    ("gonzaga", "GONZAGA-EXP-NW5558-004"): (
        "1955-1956", "1956-03-03", "pacific-lutheran", "", "80", "L", "168cb2ceb4f70a72558f3812db901bcf56d8ef987292b3671e4a22dc14ad7738",
    ),
    ("gonzaga", "GONZAGA-EXP-PLU-195657-001"): (
        "1956-1957", "1957-03-04", "pacific-lutheran", "68", "", "L", "8f4160c4352d2abe92e13699278f093cb95678d59ce2f560406b9654606b0b16",
    ),
    ("gonzaga", "GONZAGA-EXP-OWNER-194243-002"): (
        "1942-1943", "1943-02-22", "whitman", "", "48", "W", "d4e94b5b72f5fa16fa006c3c6c772ad164bef827c82a08a43621e7038c2bcf93",
    ),
    ("gonzaga", "GONZAGA-EXP-OWNER-193738-001"): (
        "1937-1938", "1937-12-13", "whitman", "", "38", "W", "b23acb968b3abd6aa9670d22af919a778ccaea5d69687cdc0b80c2092e08a5d7",
    ),
    ("gonzaga", "GONZAGA-EXP-OWNER-193738-002"): (
        "1937-1938", "1937-12-14", "whitman", "", "53", "L", "55b12930e1424301b53a209a8cbdbbdb2af5ba486f5f1f131418554f1ced5ce4",
    ),
    ("gonzaga", "GONZAGA-EXP-OWNER-193738-003"): (
        "1937-1938", "1938-01-07", "whitman", "27", "", "L", "e71711c8b126b8a1b54ee73d2b1acfc18c77a245dadef41ff37f7eae3e627da7",
    ),
}
# Direct-outcome evidence independently accepted in Texas State Research Freeze
# 0075 (d0d9a76e747256d00ddca794a03da2f5ba88f82b). This is a separate exact
# evidence representation, not a relaxation of legacy locator requirements.
DIRECT_EVIDENCE_HEADING = "## Known-result partial-score evidence"
DIRECT_EVIDENCE_BINDINGS = {
    "texas-state": ("426b84dc73ff89baff9d3be8994e0d2d512ab085bd4243b3fdbc4df9c0e60c53",
                    "439193f4434d276d553b60fdd0c55c9b4da32a4e", 2),
}
DIRECT_SCORE_BINDINGS = {
    ("texas-state", "TXST-EXP-S1-001461"): (
        "1917-1918", "", "southwestern-texas", "14", "", "L",
        "Houston Post, 1918-01-23, p.2",
        "The Southwestern basket ball team defeated Southwest Texas normal of San Marcos by a score of 3-1 to 14.",
        "Southwestern",
    ),
    ("texas-state", "TXST-EXP-S1-001462"): (
        "1919-1920", "", "sam-houston", "6", "", "L",
        "Sam Houston 2025 record book, printed p.30",
        "SOUTHWEST TEXAS W 29-6",
        "SOUTHWEST TEXAS (reciprocal opponent: Sam Houston)",
    ),
}

PROJECTION_FIELDS = ("season_label", "game_date", "normalized_opponent_key",
                     "team_score", "opponent_score", "played_result")
AUTHORITY_FIELDS = ("source_program_key", "source_game_id", *PROJECTION_FIELDS,
                    "source_page", "raw_text", "normalization_status",
                    "administrative_status")


# Exact reviewed Stage 4 package authority carried by verified Boise Freeze 0102
# bbfc1ce99adef2bc1e6e9c629cea7fe166e0cddd, ZIP sha256
# 58c55042fa7fe9c891fa4c0326aa36e18c3d22b49d3940bd536aa962c29e3108.
# The frozen supplemental notes member and literal score projection are
# authenticated independently; no new score or outcome is inferred.
REVIEWED_PACKAGE_MARKER = "## Accepted supplemental All-History expansion"
REVIEWED_PACKAGE_NOTES = {
    "boise-state": (1024, "1ffad5606376e8fc5ec0d0b08ae90a95c43517a45cd899d83d1ba3d4d5f2ae80"),
}
REVIEWED_PACKAGE_SCORES = {
    ("boise-state", "BOISE-EXP-S1-ORE-1949-004"): (
        "1949-1950", "1950-01-17", "eastern-oregon", "", "34", "W",
        "La Grande Evening Observer, Jan. 20, 1950 p.8",
        "Two Eastern Oregon defeats at Boise this week; Tuesday Mountaineers scored only 34 points",
        "Eastern Oregon College",
    ),
}


def reviewed_package_notes_present(repo, school):
    path = Path(repo) / "schools" / school / "notes.md"
    return path.is_file() and REVIEWED_PACKAGE_MARKER in path.read_text(encoding="utf-8").splitlines()


def verify_reviewed_package_notes(repo, school):
    size, digest = REVIEWED_PACKAGE_NOTES[school]
    raw = (Path(repo) / "schools" / school / "notes.md").read_bytes()
    marker = ("\n" + REVIEWED_PACKAGE_MARKER + "\n\n").encode()
    if raw.count(marker) != 1:
        raise ValueError("reviewed partial-score package marker missing or duplicated")
    member = raw.split(marker, 1)[1][:size]
    if hashlib.sha256(member).hexdigest() != digest:
        raise ValueError("reviewed partial-score package notes digest mismatch")


def accepted_reviewed_package_source(row, school):
    binding = REVIEWED_PACKAGE_SCORES.get((school, row.get("source_game_id")))
    return (
        binding is not None and row.get("source_program_key") == school
        and tuple(row.get(k) for k in DIRECT_SOURCE_FIELDS) == binding
        and partial(row)
        and re.fullmatch(r"[0-9]+", row.get("team_score") or row.get("opponent_score") or "") is not None
        and row.get("played_result") in {"W", "L"}
        and row.get("normalization_status") == "RESEARCH_ACCEPTED"
        and row.get("administrative_status", "") == ""
    )


def partial(row, fields=("team_score", "opponent_score")):
    return bool(row.get(fields[0], "").strip()) != bool(row.get(fields[1], "").strip())


def ledger_rows(repo, school):
    """Require the exact previously accepted evidence block on every use."""
    digest, commit, blob, ledger_digest, count = LEDGER_BINDINGS[school]
    lines = (Path(repo) / "schools" / school / "source-notes.md").read_text(
        encoding="utf-8").splitlines()
    matches = [i for i, line in enumerate(lines) if line == LEDGER_HEADING]
    if len(matches) != 1:
        raise ValueError("partial-score evidence heading missing or duplicated")
    i = matches[0]
    if lines[i+1:i+3] != ["", "```json"] or i+4 >= len(lines) or lines[i+4] != "```":
        raise ValueError("partial-score evidence block invalid")
    raw = (lines[i+3] + "\n").encode("utf-8")
    if hashlib.sha256(raw).hexdigest() != digest:
        raise ValueError("partial-score evidence block digest mismatch")
    evidence = json.loads(raw)
    if (evidence.get("ledger_commit"), evidence.get("ledger_git_blob"),
            evidence.get("ledger_sha256")) != (commit, blob, ledger_digest):
        raise ValueError("partial-score ledger provenance mismatch")
    rows = evidence["rows"]
    index = {row["source_game_id"]: row for row in rows}
    if len(rows) != count or len(index) != count:
        raise ValueError("partial-score evidence population mismatch")
    return index


DIRECT_SOURCE_FIELDS = (*PROJECTION_FIELDS, "source_page", "raw_text", "source_opponent_label")


def direct_evidence_rows(repo, school):
    digest, research_base, count = DIRECT_EVIDENCE_BINDINGS[school]
    lines = (Path(repo) / "schools" / school / "source-notes.md").read_text(
        encoding="utf-8").splitlines()
    headings = [i for i, line in enumerate(lines) if line == DIRECT_EVIDENCE_HEADING]
    if len(headings) != 1:
        raise ValueError("direct partial-score evidence heading missing or duplicated")
    start = headings[0] + 1
    end = next((i for i in range(start, len(lines)) if lines[i].startswith("## ")), len(lines))
    section = lines[start:end]
    if section.count("- Evidence member SHA-256: " + digest) != 1 or section.count("```json") != 1:
        raise ValueError("direct partial-score evidence provenance missing or duplicated")
    opening = section.index("```json")
    closing = section.index("```", opening + 1)
    raw = ("\n".join(section[opening+1:closing]) + "\n").encode("utf-8")
    if hashlib.sha256(raw).hexdigest() != digest:
        raise ValueError("direct partial-score evidence member digest mismatch")
    evidence = json.loads(raw)
    if (evidence.get("schema_version") != 1 or evidence.get("school_key") != school
            or evidence.get("research_base_sha") != research_base):
        raise ValueError("direct partial-score provenance mismatch")
    rows = evidence["games"]
    index = {row["research_game_id"]: row for row in rows}
    expected = {sid for owner, sid in DIRECT_SCORE_BINDINGS if owner == school}
    if len(rows) != count or len(index) != count or set(index) != expected:
        raise ValueError("direct partial-score evidence population mismatch")
    return index


def accepted_direct_source(row, school, index):
    key = (school, row.get("source_game_id"))
    binding = DIRECT_SCORE_BINDINGS.get(key)
    record = index.get(key[1], {})
    return (
        binding is not None and row.get("source_program_key") == school
        and tuple(row.get(k) for k in DIRECT_SOURCE_FIELDS) == binding
        and partial(row)
        and re.fullmatch(r"[0-9]+", row.get("team_score") or row.get("opponent_score") or "") is not None
        and row.get("played_result") in {"W", "L"}
        and row.get("normalization_status") == "RESEARCH_ACCEPTED"
        and row.get("administrative_status", "") == ""
        and record.get("evidence_kind") == "DIRECT_OUTCOME_STATEMENT"
        and record.get("competitive_inclusion") is True
        and record.get("aggregate_result_allocation_used") is False
        and record.get("season") == row.get("season_label")
        and record.get("result") == row.get("played_result")
        and record.get("team_score") == row.get("team_score")
        and record.get("opponent_score") == row.get("opponent_score")
        and record.get("missing_field") == ("team_score" if not row.get("team_score") else "opponent_score")
        and record.get("literal_source_row") == row.get("raw_text")
        and bool(record.get("source_citation", "").strip())
        and bool(record.get("direct_outcome_excerpt", "").strip())
        and bool(record.get("outcome_adjudication", "").strip())
    )


def accepted_source(row, school, index):
    if (school, row.get("source_game_id")) in REVIEWED_PACKAGE_SCORES:
        return accepted_reviewed_package_source(row, school)
    if (school, row.get("source_game_id")) in DIRECT_SCORE_BINDINGS:
        return accepted_direct_source(row, school, index)
    key = (school, row.get("source_game_id"))
    binding = SCORE_BINDINGS.get(key)
    if binding is None or row.get("source_program_key") != school:
        return False
    expected = binding[:-1]
    record = index.get(key[1], {})
    return (
        tuple(row.get(k) for k in PROJECTION_FIELDS) == expected
        and partial(row)
        and re.fullmatch(r"[0-9]+", row.get("team_score") or row.get("opponent_score") or "") is not None
        and row.get("played_result") in {"W", "L"}
        and row.get("normalization_status") == "RESEARCH_ACCEPTED"
        and row.get("administrative_status", "") == ""
        and row.get("raw_text") == ""
        and record.get("representation") == "LEGACY_SOURCE_LOCATOR"
        and bool(record.get("source", "").strip())
        and bool(record.get("locator", "").strip())
        and record.get("locator") == row.get("source_page")
        and record.get("source_row_sha256") == binding[-1]
    )


def source_score_authority(repo, school, rows):
    """Return exact authorized sources and blocking errors, without edits.

    Check registered IDs even if a score was changed to both blank or filled.
    Other complete/both-blank rows retain their existing validation rules.
    """
    relevant = [row for row in rows if partial(row) or
                (school, row.get("source_game_id")) in SCORE_BINDINGS or
                (school, row.get("source_game_id")) in DIRECT_SCORE_BINDINGS or
                (school, row.get("source_game_id")) in REVIEWED_PACKAGE_SCORES]
    try:
        reviewed_present = (school in REVIEWED_PACKAGE_NOTES and
                            (bool(relevant) or reviewed_package_notes_present(repo, school)))
        if reviewed_present:
            verify_reviewed_package_notes(repo, school)
        direct_notes = Path(repo) / "schools" / school / "source-notes.md"
        direct_present = (school in DIRECT_EVIDENCE_BINDINGS and
                          (bool(relevant) or (direct_notes.is_file() and
                           DIRECT_EVIDENCE_HEADING in direct_notes.read_text(encoding="utf-8").splitlines())))
        if not relevant and not direct_present and not reviewed_present:
            return {}, []
        if direct_present:
            index = direct_evidence_rows(repo, school)
        else:
            index = ledger_rows(repo, school) if school in LEDGER_BINDINGS else {}
    except (OSError, ValueError, KeyError, TypeError) as exc:
        return {}, [f"{school}: invalid partial-score authority: {exc}"]
    accepted, errors = {}, []
    seen = set()
    for row in relevant:
        sid = row.get("source_game_id", "")
        if sid in seen or not accepted_source(row, school, index):
            errors.append(f"{sid}: only one score is populated or registered partial-score authority changed")
        else:
            accepted[sid] = row
        seen.add(sid)
    if direct_present:
        missing = set(index) - seen
        errors.extend(f"{sid}: missing registered direct partial-score source" for sid in sorted(missing))
    if reviewed_present:
        missing = {sid for owner, sid in REVIEWED_PACKAGE_SCORES if owner == school} - seen
        errors.extend(f"{sid}: missing registered reviewed partial-score source" for sid in sorted(missing))
    return accepted, errors


def oriented_projection(source):
    school, opp = source["source_program_key"], source["normalized_opponent_key"]
    a, b = sorted((school, opp))
    scores = (source["team_score"], source["opponent_score"])
    if a != school:
        scores = scores[::-1]
    return {"team_a_key": a, "team_b_key": b, "team_a_score": scores[0],
            "team_b_score": scores[1], "season_label": source["season_label"],
            "result_winner_team_key": school if source["played_result"] == "W" else opp}


def canonical_agrees(game, source):
    projection = oriented_projection(source)
    return (all(game.get(k) == v for k, v in projection.items())
            and (not source["game_date"] or game.get("game_date") == source["game_date"]))


def canonical_score_errors(repo, games, assertions):
    """Require a unique linked, authenticated source for every partial game.

    Conversely, never drop or complete an authorized partial score on a
    linked canonical game without newly established historical authority.
    """
    by_game = defaultdict(list)
    by_source = defaultdict(list)
    for assertion in assertions:
        pair = (assertion.get("source_program_key"), assertion.get("source_game_id"))
        by_source[pair].append(assertion)
        by_game[assertion.get("canonical_game_id")].append(assertion)
    canonical = {g.get("canonical_game_id"): g for g in games}
    approved, errors = {}, []
    for school in sorted(set(LEDGER_BINDINGS) | set(DIRECT_EVIDENCE_BINDINGS) | set(REVIEWED_PACKAGE_NOTES)):
        path = Path(repo) / "schools" / school / "source-games.csv"
        if not path.is_file():
            continue
        with path.open(encoding="utf-8", newline="") as handle:
            sources = list(csv.DictReader(handle))
        accepted, issues = source_score_authority(repo, school, sources)
        errors.extend(issues)
        approved.update({(school, sid): row for sid, row in accepted.items()})
    supported = defaultdict(list)
    for pair in set(SCORE_BINDINGS) | set(DIRECT_SCORE_BINDINGS) | set(REVIEWED_PACKAGE_SCORES):
        linked = by_source.get(pair, [])
        if not linked:
            continue  # Phase 0 is not canonical admission.
        source = approved.get(pair)
        if source is None or len(linked) != 1:
            errors.append(f"{pair}: missing or ambiguous linked partial-score authority")
            continue
        assertion = linked[0]
        cid = assertion.get("canonical_game_id")
        game = canonical.get(cid)
        if (game is None or not assertion.get("assertion_id")
                or assertion.get("match_status") != "MATCHED"
                or any(assertion.get(k) != source.get(k) for k in AUTHORITY_FIELDS)
                or not canonical_agrees(game, source)
                or any(a.get("source_program_key") == pair[0] and
                       a.get("source_game_id") != pair[1] for a in by_game[cid])):
            errors.append(f"{cid}: linked partial-score authority or exact canonical projection mismatch")
            continue
        supported[cid].append(pair)
    for cid, game in canonical.items():
        if partial(game, ("team_a_score", "team_b_score")) and len(supported[cid]) != 1:
            errors.append(f"{cid}: partial canonical score lacks one exact evidence-bound source")
    return errors


# A narrowly bound exception to the *candidate* tooling path guard, not an
# exception to historical validation. All other rehearsal modes retain their
# original scope. The existing workflow verifies exact control/manifest bytes.
PARTIAL_CANDIDATE_PATHS = frozenset({
    "tools/partial_score_authority.py",
    "tools/onboarding_plan.py",
    "tools/ingest_school.py",
    "tools/validate_data.py",
    "site/index.html",
    "tests/test_partial_score_authority.py",
    ".github/workflows/stage2-candidate-runtime-rehearsal.yml",
})


def exact_partial_score_candidate_scope(paths, request, manifest, blockers):
    expected = {f"{sid}: only one score is populated" for school, sid in SCORE_BINDINGS
                if school == request.get("school_key")}
    return (
        set(paths) == PARTIAL_CANDIDATE_PATHS
        and request.get("school_key") == "gonzaga"
        and request.get("request_id") == "gonzaga-expansion-stage2-census-0001"
        and request.get("target_sha") == "d3156241be8c1c2328c5d2d59bd21d56a46cbf92"
        and request.get("expected_protected_main_sha") == "b59170fa6456d8352e97791eaaadeeb8e3892e4b"
        and manifest.get("stage2_status") == "BLOCKED"
        and manifest.get("capability_census_status") == "PREFLIGHT_BLOCKED"
        and len(expected) == 9 and set(blockers) == expected
    )

# Exact refreshed Texas State mixed census. The score-only tooling correction
# must remove both score blockers and retain the two display blockers for the
# existing guarded normalization operation; no other tracked paths are admitted.
DIRECT_PARTIAL_CANDIDATE_PATHS = frozenset({
    "tools/partial_score_authority.py",
    "tests/test_partial_score_authority.py",
    ".github/workflows/stage2-candidate-runtime-rehearsal.yml",
})
DIRECT_PARTIAL_DISPLAY_BLOCKERS = frozenset({
    "historical opponent display conflict: gustavus-adolphus: ['Gustavus Adolphus', 'Gustavus Adolphus College']. Normalize the school opponent display to existing project authority before Gate 1.",
    "historical opponent display conflict: lakeland-wisconsin: ['Lakeland (WI)', 'Lakeland (Wis.)']. Normalize the school opponent display to existing project authority before Gate 1.",
})


def exact_direct_partial_score_candidate_scope(paths, request, manifest, blockers):
    expected = {f"{sid}: only one score is populated or registered partial-score authority changed"
                for school, sid in DIRECT_SCORE_BINDINGS if school == "texas-state"}
    return (
        set(paths) == DIRECT_PARTIAL_CANDIDATE_PATHS
        and request.get("school_key") == "texas-state"
        and request.get("request_id") == "texas-state-expansion-stage2-census-0002"
        and request.get("target_sha") == "0b9b594bc672430f772f41ef15d93fd267a399d4"
        and request.get("expected_protected_main_sha") == "68c936f9104d2a42888c1998b4a601097adb3e94"
        and manifest.get("stage2_status") == "BLOCKED"
        and manifest.get("capability_census_status") == "PREFLIGHT_BLOCKED"
        and len(expected) == 2 and set(blockers) == expected | DIRECT_PARTIAL_DISPLAY_BLOCKERS
    )


def exact_reviewed_package_partial_score_candidate_scope(paths, request, manifest, blockers):
    return (
        set(paths) == DIRECT_PARTIAL_CANDIDATE_PATHS
        and request.get("school_key") == "boise-state"
        and request.get("request_id") == "boise-state-expansion-stage2-census-0001"
        and request.get("target_sha") == "4ddb59d72427e10423794a887ce1cdd11f039432"
        and request.get("expected_protected_main_sha") == "36f787cb1546a75c48ce6978c57ca9867983cfb7"
        and manifest.get("stage2_status") == "BLOCKED"
        and manifest.get("capability_census_status") == "PREFLIGHT_BLOCKED"
        and set(blockers) == {"BOISE-EXP-S1-ORE-1949-004: only one score is populated or registered partial-score authority changed"}
    )
