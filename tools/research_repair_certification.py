"""Trusted coordinator for a narrowly profiled off-main expansion repair.

The coordinator executes only from the independently checked-out bound main.
It does not issue an authoritative Freeze or admit a runtime. The candidate
author is isolated in a different read-only job; its receipt is not authority.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path

from research_repair_scope import scope_receipt, exact_commit, git, git_text, blob

REQUEST = ".github/research-stage7-freeze-request.json"
PROFILE = "EXPANSION_VENUE_RELATIONSHIPS_V1"
PATHS = ("tools/expansion_venue_relationships.py",
         "tests/test_expansion_venue_relationships.py")
DIGEST = re.compile(r"[0-9a-f]{64}")


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def request_identity(repo, request_sha, candidate_tree, profile):
    """Authenticate the exact request and allowed repair tree before execution."""
    from research_stage7_runner import validate_request
    require(profile == PROFILE, "unrecognized trusted repair profile")
    exact_commit(repo, request_sha)
    blob(repo, request_sha, REQUEST)
    raw = git(repo, "show", request_sha + ":" + REQUEST)
    req = json.loads(raw)
    validate_request(req)
    require(req["mode"] == "STAGE7_FREEZE_CANDIDATE_VALIDATION",
            "legacy candidate-only request required; no authority conversion")
    base, candidate = req["protected_main_sha"], req["runtime_sha"]
    require(git_text(repo, "rev-parse", "HEAD") == base,
            "trusted checkout is not exact bound main")
    require(git_text(repo, "rev-parse", "--is-shallow-repository") == "false",
            "full Git history required")
    require(not git_text(repo, "status", "--porcelain", "--untracked-files=no"),
            "dirty trusted runtime")
    require(git_text(repo, "show", "-s", "--format=%P", request_sha) == candidate,
            "request is not direct single-parent child of candidate")
    changed = git(repo, "diff", "--no-renames", "--name-only", "-z",
                  candidate, request_sha, "--").split(b"\0")
    require({x.decode() for x in changed if x} == {REQUEST},
            "request changes outside exact request path")
    # No candidate modifications to the workflow, verifier, policy or data.
    scope = scope_receipt(repo, base, candidate, candidate_tree, PATHS)
    for field in ("stage6_receipt_path", "owner_scan_path", "input_path"):
        require(req[field].startswith("research/" + req["school_key"] + "/"),
                "cross-school authority path")
    return req, {"kind": "EXACT_REPAIR_REQUEST_SCOPE_ONLY",
                 "profile": profile, "request_sha": request_sha,
                 "request_sha256": digest(raw), "scope": scope,
                 "school_key": req["school_key"], "input_sha256": req["input_sha256"],
                 "research_base_sha": req["research_base_sha"],
                 "stage6_checkpoint_sha256": req["stage6_checkpoint_sha256"],
                 "runtime_admitted": False, "research_frozen": False}


def authenticate(repo, request_sha, candidate_tree, profile):
    from research_stage7_runner import require_compatible_main, load_inputs
    req, scope = request_identity(repo, request_sha, candidate_tree, profile)
    observed = require_compatible_main(repo, req)
    for commit in {req["stage6_commit"], req["owner_scan_commit"],
                   req["input_commit"], req["research_base_sha"]}:
        exact_commit(repo, commit)
    subprocess.run(["git", "-C", str(repo), "merge-base", "--is-ancestor",
                    req["research_base_sha"], req["protected_main_sha"]], check=True)
    payload, package_sha = load_inputs(repo, req)
    scope["observed_main"] = observed
    scope["accepted_stage6_package_sha256"] = package_sha
    return req, scope, payload, package_sha


def independent_certificate(repo, request_sha, candidate_tree, profile, out):
    from research_stage7_runner import independent_verify, require_compatible_main
    req, scope, payload, package_sha = authenticate(repo, request_sha, candidate_tree, profile)
    # Do not extract or execute any candidate-supplied Python. Accept only
    # regular files with the exact expected author artifact population.
    require({p.name for p in out.iterdir()} ==
            {"author-receipt.json", "expansion-research-freeze.zip"},
            "unexpected author artifact population")
    for path in out.iterdir():
        require(path.is_file() and not path.is_symlink(),
                "nonregular author artifact")
    result = independent_verify(repo, req, payload, package_sha, out)
    require(result["candidate_only"] is True and
            result["freeze"]["status"] == "VERIFIED_EXPANSION_RESEARCH_FROZEN",
            "independent candidate acceptance failed")
    observed_end = require_compatible_main(repo, req)
    require(not git_text(repo, "status", "--porcelain", "--untracked-files=no"),
            "trusted runtime changed during verification")
    return {"kind": "TRUSTED_EXPANSION_REPAIR_CANDIDATE_CERTIFICATE",
            "status": "PASS", "request_scope": scope,
            "verifier_runtime": req["protected_main_sha"],
            "observed_main_end": observed_end, "independent_result": result,
            "candidate_only": True, "runtime_admitted": False,
            "research_frozen": False, "implementation_authorized": False}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("operation", choices=("preflight", "verify"))
    p.add_argument("--repo", type=Path, default=Path("."))
    p.add_argument("--request-sha", required=True)
    p.add_argument("--candidate-tree", required=True)
    p.add_argument("--profile", required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--artifact", type=Path)
    p.add_argument("--authority-commit")
    p.add_argument("--publication-packet", type=Path)
    args = p.parse_args()
    repo = args.repo.resolve()
    req, _ = request_identity(repo, args.request_sha, args.candidate_tree, args.profile)
    for commit in {req["stage6_commit"], req["owner_scan_commit"],
                   req["input_commit"], req["research_base_sha"]}:
        require(re.fullmatch("[0-9a-f]{40}", commit), "invalid authority commit")
        subprocess.run(["git", "-C", str(repo), "fetch", "--no-tags",
                        "origin", commit], check=True)
    if args.authority_commit:
        from research_repair_freeze_packet import read_authority, require_lane_head
        require(re.fullmatch("[0-9a-f]{40}", args.authority_commit), "invalid authority commit")
        subprocess.run(["git", "-C", str(repo), "fetch", "--no-tags", "origin", args.authority_commit], check=True)
        req, scope = request_identity(repo, args.request_sha, args.candidate_tree, args.profile)
        read_authority(repo, req, scope, args.authority_commit)
        require_lane_head(repo, req["school_key"], args.authority_commit)
    if args.operation == "preflight":
        require(args.publication_packet is None, "preflight cannot prepare publication")
        _, proof, _, _ = authenticate(repo, args.request_sha, args.candidate_tree,
                                      args.profile)
    else:
        require(args.artifact is not None, "exact author artifact required")
        proof = independent_certificate(repo, args.request_sha, args.candidate_tree,
                                        args.profile, args.artifact.resolve())
    args.output.write_text(json.dumps(proof, indent=2, sort_keys=True) + "\n")
    if args.publication_packet or (args.authority_commit and args.operation == "verify"):
        import os
        from research_repair_freeze_packet import prepare_packet, canonical
        require(args.operation == "verify" and args.authority_commit and args.publication_packet,
                "publication packet requires fresh verification and exact authority")
        exact_commit(repo, args.authority_commit)
        packet = prepare_packet(repo, req, proof, args.authority_commit,
                                args.artifact / "expansion-research-freeze.zip",
                                os.environ["GITHUB_RUN_ID"], os.environ["GITHUB_RUN_ATTEMPT"])
        args.publication_packet.write_bytes(canonical(packet))
        (args.publication_packet.parent / "freeze-receipt.json").write_bytes(canonical(packet["receipt"]))
    print(json.dumps(proof, sort_keys=True))


if __name__ == "__main__":
    main()
