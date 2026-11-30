#!/usr/bin/env python3
"""Disposable transport only; runs unchanged merged-main permanent Stage 1 CLI.

No historical rules are implemented here. Nothing is committed to branches.
Artifacts are verified then uploaded as *unreferenced* Git blobs for later
connector-owned compare-and-swap publication to the existing Research lane.
"""
from __future__ import annotations

import base64
import hashlib
import io
import json
import os
import subprocess
import sys
import urllib.request
import zipfile
from pathlib import Path

MAIN = "af9df1c789ed77ca96f8e42460923f4adb1d3dd5"
RESEARCH = "b2996ffc3e0e9e5f780cd6e7ccbb56789b55754b"
BASE = "087ac5dedc65780b65b7ae8d61e239d2033e2eea"
TOOL_BLOB = "7c0559f11d1b1575aa4cad48b8d30bc4080f7baf"
AUTH_BLOB = "fddc06ad272bd562659311fc51265ece911cb2db"
PARENT_MANIFEST_BLOB = "61d96c72218343b1016e40302fee25200b3391c2"
SOURCE_DIR = (
    "research/fresno-state-all-history-expansion/stage1/"
    "1965-66-owner-ruling-closeout-tool-contract-diagnostic-0035/"
)
DEST_DIR = (
    "research/fresno-state-all-history-expansion/stage1/"
    "owner-source-accounting-verified-closeout-0036/"
)
PERMANENT_TOOL = Path("tools/research_stage1_owner_source_accounting.py")
AUTHORITY = Path("data/governance/research-stage1-owner-source-accounting-authorities.json")
TOKEN = os.environ["GH_TOKEN"]
REPO = os.environ["GITHUB_REPOSITORY"]
OUT = Path(os.environ["RUNNER_TEMP"]) / "fresno-stage1-0036"
PARENT = OUT / "parent"
FILES = OUT / "files"


def execute(*argv: str) -> bytes:
    return subprocess.check_output(argv, stderr=subprocess.STDOUT)


def git_blob(data: bytes) -> str:
    return hashlib.sha1(
        b"blob " + str(len(data)).encode() + b"\0" + data
    ).hexdigest()


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def json_bytes(data: object) -> bytes:
    return (json.dumps(data, sort_keys=True, indent=2, ensure_ascii=False) + "\n").encode()


def require(condition: object, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def permanent(command: str, *args: str) -> dict:
    result = subprocess.run(
        [sys.executable, str(PERMANENT_TOOL), command, *args],
        capture_output=True, text=True, check=False,
    )
    print("PERMANENT_STEP", command, "exit", result.returncode, result.stdout[-1300:])
    if result.returncode:
        print("PERMANENT_STDERR", result.stderr[-2200:])
        raise RuntimeError("PERMANENT_STEP_FAILED:" + command)
    try:
        return json.loads(result.stdout.strip().splitlines()[-1])
    except Exception as exc:
        raise RuntimeError("INVALID_PERMANENT_COMMAND_REPORT:" + command) from exc


def size_hash(file: Path) -> dict:
    data = file.read_bytes()
    return {"sha256": sha256(data), "bytes": len(data), "git_blob_sha": git_blob(data)}


def commit_blob_to_git_store(name: str, data: bytes) -> str:
    endpoint = "https://api.github.com/repos/" + REPO + "/git/blobs"
    payload = json.dumps({
        "content": base64.b64encode(data).decode("ascii"),
        "encoding": "base64"
    }).encode()
    request = urllib.request.Request(
        endpoint, data=payload, method="POST",
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": "Bearer " + TOKEN,
            "X-GitHub-Api-Version": "2022-11-28",
            "Content-Type": "application/json",
        },
    )
    with urllib.request.urlopen(request, timeout=90) as response:
        result = json.load(response)
    expected = git_blob(data)
    require(result.get("sha") == expected, "GIT_UPLOADED_BLOB_SHA_MISMATCH:" + name)
    print("FRESNO0036_BLOB " + json.dumps({
        "name": name, "blob_sha": expected,
        "sha256": sha256(data), "size": len(data)
    }, sort_keys=True), flush=True)
    return expected


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    PARENT.mkdir()
    FILES.mkdir()
    require(git_blob(PERMANENT_TOOL.read_bytes()) == TOOL_BLOB,
            "MERGED_MAIN_PERMANENT_TOOL_DRIFT")
    require(git_blob(AUTHORITY.read_bytes()) == AUTH_BLOB,
            "MERGED_MAIN_GOVERNANCE_AUTHORITY_DRIFT")
    expected_main = execute("git", "ls-remote", "origin", "refs/heads/main").decode().split()[0]
    require(expected_main == MAIN, "PROTECTED_MAIN_ADVANCED_BEFORE_START")
    execute("git", "fetch", "--no-tags", "origin",
            "+refs/heads/research/fresno-state-all-history-expansion:"
            "refs/remotes/origin/research/fresno-state-all-history-expansion")
    require(execute("git", "rev-parse",
                    "refs/remotes/origin/research/fresno-state-all-history-expansion").decode().strip()
            == RESEARCH, "RESEARCH_BRANCH_CHANGED_BEFORE_EXECUTION")
    require(execute("git", "rev-parse", "--verify",
                    BASE + "^{commit}").decode().strip() == BASE,
            "RESEARCH_BASE_GIT_OBJECT_UNAVAILABLE")
    manifest_raw = execute("git", "show", RESEARCH + ":" + SOURCE_DIR + "manifest-0035.json")
    require(git_blob(manifest_raw) == PARENT_MANIFEST_BLOB,
            "ORIGINAL_0035_MANIFEST_HASH_FAILED")
    (PARENT / "manifest-0035.json").write_bytes(manifest_raw)
    manifest = json.loads(manifest_raw)
    require(manifest["checkpoint_path"] == SOURCE_DIR and
            manifest["immutable_research_base_sha"] == BASE and
            manifest["stage1_complete"] is False, "PARENT_MANIFEST_AUTHORITY_FAILED")
    for name, expected in manifest["members"].items():
        require("/" not in name and ".." not in name and name,
                "UNSAFE_PARENT_MEMBER")
        raw = execute("git", "show", RESEARCH + ":" + SOURCE_DIR + name)
        require(git_blob(raw) == expected, "0035_MEMBER_GIT_BLOB_MISMATCH:" + name)
        (PARENT / name).write_bytes(raw)
    require(len(manifest["members"]) == 10, "EXACT_0035_MEMBER_COUNT_CHANGED")

    parent = [str(PARENT), "--expected-parent-sha", RESEARCH]
    audit_path = FILES / "stage1-audit-0036.json"
    audit = permanent("audit", *parent, "--output", str(audit_path))
    require(audit.get("status") == "ELIGIBLE_OWNER_SOURCE_ACCOUNTING_UNCERTAINTY"
            and audit.get("stage1_complete") is False, "NOT_ELIGIBLE_TO_CLOSE")
    audit_sha = sha256(audit_path.read_bytes())

    zip_path = FILES / "stage1-closeout-0036.zip"
    closeout = permanent(
        "closeout", str(PARENT), str(audit_path), "--expected-parent-sha", RESEARCH,
        "--expected-audit-sha256", audit_sha, "--output", str(zip_path))
    require(closeout.get("status") == "AWAITING_INDEPENDENT_VERIFICATION"
            and closeout.get("stage1_complete") is False, "CLOSEOUT_WRONGLY_CLAIMS_COMPLETE")
    closeout_sha = sha256(zip_path.read_bytes())

    verified_path = FILES / "stage1-verify-closeout-0036.json"
    verified = permanent(
        "verify-closeout", str(PARENT), str(zip_path), str(audit_path),
        "--expected-parent-sha", RESEARCH,
        "--expected-audit-sha256", audit_sha,
        "--expected-closeout-sha256", closeout_sha,
        "--output", str(verified_path))
    require(verified.get("status") == "VERIFIED_STAGE1_OWNER_SOURCE_ACCOUNTING_CLOSEOUT"
            and verified.get("stage1_complete") is True
            and verified.get("stage2_authorized") is False, "CLOSEOUT_VERIFIER_NOT_PASS")
    verification_sha = sha256(verified_path.read_bytes())

    handoff_path = FILES / "stage1-sealed-handoff-0036.json"
    sealed = permanent(
        "seal-handoff", str(PARENT), str(zip_path), str(audit_path), str(verified_path),
        "--expected-parent-sha", RESEARCH,
        "--expected-audit-sha256", audit_sha,
        "--expected-closeout-sha256", closeout_sha,
        "--expected-verification-sha256", verification_sha,
        "--output", str(handoff_path))
    require(sealed.get("status") == "SEALED_STAGE1_HANDOFF_AWAITING_INDEPENDENT_CHECK"
            and sealed.get("stage1_complete") is False, "HANDOFF_SEAL_WRONGLY_CLAIMS_COMPLETE")
    handoff_sha = sha256(handoff_path.read_bytes())

    handoff_proof_path = FILES / "stage1-verify-handoff-0036.json"
    proof = permanent(
        "verify-handoff", str(PARENT), str(zip_path), str(audit_path),
        str(verified_path), str(handoff_path),
        "--expected-parent-sha", RESEARCH,
        "--expected-audit-sha256", audit_sha,
        "--expected-closeout-sha256", closeout_sha,
        "--expected-verification-sha256", verification_sha,
        "--expected-handoff-sha256", handoff_sha,
        "--output", str(handoff_proof_path))
    require(proof.get("status") == "VERIFIED_STAGE1_COMPLETE_HANDOFF"
            and proof.get("stage1_complete") is True
            and proof.get("stage2_authorized") is False
            and proof.get("handoff_sha256") == handoff_sha, "HANDOFF_VERIFICATION_NOT_PASS")

    with zipfile.ZipFile(zip_path) as archive:
        require(archive.testzip() is None, "CLOSEOUT_ZIP_CRC_FAILURE")
        inherited = set(manifest["members"]) | {"manifest-0035.json"}
        require(inherited.issubset(archive.namelist()), "INCOMPLETE_PARENT_COPY")
        for name in inherited:
            require(archive.read(name) == (PARENT / name).read_bytes(),
                    "PARENT_BYTE_DRIFT_IN_SUCCESSOR:" + name)
        coverage = archive.read("stage4-authoring/season-coverage.json")
        (FILES / "stage4-authoring-season-coverage-0036.json").write_bytes(coverage)
        terminal = json.loads(archive.read("stage1-terminal-source-accounting.json"))
        require(terminal["independent_additional_loss_possible"] is True
                and terminal["identified_competitive"] ==
                {"games": 28, "wins": 21, "losses": 7}
                and terminal["reported_institutional"] ==
                {"games": 29, "wins": 21, "losses": 8},
                "HISTORICAL_SOURCE_ACCOUNTING_DISTINCTION_LOST")
    require(verified["stage4_coverage_sha256"] == sha256(coverage),
            "COVERAGE_HASH_NOT_VERIFIER_BOUND")
    (FILES / "parent-manifest-0035.json").write_bytes(manifest_raw)
    (FILES / "stage1-status-0036.json").write_bytes(json_bytes({
        "schema_version": 1, "kind": "FRESNO_STAGE1_VERIFIED_COMPLETE_0036",
        "school_key": "fresno-state", "stage": "STAGE_1",
        "status": "COMPLETE", "stage1_complete": True,
        "stage2_authorized": False,
        "next_stage_started": False,
        "immutable_research_base_sha": BASE,
        "research_parent_sha": RESEARCH,
        "protected_main_tool_sha": MAIN,
        "original_checkpoint_0035_manifest_git_blob_sha": PARENT_MANIFEST_BLOB,
        "accepted_game_count": 1011,
        "accepted_record": {"wins": 532, "losses": 479},
        "source_representations": 1036,
        "terminal_uncertainty_class": "OWNER_ACCEPTED_SOURCE_ACCOUNTING_UNCERTAINTY",
        "reported_1965_66": {"games": 29, "wins": 21, "losses": 8},
        "identified_1965_66": {"games": 28, "wins": 21, "losses": 7},
        "additional_unidentified_real_loss_possible": True,
        "owner_excluded_exhibitions": 2,
        "uc_davis_1926_27_two_games_and_four_unassigned_claims_preserved": True,
        "independent_closeout_verifier": verified["status"],
        "independent_handoff_verifier": proof["status"],
        "audit_sha256": audit_sha,
        "closeout_zip_sha256": closeout_sha,
        "independent_verification_sha256": verification_sha,
        "sealed_handoff_sha256": handoff_sha,
        "stage4_coverage_sha256": sha256(coverage),
    }))
    (FILES / "README.md").write_bytes((
        "# Fresno Stage 1 — checkpoint 0036\n\n"
        "All five permanent-tool commands succeeded against exact checkpoint 0035, "
        "the immutable Research base and merged protected-main authority. "
        "This checkpoint preserves the original 11-member checkpoint inside the "
        "unchanged closeout ZIP, independently verified against its Git blobs.\n\n"
        "The institutional 1965–66 summary 29 games (21–8) differs from "
        "28 individually identified games (21–7). A separate unidentified loss "
        "remains possible. No fabricated game or proven typo is asserted. "
        "Stage 2 is NOT authorized or started by this checkpoint.\n"
    ).encode())
    material = {
        p.name: size_hash(p) for p in sorted(FILES.iterdir()) if p.is_file()
    }
    (FILES / "manifest-0036.json").write_bytes(json_bytes({
        "schema_version": 1,
        "kind": "FRESNO_STAGE1_VERIFIED_COMPLETE_CHECKPOINT_MANIFEST_0036",
        "school_key": "fresno-state", "research_branch":
            "research/fresno-state-all-history-expansion",
        "checkpoint_path": DEST_DIR,
        "research_parent_sha": RESEARCH,
        "immutable_research_base_sha": BASE,
        "protected_main_sha": MAIN,
        "permanent_tool_git_blob_sha": TOOL_BLOB,
        "authority_registry_git_blob_sha": AUTH_BLOB,
        "source_checkpoint_manifest_blob_sha": PARENT_MANIFEST_BLOB,
        "stage1_complete": True, "stage2_authorized": False,
        "acceptance_status": proof["status"],
        "members": material,
    }))
    print("STAGE1_0036_VERIFIED_MEMBER_COUNT", len(list(FILES.iterdir())))
    now_main = execute("git", "ls-remote", "origin", "refs/heads/main").decode().split()[0]
    require(now_main == MAIN, "PROTECTED_MAIN_ADVANCED_DURING_EXECUTION")
    now_research = execute("git", "ls-remote", "origin",
                           "refs/heads/research/fresno-state-all-history-expansion").decode().split()[0]
    require(now_research == RESEARCH, "RESEARCH_BRANCH_ADVANCED_DURING_EXECUTION")
    # Write only unreferenced Git blobs; publication will be via the
    # GitHub connector and exact expected-predecessor compare-and-swap.
    for name in sorted(p.name for p in FILES.iterdir() if p.is_file()):
        commit_blob_to_git_store(name, (FILES / name).read_bytes())
    print("FRESNO0036_EXECUTION_COMPLETE",
          json.dumps({"stage1_complete": True, "stage2_authorized": False,
                      "parent": RESEARCH, "tool_main": MAIN,
                      "total_members": len(list(FILES.iterdir())),
                      "status": proof["status"]}, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
