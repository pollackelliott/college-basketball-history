#!/usr/bin/env python3
"""Exact config-only card correction proof. Does not edit historical state."""
import argparse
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
            require(isinstance(home, dict) and set(home) == {"source", "expected", "patches"} and
                    home["source"] in ("accounted", "rendered") and
                    isinstance(home["expected"], list) and home["expected"] and
                    isinstance(home["patches"], list) and home["patches"], "bad home guard")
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
    require(git(repo, "rev-parse", base + ":site/data/teams/" + school + ".json") ==
            git(repo, "rev-parse", head + ":site/data/teams/" + school + ".json"),
            "published team JSON changed")
    return {"status": "PASS", "school": school, "base": base, "head": head,
            "changed_paths": [ASSET], "historical_tree_unchanged": True}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--base", required=True)
    parser.add_argument("--head", required=True)
    parser.add_argument("--school", required=True)
    args = parser.parse_args()
    print(json.dumps(verify_delta(args.repo, args.base, args.head, args.school), sort_keys=True))


if __name__ == "__main__":
    main()
