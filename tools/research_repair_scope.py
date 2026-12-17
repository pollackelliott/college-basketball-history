"""Read-only Git scope receipt for a proposed isolated Research repair.

This is NOT runtime admission, historical authority, or Freeze verification.
The allowed paths must be supplied by a trusted coordinator, never a candidate.
"""
from __future__ import annotations

import re
import subprocess
from pathlib import Path


SHA = re.compile(r"[0-9a-f]{40}")
# The trusted coordinator must impose a narrower operation-specific profile.
# No policy, workflows, data, package, control, or presentation paths.
REPAIR_PATH = re.compile(r"(?:tools|tests)/[A-Za-z0-9_]+\.py")
TRUST_BOUNDARY = frozenset({
    "tools/research_repair_scope.py",
    "tools/research_stage4_runner.py",
    "tools/research_stage7_runner.py",
    "tools/research_checkpoint_directory_transport.py",
})


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args])


def git_text(repo, *args):
    return git(repo, *args).decode("utf-8").strip()


def exact_commit(repo, value):
    require(isinstance(value, str) and SHA.fullmatch(value),
            "invalid exact commit identity")
    require(git_text(repo, "rev-parse", value + "^{commit}") == value,
            "not an exact commit object")
    return value


def blob(repo, commit, path):
    records = git(repo, "ls-tree", "-z", commit, "--", path).split(b"\0")
    require(len(records) == 2 and records[1] == b"",
            "repair path missing or ambiguous")
    metadata, name = records[0].split(b"\t", 1)
    mode, kind, oid = metadata.decode("ascii").split()
    require(name.decode("utf-8") == path and mode == "100644" and kind == "blob",
            "repair path is not an existing regular non-executable file")
    require(SHA.fullmatch(oid), "invalid blob identity")
    return oid


def scope_receipt(repo: Path, base: str, candidate: str, expected_tree: str,
                  exact_paths: tuple[str, ...]) -> dict:
    """Compare genuine Git objects, never the mutable checkout or a PR summary."""
    exact_commit(repo, base)
    exact_commit(repo, candidate)
    require(isinstance(expected_tree, str) and SHA.fullmatch(expected_tree),
            "invalid tree identity")
    require(git_text(repo, "show", "-s", "--format=%P", candidate) == base,
            "candidate must be a direct single-parent child of bound main")
    require(git_text(repo, "rev-parse", candidate + "^{tree}") == expected_tree,
            "candidate tree mismatch")
    require(isinstance(exact_paths, tuple) and exact_paths and
            all(isinstance(path, str) and REPAIR_PATH.fullmatch(path) and
                path not in TRUST_BOUNDARY and not path.startswith("tools/remote_")
                for path in exact_paths),
            "invalid trusted repair profile")
    require(len(set(exact_paths)) == len(exact_paths), "duplicate profile paths")
    changes = git(repo, "diff", "--no-renames", "--name-only", "-z",
                  base, candidate, "--").split(b"\0")
    changed = {item.decode("utf-8") for item in changes if item}
    require(changed == set(exact_paths), "exact repair path population differs")
    files = []
    for path in sorted(changed):
        before, after = blob(repo, base, path), blob(repo, candidate, path)
        require(before != after, "repair must change regular-file bytes")
        files.append({"path": path, "base_blob": before, "candidate_blob": after})
    return {"kind": "RESEARCH_REPAIR_SCOPE_ONLY", "status": "PASS",
            "base": base, "candidate": candidate, "candidate_tree": expected_tree,
            "changed_files": files, "runtime_admitted": False,
            "research_frozen": False}
