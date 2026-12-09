#!/usr/bin/env python3
"""Conservative CI applicability for the four historical expansion witnesses.

This is NOT live Implementation or historical acceptance authority. Execute the
classifier from authenticated base main, never from the proposed PR. A scoped
result omits only the historical witness matrix, not mandatory PR validation.
"""
from __future__ import annotations

import argparse
import re
import subprocess
from pathlib import Path

# Exact existing files confined to continuation scheduling, its direct
# regressions, and the ordinary startup scheduling-only candidate witnesses.
# Shared control/schema, runner, verifier, census, proposal, ingestion,
# permanent gates, workflow definitions, data, and unknown files are NOT here.
SCHEDULING_ONLY = frozenset({
    "tools/remote_implementation_stage2_continuation.py",
    "tools/ordinary_phase0_census_candidate_rehearsal.py",
    "tools/ordinary_stage1_startup_candidate_rehearsal.py",
    "tests/test_remote_implementation_stage2_continuation.py",
    "docs/remote-implementation-runner.md",
})
SHA = re.compile(r"[0-9a-f]{40}")


def classify_diff(raw: bytes) -> str:
    """Only a nonempty exact allowlisted modification set can be scoped."""
    if not raw or not raw.endswith(b"\0"):
        return "FULL"
    try:
        parts = raw[:-1].decode("utf-8", errors="strict").split("\0")
    except UnicodeDecodeError:
        return "FULL"
    if len(parts) % 2:
        return "FULL"
    pairs = list(zip(parts[::2], parts[1::2]))
    if len({path for _, path in pairs}) != len(pairs):
        return "FULL"
    if all(status == "M" and path in SCHEDULING_ONLY for status, path in pairs):
        return "SCOPED"
    return "FULL"


def classify(repo: Path, base: str, head: str) -> str:
    def git(*args: str) -> bytes:
        return subprocess.check_output(["git", "-C", str(repo), *args],
                                       stderr=subprocess.DEVNULL)

    def main_matches() -> bool:
        return git("ls-remote", "origin", "refs/heads/main").split() == [
            base.encode(), b"refs/heads/main",
        ]

    try:
        if not SHA.fullmatch(base) or not SHA.fullmatch(head) or base == head:
            return "FULL"
        if git("rev-parse", "HEAD").decode().strip() != head or not main_matches():
            return "FULL"
        if subprocess.run(
            ["git", "-C", str(repo), "merge-base", "--is-ancestor", base, head],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False,
        ).returncode:
            return "FULL"
        raw = git("diff", "--no-ext-diff", "--no-renames", "--name-status", "-z",
                  base, head, "--")
        mode = classify_diff(raw)
        # All source changes must be ordinary regular-file modifications; a
        # mode/type change or symlink must not masquerade as scheduler edits.
        if mode == "SCOPED":
            for path in raw[:-1].decode().split("\0")[1::2]:
                for commit in (base, head):
                    entry = git("ls-tree", commit, "--", path)
                    if not entry.startswith(b"100644 blob "):
                        return "FULL"
        return mode if main_matches() else "FULL"
    except (OSError, subprocess.SubprocessError, UnicodeError, ValueError):
        return "FULL"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--base", required=True)
    parser.add_argument("--head", required=True)
    args = parser.parse_args()
    print(classify(args.repo, args.base, args.head))


if __name__ == "__main__":
    main()
