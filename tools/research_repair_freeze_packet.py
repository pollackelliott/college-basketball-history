"""Prepare an exact school-lane Freeze publication packet after trusted verification.

No Git writes. Only the protected-main workflow may call prepare_packet for
operational use, after independently executing the permanent verifier in the
same job. Candidate certificates and prepared packets alone are not Freezes.
"""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
from pathlib import Path

from research_repair_scope import exact_commit, git, git_text, blob

SHA = re.compile("[0-9a-f]{40}")
DIGEST = re.compile("[0-9a-f]{64}")
SCHOOL = re.compile("[a-z0-9]+(?:-[a-z0-9]+)*")
AUTH_KEYS = {
    "schema_version", "kind", "school_key", "stage", "stage7_authorized",
    "owner_approval", "stage6_commit", "stage6_checkpoint_sha256",
    "request_sha", "request_sha256", "candidate_tree", "input_sha256",
    "research_base_sha", "protected_main_sha",
}


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, indent=2) + "\n").encode()


def authority_path(school):
    require(isinstance(school, str) and SCHOOL.fullmatch(school), "invalid school")
    return "research/" + school + "/stage7/repair-freeze-authorization.json"


def read_authority(repo, req, scope, authority_commit):
    school = req["school_key"]
    path = authority_path(school)
    exact_commit(repo, authority_commit)
    raw = git(repo, "show", authority_commit + ":" + path)
    oid = blob(repo, authority_commit, path)
    a = json.loads(raw)
    require(isinstance(a, dict) and set(a) == AUTH_KEYS,
            "invalid Stage 7 authority receipt fields")
    expected = {"schema_version": 1, "kind": "OWNER_AUTHORIZED_REPAIR_STAGE7",
                "school_key": school, "stage": "STAGE_7",
                "stage7_authorized": True,
                "stage6_commit": req["stage6_commit"],
                "stage6_checkpoint_sha256": req["stage6_checkpoint_sha256"],
                "request_sha": scope["request_sha"],
                "request_sha256": scope["request_sha256"],
                "candidate_tree": scope["scope"]["candidate_tree"],
                "input_sha256": req["input_sha256"],
                "research_base_sha": req["research_base_sha"],
                "protected_main_sha": req["protected_main_sha"]}
    require(a["stage7_authorized"] is True and
            all(a.get(k) == v for k, v in expected.items()),
            "authority does not bind exact Stage 7 request")
    owner = a["owner_approval"]
    require(isinstance(owner, dict) and set(owner) == {"decision", "provenance"}
            and owner["decision"] == "PROCEED_STAGE_7"
            and isinstance(owner["provenance"], str) and owner["provenance"].strip(),
            "explicit recorded Stage 7 owner decision required")
    # The lane's existing authorization chain, not a candidate assertion.
    parents = git_text(repo, "show", "-s", "--format=%P", authority_commit).split()
    require(len(parents) == 1, "authorization must have one lane predecessor")
    changes = git(repo, "diff", "--no-renames", "--name-only", "-z",
                  parents[0], authority_commit).split(b"\0")
    require({v.decode() for v in changes if v} == {path},
            "authorization commit must change only its receipt")
    subprocess.run(["git", "-C", str(repo), "merge-base", "--is-ancestor",
                    req["stage6_commit"], parents[0]], check=True)
    return {"commit": authority_commit, "path": path, "blob": oid,
            "sha256": sha(raw), "owner_approval": owner}


def require_lane_head(repo, school, expected):
    authority_path(school)
    ref = "refs/heads/research/" + school
    matches = git_text(repo, "ls-remote", "--refs", "origin", ref).splitlines()
    require(matches == [expected + "\t" + ref],
            "school Research head moved or is absent")
    return ref


def prepare_packet(repo, req, certificate, authority_commit, archive, run_id, attempt):
    """Use freshly generated trusted-job result, never an imported certificate."""
    require(certificate["kind"] == "TRUSTED_EXPANSION_REPAIR_CANDIDATE_CERTIFICATE"
            and certificate["status"] == "PASS"
            and certificate["candidate_only"] is True
            and certificate["runtime_admitted"] is False
            and certificate["research_frozen"] is False,
            "not an eligible independent candidate verification")
    scope = certificate["request_scope"]
    require(scope["school_key"] == req["school_key"]
            and scope["input_sha256"] == req["input_sha256"]
            and scope["research_base_sha"] == req["research_base_sha"]
            and scope["stage6_checkpoint_sha256"] == req["stage6_checkpoint_sha256"]
            and scope["scope"]["base"] == req["protected_main_sha"]
            and scope["scope"]["candidate"] == req["runtime_sha"]
            and certificate["verifier_runtime"] == req["protected_main_sha"],
            "certificate identity differs from request")
    independent = certificate["independent_result"]
    report = independent["freeze"]
    require(independent["candidate_only"] is True
            and independent["operation"] == "INDEPENDENT_VERIFY"
            and report["status"] == "VERIFIED_EXPANSION_RESEARCH_FROZEN"
            and report["school_key"] == req["school_key"]
            and report["research_base_sha"] == req["research_base_sha"],
            "not fresh permanent verification")
    require(archive.is_file() and not archive.is_symlink(), "missing regular Freeze ZIP")
    raw = archive.read_bytes()
    require(sha(raw) == report["zip_sha256"], "Freeze bytes differ from independent verification")
    require(str(run_id).isdigit() and str(attempt).isdigit(), "missing workflow identity")
    auth = read_authority(repo, req, scope, authority_commit)
    ref = require_lane_head(repo, req["school_key"], authority_commit)
    prefix = "research/" + req["school_key"] + "/stage7/repair-freeze/"
    # Prepared contents are publishable only under the installed policy and
    # exact connector CAS + fresh readback. The workflow never changes refs.
    receipt = {"schema_version": 1, "kind": "RESEARCH_REPAIR_FREEZE_RECEIPT",
               "status": "RESEARCH_FROZEN", "school_key": req["school_key"],
               "stage": "STAGE_7", "research_frozen": True,
               "authority": auth, "request_sha": scope["request_sha"],
               "candidate": req["runtime_sha"],
               "candidate_tree": scope["scope"]["candidate_tree"],
               "protected_main_sha": req["protected_main_sha"],
               "research_base_sha": req["research_base_sha"],
               "stage6_checkpoint_sha256": req["stage6_checkpoint_sha256"],
               "input_sha256": req["input_sha256"],
               "accepted_stage6_package_sha256": scope["accepted_stage6_package_sha256"],
               "freeze_sha256": report["zip_sha256"],
               "manifest_sha256": report["manifest_sha256"],
               "games": report["supplemental_source_game_count"],
               "trusted_verifier": certificate["verifier_runtime"],
               "certificate_sha256": sha(canonical(certificate)),
               "workflow_run": str(run_id), "workflow_attempt": str(attempt),
               "current_main_rebase_required_before_tracked_phase0": True,
               "implementation_authorized": False}
    return {"kind": "PREPARED_RESEARCH_FREEZE_PUBLICATION_PACKET",
            "status": "PREPARED_NOT_PUBLISHED", "research_frozen": False,
            "runtime_admitted": False, "implementation_authorized": False,
            "expected_ref": ref, "expected_parent": authority_commit,
            "archive_path": prefix + "expansion-research-freeze.zip",
            "receipt_path": prefix + "freeze-receipt.json",
            "certificate_path": prefix + "trusted-candidate-certificate.json",
            "archive_sha256": sha(raw), "receipt_sha256": sha(canonical(receipt)),
            "certificate_sha256": sha(canonical(certificate)), "receipt": receipt}


def verify_publication_tree(repo, packet, commit):
    """Verify publication tree without asserting live ref identity."""
    require(packet["kind"] == "PREPARED_RESEARCH_FREEZE_PUBLICATION_PACKET"
            and packet["status"] == "PREPARED_NOT_PUBLISHED",
            "wrong packet kind")
    exact_commit(repo, commit)
    parent = packet["expected_parent"]
    require(git_text(repo, "show", "-s", "--format=%P", commit) == parent,
            "publication does not have exact authorized predecessor")
    paths = {packet["archive_path"]: packet["archive_sha256"],
             packet["receipt_path"]: packet["receipt_sha256"],
             packet["certificate_path"]: packet["certificate_sha256"]}
    require(len(paths) == 3, "publication path collision")
    changed = git(repo, "diff", "--no-renames", "--name-only", "-z", parent, commit)
    require({p.decode() for p in changed.split(b"\0") if p} == set(paths),
            "publication changed nonpacket paths")
    for path, digest in paths.items():
        blob(repo, commit, path)
        require(sha(git(repo, "show", commit + ":" + path)) == digest,
                "publication byte mismatch: " + path)
    require(json.loads(git(repo, "show", commit + ":" + packet["receipt_path"])) ==
            packet["receipt"], "published receipt differs")
    return {"kind": "EXACT_RESEARCH_FREEZE_PUBLICATION_READBACK",
            "status": "PASS", "commit": commit, "parent": parent,
            "school_key": packet["receipt"]["school_key"],
            "freeze_sha256": packet["archive_sha256"]}


def verify_publication(repo, packet, commit):
    result = verify_publication_tree(repo, packet, commit)
    require(require_lane_head(repo, packet["receipt"]["school_key"], commit) ==
            packet["expected_ref"], "wrong publication ref")
    return result
