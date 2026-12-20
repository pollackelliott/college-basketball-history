"""Read-only permanent Stage 2 census and exact prior decision population comparison.

Not an approval, a recommendation map, or a complete decision-equivalence proof.
Record every difference, including retired decisions caused by sealed source
corrections, without inferring a new historical disposition.
"""
from __future__ import annotations

import collections
import json
import subprocess
from pathlib import Path

from postseal_scope_widening import digest, require, load_object
from remote_implementation_io import git_show_bytes
from remote_implementation_stage2_census import run_stage2_census_tool

ROOT = Path(__file__).resolve().parents[1]

# Exclude decision/resolution and materialized patch fields from this comparison.
# The sealed plan has already been filled; the new plan has not.
FACT_FIELDS = ("category","source_game_id","season_label","source_game_date",
               "canonical_game_date","field_name","source_value","canonical_value",
               "allowed_actions","recommended_action","source_identity_expected")


def index(plan):
    rows = plan["decisions"]
    result = {r["decision_id"]:r for r in rows}
    require(len(rows) == len(result) and all(result),"DUPLICATE_DECISION")
    return result


def compare(old, new):
    before, after = index(old), index(new)
    stable, modified, retired, introduced = [], [], [], []
    for key, row in before.items():
        if key not in after:
            retired.append({"decision_id":key,"old":row})
            continue
        nxt = after[key]
        diff = [k for k in FACT_FIELDS if row.get(k) != nxt.get(k)]
        if diff:
            modified.append({"decision_id":key,"changed_fields":diff,"old":row,"new":nxt})
        else:
            stable.append({"decision_id":key,"prior_action":row.get("decision"),
                           "prior_resolution_basis":row.get("resolution_basis")})
    for key in sorted(after.keys()-before.keys()):
        introduced.append({"decision_id":key,"new":after[key]})
    require(len(stable)+len(modified)+len(retired) == len(before)
            and len(stable)+len(modified)+len(introduced) == len(after),
            "DECISION_POPULATION_ACCOUNTING")
    return {"unchanged_fact_rows":stable,"modified_fact_rows":modified,
            "retired_rows":retired,"introduced_rows":introduced}


def audit_census(worktree, root, spec, prepared, prior):
    school = spec["school_key"]
    # Keep the exact onboarding branch name, but point it at the prepared
    # envelope in this disposable clone only. No network remote exists.
    branch = spec["target_branch"]
    def local(*args):
        return subprocess.check_output(["git","-C",str(worktree),*args]).decode().strip()
    require(not local("remote"),"CENSUS_NETWORK_REMOTE")
    local("branch","-m",branch+"-phase0-local")
    local("checkout","--quiet","-b",branch,prepared["prepared_commit_sha"])
    result = run_stage2_census_tool(worktree,school,prepared["freeze_bytes"],root/"census",
                                    tool_repo=ROOT)
    raw = git_show_bytes(prior["control_commit"],prior["approved_plan_checkpoint_path"],cwd=ROOT)
    require(digest(raw)==prior["approved_plan_sha256"],"CENSUS_PRIOR_PLAN_HASH")
    old = load_object(raw)
    output = worktree/".onboarding"/school/"plan.json"
    status = result["stage2_status"]
    report = {"status":"STAGE2_CENSUS_DIAGNOSTIC",
              "census_status":status,"prepared_tree_sha":prepared["prepared_tree_sha"],
              "runtime_sha":local("rev-parse","origin/main"),
              "prior_approved_plan_sha256":digest(raw),
              "prior_decision_count":len(old["decisions"]),
              "tracked_mutation_proof":result["tracked_mutation_proof"],
              "census_artifact_sha256":result["artifact_sha256"],
              "blockers":result["status"].get("blockers",[]),
              "last_error":result["status"].get("last_error"),
              "historical_decision_equivalence":"NOT_YET_PROVEN",
              "owner_gate1_authorized":False,"mutation_authorized":False}
    if output.is_file():
        new = load_object(output.read_bytes())
        delta = compare(old,new)
        report.update(fresh_decision_count=len(new["decisions"]),
                      population={k:len(v) for k,v in delta.items()},
                      fresh_plan_sha256=digest(output.read_bytes()),
                      differences=delta)
        (ROOT/"scope-widening-fresh-census-plan.json").write_bytes(output.read_bytes())
    (ROOT/"scope-widening-stage2-census-diagnostic.json").write_text(
        json.dumps(report,sort_keys=True,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({k:v for k,v in report.items() if k!="differences"},sort_keys=True))
    require(not local("remote"),"CENSUS_NETWORK_REMOTE_AFTER")
    require(status == "CAPABILITY_CENSUS_READY" and output.is_file(),
            "CANDIDATE_CENSUS_NOT_READY")
    from audit_postseal_stage2_carry_forward import rehearse_carry_forward
    rehearse_carry_forward(worktree, root, spec, prior, old, new, delta, output)
    require(not local("remote"),"CARRY_FORWARD_NETWORK_REMOTE")
