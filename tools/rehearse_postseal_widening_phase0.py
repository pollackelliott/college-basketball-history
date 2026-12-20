#!/usr/bin/env python3
"""Candidate-only permanent intake replay, in a local clone without a network remote.

The candidate runtime is a simulated future main, not live protected main.
All repository data must remain identical to authenticated protected main;
only narrowly authorized tooling/policy/presentation paths may differ.
This does not call transaction publication, lock, recovery or Gate 1/2 code.
"""
from __future__ import annotations

import json
import subprocess
import tempfile
from pathlib import Path

from postseal_scope_widening import (
    build_widening_phase0_package, digest, require, source_index,
)
from remote_implementation_scope_supersession import (
    deterministic_package_zip_bytes, verify_scope_successor_chronology_lineage,
)
from remote_implementation_io import (
    REQUIRED_PACKAGE_FILES, phase0_allowed_paths, run_stage1_tool,
    phase0_command, run_scope_successor_intake, validate_stage1_pass,
)
from rehearse_postseal_scope_widening import git, show, fetch

ROOT = Path(__file__).resolve().parents[1]


def local(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args]).decode().strip()


def rehearse_phase0(authority, spec):
    runtime = git("rev-parse", "HEAD").decode().strip()
    main = spec["protected_main_sha"]
    school = spec["school_key"]
    fetch(spec["research_checkpoint"]["research_base_sha"])
    require(subprocess.run(["git","merge-base","--is-ancestor",main,runtime],
                           cwd=ROOT).returncode == 0, "RUNTIME_ANCESTRY")
    diff = git("diff","--name-only",main,runtime).decode().splitlines()
    require(all(path.startswith(("tools/","tests/","docs/",".github/workflows/"))
                or path == "site/index.html" for path in diff), "RUNTIME_DATA_DRIFT")
    venues = show(main,"data/reference/venues.csv")
    members, proof = build_widening_phase0_package(authority=authority,
                                                    current_main_venues=venues)
    archive_bytes = deterministic_package_zip_bytes(members)
    replay = dict(original_zip=authority["original_zip"],
                  predecessor_members=authority["sealed_members"],
                  current_main_venues=venues, spec=spec,
                  expected_original_sha256=spec["research_checkpoint"]["sha256"],
                  predecessor_commit_sha=spec["target_sha"],
                  widening_authority=authority)
    lineage = verify_scope_successor_chronology_lineage(
        **replay, candidate_zip=archive_bytes, school_key=school,
        research_base_sha=spec["research_checkpoint"]["research_base_sha"])
    metadata = spec["target_metadata_expected"]
    # The permanent intake checks the exact HEAD and origin/main of this
    # network-isolated clone. Its simulated main is the candidate runtime;
    # the separately authenticated real protected-main SHA remains in the
    # authority bundle and final proof, never replaced by the runtime SHA.
    request = {"school_key":school,
               "expected_protected_main_sha":runtime,
               "research_checkpoint":{"sha256":digest(archive_bytes),
                "research_base_sha":spec["research_checkpoint"]["research_base_sha"]},
               "history_scope":{"start_season":metadata["history_start_season"],
                                "basis":metadata["history_scope_basis"],
                                "intervals":metadata["history_scope_intervals"],
                                "notes":"Candidate-only owner scope supersession; " + authority["expected_spec_sha256"]}}
    with tempfile.TemporaryDirectory(prefix="widening-phase0-local-") as tmp:
        root = Path(tmp)
        worktree = root / "repo"
        # Origin is strictly a local clone source, then removed. No GitHub
        # network credentials/remote are usable from this rehearsal repository.
        subprocess.run(["git","clone","--quiet","--shared","--no-checkout",
                        str(ROOT),str(worktree)],check=True)
        local(worktree,"remote","remove","origin")
        local(worktree,"update-ref","refs/remotes/origin/main",runtime)
        local(worktree,"checkout","--quiet","-b",f"data/{school}-onboarding",runtime)
        local(worktree,"config","user.name","Candidate rehearsal")
        local(worktree,"config","user.email","candidate@invalid")
        require(not local(worktree,"remote"), "REHEARSAL_REMOTE_PRESENT")
        package = root / "candidate.zip"
        package.write_bytes(archive_bytes)
        report, _ = run_stage1_tool(worktree,request,package,None,None,
                                    root/"diag",scope_successor_replay=replay)
        validate_stage1_pass(report)
        require(report["principal_chronology_applicability"]["scope_successor_lineage"] ==
                lineage, "STAGE1_LINEAGE")
        cp = run_scope_successor_intake(
            phase0_command(worktree,request,package,None,None),
            worktree=worktree,scope_successor_replay=replay)
        if cp.returncode:
            print(cp.stdout[-12000:])
        require(cp.returncode == 0, "PERMANENT_PHASE0_FAILED")
        require(local(worktree,"rev-parse","HEAD^") == runtime, "REHEARSAL_PARENT")
        changed = local(worktree,"diff","--name-only",runtime,"HEAD").splitlines()
        require(set(changed) <= phase0_allowed_paths(school), "PHASE0_PATH_SCOPE")
        manifest_bytes = (worktree/".onboarding"/school/"integration-freeze.json").read_bytes()
        manifest = json.loads(manifest_bytes)
        require(manifest["principal_chronology_applicability"]["scope_successor_lineage"]
                == lineage, "PHASE0_LINEAGE")
        actual = {name:(worktree/"schools"/school/name).read_bytes()
                  for name in REQUIRED_PACKAGE_FILES}
        require(source_index(actual["source-games.csv"],school) ==
                source_index(members["source-games.csv"],school), "PHASE0_SOURCE_DRIFT")
        require(actual["conferences.csv"] == members["conferences.csv"], "PHASE0_MEMBERSHIP_DRIFT")
        require(manifest["source_game_semantic_guard"]["snapshot_sha256"] ==
                proof["candidate_semantic_sha256"], "PHASE0_SEMANTIC_DRIFT")
        require(not local(worktree,"remote"), "REHEARSAL_REMOTE_PRESENT_AFTER")
        return {"status":"LOCAL_PERMANENT_STAGE1_PHASE0_PASS",
                "runtime_sha":runtime,"authenticated_protected_main_sha":main,
                "prepared_tree_sha":local(worktree,"rev-parse","HEAD^{tree}"),
                "candidate_zip_sha256":digest(archive_bytes),
                "integration_freeze_sha256":digest(manifest_bytes),
                "semantic_snapshot_sha256":proof["candidate_semantic_sha256"],
                "source_count":len(source_index(actual["source-games.csv"],school)),
                "phase0_changed_paths":changed,
                "member_sha256":{k:digest(v) for k,v in sorted(actual.items())},
                "scope":manifest.get("history_scope"),"ref_mutation":"NONE_REMOTE",
                "fresh_stage2_required":True,"live_transaction":"NOT_EXECUTED"}
