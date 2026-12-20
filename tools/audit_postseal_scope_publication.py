#!/usr/bin/env python3
"""Read-only projection and reciprocal/Metro flag audit against exact sealed data.

This exercises the permanent history projector and actual desktop/mobile markup.
It is not a full site regeneration or permission to consume a prior seal.
"""
import argparse
import collections
import json
import re
import subprocess
from pathlib import Path

from rehearse_postseal_scope_widening import git, show, fetch, remote_ref, program
from postseal_scope_widening import load_object, digest, read_rows, require
from program_history import publication_conference_timeline, current_top_level_stint_start
from conference_reference import explicit_tournament_conference_keys, resolved_history_key

ROOT = Path(__file__).resolve().parents[1]


def function(html, name):
    marker = "function " + name + "("
    require(html.count(marker) == 1, "RENDERER_FUNCTION")
    return marker + html.split(marker, 1)[1].split("\nfunction ", 1)[0]


def render(html, team, history, metadata, *, seasons=None):
    names = ["esc", "formatSinceSeason", "teamHistoryLabel",
             "conferenceTimelineDisplayHistory", "conferenceTimelineDisplayName",
             "conferenceTimelineDisplayNames", "conferenceMembershipYearRange",
             "guardedConferenceCardPresentation", "cardPresentationConfig",
             "displayConferenceName", "conferenceHistoryMarkup"]
    prefix = "const CONFERENCE_DISPLAY_ABBREVIATIONS = "
    require(html.count(prefix) == 1, "ABBREVIATION_MAP")
    source = prefix + html.split(prefix, 1)[1].split(";\n", 1)[0] + ";\n"
    source += "\n".join(function(html, name) for name in names)
    payload = {"team":team, "history":history, "metadata":metadata,
               "seasons":team["seasons"] if seasons is None else seasons}
    js = r"""
const input=JSON.parse(require("fs").readFileSync(0,"utf8"));
const key=input.team.program.program_key;
const DB={teams:{[key]:input.metadata},conferenceHistory:{[key]:input.history},
 conferenceNames:{[key]:input.team.conference_names},seasons:{[key]:input.seasons}};
const before=JSON.stringify(DB);
""" + source + r"""
const markup=conferenceHistoryMarkup(key);
process.stdout.write(JSON.stringify({markup, title:teamHistoryLabel(DB.teams[key]),
 unchanged:before===JSON.stringify(DB)}));
"""
    proc = subprocess.run(["node", "-e", js], input=json.dumps(payload),
                          text=True, capture_output=True, check=True, timeout=30)
    return json.loads(proc.stdout)


def count_records(games):
    return dict(collections.Counter(g["result"] for g in games))


def audit(spec_commit, spec_path, spec_hash):
    fetch(spec_commit)
    data = show(spec_commit, spec_path)
    require(digest(data) == spec_hash, "SPEC_HASH")
    spec = load_object(data)
    school = spec["school_key"]
    main, target, control = spec["protected_main_sha"], spec["target_sha"], spec["control_checkpoint"]["commit_sha"]
    refs = {"main":main, spec["target_branch"]:target, "control/remote-implementation":control}
    require(all(remote_ref(k) == v for k,v in refs.items()), "REF_DRIFT")
    for commit in refs.values():
        fetch(commit)
    team = load_object(show(target, f"site/data/teams/{school}.json"))
    raw_history = read_rows(show(target, f"schools/{school}/conferences.csv"))
    require(raw_history == spec["conference_authority"]["frozen_membership_rows"], "MEMBERSHIP_AUTHORITY")
    registry = {r["conference_key"]:r for r in read_rows(show(target, "data/reference/conferences.csv"))}
    before = program(target, school)
    after = dict(before)
    for key in ("program_inception_season","history_coverage_status","history_start_season",
                "history_scope_status","history_scope_basis","history_scope_intervals"):
        after[key] = spec["target_metadata_expected"][key]
    projected = publication_conference_timeline(raw_history, after,
                [s["season_label"] for s in team["seasons"]], repo_root=ROOT)
    keys = ("conference_key","start_season","end_season","membership_type")
    simple = [{k:r.get(k) or "" for k in keys} for r in projected]
    require(simple == spec["conference_authority"]["expected_public_memberships"], "PUBLIC_MEMBERSHIP_PROJECTION")
    games = {g["canonical_game_id"]:g for g in team["games"]}
    require(len(games) == len(team["games"]), "CANONICAL_ID_DUPLICATE")
    early = [g for g in games.values() if g["season_label"] < before["history_start_season"]]
    base = spec["baseline_public_diagnostic"]
    require(len(early) == base["newly_scope_eligible_canonical_population"]
            and count_records(early) == base["newly_scope_eligible_canonical_record"], "EARLY_CANONICAL_POPULATION")
    tournaments = [g for g in early if g["game_type"] == "CONFERENCE_TOURNAMENT"]
    require(len(tournaments) == len(spec["newly_eligible_conference_tournament_rows"])
            and count_records(tournaments) == base["newly_scope_eligible_canonical_tournament_record"], "TOURNAMENT_POPULATION")
    early_published = [g for g in early if g["opponent_public_page_enabled"]]
    require(len(early_published) == base["newly_scope_eligible_canonical_published_opponent_rows"], "RECIPROCAL_POPULATION")
    opponents = sorted({g["opponent_key"] for g in early_published})
    require(opponents == base["published_opponent_keys_to_challenge"], "RECIPROCAL_OPPONENTS")
    reciprocal_exceptions = []
    for opponent in opponents:
        other = load_object(show(target, f"site/data/teams/{opponent}.json"))
        by_id = {g["canonical_game_id"]:g for g in other["games"]}
        for game in (g for g in early_published if g["opponent_key"] == opponent):
            match = by_id.get(game["canonical_game_id"])
            if match is None:
                reciprocal_exceptions.append({"canonical_game_id":game["canonical_game_id"],
                    "opponent":opponent,"reason":"not published in reciprocal perspective under baseline scope"})
            elif (match["opponent_key"] != school or match["game_type"] != game["game_type"]
                  or match["team_score"] != game["opponent_score"] or match["opponent_score"] != game["team_score"]):
                reciprocal_exceptions.append({"canonical_game_id":game["canonical_game_id"],
                    "opponent":opponent,"reason":"reciprocal perspective mismatch"})
    flags = team["conference_tournament_review_flags"]
    expected_flags = spec["conference_authority"]["existing_metro_alias_review_flags"]
    require(len(flags) == expected_flags["count"]
            and sorted(f["canonical_game_id"] for f in flags) == sorted(expected_flags["canonical_game_ids"]), "FLAG_POPULATION")
    flag_audit = []
    for flag in flags:
        game = games[flag["canonical_game_id"]]
        membership = resolved_history_key(projected, game["season_label"])
        event_keys = explicit_tournament_conference_keys(flag["source_events"], registry)
        require(game["game_type"] == "CONFERENCE_TOURNAMENT"
                and membership == flag["membership_conference_key"] == expected_flags["membership_key"]
                and event_keys == set(flag["conflicting_event_conference_keys"])
                and flag["conflicting_event_conference_keys"] == [expected_flags["conflicting_event_key"]],
                "FLAG_IDENTITY_BINDING")
        require(registry[membership]["status"] == "historical" if "status" in registry[membership] else True,
                "HISTORICAL_REGISTRY")
        flag_audit.append({"canonical_game_id":game["canonical_game_id"],"season":game["season_label"],
            "event_text":flag["source_events"],"historical_membership":membership,
            "ambiguous_name_match":sorted(event_keys),
            "recommendation":"Historical membership and event date support historical Metro; modern-name text collision. No registry or event mutation."})
    new_team = dict(team)
    new_team["conference_names"] = {r["conference_key"]:registry[r["conference_key"]]["conference_name"]
                                     for r in projected if r.get("conference_key") in registry}
    display = {"primary":team["program"]["primary_hex"],
               "publishedHistoryStartSeason":after["program_inception_season"],
               "historyCoverageStatus":after["history_coverage_status"],
               "d1SinceSeason":current_top_level_stint_start(after["history_start_season"],after["history_scope_intervals"])}
    html = (ROOT/"site/index.html").read_text()
    rendered = render(html, new_team, projected, display)
    require(rendered["unchanged"] and rendered["title"].casefold() == spec["presentation"]["title_card"].casefold(), "TITLE_OR_MUTATION")
    group = spec["presentation"]["conference_card_one_metro_row"]
    label = group["display_name"]
    markup = rendered["markup"]
    ranges = ", ".join(group["separate_display_ranges"])
    require(markup.count(">"+label+"</div>") == 2 and markup.count(ranges) == 2
            and "Non-D1" not in markup and "hiatus" not in markup.casefold(), "METRO_GROUP")
    require(markup.count('class="conference-era') >= 14
            and markup.count('class="conference-era current"') == 1
            and markup.count('class="conference-era-mobile current"') == 1, "CURRENT_CARD")
    # A synthetic active season in the gap must defeat grouping, not bridge it.
    gap = spec["conference_authority"]["underlying_metro_gap_seasons"]
    require(not set(gap) & {s["season_label"] for s in team["seasons"]}, "ACTIVE_GAP")
    guard = render(html, new_team, projected, display,
                   seasons=[*team["seasons"], {"season_label":gap[0],"games":1}])
    require(guard["markup"].count(">"+label+"</div>") == 4, "GAP_GUARD")
    # Preserve the already accepted accomplishment fields, not re-adjudicate
    # title evidence or infer conference standings from same-conference games.
    accomp = spec["accomplishments_prior_approved"]
    require(all(team["program"].get(k) == v for k,v in accomp.items() if k in team["program"]), "BASELINE_ACCOMPLISHMENTS")
    require(all(remote_ref(k) == v for k,v in refs.items()), "POST_AUDIT_REF_DRIFT")
    from audit_postseal_full_site import audit_full_site
    full_site = audit_full_site(spec)
    require(all(remote_ref(k) == v for k,v in refs.items()), "POST_FULL_BUILD_REF_DRIFT")
    return {"full_site_projection":full_site,"status":"READ_ONLY_PUBLICATION_PROJECTION_PASS","runtime_sha":git("rev-parse","HEAD").decode().strip(),
            "spec_sha256":spec_hash,"target_sha":target,"membership_rows":simple,
            "title":rendered["title"],"grouped_metro_ranges":group["separate_display_ranges"],
            "desktop_mobile_grouping":"PASS","active_gap_guard":"PASS","underlying_gap":gap,
            "early_canonical_count":len(early),"early_tournament_record":count_records(tournaments),
            "reciprocal_population":len(early_published),"reciprocal_exception_count":len(reciprocal_exceptions),
            "reciprocal_exceptions":reciprocal_exceptions,"metro_flags":flag_audit,
            "accomplishment_fields_preserved":True,
            "scope_dependent_conference_records":"SEALED_DATA_SCOPE_PROJECTION",
            "full_generated_site_rebuild":"SEALED_DATA_SCOPE_PROJECTION_PASS","mutation_authorized":False}


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--spec-commit", required=True)
    p.add_argument("--spec-path", required=True)
    p.add_argument("--spec-sha256", required=True)
    p.add_argument("--report", type=Path, required=True)
    args = p.parse_args()
    result = audit(args.spec_commit, args.spec_path, args.spec_sha256)
    args.report.write_text(json.dumps(result, indent=2, sort_keys=True)+"\n")
    print(json.dumps({k:v for k,v in result.items() if k not in {"metro_flags","reciprocal_exceptions"}},sort_keys=True))
