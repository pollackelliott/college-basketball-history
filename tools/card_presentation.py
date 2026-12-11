#!/usr/bin/env python3
"""Exact config-only card correction proof. Does not edit historical state."""
import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path

ASSET = "site/index.html"
BEGIN = b"/* CARD_PRESENTATION_CONFIG_BEGIN */"
END = b"/* CARD_PRESENTATION_CONFIG_END */"


def require(value, message):
    if not value:
        raise ValueError(message)


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "duplicate JSON key")
        result[key] = value
    return result


def split_config(raw):
    require(raw.count(BEGIN) == raw.count(END) == 1, "nonunique config markers")
    before, rest = raw.split(BEGIN)
    payload, after = rest.split(END)
    require(b"<" not in payload and b">" not in payload, "unsafe embedded JSON")
    config = json.loads(payload, object_pairs_hook=unique_object)
    require(set(config) == {"schema_version", "programs"} and
            config["schema_version"] == 1 and isinstance(config["programs"], dict),
            "bad configuration envelope")
    for school, entry in config["programs"].items():
        require(re.fullmatch(r"[a-z0-9][a-z0-9-]*", school) and
                isinstance(entry, dict) and 0 < len(entry) and
                set(entry) <= {"home", "conference"}, "bad school/card scope")
        if "home" in entry:
            home = entry["home"]
            require(isinstance(home, dict) and {"source", "expected", "patches"} <= set(home) <=
                    {"source", "expected", "patches", "inherited_projection"} and
                    home["source"] in ("accounted", "rendered") and
                    isinstance(home["expected"], list) and home["expected"] and
                    isinstance(home["patches"], list) and home["patches"], "bad home guard")
            if "inherited_projection" in home:
                inherited = home["inherited_projection"]
                require(home["source"] == "rendered" and isinstance(inherited, dict)
                        and set(inherited) == {"baseline_sha", "rows", "supplemental_rows"}
                        and isinstance(inherited["baseline_sha"], str)
                        and re.fullmatch(r"[0-9a-f]{40}", inherited["baseline_sha"])
                        and all(isinstance(inherited[k], list) and inherited[k]
                                for k in ("rows", "supplemental_rows")),
                        "invalid inherited projection authority")
                for row in inherited["rows"] + inherited["supplemental_rows"]:
                    require(isinstance(row, list) and len(row) == 5
                            and isinstance(row[0], str) and re.fullmatch(r"VEN-\d+", row[0])
                            and isinstance(row[1], str) and row[1] and len(row[1]) <= 160
                            and not any(x in row[1] for x in "<>")
                            and isinstance(row[2], str)
                            and re.fullmatch(r"\d{4}–(?:\d{4}|Present)(?:; \d{4}–(?:\d{4}|Present))*", row[2])
                            and type(row[3]) is int and type(row[4]) is bool,
                            "invalid inherited rendered row")
            for patch in home["patches"]:
                require(isinstance(patch, dict) and
                        {"venue_id", "display_years", "start_year", "role"} <= set(patch) <=
                        {"venue_id", "display_years", "start_year", "role", "rename", "former_names"} and
                        isinstance(patch["venue_id"], str) and re.fullmatch(r"VEN-\d+", patch["venue_id"]),
                        "bad home display patch")
        if "conference" in entry:
            require(isinstance(entry["conference"], list) and entry["conference"], "bad conference guard")
            for patch in entry["conference"]:
                require(isinstance(patch, dict) and {"expected", "name"} <= set(patch) <=
                        {"expected", "name", "years"} and isinstance(patch["expected"], list) and
                        len(patch["expected"]) == 5, "bad conference patch")
    return before, after, config


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args])


def verify_delta(repo, base, head, school):
    for oid in (base, head):
        require(re.fullmatch(r"[0-9a-f]{40}", oid), "exact commit SHA required")
        require(git(repo, "rev-parse", oid + "^{commit}").decode().strip() == oid, "not exact commit")
    require(git(repo, "diff", "--no-renames", "--name-only", "-z", base, head) ==
            ASSET.encode() + b"\0", "not one-asset config-only diff")
    old = split_config(git(repo, "show", base + ":" + ASSET))
    new = split_config(git(repo, "show", head + ":" + ASSET))
    require(old[:2] == new[:2], "renderer code changed outside config")
    a, b = old[2]["programs"], new[2]["programs"]
    changed = {key for key in a.keys() | b.keys() if a.get(key) != b.get(key)}
    require(changed == {school} and school in b, "not exact single-school config edit")
    require(a.get(school, {}).get("home", {}).get("inherited_projection") ==
            b[school].get("home", {}).get("inherited_projection"),
            "inherited chronology requires guarded post-seal projection proof")
    require(git(repo, "rev-parse", base + ":site/data/teams/" + school + ".json") ==
            git(repo, "rev-parse", head + ":site/data/teams/" + school + ".json"),
            "published team JSON changed")
    return {"status": "PASS", "school": school, "base": base, "head": head,
            "changed_paths": [ASSET], "historical_tree_unchanged": True}


def validate_direct_request(school, spec):
    """A complete owner-directed school stanza bound to an unapproved Preview."""
    require(isinstance(spec, dict) and set(spec) == {
        "owner_instruction", "preview_request_id", "pr_number",
        "preview_deployment_id", "entry"
    }, "invalid direct card request fields")
    require(isinstance(school, str) and re.fullmatch(r"[a-z0-9][a-z0-9-]*", school),
            "invalid direct school")
    require(isinstance(spec["owner_instruction"], str) and
            0 < len(spec["owner_instruction"].strip()) <= 4000,
            "owner presentation instruction required")
    require(isinstance(spec["preview_request_id"], str) and
            re.fullmatch(r"[a-z0-9][a-z0-9._-]{2,127}", spec["preview_request_id"]),
            "invalid Preview request identity")
    for key in ("pr_number", "preview_deployment_id"):
        require(type(spec[key]) is int and spec[key] > 0, "invalid " + key)
    raw = json.dumps({"schema_version": 1, "programs": {school: spec["entry"]}},
                     ensure_ascii=False, allow_nan=False).encode()
    split_config(BEGIN + raw + END)


def make_card_asset(raw, school, spec):
    validate_direct_request(school, spec)
    before, after, config = split_config(raw)
    prior = config["programs"].get(school, {})
    require(prior != spec["entry"], "no effective config change")
    require(set(prior) <= set(spec["entry"]), "cannot remove existing card configuration")
    # Normalize just the new stanza: canonical request serialization must
    # not change the candidate blob; preserve every other school in order.
    config["programs"][school] = json.loads(json.dumps(spec["entry"], sort_keys=True,
                                                     ensure_ascii=False, allow_nan=False))
    payload = json.dumps(config, ensure_ascii=False, indent=2, allow_nan=False).encode()
    candidate = before + BEGIN + b"\n" + payload + b"\n    " + END + after
    new = split_config(candidate)
    require(new[:2] == (before, after), "renderer code changed outside config")
    return candidate


def _function(html, name):
    marker = "function " + name + "("
    require(html.count(marker) == 1, "nonunique renderer function: " + name)
    return marker + html.split(marker, 1)[1].split("\nfunction ", 1)[0]


def render_card_state(repo, sealed, school, raw, entry):
    """Render exact committed public inputs without changing them."""
    def read(path):
        return json.loads(git(repo, "show", sealed + ":" + path))
    team = read("site/data/teams/" + school + ".json")
    require(team["program"]["program_key"] == school, "sealed program identity mismatch")
    inputs = {
        "school": school, "entry": entry, "team": team,
        "feed": read("site/data/primary-home-history.json"),
        "periods": read("site/data/venue-name-periods.json")["venues"],
        "reference": read("site/data/manifest.json")["reference_season"],
    }
    names = [
        "esc", "historySeasonStart", "aggregateVenueLabel", "inferredHomeArenaEras",
        "homeRelationshipYear", "baseHomeArenaEras", "cardPresentationConfig",
        "cardPresentationHomeRow", "guardedHomeArenaDisplayPatches",
        "guardedConferenceCardPresentation", "applyHomeArenaDisplayPatches",
        "homeArenaEras", "homeArenaHistoryMarkup", "conferenceMembershipYearRange",
        "conferenceTimelineDisplayHistory", "conferenceTimelineDisplayName",
        "conferenceTimelineDisplayNames", "conferenceHistoryMarkup", "displayConferenceName",
        "historicalVenueName", "humanizeKey", "gameLocation", "normalizeGame",
        "projectCurrentConferenceHistory",
    ]
    html = raw.decode()
    prefix = "const CONFERENCE_DISPLAY_ABBREVIATIONS = "
    require(html.count(prefix) == 1, "conference renderer abbreviation contract")
    abbrev = html.split(prefix, 1)[1].split(";\n", 1)[0]
    sources = "\n".join(_function(html, name) for name in names)
    js = r"""
const input=JSON.parse(require("fs").readFileSync(0,"utf8"));
const key=input.school, team=input.team;
const DB={referenceSeason:input.reference,primaryHomeHistory:input.feed.teams,
 annotationHomeHistory:input.feed.annotation_overrides||{},
 annotationHomeNotes:input.feed.annotation_notes||{},
 venueNamePeriods:input.periods,seasons:{[key]:team.seasons},
 teams:{[key]:{primary:team.program.primary_hex,
 currentConferenceKey:team.program.current_conference?.conference_key,
 currentConferenceName:team.program.current_conference?.conference_name}},
 games:{},conferenceNames:{[key]:team.conference_names||{}},conferenceHistory:{}};
""" + prefix + abbrev + ";\n" + sources + r"""
DB.games[key]=team.games.map(g=>normalizeGame(g,new Map()));
DB.conferenceHistory[key]=projectCurrentConferenceHistory(team.conference_history,DB.teams[key],DB.referenceSeason);
const original=JSON.stringify(DB);
const baseline=applyHomeArenaDisplayPatches(baseHomeArenaEras(key),DB.annotationHomeHistory[key]||[]);
const homePatches=guardedHomeArenaDisplayPatches(key,baseline);
const history=conferenceTimelineDisplayHistory(DB.conferenceHistory[key]);
const names=conferenceTimelineDisplayNames(key,history);
const conferenceRows=guardedConferenceCardPresentation(key,history,names);
const home=homeArenaHistoryMarkup(key), conference=conferenceHistoryMarkup(key);
let conferenceAccepted=true;
for(const patch of (input.entry.conference||[])){
 const matches=history.map((r,i)=>[i,[r.conference_key||"",r.start_season||"",r.end_season||"",r.conference_name||"",r.membership_type||""]])
 .filter(([,r])=>JSON.stringify(r)===JSON.stringify(patch.expected));
 if(matches.length!==1){conferenceAccepted=false;continue;}
 const i=matches[0][0], row=conferenceRows[i];
 if(row.name!==patch.name||row.years!==(patch.years??conferenceMembershipYearRange(history[i])))conferenceAccepted=false;
}
process.stdout.write(JSON.stringify({home,conference,homePatches,conferenceAccepted,
 baselineRows:baseline.map((era,i)=>cardPresentationHomeRow(era,i,baseline)),
 homeRows:homeArenaEras(key).map((era,i,rows)=>cardPresentationHomeRow(era,i,rows)),
 unchanged:original===JSON.stringify(DB),games:team.games.length}));
"""
    result = subprocess.run(["node", "-e", js], input=json.dumps(inputs),
                            text=True, capture_output=True, check=True, timeout=30)
    return json.loads(result.stdout)


def verify_direct_renderer(repo, sealed, school, before, after, spec):
    old = render_card_state(repo, sealed, school, before, spec["entry"])
    new = render_card_state(repo, sealed, school, after, spec["entry"])
    require(old["unchanged"] and new["unchanged"], "renderer mutated historical data")
    entry = spec["entry"]
    previous = split_config(before)[2]["programs"].get(school, {})
    if "home" in entry:
        require(new["homePatches"] == entry["home"]["patches"], "home guard rejected request")
    if "conference" in entry:
        require(new["conferenceAccepted"], "conference guard rejected request")
    changed = []
    for card in ("home", "conference"):
        if entry.get(card) == previous.get(card):
            require(old[card] == new[card], "unrequested card changed: " + card)
        else:
            require(old[card] != new[card], "requested card has no rendered change: " + card)
            changed.append(card)
    require(changed and old["games"] == new["games"], "no effective card render change")
    return {"status": "PASS", "school_key": school, "games": new["games"],
            "changed_cards": changed, "data_mutation": "NONE",
            "before_sha256": {k: hashlib.sha256(old[k].encode()).hexdigest() for k in ("home", "conference")},
            "after_sha256": {k: hashlib.sha256(new[k].encode()).hexdigest() for k in ("home", "conference")}}


def direct_asset(repo, sealed, main, school, spec):
    old = git(repo, "show", sealed + ":" + ASSET)
    require(old == git(repo, "show", main + ":" + ASSET),
            "sealed presentation renderer differs from protected main")
    candidate = make_card_asset(old, school, spec)
    inherited_proof = None
    if "inherited_projection" in spec["entry"].get("home", {}):
        from inherited_card_projection import authenticate, install_renderer
        inherited_proof = authenticate(repo, sealed, main, school, old, spec)
        candidate = install_renderer(candidate)
    proof = verify_direct_renderer(repo, sealed, school, old, candidate, spec)
    if inherited_proof is not None:
        from inherited_card_projection import verify_final_card
        proof["inherited_projection"] = inherited_proof
        proof["final_home_rows"] = verify_final_card(repo, sealed, school, candidate, spec)
    return candidate, proof


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--base", required=True)
    parser.add_argument("--head")
    parser.add_argument("--school", required=True)
    parser.add_argument("--main")
    parser.add_argument("--direct-request", type=Path)
    args = parser.parse_args()
    if args.direct_request:
        require(args.main and not args.head, "direct preparation requires --main and no --head")
        spec = json.loads(args.direct_request.read_bytes(), object_pairs_hook=unique_object)
        candidate, proof = direct_asset(args.repo, args.base, args.main, args.school, spec)
        blob = subprocess.check_output(["git", "-C", str(args.repo), "hash-object", "--stdin"],
                                       input=candidate).decode().strip()
        print(json.dumps({"accepted_asset_blob_sha": blob, "renderer_proof": proof}, sort_keys=True))
    else:
        require(args.head and not args.main, "config-only verification requires --head")
        print(json.dumps(verify_delta(args.repo, args.base, args.head, args.school), sort_keys=True))


if __name__ == "__main__":
    main()
