"""Exact read-only candidate proof for recovered frozen release CI."""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args], text=True).strip()


def main():
    parser = argparse.ArgumentParser()
    for flag in ("control", "candidate", "control-sha", "candidate-sha", "base"):
        parser.add_argument("--" + flag, required=True)
    a = parser.parse_args()
    control, candidate = Path(a.control).resolve(), Path(a.candidate).resolve()
    require(git(control, "rev-parse", "HEAD") == a.control_sha, "control identity")
    require(git(candidate, "rev-parse", "HEAD") == a.candidate_sha, "candidate identity")
    require(git(candidate, "rev-parse", "HEAD^") == a.base, "candidate base")

    def read(path, sha=None):
        raw = (control / path).read_bytes()
        if sha is not None:
            require(hashlib.sha256(raw).hexdigest() == sha, "authority hash: " + path)
        return json.loads(raw)

    state = read(".remote-implementation/control-state.json")
    last = state["last_operation"]
    require(state["lifecycle_state"] == "IDLE" and not state["recovery_required"]
            and last["operation"] == "RECOVER"
            and last["disposition"] == "ABANDONED_NOT_ATTEMPTED"
            and last["recovery_manifest"]["protected_main_sha"] == a.base
            and last["recovery_manifest"]["target_branch"] is None
            and last["recovery_manifest"]["actual_target_sha"] is None, "recovery authority")
    recovered = last["recovered_request_id"]
    require(re.fullmatch(r"[a-z0-9-]+", recovered)
            and re.findall(r"(?m)^FROZEN_RELEASE_CI_CANDIDATE=([a-z0-9-]+)$",
                           os.environ["PR_BODY"]) == [recovered], "exact recovered request")
    request = read(".remote-implementation/requests/" + recovered + "/request.json")
    require(request["operation"] == "RELEASE_PREVIEW_VERIFY"
            and request["expected_protected_main_sha"] == a.base, "preview authority")
    cp, vp = request["release_readiness_checkpoint"], request["release_readiness_verification"]
    readiness, verification = read(cp["path"], cp["sha256"]), read(vp["path"], vp["sha256"])
    require(verification["remote_release_readiness_equivalence"] == "PASS"
            and verification["checkpoint_manifest_sha256"] == cp["sha256"]
            and readiness["readiness_status"] == "RELEASE_READINESS_PASS"
            and readiness["target_sha"] == verification["target_sha"] == request["target_sha"]
            and readiness["approved_plan_hash"] == request["approved_plan_hash"]
            and readiness["release_manifest_sha256"] == request["release_manifest_sha256"],
            "verified readiness")
    apply = read(readiness["stage2_apply_successor_path"], readiness["stage2_apply_successor_sha256"])
    av = read(readiness["stage2_apply_verification_path"], readiness["stage2_apply_verification_sha256"])
    target, ref = request["target_sha"], "refs/heads/" + request["target_branch"]
    require(re.fullmatch(r"[0-9a-f]{40}", target) and ref.startswith("refs/heads/data/")
            and av["remote_stage2_sealed_apply_equivalence"] == "PASS"
            and apply["actual_published_target_sha"] == av["target_sha"] == target
            and av["target_tree_sha"] == apply["prepared_tree_sha"]
            and av["approved_plan_hash"] == request["approved_plan_hash"]
            and av["release_manifest_sha256"] == request["release_manifest_sha256"], "sealed apply authority")

    def stable():
        require(git(candidate, "ls-remote", "origin", ref).split() == [target, ref], "target moved")
        require(git(candidate, "ls-remote", "origin", "refs/heads/main").split()
                == [a.base, "refs/heads/main"], "main moved")
        require(git(control, "ls-remote", "origin", "refs/heads/control/remote-implementation").split()
                == [a.control_sha, "refs/heads/control/remote-implementation"], "control moved")

    stable()
    git(candidate, "fetch", "--no-tags", "origin", ref)
    require(git(candidate, "rev-parse", target + "^{tree}") == av["target_tree_sha"], "sealed target tree")
    git(candidate, "merge-base", "--is-ancestor", a.base, target)
    tooling = set(git(candidate, "diff", "--name-only", a.base, a.candidate_sha).splitlines())
    historical = set(git(candidate, "diff", "--name-only", a.base, target).splitlines())
    require(tooling and not tooling & historical
            and all(p.startswith(("tools/", "tests/", ".github/workflows/")) for p in tooling),
            "non-disjoint repair")
    # A shared local clone rather than linked worktree supports the whole
    # existing suite, including tests which inspect ordinary .git directories.
    with tempfile.TemporaryDirectory(prefix="frozen-release-ci-") as d:
        work = Path(d) / "candidate"
        git(candidate, "clone", "--shared", "--no-tags", "--no-checkout", str(candidate), str(work))
        git(work, "checkout", "--detach", a.candidate_sha)
        git(work, "-c", "user.name=Candidate rehearsal", "-c",
            "user.email=candidate@example.invalid", "merge", "--no-ff", "--no-edit", target)
        require(git(work, "rev-parse", "HEAD^1") == a.candidate_sha
                and git(work, "rev-parse", "HEAD^2") == target, "merge parent binding")
        for path in historical:
            require(not git(work, "diff", "--name-only", target, "HEAD", "--", path),
                    "sealed path changed: " + path)
        for path in tooling:
            require(not git(work, "diff", "--name-only", a.candidate_sha, "HEAD", "--", path),
                    "candidate path changed: " + path)
        # Preserve the exact remote repository identity for existing tests.
        git(work, "remote", "set-url", "origin", git(candidate, "remote", "get-url", "origin"))
        subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"],
                       cwd=work, check=True)
        subprocess.run([sys.executable, "tools/all_history_expansion_implementation_acceptance.py"],
                       cwd=work, check=True)
        require(not git(work, "status", "--porcelain"), "candidate tracked mutation")
        print("EXACT_FROZEN_RELEASE_CI_CANDIDATE=PASS", a.candidate_sha, target,
              git(work, "rev-parse", "HEAD^{tree}"))
    stable()


if __name__ == "__main__":
    main()
