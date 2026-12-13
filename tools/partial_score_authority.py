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
PROJECTION_FIELDS = ("season_label", "game_date", "normalized_opponent_key",
                     "team_score", "opponent_score", "played_result")
AUTHORITY_FIELDS = ("source_program_key", "source_game_id", *PROJECTION_FIELDS,
                    "source_page", "raw_text", "normalization_status",
                    "administrative_status")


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


def accepted_source(row, school, index):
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
                (school, row.get("source_game_id")) in SCORE_BINDINGS]
    if not relevant:
        return {}, []
    try:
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
    for school in sorted(LEDGER_BINDINGS):
        path = Path(repo) / "schools" / school / "source-games.csv"
        if not path.is_file():
            continue
        with path.open(encoding="utf-8", newline="") as handle:
            sources = list(csv.DictReader(handle))
        accepted, issues = source_score_authority(repo, school, sources)
        errors.extend(issues)
        approved.update({(school, sid): row for sid, row in accepted.items()})
    supported = defaultdict(list)
    for pair in SCORE_BINDINGS:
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
