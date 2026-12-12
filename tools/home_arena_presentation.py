#!/usr/bin/env python3
"""Compare an approved arena card model with the exact committed website renderer.

No historical inference, data mutation, owner approval or deployment claim.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
from html.parser import HTMLParser
from pathlib import Path

ROLES = {"primary": "", "temporary": "Temporary home", "interim": "Interim home",
         "shared_interim": "Shared interim home", "concurrent": "Additional home venue",
         "documented": "Documented home games"}
FIELDS = {"venue_id", "name", "years", "start_year", "current", "role",
          "former_names", "alternate_names"}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def nonblank(value):
    return isinstance(value, str) and bool(value.strip()) and value == value.strip() and "\n" not in value


def validate_model(model):
    require(isinstance(model, dict) and set(model) == {"rows", "note"},
            "invalid arena card model")
    rows = model["rows"]
    require(isinstance(rows, list) and isinstance(model["note"], str)
            and (not model["note"] or nonblank(model["note"])), "invalid rows or note")
    require(rows or not model["note"], "empty card cannot display a note")
    ids, previous = set(), -1
    for row in rows:
        require(isinstance(row, dict) and set(row) == FIELDS, "invalid arena card row")
        require(all(nonblank(row[k]) for k in ("venue_id", "name", "years"))
                and type(row["start_year"]) is int and row["start_year"] >= 0
                and type(row["current"]) is bool and row["role"] in ROLES,
                "invalid arena card row values")
        require(row["venue_id"] not in ids, "physical facility must be grouped")
        require(row["start_year"] >= previous, "card is not chronological")
        ids.add(row["venue_id"])
        previous = row["start_year"]
        require(row["current"] == row["years"].endswith("Present"), "current status differs from range")
        for field in ("former_names", "alternate_names"):
            names = row[field]
            require(isinstance(names, list) and all(nonblank(n) for n in names)
                    and len(names) == len(set(names)) and row["name"] not in names,
                    "invalid or redundant naming annotation")
        # Standard year ranges have exact ordered endpoints. Non-year precision
        # (e.g. an approved month range or unknown date) remains literal.
        spans = row["years"].split("; ")
        if len(spans) > 1:
            require(all(re.fullmatch(r"\d{4}–(?:\d{4}|Present)", s) for s in spans),
                    "interrupted year ranges must be explicit")
        if all(re.fullmatch(r"\d{4}–(?:\d{4}|Present)", s) for s in spans):
            bounds = [s.split("–") for s in spans]
            require(int(bounds[0][0]) == row["start_year"], "earliest tenure start mismatch")
            for i, (a, b) in enumerate(bounds):
                require(b == "Present" or int(a) <= int(b), "reversed tenure")
                if i + 1 < len(bounds):
                    require(b != "Present" and int(b) <= int(bounds[i + 1][0]),
                            "overlapping or unordered tenures")
    return rows


def visible_fields(row):
    fields = [row["name"], row["years"]]
    if ROLES[row["role"]]:
        fields.append(ROLES[row["role"]])
    if row["former_names"]:
        fields.append("Formerly " + " / ".join(row["former_names"]))
    if row["alternate_names"]:
        fields.append("Also known as " + " / ".join(row["alternate_names"]))
    return fields


def preview_text(model):
    rows = validate_model(model)
    if not rows:
        return ""
    parts = ["Home Arena History"] + ["\n".join(visible_fields(r)) for r in rows]
    if model["note"]:
        parts.append(model["note"])
    return "\n\n".join(parts) + "\n"


class ArenaMarkup(HTMLParser):
    """Read actual generated row text and current classes, not a second renderer."""
    def __init__(self, markup):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.rows = {"desktop": [], "mobile": []}
        self.notes = []
        self.titles = []
        self.feed(markup)
        require(not self.stack, "unbalanced arena markup")

    def handle_starttag(self, tag, attrs):
        require(tag == "div", "unexpected arena markup tag")
        classes = dict(attrs).get("class", "").split()
        mode = ("desktop" if "conference-era" in classes else
                "mobile" if "conference-era-mobile" in classes else None)
        self.stack.append({"classes": classes, "mode": mode, "text": [], "fields": []})

    def handle_data(self, data):
        if self.stack:
            self.stack[-1]["text"].append(data)

    def handle_endtag(self, tag):
        require(tag == "div" and self.stack, "invalid arena markup")
        node = self.stack.pop()
        text = "".join(node["text"])
        classes = node["classes"]
        if node["mode"]:
            require(not text.strip(), "unexpected bare arena row text")
            self.rows[node["mode"]].append(("current" in classes, node["fields"]))
        elif "home-arena-note" in classes:
            self.notes.append(text)
        elif "panel-title" in classes:
            self.titles.append(text)
        elif self.stack and self.stack[-1]["mode"]:
            require(not node["fields"], "unexpected nested arena row fields")
            if text:
                self.stack[-1]["fields"].append(text)
        else:
            require(not text.strip(), "unexpected arena card text")


def verify_rendered(model, rendered):
    rows = validate_model(model)
    expected = [[r["venue_id"], r["name"], r["years"], r["start_year"], r["current"]]
                for r in rows]
    require(rendered["unchanged"], "renderer mutated public data")
    require(rendered["homeRows"] == expected, "actual rendered arena identities/order/names/ranges differ")
    if not rows:
        require(rendered["home"] == "", "empty approved chronology unexpectedly rendered")
        return
    markup = ArenaMarkup(rendered["home"])
    visible = [(r["current"], visible_fields(r)) for r in rows]
    require(markup.titles == ["Home Arena History"], "arena heading differs")
    for mode in ("desktop", "mobile"):
        require(markup.rows[mode] == visible, mode + " arena card differs from approved model")
    require(markup.notes == ([model["note"]] if model["note"] else []), "arena note differs")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=["preview", "verify"])
    parser.add_argument("model", type=Path)
    parser.add_argument("--ref")
    parser.add_argument("--school")
    args = parser.parse_args()
    model = json.loads(args.model.read_text(encoding="utf-8"))
    if args.operation == "preview":
        print(preview_text(model), end="")
        return
    require(args.ref and re.fullmatch(r"[0-9a-f]{40}", args.ref) and args.school
            and re.fullmatch(r"[a-z0-9-]+", args.school), "exact commit SHA and school required")
    from card_presentation import render_card_state
    repo = Path(__file__).resolve().parents[1]
    raw = subprocess.check_output(["git", "-C", str(repo), "show", args.ref + ":site/index.html"])
    rendered = render_card_state(repo, args.ref, args.school, raw, {})
    verify_rendered(model, rendered)
    digest = hashlib.sha256(json.dumps(model, sort_keys=True, ensure_ascii=False,
                                       separators=(",", ":")).encode()).hexdigest()
    print(json.dumps({"status": "PASS", "school_key": args.school, "ref": args.ref,
                      "model_sha256": digest, "rows": len(model["rows"]),
                      "desktop_mobile_equivalence": "PASS"}))


if __name__ == "__main__":
    main()
