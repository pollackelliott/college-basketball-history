"""Authenticate and execute the permanent Stage 4 coordinator; verify its transport.

No historical projection or acceptance logic is implemented here. The permanent
coordinator owns all acceptance decisions. The verifier authenticates its output
bytes, exact parent and owner-scan boundary on a separate runner.
"""
import argparse
import hashlib
import json
import re
import subprocess
import sys
import zipfile
from pathlib import Path

from research_checkpoint_directory_transport import (
    ORIGINAL_TRANSPORT_MANIFEST, ORIGINAL_ZIP_KIND, original_zip_identity, safe_path,
)

from research_stage7_runner import require_compatible_main

REQUEST_PREFIX = "research/checkpoint-transport-requests/"
STAGE4_CANDIDATE_REFS = {
    "STAGE4_AUTHOR_CANDIDATE_VALIDATION": "stage4-author-candidate-validation",
    "CANDIDATE_VALIDATION": "candidate-validation",
    "PREFLIGHT_CANDIDATE_VALIDATION": "preflight-candidate-validation",
}
SCOPED_PREFIX = REQUEST_PREFIX + "stage4/candidate/"


def stage4_candidate_ref(req):
    mode = req["validation_mode"]
    require(mode in STAGE4_CANDIDATE_REFS, "not a Stage 4 candidate mode")
    identity = req.get("checkpoint_sha256", req["manifest_blob_sha"])
    return (SCOPED_PREFIX + STAGE4_CANDIDATE_REFS[mode] + "/"
            + req["school_key"] + "/" + req["runtime_sha"] + "/" + identity)


def validate_stage4_ref(req, ref):
    require(ref.startswith(REQUEST_PREFIX), "outside checkpoint request namespace")
    mode = req["validation_mode"]
    if mode in STAGE4_CANDIDATE_REFS:
        require(ref in (REQUEST_PREFIX + STAGE4_CANDIDATE_REFS[mode],
                        stage4_candidate_ref(req)), "candidate outside exact scoped ref")
    else:
        require(mode in ("PROTECTED_MAIN", "STAGE4_AUTHOR")
                and not ref.startswith(SCOPED_PREFIX)
                and ref not in {REQUEST_PREFIX + name for name in STAGE4_CANDIDATE_REFS.values()},
                "production request on candidate ref")


def require_stage4_main(repo, req):
    """Direct remote Stage 4 only: retain the exact bound main and runtime.

    Its checkpoint authoring and expansion coverage read immutable inputs.
    The additional current frozen-home-venue-exceptions.csv authority is not
    on the Stage 7 compatibility allowlist, so any change to it fails closed.
    Do not extend this to the legacy bundle transport or Integration.
    """
    require(git(repo, "rev-parse", "--is-shallow-repository") == "false",
            "fresh genuine full Git history required")
    return require_compatible_main(repo, req)


COMPLETE = "COMPLETE_OWNER_NON_D1_SANITY_SCAN_READY"
PACKAGE = {"source-games.csv", "opponents.csv", "venues.csv", "conferences.csv",
           "notes.md", "source-notes.md"}
PROOF = "stage4-execution-proof.json"
MODES = {"STAGE4_AUTHOR", "STAGE4_AUTHOR_CANDIDATE_VALIDATION"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def read_json(path):
    return json.loads(path.read_bytes())


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args], text=True).strip()


def zip_members(path):
    with zipfile.ZipFile(path) as z:
        names = z.namelist()
        require(len(names) == len(set(names)) and not z.testzip(), "invalid ZIP members")
        for name in names:
            safe_path(name)
        return {name: z.read(name) for name in names}


def input_identity(req, out):
    require(req["validation_mode"] in MODES, "not an authoring request")
    for key in ("protected_main_sha", "runtime_sha", "research_base_sha",
                "checkpoint_commit", "manifest_blob_sha"):
        require(re.fullmatch("[0-9a-f]{40}", req[key]), "invalid Git identity")
    require(re.fullmatch("[0-9a-f]{64}", req["checkpoint_sha256"]), "invalid input digest")
    require(re.fullmatch("[a-z0-9]+(?:-[a-z0-9]+)*", req["school_key"]), "invalid school")
    require(read_json(out / "request.json") == req, "request mismatch")
    transport = read_json(out / "checkpoint-transport.json")
    for key in ("checkpoint_commit", "checkpoint_path", "manifest_blob_sha",
                "research_base_sha", "school_key"):
        require(transport.get(key) == req[key], "transport identity mismatch: " + key)
    parent = out / "stage3b-checkpoint.zip"
    require(transport.get("status") == "PASS" and
            digest(parent.read_bytes()) == transport.get("checkpoint_zip_sha256") ==
            req["checkpoint_sha256"], "input hash mismatch")
    if "transport_kind" in transport:
        require(transport["transport_kind"] == ORIGINAL_ZIP_KIND, "unknown checkpoint transport kind")
        proof, manifest = original_zip_identity(
            parent.read_bytes(), (out / ORIGINAL_TRANSPORT_MANIFEST).read_bytes(),
            commit=req["checkpoint_commit"], directory=req["checkpoint_path"],
            manifest_blob=req["manifest_blob_sha"],
        )
        require(proof == transport, "original checkpoint transport proof mismatch")
        return parent, manifest
    require(not (out / ORIGINAL_TRANSPORT_MANIFEST).exists(), "unexpected original checkpoint transport manifest")
    members = zip_members(parent)
    raw = members.pop("checkpoint-manifest.json")
    manifest = json.loads(raw)
    require(digest(raw) == transport.get("manifest_sha256"), "input manifest digest mismatch")
    records = manifest["files"]
    require(set(records) == set(members), "input manifest population mismatch")
    for name, data in members.items():
        require(records[name]["sha256"] == digest(data) and records[name]["bytes"] == len(data),
                "input manifest member mismatch: " + name)
    require(manifest.get("school_key") == req["school_key"] and
            manifest.get("research_base_sha") == req["research_base_sha"] and
            manifest.get("stage3b_complete") is True and manifest.get("status") == "COMPLETE",
            "input is not exact terminal Stage 3B authority")
    return parent, manifest


def output_identity(req, out):
    parent, parent_manifest = input_identity(req, out)
    base = out / "stage4"
    close = base / "closeout"
    status = read_json(close / "stage4-status.json")
    author = read_json(base / "stage4-status.json")
    require(author.get("status") == COMPLETE and author.get("closeout") == status and
            author.get("stage3b_checkpoint_sha256") == req["checkpoint_sha256"] and
            author.get("school_key") == req["school_key"] and
            author.get("research_base_sha") == req["research_base_sha"] and
            author.get("repository_mutations") == 0, "authoring status mismatch")
    require(status.get("status") == COMPLETE and status.get("school_key") == req["school_key"] and
            status.get("protected_main_sha") == req["protected_main_sha"] and
            status.get("research_base_sha") == req["research_base_sha"] and
            status.get("source_stage3b_complete_checkpoint_sha256") == req["checkpoint_sha256"] and
            status.get("package_qa") == "PASS" and status.get("research_acceptance_contract_qa") == "PASS" and
            status.get("owner_non_d1_scan_ready") is True and
            status.get("owner_non_d1_scan_approved") is False and
            status.get("stage5_started") is False and status.get("repository_mutations") == 0,
            "closeout status or owner boundary mismatch")
    cp = close / (req["school_key"] + "-stage4-complete-checkpoint.zip")
    package = close / "stage4-research-package.zip"
    ch, ph = digest(cp.read_bytes()), digest(package.read_bytes())
    require(ch == status.get("checkpoint_sha256") and ph == status.get("six_file_package_sha256"),
            "output ZIP hash mismatch")
    members = zip_members(cp)
    manifest_raw = members.pop("checkpoint-manifest.json")
    cm = json.loads(manifest_raw)
    records = cm["files"]
    require(isinstance(records, list) and len(records) == len(members) and
            {r["name"] for r in records} == set(members), "output manifest population mismatch")
    for r in records:
        data = members[r["name"]]
        require(r["sha256"] == digest(data) and r["bytes"] == len(data),
                "output manifest member mismatch: " + r["name"])
    require(cm.get("status") == COMPLETE and cm.get("stage") == "STAGE_4" and
            cm.get("protected_main_sha") == req["protected_main_sha"] and
            cm.get("research_base_sha") == req["research_base_sha"] and
            cm.get("school_key") == req["school_key"] and
            cm.get("stage3b_parent_sha256") == req["checkpoint_sha256"] and
            cm.get("six_file_package_sha256") == ph, "output manifest authority mismatch")
    require(members["stage3b-complete-checkpoint.zip"] == parent.read_bytes() and
            members["stage4-research-package.zip"] == package.read_bytes(), "embedded archive mismatch")
    inner_status = json.loads(members["stage4-status.json"])
    require(inner_status == {k:v for k,v in status.items() if k not in {"checkpoint_path","checkpoint_sha256"}},
            "embedded terminal status mismatch")
    package_members = zip_members(package)
    require(set(package_members) == PACKAGE and all(members[n] == data for n,data in package_members.items()),
            "six-file package mismatch")
    for n in ("non-d1-owner-scan.csv", "non-d1-owner-scan.md", "stage4-parent-sanity-check.json",
              "stage4-research-check.json", "stage4-package-qa.json"):
        require(members[n] == (close / n).read_bytes(), "closeout evidence mismatch: " + n)
    if parent_manifest.get("workflow_kind") == "ALL_HISTORY_EXPANSION":
        n = "stage4-expansion-coverage-proof.json"
        require(members[n] == (close / n).read_bytes(), "expansion proof bytes mismatch")
        expansion = json.loads(members[n])
        require(status.get("expansion_coverage_proof") == "PASS" and expansion.get("status") == "PASS" and
                expansion.get("school_key") == req["school_key"] and
                expansion.get("research_base_sha") == req["research_base_sha"] and
                expansion.get("supplemental_game_count") == status["source_games_rows"] and
                expansion.get("publication_mutation") is False, "expansion proof mismatch")
    # Exact compatibility successor; independently bind the original parent,
    # full accepted package bytes and unchanged approved-scan population.
    from research_stage4_closeout import (
        BOISE_LOCATOR_PARENT_SHA256, BOISE_LOCATOR_PACKAGE_SHA256, BOISE_LOCATOR_SCAN_SHA256,
    )
    if req["school_key"] == "boise-state" and req["checkpoint_sha256"] == BOISE_LOCATOR_PARENT_SHA256:
        require(ph == BOISE_LOCATOR_PACKAGE_SHA256 and
                digest(members["non-d1-owner-scan.csv"]) == BOISE_LOCATOR_SCAN_SHA256,
                "Boise source-locator successor or owner scan mismatch")
    return {"status": "PASS", "validation_mode": req["validation_mode"],
            "protected_main_sha": req["protected_main_sha"], "execution_runtime_sha": req["runtime_sha"],
            "authoring_runtime_sha": req["runtime_sha"], "research_base_sha": req["research_base_sha"],
            "school_key": req["school_key"], "checkpoint_commit": req["checkpoint_commit"],
            "manifest_blob_sha": req["manifest_blob_sha"], "stage3b_checkpoint_sha256": req["checkpoint_sha256"],
            "stage4_checkpoint_sha256": ch, "six_file_package_sha256": ph,
            "stage4_manifest_sha256": digest(manifest_raw),
            "source_games_rows": status["source_games_rows"],
            "non_d1_owner_scan_distinct_identities": status["non_d1_owner_scan_distinct_identities"],
            "non_d1_owner_scan_games": status["non_d1_owner_scan_games"],
            "stage5_started": False, "repository_mutations": 0}


def run(req, out, repo):
    parent, _ = input_identity(req, out)
    main, base = req["protected_main_sha"], req["research_base_sha"]
    require(git(repo, "rev-parse", "HEAD") == req["runtime_sha"], "authoring checkout identity mismatch")
    if req["validation_mode"] == "STAGE4_AUTHOR":
        require(req["runtime_sha"] == main, "production authoring runtime mismatch")
    require(git(repo, "rev-parse", base + "^{commit}") == base, "missing immutable Research base")
    subprocess.run(["git","-C",str(repo),"merge-base","--is-ancestor",base,main], check=True)
    require(not git(repo, "status", "--porcelain", "--untracked-files=no"), "dirty authoring checkout")
    result = subprocess.run([sys.executable, str(repo / "tools/research_stage4.py"),
                             "author", req["school_key"], str(parent),
                             "--main-sha", main, "--output-dir", str(out / "stage4")],
                            cwd=repo)
    require(not git(repo, "status", "--porcelain", "--untracked-files=no"), "authoring mutated tracked files")
    require(result.returncode == 0, "permanent Stage 4 authoring did not pass")
    proof = output_identity(req, out)
    (out / PROOF).write_text(json.dumps(proof, indent=2, sort_keys=True) + "\n")
    return proof


def verify(req, out):
    proof = output_identity(req, out)
    require(read_json(out / PROOF) == proof, "execution proof mismatch")
    return proof


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("run", "verify"))
    parser.add_argument("--request", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--repo-root", type=Path)
    args = parser.parse_args()
    req = read_json(args.request)
    out = args.output_dir.resolve()
    if args.mode == "run":
        require(args.repo_root is not None, "exact authoring checkout required")
        proof = run(req, out, args.repo_root.resolve())
    else:
        proof = verify(req, out)
    print(json.dumps(proof, sort_keys=True))


if __name__ == "__main__":
    main()
