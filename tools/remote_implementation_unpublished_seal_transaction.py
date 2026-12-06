"""Guarded unpublished sealed supersession transaction and independent fresh replay.

Uses the existing controller state/lock, durable write-ahead and expected-G CAS.
The original and corrected ordinary applies retain their separate immutable
manifests; the publication envelope's parents are exactly G and S.
"""
from __future__ import annotations

import json
import os
import tempfile
from collections import Counter
from contextlib import contextmanager
from pathlib import Path
from types import SimpleNamespace

from remote_implementation_control import (
    OP_UNPUBLISHED_SEAL_SUPERSESSION, MUTATION_PREPARED, MUTATION_PUBLISHED,
    MUTATION_DIVERGED, begin_request, bind_lock_commit, finalize_success,
    publish_ref_cas, validate_control_state, validate_request, verify_request_predecessor,
)
from remote_implementation_io import (
    ROOT, STATE_PATH, CONTROL_BRANCH, Stop, assert_protected_main_unchanged,
    commit_control, git, git_show_bytes, read_json, remote_head, run,
    sha256_bytes, sha256_file, write_json,
)
from remote_implementation_stage2_apply import add_detached_worktree, run_sealed_apply_tool
from remote_implementation_stage2_gate1_fill import run_stage2_gate1_fill_tool
from remote_implementation_stage2_preseal import run_stage2_preseal_rehearsal_tool
from remote_implementation_unpublished_seal_boundary import require
from remote_implementation_unpublished_seal_intent import (
    REQUIRED_SIDECARS, OPTIONAL_SIDECARS, make_writeahead, validate_writeahead,
    publication_classification,
)

OP = OP_UNPUBLISHED_SEAL_SUPERSESSION
SUCCESSOR_KIND = "REMOTE_IMPLEMENTATION_UNPUBLISHED_SEAL_SUPERSESSION_SUCCESSOR_V1"
FRESH_KIND = "REMOTE_IMPLEMENTATION_UNPUBLISHED_SEAL_SUPERSESSION_VERIFICATION_V1"


def same_control(repo, expected):
    require(git("rev-parse", "HEAD", cwd=repo).stdout.strip() == expected
            and remote_head(repo, CONTROL_BRANCH) == expected, "CONTROL_REF_MOVED")


def exact_main_and_target(repo, main, branch, target):
    assert_protected_main_unchanged(main)
    require(remote_head(repo, branch) == target, "TARGET_REF_MOVED")


def fetch_target_and_approval(repo, branch, target):
    git("fetch", "--no-tags", "origin", "refs/heads/" + branch, cwd=repo)
    require(git("rev-parse", "FETCH_HEAD", cwd=repo).stdout.strip() == target,
            "TARGET_FETCH_MOVED")
    git("fetch", "--no-tags", "origin",
        "refs/heads/transport/new-mexico-stage2-recommendations-20261202", cwd=repo)


def check_unpublished_pr(request, target, *, repo):
    result = run(["gh", "pr", "view", str(request["pr_number"]), "--json",
                  "state,headRefOid,headRefName,baseRefName"], cwd=repo)
    pr = json.loads(result.stdout)
    require(pr == {"state": "OPEN", "headRefOid": target,
                   "headRefName": request["target_branch"], "baseRefName": "main"},
            "UNPUBLISHED_RELEASE_PR_CHANGED")


def bind_prepared_state(active, intent, path, digest):
    require(active["active_operation"] == OP and active["active_request_id"] == intent["request_id"]
            and active["active_request_sha256"] == intent["request_sha256"]
            and active["active_lock_commit"] == intent["global_lock_commit"]
            and active["active_target_branch"] == intent["target_branch"]
            and active["lifecycle_state"] == "ACTIVE", "PREPARED_ACTIVE_LOCK_CHANGED")
    result = dict(active)
    result.update(transaction_state="PREPARED_NOT_PUBLISHED",
                  active_writeahead_path=path, active_writeahead_sha256=digest,
                  active_prepared_commit_sha=intent["prepared_commit_sha"],
                  active_prepared_tree_sha=intent["prepared_tree_sha"])
    return result


def successor_document(intent, *, path, digest, writeahead_commit, publication_cas,
                       recovery_request_id=None, recovery_classification=None):
    return {
        **intent, "kind": SUCCESSOR_KIND,
        "writeahead_manifest_path": path, "writeahead_manifest_sha256": digest,
        "writeahead_commit": writeahead_commit,
        "actual_published_target_sha": intent["prepared_commit_sha"],
        "publication_cas": publication_cas, "recovery_request_id": recovery_request_id,
        "recovery_classification": recovery_classification,
        "mutation_state": "COMPLETE", "final_transaction_state": "COMPLETE",
    }


@contextmanager
def committed_intent(repo, control_commit, *, path, digest, writeahead_commit,
                     request, request_bytes, intent):
    """Materialize only exact committed sidecars; verify the immutable intent."""
    require(isinstance(writeahead_commit, str)
            and git("merge-base", "--is-ancestor", writeahead_commit, control_commit,
                    cwd=repo, check=False).returncode == 0, "WRITEAHEAD_NOT_DURABLE_ANCESTOR")
    expected_path = ".remote-implementation/writeahead/%s/%s/writeahead-manifest.json" % (
        request["school_key"], request["request_id"])
    require(path == expected_path, "WRITEAHEAD_PATH_CHANGED")
    raw = git_show_bytes(writeahead_commit, path, cwd=repo)
    require(sha256_bytes(raw) == digest and json.loads(raw) == intent
            and git_show_bytes(control_commit, path, cwd=repo) == raw, "WRITEAHEAD_BYTES_CHANGED")
    names = set(intent["sidecars"])
    require(REQUIRED_SIDECARS <= names <= REQUIRED_SIDECARS | OPTIONAL_SIDECARS,
            "WRITEAHEAD_SIDECAR_SET_CHANGED")
    prefix = Path(path).parent
    with tempfile.TemporaryDirectory(prefix="unpublished-seal-intent-") as temp:
        directory = Path(temp)
        for name in sorted(names):
            member = (prefix / name).as_posix()
            sidecar = git_show_bytes(writeahead_commit, member, cwd=repo)
            require(sha256_bytes(sidecar) == intent["sidecars"][name]
                    and git_show_bytes(control_commit, member, cwd=repo) == sidecar,
                    "WRITEAHEAD_SIDECAR_CHANGED:" + name)
            (directory / name).write_bytes(sidecar)
        bundle = validate_writeahead(repo, directory, request, request_bytes, intent,
                                     lock_commit=intent["global_lock_commit"])
        yield directory, bundle


def validate_active_intent(active, intent, *, path, digest, writeahead_commit):
    require(active["active_operation"] == OP and active["active_request_id"] == intent["request_id"]
            and active["active_request_sha256"] == intent["request_sha256"]
            and active["active_lock_commit"] == intent["global_lock_commit"]
            and active["active_target_branch"] == intent["target_branch"]
            and active["active_expected_main_sha"] == intent["protected_main_sha"]
            and active["active_writeahead_path"] == path
            and active["active_writeahead_sha256"] == digest
            and active["active_writeahead_commit"] == writeahead_commit
            and active["active_prepared_commit_sha"] == intent["prepared_commit_sha"]
            and active["active_prepared_tree_sha"] == intent["prepared_tree_sha"]
            and active["transaction_state"] == "PREPARED_NOT_PUBLISHED"
            and active["lifecycle_state"] == "ACTIVE"
            and active["recovery_required"] is True, "ACTIVE_WRITEAHEAD_CHANGED")


def finalize_published(*, active, request, request_bytes, live_main, intent, path, digest,
                       writeahead_commit, expected_remote, publication_cas,
                       extra_paths=(), recovery_request_id=None, recovery_classification=None,
                       repo=None):
    repo = Path.cwd() if repo is None else repo
    validate_active_intent(active, intent, path=path, digest=digest, writeahead_commit=writeahead_commit)
    same_control(repo, expected_remote)
    exact_main_and_target(repo, live_main, request["target_branch"], intent["prepared_commit_sha"])
    require(live_main == intent["protected_main_sha"], "FINAL_MAIN_CHANGED")
    with committed_intent(repo, expected_remote, path=path, digest=digest,
                          writeahead_commit=writeahead_commit, request=request,
                          request_bytes=request_bytes, intent=intent):
        successor = successor_document(intent, path=path, digest=digest, writeahead_commit=writeahead_commit,
                                       publication_cas=publication_cas,
                                       recovery_request_id=recovery_request_id,
                                       recovery_classification=recovery_classification)
    school, rid = request["school_key"], request["request_id"]
    successor_path = Path(".remote-implementation/successors") / school / rid / "successor-manifest.json"
    write_json(successor_path, successor)
    finished = finalize_success(active, request_id=rid, last_operation={
        "operation": OP, "request_id": rid, "school_key": school,
        "protected_main_sha": live_main, "target_branch": request["target_branch"],
        "target_predecessor_sha": request["target_sha"], "target_sha": intent["prepared_commit_sha"],
        "preapply_predecessor_sha": intent["preapply_predecessor_sha"],
        "prepared_tree_sha": intent["prepared_tree_sha"],
        "approved_plan_hash": intent["approved_plan_hash"],
        "release_manifest_sha256": intent["release_manifest_sha256"],
        "writeahead_manifest_path": path, "writeahead_manifest_sha256": digest,
        "successor_manifest_path": successor_path.as_posix(),
        "successor_manifest_sha256": sha256_file(successor_path),
        "fresh_runner_verification": "PENDING", "remote_unpublished_seal_equivalence": "PENDING",
        "owner_gate_2_approved": False, "recovery_request_id": recovery_request_id,
        "recovery_classification": recovery_classification,
    })
    if recovery_request_id and recovery_request_id not in finished["consumed_request_ids"]:
        finished["consumed_request_ids"].append(recovery_request_id)
    validate_control_state(finished)
    write_json(STATE_PATH, finished)
    return commit_control(expected_remote, "finalize unpublished sealed supersession " + rid,
                          [STATE_PATH, successor_path, *extra_paths])


def run_supersession(state, request, request_bytes, request_commit, predecessor_commit,
                     live_main, *, diag):
    """Actual guarded operation. No release or Gate 2 authority is conferred."""
    from remote_implementation_unpublished_seal_prepare import prepare
    repo = Path.cwd()
    validate_request(request)
    require(request["operation"] == OP and request["previous_control_state_commit"] == predecessor_commit,
            "REQUEST_PREDECESSOR_CHANGED")
    same_control(repo, request_commit)
    exact_main_and_target(repo, live_main, request["target_branch"], request["target_sha"])
    check_unpublished_pr(request, request["target_sha"], repo=repo)
    # Build and independently validate the complete local candidate before the
    # global mutation lock. If this fails there has been no remote mutation.
    bundle = prepare(SimpleNamespace(
        control=repo, candidate_sha=live_main, control_commit=request_commit,
        predecessor_control=predecessor_commit, expected_main=live_main,
        expected_target=request["target_sha"], expected_preapply=request["preapply_predecessor_sha"],
        approval_reference=request["approval_reference"], diag=diag,
    ))
    require(bundle["sidecars"]["owner-approval.json"] == request["owner_approval_sha256"]
            and bundle["control_commit"] == request_commit
            and bundle["predecessor_control_commit"] == predecessor_commit,
            "OWNER_APPROVAL_OR_PREPARATION_REQUEST_BINDING_CHANGED")
    same_control(repo, request_commit)
    exact_main_and_target(repo, live_main, request["target_branch"], request["target_sha"])
    check_unpublished_pr(request, request["target_sha"], repo=repo)
    active = begin_request(state, request, sha256_bytes(request_bytes),
                           run_id=os.environ.get("GITHUB_RUN_ID", "local"),
                           run_attempt=os.environ.get("GITHUB_RUN_ATTEMPT", "1"),
                           request_commit=request_commit)
    archive = Path(".remote-implementation/requests") / request["request_id"] / "request.json"
    archive.parent.mkdir(parents=True, exist_ok=True)
    archive.write_bytes(request_bytes)
    write_json(STATE_PATH, active)
    lock = commit_control(request_commit, "acquire unpublished seal supersession lock " + request["request_id"],
                          [STATE_PATH, archive])
    active = bind_lock_commit(active, lock)
    write_json(STATE_PATH, active)
    bound_lock = commit_control(lock, "bind unpublished seal supersession lock " + request["request_id"], [STATE_PATH])

    intent = make_writeahead(request, request_bytes, bundle, lock_commit=lock)
    directory = Path(".remote-implementation/writeahead") / request["school_key"] / request["request_id"]
    require(not directory.exists(), "WRITEAHEAD_ALREADY_EXISTS")
    directory.mkdir(parents=True)
    for name, digest in intent["sidecars"].items():
        raw = (diag / name).read_bytes()
        require(sha256_bytes(raw) == digest, "PREPARED_SIDECAR_CHANGED:" + name)
        (directory / name).write_bytes(raw)
    path = (directory / "writeahead-manifest.json").as_posix()
    write_json(Path(path), intent)
    digest = sha256_file(Path(path))
    active = bind_prepared_state(active, intent, path, digest)
    write_json(STATE_PATH, active)
    writeahead_commit = commit_control(bound_lock, "persist unpublished seal write-ahead " + request["request_id"],
                                       [STATE_PATH, directory])
    active["active_writeahead_commit"] = writeahead_commit
    write_json(STATE_PATH, active)
    bound_writeahead = commit_control(writeahead_commit, "bind unpublished seal write-ahead " + request["request_id"],
                                      [STATE_PATH])
    validate_active_intent(active, intent, path=path, digest=digest, writeahead_commit=writeahead_commit)
    with committed_intent(repo, bound_writeahead, path=path, digest=digest,
                          writeahead_commit=writeahead_commit, request=request,
                          request_bytes=request_bytes, intent=intent):
        same_control(repo, bound_writeahead)
        exact_main_and_target(repo, live_main, request["target_branch"], request["target_sha"])
        check_unpublished_pr(request, request["target_sha"], repo=repo)
        require(publication_classification(intent, request["target_sha"]) == MUTATION_PREPARED,
                "PUBLICATION_NOT_PREPARED")
        publish_ref_cas(repo, branch=request["target_branch"],
                        prepared_commit=intent["prepared_commit_sha"],
                        expected_predecessor=request["target_sha"])
    result = finalize_published(active=active, request=request, request_bytes=request_bytes,
            live_main=live_main, intent=intent, path=path, digest=digest,
            writeahead_commit=writeahead_commit, expected_remote=bound_writeahead,
            publication_cas="EXISTING_REF_CAS_PASS", repo=repo)
    print("UNPUBLISHED SEAL SUPERSESSION: PUBLISHED; FRESH VERIFICATION PENDING", result)


def recover_published(*, state, recovery_request, recovery_commit, predecessor_commit,
                      live_main, manifest, recovery_directory, classification):
    """Adopt only exact published C. Never replay CAS or invent a new seal."""
    repo = Path.cwd()
    require(classification == MUTATION_PUBLISHED
            and state["active_operation"] == OP and manifest["operation"] == OP,
            "RECOVERY_NOT_EXACT_PUBLISHED_SUPERSESSION")
    original_bytes = git_show_bytes(predecessor_commit,
        ".remote-implementation/requests/%s/request.json" % state["active_request_id"], cwd=repo)
    require(sha256_bytes(original_bytes) == state["active_request_sha256"] == manifest["request_sha256"],
            "RECOVERY_REQUEST_HASH_CHANGED")
    request = json.loads(original_bytes)
    validate_request(request)
    fetch_target_and_approval(repo, request["target_branch"], manifest["prepared_commit_sha"])
    require(publication_classification(manifest, remote_head(repo, request["target_branch"])) == MUTATION_PUBLISHED,
            "RECOVERY_TARGET_DIVERGED")
    result = finalize_published(active=state, request=request, request_bytes=original_bytes,
        live_main=live_main, intent=manifest, path=state["active_writeahead_path"],
        digest=state["active_writeahead_sha256"], writeahead_commit=state["active_writeahead_commit"],
        expected_remote=recovery_commit, publication_cas="RECOVERY_ADOPTION_EXACT_MATCH",
        extra_paths=[recovery_directory], recovery_request_id=recovery_request["request_id"],
        recovery_classification=classification, repo=repo)
    print("UNPUBLISHED SEAL SUPERSESSION RECOVERY: EXACT PUBLISHED ADOPTED", result)


def replay_exact_apply(repo, directory, bundle, diag):
    """Independent full permanent fill/preseal/apply from P using exact sealed bytes."""
    proof = json.loads((directory / "prepared-proof.json").read_bytes())
    corrected = proof["corrected_boundary"]
    school, p = bundle["school_key"], bundle["preapply_predecessor_sha"]
    def optional(name):
        path = directory / name
        return path.read_bytes() if path.is_file() else None
    common = dict(freeze_bytes=(directory / "integration-freeze.json").read_bytes(),
                  phase0_preview_bytes=optional("phase0-preview.json"), tool_repo=ROOT)
    venue = dict(venue_reconciliation_bytes=optional("venue-reconciliation.json"))
    plan_bytes, review_bytes = (directory / "plan.json").read_bytes(), (directory / "review.csv").read_bytes()
    map_bytes = (directory / "supplemental-recommendation-map.json").read_bytes()
    filled_bytes = (directory / "filled-review.csv").read_bytes()
    actions = Counter(json.loads(map_bytes)["decisions"].values())
    target = add_detached_worktree(p, school, source_repo=repo, prefix="unpublished-seal-independent")
    branch = git("branch", "--show-current", cwd=target).stdout.strip()
    try:
        filled = run_stage2_gate1_fill_tool(target, school, diag=diag / "fill", **common,
            plan_bytes=plan_bytes, review_bytes=review_bytes, map_bytes=map_bytes,
            expected_action_counts=dict(actions), expected_decision_count=sum(actions.values()))
        require(filled["filled_review_bytes"] == filled_bytes, "INDEPENDENT_FILL_CHANGED")
        preseal_args = dict(plan_bytes=plan_bytes, filled_review_bytes=filled_bytes,
            expected_approved_plan_hash_preview=proof["preseal"]["approved_plan_hash_preview"])
        preseal = run_stage2_preseal_rehearsal_tool(target, school, diag=diag / "preseal",
                                                     **common, **venue, **preseal_args)
        require({key: preseal[key] for key in proof["preseal"]} == proof["preseal"],
                "INDEPENDENT_PRESEAL_CHANGED")
        authority = {**preseal_args, **venue, "freeze_bytes": common["freeze_bytes"],
            "phase0_preview_bytes": common["phase0_preview_bytes"],
            "approved_plan_bytes": (directory / "approved-plan.json").read_bytes(),
            "seal_manifest": {"approved_plan_hash": bundle["approved_plan_hash"]},
            "expected_changed_path_count": proof["preseal"]["changed_path_count"]}
        applied = run_sealed_apply_tool(target, school, p, authority=authority,
                                        diag=diag / "apply", tool_repo=ROOT, prepare_commit=False)
        for key in ("prepared_tree_sha", "changed_paths", "changed_file_sha256", "deleted_paths"):
            require(applied[key] == corrected[key], "INDEPENDENT_APPLY_CHANGED:" + key)
        require(applied["prepared_tree_sha"] == bundle["prepared_tree_sha"],
                "INDEPENDENT_PUBLICATION_TREE_CHANGED")
    finally:
        git("worktree", "remove", "--force", str(target), cwd=repo)
        git("branch", "-D", branch, cwd=repo)
    return {"fresh_apply_tree_equivalence": "PASS", "fresh_fill_equivalence": "PASS",
            "fresh_preseal_equivalence": "PASS", "fresh_tree_sha": bundle["prepared_tree_sha"]}


def fresh_verify(live_main, control_head, state, *, diag):
    repo = Path.cwd()
    last = state["last_operation"]
    require(last["operation"] == OP and last["protected_main_sha"] == live_main
            and state["lifecycle_state"] == "IDLE" and state["transaction_state"] == "COMPLETE",
            "FRESH_CONTROL_BOUNDARY_CHANGED")
    if last["fresh_runner_verification"] == "PASS":
        print("UNPUBLISHED SEAL SUPERSESSION EQUIVALENCE: PASS (already verified)")
        return 0
    require(last["fresh_runner_verification"] == "PENDING", "FRESH_VERIFICATION_NOT_PENDING")
    rid = last["request_id"]
    require(rid in state["consumed_request_ids"], "FRESH_REQUEST_NOT_CONSUMED")
    same_control(repo, control_head)
    raw = git_show_bytes(control_head, last["successor_manifest_path"], cwd=repo)
    require(sha256_bytes(raw) == last["successor_manifest_sha256"], "FRESH_SUCCESSOR_HASH_CHANGED")
    successor = json.loads(raw)
    require(successor["kind"] == SUCCESSOR_KIND and successor["actual_published_target_sha"] == last["target_sha"]
            and successor["request_id"] == rid and successor["approved_plan_hash"] == last["approved_plan_hash"]
            and successor["release_manifest_sha256"] == last["release_manifest_sha256"],
            "FRESH_SUCCESSOR_BINDING_CHANGED")
    path, digest, wa_commit = (successor["writeahead_manifest_path"], successor["writeahead_manifest_sha256"],
                                successor["writeahead_commit"])
    intent = json.loads(git_show_bytes(wa_commit, path, cwd=repo))
    require(successor == successor_document(intent, path=path, digest=digest, writeahead_commit=wa_commit,
                publication_cas=successor["publication_cas"], recovery_request_id=successor["recovery_request_id"],
                recovery_classification=successor["recovery_classification"]),
            "FRESH_SUCCESSOR_INTENT_CHANGED")
    request_bytes = git_show_bytes(control_head, ".remote-implementation/requests/" + rid + "/request.json", cwd=repo)
    request = json.loads(request_bytes)
    validate_request(request)
    require(intent["request_sha256"] == sha256_bytes(request_bytes)
            and intent["protected_main_sha"] == live_main, "FRESH_REQUEST_CHANGED")
    fetch_target_and_approval(repo, last["target_branch"], last["target_sha"])
    with committed_intent(repo, control_head, path=path, digest=digest, writeahead_commit=wa_commit,
                          request=request, request_bytes=request_bytes, intent=intent) as (directory, bundle):
        replay = replay_exact_apply(repo, directory, bundle, diag)
    same_control(repo, control_head)
    exact_main_and_target(repo, live_main, last["target_branch"], last["target_sha"])
    proof = {"kind": FRESH_KIND, "operation": OP, "school_key": last["school_key"],
             "request_id": rid, "target_branch": last["target_branch"], "target_sha": last["target_sha"],
             "protected_main_sha": live_main, "successor_manifest_sha256": last["successor_manifest_sha256"],
             "writeahead_manifest_sha256": digest, "approved_plan_hash": last["approved_plan_hash"],
             "release_manifest_sha256": last["release_manifest_sha256"],
             "original_sealed_sha": intent["original_sealed_sha"],
             "preapply_predecessor_sha": intent["preapply_predecessor_sha"],
             "corrected_apply_sha": intent["corrected_apply_sha"], **replay, "owner_gate_2": False}
    proof_path = Path(".remote-implementation/verifications") / last["school_key"] / rid / "unpublished-seal-verification.json"
    write_json(proof_path, proof)
    local = read_json(STATE_PATH)
    require(local == state, "FRESH_LOCAL_CONTROL_CHANGED")
    local["last_operation"].update(fresh_runner_verification="PASS",
        remote_unpublished_seal_equivalence="PASS", fresh_verification_path=proof_path.as_posix(),
        fresh_verification_sha256=sha256_file(proof_path))
    write_json(STATE_PATH, local)
    commit_control(control_head, "persist independent unpublished seal equivalence " + rid, [STATE_PATH, proof_path])
    print("UNPUBLISHED SEAL SUPERSESSION EQUIVALENCE: PASS")
    return 0


def rehearse_control_intent(repo, directory, bundle, state, predecessor_control):
    """Exercise actual validators with the exact candidate bundle, no writes or ref changes."""
    state_raw = git_show_bytes(predecessor_control, STATE_PATH.as_posix(), cwd=repo)
    request = {"schema_version": 1, "kind": "REMOTE_IMPLEMENTATION_REQUEST",
        "request_id": "new-mexico-unpublished-seal-candidate-rehearsal", "operation": OP,
        "school_key": bundle["school_key"], "target_branch": "data/new-mexico-onboarding",
        "target_sha": bundle["original_sealed_sha"], "preapply_predecessor_sha": bundle["preapply_predecessor_sha"],
        "expected_protected_main_sha": bundle["protected_main_sha"],
        "previous_control_state_commit": predecessor_control,
        "previous_control_state_sha256": sha256_bytes(state_raw),
        "approval_reference": bundle["approval_reference"],
        "owner_approval_sha256": bundle["sidecars"]["owner-approval.json"], "pr_number": 763,
        "creation_provenance": {"origin": "local candidate only", "authorization": "approved supplemental packet"},
        "authority": {"unpublished_seal_supersession": True, "supplemental_owner_gate_1": True,
                      "phase0": False, "recovery": False, "owner_gate_1": False,
                      "owner_gate_2": False, "release": False}}
    verify_request_predecessor(state, state_raw, predecessor_control, request, bundle["protected_main_sha"])
    raw = (json.dumps(request, sort_keys=True) + "\n").encode()
    active = begin_request(state, request, sha256_bytes(raw), run_id="candidate", run_attempt="1",
                           request_commit=predecessor_control)
    # Synthetic lock identity only, not a durable or acquired lock.
    active = bind_lock_commit(active, predecessor_control)
    intent = make_writeahead(request, raw, bundle, lock_commit=predecessor_control)
    require(validate_writeahead(repo, directory, request, raw, intent, lock_commit=predecessor_control) == bundle,
            "CANDIDATE_INTENT_REPLAY_CHANGED")
    active = bind_prepared_state(active, intent, "candidate-only", "a"*64)
    active["active_writeahead_commit"] = predecessor_control
    validate_active_intent(active, intent, path="candidate-only", digest="a"*64, writeahead_commit=predecessor_control)
    require(publication_classification(intent, request["target_sha"]) == MUTATION_PREPARED
            and publication_classification(intent, bundle["prepared_commit_sha"]) == MUTATION_PUBLISHED
            and publication_classification(intent, None) == MUTATION_DIVERGED,
            "CANDIDATE_RECOVERY_CLASSIFICATION_CHANGED")
    return {"request_validation": "PASS", "in_memory_lock_binding": "PASS",
            "exact_writeahead_reconstruction": "PASS", "recovery_classification": "PASS",
            "remote_ref_mutation": "NONE", "live_lock_acquired": False, "owner_gate_2": False}
