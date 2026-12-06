"""Exact isolated-bare-remote transaction/recovery/release integration rehearsal.

This test harness is imported ONLY by the read-only PR candidate preparation
route. The real GitHub origin is never modified. A shared local clone uses only
a temporary local bare origin, real controller commits, real CAS, real
recovery, exact sealed-byte fresh replay and the permanent release gates.
The already-executed real preparation is reused; GitHub PR metadata is mocked
because the local origin deliberately has no GitHub PR service.
"""
from __future__ import annotations

import json
import os
import shutil
import tempfile
from contextlib import contextmanager
from pathlib import Path
from unittest.mock import patch

from remote_implementation_control import (
    OP_UNPUBLISHED_SEAL_SUPERSESSION, OP_RECOVER, OP_RELEASE_READINESS,
    verify_request_predecessor, validate_request,
)
from remote_implementation_io import (
    STATE_PATH, REQUEST_PATH, Stop, git, git_show_bytes, sha256_bytes,
    configure_git, write_json, remote_head,
)
from remote_implementation_unpublished_seal_intent import verify_prepared_bundle
from remote_implementation_unpublished_seal_boundary import require
from remote_implementation_stage2_apply import add_detached_worktree
from remote_implementation_release_readiness import (
    verify_release_readiness_authority, run_permanent_release_readiness,
)
import remote_implementation_unpublished_seal_transaction as tx
import remote_implementation_runner as runner


@contextmanager
def cwd(path):
    previous = Path.cwd()
    os.chdir(path)
    try:
        yield
    finally:
        os.chdir(previous)


def commit_request(repo, request, expected):
    write_json(REQUEST_PATH, request)
    git("add", "--", REQUEST_PATH.as_posix(), cwd=repo)
    git("commit", "-m", "local candidate request", cwd=repo)
    head = git("rev-parse", "HEAD", cwd=repo).stdout.strip()
    git("push", f"--force-with-lease=refs/heads/control/remote-implementation:{expected}",
        "origin", head + ":refs/heads/control/remote-implementation", cwd=repo)
    return head, REQUEST_PATH.read_bytes()


def common_request(repo, previous, state_bytes, request_id, operation, main, school):
    return {
        "schema_version": 1, "kind": "REMOTE_IMPLEMENTATION_REQUEST",
        "request_id": request_id, "operation": operation, "school_key": school,
        "previous_control_state_commit": previous,
        "previous_control_state_sha256": sha256_bytes(state_bytes),
        "expected_protected_main_sha": main,
        "creation_provenance": {"origin": "isolated local integration rehearsal",
                                "authorization": "candidate only; no live authority"},
    }


def checkout_exact_predecessor(clone, predecessor):
    """The shared clone may already have the control branch; preserve its refs."""
    git("switch", "--detach", predecessor, cwd=clone)
    require(git("rev-parse", "HEAD", cwd=clone).stdout.strip() == predecessor
            and not git("status", "--porcelain", "--untracked-files=all", cwd=clone).stdout.strip(),
            "LOCAL_CANDIDATE_CHECKOUT_NOT_EXACT_CLEAN")


def rehearse(control, diag, bundle, state, predecessor):
    school, target, main = bundle["school_key"], bundle["original_sealed_sha"], bundle["protected_main_sha"]
    branch = "data/" + school + "-onboarding"
    with tempfile.TemporaryDirectory(prefix="unpublished-seal-local-transaction-") as scratch:
        root = Path(scratch)
        clone, bare, local_diag = root / "control", root / "origin.git", root / "prepared"
        git("clone", "--shared", "--no-checkout", str(control), str(clone), cwd=root)
        git("init", "--bare", str(bare), cwd=root)
        git("remote", "set-url", "origin", str(bare), cwd=clone)
        configure_git(clone)
        require(git("remote", "get-url", "origin", cwd=clone).stdout.strip() == str(bare),
                "CANDIDATE_LOCAL_ORIGIN_NOT_ISOLATED")
        transport_ref = "transport/new-mexico-stage2-recommendations-20261202"
        approval_commit = bundle["approval_reference"].split(":")[0]
        # Seed only the required refs in the temporary local bare origin.
        git("push", "origin", main + ":refs/heads/main", predecessor + ":refs/heads/control/remote-implementation",
            target + ":refs/heads/" + branch, approval_commit + ":refs/heads/" + transport_ref, cwd=clone)
        checkout_exact_predecessor(clone, predecessor)
        with cwd(clone):
            state_bytes = git_show_bytes(predecessor, STATE_PATH.as_posix(), cwd=clone)
            require(json.loads(state_bytes) == state, "LOCAL_CANDIDATE_PREDECESSOR_CHANGED")
            request = {**common_request(clone, predecessor, state_bytes, "new-mexico-local-supersession-candidate",
                                        OP_UNPUBLISHED_SEAL_SUPERSESSION, main, school),
                "target_branch": branch, "target_sha": target,
                "preapply_predecessor_sha": bundle["preapply_predecessor_sha"],
                "approval_reference": bundle["approval_reference"],
                "owner_approval_sha256": bundle["sidecars"]["owner-approval.json"], "pr_number": 763,
                "authority": {"unpublished_seal_supersession": True, "supplemental_owner_gate_1": True,
                              "phase0": False, "recovery": False, "owner_gate_1": False,
                              "owner_gate_2": False, "release": False}}
            verify_request_predecessor(state, state_bytes, predecessor, request, main)
            request_commit, request_bytes = commit_request(clone, request, predecessor)
            local_diag.mkdir()
            for name in bundle["sidecars"]:
                shutil.copyfile(diag / name, local_diag / name)
            # Bind the same actual prepared G/S/C objects to the local request
            # identity. Only proof metadata changes; the owner/seal/map bytes
            # and exact corrected tree are unchanged.
            for name in ("prepared-proof.json", "approved-preparation-summary.json"):
                doc = json.loads((local_diag / name).read_bytes())
                doc["control_commit"] = request_commit
                write_json(local_diag / name, doc)
            local_bundle = verify_prepared_bundle(clone, local_diag, expected_main=main,
                expected_target=target, expected_preapply=bundle["preapply_predecessor_sha"],
                approval_reference=bundle["approval_reference"])
            require(local_bundle["prepared_commit_sha"] == bundle["prepared_commit_sha"]
                    and local_bundle["approved_plan_hash"] == bundle["approved_plan_hash"],
                    "LOCAL_CANDIDATE_PREPARED_OBJECT_CHANGED")
            # Crash after real write-ahead and actual local CAS, before the
            # final controller commit. No mock of Git, lock or publication.
            with patch("remote_implementation_unpublished_seal_prepare.prepare", return_value=local_bundle), \
                 patch.object(tx, "check_unpublished_pr"), \
                 patch.object(tx, "finalize_published", side_effect=Stop("LOCAL_CANDIDATE_INTERRUPTION")):
                try:
                    tx.run_supersession(state, request, request_bytes, request_commit, predecessor,
                                        main, diag=local_diag)
                except Stop as exc:
                    require(str(exc) == "LOCAL_CANDIDATE_INTERRUPTION", "LOCAL_UNEXPECTED_STOP:" + str(exc))
                else:
                    raise Stop("LOCAL_CANDIDATE_INTERRUPTION_NOT_REACHED")
            published = bundle["prepared_commit_sha"]
            require(remote_head(clone, branch) == published, "LOCAL_REAL_CAS_NOT_EXACT")
            before_recovery = git("rev-parse", "HEAD", cwd=clone).stdout.strip()
            active_bytes = git_show_bytes(before_recovery, STATE_PATH.as_posix(), cwd=clone)
            active = json.loads(active_bytes)
            require(active["recovery_required"] is True and active["active_prepared_commit_sha"] == published
                    and active["active_writeahead_commit"], "LOCAL_WRITEAHEAD_NOT_DURABLE")
            recovery = {**common_request(clone, before_recovery, active_bytes,
                "new-mexico-local-supersession-recover", OP_RECOVER, main, school),
                "authority": {"phase0": False, "recovery": True, "owner_gate_1": False,
                              "owner_gate_2": False, "release": False},
                "recovery": {"abandoned_request_id": request["request_id"],
                             "lock_commit": active["active_lock_commit"], "target_branch": branch}}
            verify_request_predecessor(active, active_bytes, before_recovery, recovery, main,
                                       allow_active_recovery=True)
            recovery_commit, _ = commit_request(clone, recovery, before_recovery)
            with patch.object(runner, "ROOT", clone):
                runner.run_recovery(active, recovery, recovery_commit, before_recovery, main)
            completed = json.loads(STATE_PATH.read_bytes())
            require(completed["lifecycle_state"] == "IDLE"
                    and completed["transaction_state"] == "COMPLETE"
                    and completed["last_operation"]["target_sha"] == published
                    and completed["last_operation"]["recovery_request_id"] == recovery["request_id"]
                    and completed["last_operation"]["fresh_runner_verification"] == "PENDING",
                    "LOCAL_RECOVERY_FINALIZATION_CHANGED")
            finished = git("rev-parse", "HEAD", cwd=clone).stdout.strip()
            require(tx.fresh_verify(main, finished, completed, diag=diag / "local-independent-replay") == 0,
                    "LOCAL_FRESH_VERIFICATION_FAILED")
            verified = json.loads(STATE_PATH.read_bytes())
            last = verified["last_operation"]
            require(last["fresh_runner_verification"] == "PASS"
                    and last["remote_unpublished_seal_equivalence"] == "PASS",
                    "LOCAL_FRESH_PROOF_MISSING")
            verified_head = git("rev-parse", "HEAD", cwd=clone).stdout.strip()
            release_request = {**common_request(clone, verified_head, STATE_PATH.read_bytes(),
                "new-mexico-local-supersession-readiness", OP_RELEASE_READINESS, main, school),
                "target_branch": branch, "target_sha": published,
                "approved_plan_hash": last["approved_plan_hash"],
                "release_manifest_sha256": last["release_manifest_sha256"],
                "stage2_apply_successor": {"path": last["successor_manifest_path"],
                                           "sha256": last["successor_manifest_sha256"]},
                "stage2_apply_verification": {"path": last["fresh_verification_path"],
                                              "sha256": last["fresh_verification_sha256"]},
                "authority": {"phase0": False, "recovery": False, "owner_gate_1": False,
                              "owner_gate_2": False, "release": False, "stage2_census": False,
                              "stage2_opponent_display_normalize": False, "stage2_proposal_rehearsal": False,
                              "stage2_gate1_fill": False, "stage2_preseal_rehearsal": False,
                              "stage2_gate1_seal": False, "stage2_sealed_apply": False,
                              "stage2_reconciliation_diagnostic": False, "release_readiness": True,
                              "release_preview_verify": False}}
            validate_request(release_request)
            authority = verify_release_readiness_authority(release_request, verified_head, source_repo=clone)
            worktree = add_detached_worktree(published, school, source_repo=clone, prefix="local-supersession-release")
            local_branch = git("branch", "--show-current", cwd=worktree).stdout.strip()
            try:
                result = run_permanent_release_readiness(authority, worktree=worktree,
                    artifact_dir=worktree / ".onboarding" / school)
            finally:
                git("worktree", "remove", "--force", str(worktree), cwd=clone)
                git("branch", "-D", local_branch, cwd=clone)
            require(result["permanent_release_gates"] == "PASS"
                    and result["unpublished_seal_dual_boundary"]["target_tree_sha"] == bundle["prepared_tree_sha"]
                    and result["owner_gate_2"] is False,
                    "LOCAL_RELEASE_DUAL_BOUNDARY_NOT_READY")
            for field in ("approved_plan_hash", "target_sha", "release_manifest_sha256"):
                bad = dict(release_request, **{field: "0" * len(release_request[field])})
                try:
                    verify_release_readiness_authority(bad, verified_head, source_repo=clone)
                except Stop:
                    pass
                else:
                    raise Stop("LOCAL_RELEASE_ACCEPTED_TAMPER:" + field)
            require(remote_head(clone, branch) == published
                    and remote_head(clone, "main") == main
                    and remote_head(clone, "control/remote-implementation") == verified_head,
                    "LOCAL_FINAL_REF_CHANGED")
        return {"local_bare_origin_only": True, "real_global_lock": "PASS",
                "real_durable_writeahead": "PASS", "real_expected_predecessor_cas": "PASS",
                "interrupted_after_cas_recovery": "PASS", "independent_sealed_apply_replay": "PASS",
                "permanent_release_readiness": "PASS", "release_tamper_rejection": "PASS",
                "corrected_tree_sha": bundle["prepared_tree_sha"], "release_proof": result,
                "github_pr_metadata_mocked": True, "github_ref_mutation": "NONE",
                "live_publication": False, "owner_gate_2": False}
