"""Release authority for an exact fresh-verified unpublished seal supersession.

Keep P->S as the permanent apply manifest; C is a two-parent envelope with the
exact S tree. Preserve G as a direct parent. The ordinary release checkpoints,
Preview, Gate 2 and Production chain consume the existing apply reference pair
with this distinct successor kind. No owner gate or release permission is
created by this adapter.
"""
from __future__ import annotations

import json
from pathlib import Path

from remote_implementation_control import (
    validate_control_state, validate_request, OP_UNPUBLISHED_SEAL_SUPERSESSION,
)
from remote_implementation_io import (
    STATE_PATH, git, git_show_bytes, remote_head, sha256_bytes,
)
from remote_implementation_unpublished_seal_boundary import (
    require, verify_apply_boundary, verify_supersession_envelope,
)
from remote_implementation_unpublished_seal_intent import exact_changed_files
from remote_implementation_unpublished_seal_transaction import (
    SUCCESSOR_KIND, FRESH_KIND, committed_intent, fetch_target_and_approval,
    successor_document,
)


def verify_unpublished_release_authority(request, control_commit, *, source_repo):
    """Reauthenticate exact committed intent, successor and independent replay."""
    # Import here to avoid a cycle with the ordinary readiness adapter.
    from remote_implementation_release_readiness import _bound_json
    school, target, branch = request["school_key"], request["target_sha"], request["target_branch"]
    require(school == "new-mexico" and branch == "data/new-mexico-onboarding"
            and request.get("presentation_refresh_successor") is None
            and request.get("presentation_refresh_verification") is None,
            "RELEASE_SUPERSESSION_SCOPE_INVALID")
    sr, vr = request["stage2_apply_successor"], request["stage2_apply_verification"]
    successor, successor_bytes = _bound_json(control_commit, sr, source_repo=source_repo,
                                              label="UNPUBLISHED_SEAL_SUCCESSOR")
    fresh, fresh_bytes = _bound_json(control_commit, vr, source_repo=source_repo,
                                      label="UNPUBLISHED_SEAL_FRESH")
    rid = successor["request_id"]
    require(sr["path"] == f".remote-implementation/successors/{school}/{rid}/successor-manifest.json"
            and vr["path"] == f".remote-implementation/verifications/{school}/{rid}/unpublished-seal-verification.json",
            "RELEASE_SUPERSESSION_REFERENCE_PATH_CHANGED")
    require(successor["kind"] == SUCCESSOR_KIND
            and successor["operation"] == OP_UNPUBLISHED_SEAL_SUPERSESSION
            and successor["school_key"] == school and successor["target_branch"] == branch
            and successor["actual_published_target_sha"] == successor["prepared_commit_sha"] == target
            and successor["approved_plan_hash"] == request["approved_plan_hash"]
            and successor["release_manifest_sha256"] == request["release_manifest_sha256"]
            and successor["final_transaction_state"] == "COMPLETE"
            and successor["repository_validation"] == "PASS"
            and successor["publication_cas"] in {"EXISTING_REF_CAS_PASS", "RECOVERY_ADOPTION_EXACT_MATCH"}
            and successor["owner_gate_2"] is False, "RELEASE_SUPERSESSION_SUCCESSOR_BINDING_CHANGED")
    state = json.loads(git_show_bytes(control_commit, STATE_PATH.as_posix(), cwd=source_repo))
    validate_control_state(state)
    require(rid in state["accepted_request_ids"] and rid in state["consumed_request_ids"]
            and rid not in state["abandoned_request_ids"], "RELEASE_SUPERSESSION_NOT_CONSUMED")
    expected_fresh = {
        "kind": FRESH_KIND, "operation": OP_UNPUBLISHED_SEAL_SUPERSESSION,
        "school_key": school, "request_id": rid, "target_branch": branch, "target_sha": target,
        "protected_main_sha": successor["protected_main_sha"],
        "successor_manifest_sha256": sr["sha256"],
        "writeahead_manifest_sha256": successor["writeahead_manifest_sha256"],
        "approved_plan_hash": request["approved_plan_hash"],
        "release_manifest_sha256": request["release_manifest_sha256"],
        "original_sealed_sha": successor["original_sealed_sha"],
        "preapply_predecessor_sha": successor["preapply_predecessor_sha"],
        "corrected_apply_sha": successor["corrected_apply_sha"],
        "fresh_apply_tree_equivalence": "PASS", "fresh_fill_equivalence": "PASS",
        "fresh_preseal_equivalence": "PASS", "fresh_tree_sha": successor["prepared_tree_sha"],
        "owner_gate_2": False,
    }
    require(fresh == expected_fresh, "RELEASE_SUPERSESSION_FRESH_PROOF_CHANGED")
    path = successor["writeahead_manifest_path"]
    digest = successor["writeahead_manifest_sha256"]
    wa = successor["writeahead_commit"]
    raw = git_show_bytes(wa, path, cwd=source_repo)
    require(sha256_bytes(raw) == digest, "RELEASE_SUPERSESSION_WRITEAHEAD_CHANGED")
    intent = json.loads(raw)
    require(successor == successor_document(
        intent, path=path, digest=digest, writeahead_commit=wa,
        publication_cas=successor["publication_cas"],
        recovery_request_id=successor["recovery_request_id"],
        recovery_classification=successor["recovery_classification"],
    ), "RELEASE_SUPERSESSION_INTENT_CHANGED")
    request_bytes = git_show_bytes(control_commit, f".remote-implementation/requests/{rid}/request.json",
                                  cwd=source_repo)
    original_request = json.loads(request_bytes)
    validate_request(original_request)
    require(original_request["request_id"] == rid and sha256_bytes(request_bytes) == intent["request_sha256"],
            "RELEASE_SUPERSESSION_ORIGINAL_REQUEST_CHANGED")
    lock = intent["global_lock_commit"]
    require(git("merge-base", "--is-ancestor", lock, wa, cwd=source_repo,
                check=False).returncode == 0, "RELEASE_SUPERSESSION_LOCK_ANCESTRY_CHANGED")
    locked = json.loads(git_show_bytes(lock, STATE_PATH.as_posix(), cwd=source_repo))
    require(locked["active_request_id"] == rid and locked["active_request_sha256"] == intent["request_sha256"]
            and locked["active_operation"] == OP_UNPUBLISHED_SEAL_SUPERSESSION
            and locked["active_target_branch"] == branch and locked["lifecycle_state"] == "ACTIVE",
            "RELEASE_SUPERSESSION_LOCK_BINDING_CHANGED")
    current_main = request["expected_protected_main_sha"]
    require(git("merge-base", "--is-ancestor", successor["protected_main_sha"], current_main,
                cwd=source_repo, check=False).returncode == 0, "RELEASE_SUPERSESSION_MAIN_ANCESTRY_CHANGED")
    fetch_target_and_approval(source_repo, branch, target)
    with committed_intent(source_repo, control_commit, path=path, digest=digest, writeahead_commit=wa,
                          request=original_request, request_bytes=request_bytes, intent=intent) as (directory, bundle):
        sidecars = {name: (directory / name).read_bytes() for name in intent["sidecars"]}
        proof = json.loads(sidecars["prepared-proof.json"])
        manifest = json.loads(sidecars["release-manifest.json"])
        approved = json.loads(sidecars["approved-plan.json"])
        require(manifest["base_commit"] == bundle["preapply_predecessor_sha"]
                and manifest["changed_paths"] == proof["corrected_boundary"]["changed_paths"]
                and approved["approved_plan_hash"] == bundle["approved_plan_hash"]
                and bundle["prepared_commit_sha"] == target, "RELEASE_SUPERSESSION_CORRECTED_MANIFEST_CHANGED")
    require(remote_head(source_repo, branch) == target, "RELEASE_SUPERSESSION_TARGET_MOVED")
    return {
        "school_key": school, "target_branch": branch, "target_sha": target,
        "apply_request_id": rid, "successor_sha256": sha256_bytes(successor_bytes),
        "verification_sha256": sha256_bytes(fresh_bytes), "writeahead_sha256": digest,
        "protected_main_sha": current_main, "apply_protected_main_sha": successor["protected_main_sha"],
        "approved_plan_hash": bundle["approved_plan_hash"],
        "release_manifest_sha256": bundle["release_manifest_sha256"],
        "changed_path_count": len(manifest["changed_paths"]), "changed_paths": manifest["changed_paths"],
        "sidecars": sidecars, "manifest": manifest, "approved": approved,
        "unpublished_seal_supersession": {
            "original_boundary": proof["original_boundary"], "corrected_boundary": proof["corrected_boundary"],
            "envelope": proof["envelope"], "publication_paths": bundle["changed_paths"],
            "publication_file_sha256": bundle["changed_file_sha256"], "publication_deleted_paths": bundle["deleted_paths"],
            "fresh_verification_sha256": sha256_bytes(fresh_bytes), "fresh_tree_equivalence": "PASS",
        },
    }


def verify_unpublished_release_boundary(worktree, authority):
    """Verify clean C, both ordinary apply boundaries, and exact C=S tree."""
    target, manifest, school = authority["target_sha"], authority["manifest"], authority["school_key"]
    supersession = authority["unpublished_seal_supersession"]
    require(git("rev-parse", "HEAD", cwd=worktree).stdout.strip() == target
            and not git("status", "--porcelain", "--untracked-files=all", cwd=worktree).stdout.strip(),
            "RELEASE_SUPERSESSION_WORKTREE_NOT_EXACT_CLEAN")
    original, corrected = supersession["original_boundary"], supersession["corrected_boundary"]
    p = manifest["base_commit"]
    require(manifest["school_key"] == school
            and manifest["approved_plan_hash"] == authority["approved_plan_hash"] == corrected["approved_plan_hash"]
            and manifest["changed_paths"] == authority["changed_paths"] == corrected["changed_paths"]
            and len(manifest["changed_paths"]) == authority["changed_path_count"]
            and sha256_bytes(authority["sidecars"]["release-manifest.json"]) == authority["release_manifest_sha256"]
            and json.loads(authority["sidecars"]["release-manifest.json"]) == manifest,
            "RELEASE_SUPERSESSION_MANIFEST_SCOPE_CHANGED")
    fresh_corrected = verify_apply_boundary(worktree, school_key=school, predecessor_sha=p,
        applied_sha=corrected["applied_sha"],
        proof={**corrected, "prepared_commit_sha": corrected["applied_sha"], "release_manifest": manifest},
        approved_bytes=authority["sidecars"]["approved-plan.json"])
    require(fresh_corrected == corrected, "RELEASE_SUPERSESSION_CORRECTED_BOUNDARY_CHANGED")
    envelope = verify_supersession_envelope(worktree, predecessor_sha=p, original=original,
                                           corrected=corrected, successor_sha=target)
    require(envelope == supersession["envelope"]
            and supersession["fresh_tree_equivalence"] == "PASS", "RELEASE_SUPERSESSION_ENVELOPE_CHANGED")
    paths, hashes, deleted = exact_changed_files(worktree, original["applied_sha"], target)
    require(paths == supersession["publication_paths"]
            and hashes == supersession["publication_file_sha256"]
            and deleted == supersession["publication_deleted_paths"],
            "RELEASE_SUPERSESSION_PUBLICATION_SCOPE_CHANGED")
    return {
        "kind": "UNPUBLISHED_SEAL_DUAL_RELEASE_BOUNDARY_V1",
        "school_key": school, "approved_plan_hash": authority["approved_plan_hash"],
        "original_sealed_sha": original["applied_sha"], "corrected_apply_sha": corrected["applied_sha"],
        "target_sha": target, "target_tree_sha": envelope["successor_tree_sha"],
        "preapply_predecessor_sha": p, "full_rehearsal_changed_paths": manifest["changed_paths"],
        "publication_changed_paths": paths, "exact_corrected_tree_equivalence": "PASS",
        "owner_gate_2": False,
    }
