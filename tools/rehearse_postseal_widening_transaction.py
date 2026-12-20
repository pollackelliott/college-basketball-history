#!/usr/bin/env python3
"""Candidate-only rehearsal of actual transaction preparation, twice in isolated clones.

No live request or grant is created. The synthetic request exists only in process
memory, is never archived on the real control branch, and cannot dispatch a
workflow. Only the worktree constructor is substituted to guarantee a local
networkless repository. The actual authority loader, Phase 0 preparation,
manifest augmentation and envelope constructor run without bypasses.
"""
from __future__ import annotations

import json
import subprocess
import tempfile
from pathlib import Path
from unittest.mock import patch

from postseal_scope_widening import require, source_index
from postseal_scope_widening_authority import load_widening_transaction_authority
from rehearse_postseal_scope_widening import git, fetch
from remote_implementation_io import REQUIRED_PACKAGE_FILES
import remote_implementation_scope_supersession_transaction as tx

ROOT = Path(__file__).resolve().parents[1]


def local(repo, *args):
    return subprocess.check_output(["git","-C",str(repo),*args]).decode().strip()


def rehearsal_request(spec, spec_hash, runtime):
    # This fixture is confined to the candidate process; it is not a durable
    # owner approval and never reaches begin_request/commit_control/publish.
    school = spec["school_key"]
    metadata = spec["target_metadata_expected"]
    request = {
        "schema_version":1, "kind":"REMOTE_IMPLEMENTATION_REQUEST",
        "operation":"PHASE0_SCOPE_SUPERSESSION",
        "request_id":f"{school}-widening-rehearsal-only",
        "school_key":school, "target_branch":spec["target_branch"],
        "target_sha":spec["target_sha"], "expected_protected_main_sha":runtime,
        "previous_control_state_commit":spec["control_checkpoint"]["commit_sha"],
        "previous_control_state_sha256":spec["control_checkpoint"]["control_state_sha256"],
        "research_checkpoint":spec["research_checkpoint"],
        "venue_reconciliation":None, "conference_reconciliation":None,
        "history_scope":{"start_season":metadata["history_start_season"],
                         "basis":metadata["history_scope_basis"],
                         "intervals":metadata["history_scope_intervals"],
                         "notes":"Owner scope ruling bound to exact spec " + spec_hash},
        "scope_supersession_spec":{"path":f".remote-implementation/inputs/{school}/scope.json",
                                   "sha256":spec_hash},
        "scope_supersession_authorization":{"approved":True,
            "authority_kind":"CONTROL_CENTER_EXPLICIT",
            "authorization_basis":"LOCAL_REHEARSAL_FIXTURE_NOT_LIVE_AUTHORITY",
            "spec_sha256":spec_hash},
        "creation_provenance":{"origin":"isolated candidate test fixture",
            "authorization":"LOCAL_REHEARSAL_FIXTURE_NOT_LIVE_AUTHORITY"},
        "authority":{"phase0_scope_supersession":True,
                     "phase0":False,"owner_gate_1":False,
                     "owner_gate_2":False,"release":False,"recovery":False},
        "postseal_scope_widening":{"kind":"POSTSEAL_SCOPE_WIDENING_V1",
            "live_execution_approved":True, "spec_sha256":spec_hash,
            "approved_runtime_main_sha":runtime,
            "authorization_reference":"LOCAL_REHEARSAL_FIXTURE_NOT_LIVE_AUTHORITY",
            "owner_scope_ruling":spec["new_scope"],"release_hold_url":spec["release_hold_url"],
            "fresh_stage2_required":True},
    }
    for key in ("superseded_phase0_successor","superseded_successor",
                "superseded_successor_verification","superseded_integration_freeze_sha256",
                "superseded_semantic_snapshot_sha256"):
        request[key] = spec[key]
    return request


def rehearse_transaction_prepare(original_authority, spec):
    runtime = git("rev-parse","HEAD").decode().strip()
    school = spec["school_key"]
    fetch(spec["research_checkpoint"]["research_base_sha"])
    req = rehearsal_request(spec, original_authority["expected_spec_sha256"], runtime)

    def independently_prepare(*, census=False):
        auth = load_widening_transaction_authority(req, original_authority["spec_bytes"], runtime)
        require(auth["widening_authority"] == original_authority, "INDEPENDENT_AUTHORITY_DRIFT")
        tx._verify_original_freeze_binding(spec["control_checkpoint"]["commit_sha"],
            json.loads(auth["widening_authority"]["phase0_bytes"]),req)
        with tempfile.TemporaryDirectory(prefix="widening-transaction-rehearsal-") as tmp:
            root = Path(tmp)
            worktree = root/"repo"
            subprocess.run(["git","clone","--quiet","--shared","--no-checkout",
                            str(ROOT),str(worktree)],check=True)
            local(worktree,"remote","remove","origin")
            local(worktree,"update-ref","refs/remotes/origin/main",runtime)
            local(worktree,"checkout","--quiet","-b",spec["target_branch"][len("refs/heads/"): ] if spec["target_branch"].startswith("refs/heads/") else spec["target_branch"],runtime)
            local(worktree,"config","user.name","Candidate rehearsal")
            local(worktree,"config","user.email","candidate@invalid")
            require(not local(worktree,"remote"), "REHEARSAL_REMOTE_PRESENT")
            # Actual transaction preparation, but no actual lock or remote
            # mutations. Explicitly fail if any publication primitive is called.
            def forbidden(*args,**kwargs):
                raise AssertionError("candidate attempted control/ref publication")
            with patch.object(tx,"add_isolated_worktree",return_value=worktree), \
                 patch.object(tx,"commit_control",side_effect=forbidden), \
                 patch.object(tx,"publish_ref_cas",side_effect=forbidden):
                prepared = tx.prepare_scope_supersession(
                    request=req,authority=auth,live_main=runtime,diag=root/"diag")
            require(not local(worktree,"remote"), "REHEARSAL_REMOTE_PRESENT_AFTER")
            require(prepared["prepared_parent_sha"] == spec["target_sha"]
                    and prepared["prepared_main_parent_sha"] == runtime,
                    "ENVELOPE_PARENT_BINDING")
            parents = local(worktree,"rev-list","--parents","-n","1",prepared["prepared_commit_sha"]).split()
            require(parents[1:] == [spec["target_sha"],runtime], "ENVELOPE_PARENT_ORDER")
            integration = json.loads(prepared["freeze_bytes"])
            widening = integration["scope_supersession"]["postseal_widening"]
            require(widening["old_release_authority"] == "SUPERSEDED"
                    and all(widening[k] is True for k in
                        ("fresh_stage2_required","fresh_gate1_required","fresh_seal_required","fresh_gate2_required")),
                    "STALE_RELEASE_AUTHORITY")
            require(prepared["proof"]["retained_semantic_equivalence"] == "PASS"
                    and prepared["proof"]["source_game_count_after"] == spec["expected_source_game_count_after"]
                    and prepared["proof"]["excluded_source_game_count"] == 0,
                    "PREPARED_SOURCE_COUNT")
            require(widening["prior_sealed_decisions"] == auth["prior_seal_evidence"]
                    == prepared["proof"]["prior_sealed_decisions"], "PRIOR_DECISION_EVIDENCE")
            recovery = rehearse_local_recovery(worktree, root, spec, prepared)
            if census:
                from audit_postseal_stage2_census import audit_census
                audit_census(worktree, root, spec, prepared, auth["prior_seal_evidence"])
            return {"local_cas_recovery":recovery,
                    "prior_sealed_decisions":auth["prior_seal_evidence"], **{k:prepared[k] for k in ("prepared_tree_sha","prepared_parent_sha",
                "prepared_main_parent_sha","changed_paths","changed_file_sha256",
                "candidate_zip_sha256","candidate_package_member_sha256",
                "integration_freeze_sha256","semantic_snapshot_sha256",
                "proof_sha256","history_scope","repository_validation")}}

    first = independently_prepare(census=True)
    second = independently_prepare()
    require(first == second, "FRESH_TRANSACTION_PREPARATION_REPLAY_DRIFT")
    return {"status":"LOCAL_PERMANENT_STAGE1_PHASE0_PASS",
            "transaction_preparation":"PASS","fresh_local_exact_replay":"PASS",
            "runtime_sha":runtime,"authenticated_protected_main_sha":spec["protected_main_sha"],
            "source_count":spec["expected_source_game_count_after"],
            "ref_mutation":"NONE_REMOTE","live_transaction":"NOT_EXECUTED",**first}


def rehearse_local_recovery(worktree, root, spec, prepared):
    """Real Git CAS, exact published/prepared/diverged classifications; local only."""
    from remote_implementation_control import (
        publish_ref_cas, classify_mutation, recovery_expected_predecessor,
        RemoteImplementationError, MUTATION_NOT_ATTEMPTED, MUTATION_PREPARED,
        MUTATION_PUBLISHED, MUTATION_COMPLETE, MUTATION_DIVERGED,
        verify_sidecar_hashes,
    )
    from postseal_scope_widening import digest
    remote = root/"local-recovery.git"
    subprocess.run(["git","init","--bare","--quiet",str(remote)],check=True)
    branch = spec["target_branch"]
    predecessor = spec["target_sha"]
    successor = prepared["prepared_commit_sha"]
    manifest = {"expected_target_predecessor_sha":predecessor,
                "prepared_commit_sha":successor,
                "prepared_tree_sha":prepared["prepared_tree_sha"],
                "sidecars":{"integration-freeze.json":prepared["integration_freeze_sha256"]}}
    bundle = root/"recovery-sidecars"
    bundle.mkdir()
    (bundle/"integration-freeze.json").write_bytes(prepared["freeze_bytes"])
    verify_sidecar_hashes(manifest,bundle)
    require(recovery_expected_predecessor(None,{"target_branch":branch,"target_sha":predecessor},
                                          branch) == predecessor, "PREWRITEAHEAD_PREDECESSOR")
    require(classify_mutation(predecessor,predecessor) == MUTATION_NOT_ATTEMPTED,
            "RECOVERY_NOT_ATTEMPTED")
    require(classify_mutation(predecessor,predecessor,manifest=manifest) == MUTATION_PREPARED,
            "RECOVERY_PREPARED")
    require(classify_mutation(predecessor,prepared["prepared_main_parent_sha"],manifest=manifest) == MUTATION_DIVERGED,
            "RECOVERY_DIVERGED")
    # This URL is a temporary filesystem path, never a GitHub remote.
    local(worktree,"push","--quiet",str(remote),f"{predecessor}:refs/heads/{branch}")
    publish_ref_cas(worktree, branch=branch, prepared_commit=successor,
                    expected_predecessor=predecessor,remote=str(remote))
    live = local(remote,"rev-parse",f"refs/heads/{branch}")
    require(live == successor, "LOCAL_CAS_TARGET")
    require(classify_mutation(predecessor,live,manifest=manifest) == MUTATION_PUBLISHED,
            "RECOVERY_EXACT_PUBLICATION")
    finalized = {"prepared_commit_sha":successor,"actual_published_target_sha":successor,
                 "final_transaction_state":"COMPLETE"}
    require(classify_mutation(predecessor,live,manifest=manifest,successor=finalized) == MUTATION_COMPLETE,
            "RECOVERY_COMPLETE")
    try:
        publish_ref_cas(worktree, branch=branch, prepared_commit=successor,
                        expected_predecessor=predecessor,remote=str(remote))
    except RemoteImplementationError:
        pass
    else:
        raise AssertionError("stale CAS unexpectedly accepted")
    require(local(remote,"rev-parse",f"refs/heads/{branch}") == successor,"STALE_CAS_DRIFT")
    (bundle/"integration-freeze.json").write_bytes(prepared["freeze_bytes"] + b" ")
    try:
        verify_sidecar_hashes(manifest,bundle)
    except RemoteImplementationError:
        pass
    else:
        raise AssertionError("tampered recovery sidecar accepted")
    require(not local(worktree,"remote"),"NETWORK_REMOTE_ADDED")
    return {"local_git_cas":"PASS","prewriteahead":"PASS","prepared":"PASS",
            "published_exact":"PASS","complete":"PASS","diverged_stop":"PASS",
            "stale_cas_rejected":True,"tampered_sidecar_rejected":True}
