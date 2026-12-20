"""Fail-closed exact request/spec binding for post-seal widening.

This module authenticates inputs for the existing guarded scope transaction.
It does not lock, publish, approve Gate 1/2 or confer release authority.
"""
from __future__ import annotations

from postseal_scope_widening import digest, load_object, require, strict_widening
from remote_implementation_control import validate_request


def validate_widening_request_binding(request, spec_bytes, live_main):
    validate_request(request)
    spec = load_object(spec_bytes)
    grant = request.get("postseal_scope_widening")
    require(isinstance(grant, dict), "LIVE_AUTHORIZATION_REQUIRED")
    require(request["expected_protected_main_sha"] == live_main
            and grant["approved_runtime_main_sha"] == live_main,
            "LIVE_MAIN_BINDING")
    require(digest(spec_bytes) == grant["spec_sha256"]
            == request["scope_supersession_spec"]["sha256"], "SPEC_BINDING")
    require(spec.get("kind") == "REMOTE_IMPLEMENTATION_SCOPE_SUPERSESSION"
            and spec.get("schema_version") == 1
            and strict_widening(spec["old_scope"], spec["new_scope"]),
            "NOT_STRICT_SUPERSET")
    require(grant["owner_scope_ruling"] == spec["new_scope"]
            and grant["release_hold_url"] == spec["release_hold_url"]
            and spec["execution_authorized"] is False, "OWNER_RULING_BINDING")
    require(request["school_key"] == spec["school_key"]
            and request["target_branch"] == spec["target_branch"]
            and request["target_sha"] == spec["target_sha"], "TARGET_BINDING")
    cp = spec["control_checkpoint"]
    require(request["previous_control_state_commit"] == cp["commit_sha"]
            and request["previous_control_state_sha256"] == cp["control_state_sha256"],
            "PREVIEW_CONTROL_BINDING")
    for name in ("superseded_phase0_successor","superseded_successor",
                 "superseded_successor_verification","superseded_integration_freeze_sha256",
                 "superseded_semantic_snapshot_sha256"):
        require(request[name] == spec[name], "REQUEST_AUTHORITY_" + name.upper())
    for name in ("sha256","research_base_sha","transport"):
        require(request["research_checkpoint"][name] == spec["research_checkpoint"][name],
                "ORIGINAL_FREEZE_REQUEST_" + name.upper())
    meta = spec["target_metadata_expected"]
    scope = request["history_scope"]
    require(scope["start_season"] == meta["history_start_season"] == spec["history_start_season"]
            and scope["basis"] == meta["history_scope_basis"]
            and scope.get("intervals","") == meta["history_scope_intervals"]
            and meta["reference_top_level_scope"] == spec["new_scope"]
            and meta["history_coverage_status"] == "COMPLETE_INSTITUTIONAL"
            and meta["history_scope_status"] == "OWNER_CONFIRMED"
            and meta["publication_universe"] == "INCEPTION_THROUGH_PRESENT",
            "SCOPE_METADATA_BINDING")
    require((scope["basis"] == "ALWAYS_TOP_LEVEL_FROM_INCEPTION"
             and scope.get("intervals","") == "" and spec["new_scope"] == "INCEPTION+")
            or (scope["basis"] == "TOP_LEVEL_INTERVALS" and scope.get("intervals") == spec["new_scope"]),
            "SCOPE_EXPRESSION_BINDING")
    require(spec["protected_main_sha"] != live_main, "MERGED_WIDENING_RUNTIME_REQUIRED")
    require(spec["excluded_source_game_ids"] == [] and spec["drop_school_venue_keys"] == []
            and type(spec["expected_source_game_count_before"]) is int
            and spec["expected_source_game_count_before"] == spec["expected_source_game_count_after"]
            and spec["expected_source_game_count_before"] > 0,
            "NOT_ZERO_DELETION")
    return spec


def validate_widening_runtime_paths(paths):
    """Allow only an explicitly authorized, data-neutral tooling transition.

    The caller must verify ancestry, exact approved runtime SHA and the path
    population from Git itself, never use user-supplied path evidence.
    """
    require(bool(paths) and all(
        path.startswith(("tools/","tests/","docs/",".github/workflows/"))
        or path in {"AGENTS.md","site/index.html"} for path in paths),
        "RUNTIME_NON_TOOLING_DRIFT")


def load_widening_transaction_authority(request, spec_bytes, live_main, *, source_repo=None):
    """Reauthenticate the exact historical authority before prepare or replay."""
    import tempfile
    from pathlib import Path
    from postseal_scope_widening import derive_postseal_widening_candidate, read_rows
    from remote_implementation_io import (
        REQUIRED_PACKAGE_FILES, ROOT, git, git_show_bytes, materialize_research_checkpoint,
    )
    spec = validate_widening_request_binding(request, spec_bytes, live_main)
    repo = Path(source_repo) if source_repo is not None else ROOT
    school = request["school_key"]
    original_main = spec["protected_main_sha"]
    control = spec["control_checkpoint"]["commit_sha"]
    target = spec["target_sha"]
    require(git("merge-base","--is-ancestor",original_main,live_main,
                cwd=repo,check=False).returncode == 0, "RUNTIME_ANCESTRY")
    paths = git("diff","--name-only",original_main,live_main,cwd=repo).stdout.splitlines()
    validate_widening_runtime_paths(paths)
    tree = git("rev-parse",f"{target}^{{tree}}",cwd=repo).stdout.strip()
    require(tree == spec["target_tree_sha"], "EXACT_SEALED_TREE")
    def read(commit,path):
        return git_show_bytes(commit,path,cwd=repo)
    def program(commit):
        found = [r for r in read_rows(read(commit,"data/reference/programs.csv"))
                 if r["program_key"] == school]
        require(len(found) == 1, "PROGRAM_ROW")
        return found[0]
    def referenced(name):
        return read(control,spec[name]["path"])
    original_program = program(original_main)
    require(program(live_main) == original_program
            and original_program["public_page_enabled"].lower() == "no",
            "LIVE_PROGRAM_PUBLISHED_OR_DRIFT")
    with tempfile.TemporaryDirectory(prefix="postseal-original-") as tmp:
        path = Path(tmp)/"original.zip"
        materialize_research_checkpoint(request,path)
        original_zip = path.read_bytes()
    authority = dict(
        spec_bytes=spec_bytes, expected_spec_sha256=request["scope_supersession_spec"]["sha256"],
        original_zip=original_zip, sealed_members={
            name:read(target,f"schools/{school}/{name}") for name in REQUIRED_PACKAGE_FILES},
        phase0_bytes=referenced("superseded_phase0_successor"),
        phase0_verification_bytes=referenced("superseded_phase0_verification"),
        sealed_bytes=referenced("superseded_successor"),
        sealed_verification_bytes=referenced("superseded_successor_verification"),
        preview_bytes=referenced("prior_gate2_readiness_checkpoint"),
        preview_verification_bytes=referenced("prior_gate2_readiness_verification"),
        control_bytes=read(control,".remote-implementation/control-state.json"),
        protected_main_sha=original_main,target_sha=target,target_tree_sha=tree,
        main_program=original_program,target_program=program(target),
    )
    for path,expected in spec["sealed_predecessor_file_sha256"].items():
        require(digest(read(target,path)) == expected, "SEALED_FILE_HASH:" + path)
    derive_postseal_widening_candidate(**authority)
    return {"spec":spec, "spec_bytes":spec_bytes, "widening_authority":authority}
