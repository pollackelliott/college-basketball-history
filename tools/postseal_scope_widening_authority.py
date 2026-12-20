"""Fail-closed exact request/spec binding for post-seal widening.

This module does not publish refs and does not enable a new transaction path.
The candidate's request contract separates live authority from rehearsal
approval. A later explicitly authorized transaction must authenticate all
referenced Git objects and the original archive before constructing any tree.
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
