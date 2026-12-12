#!/usr/bin/env python3
"""Expansion Phase 0 disposable current-main representation rehearsal.

Use the exact frozen six-file candidate and existing permanent venue/alias
rebasing functions. Output stays outside the repository; this code NEVER
acquires a global lock, prepares a commit, writes a Git ref or executes Phase 0.
Those operations remain exclusively in the guarded remote Implementation lane.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

from all_history_expansion_integration import (
    MANIFEST_NAME, PACKAGE_FILES, STAGE1_REPORT, IntegrationAuthorityError,
    SCOPE_REFERENCE_PATH, canonical_bytes, csv_rows, git_bytes, git_revision,
    require, sha256, verify_manifest_bytes,
)
from stage_research_portfolio import (
    WorkflowError, load_existing_school_venues, rebase_venues,
    rebase_program_aliases, venue_reconciliation_inventory,
)
from stage1_venue_reconciliation import load_venue_reconciliation
from expansion_implementation_stage1 import render_csv
from expansion_venue_phase0_contract import CONTRACT as VENUE_RELATIONSHIP_CONTRACT, partition_relationships, registration_anchor_rows
from expansion_venue_phase0_rebase import rebase_relationships
from all_history_expansion_venue_guard import census as venue_identity_census, require_clean as require_venue_identity_clean


def preview_phase0(repo: Path, frozen: Path, output: Path) -> dict:
    repo, frozen, output = repo.resolve(), frozen.resolve(), output.resolve()
    require(repo != output and repo not in output.parents,
            "PHASE0_PREVIEW_OUTPUT_INSIDE_REPOSITORY")
    require(not output.exists(), "PHASE0_PREVIEW_REFUSES_OVERWRITE")
    manifest = verify_manifest_bytes((frozen / MANIFEST_NAME).read_bytes(),frozen)
    main = manifest["protected_main_sha"]
    school = manifest["school_key"]
    require(git_revision(repo,"refs/remotes/origin/main") == main,
            "PHASE0_PREVIEW_CURRENT_MAIN_CHANGED")
    require(git_revision(repo,main+"^{commit}") == main,
            "PHASE0_PREVIEW_MAIN_OBJECT_MISSING")
    school_bytes={name:git_bytes(repo,main,f"schools/{school}/{name}") for name in PACKAGE_FILES}
    predecessor_hashes=manifest.get(
        "accepted_predecessor_package_member_sha256",
        manifest["baseline_package_member_sha256"],
    )
    require({name:sha256(raw) for name,raw in school_bytes.items()} == predecessor_hashes,
            "PHASE0_PREVIEW_INHERITED_SCHOOL_DRIFT")
    globals_paths={
        "programs":"data/reference/programs.csv",
        "scope":SCOPE_REFERENCE_PATH,
        "venues":"data/reference/venues.csv",
        "venue-names":"data/reference/venue-names.csv",
        "program-names":"data/reference/program-names.csv",
    }
    original={key:git_bytes(repo,main,path) for key,path in globals_paths.items()}
    program_fields,program_rows=csv_rows(original["programs"],"programs.csv")
    scope_fields,scope_rows=csv_rows(original["scope"],"program-top-level-scope.csv")
    global_venue_fields,global_venues=csv_rows(original["venues"],"venues.csv")
    global_name_fields,global_names=csv_rows(original["venue-names"],"venue-names.csv")
    _, aliases=csv_rows(original["program-names"],"program-names.csv")
    source_fields,sources=csv_rows((frozen/"source-games.csv").read_bytes(),"candidate source games")
    opponent_fields,opponents=csv_rows((frozen/"opponents.csv").read_bytes(),"candidate opponents")
    venue_fields,venues=csv_rows((frozen/"venues.csv").read_bytes(),"candidate venues")
    require(len(sources)==manifest["source_preservation"]["combined_count"],
            "PHASE0_PREVIEW_SOURCE_COUNT_CHANGED")
    require(manifest["frozen_program_projection"] is not None,
            "PHASE0_PREVIEW_MISSING_METADATA_PROJECTION")
    before=[p for p in program_rows if p["program_key"]==school]
    require(len(before)==1, "PHASE0_PREVIEW_PROGRAM_MISSING")
    # The exact canonical-row hash is stored from original Research; verify
    # the original registry identity before any projection.
    from all_history_expansion_freeze import canonical_row_sha256
    require(canonical_row_sha256(before[0]) == manifest["baseline_program_row_sha256"],
            "PHASE0_PREVIEW_BASELINE_PROGRAM_DRIFT")
    projected=manifest["frozen_program_projection"]
    require(set(projected)==set(program_fields),
            "PHASE0_PREVIEW_PROGRAM_SCHEMA_CHANGED")
    scope_mutation=bool(manifest.get("scope_mutation_authorized"))
    scope_program_fields=set()
    if scope_mutation:
        authority=manifest.get("scope_authority")
        require(isinstance(authority,dict),
                "PHASE0_PREVIEW_SCOPE_AUTHORITY_MISSING")
        fields=authority.get("target_program_scope_fields")
        require(isinstance(fields,dict),
                "PHASE0_PREVIEW_SCOPE_PROGRAM_FIELDS_MISSING")
        scope_program_fields=set(fields)
    protected_fields=set(program_fields)-{
        "program_inception_season","history_coverage_status"}-scope_program_fields
    require(all(projected[k]==before[0][k] for k in protected_fields),
            "PHASE0_PREVIEW_PROTECTED_METADATA_CHANGED")
    require(projected["history_coverage_status"]=="COMPLETE_INSTITUTIONAL",
            "PHASE0_PREVIEW_COVERAGE_NOT_COMPLETE")
    from all_history_expansion_integration import metadata_projection
    if manifest.get("uncertain_inception_coverage") is not None:
        report = json.loads((frozen / STAGE1_REPORT).read_bytes())
        expected, _, _ = metadata_projection({"program": before[0], "scope_row": manifest["frozen_scope_projection"]}, report, repo_root=repo)
        require(projected == expected, "PHASE0_PREVIEW_UNCERTAIN_INCEPTION_PROJECTION_DRIFT")
    else:
        require(bool(projected["program_inception_season"]), "PHASE0_PREVIEW_EXACT_INCEPTION_MISSING")
    require(canonical_row_sha256(projected)==
            manifest["frozen_program_projection_sha256"],
            "PHASE0_PREVIEW_PROGRAM_PROJECTION_HASH_CHANGED")
    post_programs=[dict(projected) if r["program_key"]==school else dict(r)
                   for r in program_rows]

    projected_scope=manifest.get("frozen_scope_projection")
    require(isinstance(projected_scope,dict) and set(projected_scope)==set(scope_fields),
            "PHASE0_PREVIEW_SCOPE_PROJECTION_INVALID")
    scope_school=projected_scope.get("school","")
    current_scope=[r for r in scope_rows if r.get("school")==scope_school]
    require(len(current_scope)==1,
            "PHASE0_PREVIEW_SCOPE_ROW_MISSING")
    require(canonical_row_sha256(current_scope[0])==
            manifest["top_level_scope_row_sha256"],
            "PHASE0_PREVIEW_BASELINE_SCOPE_DRIFT")
    require(canonical_row_sha256(projected_scope)==
            manifest["frozen_scope_projection_sha256"],
            "PHASE0_PREVIEW_SCOPE_PROJECTION_HASH_CHANGED")
    if not scope_mutation:
        require(projected_scope==current_scope[0],
                "PHASE0_PREVIEW_UNAUTHORIZED_SCOPE_CHANGE")
    post_scope=[dict(projected_scope) if r.get("school")==scope_school else dict(r)
                for r in scope_rows]

    # Expansion differs from new-school onboarding: do not mechanically rebase
    # the inherited accepted school venue/opponent populations. Only newly
    # introduced supplement supports are rebase candidates. EXTEND_INHERITED
    # has already been checked against the exact inherited-row hash and field
    # allowlist by the permanent Research Freeze verifier and Stage 1.
    _, old_source=csv_rows(school_bytes["source-games.csv"],"inherited source games")
    old_opponent_fields,old_opponents=csv_rows(school_bytes["opponents.csv"],
                                              "inherited school opponents")
    old_venue_fields,old_venues=csv_rows(school_bytes["venues.csv"],
                                        "inherited school venues")
    require(old_opponent_fields==opponent_fields and old_venue_fields==venue_fields,
            "PHASE0_PREVIEW_INHERITED_SUPPORT_SCHEMA_CHANGED")
    require(len(sources)==len(old_source)+manifest["source_preservation"]["supplemental_count"],
            "PHASE0_PREVIEW_INHERITED_SOURCE_POPULATION_CHANGED")
    require(sources[:len(old_source)]==old_source,
            "PHASE0_PREVIEW_INHERITED_SOURCE_EVIDENCE_CHANGED")
    require(len(opponents)>=len(old_opponents) and
            len(venues)>=len(old_venues),
            "PHASE0_PREVIEW_INHERITED_SUPPORT_ROWS_REMOVED")
    require(all(a["venue_key"]==b["venue_key"] for a,b in
                zip(venues[:len(old_venues)],old_venues)),
            "PHASE0_PREVIEW_INHERITED_VENUE_ORDER_OR_IDENTITY_CHANGED")
    require(all((a["source_opponent_label"],a["canonical_opponent_key"])==
                (b["source_opponent_label"],b["canonical_opponent_key"])
                for a,b in zip(opponents[:len(old_opponents)],old_opponents)),
            "PHASE0_PREVIEW_INHERITED_OPPONENT_ORDER_OR_IDENTITY_CHANGED")
    relationship_partition = None
    if manifest.get("venue_relationship_contract") == VENUE_RELATIONSHIP_CONTRACT:
        census = json.loads((frozen/STAGE1_REPORT).read_bytes())["census"]
        require(census.get("venue_relationship_contract") == VENUE_RELATIONSHIP_CONTRACT,
                "PHASE0_PREVIEW_VENUE_RELATIONSHIP_CONTRACT_DRIFT")
        relationship_partition = partition_relationships(
            old_venues, venues, census["venue_support_provenance"],
            manifest["venue_support_actions"],
        )
        require(relationship_partition == manifest.get("venue_relationship_partition")
                == census.get("venue_relationship_partition"),
                "PHASE0_PREVIEW_VENUE_RELATIONSHIP_PARTITION_DRIFT")
        new_venues = registration_anchor_rows(venues, relationship_partition)
    else:
        new_venues=venues[len(old_venues):]
    new_opponents=opponents[len(old_opponents):]
    existing_other_venues=load_existing_school_venues(
        repo,exclude_school_key=school
    )
    venue_reconciliation: dict[str,dict[str,object]] = {}
    venue_reconciliation_meta=manifest.get("venue_reconciliation")
    venue_reconciliation_census=manifest.get("venue_reconciliation_census")
    if venue_reconciliation_meta is not None:
        sidecar=frozen/"venue-reconciliation.json"
        venue_reconciliation, revalidated_meta = load_venue_reconciliation(
            sidecar,
            school_key=school,
            package_path=None,
            expected_package_sha256=manifest["research_freeze_zip_sha256"],
            frozen_venues_bytes=(frozen/"venues.csv").read_bytes(),
            source_games_bytes=(frozen/"source-games.csv").read_bytes(),
            local_venues=venues,
            global_venues=global_venues,
            global_name_rows=global_names,
        )
        revalidated_meta=dict(revalidated_meta)
        revalidated_meta["spec_path"]="venue-reconciliation.json"
        require(revalidated_meta==venue_reconciliation_meta,
                "PHASE0_PREVIEW_VENUE_RECONCILIATION_AUTHORITY_DRIFT")
        revalidated_census=venue_reconciliation_inventory(
            new_venues,global_venues,global_names,
            school_key=school,
            existing_school_venues=existing_other_venues,
            venue_reconciliation=venue_reconciliation,
        )
        require(revalidated_census==venue_reconciliation_census,
                "PHASE0_PREVIEW_VENUE_RECONCILIATION_CENSUS_DRIFT")
    else:
        require(manifest.get("venue_reconciliation_sha256", "") == "",
                "PHASE0_PREVIEW_UNEXPECTED_VENUE_RECONCILIATION_SHA")
        revalidated_census=venue_reconciliation_inventory(
            new_venues,global_venues,global_names,
            school_key=school,
            existing_school_venues=existing_other_venues,
            venue_reconciliation=venue_reconciliation,
        )
        require(revalidated_census==venue_reconciliation_census,
                "PHASE0_PREVIEW_VENUE_RECONCILIATION_CENSUS_DRIFT")
    # Preserve the whole conflict census for review. Explicit reuse may clear
    # only the exact already-authenticated mapping; unresolved alias/locality
    # collisions remain blockers.
    venue_identity = venue_identity_census(
        new_venues,global_venues,global_names,venue_reconciliation
    )
    if venue_identity["blocker_count"]:
        output.mkdir(parents=True)
        (output/"phase0-venue-identity-blockers.json").write_bytes(
            canonical_bytes(venue_identity))
    require_venue_identity_clean(venue_identity)
    require(len(new_venues)==manifest["venue_support_actions"]["NEW_SUPPLEMENTAL"],
            "PHASE0_PREVIEW_NEW_VENUE_SUPPORT_POPULATION_CHANGED")
    require(len(new_opponents)==manifest["opponent_support_actions"]["NEW_SUPPLEMENTAL"],
            "PHASE0_PREVIEW_NEW_OPPONENT_SUPPORT_POPULATION_CHANGED")
    inherited_keys={v["venue_key"] for v in old_venues}
    # Accepted legacy school venues can have multiple relationship intervals
    # under one physical venue_key. Preserve every inherited row; reject only
    # a *new* support reusing an inherited venue identity.
    require(all(v["venue_key"] not in inherited_keys for v in new_venues),
            "PHASE0_PREVIEW_NEW_VENUE_COLLIDES_WITH_INHERITED")
    inherited_opponent_keys={
        (r["source_opponent_label"],r["canonical_opponent_key"])
        for r in old_opponents
    }
    require(all((r["source_opponent_label"],r["canonical_opponent_key"])
                not in inherited_opponent_keys for r in new_opponents),
            "PHASE0_PREVIEW_NEW_OPPONENT_COLLIDES_WITH_INHERITED")
    # Strict representation-only alias compatibility for new sources. Any
    # proposed rewrite of accepted source semantics or frozen opponent support
    # remains a blocker for the ordinary guarded reconciliation boundary.
    supplemental_sources=sources[len(old_source):]
    aliases_rebased, rebased_sources, alias_actions = rebase_program_aliases(
        program_rows, aliases, new_opponents, supplemental_sources)
    require(rebased_sources==supplemental_sources,
            "PHASE0_PREVIEW_SOURCE_SEMANTIC_REBASE_REQUIRES_GUARDED_REVIEW")
    require(aliases_rebased==new_opponents,
            "PHASE0_PREVIEW_OPPONENT_IDENTITY_REBASE_REQUIRES_GUARDED_REVIEW")
    # Permanent rebase_venues mutates global_rows/name_rows in place. Snapshot
    # the authoritative *pre-rebase* rows so the full new-registration census
    # cannot accidentally compare the mutated list against itself.
    original_global_venues=[dict(x) for x in global_venues]
    original_global_names=[dict(x) for x in global_names]
    if relationship_partition is not None:
        rebased_local, rebased_global, rebased_names, venue_mappings = rebase_relationships(
            school, venues, relationship_partition, new_venues, global_venues, global_names,
            existing_school_venues=existing_other_venues,
            venue_reconciliation=venue_reconciliation, source_games=sources,
        )
    else:
        rebased_new,rebased_global,rebased_names,venue_mappings = rebase_venues(
            school,new_venues,global_venues,global_names,
            existing_school_venues=existing_other_venues,
            venue_reconciliation=venue_reconciliation,
            source_games=supplemental_sources,
        )
        require(len(rebased_new)==len(new_venues),
                "PHASE0_PREVIEW_SUPPLEMENTAL_VENUE_POPULATION_CHANGED")
        rebased_local=venues[:len(old_venues)]+rebased_new
    require(len(rebased_local)==len(venues),
            "PHASE0_PREVIEW_SCHOOL_VENUE_POPULATION_CHANGED")
    before_by_id={v["venue_id"]:v for v in original_global_venues}
    after_by_id={v["venue_id"]:v for v in rebased_global}
    require(len(before_by_id)==len(original_global_venues),
            "PHASE0_PREVIEW_DUPLICATE_CURRENT_GLOBAL_VENUE_ID")
    require(len(after_by_id)==len(rebased_global),
            "PHASE0_PREVIEW_DUPLICATE_PROJECTED_GLOBAL_VENUE_ID")
    require(all(after_by_id.get(k)==v for k,v in before_by_id.items()),
            "PHASE0_PREVIEW_REWRITES_EXISTING_GLOBAL_VENUE")
    require(rebased_names[:len(original_global_names)]==original_global_names,
            "PHASE0_PREVIEW_REWRITES_EXISTING_GLOBAL_VENUE_NAMES")
    registered=[v for k,v in after_by_id.items() if k not in before_by_id]
    global_report=json.loads((frozen/STAGE1_REPORT).read_bytes())
    if venue_reconciliation_census is not None:
        new_expected=venue_reconciliation_census["classification_counts"].get(
            "NEW_GLOBAL_IDENTITY",0
        )
    else:
        new_expected=global_report["global_venue_reconciliation"]["counts"][
            "NEW_GLOBAL_VENUE_REGISTRATION_REQUIRED"]
    require(len(registered)==new_expected,
            "PHASE0_PREVIEW_GLOBAL_REGISTRATION_COUNT_CHANGED")
    candidate={name:(frozen/name).read_bytes() for name in PACKAGE_FILES}
    candidate["venues.csv"]=render_csv(venue_fields,rebased_local)
    from home_chronology_publication_authority import build_identity_proof, verify_staged_identity_proof
    try:
        chronology_identity_proof = build_identity_proof(
            school_key=school, research_base_sha=manifest["research_base_sha"],
            source_notes_bytes=candidate["source-notes.md"], frozen_venues_bytes=(frozen/"venues.csv").read_bytes(),
            staged_venues_bytes=candidate["venues.csv"], registry_rows=rebased_global,
            venue_mappings=venue_mappings,
        )
        if chronology_identity_proof is not None:
            verify_staged_identity_proof(
                chronology_identity_proof, school_key=school, research_base_sha=manifest["research_base_sha"],
                source_notes_bytes=candidate["source-notes.md"], staged_venues_bytes=candidate["venues.csv"],
                registry_rows=rebased_global,
            )
    except (ValueError, KeyError, TypeError) as exc:
        raise IntegrationAuthorityError(f"PHASE0_PREVIEW_CHRONOLOGY_IDENTITY_PROOF_FAILED:{exc}") from exc
    # These are staged bytes only. Reference CSV serialization is deterministic.
    global_changes={
        "data/reference/programs.csv":render_csv(program_fields,post_programs),
        "data/reference/venues.csv":render_csv(global_venue_fields,rebased_global),
        "data/reference/venue-names.csv":render_csv(global_name_fields,rebased_names),
    }
    if scope_mutation:
        global_changes[SCOPE_REFERENCE_PATH]=render_csv(scope_fields,post_scope)
    checked_programs=csv_rows(global_changes["data/reference/programs.csv"],"proposed programs")[1]
    require([r for r in checked_programs if r["program_key"]!=school] ==
            [r for r in program_rows if r["program_key"]!=school],
            "PHASE0_PREVIEW_UNRELATED_PROGRAM_REGISTRY_CHANGE")
    frozen_ids=[r["source_game_id"] for r in sources]
    _,reparsed=csv_rows(candidate["source-games.csv"],"rebased source games")
    require([r["source_game_id"] for r in reparsed]==frozen_ids
            and reparsed==sources,
            "PHASE0_PREVIEW_SOURCE_EVIDENCE_CHANGED")
    require(git_revision(repo,"refs/remotes/origin/main")==main,
            "PHASE0_PREVIEW_CURRENT_MAIN_MOVED_DURING_REBASE")
    proposal={
        "schema_version":1,
        "kind":"ALL_HISTORY_EXPANSION_PHASE0_DISPOSABLE_PREVIEW",
        "status":"DISPOSABLE_ONLY_NOT_PUBLISHED",
        "school_key":school,
        "protected_main_sha":main,
        "research_base_sha":manifest["research_base_sha"],
        "integration_freeze_sha256":sha256((frozen/MANIFEST_NAME).read_bytes()),
        "source_game_count":len(sources),
        "inherited_source_game_count":manifest["source_preservation"]["inherited_count"],
        "supplemental_source_game_count":manifest["source_preservation"]["supplemental_count"],
        "global_venue_registration_count":len(registered),
        "venue_identity_census":venue_identity,
        "venue_reconciliation_sha256":manifest.get("venue_reconciliation_sha256",""),
        "venue_reconciliation_census":venue_reconciliation_census,
        "new_global_venue_ids_and_keys":[{"venue_id":x["venue_id"],
                    "venue_key":x["venue_key"]} for x in registered],
        "rebased_venue_mapping_count":len(venue_mappings),
        **({"principal_chronology_identity_proof": chronology_identity_proof}
           if chronology_identity_proof is not None else {}),
        "inherited_venue_rows_preserved_without_rebase":len(old_venues),
        "supplemental_venue_rows_rebased":len(new_venues),
        **({"venue_relationship_contract": VENUE_RELATIONSHIP_CONTRACT,
            "venue_relationship_partition": relationship_partition,
            "supplemental_relationship_count": relationship_partition["appended_relationship_count"]}
           if relationship_partition is not None else {}),
        "alias_reconciliation_count":len(alias_actions),
        "six_file_preview_sha256":{n:sha256(data) for n,data in sorted(candidate.items())},
        "global_reference_preview_sha256":{n:sha256(data) for n,data in sorted(global_changes.items())},
        "permitted_new_coverage_status":"COMPLETE_INSTITUTIONAL",
        "scope_mutation_authorized":scope_mutation,
        "frozen_scope_projection_sha256":
            manifest["frozen_scope_projection_sha256"],
        "protected_top_level_and_accomplishments":(
            "FROZEN_TARGET_SCOPE_ONLY;ACCOMPLISHMENTS_UNCHANGED"
            if scope_mutation else "UNCHANGED"
        ),
        "required_guards":manifest["required_phase0_guards"],
        "lock_acquired":False,
        "writeahead_persisted":False,
        "branch_published":False,
        "owner_gate_1_approved":False,
        "authorized_live_mutation":False,
        "residual_blocker":"REMOTE_EXPANSION_PHASE0_TRANSACTION_PATH_NOT_WIRED",
    }
    output.mkdir(parents=True)
    for name,data in candidate.items():
        (output/name).write_bytes(data)
    references=output/"references"
    references.mkdir()
    for name,data in global_changes.items():
        (references/Path(name).name).write_bytes(data)
    (output/"phase0-preview.json").write_bytes(canonical_bytes(proposal))
    return proposal


def main() -> int:
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--repo",type=Path,required=True)
    p.add_argument("--integration-freeze",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    args=p.parse_args()
    try:
        result=preview_phase0(args.repo,args.integration_freeze,args.output)
        print(json.dumps({k:result[k] for k in (
            "status","global_venue_registration_count","source_game_count",
            "rebased_venue_mapping_count","residual_blocker")},sort_keys=True))
        return 0
    except (IntegrationAuthorityError,WorkflowError,ValueError,OSError,KeyError) as exc:
        print("STOP: "+str(exc),file=sys.stderr)
        return 1


if __name__=="__main__":
    raise SystemExit(main())
