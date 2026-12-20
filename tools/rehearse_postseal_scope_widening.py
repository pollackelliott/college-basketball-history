#!/usr/bin/env python3
"""Exact-input, read-only candidate proof. Never creates or updates any ref."""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import tempfile
from pathlib import Path

from postseal_scope_widening import (
    derive_postseal_widening_candidate, digest, load_object, read_rows, require,
)
from remote_implementation_io import REQUIRED_PACKAGE_FILES, materialize_research_checkpoint

ROOT = Path(__file__).resolve().parents[1]


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def sha(value):
    require(isinstance(value, str) and re.fullmatch(r"[0-9a-f]{40}", value),
            "INVALID_GIT_SHA")
    return value


def fetch(commit):
    git("fetch", "--no-tags", "origin", sha(commit))


def show(commit, path):
    require(isinstance(path, str) and not path.startswith("/")
            and ".." not in Path(path).parts and ":" not in path, "INVALID_PATH")
    return git("show", f"{sha(commit)}:{path}")


def remote_ref(branch):
    rows = git("ls-remote", "--refs", "origin", "refs/heads/" + branch).decode().splitlines()
    require(len(rows) == 1, "REMOTE_REF_MISSING")
    return rows[0].split()[0]


def program(commit, school):
    rows = [r for r in read_rows(show(commit, "data/reference/programs.csv"))
            if r["program_key"] == school]
    require(len(rows) == 1, "PROGRAM_ROW")
    return rows[0]


def run(spec_commit, spec_path, expected_hash, *, phase0_rehearsal=False):
    fetch(spec_commit)
    data = show(spec_commit, spec_path)
    require(digest(data) == expected_hash, "SPEC_HASH")
    spec = load_object(data)
    main = sha(spec["protected_main_sha"])
    control = sha(spec["control_checkpoint"]["commit_sha"])
    target = sha(spec["target_sha"])
    school = spec["school_key"]
    require(bool(re.fullmatch(r"[a-z0-9-]+", school))
            and spec["target_branch"] == f"data/{school}-onboarding", "TARGET_BRANCH")
    expected = {"main":main, "control/remote-implementation":control,
                spec["target_branch"]:target}
    require(all(remote_ref(k) == v for k, v in expected.items()), "LIVE_REF_DRIFT")
    for commit in expected.values():
        fetch(commit)
    tree = git("rev-parse", f"{target}^{{tree}}").decode().strip()
    def authority(key):
        return show(control, spec[key]["path"])
    members = {name: show(target, f"schools/{school}/{name}")
               for name in REQUIRED_PACKAGE_FILES}
    with tempfile.TemporaryDirectory(prefix="widening-rehearsal-") as scratch:
        archive = Path(scratch) / "original.zip"
        materialize_research_checkpoint({"research_checkpoint":spec["research_checkpoint"]}, archive)
        authority = dict(
            spec_bytes=data, expected_spec_sha256=expected_hash,
            original_zip=archive.read_bytes(), sealed_members=members,
            phase0_bytes=authority("superseded_phase0_successor"),
            phase0_verification_bytes=authority("superseded_phase0_verification"),
            sealed_bytes=authority("superseded_successor"),
            sealed_verification_bytes=authority("superseded_successor_verification"),
            preview_bytes=authority("prior_gate2_readiness_checkpoint"),
            preview_verification_bytes=authority("prior_gate2_readiness_verification"),
            control_bytes=show(control, ".remote-implementation/control-state.json"),
            protected_main_sha=main, target_sha=target, target_tree_sha=tree,
            main_program=program(main, school), target_program=program(target, school),
        )
        _, proof = derive_postseal_widening_candidate(**authority)
        if phase0_rehearsal:
            from rehearse_postseal_widening_transaction import rehearse_transaction_prepare
            proof["phase0_rehearsal"] = rehearse_transaction_prepare(authority, spec)
    require(all(remote_ref(k) == v for k, v in expected.items()), "POST_REHEARSAL_REF_DRIFT")
    proof["candidate_runtime_sha"] = git("rev-parse", "HEAD").decode().strip()
    proof["ref_mutation"] = "NONE"
    # Actual preparation and fresh local replay, never remote publication.
    proof["transaction_rehearsal"] = (
        "LOCAL_PREPARE_AND_EXACT_REPLAY" if phase0_rehearsal else "NOT_EXECUTED"
    )
    return proof


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--spec-commit", required=True)
    parser.add_argument("--spec-path", required=True)
    parser.add_argument("--spec-sha256", required=True)
    parser.add_argument("--report", type=Path, required=True)
    parser.add_argument("--phase0-rehearsal", action="store_true")
    args = parser.parse_args()
    proof = run(args.spec_commit, args.spec_path, args.spec_sha256,
                phase0_rehearsal=args.phase0_rehearsal)
    args.report.write_text(json.dumps(proof, sort_keys=True, indent=2) + "\n")
    print(json.dumps(proof, sort_keys=True))


if __name__ == "__main__":
    main()
