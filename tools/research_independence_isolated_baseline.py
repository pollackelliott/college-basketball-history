"""Historical, isolated concurrency baseline. Never a live controller or Freeze issuer.

Run in the read-only engineering workflow after fetching the exact historical
objects and downloading the archived Research author artifact. All permanent
Implementation writes go to a newly created local bare repository.
"""
from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path

MAIN = "83686ce2a37e47f800e6ee8985afa9387ddc2493"
REQUEST = "13585b64260973d1fadce6624f08147faee54bf6"
TARGET = "977adb996652614269498a8b3f650d720417a159"
VERIFIED = "94353a015eb49ca049bc7ce08ba143ac27c30f66"
RBASE = "f4fe5cb61243862eadbd8c761a538dd88dae4049"
RREQUEST = "4be23410390e44a8e7745ff137ba6c087f55939f"
RRECEIPT = "8eed5bdc2aa31f279d62dee8a02de98cd6027247"
RINPUTS = ("6237e6f8a75a6c462ab90a036aa863eba8249370",
           "bfb6fa5bcd3322dc4a7743e9f224f12c443e6353",
           "5eca85d639e45eaf85ce747e5d89c7b4a6a5f7e9",
           "1c3bb7f1d3231c604c413ed75a4afc17b0388089")
CONTROL = "refs/heads/control/remote-implementation"
SCHOOL = "refs/heads/data/boise-state-onboarding"
STATE = ".remote-implementation/control-state.json"
VPATH = (".remote-implementation/verifications/boise-state/"
         "boise-state-expansion-stage2-census-0002/stage2-census-verification.json")
RID = "boise-state-expansion-stage2-census-0002"


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def command(args, *, cwd=None, env=None):
    return subprocess.check_output(args, cwd=cwd, env=env)


def git(repo, *args):
    return command(["git", "-C", str(repo), *args])


def read_json(repo, commit, path):
    return json.loads(git(repo, "show", commit + ":" + path))


def head(repo, ref):
    return git(repo, "rev-parse", ref).decode().strip()


def local_env():
    env = dict(os.environ)
    for key in tuple(env):
        if key.startswith(("GIT_", "GH_", "GITHUB_", "CBB_", "REMOTE_IMPLEMENTATION_")):
            env.pop(key)
    env.update(GIT_ALLOW_PROTOCOL="file", GIT_TERMINAL_PROMPT="0",
               GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull,
               PYTHONDONTWRITEBYTECODE="1", GITHUB_RUN_ATTEMPT="1")
    env.pop("PYTHONPATH", None)
    return env


def replay_research(repo, archive):
    """Use the original independent verifier, not the candidate checkout."""
    require(head(repo, "HEAD") == RBASE, "wrong trusted Research verifier")
    require(head(repo, "HEAD:tools/research_stage7_runner.py") ==
            "cbd626f2846fbb9e640429b164e0c748fd08b6ab", "wrong verifier blob")
    sys.path.insert(0, str(repo / "tools"))
    from research_stage7_runner import load_inputs, independent_verify, validate_request
    req = read_json(repo, RREQUEST, ".github/research-stage7-freeze-request.json")
    prior = read_json(repo, RRECEIPT, "research/boise-state/stage7-independence-candidate-proof.json")
    validate_request(req)
    require(req["protected_main_sha"] == RBASE and
            req["mode"] == "STAGE7_FREEZE_CANDIDATE_VALIDATION" and
            prior["candidate_only"] is True and prior["request_sha"] == RREQUEST and
            prior["runtime_sha"] == req["runtime_sha"] and
            prior["input_sha256"] == req["input_sha256"], "wrong Research authority")
    raw = (archive / "expansion-research-freeze.zip").read_bytes()
    require(hashlib.sha256(raw).hexdigest() == prior["zip_sha256"],
            "wrong archived Research output")
    payload, package_sha = load_inputs(repo, req)
    result = independent_verify(repo, req, payload, package_sha, archive)
    require(result["candidate_only"] is True and
            result["freeze"]["status"] == "VERIFIED_EXPANSION_RESEARCH_FROZEN" and
            result["freeze"]["zip_sha256"] == prior["zip_sha256"] and
            result["freeze"]["manifest_sha256"] == prior["manifest_sha256"] and
            result["freeze"]["supplemental_source_game_count"] == 254,
            "Research replay differs")
    require(not git(repo, "status", "--porcelain", "--untracked-files=no").strip(),
            "Research tracked tree changed")
    return result


def clone(origin, path, commit, env):
    command(["git", "clone", "--shared", "--no-checkout", str(origin), str(path)], env=env)
    command(["git", "-C", str(path), "checkout", "--detach", commit], env=env)
    require(git(path, "remote", "get-url", "origin").decode().strip() == str(origin),
            "nonlocal origin forbidden")


def main(source, work, archive):
    env = local_env()
    require(not work.exists(), "isolated work directory already exists")
    work.mkdir()
    origin, runtime, control, research, fresh, fresh_runtime = (
        work / p for p in ("origin.git", "runtime", "control", "research", "fresh", "fresh-runtime"))
    command(["git", "init", "--bare", "--initial-branch=main", str(origin)], env=env)
    refs = {MAIN: "refs/heads/main", REQUEST: CONTROL, TARGET: SCHOOL,
            VERIFIED: "refs/heads/proof/original-implementation",
            RBASE: "refs/heads/proof/research-base", RREQUEST: "refs/heads/proof/research-request",
            RRECEIPT: "refs/heads/proof/research-receipt"}
    refs.update({sha: "refs/heads/proof/research-input-" + str(i)
                 for i, sha in enumerate(RINPUTS)})
    command(["git", "-C", str(origin), "fetch", "--no-tags", str(source),
             *(sha + ":" + ref for sha, ref in refs.items())], env=env)
    for sha, ref in refs.items():
        require(head(origin, ref) == sha, "isolated seed ref differs")
    initial_refs = git(origin, "for-each-ref", "--format=%(refname) %(objectname)",
                       "refs/heads").decode().splitlines()
    clone(origin, runtime, MAIN, env)
    clone(origin, control, REQUEST, env)
    clone(origin, research, RBASE, env)
    req = read_json(control, REQUEST, ".remote-implementation/request.json")
    require(req["request_id"] == RID and req["operation"] == "STAGE2_CENSUS" and
            req["expected_protected_main_sha"] == MAIN and req["target_sha"] == TARGET,
            "wrong archived Implementation request")
    expected = read_json(control, VERIFIED, VPATH)
    require(expected["remote_stage2_census_equivalence"] == "PASS",
            "archived Implementation proof not PASS")
    start = time.time_ns()
    with (work / "implementation.log").open("wb") as log:
        process = subprocess.Popen([sys.executable, str(runtime / "tools/remote_implementation_runner.py")],
                                   cwd=control, env={**env, "GITHUB_SHA": REQUEST},
                                   stdout=log, stderr=subprocess.STDOUT)
        try:
            deadline = time.monotonic() + 180
            while True:
                active_sha = head(origin, CONTROL)
                state = read_json(origin, active_sha, STATE)
                if state.get("lifecycle_state") == "READ_ONLY_ACTIVE":
                    require(state.get("active_request_id") == RID and
                            state.get("active_school_key") == "boise-state",
                            "unexpected isolated lock owner")
                    break
                require(process.poll() is None, "runner ended before observing READ_ONLY_ACTIVE census")
                require(time.monotonic() < deadline, "READ_ONLY_ACTIVE observation timed out")
                time.sleep(0.1)
            overlap_start = time.time_ns()
            # A separate child interpreter executes only the original verifier.
            # No candidate imports, no network Git protocol, no live credentials.
            with (work / "research.log").open("wb") as rlog:
                rp = subprocess.run([sys.executable, str(Path(__file__).resolve()),
                                     "--research", str(research), str(archive)],
                                    env=env, stdout=rlog, stderr=subprocess.STDOUT,
                                    timeout=180)
            overlap_end = time.time_ns()
            require(rp.returncode == 0, "trusted Research replay failed")
            during_sha = head(origin, CONTROL)
            during = read_json(origin, during_sha, STATE)
            require(during.get("lifecycle_state") == "READ_ONLY_ACTIVE" and
                    during.get("active_request_id") == RID and process.poll() is None,
                    "Research replay not contained in observed READ_ONLY_ACTIVE interval")
            require(process.wait(timeout=900) == 0, "permanent census runner failed")
        finally:
            if process.poll() is None:
                process.kill()
                process.wait()
    finalized = head(origin, CONTROL)
    state = read_json(origin, finalized, STATE)
    require(state["last_operation"]["fresh_runner_verification"] == "PENDING",
            "expected pending fresh verification")
    clone(origin, fresh, finalized, env)
    # Match the production fresh-verification job: separate control AND runtime clones.
    clone(origin, fresh_runtime, MAIN, env)
    with (work / "fresh.log").open("wb") as log:
        verify = subprocess.run([sys.executable, str(fresh_runtime / "tools/remote_implementation_verify.py")],
                                cwd=fresh, env=env, stdout=log, stderr=subprocess.STDOUT,
                                timeout=900)
    require(verify.returncode == 0, "fresh permanent verifier failed")
    completed = head(origin, CONTROL)
    final = read_json(origin, completed, STATE)
    actual = read_json(origin, completed, VPATH)
    require(final["lifecycle_state"] == "IDLE" and not final["recovery_required"]
            and final["current_sequence"] == 1057 and
            final["last_operation"]["fresh_runner_verification"] == "PASS",
            "isolated controller did not return to verified IDLE")
    for key in ("artifact_normalized_sha256", "decision_universe_sha256",
                "integration_freeze_sha256", "semantic_snapshot_sha256",
                "target_sha", "target_tree_sha", "stage2_status",
                "remote_stage2_census_equivalence", "tracked_stage2_mutation"):
        require(actual[key] == expected[key], "historical census equivalence differs: " + key)
    require(head(origin, "refs/heads/main") == MAIN and head(origin, SCHOOL) == TARGET,
            "isolated protected main or school ref changed")
    final_refs = git(origin, "for-each-ref", "--format=%(refname) %(objectname)",
                     "refs/heads").decode().splitlines()
    require([line for line in initial_refs if not line.startswith(CONTROL+" ")] ==
            [line for line in final_refs if not line.startswith(CONTROL+" ")],
            "unexpected isolated ref mutation")
    report = {"kind": "ISOLATED_HISTORICAL_CONCURRENCY_BASELINE_ONLY", "status": "PASS",
              "main": MAIN, "target": TARGET, "request": REQUEST,
              "active": active_sha, "active_after_research": during_sha,
              "finalized": finalized, "verified": completed,
              "historical_verification": VERIFIED, "sequence": 1057,
              "process_start_ns": start, "research_start_ns": overlap_start,
              "research_end_ns": overlap_end, "decision_universe_sha256":
              actual["decision_universe_sha256"], "normalized_equivalence": "PASS",
              "research_candidate_only": True, "runtime_admitted": False,
              "research_frozen": False, "full_concurrency_certified": False,
              "live_mutations": 0}
    (work / "baseline-receipt.json").write_text(json.dumps(report, indent=2, sort_keys=True)+"\n")
    print(json.dumps(report, sort_keys=True))


if __name__ == "__main__":
    if sys.argv[1] == "--research":
        print(json.dumps(replay_research(Path(sys.argv[2]), Path(sys.argv[3])), sort_keys=True))
    else:
        main(*(Path(p).resolve() for p in sys.argv[1:]))
