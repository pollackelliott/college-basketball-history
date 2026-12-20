"""Exact prior-decision carry-forward challenge in a disposable candidate.

This is only a technical recommendation/rehearsal. No real Gate 1 approval,
historical authority or scope transaction is issued. All genuine new decisions
remain subject to the owner's subsequent consolidated review.
"""
from __future__ import annotations

import collections
import json
import subprocess
from pathlib import Path

from postseal_scope_widening import digest, require, load_object, source_index
from remote_implementation_io import git_show_bytes
from onboarding_hardening import (
    fill_review_from_map, rehearse_decision_map,
    TECHNICAL_PREVIEW_APPROVED_BY, TECHNICAL_PREVIEW_APPROVED_AT,
)
from onboarding_plan import approve_plan

ROOT = Path(__file__).resolve().parents[1]


def read(commit,path):
    return git_show_bytes(commit,path,cwd=ROOT)


def write_report(name, value):
    (ROOT/name).write_text(json.dumps(value,sort_keys=True,indent=2)+"\n",encoding="utf-8")


def decision_index(plan):
    rows = plan["decisions"]
    result = {r["decision_id"]:r for r in rows}
    require(len(result)==len(rows),"CARRY_FORWARD_DUPLICATE_DECISION")
    return result


def prior_map(spec, prior):
    control = prior["control_commit"]
    sealed_raw = read(control,spec["superseded_successor"]["path"])
    require(digest(sealed_raw)==spec["superseded_successor"]["sha256"],"CARRY_FORWARD_SEALED_HASH")
    expected = load_object(sealed_raw)["recommendation_map_sha256"]
    paths = subprocess.check_output(
        ["git","-C",str(ROOT),"ls-tree","-r","--name-only",control,
         "--",".remote-implementation/payloads/"]).decode().splitlines()
    paths = [p for p in paths if p.startswith(".remote-implementation/payloads/"+spec["school_key"]+"-")
             and p.endswith("/recommendation-map.json")]
    found = [(p,raw) for p in paths if digest(raw:=read(control,p))==expected]
    require(bool(found),"CARRY_FORWARD_ORIGINAL_MAP_NOT_FOUND")
    require(all(raw==found[0][1] for _,raw in found),"CARRY_FORWARD_MAP_AMBIGUITY")
    return load_object(found[0][1]),expected,found[0][0]


def classify(spec, old, new, delta, worktree):
    school = spec["school_key"]
    before, after = decision_index(old),decision_index(new)
    target = spec["target_sha"]
    old_team = load_object(read(target,f"site/data/teams/{school}.json"))
    games = {g["canonical_game_id"]:g for g in old_team["games"]}
    source = source_index((worktree/"schools"/school/"source-games.csv").read_bytes(),school)
    # Only already-selected conditionals can have become ordinary discrepancy
    # rows in a sealed plan. Re-activate using the exact prior identity choice.
    identity = {r["source_game_id"]:r["decision"] for r in before.values()
                if r["category"]=="identity"}
    for item in delta["modified_fact_rows"]:
        a,b=item["old"],item["new"]
        require(item["changed_fields"]==["category"]
                and a["category"]=="discrepancy" and b["category"]=="conditional_discrepancy"
                and a.get("conditional_identity_satisfied") is True
                and a.get("applies_if_identity_decision")==b.get("applies_if_identity_decision")
                ==identity.get(b["source_game_id"]),
                "CARRY_FORWARD_CHANGED_HISTORICAL_FACT:"+item["decision_id"])
    for key in before.keys() & after.keys():
        a,b=before[key],after[key]
        for field in ("canonical_game_id","applies_if_identity_decision","relevant_evidence",
                      "matchup","source_identity_expected","allowed_actions"):
            if field=="relevant_evidence" and a["category"]==b["category"]=="publication":
                # The sole nonhistorical aggregate exception is exactly derived
                # from the authenticated old/new scope and retired population.
                def expected_evidence(plan, definite):
                    s=plan["summary"]
                    return (f'{s["in_scope_source_rows"]:,} publication-eligible source rows; '
                            f'{s["top_level_source_rows"]:,} top-level source rows; '
                            f'{s["identity_review_required"]:,} identity reviews; '
                            f'{definite:,} definite and {s["conditional_discrepancies"]:,} conditional discrepancies.')
                old_definite=sum(r["category"]=="discrepancy" and not r.get("conditional_identity_satisfied")
                                 for r in before.values())
                new_definite=sum(r["category"]=="discrepancy" for r in after.values())
                require(old["summary"]["top_level_source_rows"]==spec["old_top_level_source_count"]
                        and new["summary"]["top_level_source_rows"]==spec["new_top_level_source_count"]
                        and old["summary"]["in_scope_source_rows"]==new["summary"]["in_scope_source_rows"]
                        ==spec["expected_source_game_count_after"]
                        and old_definite-new_definite==len(delta["retired_rows"])
                        and old["summary"]["conditional_discrepancies"]==new["summary"]["conditional_discrepancies"]
                        and old["summary"]["identity_review_required"]==new["summary"]["identity_review_required"]
                        and a[field]==expected_evidence(old,old_definite)
                        and b[field]==expected_evidence(new,new_definite),
                        "CARRY_FORWARD_PUBLICATION_AGGREGATES")
            else:
                require(a.get(field)==b.get(field),"CARRY_FORWARD_EVIDENCE_DRIFT:"+key+":"+field)
    retired=[]
    for item in delta["retired_rows"]:
        row=item["old"]
        require(row["category"]=="discrepancy" and row["decision"]=="NORMALIZE_SOURCE_TO_CANONICAL",
                "CARRY_FORWARD_UNEXPLAINED_RETIREMENT:"+row["decision_id"])
        g=games[row["canonical_game_id"]]
        s=source[row["source_game_id"]]
        field=row["field_name"]
        if field=="game_date":
            ok=s["game_date"]==g["game_date"]==row["canonical_value"]
        elif field=="score":
            ok=(int(s["team_score"]),int(s["opponent_score"]))==(g["team_score"],g["opponent_score"])
        elif field=="site_type":
            expected={"HOME":"SOURCE_PROGRAM_HOME","AWAY":"OPPONENT_HOME","NEUTRAL":"NEUTRAL"}[g["site"]]
            ok=s["curated_site_type"]==expected and all(s.get(k)==v for k,v in row.get("source_patch",{}).items())
        else:
            ok=False
        require(ok,"CARRY_FORWARD_RETIRED_CORRECTION_NOT_PRESENT:"+row["decision_id"])
        retired.append({"decision_id":row["decision_id"],"canonical_game_id":row["canonical_game_id"],
                        "field_name":field,"status":"ALREADY_APPLIED_IN_SEALED_SOURCE"})
    added=[]
    for item in delta["introduced_rows"]:
        row=item["new"]
        require(row["category"]=="canonical_site_patch"
                and row["source_game_id"]=="" and row["source_value"]=="[no target source row]"
                and "LEAVE_UNRESOLVED" in row["allowed_actions"],
                "CARRY_FORWARD_NEW_UNCLASSIFIED_DECISION:"+row["decision_id"])
        cid=row["canonical_game_id"]
        g=games[cid]
        candidates=row.get("conditional_identity_source_game_ids",[])
        matched=[sid for sid in candidates if identity.get(sid)=="MATCH_CANONICAL:"+cid]
        require(len(matched)<=1,"CARRY_FORWARD_IDENTITY_AMBIGUOUS")
        require(g["venue_key"] is None and g["venue_id"] is None,
                "CARRY_FORWARD_NEW_REVIEW_SEALED_VENUE_PRESENT")
        if matched:
            disposition="CONDITIONAL_NOT_APPLICABLE"
            basis=("Exact prior sealed identity matches this game to "+matched[0]+
                   "; permanent conditional processing must retire this reciprocal-only review. No site patch.")
        else:
            require(not candidates and g["site"]=="HOME" and g["site_city"] and g["site_state"]
                    and "no uniquely covering HOME venue relationship" in row["relevant_evidence"],
                    "CARRY_FORWARD_NEW_ACTIVE_REVIEW_REQUIRES_ADJUDICATION:"+row["decision_id"])
            disposition="PROPOSE_LEAVE_UNRESOLVED"
            basis=("Exact previously sealed canonical game "+cid+" retains HOME in "+
                   g["site_city"]+", "+g["site_state"]+
                   " with no established building. The fresh census establishes no uniquely covering HOME venue relationship. Preserve the reciprocal assertion and genuine unresolved building; do not infer a venue or fabricate a target assertion. Fresh owner review required.")
        added.append({"decision_id":row["decision_id"],"canonical_game_id":cid,
                      "season":g["season_label"],"date":g["game_date"],"opponent":g["opponent_key"],
                      "prior_site":g["site"],"prior_city":g["site_city"],"prior_state":g["site_state"],
                      "matched_source_ids":matched,"disposition":disposition,"basis":basis})
    return retired,added


def rehearse_carry_forward(worktree, root, spec, prior, old, new, delta, plan_path):
    before,after=decision_index(old),decision_index(new)
    retired,added=classify(spec,old,new,delta,worktree)
    mapping,map_hash,map_path=prior_map(spec,prior)
    retired_ids={r["decision_id"] for r in retired}
    for key in ("decisions","basis_by_decision","source_patch_by_decision",
                "canonical_patch_by_decision","venue_relationship_patch_by_decision","notes_by_decision"):
        if key in mapping:
            mapping[key]={k:v for k,v in mapping[key].items() if k not in retired_ids}
    publication_ids=[key for key,r in after.items() if r["category"]=="publication"]
    require(len(publication_ids)==1,"CARRY_FORWARD_PUBLICATION_POPULATION")
    publication_id=publication_ids[0]
    publication_basis=(
        "Technical rehearsal only: exact owner-authorized widened scope; "
        f'{spec["expected_source_game_count_after"]:,} publication-eligible source rows; '
        f'{spec["new_top_level_source_count"]:,} top-level source rows. '
        "Preserve prior historical decisions and require fresh owner approvals, "
        "all release gates and independent Production proof. No live publication authority.")
    mapping["basis_by_decision"][publication_id]=publication_basis
    for r in added:
        mapping["decisions"][r["decision_id"]]="LEAVE_UNRESOLVED"
        mapping["basis_by_decision"][r["decision_id"]]=r["basis"]
    proposal_path=root/"widening-proposal-map.json"
    proposal_path.write_text(json.dumps(mapping,sort_keys=True,indent=2)+"\n",encoding="utf-8")
    write_report("scope-widening-proposal-map.json",mapping)
    report={"status":"CARRY_FORWARD_CLASSIFIED_NOT_APPROVED",
            "prior_map_sha256":map_hash,"prior_map_path":map_path,
            "candidate_map_sha256":digest(proposal_path.read_bytes()),
            "prior_decision_count":len(before),"fresh_decision_count":len(after),
            "carried_decisions":len(before.keys() & after.keys()),
            "retired_corrections":retired,"introduced_site_reviews":added,
            "new_review_dispositions":dict(collections.Counter(r["disposition"] for r in added)),
            "owner_gate1_authorized":False,"mutation_authorized":False}
    name="scope-widening-stage2-carry-forward.json"
    write_report(name,report)
    print(json.dumps({k:v for k,v in report.items() if k not in {"retired_corrections","introduced_site_reviews"}},sort_keys=True))
    review_path=plan_path.with_name("review.csv")
    preview_review=root/"carry-forward-preview-review.csv"
    preview_review.write_bytes(review_path.read_bytes())
    fill_review_from_map(preview_review,proposal_path)
    approved,preview_hash=approve_plan(worktree,plan_path,preview_review,
        TECHNICAL_PREVIEW_APPROVED_BY,approved_at=TECHNICAL_PREVIEW_APPROVED_AT)
    proposed=decision_index(approved)
    for key in before.keys() & after.keys():
        a,b=before[key],proposed[key]
        require(a["decision"]==b["decision"],"CARRY_FORWARD_ACTION_DRIFT:"+key)
        for field in ("source_patch","canonical_patch","venue_relationship_patch"):
            require((a.get(field) or {})==(b.get(field) or {}),"CARRY_FORWARD_PATCH_DRIFT:"+key+":"+field)
        if key==publication_id:
            require(b["resolution_basis"]==publication_basis,
                    "CARRY_FORWARD_PUBLICATION_BASIS")
        elif a["decision"]!="NOT_APPLICABLE":
            require(a["resolution_basis"]==b["resolution_basis"],
                    "CARRY_FORWARD_BASIS_DRIFT:"+key)
    for r in added:
        row=proposed[r["decision_id"]]
        expected="NOT_APPLICABLE" if r["matched_source_ids"] else "LEAVE_UNRESOLVED"
        require(row["decision"]==expected and not row.get("canonical_patch")
                and not row.get("source_patch"),"CARRY_FORWARD_NEW_REVIEW_DRIFT:"+r["decision_id"])
    report.update(status="TECHNICAL_CARRY_FORWARD_DECISION_EQUIVALENCE_PASS",
                  approved_plan_hash_preview=preview_hash)
    write_report(name,report)
    print(json.dumps({"status":report["status"],"approved_plan_hash_preview":preview_hash,
                      "carried_decisions":report["carried_decisions"]},sort_keys=True))
    rehearsal=rehearse_decision_map(worktree,spec["school_key"],plan_path=plan_path,
                                    review_path=review_path,map_path=proposal_path)
    require(rehearsal["approved_plan_hash_preview"]==preview_hash,"CARRY_FORWARD_PREVIEW_HASH_DRIFT")
    report.update(status="TECHNICAL_CARRY_FORWARD_PROPOSAL_REHEARSAL_PASS",
                  changed_path_count=len(rehearsal["changed_paths"]),
                  rehearsal_action_counts=rehearsal["action_counts"])
    write_report(name,report)
    print(json.dumps({"status":report["status"],"changed_path_count":report["changed_path_count"],
                      "carried_decisions":report["carried_decisions"],
                      "new_review_dispositions":report["new_review_dispositions"]},sort_keys=True))
