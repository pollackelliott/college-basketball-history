"""Positive exact-path live Stage 2 rehearsal applicability guard.

Research Stage 4 transport and dedicated CI wiring have separate regressions
and candidate proof. Unknown, mixed or empty scope retains existing rehearsal.
Explicit dispatch retains exact-checkpoint replay. No branch-name exemption.
"""
import argparse
import hashlib
import json
import os
import shutil
import tempfile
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


# This exact second topology is independently rehearsed against the original
# unapproved Gonzaga Preview. No branch-name or general post-seal exemption.
GONZAGA_INHERITED_CARD_PATHS = frozenset({
    "tools/inherited_card_projection.py",
    "tests/test_expansion_inherited_card_projection.py",
    "tools/ci_stage2_rehearsal_scope.py",
    "tests/test_ci_rehearsal_scope_and_binding.py",
    "docs/card-presentation-corrections.md",
})
GONZAGA_INHERITED_CARD_BASE = "48b09fb01543638f66e898663d2b114b140a4d6b"
GONZAGA_INHERITED_CARD_CONTROL = "10c41a0e6f7ddc329c05b07ef5325523b8383d2f"
GONZAGA_INHERITED_CARD_TARGET = "16d13f886843e72c771e884a572be368c1276248"


def verify_inherited_card_candidate(repo, base, paths):
    if base == INHERITED_CARD_BASE and set(paths) == INHERITED_CARD_REPAIR_PATHS:
        bindings = (("refs/heads/control/remote-implementation", INHERITED_CARD_CONTROL),
                    ("refs/heads/data/san-diego-state-onboarding", INHERITED_CARD_TARGET))
    elif base == GONZAGA_INHERITED_CARD_BASE and set(paths) == GONZAGA_INHERITED_CARD_PATHS:
        bindings = (("refs/heads/control/remote-implementation", GONZAGA_INHERITED_CARD_CONTROL),
                    ("refs/heads/data/gonzaga-onboarding", GONZAGA_INHERITED_CARD_TARGET))
    else:
        return False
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


# Exact one-use Gonzaga Stage 6 successor digest repair, independently verified
# by run 48915516357. Exact witness, proof and isolated candidate request are
# bound; no ordinary Stage 2 or historical authority is granted.
GONZAGA_ACCEPTANCE_BASE = "f0388f9544e53dd13fd97d1c860814143a486931"
GONZAGA_ACCEPTANCE_WITNESS = "5c03a5b72b5832c15b5623f3fb3a3e1f5b5e7aec"
GONZAGA_ACCEPTANCE_PROOF = "48915516357:3943a04da265f23e769310867b68654053d94be9:d3ca405a9e9c21e843eb934f2f339184d2684b1890d740a0b7eb682b6442c1b2"
GONZAGA_ACCEPTANCE_REFRESH_REQUEST = "3943a04da265f23e769310867b68654053d94be9"
GONZAGA_ACCEPTANCE_BLOBS = {
    "tools/onboarding_hardening.py": "af46aaada62b965585c4f1e6eef65e0ba0e278de",
    "tests/test_gonzaga_stage4_acceptance_compatibility.py": "87858c4924fde785437e70f07ac13ac2cb48af10",
    ".github/workflows/research-checkpoint-directory-transport.yml": "5d335c6093298859f27db3016078b88abb3a97ce",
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


# One exact pre-Integration repair witness, independently reproduced by
# Actions run 49024656954 (artifact 16638332065, result SHA-256
# 2e6d7b8484e7e82adfb16a8b114a4f1144e42d8b9d9d532dc15fb970ad654546).
# The unchanged Stage 1 workflow must repeat its exact replay on the successor.
# This route grants no identity disposition, Stage 2 or Phase 0 authority.
GONZAGA_STARTUP_BASE = "3b21c427e6574255dcb3c2e08fe5953a473f9226"
GONZAGA_STARTUP_WITNESS = "0b0c4c5c1a26e24d4c764d7d18b65e20411bef3c"
GONZAGA_STARTUP_TREE = "9ee1f9b9ea4d18de22cb93b65b85743b6c1eb94c"
GONZAGA_STARTUP_CONTROL = "868c540162b7fa50228d8931466ef8b3644df7ff"
GONZAGA_STARTUP_TARGET = "f124b9098c68d53127dc7671bb9eb0604dd20b0b"
GONZAGA_STARTUP_IDS = "CBBG-0173767,CBBG-0174393,CBBG-0174422"
GONZAGA_STARTUP_DISTINCT_IDS = "GONZAGA-EXP-OSU-012"
GONZAGA_STARTUP_BLOBS = {
    "tests/test_expansion_implementation_stage1.py": "8bd264de46b570d051e5debc5d93a96b69ef4e3e",
    "tests/test_expansion_inherited_canonical_authority.py": "38fad3829f81e67b6ca896a4f3176f71eaf1d947",
    "tools/expansion_implementation_stage1.py": "9f55ff38ed1aa56cc05d4691b609618770b19790",
    "tools/rehearse_expansion_candidate_runtime.py": "fd41a2afb7b0bd1131e8786723691df56525772c",
}
GONZAGA_STARTUP_ROUTING = frozenset({
    "tools/ci_stage2_rehearsal_scope.py",
    "tests/test_ci_rehearsal_scope_and_binding.py",
})


def exact_gonzaga_startup_successor(repo, base, head, paths, body):
    if (base != GONZAGA_STARTUP_BASE or
            set(paths) != GONZAGA_STARTUP_BLOBS.keys() | GONZAGA_STARTUP_ROUTING):
        return False
    for key, expected in (
        ("EXPANSION_CANDIDATE_CONTROL_SHA", GONZAGA_STARTUP_CONTROL),
        ("EXPANSION_CANDIDATE_EXPECTED_IDS", GONZAGA_STARTUP_IDS),
        ("EXPANSION_CANDIDATE_MAIN_SHA", GONZAGA_STARTUP_BASE),
        ("EXPANSION_CANDIDATE_EXPECTED_DISTINCT_IDS", GONZAGA_STARTUP_DISTINCT_IDS),
    ):
        if re.findall(r"(?m)^" + key + r"=([^\n]+)\s*$", body) != [expected]:
            return False
    if git(repo, "rev-list", "--parents", "-n", "1", head).decode().split() != [
            head, GONZAGA_STARTUP_WITNESS]:
        return False
    if git(repo, "rev-list", "--parents", "-n", "1", GONZAGA_STARTUP_WITNESS).decode().split() != [
            GONZAGA_STARTUP_WITNESS, base]:
        return False
    if git(repo, "rev-parse", GONZAGA_STARTUP_WITNESS + "^{tree}").decode().strip() != GONZAGA_STARTUP_TREE:
        return False
    for older, newer, expected in (
        (base, GONZAGA_STARTUP_WITNESS, GONZAGA_STARTUP_BLOBS.keys()),
        (GONZAGA_STARTUP_WITNESS, head, GONZAGA_STARTUP_ROUTING),
    ):
        raw = git(repo, "diff", "--no-renames", "--name-only", "-z", older + ".." + newer)
        if {p.decode("utf-8") for p in raw.split(b"\0") if p} != set(expected):
            return False
    if not all(git(repo, "rev-parse", head + ":" + path).decode().strip() == blob
               for path, blob in GONZAGA_STARTUP_BLOBS.items()):
        return False
    for ref, sha in (
        ("refs/heads/control/remote-implementation", GONZAGA_STARTUP_CONTROL),
        ("refs/heads/data/gonzaga-onboarding", GONZAGA_STARTUP_TARGET),
    ):
        if git(repo, "ls-remote", "origin", ref).decode().split() != [sha, ref]:
            return False
    return True


# One-use Stage 7 witness. The exact refreshed Gonzaga Freeze was reproduced
# byte-for-byte and separately verified against genuine current-main Git objects.
# Normal full-suite/conformance validation remains mandatory. A completed
# Production proof has no live Stage 2 checkpoint to replay.
GONZAGA_FREEZE_BASE = "0d834e4e8105e4908e15f49c99eb3ef6a5092783"
GONZAGA_FREEZE_WITNESS = "d600ee9da033bf0f58eb76177813a6912773714c"
GONZAGA_FREEZE_CONTROL = "d62a26bff26edd5fdfc96106ecd9d86e1196034e"
GONZAGA_FREEZE_PROOF = "41b8473642167a5f896b3e7a75f9b518d0646b8f"
GONZAGA_FREEZE_PROOF_REF = "refs/heads/research/gonzaga-stage7-freeze-proof-0130"
GONZAGA_FREEZE_BLOBS = {
    "tools/all_history_expansion_freeze.py": "bb3c59148af72809f14ca39a17171827895f7f30",
    "tests/test_all_history_expansion_freeze.py": "40b7f28b8047a8a9e991248bb98098d4a2762533",
}
GONZAGA_FREEZE_ROUTING = frozenset({
    "tools/ci_stage2_rehearsal_scope.py", "tests/test_ci_rehearsal_scope_and_binding.py",
})


def exact_gonzaga_freeze_successor(repo, base, head, paths):
    if (base != GONZAGA_FREEZE_BASE or
            set(paths) != GONZAGA_FREEZE_BLOBS.keys() | GONZAGA_FREEZE_ROUTING):
        return False
    if git(repo, "rev-list", "--parents", "-n", "1", head).decode().split() != [
            head, GONZAGA_FREEZE_WITNESS]:
        return False
    for older, newer, expected in (
            (base, GONZAGA_FREEZE_WITNESS, GONZAGA_FREEZE_BLOBS.keys()),
            (GONZAGA_FREEZE_WITNESS, head, GONZAGA_FREEZE_ROUTING)):
        raw = git(repo, "diff", "--no-renames", "--name-only", "-z", older + ".." + newer)
        if {p.decode("utf-8") for p in raw.split(b"\0") if p} != set(expected):
            return False
    if not all(git(repo, "rev-parse", head + ":" + path).decode().strip() == blob
               for path, blob in GONZAGA_FREEZE_BLOBS.items()):
        return False
    for ref, sha in (("refs/heads/control/remote-implementation", GONZAGA_FREEZE_CONTROL),
                     (GONZAGA_FREEZE_PROOF_REF, GONZAGA_FREEZE_PROOF)):
        if git(repo, "ls-remote", "origin", ref).decode().split() != [sha, ref]:
            return False
    return True


# Exact independently verified remote Stage 7 runner witness (run 49373574596).
# Only the immediate CI-routing successor can use this applicability proof.
# No control-ref dependency: the witnessed operation is Research-only and
# never consumes an Implementation checkpoint or writes basketball data.
REMOTE_FREEZE_BASE = "a2949c1b258b3a3fb3f59809c926265a90f90c30"
REMOTE_FREEZE_WITNESS = "8f8e17098ba3fd7604da6b8e51d2850f44711c4c"
REMOTE_FREEZE_PROOF_REF = "refs/heads/research/texas-state-stage7-proof-0071"
REMOTE_FREEZE_PROOF = "df4f403aebcc3e959da1f51ac1e86a2955f8bedb"
REMOTE_FREEZE_REQUEST_REF = "refs/heads/research/checkpoint-transport-requests/stage7/candidate-validation"
REMOTE_FREEZE_REQUEST = "07d629968cbaa73ae25e1e9e476aea37ad9db847"
REMOTE_FREEZE_BLOBS = {
    "tools/research_stage7_runner.py": "855333e96a3b6f789016602db2f14aef8c931bfb",
    "tests/test_research_stage7_runner.py": "3d185931bf1f887aefc6044185c7063bd37bd85e",
    ".github/workflows/research-checkpoint-directory-transport.yml": "950701d138837ce280cd71629c75223ab3c47802",
    "docs/research-portable-execution.md": "bdc82fbf3f95f2f93e700a62a914a22a8c5ac221",
}
REMOTE_FREEZE_ROUTING = frozenset({
    "tools/ci_stage2_rehearsal_scope.py", "tests/test_ci_rehearsal_scope_and_binding.py",
})


def exact_remote_freeze_successor(repo, base, head, paths):
    if (base != REMOTE_FREEZE_BASE or
            set(paths) != REMOTE_FREEZE_BLOBS.keys() | REMOTE_FREEZE_ROUTING):
        return False
    for child, parent in ((head, REMOTE_FREEZE_WITNESS),
                          (REMOTE_FREEZE_WITNESS, base)):
        if git(repo, "rev-list", "--parents", "-n", "1", child).decode().split() != [child, parent]:
            return False
    for older, newer, expected in (
            (base, REMOTE_FREEZE_WITNESS, REMOTE_FREEZE_BLOBS.keys()),
            (REMOTE_FREEZE_WITNESS, head, REMOTE_FREEZE_ROUTING)):
        raw = git(repo, "diff", "--no-renames", "--name-only", "-z", older + ".." + newer)
        if {p.decode("utf-8") for p in raw.split(b"\0") if p} != set(expected):
            return False
    if not all(git(repo, "rev-parse", head + ":" + path).decode().strip() == blob
               for path, blob in REMOTE_FREEZE_BLOBS.items()):
        return False
    for ref, sha in ((REMOTE_FREEZE_PROOF_REF, REMOTE_FREEZE_PROOF),
                     (REMOTE_FREEZE_REQUEST_REF, REMOTE_FREEZE_REQUEST)):
        if git(repo, "ls-remote", "origin", ref).decode().split() != [sha, ref]:
            return False
    return True


# One-use exact Stage 7 independence witness: run 49410684293 independently
# reproduced the accepted Boise Freeze byte-for-byte (254 supplemental games).
# Only the unchanged four-file repair plus this exact routing successor qualifies.
STAGE7_INDEPENDENCE_BASE = "f4fe5cb61243862eadbd8c761a538dd88dae4049"
STAGE7_INDEPENDENCE_WITNESS = "95f75e71799943f4db69dbca59fbe9d587286d84"
STAGE7_INDEPENDENCE_PROOF_REF = "refs/heads/research/stage7-independence-proof-834"
STAGE7_INDEPENDENCE_PROOF = "8eed5bdc2aa31f279d62dee8a02de98cd6027247"
STAGE7_INDEPENDENCE_REQUEST_REF = (
    "refs/heads/research/checkpoint-transport-requests/stage7/candidate/boise-state/"
    "95f75e71799943f4db69dbca59fbe9d587286d84/"
    "c30f86ff452c74a555dfcf824fe3716f9210885d3f18b2564124fce9cefb3e90"
)
STAGE7_INDEPENDENCE_REQUEST = "4be23410390e44a8e7745ff137ba6c087f55939f"
STAGE7_INDEPENDENCE_BLOBS = {
    "tools/research_stage7_runner.py": "40a8a7bfe1be7875b56450e5bdd6823ae2e99be4",
    "tests/test_research_stage7_runner.py": "d0aa59bf76f00bb5dfbdd270a571240d3b01a61b",
    ".github/workflows/research-checkpoint-directory-transport.yml": "3705493747368d98b0592b9bf3e6839ec9b3033e",
    "docs/research-portable-execution.md": "4225770f102d37893010f6f4d1e579b6979c30a0",
}


def exact_stage7_independence_successor(repo, base, head, paths):
    if (base != STAGE7_INDEPENDENCE_BASE or
            set(paths) != STAGE7_INDEPENDENCE_BLOBS.keys() | REMOTE_FREEZE_ROUTING):
        return False
    for child, parent in ((head, STAGE7_INDEPENDENCE_WITNESS),
                          (STAGE7_INDEPENDENCE_WITNESS, base)):
        if git(repo, "rev-list", "--parents", "-n", "1", child).decode().split() != [child, parent]:
            return False
    for older, newer, expected in (
            (base, STAGE7_INDEPENDENCE_WITNESS, STAGE7_INDEPENDENCE_BLOBS.keys()),
            (STAGE7_INDEPENDENCE_WITNESS, head, REMOTE_FREEZE_ROUTING)):
        raw = git(repo, "diff", "--no-renames", "--name-only", "-z", older + ".." + newer)
        if {p.decode("utf-8") for p in raw.split(b"\0") if p} != set(expected):
            return False
    if not all(git(repo, "rev-parse", head + ":" + path).decode().strip() == blob
               for path, blob in STAGE7_INDEPENDENCE_BLOBS.items()):
        return False
    for ref, sha in ((STAGE7_INDEPENDENCE_PROOF_REF, STAGE7_INDEPENDENCE_PROOF),
                     (STAGE7_INDEPENDENCE_REQUEST_REF, STAGE7_INDEPENDENCE_REQUEST)):
        if git(repo, "ls-remote", "origin", ref).decode().split() != [sha, ref]:
            return False
    return True


def route_for_paths(paths, event, *, bootstrap=False, presentation_verified=False,
                    expansion_verified=False, inherited_card_verified=False,
                    gonzaga_chronology_verified=False, fresno_reconciliation_verified=False,
                    gonzaga_acceptance_verified=False, gonzaga_freeze_verified=False,
                    gonzaga_startup_verified=False, remote_freeze_verified=False):
    paths = frozenset(paths)
    applicable = bool(paths) and (paths <= RESEARCH_PATHS or
                                  (bootstrap and paths == BOOTSTRAP_PATHS) or
                                  (presentation_verified and paths == PRESENTATION_BLOBS.keys()) or
                                  (inherited_card_verified and paths in
                                   (INHERITED_CARD_REPAIR_PATHS, GONZAGA_INHERITED_CARD_PATHS)) or
                                  (gonzaga_chronology_verified and paths ==
                                   GONZAGA_CHRONOLOGY_BLOBS.keys() | GONZAGA_CHRONOLOGY_ROUTING) or
                                  (remote_freeze_verified and paths ==
                                   REMOTE_FREEZE_BLOBS.keys() | REMOTE_FREEZE_ROUTING) or
                                  (gonzaga_freeze_verified and paths ==
                                   GONZAGA_FREEZE_BLOBS.keys() | GONZAGA_FREEZE_ROUTING) or
                                  (gonzaga_acceptance_verified and paths ==
                                   GONZAGA_ACCEPTANCE_BLOBS.keys() | GONZAGA_ACCEPTANCE_ROUTING) or
                                  (fresno_reconciliation_verified and paths ==
                                   FRESNO_RECONCILIATION_BLOBS.keys() | FRESNO_RECONCILIATION_ROUTING) or
                                  (gonzaga_startup_verified and paths ==
                                   GONZAGA_STARTUP_BLOBS.keys() | GONZAGA_STARTUP_ROUTING) or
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


# This exact pre-Integration venue/coverage repair family has its own
# required exact-Freeze candidate replay. Stage 2 has no proposal to
# rehearse before guarded Phase 0. Mixed paths and unbound authority
# retain the ordinary Stage 2 route.
PREINTEGRATION_VENUE_COVERAGE_PATHS = frozenset([
    ".github/workflows/all-history-expansion-stage1-validation.yml",
    "tests/test_all_history_expansion_venue_guard.py",
    "tests/test_ci_rehearsal_scope_and_binding.py",
    "tests/test_expansion_distinct_venue_registration.py",
    "tests/test_research_uncertain_inception_coverage.py",
    "tools/all_history_expansion_venue_guard.py",
    "tools/build_site_data.py",
    "tools/ci_stage2_rehearsal_scope.py",
    "tools/expansion_distinct_venue_registration.py",
    "tools/rehearse_expansion_candidate_runtime.py",
    "tools/remote_implementation_expansion_phase0.py",
    "tools/research_uncertain_inception_coverage.py",
    "tools/validate_data.py",
    "tools/stage_research_portfolio.py",
    "tools/venue_reference.py"
])


def exact_preintegration_venue_coverage_scope(repo, base, paths, body):
    if set(paths) != PREINTEGRATION_VENUE_COVERAGE_PATHS:
        return False
    bindings = {}
    for key, pattern in (
        ("CONTROL_SHA", "[0-9a-f]{40}"), ("MAIN_SHA", "[0-9a-f]{40}"),
        ("EXPECTED_IDS", "NONE"), ("VENUE_COMMIT", "[0-9a-f]{40}"),
        ("VENUE_PATH", "[A-Za-z0-9_./-]+"), ("VENUE_BLOB", "[0-9a-f]{40}"),
        ("VENUE_SHA256", "[0-9a-f]{64}"),
    ):
        matches = re.findall(r"(?m)^EXPANSION_CANDIDATE_" + key + r"=(" + pattern + r")\s*$", body)
        if len(matches) != 1:
            return False
        bindings[key] = matches[0]
    if (bindings["MAIN_SHA"] != base
            or not bindings["VENUE_PATH"].startswith(".remote-implementation/")
            or ".." in bindings["VENUE_PATH"]):
        return False
    control = bindings["CONTROL_SHA"]
    ref = "refs/heads/control/remote-implementation"
    if git(repo, "ls-remote", "origin", ref).decode().split() != [control, ref]:
        return False
    try:
        import json
        import hashlib
        git(repo, "fetch", "--no-tags", "origin", control)
        state = json.loads(git(repo, "show", control + ":.remote-implementation/control-state.json"))
        intent = json.loads(git(repo, "show", control + ":.remote-implementation/expansion-startup.json"))
        venue = bindings["VENUE_COMMIT"]
        path = bindings["VENUE_PATH"]
        git(repo, "fetch", "--no-tags", "origin", venue)
        if git(repo, "rev-parse", venue + ":" + path).decode().strip() != bindings["VENUE_BLOB"]:
            return False
        raw = git(repo, "show", venue + ":" + path)
        if hashlib.sha256(raw).hexdigest() != bindings["VENUE_SHA256"]:
            return False
        sidecar = json.loads(raw)
    except (subprocess.CalledProcessError, ValueError):
        return False
    return (state.get("lifecycle_state") == "IDLE"
            and state.get("transaction_state") == "COMPLETE"
            and state.get("recovery_required") is False
            and intent.get("expected_protected_main_sha") == base
            and (intent.get("owner_correction") or {}).get("authority_kind")
                == "CONTROL_CENTER_OWNER_APPROVED_EXPANSION_IDENTITY_DISPOSITIONS_V1"
            and sidecar.get("school_key") == intent.get("school_key")
            and sidecar.get("expected_research_zip_sha256") == intent.get("research_freeze_sha256")
            and not intent.get("venue_reconciliation"))


# Exact pre-Integration Tulsa Stage 3A-2 chronology repair, independently
# rehearsed in immutable checkpoint 0029. This is not a general chronology
# exemption. The original tool/test blobs must be unchanged, on the refreshed
# protected base, and the owner-bound Research witness must authenticate.
# The replacement validation executes the actual chronology regressions in CI;
# the ordinary full tooling suite and known-good conformance remain required.
TULSA_INTERIM_BASE = "d5afefb96b150297b1be99c1a92017e26960e25e"
TULSA_INTERIM_PROOF = "d45009f7acca50cafbb79c35c111ef0b3a30415e"
TULSA_INTERIM_PROOF_PATH = "research/tulsa/stage3a2-candidate-rehearsal-checkpoint-0029.json"
TULSA_INTERIM_PROOF_BLOB = "8de96f0c8d28f7beb4e103e93002a05b72f7538e"
TULSA_INTERIM_BLOBS = {
    "tools/home_chronology_contract.py": "b74a249ebebd33c132ab59f8859eb762ce88cb3a",
    "tests/test_home_chronology_contract.py": "9736078410050cfa863a24147057c5de1dd41284",
}
TULSA_INTERIM_ROUTING = frozenset({
    "tools/ci_stage2_rehearsal_scope.py",
    "tests/test_ci_rehearsal_scope_and_binding.py",
})


def exact_tulsa_interim_scope(repo, base, head, paths):
    if (base != TULSA_INTERIM_BASE
            or set(paths) != TULSA_INTERIM_BLOBS.keys() | TULSA_INTERIM_ROUTING):
        return False
    if not all(git(repo, "rev-parse", head + ":" + path).decode().strip() == blob
               for path, blob in TULSA_INTERIM_BLOBS.items()):
        return False
    try:
        git(repo, "fetch", "--no-tags", "origin", TULSA_INTERIM_PROOF)
        if git(repo, "rev-parse", TULSA_INTERIM_PROOF + ":" + TULSA_INTERIM_PROOF_PATH
               ).decode().strip() != TULSA_INTERIM_PROOF_BLOB:
            return False
    except subprocess.CalledProcessError:
        return False
    # This Research-stage proof does not depend on a mutable Implementation
    # control ref or an unrelated live proposal. Run the exact witness tests,
    # including overlap/evidence rejection, on the candidate checkout.
    subprocess.run(["python", str((repo / "tests/test_home_chronology_contract.py").resolve()), "-v"],
                   cwd=repo, check=True)
    return True


# Exact pre-Integration Wichita State Stage 3A-2 repair. The immutable
# 0055 checkpoint binds the accepted card and historical ledger. The
# exact three candidate blobs must pass the actual checkpoint-derived
# chronology and desktop/mobile renderer tests, not an unrelated live
# Implementation proposal. Unknown or mixed paths retain ordinary replay.
WICHITA_DOCUMENTED_BASE = "a6067612055de89be007bb9ac1fafd6f0d0cf135"
WICHITA_DOCUMENTED_PROOF = "513f0c341d242076025afb6145e196b9bc023055"
WICHITA_DOCUMENTED_PROOF_PATH = "research/wichita-state/stage3a2-working-checkpoint-0055.json"
WICHITA_DOCUMENTED_PROOF_BLOB = "6a5394e2e6fd86f1dbcce0169e2e6a2325bf5aaf"
WICHITA_DOCUMENTED_BLOBS = {
    "tools/home_chronology_contract.py": "b75bd1e9b42b37f96438f47a206560f711ab3d40",
    "tests/test_home_chronology_contract.py": "48e5931f072565decdac4593b1fcbf0ab571cfee",
    "site/index.html": "0cc21497b8dcf31f5c02dd86ef540fea575558f5",
}
WICHITA_DOCUMENTED_ROUTING = frozenset({
    "tools/ci_stage2_rehearsal_scope.py",
    "tests/test_ci_rehearsal_scope_and_binding.py",
})


def exact_wichita_documented_scope(repo, base, head, paths):
    if (base != WICHITA_DOCUMENTED_BASE
            or set(paths) != WICHITA_DOCUMENTED_BLOBS.keys() | WICHITA_DOCUMENTED_ROUTING):
        return False
    try:
        if not all(git(repo, "rev-parse", head + ":" + path).decode().strip() == blob
                   for path, blob in WICHITA_DOCUMENTED_BLOBS.items()):
            return False
        git(repo, "fetch", "--no-tags", "origin", WICHITA_DOCUMENTED_PROOF)
        if git(repo, "rev-parse", WICHITA_DOCUMENTED_PROOF + ":" + WICHITA_DOCUMENTED_PROOF_PATH
               ).decode().strip() != WICHITA_DOCUMENTED_PROOF_BLOB:
            return False
    except subprocess.CalledProcessError:
        return False
    subprocess.run(["python", str((repo / "tests/test_home_chronology_contract.py").resolve()), "-v"],
                   cwd=repo, check=True)
    return True


# Initial Research-independence infrastructure delivery only. All 15 original
# blobs are bound to the exact validated predecessor. This is a CI applicability
# decision, NOT operational acceptance or permission to merge the draft.
RESEARCH_DELIVERY_BASE = "be16960c916c19df5bbd5550c6fc684cddaac6b6"
RESEARCH_DELIVERY_WITNESS = "0cc35fcb4f7e39838ed37d0cd3638e5629ec7a83"
RESEARCH_DELIVERY_BLOBS = {
    ".github/workflows/research-repair-certification.yml": "ed6ea87091541eb31d5bd6d28a123dbe8a307e5f",
    ".github/workflows/research-repair-freeze-recovery.yml": "0370f8bd7f91c0ff9efc8bfc65d581f13f3cd0ca",
    ".github/workflows/research-repair-regression.yml": "c196dd154888db8c3629a4327872baee1709c59a",
    "docs/research-portable-execution.md": "6f79c0fa590d184a30b79324411548231f2a5d03",
    "docs/research-repair-independence.md": "58dbcd4d49743526edc3e51e21d0cf184e952650",
    "tests/test_research_freeze_acceptance_replay.py": "0e280920e126425081cdc208778a808b09051224",
    "tests/test_research_repair_certification.py": "8b76b57f44de08cba29598a0c5682f8c4fc1c1ca",
    "tests/test_research_repair_freeze_packet.py": "bd9700cc0227c1bbe3564587447e10591db5eeb9",
    "tests/test_research_repair_freeze_recovery.py": "7de3d7ebdab52e218d0cd603e2fb2a7d5ee36c45",
    "tests/test_research_repair_scope.py": "b89a0595c7b5907f49244a223d23a9d015582979",
    "tools/research_freeze_acceptance_replay.py": "1805a8100e3636a164b1975f2e5cdcac65a28c58",
    "tools/research_repair_certification.py": "1b7d33693503abdfd25c37f53c7f805803614a12",
    "tools/research_repair_freeze_packet.py": "2f88ffc311fab088d8a64bb7e2be6a859b3224e6",
    "tools/research_repair_freeze_recovery.py": "2afd8ec30075ed0909ac42679dec4f1b6f1d6099",
    "tools/research_repair_scope.py": "fc381011ae11b1dbb1ac8f2bb88a8caf73ec566f",
}
RESEARCH_DELIVERY_ROUTING = frozenset({
    "tools/ci_stage2_rehearsal_scope.py",
    "tests/test_ci_rehearsal_scope_and_binding.py",
})


def exact_research_delivery_scope(repo, base, head, paths):
    if (base != RESEARCH_DELIVERY_BASE or
            set(paths) != RESEARCH_DELIVERY_BLOBS.keys() | RESEARCH_DELIVERY_ROUTING):
        return False
    try:
        for commit, parent in ((head, RESEARCH_DELIVERY_WITNESS),
                               (RESEARCH_DELIVERY_WITNESS, base)):
            if git(repo, "rev-list", "--parents", "-n", "1", commit).decode().split() != [
                    commit, parent]:
                return False
        for older, newer, expected in (
                (base, RESEARCH_DELIVERY_WITNESS, RESEARCH_DELIVERY_BLOBS.keys()),
                (RESEARCH_DELIVERY_WITNESS, head, RESEARCH_DELIVERY_ROUTING)):
            raw = git(repo, "diff", "--no-renames", "--name-only", "-z", older + ".." + newer)
            if {p.decode("utf-8") for p in raw.split(b"\0") if p} != set(expected):
                return False
        if not all(git(repo, "rev-parse", head + ":" + path).decode().strip() == oid
                   for path, oid in RESEARCH_DELIVERY_BLOBS.items()):
            return False
    except subprocess.CalledProcessError:
        return False
    # The independent full regression and conformance workflows remain
    # required. Repeat the exact new Research regression suites here rather
    # than attempting a nonexistent live Stage 2 proposal.
    env = {**os.environ, "PYTHONPATH": str((repo / "tools").resolve())}
    for pattern in ("test_research_repair_*.py", "test_research_freeze_acceptance_replay.py"):
        subprocess.run(["python", "-m", "unittest", "discover", "-s", "tests", "-p", pattern, "-v"],
                       cwd=repo, env=env, check=True)
    return True


# One-use installation-only successor after independently verified Production.
# Exact refreshed witness retains all 15 payload blobs; only these two routing
# files may change. No general exemption for idle state or tooling branches.
RESEARCH_INSTALLATION_BASE = "60cfc6566c527ae5b470a1b9851ca93ff5c85dc0"
RESEARCH_INSTALLATION_WITNESS = "d5dd3fb06e3d5cc4dfc5ca7d87123e5c71bd098d"
RESEARCH_INSTALLATION_TREE = "b03cb04a8b4b91864ab87bc701a8663c139b2bd1"
RESEARCH_INSTALLATION_CONTROL = "c34f8b1780c2c42c83ef54b71b466fabdc210519"
RESEARCH_INSTALLATION_CONTROL_REF = "refs/heads/control/remote-implementation"


def exact_research_installation_scope(repo, base, head, paths):
    witness = RESEARCH_INSTALLATION_WITNESS
    payload = set(RESEARCH_DELIVERY_BLOBS)
    routing = set(RESEARCH_DELIVERY_ROUTING)
    if base != RESEARCH_INSTALLATION_BASE or set(paths) != payload | routing:
        return False
    def control_fixed():
        return git(repo, "ls-remote", "origin", RESEARCH_INSTALLATION_CONTROL_REF).decode().split() == [
            RESEARCH_INSTALLATION_CONTROL, RESEARCH_INSTALLATION_CONTROL_REF]
    try:
        if not control_fixed():
            return False
        if git(repo, "rev-list", "--parents", "-n", "1", head).decode().split() != [head, witness]:
            return False
        if git(repo, "rev-list", "--parents", "-n", "1", witness).decode().split() != [
                witness, "139e208f189e5966f371e8bf9283956c58a8a272", base]:
            return False
        if git(repo, "rev-parse", witness + "^{tree}").decode().strip() != RESEARCH_INSTALLATION_TREE:
            return False
        raw = git(repo, "diff", "--no-renames", "--name-only", "-z", witness + ".." + head)
        if {p.decode("utf-8") for p in raw.split(b"\0") if p} != routing:
            return False
        for path in payload:
            if git(repo, "rev-parse", head + ":" + path) != git(repo, "rev-parse", witness + ":" + path):
                return False
    except subprocess.CalledProcessError:
        return False
    # The witness is the exact installation candidate with four required checks
    # passed, including Research certification regression. The remaining live
    # rehearsal could not select authority after completed Production. Run the
    # dedicated Research suites on the exact successor; no live authority.
    env = {**os.environ, "PYTHONPATH": str((repo / "tools").resolve())}
    for pattern in ("test_research_repair_*.py", "test_research_freeze_acceptance_replay.py"):
        subprocess.run(["python", "-m", "unittest", "discover", "-s", "tests", "-p", pattern, "-v"],
                       cwd=repo, env=env, check=True)
    require(control_fixed(), "installation maintenance control moved during proof")
    return True



# Exact Tulane Stage 3A-2 compatibility repair; independent checkpoint
# evidence and actual candidate CSV regression replace an inapplicable live
# Implementation census. Other scopes retain ordinary replay.
TULANE_CHRONOLOGY_BASE = "7d4563e4a4ca80602b9973414e7006618c2017ff"
TULANE_CHRONOLOGY_WITNESS = "a5f9ab51e5768f6e0ce1f681ff2e93673d9e39cd"
TULANE_CHRONOLOGY_PROOF = "b13a6ee519e8f3f08accfe420503c2212f853136"
TULANE_CHRONOLOGY_PROOF_PATH = "research/tulane/stage3a2-working-checkpoint-0059.json"
TULANE_CHRONOLOGY_PROOF_BLOB = "c6575121d2f60df1dc19f0eb8161d94e1c9684bc"
TULANE_CHRONOLOGY_BLOBS = {
    "tools/home_chronology_contract.py": "3957942b9f2b2638e2312edf949c0d3295602445",
    "tests/test_home_chronology_contract.py": "60ad9791ad90522663c9ebc19eb78e4067362bdd",
}
TULANE_CHRONOLOGY_ROUTING = frozenset({
    "tools/ci_stage2_rehearsal_scope.py",
    "tests/test_tulane_chronology_ci_scope.py",
})


def exact_tulane_chronology_scope(repo, base, head, paths):
    if (base != TULANE_CHRONOLOGY_BASE
            or set(paths) != TULANE_CHRONOLOGY_BLOBS.keys() | TULANE_CHRONOLOGY_ROUTING):
        return False
    try:
        if git(repo, "rev-list", "--parents", "-n", "1", head).decode().split() != [
                head, TULANE_CHRONOLOGY_WITNESS]:
            return False
        if git(repo, "rev-list", "--parents", "-n", "1", TULANE_CHRONOLOGY_WITNESS).decode().split() != [
                TULANE_CHRONOLOGY_WITNESS, "dbe04cbb2f17ef2185ebe3307398f8af5dbc6ceb", base]:
            return False
        for older, newer, expected in (
                (base, TULANE_CHRONOLOGY_WITNESS, TULANE_CHRONOLOGY_BLOBS.keys()),
                (TULANE_CHRONOLOGY_WITNESS, head, TULANE_CHRONOLOGY_ROUTING)):
            raw = git(repo, "diff", "--no-renames", "--name-only", "-z", older + ".." + newer)
            if {p.decode("utf-8") for p in raw.split(b"\0") if p} != set(expected):
                return False
        if not all(git(repo, "rev-parse", head + ":" + path).decode().strip() == oid
                   for path, oid in TULANE_CHRONOLOGY_BLOBS.items()):
            return False
        git(repo, "fetch", "--no-tags", "origin", TULANE_CHRONOLOGY_PROOF)
        if git(repo, "rev-parse", TULANE_CHRONOLOGY_PROOF + ":" + TULANE_CHRONOLOGY_PROOF_PATH
               ).decode().strip() != TULANE_CHRONOLOGY_PROOF_BLOB:
            return False
    except subprocess.CalledProcessError:
        return False
    for test in ("test_home_chronology_contract.py", "test_tulane_chronology_ci_scope.py"):
        subprocess.run(["python", str((repo / "tests" / test).resolve()), "-v"],
                       cwd=repo, check=True)
    return True



# One exact post-seal scope-widening successor, not a live Stage 2 repair.
# The reviewed widening payload and workflow are immutable; only the CI
# applicability correction and its regression may differ from that witness.
# The final disjoint check MUST run the actual-data proof on the successor.
TULANE_WIDENING_BASE = "1ee48f7ddbec3867633cc6a168ffe3172edf0d8e"
TULANE_WIDENING_WITNESS = "7895ccc9bdfe68ba376c1dd402449db8a02e1a17"
TULANE_WIDENING_TREE = "53ce08fbb5577754ba6aad0a2b9506a931fd548e"
TULANE_WIDENING_CONTROL = "2ba95012f6973c2091cd113d31c28275b534c7ba"
TULANE_WIDENING_TARGET = "82f223a6a2bf65d3aabb3f37bf77261f125ec0f7"
TULANE_WIDENING_SPEC_COMMIT = "9796fd316c3d6adfb811745fb2d0ac77241a5f56"
TULANE_WIDENING_SPEC_PATH = ".remote-implementation/drafts/tulane/scope-supersession-spec-1150.json"
TULANE_WIDENING_SPEC_SHA = "681aaf558651590019b60448cbb0b1afd5c1b77b0707e1e39fe068d73e0cee0c"
TULANE_WIDENING_CONTROL_SHA = "a4c2b77061b2a2d0a0b5e1fd24c57433a130facc4cd924de226a5bd614c43d57"
TULANE_WIDENING_BLOBS = {
    ".github/workflows/postseal-scope-widening-candidate.yml": "563f0695eea3a6f9c11f5cc6754e693893f2c713",
    "docs/remote-implementation-runner.md": "ae250aa3e73bb8821460662d8cc295e2d52b6ea2",
    "site/index.html": "765d03db3e40061e2e83ba7b11dc4c24c5d913d9",
    "tests/test_grouped_conference_card.py": "ed1366ab40dae870a27622205534e5021a0b3c67",
    "tests/test_home_chronology_sealed_archive.py": "143915c7df2fbdca6753bbfb4a347bd82bac9318",
    "tests/test_postseal_full_site_audit.py": "dc315b60f1a54d7a55576ce014a4759dce119830",
    "tests/test_postseal_scope_widening.py": "6ba793e70b91090a4f17eb4ce7789aed803456e4",
    "tests/test_postseal_scope_widening_authority.py": "62958bbf60c219935b74eb1e6af5cb2847d4f8c5",
    "tests/test_site_conference_display_and_section_order.py": "b4d5a79d695796cfcb8650777511c80da36049ac",
    "tests/test_site_synthetic_non_d1_timeline.py": "bcf429eaf120e78e8862bc5890cd84be5d3edb54",
    "tests/test_stage_research_portfolio.py": "428b7d5fd47bd79498e1381071d95e5ddea6340e",
    "tools/audit_postseal_full_site.py": "fa7c6c1cb8355bc210dcaff4ceef7aea5e48ced0",
    "tools/audit_postseal_scope_publication.py": "e61182c79f383b11c0b9307a625e3c314ed63443",
    "tools/audit_postseal_stage2_carry_forward.py": "f6bae3554bc50ab4b9b94adc460ba2d245da5c39",
    "tools/audit_postseal_stage2_census.py": "5e9ae458cfe41f30929ee5b3d3d876e00d9813ec",
    "tools/home_chronology_publication_authority.py": "30c531fa6da1f22c162f72c8ca679363c1cfc21f",
    "tools/onboard_school.py": "7e442231588cc08b1399d4146e8a8c2233d4ebd3",
    "tools/postseal_scope_widening.py": "916ae12c9df91684615f4ac2a98e3d5acb9eb802",
    "tools/postseal_scope_widening_authority.py": "28e007d3f4dec8ea689f48a719a122f81d9e34e7",
    "tools/rehearse_postseal_scope_widening.py": "5219936a3d1f4c3b21638c9c95f7038affff45d0",
    "tools/rehearse_postseal_widening_phase0.py": "362dce2f49e2e1d86e75efab9f6b1da31b1b901e",
    "tools/rehearse_postseal_widening_transaction.py": "b4ff365b2b0672774313392b635a68597e9ea0da",
    "tools/remote_implementation_control.py": "82ce5c9c412de70a596724aa853f937661fd189f",
    "tools/remote_implementation_scope_supersession.py": "802e8d8e4f87e724d70cafaa9efd9da164c47a01",
    "tools/remote_implementation_scope_supersession_transaction.py": "20ecb1c8e1515e67b176c72cb25e5a4c228a4eb2",
    "tools/stage_research_portfolio.py": "ea2a33162a15e43bcb93bbeaf655c6dcb60b44d6",
}
TULANE_WIDENING_ROUTING = frozenset({
    ".github/workflows/stage2-candidate-runtime-rehearsal.yml",
    "tools/ci_stage2_rehearsal_scope.py",
    "tests/test_ci_rehearsal_scope_and_binding.py",
})


def widening_digest(raw):
    return hashlib.sha256(raw).hexdigest()


def exact_tulane_widening_scope(repo, base, head, paths, ref):
    if (base != TULANE_WIDENING_BASE
            or set(paths) != TULANE_WIDENING_BLOBS.keys() | TULANE_WIDENING_ROUTING):
        return False
    try:
        if git(repo, "rev-list", "--parents", "-n", "1", head).decode().split() != [
                head, TULANE_WIDENING_WITNESS]:
            return False
        if git(repo, "rev-parse", TULANE_WIDENING_WITNESS + "^{tree}").decode().strip() != TULANE_WIDENING_TREE:
            return False
        for older, newer, expected in (
            (base, TULANE_WIDENING_WITNESS, TULANE_WIDENING_BLOBS.keys()),
            (TULANE_WIDENING_WITNESS, head, TULANE_WIDENING_ROUTING),
        ):
            raw = git(repo, "diff", "--no-renames", "--name-only", "-z", older + ".." + newer)
            if {p.decode("utf-8") for p in raw.split(b"\0") if p} != set(expected):
                return False
        if not all(git(repo, "rev-parse", head + ":" + path).decode().strip() == blob
                   for path, blob in TULANE_WIDENING_BLOBS.items()):
            return False
        for remote_ref, expected in (
            ("refs/heads/main", base),
            ("refs/heads/" + ref, head),
            ("refs/heads/control/remote-implementation", TULANE_WIDENING_CONTROL),
            ("refs/heads/data/tulane-onboarding", TULANE_WIDENING_TARGET),
        ):
            if git(repo, "ls-remote", "origin", remote_ref).decode().split() != [expected, remote_ref]:
                return False
        for commit in (TULANE_WIDENING_SPEC_COMMIT, TULANE_WIDENING_CONTROL):
            git(repo, "fetch", "--no-tags", "origin", commit)
        raw = git(repo, "show", TULANE_WIDENING_SPEC_COMMIT + ":" + TULANE_WIDENING_SPEC_PATH)
        control_raw = git(repo, "show", TULANE_WIDENING_CONTROL + ":.remote-implementation/control-state.json")
        if (widening_digest(raw) != TULANE_WIDENING_SPEC_SHA
                or widening_digest(control_raw) != TULANE_WIDENING_CONTROL_SHA):
            return False
        spec, control = json.loads(raw), json.loads(control_raw)
        last = control["last_operation"]
        return (spec["school_key"] == "tulane"
                and spec["protected_main_sha"] == base
                and spec["target_sha"] == TULANE_WIDENING_TARGET
                and spec["target_branch"] == "data/tulane-onboarding"
                and spec["control_checkpoint"] == {
                    "sequence": 1150, "commit_sha": TULANE_WIDENING_CONTROL,
                    "control_state_sha256": TULANE_WIDENING_CONTROL_SHA}
                and spec["execution_authorized"] is False
                and spec["new_scope"] == "INCEPTION+"
                and spec["expected_source_game_count_after"] == 2730
                and spec["newly_eligible_source_game_count"] == 649
                and spec["excluded_source_game_ids"] == []
                and control["current_sequence"] == 1150
                and control["lifecycle_state"] == "IDLE"
                and control["transaction_state"] == "COMPLETE"
                and control["recovery_required"] is False
                and last["operation"] == "RELEASE_PREVIEW_VERIFY"
                and last["school_key"] == "tulane"
                and last["target_sha"] == TULANE_WIDENING_TARGET
                and last["pr_number"] == 862
                and last["owner_gate_2_approved"] is False
                and last["fresh_runner_verification"] == "PASS")
    except (subprocess.CalledProcessError, ValueError, KeyError, TypeError):
        return False


WIDENING_PROOF_NAMES = (
    "scope-widening-input-proof.json",
    "scope-widening-publication-proof.json",
    "scope-widening-stage2-census-diagnostic.json",
    "scope-widening-stage2-carry-forward.json",
    "scope-widening-fresh-census-plan.json",
    "scope-widening-proposal-map.json",
)


def verify_tulane_widening_reports(directory, head):
    # Only fresh outputs of the actual replay in an isolated checkout are
    # accepted. A prior witness report, absent file, or altered binding fails.
    raw = {name: (directory / name).read_bytes() for name in WIDENING_PROOF_NAMES}
    proof, publication, census, carry = (json.loads(raw[name]) for name in WIDENING_PROOF_NAMES[:4])
    phase = proof["phase0_rehearsal"]
    require(proof["status"] == "READ_ONLY_DERIVATION_PASS"
            and proof["candidate_runtime_sha"] == head
            and proof["spec_sha256"] == TULANE_WIDENING_SPEC_SHA
            and proof["predecessor_sha"] == TULANE_WIDENING_TARGET
            and proof["source_game_count"] == 2730
            and proof["source_game_bytes_unchanged"] is True
            and proof["newly_eligible_count"] == 649
            and proof["mutation_authorized"] is False
            and proof["ref_mutation"] == "NONE"
            and phase["runtime_sha"] == head
            and phase["authenticated_protected_main_sha"] == TULANE_WIDENING_BASE
            and phase["prepared_parent_sha"] == TULANE_WIDENING_TARGET
            and phase["prepared_main_parent_sha"] == head
            and phase["fresh_local_exact_replay"] == "PASS"
            and phase["repository_validation"] == "PASS"
            and phase["source_count"] == 2730
            and phase["live_transaction"] == "NOT_EXECUTED",
            "widening exact transaction proof mismatch")
    require(census["runtime_sha"] == head
            and census["prepared_tree_sha"] == phase["prepared_tree_sha"]
            and census["census_status"] == "CAPABILITY_CENSUS_READY"
            and census["fresh_decision_count"] == 381
            and census["tracked_mutation_proof"]["tracked_stage2_mutation"] == "NONE"
            and census["fresh_plan_sha256"] == widening_digest(raw[WIDENING_PROOF_NAMES[4]])
            and carry["status"] == "TECHNICAL_CARRY_FORWARD_PROPOSAL_REHEARSAL_PASS"
            and carry["candidate_map_sha256"] == widening_digest(raw[WIDENING_PROOF_NAMES[5]])
            and carry["carried_decisions"] == 364
            and carry["new_review_dispositions"] == {
                "CONDITIONAL_NOT_APPLICABLE": 10, "PROPOSE_LEAVE_UNRESOLVED": 7}
            and all(item["owner_gate1_authorized"] is False
                    and item["mutation_authorized"] is False for item in (census, carry)),
            "widening fresh census or carry-forward proof mismatch")
    require(publication["runtime_sha"] == head
            and publication["spec_sha256"] == TULANE_WIDENING_SPEC_SHA
            and publication["target_sha"] == TULANE_WIDENING_TARGET
            and publication["status"] == "READ_ONLY_PUBLICATION_PROJECTION_PASS"
            and publication["full_generated_site_rebuild"] == "SEALED_DATA_SCOPE_PROJECTION_PASS"
            and publication["desktop_mobile_grouping"] == "PASS"
            and publication["title"] == "SINCE 1905-06"
            and publication["full_site_projection"]["prior_tournament_flags"] == 19
            and publication["full_site_projection"]["new_tournament_flags"] == []
            and publication["mutation_authorized"] is False,
            "widening publication proof mismatch")
    return {name: widening_digest(value) for name, value in sorted(raw.items())}


def prove_tulane_widening_successor(repo, head, output):
    # Execute independently of the unchanged push candidate proof. A fresh
    # checkout prevents stale proof reuse and keeps the original clean.
    output = output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    require(not any((output / name).exists() for name in WIDENING_PROOF_NAMES),
            "stale widening proof output")
    with tempfile.TemporaryDirectory(prefix="exact-widening-ci-") as scratch:
        checkout = Path(scratch) / "candidate"
        remote = git(repo, "remote", "get-url", "origin").decode().strip()
        subprocess.run(["git", "clone", "--quiet", "--shared", "--no-checkout",
                        str(repo.resolve()), str(checkout)], check=True)
        git(checkout, "remote", "set-url", "origin", remote)
        git(checkout, "checkout", "--quiet", "--detach", head)
        require(not git(checkout, "status", "--porcelain"), "dirty widening proof checkout")
        args = ["--spec-commit", TULANE_WIDENING_SPEC_COMMIT,
                "--spec-path", TULANE_WIDENING_SPEC_PATH,
                "--spec-sha256", TULANE_WIDENING_SPEC_SHA]
        try:
            subprocess.run(["python", "tools/rehearse_postseal_scope_widening.py", *args,
                            "--report", WIDENING_PROOF_NAMES[0], "--phase0-rehearsal"],
                           cwd=checkout, check=True)
            subprocess.run(["python", "tools/audit_postseal_scope_publication.py", *args,
                            "--report", WIDENING_PROOF_NAMES[1]],
                           cwd=checkout, check=True)
            hashes = verify_tulane_widening_reports(checkout, head)
        finally:
            for name in WIDENING_PROOF_NAMES:
                if (checkout / name).is_file():
                    shutil.copyfile(checkout / name, output / name)
        require(verify_tulane_widening_reports(output, head) == hashes,
                "widening proof transport mismatch")
        (output / "exact-widening-ci-proof.json").write_text(json.dumps({
            "status": "EXACT_POSTSEAL_WIDENING_REPLAY_PASS", "runtime_sha": head,
            "base_sha": TULANE_WIDENING_BASE, "control_sha": TULANE_WIDENING_CONTROL,
            "target_sha": TULANE_WIDENING_TARGET, "spec_sha256": TULANE_WIDENING_SPEC_SHA,
            "proof_sha256": hashes, "mutation_authorized": False,
        }, sort_keys=True, indent=2) + "\n")
    print("EXACT_POSTSEAL_WIDENING_REPLAY_PASS")



# Exact one-use approved arena-card authority repair after independently
# verified Production. PR #881's original candidate passed the full suite
# (run 52152612464) and six other workflows; live Stage 2 rehearsal stopped
# because no Stage 2 lane exists (run 52152612529). The refreshed witness
# includes only the disjoint Temple registry advance. Repeat the actual
# renderer/authority and release regressions on the exact routing successor.
# This is not a general exemption for idle controllers or tooling branches.
APPROVED_CARD_BASE = "f9a68f1d94cde8bda4aee3e340b005d1b4eb35f2"
APPROVED_CARD_ORIGINAL = "0c2636e9f7ff293b8bba560482fdddc14fec891c"
APPROVED_CARD_WITNESS = "79dcd54d0a2c0f4cde74c54f072ba4f566213b9e"
APPROVED_CARD_TREE = "5e2f59cc63cd29739a217a15a2805521096bd33e"
APPROVED_CARD_CONTROL = "baf1dedc5f396060163f126f9ac6bec3d89feb8e"
APPROVED_CARD_CONTROL_REF = "refs/heads/control/remote-implementation"
APPROVED_CARD_PATHS = frozenset({
    "docs/home-arena-presentation-contract.md",
    "tests/test_home_arena_presentation_contract.py",
    "tests/test_remote_implementation_production.py",
    "tests/test_remote_implementation_release_readiness.py",
    "tools/all_history_expansion_freeze.py",
    "tools/home_arena_presentation.py",
    "tools/home_chronology_publication_authority.py",
    "tools/onboarding_hardening.py",
    "tools/release_school.py",
    "tools/remote_implementation_production.py",
    "tools/remote_implementation_release_preview.py",
    "tools/remote_implementation_release_readiness.py",
    "tools/remote_implementation_runner.py",
    "tools/remote_implementation_verify.py",
    "tools/research_stage4.py",
    "tools/research_stage4_closeout.py",
})
APPROVED_CARD_ROUTING = frozenset({
    "tools/ci_stage2_rehearsal_scope.py",
    "tests/test_ci_rehearsal_scope_and_binding.py",
})


def exact_approved_card_scope(repo, base, head, paths):
    witness = APPROVED_CARD_WITNESS
    if base != APPROVED_CARD_BASE or set(paths) != APPROVED_CARD_PATHS | APPROVED_CARD_ROUTING:
        return False

    def control_fixed():
        return git(repo, "ls-remote", "origin", APPROVED_CARD_CONTROL_REF).decode().split() == [
            APPROVED_CARD_CONTROL, APPROVED_CARD_CONTROL_REF]

    try:
        if not control_fixed():
            return False
        if git(repo, "rev-list", "--parents", "-n", "1", head).decode().split() != [head, witness]:
            return False
        if git(repo, "rev-list", "--parents", "-n", "1", witness).decode().split() != [
                witness, APPROVED_CARD_ORIGINAL, base]:
            return False
        if git(repo, "rev-parse", witness + "^{tree}").decode().strip() != APPROVED_CARD_TREE:
            return False
        for older, newer, expected in (
                (base, witness, APPROVED_CARD_PATHS),
                (witness, head, APPROVED_CARD_ROUTING)):
            raw = git(repo, "diff", "--no-renames", "--name-only", "-z", older + ".." + newer)
            if {p.decode("utf-8") for p in raw.split(b"\0") if p} != expected:
                return False
        if not all(git(repo, "rev-parse", head + ":" + path) ==
                   git(repo, "rev-parse", witness + ":" + path) for path in APPROVED_CARD_PATHS):
            return False
    except (subprocess.CalledProcessError, ValueError, KeyError):
        return False
    require(shutil.which("node"), "actual desktop/mobile renderer proof requires Node")
    for pattern in ("test_home_arena_presentation_contract.py",
                    "test_remote_implementation_release_readiness.py",
                    "test_remote_implementation_production.py",
                    "test_home_chronology_publication_authority.py"):
        subprocess.run(["python", "-m", "unittest", "discover", "-s", "tests", "-p", pattern, "-v"],
                       cwd=repo, check=True)
    require(control_fixed(), "approved card maintenance control moved during proof")
    return True


def exact_scope(repo, base, head, ref, event, *, widening_proof_dir=None):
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
                           remote_freeze_verified=(exact_remote_freeze_successor(repo, base, head, paths)
                                                   or exact_stage7_independence_successor(repo, base, head, paths)),
                           gonzaga_freeze_verified=exact_gonzaga_freeze_successor(repo, base, head, paths),
                           gonzaga_acceptance_verified=exact_gonzaga_acceptance_successor(
                               repo, base, head, paths,
                               os.environ.get("EXPANSION_CANDIDATE_PR_BODY", "")),
                           fresno_reconciliation_verified=exact_fresno_reconciliation_successor(
                               repo, base, head, paths,
                               os.environ.get("EXPANSION_CANDIDATE_PR_BODY", "")),
                           gonzaga_startup_verified=exact_gonzaga_startup_successor(
                               repo, base, head, paths,
                               os.environ.get("EXPANSION_CANDIDATE_PR_BODY", "")),
                           expansion_verified=exact_expansion_successor(
                               repo, base, head, paths,
                               os.environ.get("EXPANSION_CANDIDATE_PR_BODY", "")))
    if exact_preintegration_venue_coverage_scope(
            repo, base, paths, os.environ.get("EXPANSION_CANDIDATE_PR_BODY", "")):
        route = "DISJOINT"
    if exact_tulsa_interim_scope(repo, base, head, paths):
        route = "DISJOINT"
    if exact_wichita_documented_scope(repo, base, head, paths):
        route = "DISJOINT"
    if exact_tulane_chronology_scope(repo, base, head, paths):
        route = "DISJOINT"
    widening = exact_tulane_widening_scope(repo, base, head, paths, ref)
    if widening:
        # Provisional classification only; the final required PR step
        # independently runs and validates the full actual-data rehearsal.
        route = "DISJOINT"
        if widening_proof_dir is not None:
            prove_tulane_widening_successor(repo, head, widening_proof_dir)
            require(exact_tulane_widening_scope(repo, base, head, paths, ref),
                    "widening authority moved during independent proof")
    if (exact_research_delivery_scope(repo, base, head, paths) or
            exact_research_installation_scope(repo, base, head, paths) or
            exact_approved_card_scope(repo, base, head, paths)):
        route = "DISJOINT"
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
    parser.add_argument("--widening-proof-dir", type=Path)
    args = parser.parse_args()
    require(args.widening_proof_dir is None or args.require_disjoint,
            "widening proof must run at final disjoint check")
    # A caller of the final gate cannot omit the proof directory and turn
    # this exact post-seal route into an unconditional successful check.
    proof_dir = (args.widening_proof_dir or Path(os.environ.get("RUNNER_TEMP", "/tmp")) /
                 "stage2-candidate-runtime-rehearsal") if args.require_disjoint else None
    route = exact_scope(args.repo, args.base, args.head, args.ref, "pull_request",
                        widening_proof_dir=proof_dir)
    if args.require_disjoint:
        require(route == "DISJOINT", "scope no longer disjoint")
    else:
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
            output.write("route=" + route + "\n")


if __name__ == "__main__":
    main()
