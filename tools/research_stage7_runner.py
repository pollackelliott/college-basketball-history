#!/usr/bin/env python3
"""Run permanent expansion Freeze authoring and independent verification.

The caller supplies already-adjudicated delta support/accounting files, not a
new Research algorithm. The accepted Stage 6 package is carried losslessly;
only its exact game and notes bytes are copied into the flat delta. The
original terminal checkpoint stays immutable at its authority locator.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import os
import re
import subprocess
import tempfile
import zipfile
from pathlib import Path, PurePosixPath

from all_history_expansion_freeze import (
    PAYLOAD_MEMBERS, PAYLOAD_MEMBERS_V2, INHERITED_PACKAGE_MEMBERS,
    freeze_expansion, verify_expansion,
)

REQUEST = ".github/research-stage7-freeze-request.json"
PREFIX = "research/checkpoint-transport-requests/stage7/"
CANDIDATE_REF = PREFIX + "candidate-validation"
SCOPED_CANDIDATE_PREFIX = PREFIX + "candidate/"
CANDIDATE_PATHS = {
    "tools/research_stage7_runner.py",
    "tests/test_research_stage7_runner.py",
    ".github/workflows/research-checkpoint-directory-transport.yml",
    "docs/research-portable-execution.md",
}
VENUE_ROLE_COMPATIBILITY_PATHS = {
    "tools/expansion_venue_relationships.py",
    "tests/test_expansion_venue_relationships.py",
    "tools/research_stage7_runner.py",
    "tests/test_research_stage7_runner.py",
    ".github/workflows/research-checkpoint-directory-transport.yml",
}
STATUS = "COMPLETE_PRE_FREEZE_SELF_CHALLENGE_PASS"
SHA = re.compile("[0-9a-f]{40}")
DIGEST = re.compile("[0-9a-f]{64}")
REQ_KEYS = {
    "mode", "protected_main_sha", "runtime_sha", "research_base_sha",
    "school_key", "researched_inception_season", "stage6_commit",
    "stage6_receipt_path", "stage6_receipt_blob", "stage6_checkpoint_sha256",
    "owner_scan_commit", "owner_scan_path", "owner_scan_blob",
    "input_commit", "input_path", "input_blob", "input_sha256",
}


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args])


def gittext(repo, *args):
    return git(repo, *args).decode().strip()


def safe_research_path(path):
    require(isinstance(path, str) and path.startswith("research/")
            and "\\" not in path and all(p not in ("", ".", "..")
                                        for p in path.split("/")),
            "invalid Research input path")
    return path


def read_git_blob(repo, commit, path, expected):
    safe_research_path(path)
    require(gittext(repo, "rev-parse", f"{commit}:{path}") == expected,
            "Git input blob mismatch: " + path)
    require(gittext(repo, "cat-file", "-t", expected) == "blob",
            "Research input must be a Git blob")
    return git(repo, "show", f"{commit}:{path}")


def live_main(repo):
    return gittext(repo, "ls-remote", "origin", "refs/heads/main").split()[0]


# Stage 7 reads inherited basketball data from the immutable Research base.
# Only explicitly classified forward-main changes may coexist with this runtime.
TARGET_REFERENCE_KEYS = {
    "data/reference/programs.csv": "program_key",
    "data/reference/program-accomplishments.csv": "program_key",
    "data/reference/program-top-level-scope.csv": "school",
    "data/reference/historical-season-accounting.csv": "program_key",
}
ACCOUNTING_REGISTRY = "data/reference/early-history-accounting-authorities.json"
BASELINE_ONLY_REFERENCE_PATHS = {
    "data/reference/conferences.csv",
    "data/reference/venues.csv",
    "data/reference/venue-names.csv",
    "data/reference/program-display-labels.csv",
}


def target_csv_projection(repo, commit, path, field, school):
    reader = csv.DictReader(io.StringIO(git(repo, "show", commit + ":" + path).decode("utf-8-sig")))
    require(reader.fieldnames and field in reader.fieldnames
            and len(reader.fieldnames) == len(set(reader.fieldnames)),
            "invalid reference schema: " + path)
    rows = list(reader)
    require(all(None not in row and all(v is not None for v in row.values()) for row in rows),
            "invalid reference row: " + path)
    return reader.fieldnames, [row for row in rows if row[field] == school]


def target_registry_projection(repo, commit, school):
    registry = json.loads(git(repo, "show", commit + ":" + ACCOUNTING_REGISTRY))
    require(registry.get("schema_version") == 1
            and registry.get("authority_type") == "OWNER_APPROVED_EARLY_HISTORY_ACCOUNTING_CLOSEOUT"
            and isinstance(registry.get("cases"), list),
            "invalid accounting registry")
    cases = [case for case in registry["cases"] if case.get("school_key") == school]
    require(len(cases) <= 1, "duplicate target accounting authority")
    return {**registry, "cases": cases}


def require_compatible_main(repo, req):
    """Keep the bound runtime; require compatible first-parent main ancestry."""
    bound, school = req["protected_main_sha"], req["school_key"]
    observed = live_main(repo)
    require(SHA.fullmatch(observed), "invalid observed protected main")
    if observed == bound:
        return observed
    git(repo, "fetch", "--no-tags", "origin", observed)
    require(bound in gittext(repo, "rev-list", "--first-parent", observed).splitlines(),
            "protected main moved outside bound first-parent history")
    changed = git(repo, "diff", "--no-renames", "--name-only", "-z", bound, observed).decode().split("\0")
    for path in filter(None, changed):
        if path in TARGET_REFERENCE_KEYS:
            field = TARGET_REFERENCE_KEYS[path]
            require(target_csv_projection(repo, bound, path, field, school)
                    == target_csv_projection(repo, observed, path, field, school),
                    "target reference authority changed: " + path)
        elif path == ACCOUNTING_REGISTRY:
            require(target_registry_projection(repo, bound, school)
                    == target_registry_projection(repo, observed, school),
                    "target accounting authority changed")
        elif path.startswith("schools/"):
            require(path.split("/")[1] != school, "target school package changed")
        elif (path.startswith(("site/", "data/canonical/", "data/evidence/", "data/reconciliation/"))
              or path in BASELINE_ONLY_REFERENCE_PATHS
              or path == "tests/test_program_display_labels.py"):
            pass  # Not current inputs to the permanent Stage 7 writer.
        else:
            raise ValueError("protected main moved with unclassified/runtime/policy path: " + path)
    return observed


def candidate_ref(req):
    return (SCOPED_CANDIDATE_PREFIX + req["school_key"] + "/"
            + req["runtime_sha"] + "/" + req["input_sha256"])


def validate_request(req):
    require(isinstance(req, dict) and set(req) == REQ_KEYS, "invalid request fields")
    for key in REQ_KEYS:
        require(isinstance(req[key], str), "request fields must be strings")
    for key in ("protected_main_sha", "runtime_sha", "research_base_sha",
                "stage6_commit", "stage6_receipt_blob", "owner_scan_commit",
                "owner_scan_blob", "input_commit", "input_blob"):
        require(SHA.fullmatch(req[key]), "invalid Git SHA: " + key)
    for key in ("stage6_checkpoint_sha256", "input_sha256"):
        require(DIGEST.fullmatch(req[key]), "invalid digest: " + key)
    for key in ("stage6_receipt_path", "owner_scan_path", "input_path"):
        safe_research_path(req[key])
    require(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", req["school_key"]),
            "invalid school key")
    require(not req["researched_inception_season"] or re.fullmatch(
        r"[0-9]{4}-[0-9]{4}", req["researched_inception_season"]), "invalid inception")
    require(req["mode"] in ("STAGE7_FREEZE", "STAGE7_FREEZE_CANDIDATE_VALIDATION"),
            "invalid Stage 7 mode")


def authenticate_runtime(repo, req, ref):
    validate_request(req)
    require(ref.startswith(PREFIX), "outside Stage 7 request namespace")
    main, runtime = req["protected_main_sha"], req["runtime_sha"]
    require(gittext(repo, "rev-parse", "--is-shallow-repository") == "false",
            "fresh genuine full Git history required")
    observed = require_compatible_main(repo, req)
    require(gittext(repo, "show", "-s", "--format=%P", "HEAD") == runtime,
            "request must have exactly the bound runtime parent")
    require(set(gittext(repo, "diff", "--name-only", runtime, "HEAD").splitlines()) == {REQUEST},
            "request commit contains extraneous changes")
    changed = set()
    if req["mode"] == "STAGE7_FREEZE":
        require(runtime == main and ref != CANDIDATE_REF
                and not ref.startswith(SCOPED_CANDIDATE_PREFIX), "production runtime mismatch")
    else:
        require(ref in (CANDIDATE_REF, candidate_ref(req)), "candidate outside exact school/runtime/input ref")
        require(gittext(repo, "show", "-s", "--format=%P", runtime) == main,
                "candidate must directly descend from exact main")
        changed = set(gittext(repo, "diff", "--name-only", main, runtime).splitlines())
        require(changed in (CANDIDATE_PATHS, VENUE_ROLE_COMPATIBILITY_PATHS),
                "candidate changed paths differ")
    # Authenticate every tracked runtime file by the exact request-only diff,
    # plus direct byte checks of the orchestration and permanent writer.
    for path in CANDIDATE_PATHS | changed | {
        "tools/all_history_expansion_freeze.py", "tools/expansion_venue_relationships.py"
    }:
        require((repo / path).read_bytes() == git(repo, "show", runtime + ":" + path),
                "runtime bytes differ: " + path)
    subprocess.run(["git", "-C", str(repo), "merge-base", "--is-ancestor",
                    req["research_base_sha"], main], check=True)
    return observed


def zip_members(raw):
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        names = z.namelist()
        require(len(names) == len(set(names)), "duplicate ZIP member")
        for name in names:
            p = PurePosixPath(name)
            require(not p.is_absolute() and "\\" not in name and
                    all(x not in ("", ".", "..") for x in name.split("/")),
                    "unsafe ZIP member")
        require(sum(i.file_size for i in z.infolist()) <= 100 * 1024 * 1024,
                "input exceeds bounded uncompressed size")
        require(z.testzip() is None, "ZIP CRC failure")
        return {n: z.read(n) for n in names}


def csv_rows(raw):
    reader = csv.DictReader(io.StringIO(raw.decode("utf-8"), newline=""))
    require(reader.fieldnames and len(set(reader.fieldnames)) == len(reader.fieldnames),
            "invalid CSV header")
    rows = list(reader)
    require(all(None not in r and all(v is not None for v in r.values()) for r in rows),
            "malformed CSV row")
    return rows


def expansion_notes(original, req):
    """Retain accepted notes exactly; append only request-bound Freeze metadata.

    The permanent writer independently authenticates the base and competitive
    inception (including the registered uncertain-inception contract). This
    projection cannot create or override historical authority.
    """
    inception = req["researched_inception_season"] or "unknown"
    suffix = (
        "\n\n## Expansion Freeze authority\n\n"
        + "research_base_sha: " + req["research_base_sha"] + "\n"
        + "Competitive varsity inception: " + inception + "\n"
        + "The baseline is inherited; this Freeze certifies only the accepted "
          "supplemental Research.\n"
    )
    return original + suffix.encode("utf-8")


def bind_inputs(req, raw, receipt, owner):
    """Authenticate exact already-approved inputs; no historical decisions."""
    require(sha(raw) == req["input_sha256"], "input archive digest mismatch")
    school, base = req["school_key"], req["research_base_sha"]
    require(receipt["school_key"] == school and receipt["stage"] == "STAGE_6"
            and receipt["status"] == STATUS and receipt["stage6_complete"] is True
            and receipt["permanent_acceptance"]["status"] == "PASS"
            and receipt["independent_readback"]["status"] == "PASS",
            "not independently verified terminal Stage 6 authority")
    terminal = receipt["terminal_checkpoint"]
    require(terminal["sha256"] == req["stage6_checkpoint_sha256"]
            and receipt["owner_scan_approval"] == req["owner_scan_commit"],
            "Stage 6 checkpoint or owner approval binding mismatch")
    require(owner["school_key"] == school and owner["stage"] == "STAGE_5"
            and owner["status"] == "COMPLETE_OWNER_NON_D1_SANITY_SCAN_APPROVED"
            and owner["owner_non_d1_scan_approved"] is True,
            "missing accepted owner NON_D1 scan")
    files = zip_members(raw)
    special = {"stage6-checkpoint-manifest.json", "stage6-status.json",
               "stage6-research-package.zip", "owner-scan.csv"}
    direct = {"expansion-source-games.csv": "source-games.csv",
              "expansion-notes.md": "notes.md",
              "expansion-source-notes.md": "source-notes.md"}
    extra_v1 = set(PAYLOAD_MEMBERS) - set(direct)
    extra_v2 = set(PAYLOAD_MEMBERS_V2) - set(direct)
    require(set(files) in (special | extra_v1, special | extra_v2),
            "execution input member population differs from contract")
    manraw = files["stage6-checkpoint-manifest.json"]
    require(sha(manraw) == terminal["manifest_sha256"], "Stage 6 manifest digest mismatch")
    manifest = json.loads(manraw)
    require(manifest["school_key"] == school and manifest["research_base_sha"] == base
            and manifest["stage"] == "STAGE_6" and manifest["status"] == STATUS,
            "Stage 6 manifest identity mismatch")
    records = {r["name"]: r for r in manifest["files"]}
    require(len(records) == len(manifest["files"]), "duplicate Stage 6 manifest records")
    for name in ("stage6-status.json", "stage6-research-package.zip"):
        record = records[name]
        require(record["sha256"] == sha(files[name]) and record["bytes"] == len(files[name]),
                "Stage 6 member binding mismatch: " + name)
    status = json.loads(files["stage6-status.json"])
    package_sha = sha(files["stage6-research-package.zip"])
    require(package_sha == terminal["accepted_six_file_sha256"]
            == manifest["six_file_package_sha256"] == status["six_file_package_sha256"],
            "accepted package digest mismatch")
    require(status["school_key"] == school and status["research_base_sha"] == base
            and status["status"] == STATUS and status["research_acceptance"] == "PASS"
            and status["owner_non_d1_scan_approved"] is True
            and status["owner_scan_approval_commit"] == req["owner_scan_commit"],
            "Stage 6 status authority mismatch")
    require(sha(files["owner-scan.csv"]) == owner["owner_approval"]["csv_sha256"]
            == status["owner_scan_csv_sha256"], "owner scan bytes differ")
    package = zip_members(files["stage6-research-package.zip"])
    require(set(package) == set(INHERITED_PACKAGE_MEMBERS), "accepted package member mismatch")
    games = csv_rows(package["source-games.csv"])
    require(len(games) == status["source_games_rows"]
            == receipt["permanent_acceptance"]["games"],
            "accepted game count mismatch")
    require(len({r["source_game_id"] for r in games}) == len(games)
            and all(r["source_program_key"] == school for r in games),
            "accepted game identity mismatch")
    # Exact game and source-note bytes enter the writer unchanged. General
    # notes retain their original bytes with only request-bound metadata appended.
    payload = {name: package[old] for name, old in direct.items()}
    payload["expansion-notes.md"] = expansion_notes(package["notes.md"], req)
    payload.update({name: files[name] for name in set(files) - special})
    scan_rows = csv_rows(files["owner-scan.csv"])
    approved = {r["canonical_opponent_key"]: r for r in scan_rows}
    require(len(approved) == len(scan_rows), "duplicate approved owner scan key")
    for row in csv_rows(payload["expansion-non-d1-scan.csv"]):
        prior = approved.get(row["opponent_key"])
        require(prior is not None and row["supplemental_game_count"] == prior["game_count"],
                "Freeze scan differs from approved owner scan")
    # Every supplemental source label/key and physical candidate is represented.
    opp = csv_rows(package["opponents.csv"])
    supports = csv_rows(payload["expansion-opponents.csv"])
    identity = lambda r: (r["source_opponent_label"], r["canonical_opponent_key"])
    require({identity(r) for r in opp} == {identity(r) for r in supports},
            "accepted opponent support population differs")
    by_opp = {identity(r): r for r in opp}
    for row in supports:
        prior = by_opp[identity(row)]
        candidate = json.loads(row["candidate_row_json"])
        require(all(candidate[k] == prior[k] for k in (
            "source_program_key", "source_opponent_label", "canonical_opponent_key",
            "canonical_opponent_name", "current_d1")), "opponent identity drift")
        if row["support_action"] == "NEW_SUPPLEMENTAL":
            require(candidate == prior, "new opponent support differs from accepted row")
    venues = csv_rows(package["venues.csv"])
    vsupports = csv_rows(payload["expansion-venues.csv"])
    require({r["venue_key"] for r in venues} == {r["venue_key"] for r in vsupports},
            "accepted physical venue population differs")
    for row in vsupports:
        candidate = json.loads(row["candidate_row_json"])
        same = [v for v in venues if v["venue_key"] == row["venue_key"]]
        require(any(all(candidate[k] == v[k] for k in (
            "source_program_key", "venue_key", "venue_id", "canonical_name", "city", "state"))
                    for v in same), "accepted physical venue identity drift")
        if row["support_action"] == "NEW_SUPPLEMENTAL":
            require(candidate in same, "new venue support differs from accepted row")
    return payload, package_sha


def load_inputs(repo, req):
    receipt = json.loads(read_git_blob(repo, req["stage6_commit"],
                          req["stage6_receipt_path"], req["stage6_receipt_blob"]))
    owner = json.loads(read_git_blob(repo, req["owner_scan_commit"],
                        req["owner_scan_path"], req["owner_scan_blob"]))
    raw = read_git_blob(repo, req["input_commit"], req["input_path"], req["input_blob"])
    return bind_inputs(req, raw, receipt, owner)


def report_identity(req, package_sha, report, mode):
    require(report["school_key"] == req["school_key"]
            and report["research_base_sha"] == req["research_base_sha"],
            "Freeze report identity mismatch")
    return {"execution_mode": req["mode"], "operation": mode,
            "protected_main_sha": req["protected_main_sha"],
            "runtime_sha": req["runtime_sha"], "input_sha256": req["input_sha256"],
            "stage6_checkpoint_sha256": req["stage6_checkpoint_sha256"],
            "stage6_package_sha256": package_sha, "freeze": report,
            "candidate_only": req["mode"] != "STAGE7_FREEZE"}


def author(repo, req, payload, package_sha, out):
    out.mkdir(parents=True, exist_ok=False)
    with tempfile.TemporaryDirectory() as tmp:
        delta = Path(tmp)
        for name, raw in payload.items():
            (delta / name).write_bytes(raw)
        report = freeze_expansion(repo, req["school_key"], delta,
                  req["research_base_sha"], req["researched_inception_season"],
                  out / "expansion-research-freeze.zip")
    require(report["status"] == "EXPANSION_RESEARCH_FROZEN", "permanent writer failed")
    result = report_identity(req, package_sha, report, "AUTHOR")
    (out / "author-receipt.json").write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    return result


def independent_verify(repo, req, payload, package_sha, out):
    artifact = out / "expansion-research-freeze.zip"
    old = json.loads((out / "author-receipt.json").read_text())
    require(old == report_identity(req, package_sha, old["freeze"], "AUTHOR"),
            "author receipt differs from exact request")
    data = artifact.read_bytes()
    members = zip_members(data)
    require(set(members) == set(payload) | {"expansion-freeze.json"}
            and all(members[k] == v for k, v in payload.items()),
            "Freeze payload differs from authenticated execution input")
    report = verify_expansion(repo, artifact)
    require(report["status"] == "VERIFIED_EXPANSION_RESEARCH_FROZEN"
            and sha(data) == report["zip_sha256"] == old["freeze"]["zip_sha256"]
            and report["manifest_sha256"] == old["freeze"]["manifest_sha256"]
            and report["supplemental_source_game_count"]
                == old["freeze"]["supplemental_source_game_count"],
            "independent permanent verification differs")
    result = report_identity(req, package_sha, report, "INDEPENDENT_VERIFY")
    (out / "independent-verification.json").write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=("author", "verify"))
    parser.add_argument("--repo", type=Path, default=Path("."))
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    repo = args.repo.resolve()
    req = json.loads((repo / REQUEST).read_text())
    validate_request(req)
    # Full history is fetched by checkout; exact side-branch data refs are
    # fetched directly rather than packaging Git objects for a local import.
    for commit in {req["stage6_commit"], req["owner_scan_commit"], req["input_commit"]}:
        subprocess.run(["git", "-C", str(repo), "fetch", "--no-tags", "origin", commit], check=True)
    observed_start = authenticate_runtime(repo, req, os.environ["GITHUB_REF_NAME"])
    payload, package_sha = load_inputs(repo, req)
    fn = author if args.operation == "author" else independent_verify
    result = fn(repo, req, payload, package_sha, args.output_dir.resolve())
    observed_end = require_compatible_main(repo, req)
    compatibility = {"bound_main": req["protected_main_sha"], "observed_start": observed_start,
                     "observed_end": observed_end, "runtime_sha": req["runtime_sha"],
                     "school_key": req["school_key"], "status": "PASS"}
    (args.output_dir / ("main-compatibility-" + args.operation + ".json")).write_text(
        json.dumps(compatibility, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
