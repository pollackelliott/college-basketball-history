"""Exact local prepared bundle and immutable publication intent for unpublished supersession.

No function in this module acquires a lock or updates a ref. The remote
transaction must bind a verified intent to the global lock, commit its sidecars
before publication, and use the existing expected-predecessor CAS. The same
validator is intended for pre-publication, recovery, fresh verification and
downstream release binding.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from remote_implementation_control import classify_mutation, sha256_bytes
from remote_implementation_io import git, git_show_bytes
from remote_implementation_stage2_apply import verify_prepared_sealed_apply
from remote_implementation_unpublished_seal_boundary import (
    require, verify_apply_boundary, verify_supplemental_decisions,
    verify_supersession_envelope,
)

KIND = "REMOTE_IMPLEMENTATION_UNPUBLISHED_SEAL_SUPERSESSION_WRITEAHEAD_V1"
OPERATION = "UNPUBLISHED_SEAL_SUPERSESSION"
REQUIRED_SIDECARS = frozenset({
    "prepared-proof.json", "approved-preparation-summary.json", "owner-approval.json",
    "original-approved-plan.json", "approved-plan.json", "plan.json", "review.csv",
    "filled-review.csv", "integration-freeze.json", "supplemental-recommendation-map.json",
    "historical-game-type-challenge.json", "release-manifest.json", "pr-body.md", "visual-qa.md",
})
OPTIONAL_SIDECARS = frozenset({"phase0-preview.json", "venue-reconciliation.json"})


def _document(directory, name):
    return json.loads((directory / name).read_bytes())


def _sha(value, length):
    return isinstance(value, str) and re.fullmatch(r"[0-9a-f]{%d}" % length, value) is not None


def _apply_proof(boundary, manifest):
    return {**boundary, "prepared_commit_sha": boundary["applied_sha"],
            "release_manifest": manifest}


def _read_sidecars(directory):
    names = REQUIRED_SIDECARS | {name for name in OPTIONAL_SIDECARS if (directory / name).is_file()}
    require(all((directory / name).is_file() for name in names), "PREPARED_BUNDLE_SIDECAR_MISSING")
    return {name: sha256_bytes((directory / name).read_bytes()) for name in sorted(names)}


def exact_changed_files(repo, old, new):
    """Bind the entire publication diff G->C, independently of the P->S manifest."""
    paths = sorted(git("diff", "--name-only", "--no-renames", old, new, cwd=repo).stdout.splitlines())
    require(bool(paths) and len(set(paths)) == len(paths), "PUBLICATION_DIFF_INVALID")
    hashes, deleted = {}, []
    for path in paths:
        if git("cat-file", "-e", new + ":" + path, cwd=repo, check=False).returncode:
            deleted.append(path)
        else:
            hashes[path] = sha256_bytes(git_show_bytes(new, path, cwd=repo))
    return paths, hashes, deleted


def verify_prepared_bundle(repo, directory, *, expected_main, expected_target,
                           expected_preapply, approval_reference):
    """Reauthenticate local preparation artifacts and both ordinary apply boundaries."""
    directory = Path(directory)
    sidecars = _read_sidecars(directory)
    packet = _document(directory, "owner-approval.json")
    proof = _document(directory, "prepared-proof.json")
    summary = _document(directory, "approved-preparation-summary.json")
    owner, binding, validation = packet["owner_approval"], packet["authority"], packet["validation"]
    school = packet["school_key"]
    require(packet["kind"] == "NEW_MEXICO_SUPPLEMENTAL_OWNER_GATE_1_APPROVAL_RECOVERY"
            and packet["status"] == "SUPPLEMENTAL_HISTORICAL_AUTHORITY_APPROVED_GUARDED_SUPERSESSION_NOT_YET_AVAILABLE"
            and school == binding["exclusive_implementation_owner"] == "new-mexico"
            and owner["verbatim"] == "Approved. Proceed"
            and len(owner["decisions"]) == 2
            and packet["owner_gate_2"] is False and packet["live_publication"] is False
            and packet["live_gate1_seal_created"] is False, "OWNER_PACKET_INVALID")
    match = re.fullmatch(
        r"([0-9a-f]{40}):(transport/new-mexico-stage2-recommendations/0017-supplemental-owner-gate1-approval\.json):([0-9a-f]{40})",
        approval_reference,
    )
    require(match is not None, "OWNER_APPROVAL_REFERENCE_INVALID")
    require(git("rev-parse", match[1] + ":" + match[2], cwd=repo).stdout.strip() == match[3]
            and git_show_bytes(match[1], match[2], cwd=repo) == (directory / "owner-approval.json").read_bytes(),
            "OWNER_PACKET_BYTES_CHANGED")
    require(binding["original_sealed_successor"] == expected_target
            and binding["preapply_predecessor"] == expected_preapply
            and proof["approval_reference"] == summary["approval_reference"] == approval_reference
            and proof["protected_main_sha"] == summary["protected_main_sha"] == expected_main
            and proof["historical_control_commit"] == binding["controller_sha"]
            and summary["control_commit"] == proof["control_commit"]
            and git("merge-base", "--is-ancestor", binding["protected_main_sha"], expected_main,
                    cwd=repo, check=False).returncode == 0,
            "PREPARED_AUTHORITY_BINDING_CHANGED")
    require(sidecars["integration-freeze.json"] == binding["integration_freeze_sha256"]
            and sidecars["supplemental-recommendation-map.json"] == validation["recommendation_map_sha256"]
            and sidecars["historical-game-type-challenge.json"] == validation["challenge_sha256"],
            "PREPARED_INPUT_HASH_CHANGED")
    require(proof["fresh_apply_tree_equivalence"] == summary["fresh_apply_tree_equivalence"] == "PASS"
            and proof["live_publication"] is False and summary["live_publication"] is False
            and summary["candidate_seal_not_live_authority"] is True
            and summary["owner_gate_2"] is False and summary["tracked_remote_mutation"] == "NONE"
            and summary["owner_gate_1_supplemental_approved"] is True
            and summary["preserved_old_decisions"] == validation["original_decisions_preserved"] == 355
            and summary["exact_source_type_changes"] == summary["exact_canonical_type_changes"]
            == summary["exact_assertion_type_changes"] == 2
            and summary["decision_universe_sha256"] == validation["decision_universe_sha256"]
            and summary["recommendation_map_sha256"] == validation["recommendation_map_sha256"]
            and summary["approved_plan_hash_preview"] == validation["technical_preview_plan_hash"]
            and proof["preseal"]["preseal_status"] == "READY_TO_SEAL"
            and proof["preseal"]["approved_plan_hash_preview"] == validation["technical_preview_plan_hash"],
            "PREPARED_READINESS_PROOF_INVALID")
    old_approved = (directory / "original-approved-plan.json").read_bytes()
    new_approved = (directory / "approved-plan.json").read_bytes()
    original, corrected = proof["original_boundary"], proof["corrected_boundary"]
    # Reauthenticate the original immutable release manifest via the historical
    # controller's ordinary release-readiness request and exact write-ahead.
    old_request = json.loads(git_show_bytes(binding["controller_sha"],
        ".remote-implementation/requests/new-mexico-release-readiness-0001/request.json", cwd=repo))
    successor_ref = old_request["stage2_apply_successor"]
    successor_bytes = git_show_bytes(binding["controller_sha"], successor_ref["path"], cwd=repo)
    require(sha256_bytes(successor_bytes) == successor_ref["sha256"], "ORIGINAL_SUCCESSOR_HASH_CHANGED")
    old_successor = json.loads(successor_bytes)
    old_writeahead_bytes = git_show_bytes(binding["controller_sha"], old_successor["writeahead_manifest_path"], cwd=repo)
    require(sha256_bytes(old_writeahead_bytes) == old_successor["writeahead_manifest_sha256"],
            "ORIGINAL_WRITEAHEAD_HASH_CHANGED")
    old_writeahead = json.loads(old_writeahead_bytes)
    old_prefix = str(Path(old_successor["writeahead_manifest_path"]).parent)
    old_manifest_bytes = git_show_bytes(binding["controller_sha"], old_prefix + "/release-manifest.json", cwd=repo)
    require(sha256_bytes(old_manifest_bytes) == old_request["release_manifest_sha256"]
            == old_writeahead["sidecars"]["release-manifest.json"]
            and sha256_bytes(old_approved) == old_writeahead["sidecars"]["approved-plan.json"]
            and old_successor["approved_plan_hash"] == binding["original_seal_sha256"]
            and old_successor["actual_published_target_sha"] == expected_target,
            "ORIGINAL_SEALED_AUTHORITY_CHANGED")
    verified_old = verify_apply_boundary(repo, school_key=school, predecessor_sha=expected_preapply,
        applied_sha=expected_target, proof={**old_successor, "release_manifest": json.loads(old_manifest_bytes)},
        approved_bytes=old_approved)
    require(verified_old == original, "ORIGINAL_BOUNDARY_CHANGED")
    manifest = _document(directory, "release-manifest.json")
    verified_new = verify_apply_boundary(repo, school_key=school, predecessor_sha=expected_preapply,
        applied_sha=corrected["applied_sha"], proof=_apply_proof(corrected, manifest),
        approved_bytes=new_approved)
    require(verified_new == corrected, "CORRECTED_BOUNDARY_CHANGED")
    decisions = verify_supplemental_decisions(school, json.loads(old_approved),
                                               json.loads(new_approved), owner["decisions"])
    require(decisions == proof["decision_proof"]
            and decisions["supplemental_decision_ids"] == summary["supplemental_decisions"]
            and decisions["corrected_approved_plan_hash"] != validation["technical_preview_plan_hash"],
            "SUPPLEMENTAL_DECISION_PROOF_CHANGED")
    envelope = verify_supersession_envelope(repo, predecessor_sha=expected_preapply, original=original,
        corrected=corrected, successor_sha=proof["envelope"]["successor_sha"])
    require(envelope == proof["envelope"]
            and envelope["successor_tree_sha"] == summary["corrected_tree_sha"],
            "SUPERSESSION_ENVELOPE_CHANGED")
    paths, hashes, deleted = exact_changed_files(repo, expected_target, envelope["successor_sha"])
    require(paths == proof["changed_paths"]
            and deleted == [original["archive_path"]]
            and set(hashes) | set(deleted) == set(paths)
            and corrected["archive_path"] in hashes
            and hashes[corrected["archive_path"]] == sidecars["approved-plan.json"]
            and set(corrected["changed_paths"]) == (set(original["changed_paths"]) - {original["archive_path"]}) | {corrected["archive_path"]},
            "PUBLICATION_DIFF_CHANGED")
    return {
        "kind": "UNPUBLISHED_SEAL_PREPARED_BUNDLE_V1", "school_key": school,
        "approval_reference": approval_reference, "protected_main_sha": expected_main,
        "control_commit": proof["control_commit"],
        "predecessor_control_commit": proof["predecessor_control_commit"],
        "historical_control_commit": proof["historical_control_commit"],
        "original_sealed_sha": expected_target, "preapply_predecessor_sha": expected_preapply,
        "prepared_commit_sha": envelope["successor_sha"],
        "prepared_tree_sha": envelope["successor_tree_sha"],
        "prepared_parent_sha": expected_target, "corrected_apply_sha": corrected["applied_sha"],
        "approved_plan_hash": corrected["approved_plan_hash"],
        "original_approved_plan_hash": original["approved_plan_hash"],
        "release_manifest_sha256": sidecars["release-manifest.json"],
        "sidecars": sidecars, "changed_paths": paths, "changed_file_sha256": hashes,
        "deleted_paths": deleted, "fresh_prepublication_apply_equivalence": "PASS",
        "owner_gate_2": False, "live_publication": False,
    }


def make_writeahead(request, request_bytes, bundle, *, lock_commit):
    """Pure immutable intent; requires a separately acquired bound global lock."""
    require(json.loads(request_bytes) == request, "REQUEST_BYTES_CHANGED")
    require(request["operation"] == OPERATION
            and request["school_key"] == bundle["school_key"] == "new-mexico"
            and request["target_branch"] == "data/new-mexico-onboarding"
            and request["target_sha"] == bundle["original_sealed_sha"]
            and request["preapply_predecessor_sha"] == bundle["preapply_predecessor_sha"]
            and request["approval_reference"] == bundle["approval_reference"]
            and request["expected_protected_main_sha"] == bundle["protected_main_sha"]
            and request["previous_control_state_commit"] == bundle["predecessor_control_commit"]
            and request["owner_approval_sha256"] == bundle["sidecars"]["owner-approval.json"]
            and request["authority"] == {
                "unpublished_seal_supersession": True, "supplemental_owner_gate_1": True,
                "phase0": False, "recovery": False, "owner_gate_1": False,
                "owner_gate_2": False, "release": False,
            } and _sha(lock_commit, 40)
            and bundle["fresh_prepublication_apply_equivalence"] == "PASS"
            and bundle["live_publication"] is False and bundle["owner_gate_2"] is False,
            "WRITEAHEAD_REQUEST_BINDING_CHANGED")
    return {
        **bundle, "schema_version": 1, "kind": KIND, "operation": OPERATION,
        "request_id": request["request_id"], "request_sha256": sha256_bytes(request_bytes),
        "target_branch": request["target_branch"], "global_lock_commit": lock_commit,
        "expected_target_predecessor_sha": request["target_sha"],
        "mutation_state": "PREPARED_NOT_PUBLISHED", "repository_validation": "PASS",
    }


def validate_writeahead(repo, directory, request, request_bytes, writeahead, *, lock_commit):
    """Reconstruct the entire immutable intent rather than accepting a reported PASS."""
    bundle = verify_prepared_bundle(repo, directory, expected_main=request["expected_protected_main_sha"],
        expected_target=request["target_sha"], expected_preapply=request["preapply_predecessor_sha"],
        approval_reference=request["approval_reference"])
    expected = make_writeahead(request, request_bytes, bundle, lock_commit=lock_commit)
    require(expected == writeahead, "WRITEAHEAD_INTENT_CHANGED")
    return bundle


def publication_classification(writeahead, actual_target):
    """Use the existing generic recovery rule: G not published, exact C published, else STOP."""
    require(writeahead["kind"] == KIND and writeahead["operation"] == OPERATION,
            "WRITEAHEAD_KIND_CHANGED")
    return classify_mutation(writeahead["expected_target_predecessor_sha"], actual_target,
                             manifest=writeahead)
