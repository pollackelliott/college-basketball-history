"""Trusted-side ordinary Freeze acceptance replay; not a Freeze issuer.

The caller must authenticate the terminal Stage 6 authority, explicit Stage 7
authorization and exact protected-main verifier runtime before invoking this
module. Never import this module or onboarding_hardening from a candidate tree.
The exact Stage 6 archive and accepted nested six-file ZIP remain immutable.
"""
from __future__ import annotations

import hashlib
import re
import stat
import zipfile
from pathlib import Path, PurePosixPath

PACKAGE = frozenset({"source-games.csv", "opponents.csv", "venues.csv",
                     "conferences.csv", "notes.md", "source-notes.md"})
SHA = re.compile(r"[0-9a-f]{40}")
DIGEST = re.compile(r"[0-9a-f]{64}")


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def stream_sha(stream):
    digest = hashlib.sha256()
    for chunk in iter(lambda: stream.read(1024 * 1024), b""):
        digest.update(chunk)
    return digest.hexdigest()


def file_sha(path):
    with path.open("rb") as stream:
        return stream_sha(stream)


def regular_member(info):
    mode = stat.S_IFMT(info.external_attr >> 16)
    return not info.is_dir() and mode in (0, stat.S_IFREG)


def verify_stage6_package(stage6: Path, package: Path, *,
                          stage6_sha256: str, package_sha256: str,
                          package_member: str) -> dict:
    """Check immutable package identity, never infer historical acceptance."""
    require(isinstance(stage6_sha256, str) and DIGEST.fullmatch(stage6_sha256)
            and isinstance(package_sha256, str) and DIGEST.fullmatch(package_sha256),
            "invalid trusted archive digest")
    require(isinstance(package_member, str) and package_member
            and not PurePosixPath(package_member).is_absolute()
            and all(part not in ("", ".", "..") for part in package_member.split("/"))
            and "\\" not in package_member,
            "invalid trusted nested package member")
    require(file_sha(stage6) == stage6_sha256, "terminal Stage 6 archive differs")
    require(file_sha(package) == package_sha256, "accepted six-file ZIP differs")
    with zipfile.ZipFile(stage6) as parent:
        names = parent.namelist()
        require(len(names) == len(set(names)), "duplicate terminal archive member")
        require(package_member in names, "accepted package absent from Stage 6")
        info = parent.getinfo(package_member)
        require(regular_member(info), "nested package is not a regular file")
        with parent.open(info) as stream:
            require(stream_sha(stream) == package_sha256,
                    "nested package differs from accepted ZIP")
    members = flat_package_identity(package, package_sha256)
    return {"stage6_sha256": stage6_sha256, "package_sha256": package_sha256,
            "package_member": package_member, "members": members}


def flat_package_identity(package: Path, package_sha256: str) -> dict:
    """Authenticate the original six-file ZIP without repackaging."""
    require(isinstance(package_sha256, str) and DIGEST.fullmatch(package_sha256),
            "invalid accepted package digest")
    require(package.is_file() and not package.is_symlink(),
            "accepted package must be a regular file")
    require(file_sha(package) == package_sha256, "accepted six-file ZIP differs")
    with zipfile.ZipFile(package) as archive:
        names = archive.namelist()
        require(len(names) == len(PACKAGE) and set(names) == PACKAGE,
                "not the exact flat six-file package")
        members = {}
        for name in sorted(names):
            info = archive.getinfo(name)
            require(regular_member(info), "nonregular package member")
            with archive.open(info) as stream:
                members[name] = stream_sha(stream)
    return members


def ordinary_package_acceptance(package: Path, *, school_key: str,
                                research_base_sha: str, expected_games: int,
                                package_sha256: str, expected_members: dict) -> dict:
    """Trusted mechanical gate for a separately authenticated ordinary package.

    Both the original ZIP digest and the six member digests come from the
    controlling accepted checkpoint, not from a candidate's own assertion.
    This does not authenticate Stage 6 or owner approval by itself.
    """
    require(isinstance(school_key, str)
            and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", school_key)
            and isinstance(research_base_sha, str) and SHA.fullmatch(research_base_sha),
            "invalid trusted school or Research base")
    require(type(expected_games) is int and expected_games > 0,
            "invalid trusted game population")
    require(isinstance(expected_members, dict) and set(expected_members) == PACKAGE
            and all(isinstance(v, str) and DIGEST.fullmatch(v)
                    for v in expected_members.values()),
            "invalid accepted member population")
    identity = flat_package_identity(package, package_sha256)
    require(identity == expected_members, "accepted member digest mismatch")
    from onboarding_hardening import chronology_bound_research_report
    report = chronology_bound_research_report(
        package.resolve(), school_key=school_key,
        expected_sha256=package_sha256, research_base_sha=research_base_sha)
    require(report.get("status") == "PASS"
            and report.get("school_key") == school_key
            and report.get("zip_sha256") == package_sha256
            and report.get("errors") == [] and report.get("warnings") == []
            and report.get("counts", {}).get("competitive_games") == expected_games
            and report.get("counts", {}).get("unresolved_opponents") == 0,
            "independent permanent acceptance or exact game population failed")
    require(flat_package_identity(package, package_sha256) == identity,
            "immutable package changed during acceptance replay")
    return {"kind": "ORDINARY_PACKAGE_MECHANICAL_ACCEPTANCE_ONLY",
            "status": "PASS", "school_key": school_key,
            "research_base_sha": research_base_sha, "games": expected_games,
            "package_sha256": package_sha256, "members": identity,
            "errors": 0, "warnings": 0,
            "research_frozen": False, "runtime_admitted": False}



def ordinary_acceptance_replay(stage6: Path, package: Path, *,
                               school_key: str, research_base_sha: str,
                               expected_games: int, stage6_sha256: str,
                               package_sha256: str, package_member: str) -> dict:
    """Recompute the unchanged ordinary acceptance gate on the trusted side.

    This is only the mechanical acceptance component of independent Freeze
    verification. The Stage 6 self-challenge, exact owner approvals, runtime
    admission and full concurrency proof are still mandatory elsewhere.
    """
    require(isinstance(school_key, str)
            and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", school_key)
            and isinstance(research_base_sha, str) and SHA.fullmatch(research_base_sha),
            "invalid trusted school or Research base")
    require(type(expected_games) is int and expected_games > 0,
            "invalid trusted game population")
    params = dict(stage6_sha256=stage6_sha256, package_sha256=package_sha256,
                  package_member=package_member)
    identity = verify_stage6_package(stage6, package, **params)
    ordinary_package_acceptance(
        package, school_key=school_key, research_base_sha=research_base_sha,
        expected_games=expected_games, package_sha256=package_sha256,
        expected_members=identity["members"])
    require(verify_stage6_package(stage6, package, **params) == identity,
            "immutable package changed during acceptance replay")
    return {"kind": "ORDINARY_FREEZE_MECHANICAL_ACCEPTANCE_ONLY",
            "status": "PASS", "school_key": school_key,
            "research_base_sha": research_base_sha, "games": expected_games,
            "identity": identity, "errors": 0, "warnings": 0,
            "research_frozen": False, "runtime_admitted": False}
