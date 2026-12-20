"""Full deterministic site rebuild against sealed canonical data with candidate scope.

A scope-only projection, not a replacement for fresh Stage 2/seal/apply.
No live refs or remote mutations. Existing games and assertions are immutable
inputs. The exact new scope comes from the authenticated owner specification.
"""
from __future__ import annotations

import collections
import csv
import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path

from postseal_scope_widening import require, digest
from conference_reference import resolved_history_key as resolved_csv_history_key
from program_history import season_is_in_scope

ROOT = Path(__file__).resolve().parents[1]


def git(repo, *args):
    return subprocess.check_output(["git","-C",str(repo),*args]).decode().strip()


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def generated(root):
    return {p.relative_to(root).as_posix():digest(p.read_bytes())
            for p in sorted((root/"site/data").rglob("*.json"))}


def csv_rows(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        return list(reader.fieldnames), list(reader)


def update_exact_row(path, key, value, changes):
    fields, rows = csv_rows(path)
    matches = [r for r in rows if r[key] == value]
    require(len(matches) == 1 and set(changes) <= set(fields), "PROJECTION_METADATA_ROW")
    old = dict(matches[0])
    matches[0].update(changes)
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    return old, matches[0]


def resolved_history_key(history, season_label):
    # The generated JSON represents a current tenure with null; the CSV
    # relationship helper represents that exact same open endpoint with "".
    # Copy only the representation; never alter the actual published history.
    normalized = [{**row, "end_season": "" if row.get("end_season") is None
                   else row["end_season"]} for row in history]
    return resolved_csv_history_key(normalized, season_label)


def conference_records(team):
    # Records by the team's historical membership era, not a claim that
    # every matchup within an era was a conference standings game.
    counts = collections.defaultdict(collections.Counter)
    for game in team["games"]:
        key = resolved_history_key(team["conference_history"],game["season_label"])
        if key:
            counts[key][game["result"]] += 1
    return {k:dict(v) for k,v in sorted(counts.items())}


def same_conference_matchups(team, opponents):
    # Only matchups where both published institutional chronologies establish
    # the same historical identity. Never infer a league standings game.
    counts = collections.defaultdict(collections.Counter)
    for game in team["games"]:
        other = opponents.get(game["opponent_key"])
        if other is None:
            continue
        key = resolved_history_key(team["conference_history"],game["season_label"])
        if key and key == resolved_history_key(other["conference_history"],game["season_label"]):
            counts[key][game["game_type"]+":"+game["result"]] += 1
    return {k:dict(v) for k,v in sorted(counts.items())}


def rebuild(root):
    result = subprocess.run([sys.executable,str(ROOT/"tools/build_site_data.py"),
                             str(root),"--apply"], text=True,capture_output=True)
    if result.returncode:
        print(result.stdout[-8000:])
        print(result.stderr[-8000:])
    require(result.returncode == 0,"FULL_SITE_BUILD_FAILED")


def audit_full_site(spec):
    school = spec["school_key"]
    meta = spec["target_metadata_expected"]
    target = spec["target_sha"]
    with tempfile.TemporaryDirectory(prefix="widened-publication-") as tmp:
        root = Path(tmp)/"repo"
        subprocess.run(["git","clone","--quiet","--shared","--no-checkout",
                        str(ROOT),str(root)],check=True)
        git(root,"remote","remove","origin")
        git(root,"checkout","--quiet","--detach",target)
        require(not git(root,"remote"),"PROJECTION_REMOTE_PRESENT")
        paths = ["data/canonical/games.csv","data/evidence/game-assertions.csv",
                 "data/reference/program-accomplishments.csv",
                 f"schools/{school}/source-games.csv",f"schools/{school}/conferences.csv"]
        invariant = {p:digest((root/p).read_bytes()) for p in paths}
        baseline_hashes = generated(root)
        team_path = root/"site/data/teams"/f"{school}.json"
        before = load(team_path)
        other_before = {p.stem:load(p) for p in (root/"site/data/teams").glob("*.json")
                        if p.stem != school}
        # First reproduce the sealed public output exactly with the candidate
        # builder, before modifying any scope metadata.
        rebuild(root)
        require(generated(root) == baseline_hashes,"SEALED_BASELINE_REBUILD_DRIFT")
        old, new = update_exact_row(root/"data/reference/programs.csv",
            "program_key",school,{k:meta[k] for k in (
                "program_inception_season","history_coverage_status","history_start_season",
                "history_scope_status","history_scope_basis","history_scope_intervals")})
        require(old["public_page_enabled"] == new["public_page_enabled"] == "Yes",
                "PROJECTION_PUBLIC_ENABLE_DRIFT")
        # The site builder consumes the accepted program scope metadata;
        # no production registry changes are made by this projection.
        rebuild(root)
        first = generated(root)
        after = load(team_path)
        other_after = {p.stem:load(p) for p in (root/"site/data/teams").glob("*.json")
                       if p.stem != school}
        require(other_before.keys() == other_after.keys(),"PUBLIC_PAGE_POPULATION_DRIFT")
        require(before["games"] == after["games"] and before["summary"] == after["summary"]
                and before["seasons"] == after["seasons"]
                and before["opponents"] == after["opponents"],"PUBLIC_GAME_OR_RECORD_DRIFT")
        require(after["program"]["history_start_season"] == meta["history_start_season"]
                == after["program"]["d1_since_season"]
                == after["program"]["published_history_start_season"],"INCEPTION_METADATA")
        accomplishments = spec["accomplishments_prior_approved"]
        fields = ("conference_regular_season_championships","conference_tournament_championships",
                  "ncaa_tournament_appearances","final_four_appearances","national_championships",
                  "best_finish_key","best_finish_year")
        require(all(after["program"][k] == before["program"][k] == accomplishments[k]
                    for k in fields),"ACCOMPLISHMENT_DRIFT")
        expected = spec["conference_authority"]["expected_public_memberships"]
        keys = ("conference_key","start_season","end_season","membership_type")
        simple = [{k:r.get(k) or "" for k in keys} for r in after["conference_history"]]
        require(simple == expected,"FULL_BUILD_CONFERENCE_HISTORY")
        require(not set(spec["conference_authority"]["underlying_metro_gap_seasons"])
                    & {r["season_label"] for r in after["seasons"]},"FULL_BUILD_GAP")
        old_eligible = [g for g in before["games"] if season_is_in_scope(
            g["season_label"], old["history_start_season"],old["history_scope_intervals"])]
        new_eligible = [g for g in after["games"] if season_is_in_scope(
            g["season_label"],new["history_start_season"],new["history_scope_intervals"])]
        added = {g["canonical_game_id"] for g in new_eligible} - {g["canonical_game_id"] for g in old_eligible}
        require(len(added) == spec["baseline_public_diagnostic"]["newly_scope_eligible_canonical_population"]
                and len(new_eligible) == len(after["games"]),"FULL_BUILD_SCOPE_POPULATION")
        reciprocal = []
        for game in after["games"]:
            if game["canonical_game_id"] not in added or not game["opponent_public_page_enabled"]:
                continue
            other = other_after[game["opponent_key"]]
            matches = [g for g in other["games"] if g["canonical_game_id"] == game["canonical_game_id"]]
            require(len(matches) == 1,"FULL_BUILD_RECIPROCAL_MISSING")
            match = matches[0]
            require(match["opponent_key"] == school and match["game_type"] == game["game_type"]
                    and match["team_score"] == game["opponent_score"]
                    and match["opponent_score"] == game["team_score"],"FULL_BUILD_RECIPROCAL_DRIFT")
            reciprocal.append(game["canonical_game_id"])
        require(len(reciprocal) == spec["baseline_public_diagnostic"]["newly_scope_eligible_canonical_published_opponent_rows"],
                "FULL_BUILD_RECIPROCAL_POPULATION")
        require(other_after == other_before,"OTHER_PUBLIC_TEAM_DRIFT")
        prior_flags = {f["canonical_game_id"]:f for f in before["conference_tournament_review_flags"]}
        after_flags = {f["canonical_game_id"]:f for f in after["conference_tournament_review_flags"]}
        require(all(after_flags.get(k) == v for k,v in prior_flags.items()),
                "PRIOR_TOURNAMENT_FLAG_DRIFT")
        new_flags = [v for k,v in after_flags.items() if k not in prior_flags]
        tournament_records = collections.defaultdict(collections.Counter)
        for game in after["games"]:
            if game["game_type"] != "CONFERENCE_TOURNAMENT":
                continue
            key = resolved_history_key(after["conference_history"],game["season_label"])
            require(bool(key),"TOURNAMENT_WITHOUT_MEMBERSHIP")
            tournament_records[key][game["result"]] += 1
        rebuild(root)
        require(generated(root) == first,"FULL_BUILD_NONDETERMINISTIC")
        require({p:digest((root/p).read_bytes()) for p in paths} == invariant,
                "FULL_BUILD_HISTORICAL_INPUT_DRIFT")
        require(not git(root,"remote"),"PROJECTION_REMOTE_PRESENT_AFTER")
        changes = sorted(p for p in set(first)|set(baseline_hashes)
                         if first.get(p) != baseline_hashes.get(p))
        return {"status":"FULL_SEALED_DATA_SCOPE_PROJECTION_PASS",
                "generated_files":len(first),"changed_generated_files":changes,
                "baseline_rebuild":"EXACT","deterministic_rebuild":"PASS",
                "canonical_population":len(after["games"]),"newly_eligible_canonical":len(added),
                "reciprocal_verified":len(reciprocal),"other_public_teams_unchanged":len(other_after),
                "conference_era_records":conference_records(after),
                "historically_shared_conference_matchups":same_conference_matchups(after,other_after),
                "conference_tournament_records":{k:dict(v) for k,v in sorted(tournament_records.items())},
                "prior_tournament_flags":len(prior_flags),"new_tournament_flags":new_flags,
                "accomplishments_unchanged":True,"historical_inputs_unchanged":True,
                "mutation_authorized":False,"fresh_stage2_seal_required":True}
