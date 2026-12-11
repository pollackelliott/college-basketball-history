"""Positive exact-path live Stage 2 rehearsal applicability guard.

Research Stage 4 transport and dedicated CI wiring have separate regressions
and candidate proof. Unknown, mixed or empty scope retains existing rehearsal.
Explicit dispatch retains exact-checkpoint replay. No branch-name exemption.
"""
import argparse
import os
import re
import subprocess
from pathlib import Path

RESEARCH_PATHS = frozenset({
    ".github/workflows/research-checkpoint-directory-transport.yml",
    "docs/research-portable-execution.md",
    "tests/test_research_stage4_runner.py",
    "tools/research_stage4.py",
    "tools/research_stage4_closeout.py",
    "tools/research_stage4_runner.py",
})

# Exact independently rehearsed post-seal card repair for PR #790/#791.
# Both immutable blobs must match; arbitrary site edits or mixed diffs
# retain the ordinary live Stage 2 replay. This is not a general exemption.
PRESENTATION_BLOBS = {
    "site/index.html": "499ee2a80c833d984f0be7668993ce8ac7d705c8",
    "tests/test_rice_postseal_presentation.py": "e1a066f71dc118acd4a6ea75440e9f6843d9cdf1",
}


# One-use expansion startup applicability witness. The exact prior candidate
# passed independent Stage 1, Integration Freeze, disposable Phase 0 and
# full-suite validation. Only the immediate CI-routing successor at the same
# protected main/control authority qualifies. The required opponent-identity
# workflow repeats the exact expansion candidate replay on the successor.
EXPANSION_WITNESS = "53954ab41b90bb0e78c89048d7df0e41a365fe3a"
EXPANSION_BASE = "3644c9e6b7c8f194f261dfb09e3404d955b0dffe"
EXPANSION_CONTROL = "f12cd51006d2b3db3fa7cb56065d2c526fa1f429"
EXPANSION_IDS = ("CBBG-0180773,CBBG-0180936,CBBG-0181169,CBBG-0181227,"
                 "CBBG-0181352,CBBG-0181374,CBBG-0181444,CBBG-0181453")
EXPANSION_REPAIR_PATHS = frozenset({
    ".github/workflows/opponent-identity-tooling-validation.yml",
    "tests/test_expansion_inherited_canonical_authority.py",
    "tools/all_history_expansion_integration.py",
    "tools/expansion_implementation_stage1.py",
    "tools/rehearse_expansion_candidate_runtime.py",
    "tools/remote_implementation_expansion_startup.py",
})
EXPANSION_ROUTING_PATHS = frozenset({
    ".github/workflows/stage2-candidate-runtime-rehearsal.yml",
    "tools/ci_stage2_rehearsal_scope.py",
    "tests/test_ci_rehearsal_scope_and_binding.py",
})


# One-time bootstrap only: after the guard is on main, any change to
# live CI routing itself retains the existing Stage 2 rehearsal.
BOOTSTRAP_PATHS = frozenset({
    ".github/workflows/opponent-identity-tooling-validation.yml",
    ".github/workflows/stage2-candidate-runtime-rehearsal.yml",
    "tools/ci_stage2_rehearsal_scope.py",
    "tests/test_ci_rehearsal_scope_and_binding.py",
    "tests/test_frozen_release_pr_revalidation_workflow.py",
})


# Exact post-seal candidate route: actual-data rehearsal replaces the
# inapplicable blocked Stage 2 replay; ordinary candidate tests still run.
INHERITED_CARD_REPAIR_PATHS = frozenset({
    "tools/card_presentation.py",
    "tools/inherited_card_projection.py",
    "tests/test_expansion_inherited_card_projection.py",
    "tools/ci_stage2_rehearsal_scope.py",
    "tests/test_ci_rehearsal_scope_and_binding.py",
    "docs/card-presentation-corrections.md",
})
INHERITED_CARD_BASE = "d5dc032ad8033290068bab350b3e4f97c492b942"
INHERITED_CARD_CONTROL = "44c4be960d6464c5af125daf1c7d1f23f1fdac70"
INHERITED_CARD_TARGET = "a626b17c0448894ca764517a9a30b35d9557e0a0"


def verify_inherited_card_candidate(repo, base, paths):
    if base != INHERITED_CARD_BASE or set(paths) != INHERITED_CARD_REPAIR_PATHS:
        return False
    bindings = (("refs/heads/control/remote-implementation", INHERITED_CARD_CONTROL),
                ("refs/heads/data/san-diego-state-onboarding", INHERITED_CARD_TARGET))
    for ref, sha in bindings:
        require(git(repo, "ls-remote", "origin", ref).decode().split() == [sha, ref],
                "inherited card candidate authority moved: " + ref)
    require(git(repo, "rev-parse", "--is-shallow-repository").strip() == b"false",
            "inherited card exact fixture requires full Git history")
    subprocess.run(["python", str((repo / "tests/test_expansion_inherited_card_projection.py").resolve()), "-v"],
                   cwd=repo, check=True)
    for ref, sha in bindings:
        require(git(repo, "ls-remote", "origin", ref).decode().split() == [sha, ref],
                "inherited card candidate authority moved during proof: " + ref)
    return True


# One exact, independently preflight-verified chronology repair. The approved
# proof binds the unchanged three-file repair; the refreshed witness is a direct
# child of the explicitly authorized main, followed only by this routing repair.
GONZAGA_CHRONOLOGY_BASE = "be333ed31b71fd9c153c367716fd8e8a51d4ef4c"
GONZAGA_CHRONOLOGY_WITNESS = "0aa46c8c22f1ce7fcb8a66de78016f506c201f88"
GONZAGA_CHRONOLOGY_PROOF = "48847547117:564721f8ec30eff408975f2ee83f507fa0ca8438:799b2dace19843431b923201889edb899160c5ddeb8ecd5f45f08f8d2053dec7"
GONZAGA_CHRONOLOGY_REFRESH_REQUEST = "0341a2354485da4a711a1f15bcfebaea7a7fa401"
GONZAGA_CHRONOLOGY_BLOBS = {
    "tools/home_chronology_contract.py": "482b5e4c78288b76040bd92247a8e957ddb7834d",
    "tests/test_home_chronology_contract.py": "11a22d9a4b697d8164e4b1f2f49c09518688211c",
    ".github/workflows/research-checkpoint-directory-transport.yml": "465b0c3905843afcebde24937a375f1042cd3df0",
}
GONZAGA_CHRONOLOGY_ROUTING = frozenset({
    "tools/ci_stage2_rehearsal_scope.py", "tests/test_gonzaga_chronology_ci_scope.py",
})


def exact_gonzaga_chronology_successor(repo, base, head, paths, body):
    if (base != GONZAGA_CHRONOLOGY_BASE or
            set(paths) != GONZAGA_CHRONOLOGY_BLOBS.keys() | GONZAGA_CHRONOLOGY_ROUTING):
        return False
    for key, expected in (
            ("GONZAGA_CHRONOLOGY_PROOF", GONZAGA_CHRONOLOGY_PROOF),
            ("GONZAGA_CHRONOLOGY_REFRESH_REQUEST", GONZAGA_CHRONOLOGY_REFRESH_REQUEST)):
        if re.findall(r"(?m)^" + key + r"=([^\n]+)\s*$", body) != [expected]:
            return False
    if git(repo, "rev-list", "--parents", "-n", "1", head).decode().split() != [
            head, GONZAGA_CHRONOLOGY_WITNESS]:
        return False
    if git(repo, "rev-list", "--parents", "-n", "1", GONZAGA_CHRONOLOGY_WITNESS).decode().split() != [
            GONZAGA_CHRONOLOGY_WITNESS, base]:
        return False
    for older, newer, expected in (
            (base, GONZAGA_CHRONOLOGY_WITNESS, GONZAGA_CHRONOLOGY_BLOBS.keys()),
            (GONZAGA_CHRONOLOGY_WITNESS, head, GONZAGA_CHRONOLOGY_ROUTING)):
        raw = git(repo, "diff", "--no-renames", "--name-only", "-z", older + ".." + newer)
        if {p.decode("utf-8") for p in raw.split(b"\0") if p} != set(expected):
            return False
    if not all(git(repo, "rev-parse", head + ":" + path).decode().strip() == blob
               for path, blob in GONZAGA_CHRONOLOGY_BLOBS.items()):
        return False
    # Confirm the exact isolated refresh request still names this runtime.
    # The separately required candidate workflow must pass before merge.
    ref = "refs/heads/research/checkpoint-transport-requests/preflight-candidate-validation"
    if git(repo, "ls-remote", "origin", ref).decode().split() != [GONZAGA_CHRONOLOGY_REFRESH_REQUEST, ref]:
        return False
    subprocess.run(["python", str((repo / "tests/test_gonzaga_chronology_ci_scope.py").resolve()), "-v"],
                   cwd=repo, check=True)
    return True


# Exact one-use Gonzaga Stage 4 acceptance repair, independently verified by
# run 48889613962. Both original proof and refreshed exact runtime are bound;
# the full authoring and independent verification jobs must pass before merge.
GONZAGA_ACCEPTANCE_BASE = "46b9823d4b4c6a25df209b35c530cf18250fed3e"
GONZAGA_ACCEPTANCE_WITNESS = "35f76c5c1fbfeb6143f98183bf1f9dd94082db58"
GONZAGA_ACCEPTANCE_PROOF = "48889613962:238ac8fb31fefffe20faa289c9a4a0de37b443b1:f093538aafcb54b2578c2c5079c80beddb7c61a3a9505417514db31c810b65fe"
GONZAGA_ACCEPTANCE_REFRESH_REQUEST = "231a9033da6410a732a5b17d8e1cfd5c98caabdc"
GONZAGA_ACCEPTANCE_BLOBS = {
    "tools/onboarding_hardening.py": "90f02d2e6a7037a43240ac465dde347164409f87",
    "tests/test_gonzaga_stage4_acceptance_compatibility.py": "d4cbc5e32bdec1ea853145be1645cd024f33b8d6",
    ".github/workflows/research-checkpoint-directory-transport.yml": "d9c6157bc2d0beaf0550a1632c8306c5cc6ffc81",
}
GONZAGA_ACCEPTANCE_ROUTING = frozenset({
    "tools/ci_stage2_rehearsal_scope.py", "tests/test_gonzaga_acceptance_ci_scope.py",
})


def exact_gonzaga_acceptance_successor(repo, base, head, paths, body):
    if (base != GONZAGA_ACCEPTANCE_BASE or
            set(paths) != GONZAGA_ACCEPTANCE_BLOBS.keys() | GONZAGA_ACCEPTANCE_ROUTING):
        return False
    for key, expected in (
            ("GONZAGA_ACCEPTANCE_PROOF", GONZAGA_ACCEPTANCE_PROOF),
            ("GONZAGA_ACCEPTANCE_REFRESH_REQUEST", GONZAGA_ACCEPTANCE_REFRESH_REQUEST)):
        if re.findall(r"(?m)^" + key + r"=([^\n]+)\s*$", body) != [expected]:
            return False
    if git(repo, "rev-list", "--parents", "-n", "1", head).decode().split() != [
            head, GONZAGA_ACCEPTANCE_WITNESS]:
        return False
    if git(repo, "rev-list", "--parents", "-n", "1", GONZAGA_ACCEPTANCE_WITNESS).decode().split() != [
            GONZAGA_ACCEPTANCE_WITNESS, base]:
        return False
    for older, newer, expected in (
            (base, GONZAGA_ACCEPTANCE_WITNESS, GONZAGA_ACCEPTANCE_BLOBS.keys()),
            (GONZAGA_ACCEPTANCE_WITNESS, head, GONZAGA_ACCEPTANCE_ROUTING)):
        raw = git(repo, "diff", "--no-renames", "--name-only", "-z", older + ".." + newer)
        if {p.decode("utf-8") for p in raw.split(b"\0") if p} != set(expected):
            return False
    if not all(git(repo, "rev-parse", head + ":" + path).decode().strip() == blob
               for path, blob in GONZAGA_ACCEPTANCE_BLOBS.items()):
        return False
    # Confirm the exact isolated refresh request still names this runtime.
    # The separately required candidate workflow must pass before merge.
    ref = "refs/heads/research/checkpoint-transport-requests/stage4-author-candidate-validation"
    if git(repo, "ls-remote", "origin", ref).decode().split() != [GONZAGA_ACCEPTANCE_REFRESH_REQUEST, ref]:
        return False
    subprocess.run(["python", str((repo / "tests/test_gonzaga_acceptance_ci_scope.py").resolve()), "-v"],
                   cwd=repo, check=True)
    return True


# One exact pre-Integration repair witness, independently reproduced by
# Actions run 48886263550 (including the expected fail-closed identity census).
# The unchanged Stage 1 workflow must repeat its exact replay on the successor.
# This route grants no identity disposition, Stage 2 or Phase 0 authority.
FRESNO_RECONCILIATION_BASE = "6ab8e229ca10e9d24bb4ece73407edd8cb766fab"
FRESNO_RECONCILIATION_WITNESS = "d985339847086451c22ca8173b9f0f8edaae5e89"
FRESNO_RECONCILIATION_TREE = "67db745ed81118a1698699d60b0e9840eece1d30"
FRESNO_RECONCILIATION_CONTROL = "836068ec0eacb7f710ef35b39ea52f7b305e49cb"
FRESNO_RECONCILIATION_TARGET = "14dcea84f81a188f44d86c7b0ca85aac6fc6cdc4"
FRESNO_RECONCILIATION_IDS = "CBBG-0179277,CBBG-0179302,CBBG-0179305,CBBG-0179696,CBBG-0179759,CBBG-0179873,CBBG-0180178,CBBG-0180179,CBBG-0180276,CBBG-0180283,CBBG-0180337"
FRESNO_RECONCILIATION_RESIDUAL_IDS = "FRESNO-EXP-CAND-1922-23-011,FRESNO-EXP-CAND-1924-25-008,FRESNO-EXP-CAND-1924-25-012,FRESNO-EXP-CAND-1925-26-012,FRESNO-EXP-CAND-1925-26-014,FRESNO-EXP-CAND-1928-29-001,FRESNO-EXP-CAND-1928-29-014,FRESNO-EXP-CAND-1930-31-008,FRESNO-EXP-CAND-1934-35-002,FRESNO-EXP-CAND-1940-41-010,FRESNO-EXP-CAND-1945-46-017,FRESNO-EXP-CAND-1958-59-013,FRESNO-EXP-CAND-1959-60-003,FRESNO-EXP-CAND-1965-66-026,FRESNO-EXP-RECIP-UCD-1926-27-04,FRESNO-EXP-RECIP-UCD-1926-27-05"
FRESNO_RECONCILIATION_BLOBS = {
    "tools/expansion_implementation_stage1.py": "9b9c213cd199750a0046f78fb00628c83ef753f8",
    "tests/test_expansion_inherited_canonical_authority.py": "199770db6663e109eb6580e82839f2381020dd9f",
    "tests/test_expansion_stage1_identity_tiebreak.py": "4fccf6c61da30cff9e16260767373d33c6791388",
    "tools/rehearse_expansion_candidate_runtime.py": "f5521c1c6c692512eb05ece6c0739a0386aba148",
    ".github/workflows/all-history-expansion-stage1-validation.yml": "6f2faafaec6f98998f6c566f87a19f277f3303b8",
}
FRESNO_RECONCILIATION_ROUTING = frozenset({
    "tools/ci_stage2_rehearsal_scope.py",
    "tests/test_ci_rehearsal_scope_and_binding.py",
})


def exact_fresno_reconciliation_successor(repo, base, head, paths, body):
    if (base != FRESNO_RECONCILIATION_BASE or
            set(paths) != FRESNO_RECONCILIATION_BLOBS.keys() | FRESNO_RECONCILIATION_ROUTING):
        return False
    for key, expected in (
        ("EXPANSION_CANDIDATE_CONTROL_SHA", FRESNO_RECONCILIATION_CONTROL),
        ("EXPANSION_CANDIDATE_EXPECTED_IDS", FRESNO_RECONCILIATION_IDS),
        ("EXPANSION_CANDIDATE_EXPECTED_RESIDUAL_IDS", FRESNO_RECONCILIATION_RESIDUAL_IDS),
    ):
        if re.findall(r"(?m)^" + key + r"=([^\n]+)\s*$", body) != [expected]:
            return False
    if git(repo, "rev-list", "--parents", "-n", "1", head).decode().split() != [
            head, FRESNO_RECONCILIATION_WITNESS]:
        return False
    if git(repo, "rev-list", "--parents", "-n", "1", FRESNO_RECONCILIATION_WITNESS).decode().split() != [
            FRESNO_RECONCILIATION_WITNESS, base]:
        return False
    if git(repo, "rev-parse", FRESNO_RECONCILIATION_WITNESS + "^{tree}").decode().strip() != FRESNO_RECONCILIATION_TREE:
        return False
    for older, newer, expected in (
        (base, FRESNO_RECONCILIATION_WITNESS, FRESNO_RECONCILIATION_BLOBS.keys()),
        (FRESNO_RECONCILIATION_WITNESS, head, FRESNO_RECONCILIATION_ROUTING),
    ):
        raw = git(repo, "diff", "--no-renames", "--name-only", "-z", older + ".." + newer)
        if {p.decode("utf-8") for p in raw.split(b"\0") if p} != set(expected):
            return False
    if not all(git(repo, "rev-parse", head + ":" + path).decode().strip() == blob
               for path, blob in FRESNO_RECONCILIATION_BLOBS.items()):
        return False
    for ref, sha in (
        ("refs/heads/control/remote-implementation", FRESNO_RECONCILIATION_CONTROL),
        ("refs/heads/data/fresno-state-onboarding", FRESNO_RECONCILIATION_TARGET),
    ):
        if git(repo, "ls-remote", "origin", ref).decode().split() != [sha, ref]:
            return False
    return True


def route_for_paths(paths, event, *, bootstrap=False, presentation_verified=False,
                    expansion_verified=False, inherited_card_verified=False,
                    gonzaga_chronology_verified=False, fresno_reconciliation_verified=False,
                    gonzaga_acceptance_verified=False):
    paths = frozenset(paths)
    applicable = bool(paths) and (paths <= RESEARCH_PATHS or
                                  (bootstrap and paths == BOOTSTRAP_PATHS) or
                                  (presentation_verified and paths == PRESENTATION_BLOBS.keys()) or
                                  (inherited_card_verified and paths == INHERITED_CARD_REPAIR_PATHS) or
                                  (gonzaga_chronology_verified and paths ==
                                   GONZAGA_CHRONOLOGY_BLOBS.keys() | GONZAGA_CHRONOLOGY_ROUTING) or
                                  (gonzaga_acceptance_verified and paths ==
                                   GONZAGA_ACCEPTANCE_BLOBS.keys() | GONZAGA_ACCEPTANCE_ROUTING) or
                                  (fresno_reconciliation_verified and paths ==
                                   FRESNO_RECONCILIATION_BLOBS.keys() | FRESNO_RECONCILIATION_ROUTING) or
                                  (expansion_verified and paths ==
                                   EXPANSION_REPAIR_PATHS | EXPANSION_ROUTING_PATHS))
    return "DISJOINT" if event == "pull_request" and applicable else "REPLAY"


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args])


def exact_presentation_blobs(repo, head):
    return all(git(repo, "rev-parse", head + ":" + path).decode().strip() == blob
               for path, blob in PRESENTATION_BLOBS.items())


def exact_expansion_successor(repo, base, head, paths, body):
    if (base != EXPANSION_BASE or
            set(paths) != EXPANSION_REPAIR_PATHS | EXPANSION_ROUTING_PATHS):
        return False
    # Require exactly the bindings consumed by the independent expansion
    # rehearsal, not a branch-name or broad expansion-path exemption.
    for key, expected in (("EXPANSION_CANDIDATE_CONTROL_SHA", EXPANSION_CONTROL),
                          ("EXPANSION_CANDIDATE_EXPECTED_IDS", EXPANSION_IDS)):
        values = re.findall(r"(?m)^" + key + r"=([^\n]+)\s*$", body)
        if values != [expected]:
            return False
    if git(repo, "rev-list", "--parents", "-n", "1", head).decode().split() != [
            head, EXPANSION_WITNESS]:
        return False
    for older, newer, expected in (
            (base, EXPANSION_WITNESS, EXPANSION_REPAIR_PATHS),
            (EXPANSION_WITNESS, head, EXPANSION_ROUTING_PATHS)):
        raw = git(repo, "diff", "--no-renames", "--name-only", "-z", older + ".." + newer)
        if {p.decode("utf-8") for p in raw.split(b"\0") if p} != expected:
            return False
    remote_ref = "refs/heads/control/remote-implementation"
    return git(repo, "ls-remote", "origin", remote_ref).decode().split() == [
        EXPANSION_CONTROL, remote_ref]


def require(condition, message):
    if not condition:
        raise SystemExit("FAIL: " + message)


def exact_scope(repo, base, head, ref, event):
    require(event == "pull_request", "scope is PR-only")
    require(all(re.fullmatch(r"[0-9a-f]{40}", x) for x in (base, head)),
            "invalid exact PR identity")
    require(git(repo, "rev-parse", "HEAD").decode().strip() == head,
            "candidate checkout mismatch")
    # Both sides of a rename must be allowed.
    raw = git(repo, "diff", "--no-renames", "--name-only", "-z", base + "..." + head)
    paths = [p.decode("utf-8") for p in raw.split(b"\0") if p]
    # Bootstrap cannot be reused once the helper exists on protected main.
    helper_on_base = subprocess.run(
        ["git", "-C", str(repo), "cat-file", "-e",
         base + ":tools/ci_stage2_rehearsal_scope.py"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode == 0
    presentation_verified = (set(paths) == PRESENTATION_BLOBS.keys() and
                             exact_presentation_blobs(repo, head))
    route = route_for_paths(paths, event, bootstrap=not helper_on_base,
                           presentation_verified=presentation_verified,
                           inherited_card_verified=verify_inherited_card_candidate(repo, base, paths),
                           gonzaga_chronology_verified=exact_gonzaga_chronology_successor(
                               repo, base, head, paths,
                               os.environ.get("EXPANSION_CANDIDATE_PR_BODY", "")),
                           gonzaga_acceptance_verified=exact_gonzaga_acceptance_successor(
                               repo, base, head, paths,
                               os.environ.get("EXPANSION_CANDIDATE_PR_BODY", "")),
                           fresno_reconciliation_verified=exact_fresno_reconciliation_successor(
                               repo, base, head, paths,
                               os.environ.get("EXPANSION_CANDIDATE_PR_BODY", "")),
                           expansion_verified=exact_expansion_successor(
                               repo, base, head, paths,
                               os.environ.get("EXPANSION_CANDIDATE_PR_BODY", "")))
    if route == "DISJOINT":
        require(subprocess.run(["git", "-C", str(repo), "merge-base",
                               "--is-ancestor", base, head]).returncode == 0,
                "disjoint candidate not based on exact current main")
        for remote_ref, expected in (("refs/heads/main", base),
                                     ("refs/heads/" + ref, head)):
            tokens = git(repo, "ls-remote", "origin", remote_ref).decode().split()
            require(tokens == [expected, remote_ref],
                    "disjoint candidate authority moved: " + remote_ref)
        require(not git(repo, "status", "--porcelain"), "dirty candidate checkout")
    print("STAGE2_REHEARSAL_SCOPE=" + route)
    print("EXACT_SCOPE_PATHS=" + repr(sorted(paths)))
    return route


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--base", required=True)
    parser.add_argument("--head", required=True)
    parser.add_argument("--ref", required=True)
    parser.add_argument("--require-disjoint", action="store_true")
    args = parser.parse_args()
    route = exact_scope(args.repo, args.base, args.head, args.ref, "pull_request")
    if args.require_disjoint:
        require(route == "DISJOINT", "scope no longer disjoint")
    else:
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
            output.write("route=" + route + "\n")


if __name__ == "__main__":
    main()
