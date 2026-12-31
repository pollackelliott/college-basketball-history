#!/usr/bin/env python3
"""Compare an approved arena card model with the exact committed website renderer.

No historical inference, data mutation, owner approval or deployment claim.
"""
from __future__ import annotations

import argparse
import datetime as dt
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


def valid_precision_endpoint(value):
    """A finer endpoint is a real calendar year/month/day, never a season."""
    if not re.fullmatch(r"[0-9]{4}(?:-[0-9]{2}(?:-[0-9]{2})?)?", value):
        return False
    parts = value.split("-")
    try:
        dt.date(int(parts[0]), int(parts[1]) if len(parts) > 1 else 1,
                int(parts[2]) if len(parts) > 2 else 1)
    except ValueError:
        return False
    return True


def validate_model(model):
    require(isinstance(model, dict) and set(model) in ({"rows", "note"}, {"rows", "note", "precision_exceptions"}),
            "invalid arena card model")
    rows = model["rows"]
    require(isinstance(rows, list) and isinstance(model["note"], str)
            and (not model["note"] or nonblank(model["note"])), "invalid rows or note")
    require(rows or not model["note"], "empty card cannot display a note")
    exceptions = model.get("precision_exceptions", {})
    require(isinstance(exceptions, dict), "invalid precision exceptions")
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
        spans = row["years"].split("; ")
        standard = r"[0-9]{4}–(?:[0-9]{4}|Present|Unknown)|Unknown–(?:[0-9]{4}|Present)"
        if row["venue_id"] in exceptions:
            require(exceptions[row["venue_id"]] == row["years"], "precision exception mismatch")
            # Only explicit month/day precision, never season labels or malformed year ranges.
            pairs = [v.split("–") for v in spans]
            require(all(len(pair) == 2 and valid_precision_endpoint(pair[0])
                        and (pair[1] == "Present" or valid_precision_endpoint(pair[1]))
                        for pair in pairs)
                    and any("-" in endpoint for pair in pairs for endpoint in pair),
                    "exception must retain valid calendar finer precision")
        elif row["years"] == "Dates not established":
            require(row["start_year"] == 0 and not row["current"], "unknown dates mismatch")
        else:
            require(all(re.fullmatch(standard, v) for v in spans), "invalid year range format")
        if row["years"] != "Dates not established":
            bounds = [v.split("–") for v in spans]
            first = bounds[0][0]
            require((int(first[:4]) if first != "Unknown" else 0) == row["start_year"],
                    "earliest tenure start mismatch")
            for i, (a, b) in enumerate(bounds):
                require(b in ("Present", "Unknown") or a == "Unknown" or a <= b,
                        "reversed tenure")
                if i + 1 < len(bounds):
                    require(b not in ("Present", "Unknown") and bounds[i+1][0] != "Unknown"
                            and b <= bounds[i+1][0], "overlapping or unordered tenures")
    require(set(exceptions) <= ids, "unused precision exception")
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



# Carry the already approved authority in the existing Markdown members.
AUTHORITY_HEADING = "## Approved Home Arena History presentation"
AUTHORITY_MARKER = "APPROVED_HOME_ARENA_PRESENTATION_SHA256: "
AUTHORITY_KIND = "APPROVED_HOME_ARENA_PRESENTATION_V1"


def _sha(raw):
    return hashlib.sha256(raw).hexdigest()


def model_digest(model):
    return _sha(json.dumps(model, sort_keys=True, ensure_ascii=False,
                           separators=(",", ":")).encode("utf-8"))


def _approval_fields(document):
    require(isinstance(document, dict), "invalid approved card record")
    item = document.get("owner_card_approval", document)
    require(isinstance(item, dict), "invalid owner card approval")
    model_hash = item.get("model_sha256", item.get("card_model_sha256"))
    preview_hash = item.get("preview_sha256", item.get("card_preview_sha256"))
    exact_text = item.get("exact_text", item.get("owner_approval_text",
                         item.get("owner_response", item.get("owner_approval"))))
    checkpoint = item.get("approved_checkpoint", item.get("approved_card_checkpoint",
                          item.get("checkpoint")))
    require(all(isinstance(v, str) and re.fullmatch(r"[0-9a-f]{64}", v)
                for v in (model_hash, preview_hash)), "missing approved model/preview hash")
    require(isinstance(exact_text, str) and bool(exact_text.strip())
            and item.get("approved", True) is not False
            and checkpoint is not None, "missing exact owner card approval")
    return model_hash, preview_hash


def make_card_authority(school, model_raw, approval_raw):
    """Retain exact checkpoint bytes and reproduce the already-approved preview."""
    model = json.loads(model_raw.decode("utf-8"))
    preview = preview_text(model)
    approved_hash, preview_hash = _approval_fields(json.loads(approval_raw.decode("utf-8")))
    require(approved_hash in (_sha(model_raw), model_digest(model)),
            "approved arena model hash differs")
    require(_sha(preview.encode("utf-8")) == preview_hash,
            "approved arena preview hash differs")
    return {"kind": AUTHORITY_KIND, "school_key": school,
            "model_json": model_raw.decode("utf-8"),
            "approval_json": approval_raw.decode("utf-8"),
            "approval_sha256": _sha(approval_raw),
            "approved_model_sha256": approved_hash,
            "preview_sha256": preview_hash, "preview_text": preview}


def validate_card_authority(authority, school):
    require(isinstance(authority, dict) and authority.get("school_key") == school,
            "approved arena authority school mismatch")
    expected = make_card_authority(school, authority["model_json"].encode("utf-8"),
                                   authority["approval_json"].encode("utf-8"))
    require(authority == expected, "approved arena authority differs from original bytes")
    return json.loads(authority["model_json"])


def checkpoint_card_authority(archive, prefix, manifest, school):
    """Recover manifested final approval and model by exact hash, not display name.

    Pre-contract checkpoints without structured authority are unchanged.
    A present structured model or hash-bound final approval cannot fall back.
    """
    files = manifest["files"]
    records = ([dict(metadata, name=name) for name, metadata in files.items()]
               if isinstance(files, dict) else files)
    models, approvals = [], []
    for record in records:
        name = record["name"]
        if not name.endswith(".json"):
            continue
        raw = archive.read(prefix + name)
        try:
            value = json.loads(raw)
        except (UnicodeError, ValueError):
            continue
        if not isinstance(value, dict):
            continue
        is_model = set(value) in ({"rows", "note"}, {"rows", "note", "precision_exceptions"})
        is_approval = ("owner_card_approval" in value or
                       ("card" in name.lower() and "approval" in name.lower()))
        if not (is_model or is_approval):
            continue
        require(record.get("sha256") == _sha(raw), "unbound arena card member: " + name)
        if is_model:
            models.append(raw)
        if is_approval:
            item = value.get("owner_card_approval", value)
            if isinstance(item, dict) and any(k in item for k in
                    ("model_sha256", "card_model_sha256", "preview_sha256", "card_preview_sha256")):
                approvals.append((_approval_fields(value), raw))
    if not models and not approvals:
        return None
    require(approvals, "structured arena card has no manifested final owner approval")
    require(len({hashes for hashes, _ in approvals}) == 1,
            "ambiguous final arena card approval")
    hashes = approvals[0][0]
    matches = {raw for raw in models if hashes[0] in
               (_sha(raw), model_digest(json.loads(raw)))}
    require(len(matches) == 1, "approved arena model absent or ambiguous in checkpoint")
    linked = {json.loads(raw)["owner_card_approval"].get("approval_sha256")
              for _, raw in approvals if isinstance(json.loads(raw).get("owner_card_approval"), dict)}
    original = [raw for _, raw in approvals if _sha(raw) in linked]
    candidates = original or [raw for _, raw in approvals]
    return make_card_authority(school, next(iter(matches)), sorted(candidates)[0])


def card_authority_marker(authority):
    return "\n- " + AUTHORITY_MARKER + model_digest(authority) + "\n" if authority else ""


def card_authority_block(authority):
    if authority is None:
        return ""
    return ("\n" + AUTHORITY_HEADING + "\n\n" + chr(96)*3 + "json\n"
            + json.dumps(authority, sort_keys=True, indent=2, ensure_ascii=False)
            + "\n" + chr(96)*3 + "\n")


def read_card_authority(source_notes, school, *, notes=None):
    lines = source_notes.splitlines()
    positions = [i for i, line in enumerate(lines) if line.strip() == AUTHORITY_HEADING]
    markers = ([line.strip().removeprefix("- ").removeprefix(AUTHORITY_MARKER)
                for line in notes.splitlines() if line.strip().removeprefix("- ").startswith(AUTHORITY_MARKER)]
               if notes is not None else None)
    if not positions:
        require(not markers, "approved arena card model missing from package")
        return None
    require(len(positions) == 1, "duplicate approved arena card authority")
    start = positions[0] + 1
    while start < len(lines) and not lines[start].strip():
        start += 1
    require(start < len(lines) and lines[start] == chr(96)*3 + "json",
            "invalid approved arena card evidence block")
    end = lines.index(chr(96)*3, start + 1)
    authority = json.loads("\n".join(lines[start + 1:end]))
    validate_card_authority(authority, school)
    if markers is not None:
        require(markers == [model_digest(authority)], "approved arena card package marker differs")
    return authority


def rebase_approved_model(model, bindings):
    """Only the already authenticated Phase 0 physical identity mapping may change."""
    import copy
    validate_model(model)
    rebased = copy.deepcopy(model)
    mapping = {}
    for row in rebased["rows"]:
        source = row["venue_id"]
        matches = [item["final_venue_id"] for item in bindings
                   if source in (item["research_venue_key"], item["research_venue_id"],
                                 item.get("approved_card_research_key"))]
        require(len(matches) == 1 and re.fullmatch(r"VEN-\d+", matches[0]),
                "approved arena physical identity not uniquely rebound: " + source)
        mapping[source] = matches[0]
        row["venue_id"] = matches[0]
    require(set(mapping.values()) == {item["final_venue_id"] for item in bindings},
            "approved arena physical population differs from sealed chronology")
    if "precision_exceptions" in rebased:
        rebased["precision_exceptions"] = {
            mapping[key]: value for key, value in rebased["precision_exceptions"].items()}
    validate_model(rebased)
    require(preview_text(rebased) == preview_text(model), "arena card text changed during rebase")
    return rebased


def _committed(repo, ref, path):
    from card_presentation import git
    if not git(repo, "ls-tree", ref, "--", path):
        return None
    return git(repo, "show", ref + ":" + path)


def verify_approved_card(repo, ref, school, *, allow_mismatch=False):
    """Exact committed renderer proof. Only a technical Preview may report drift
    instead of raising, to permit the existing guarded presentation refresh.
    """
    from card_presentation import git, render_card_state
    from home_chronology_publication_authority import SEALED_FIELD
    from onboarding_plan import canonical_json, sha256_text
    require(re.fullmatch(r"[0-9a-f]{40}", ref)
            and re.fullmatch(r"[a-z0-9-]+", school), "exact arena release identity required")
    prefix = "schools/" + school + "/"
    source = _committed(repo, ref, prefix + "source-notes.md")
    notes = _committed(repo, ref, prefix + "notes.md")
    authority = read_card_authority((source or b"").decode("utf-8-sig"), school,
                                    notes=(notes or b"").decode("utf-8-sig"))
    if authority is None:
        return None
    model = validate_card_authority(authority, school)
    paths = git(repo, "ls-tree", "-r", "--name-only", ref, "--",
                "data/reconciliation/onboarding-decisions").decode().splitlines()
    pattern = re.compile(r"data/reconciliation/onboarding-decisions/" + re.escape(school) + r"-[0-9a-f]{12}\.json")
    candidates = []
    for path in paths:
        if not pattern.fullmatch(path):
            continue
        plan = json.loads(git(repo, "show", ref + ":" + path))
        proof = plan.get(SEALED_FIELD, {}).get("identity_proof", {})
        if proof.get("source_notes_sha256") == _sha(source):
            candidates.append((path, plan, proof))
    require(len(candidates) == 1, "approved arena model lacks unique sealed chronology binding")
    path, plan, proof = candidates[0]
    unhashed = dict(plan)
    digest = unhashed.pop("approved_plan_hash", "")
    require(plan.get("school_key") == proof.get("school_key") == school
            and path.endswith("-" + digest[:12] + ".json")
            and sha256_text(canonical_json(unhashed)) == digest
            and plan["input_fingerprint"]["files"].get(prefix + "source-notes.md") == _sha(source),
            "approved arena authority not bound to exact sealed input")
    rebased = rebase_approved_model(model, proof.get("card_physical_bindings", proof["physical_bindings"]))
    raw = git(repo, "show", ref + ":site/index.html")
    rendered = render_card_state(repo, ref, school, raw, {})
    result = {"status": "PASS", "school_key": school, "ref": ref,
              "approved_model_sha256": authority["approved_model_sha256"],
              "model_sha256": model_digest(rebased), "preview_sha256": authority["preview_sha256"],
              "rows": len(rebased["rows"]), "desktop_mobile_equivalence": "PASS"}
    try:
        verify_rendered(rebased, rendered)
    except ValueError as exc:
        if not allow_mismatch:
            raise
        result.update(status="CORRECTION_REQUIRED", desktop_mobile_equivalence="FAIL",
                      detail=str(exc), rebased_model=rebased)
    return result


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
