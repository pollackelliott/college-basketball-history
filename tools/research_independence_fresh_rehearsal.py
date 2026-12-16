"""Fresh historical repair-to-Freeze rehearsal against a different live-in-test school.

Isolated engineering acceptance only: no live request, stage advancement or
authoritative Freeze. The candidate never executes in the trusted verifier.
"""
from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
import time
import zipfile
from pathlib import Path

from research_independence_isolated_baseline import (
    clone, command, git, head, local_env, read_json, require, CONTROL, STATE,
)

MAIN = "8173707e08c85b303cb34b9dba6d0eca48ae9b33"
BRIDGE = "be16960c916c19df5bbd5550c6fc684cddaac6b6"
CANDIDATE = "f764c3e6060b9b30c20bc4700e203609239878e9"
CANDIDATE_TREE = "d85627490694dd234fdab097a569a536b3d61ee7"
RREQUEST = "323a9b5d3a5339ad2bb0837065a64c985785eae8"
RRECEIPT = "418c91aeaedcd2e1a89461ca3600734e13729f09"
RINPUTS = ("a7f5e956a8d97c2db9ee624a53102a4db551e319",
           "11089dd0cfe68ec203f9f336b2fcd089e6fd54ad",
           "df9d2362b5b912c340d1cc2ac8c248378d2e5c58",
           "439193f4434d276d553b60fdd0c55c9b4da32a4e")
REQUEST = "fdb8fd6b25487c0cc5da47965b7129f4db543565"
TARGET = "0f590401ff0f83a13d1cfa89f9853d0628d9892e"
VERIFIED = "521f2c11b1af72aef0e7df9559fa8ef07af52520"
RID = "north-texas-stage2-census-0003"
SCHOOL = "refs/heads/data/north-texas-onboarding"
VPATH = (".remote-implementation/verifications/north-texas/"
         + RID + "/stage2-census-verification.json")
RPATH = ".github/research-stage7-freeze-request.json"
REF = "research/checkpoint-transport-requests/stage7/candidate-validation"
FROZEN = "134182734759375a7035ed81b877b54aff8eff4e5edaa5e965c8aef13262d525"
MANIFEST = "d68ad8e2df7466f5ef9d36c735358a9ff3d72092212a015424767b71a2b717be"
CORE = "bb3c59148af72809f14ca39a17171827895f7f30"
CANDIDATE_PATHS = {
    "tools/research_stage7_runner.py", "tests/test_research_stage7_runner.py",
    ".github/workflows/research-checkpoint-directory-transport.yml",
    "docs/research-portable-execution.md",
}


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def child(args, cwd, env, log, timeout=900):
    with log.open("wb") as out:
        proc = subprocess.run(args, cwd=cwd, env=env, stdout=out,
                              stderr=subprocess.STDOUT, timeout=timeout)
    if proc.returncode:
        print(log.read_text(errors="replace")[-6000:])
        raise ValueError("child failed: " + log.name)


def bind_and_compare(repo, out):
    """Current trusted input binder; no candidate code and no candidate PASS trust."""
    require(head(repo, "HEAD") == BRIDGE, "wrong trusted input binder")
    require(head(repo, "HEAD:tools/research_stage7_runner.py") ==
            "40a8a7bfe1be7875b56450e5bdd6823ae2e99be4", "wrong binder blob")
    sys.path.insert(0, str(repo / "tools"))
    from research_stage7_runner import load_inputs, validate_request
    req = read_json(repo, RREQUEST, RPATH)
    validate_request(req)
    require(req["school_key"] == "texas-state" and req["protected_main_sha"] == MAIN
            and req["runtime_sha"] == CANDIDATE
            and req["mode"] == "STAGE7_FREEZE_CANDIDATE_VALIDATION",
            "wrong archived candidate request")
    payload, package_sha = load_inputs(repo, req)
    require(package_sha ==
            "663ed3f63654e4f10976b6319e2a5c6d13830e3e2c8430aaada786318811d9d7",
            "accepted Stage 6 bytes changed")
    artifact = out / "expansion-research-freeze.zip"
    require(sha(artifact.read_bytes()) == FROZEN, "fresh candidate ZIP differs")
    with zipfile.ZipFile(artifact) as z:
        names = z.namelist()
        require(len(names) == len(set(names)) and
                set(names) == set(payload) | {"expansion-freeze.json"} and
                all(z.read(k) == v for k, v in payload.items()),
                "fresh payload differs from independently bound inputs")
    require(not git(repo, "status", "--porcelain", "--untracked-files=no").strip(),
            "binder tracked tree changed")
    print(json.dumps({"accepted_package_sha256": package_sha, "payload_binding": "PASS"}))


def verify_original_core(repo, out):
    """The unchanged pre-repair protected-main permanent validator."""
    require(head(repo, "HEAD") == MAIN and
            head(repo, "HEAD:tools/all_history_expansion_freeze.py") == CORE,
            "wrong pre-repair verifier")
    sys.path.insert(0, str(repo / "tools"))
    from all_history_expansion_freeze import verify_expansion
    report = verify_expansion(repo, out / "expansion-research-freeze.zip")
    require(report["status"] == "VERIFIED_EXPANSION_RESEARCH_FROZEN" and
            report["school_key"] == "texas-state" and
            report["zip_sha256"] == FROZEN and report["manifest_sha256"] == MANIFEST
            and report["supplemental_source_game_count"] == 1462,
            "original permanent acceptance differs")
    require(not git(repo, "status", "--porcelain", "--untracked-files=no").strip(),
            "trusted verifier mutated tracked tree")
    (out / "trusted-original-core-verification.json").write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(json.dumps(report, sort_keys=True))


def main(source, work):
    env = local_env()
    require(not work.exists(), "disposable work directory exists")
    work.mkdir()
    origin = work / "origin.git"
    command(["git", "init", "--bare", "--initial-branch=main", str(origin)], env=env)
    refs = [(MAIN, "refs/heads/main"), (REQUEST, CONTROL), (TARGET, SCHOOL),
            (VERIFIED, "refs/heads/proof/implementation"), (BRIDGE, "refs/heads/proof/binder"),
            (CANDIDATE, "refs/heads/proof/candidate"), (RREQUEST, "refs/heads/"+REF),
            (RRECEIPT, "refs/heads/proof/research-receipt")]
    refs += [(s, "refs/heads/proof/research-input-"+str(i)) for i,s in enumerate(RINPUTS)]
    command(["git", "-C", str(origin), "fetch", "--no-tags", str(source),
             *(s+":"+ref for s,ref in refs)], env=env)
    for s,ref in refs:
        require(head(origin, ref) == s, "isolated seed mismatch")
    initial = git(origin, "for-each-ref", "--format=%(refname) %(objectname)",
                  "refs/heads").decode().splitlines()
    runtime, control, candidate, binder, verifier, fresh, fresh_runtime = (
        work / p for p in ("runtime","control","candidate","binder","verifier","fresh","fresh-runtime"))
    for path,commit in ((runtime,MAIN),(control,REQUEST),(candidate,RREQUEST),
                        (binder,BRIDGE),(verifier,MAIN)):
        clone(origin,path,commit,env)
    # Exact historical transport gap: the old base lacks the direct remote
    # Stage 7 entrypoint. The candidate adds it, not new historical authority.
    missing = subprocess.run(["git","-C",str(verifier),"cat-file","-e",
                              MAIN+":tools/research_stage7_runner.py"],
                             env=env, stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    require(missing.returncode != 0 and not (verifier/"tools/research_stage7_runner.py").exists(),
            "historical missing-entrypoint condition not reproduced")
    require(head(candidate, CANDIDATE+"^{tree}") == CANDIDATE_TREE and
            git(candidate,"show","-s","--format=%P",CANDIDATE).decode().strip() == MAIN
            and head(candidate,"HEAD^") == CANDIDATE
            and set(git(candidate,"diff","--name-only",MAIN,CANDIDATE).decode().splitlines())
                == CANDIDATE_PATHS
            and set(git(candidate,"diff","--name-only",CANDIDATE,RREQUEST).decode().splitlines())
                == {RPATH}
            and head(candidate,CANDIDATE+":tools/all_history_expansion_freeze.py") == CORE,
            "exact historical candidate scope differs")
    prior = read_json(binder,RRECEIPT,
                      "research/texas-state/stage7/checkpoint-0067/independent-freeze-candidate-proof.json")
    require(prior["candidate"]["candidate_only"] is True and
            prior["candidate"]["runtime_sha"] == CANDIDATE and
            prior["candidate"]["request"] == RREQUEST and
            prior["candidate"]["freeze_sha256"] == FROZEN and
            prior["candidate"]["manifest_sha256"] == MANIFEST and
            prior["candidate"]["supplemental_games"] == 1462,
            "wrong historical research proof")
    expected = read_json(control,VERIFIED,VPATH)
    req = read_json(control,REQUEST,".remote-implementation/request.json")
    require(req["request_id"] == RID and req["operation"] == "STAGE2_CENSUS" and
            req["expected_protected_main_sha"] == MAIN and req["target_sha"] == TARGET
            and expected["remote_stage2_census_equivalence"] == "PASS",
            "wrong historical Implementation authority")
    out = work / "fresh-research-output"
    with (work/"implementation.log").open("wb") as log:
        process = subprocess.Popen([sys.executable,str(runtime/"tools/remote_implementation_runner.py")],
                                   cwd=control,env={**env,"GITHUB_SHA":REQUEST},
                                   stdout=log,stderr=subprocess.STDOUT)
        try:
            deadline = time.monotonic()+180
            while True:
                active = head(origin,CONTROL)
                state = read_json(origin,active,STATE)
                if state.get("lifecycle_state") == "READ_ONLY_ACTIVE":
                    require(state.get("active_request_id") == RID and
                            state.get("active_school_key") == "north-texas",
                            "wrong active census")
                    break
                require(process.poll() is None and time.monotonic()<deadline,
                        "census ended before active observation")
                time.sleep(.1)
            start = time.time_ns()
            # Fresh writer, not archived ZIP transport.
            child([sys.executable,str(candidate/"tools/research_stage7_runner.py"),
                   "author","--output-dir",str(out)],candidate,
                  {**env,"GITHUB_REF_NAME":REF},work/"author.log",180)
            receipt = json.loads((out/"author-receipt.json").read_text())
            require(receipt["candidate_only"] is True and
                    receipt["freeze"]["zip_sha256"] == FROZEN,
                    "fresh author receipt differs")
            for mode,repo,logname in (("--bind",binder,"binder.log"),
                                      ("--verify",verifier,"research-verify.log")):
                child([sys.executable,str(Path(__file__).resolve()),mode,str(repo),str(out)],
                      repo,env,work/logname,180)
            end = time.time_ns()
            during = head(origin,CONTROL)
            require(during == active and process.poll() is None,
                    "fresh repair/author/verification not wholly within active census")
            require(process.wait(timeout=900)==0,"permanent Implementation census failed")
        finally:
            if process.poll() is None:
                process.kill(); process.wait()
    finalized = head(origin,CONTROL)
    require(read_json(origin,finalized,STATE)["last_operation"]["fresh_runner_verification"] ==
            "PENDING","fresh verification boundary differs")
    clone(origin,fresh,finalized,env)
    clone(origin,fresh_runtime,MAIN,env)
    child([sys.executable,str(fresh_runtime/"tools/remote_implementation_verify.py")],
          fresh,env,work/"implementation-fresh.log")
    verified = head(origin,CONTROL)
    state = read_json(origin,verified,STATE)
    actual = read_json(origin,verified,VPATH)
    require(state["lifecycle_state"]=="IDLE" and not state["recovery_required"] and
            state["current_sequence"]==1018 and
            state["last_operation"]["fresh_runner_verification"]=="PASS",
            "isolated verified control state differs")
    for key in ("artifact_normalized_sha256","decision_universe_sha256",
                "integration_freeze_sha256","semantic_snapshot_sha256","target_sha",
                "target_tree_sha","stage2_status","remote_stage2_census_equivalence",
                "tracked_stage2_mutation"):
        require(actual[key]==expected[key],"historical census differs: "+key)
    final_refs = git(origin,"for-each-ref","--format=%(refname) %(objectname)",
                     "refs/heads").decode().splitlines()
    require([x for x in initial if not x.startswith(CONTROL+" ")] ==
            [x for x in final_refs if not x.startswith(CONTROL+" ")],
            "unexpected non-control ref change")
    report = {"kind":"FRESH_CROSS_SCHOOL_HISTORICAL_REPAIR_REHEARSAL_ONLY","status":"PASS",
              "bound_main":MAIN,"research_school":"texas-state",
              "implementation_school":"north-texas","pre_repair_direct_entrypoint":"ABSENT",
              "candidate":CANDIDATE,"request":RREQUEST,"trusted_core":CORE,
              "trusted_input_binder":BRIDGE,"freeze_sha256":FROZEN,"games":1462,
              "active_control":active,"research_start_ns":start,"research_end_ns":end,
              "verified_control":verified,"sequence":1018,"implementation_equivalence":"PASS",
              "candidate_only":True,"runtime_admitted":False,"research_frozen":False,
              "live_mutations":0,"full_concurrency_certified":False}
    (work/"fresh-rehearsal-receipt.json").write_text(json.dumps(report,indent=2,sort_keys=True)+"\n")
    print(json.dumps(report,sort_keys=True))


if __name__ == "__main__":
    if sys.argv[1] == "--bind":
        bind_and_compare(Path(sys.argv[2]),Path(sys.argv[3]))
    elif sys.argv[1] == "--verify":
        verify_original_core(Path(sys.argv[2]),Path(sys.argv[3]))
    else:
        main(*(Path(p).resolve() for p in sys.argv[1:]))
