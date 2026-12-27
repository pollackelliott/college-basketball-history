#!/usr/bin/env python3
"""Release one transactionally applied school with one visual approval gate.

Prepare (commit, push, PR, CI, preview URL):
    python tools/release_school.py <school> --prepare

After the owner visually approves that exact preview:
    python tools/release_school.py <school> --merge --preview-approved

The command intentionally delegates hosting to the repository's GitHub/Vercel
integration.  It never runs a manual Vercel deployment.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import tempfile
import time
from pathlib import Path
from typing import Any
from urllib.parse import quote, urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener, urlopen

from frozen_venue_authority import (
    FrozenVenueSplitAuthorityError,
    frozen_venue_split_freeze_bytes,
    sealed_pre_ingest_semantic_delta,
)
from onboard_school import (
    run_gates, whitespace_errors, correction_gate_kwargs_from_manifest,
)
from onboarding_plan import WorkflowError, read_csv


PRODUCTION_BASE = "https://college-basketball-history.vercel.app"
PR_MERGEABILITY_TIMEOUT_SECONDS = 120
PR_MERGEABILITY_POLL_SECONDS = 5


def run(
    command: list[str],
    *,
    cwd: Path,
    label: str,
    echo: bool = True,
) -> str:
    environment = dict(os.environ)
    environment["PYTHONDONTWRITEBYTECODE"] = "1"
    result = subprocess.run(
        command,
        cwd=cwd,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        env=environment,
    )
    output = result.stdout.rstrip()
    if echo and output:
        print(output)
    if result.returncode:
        raise WorkflowError(
            f"{label} failed with exit code {result.returncode}"
            + (f"\n{output}" if not echo and output else "")
        )
    return output


def git(repo: Path, *args: str, echo: bool = False) -> str:
    return run(["git", *args], cwd=repo, label="git " + " ".join(args), echo=echo)


def gh(repo: Path, *args: str, echo: bool = False) -> str:
    if not shutil.which("gh"):
        raise WorkflowError(
            "GitHub CLI (gh) is required. Run this release command in the project Codespace, "
            "where repository authentication is already configured."
        )
    return run(["gh", *args], cwd=repo, label="gh " + " ".join(args), echo=echo)


def gh_json(repo: Path, *args: str) -> Any:
    output = gh(repo, *args, echo=False)
    try:
        return json.loads(output)
    except json.JSONDecodeError as exc:
        raise WorkflowError(f"GitHub returned non-JSON output for {' '.join(args)}") from exc


def repository_slug(repo: Path) -> str:
    remote = git(repo, "remote", "get-url", "origin").strip()
    match = re.search(r"(?:github\.com[:/])([^/]+/[^/]+?)(?:\.git)?$", remote)
    if not match:
        raise WorkflowError(f"cannot derive GitHub repository from origin URL {remote!r}")
    return match.group(1)


def program_display_name(repo: Path, school_key: str) -> str:
    rows = read_csv(repo / "data/reference/programs.csv")
    row = next((value for value in rows if value.get("program_key") == school_key), None)
    if row is None:
        raise WorkflowError(f"program registry has no row for {school_key}")
    return row.get("display_name") or row.get("program_name") or school_key


def load_json(path: Path) -> dict[str, Any]:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise WorkflowError(f"cannot read {path}: {exc}") from exc


def output_dir(repo: Path, school_key: str, supplied: Path | None) -> Path:
    return supplied.resolve() if supplied else repo / ".onboarding" / school_key


def correction_integration_freeze_bytes(
    repo: Path,
    school_key: str,
    manifest: dict[str, Any],
) -> bytes | None:
    """Return the exact ignored correction authority used by release gates.

    Standard/new-school releases return None. Correction releases require the
    school/status/source identity to match the sealed release manifest. Preview
    preparation hashes these exact bytes; merge rechecks that hash before the
    irreversible GitHub merge and transfers only these bytes into Production proof.
    """
    # Zero-delta expansion proofs are not post-publication correction source IDs.
    # Their exact Freeze is handled by runtime_integration_freeze_bytes below.
    if manifest.get("summary", {}).get("expansion_transaction_kind") == "ZERO_DELTA_METADATA_ONLY":
        return None
    gate_kwargs = correction_gate_kwargs_from_manifest(manifest, school_key)
    if not gate_kwargs:
        return None
    path = repo / ".onboarding" / school_key / "integration-freeze.json"
    if not path.is_file():
        raise WorkflowError(
            "correction release requires its exact Integration Freeze authority"
        )
    payload = path.read_bytes()
    try:
        freeze = json.loads(payload)
    except (UnicodeError, json.JSONDecodeError) as exc:
        raise WorkflowError("correction Integration Freeze is unreadable") from exc
    source_ids = gate_kwargs.get("correction_source_ids") or (
        [gate_kwargs["correction_source_id"]]
        if gate_kwargs.get("correction_source_id")
        else []
    )
    correction_ids = freeze.get("correction_source_game_ids", [])
    if (
        not isinstance(freeze, dict)
        or freeze.get("status") != "INTEGRATION_FROZEN"
        or freeze.get("workflow_kind") != "POST_PUBLICATION_CORRECTION"
        or freeze.get("school_key") != school_key
        or not isinstance(correction_ids, list)
        or not isinstance(source_ids, list)
        or not source_ids
        or sorted(correction_ids) != sorted(source_ids)
    ):
        raise WorkflowError(
            "correction Integration Freeze identity does not match sealed release"
        )
    return payload


def runtime_integration_freeze_bytes(
    repo: Path,
    school_key: str,
    manifest: dict[str, Any],
    approved: dict[str, Any],
) -> tuple[bytes | None, bytes | None]:
    """Return correction and generic runtime Freeze authority for release gates."""

    correction = correction_integration_freeze_bytes(repo, school_key, manifest)
    if correction is not None:
        return correction, correction
    if approved.get("summary", {}).get("expansion_transaction_kind") == "ZERO_DELTA_METADATA_ONLY":
        from onboard_school import (
            _authenticated_zero_delta_execution_context,
            _validated_expansion_freeze_bytes,
        )
        if manifest.get("summary") != approved.get("summary"):
            raise WorkflowError("zero-delta release summary differs from sealed plan")
        freeze = _validated_expansion_freeze_bytes(repo, school_key)
        if freeze is None or _authenticated_zero_delta_execution_context(repo, approved) is None:
            raise WorkflowError("zero-delta release lacks authenticated Integration Freeze")
        return None, freeze
    try:
        split = frozen_venue_split_freeze_bytes(
            repo,
            school_key,
            allowed_semantic_delta=sealed_pre_ingest_semantic_delta(approved),
        )
    except FrozenVenueSplitAuthorityError as exc:
        raise WorkflowError(str(exc)) from exc
    return None, split


def create_production_proof_repository(
    source: Path,
    destination: Path,
    merge_sha: str,
    *,
    school_key: str,
    correction_freeze: bytes | None,
) -> None:
    """Create an isolated exact-merge checkout without claiming local branch main."""
    clone = run(
        [
            "git", "clone", "--shared", "--no-checkout", "--quiet",
            str(source), str(destination),
        ],
        cwd=source,
        label="production proof clone",
        echo=False,
    )
    del clone
    git(destination, "checkout", "--detach", "--quiet", merge_sha)
    if git(destination, "rev-parse", "HEAD").strip() != merge_sha:
        raise WorkflowError("Production proof checkout did not land on exact merge SHA")
    if correction_freeze is not None:
        target = (
            destination / ".onboarding" / school_key / "integration-freeze.json"
        )
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(correction_freeze)
    if git(
        destination, "status", "--porcelain", "--untracked-files=all"
    ).strip():
        raise WorkflowError("Production proof checkout is not clean")


def verify_change_boundary(repo: Path, manifest: dict[str, Any]) -> list[str]:
    if git(repo, "rev-parse", "HEAD").strip() != manifest.get("base_commit"):
        raise WorkflowError(
            "HEAD changed after transactional apply; rerun preflight/approval/apply on the new base"
        )
    expected = set(manifest.get("changed_paths", []))
    tracked = {
        line.strip()
        for line in git(repo, "diff", "--name-only", "HEAD").splitlines()
        if line.strip()
    }
    untracked = {
        line.strip()
        for line in git(
            repo,
            "ls-files",
            "--others",
            "--exclude-standard",
        ).splitlines()
        if line.strip()
    }
    actual = tracked | untracked
    if actual != expected:
        missing = sorted(expected - actual)
        extra = sorted(actual - expected)
        details = []
        if missing:
            details.append("missing expected changes: " + ", ".join(missing))
        if extra:
            details.append("unapproved changes: " + ", ".join(extra))
        raise WorkflowError("release boundary mismatch; " + "; ".join(details))
    bad = whitespace_errors(repo, sorted(actual))
    if bad:
        raise WorkflowError("trailing whitespace before release: " + ", ".join(bad[:20]))
    return sorted(actual)


def verify_committed_change_boundary(
    repo: Path,
    manifest: dict[str, Any],
    expected_successor_sha: str,
) -> list[str]:
    """Verify the already-published, sealed remote successor without recommitting.

    This deliberately does not replace the original dirty-worktree release path.
    The generic remote runner must independently authenticate the fresh-verified
    Stage 2 successor and supply its exact SHA before invoking this mode.
    """
    head = git(repo, "rev-parse", "HEAD").strip()
    if not re.fullmatch(r"[0-9a-f]{40}", expected_successor_sha):
        raise WorkflowError("committed successor SHA is invalid")
    if head != expected_successor_sha:
        raise WorkflowError("committed successor HEAD does not match authenticated SHA")
    parent = git(repo, "rev-parse", "HEAD^").strip()
    if parent != manifest.get("base_commit"):
        raise WorkflowError("committed successor parent differs from sealed apply base")
    if git(repo, "status", "--porcelain", "--untracked-files=all").strip():
        raise WorkflowError("committed successor worktree is not clean")
    expected = sorted(set(manifest.get("changed_paths", [])))
    if not expected:
        raise WorkflowError("sealed apply release manifest has no changed paths")
    actual = sorted({
        row.strip()
        for row in git(repo, "diff", "--name-only", "HEAD^", "HEAD").splitlines()
        if row.strip()
    })
    if actual != expected:
        raise WorkflowError("committed successor diff differs from sealed release manifest")
    # The remote-successor path must never create an additional publication commit.
    return expected


def stage_exact_paths(repo: Path, paths: list[str]) -> None:
    for path in paths:
        run(["git", "add", "--", path], cwd=repo, label=f"stage {path}", echo=False)
    staged = {
        line.strip()
        for line in git(repo, "diff", "--cached", "--name-only").splitlines()
        if line.strip()
    }
    if staged != set(paths):
        raise WorkflowError("staged file set does not exactly match the sealed release manifest")
    unstaged = git(repo, "diff", "--name-only").strip()
    untracked = git(repo, "ls-files", "--others", "--exclude-standard").strip()
    if unstaged or untracked:
        raise WorkflowError("unstaged or untracked files remain after exact staging")


def pr_for_branch(repo: Path, branch: str) -> dict[str, Any] | None:
    result = subprocess.run(
        [
            "gh",
            "pr",
            "view",
            branch,
            "--json",
            "number,url,state,headRefOid,headRefName,baseRefName",
        ],
        cwd=repo,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
    )
    if result.returncode:
        return None
    return json.loads(result.stdout)


def create_or_reuse_pr(
    repo: Path,
    branch: str,
    school_key: str,
    body_path: Path,
) -> dict[str, Any]:
    existing = pr_for_branch(repo, branch)
    if existing and existing.get("state") == "OPEN":
        gh(
            repo,
            "pr",
            "edit",
            str(existing["number"]),
            "--body-file",
            str(body_path),
        )
        refreshed = pr_for_branch(repo, branch)
        return refreshed or existing
    display = program_display_name(repo, school_key)
    url = gh(
        repo,
        "pr",
        "create",
        "--base",
        "main",
        "--head",
        branch,
        "--title",
        f"Ingest and publish {display} history",
        "--body-file",
        str(body_path),
        echo=True,
    ).splitlines()[-1]
    created = pr_for_branch(repo, branch)
    if not created:
        raise WorkflowError(f"PR creation returned {url!r}, but the PR could not be read back")
    return created



def wait_for_pr_mergeable(
    repo: Path,
    pr_number: str,
    *,
    expected_head_sha: str | None = None,
    timeout_seconds: int = PR_MERGEABILITY_TIMEOUT_SECONDS,
    poll_seconds: int = PR_MERGEABILITY_POLL_SECONDS,
) -> dict[str, Any]:
    deadline = time.monotonic() + timeout_seconds
    last_state: dict[str, Any] | None = None
    while True:
        state = gh_json(
            repo,
            "pr",
            "view",
            pr_number,
            "--json",
            "number,url,state,mergeable,mergeStateStatus,headRefOid,headRefName,baseRefName",
        )
        last_state = state
        if state.get("state") != "OPEN":
            raise WorkflowError(f"PR #{pr_number} is not open: {state}")
        if expected_head_sha is not None and state.get("headRefOid") != expected_head_sha:
            raise WorkflowError(
                f"PR #{pr_number} head changed "
                f"({state.get('headRefOid')} != {expected_head_sha})"
            )

        mergeable = state.get("mergeable")
        if mergeable == "MERGEABLE":
            return state
        if mergeable not in {"UNKNOWN", None}:
            raise WorkflowError(f"PR #{pr_number} is not cleanly mergeable: {state}")
        if time.monotonic() >= deadline:
            break

        print(
            f"Waiting for GitHub mergeability on PR #{pr_number} "
            f"({mergeable or 'UNKNOWN'})..."
        )
        time.sleep(poll_seconds)

    raise WorkflowError(
        f"timed out waiting for GitHub mergeability on PR #{pr_number}; "
        f"last state {last_state}"
    )


def protected_merge_args(
    pr_number: str,
    owner: str,
    branch: str,
    display: str,
    head_sha: str,
) -> list[str]:
    # Owner Gate 2 authorizes the protected-main admin bypass, but only for
    # the exact visually approved PR head SHA.
    return [
        "pr",
        "merge",
        pr_number,
        "--merge",
        "--admin",
        "--match-head-commit",
        head_sha,
        "--subject",
        f"Merge pull request #{pr_number} from {owner}/{branch}",
        "--body",
        f"Ingest and publish {display} history",
    ]

def wait_for_deployment(
    repo: Path,
    repo_slug: str,
    sha: str,
    environment: str,
    timeout_seconds: int,
) -> dict[str, Any]:
    deadline = time.monotonic() + timeout_seconds
    last_state = "not found"
    while time.monotonic() < deadline:
        deployments = gh_json(
            repo,
            "api",
            "--method",
            "GET",
            f"repos/{repo_slug}/deployments?sha={sha}&per_page=50",
        )
        matching = [
            row
            for row in deployments
            if environment.casefold()
            in str(row.get("environment", "")).casefold()
        ]
        for deployment in matching:
            statuses = gh_json(
                repo,
                "api",
                "--method",
                "GET",
                f"repos/{repo_slug}/deployments/{deployment['id']}/statuses?per_page=10",
            )
            if not statuses:
                continue
            latest = statuses[0]
            last_state = latest.get("state", "unknown")
            if last_state == "success":
                return {
                    "deployment_id": deployment["id"],
                    "environment": deployment.get("environment"),
                    "sha": deployment.get("sha"),
                    "state": last_state,
                    "environment_url": latest.get("environment_url"),
                    "log_url": latest.get("log_url"),
                }
            if last_state in {"error", "failure", "inactive"}:
                raise WorkflowError(
                    f"{environment} deployment {deployment['id']} ended in {last_state}"
                )
        print(f"Waiting for {environment} deployment of {sha[:12]} ({last_state})...")
        time.sleep(10)
    raise WorkflowError(
        f"timed out waiting for {environment} deployment of {sha}; last state {last_state}"
    )


def prepare(
    repo: Path,
    school_key: str,
    artifacts: Path,
    timeout: int,
    *,
    committed_successor_sha: str | None = None,
) -> int:
    manifest_path = artifacts / "release-manifest.json"
    approved_path = artifacts / "approved-plan.json"
    body_path = artifacts / "pr-body.md"
    for path in (manifest_path, approved_path, body_path):
        if not path.is_file():
            raise WorkflowError(f"required apply artifact is missing: {path}")
    manifest = load_json(manifest_path)
    approved = load_json(approved_path)
    if manifest.get("school_key") != school_key or approved.get("school_key") != school_key:
        raise WorkflowError("release artifacts do not match the requested school")
    if manifest.get("approved_plan_hash") != approved.get("approved_plan_hash"):
        raise WorkflowError("release manifest and approved plan hashes differ")
    if not (repo / f"site/data/teams/{school_key}.json").is_file():
        raise WorkflowError(
            "the approved plan did not publish a team JSON file; use a data-only PR procedure instead"
        )

    correction_freeze, runtime_freeze = runtime_integration_freeze_bytes(
        repo, school_key, manifest, approved
    )
    paths = (
        verify_committed_change_boundary(repo, manifest, committed_successor_sha)
        if committed_successor_sha is not None
        else verify_change_boundary(repo, manifest)
    )
    print("=== final local release gate ===")
    run_gates(
        repo, school_key, paths, include_tests=True,
        approved_plan=approved,
        **correction_gate_kwargs_from_manifest(manifest, school_key),
    )
    branch = git(repo, "branch", "--show-current").strip()
    if branch in {"", "main", "master"}:
        raise WorkflowError("release branch must not be main")
    if committed_successor_sha is not None:
        verify_committed_change_boundary(repo, manifest, committed_successor_sha)
        remote = git(repo, "ls-remote", "--heads", "origin", branch).split()
        if not remote or remote[0] != committed_successor_sha:
            raise WorkflowError("remote onboarding branch is not exact sealed successor")
    else:
        stage_exact_paths(repo, paths)
        display = program_display_name(repo, school_key)
        run(
            ["git", "commit", "-m", f"Ingest and publish {display}"],
            cwd=repo,
            label="publication commit",
        )
        run(
            ["git", "push", "-u", "origin", branch],
            cwd=repo,
            label="push onboarding branch",
        )
    pr = create_or_reuse_pr(repo, branch, school_key, body_path)
    pr_number = str(pr["number"])
    print("\n=== pull-request checks ===")
    gh(repo, "pr", "checks", pr_number, "--watch", "--interval", "10", echo=True)
    head_sha = git(repo, "rev-parse", "HEAD").strip()
    state = wait_for_pr_mergeable(
        repo,
        pr_number,
        expected_head_sha=head_sha,
        timeout_seconds=min(timeout, PR_MERGEABILITY_TIMEOUT_SECONDS),
    )
    deployment = wait_for_deployment(
        repo,
        repository_slug(repo),
        head_sha,
        "Preview",
        timeout,
    )
    chronology = preview_chronology_check(repo, school_key, head_sha, deployment.get("environment_url"))
    from home_arena_presentation import verify_approved_card
    card = verify_approved_card(repo, head_sha, school_key, allow_mismatch=True)
    release_state = {
        **({"approved_home_arena_presentation": card} if card is not None else {}),
        **({"principal_chronology_preview": chronology} if chronology is not None else {}),
        "schema_version": 1,
        "school_key": school_key,
        "approved_plan_hash": approved["approved_plan_hash"],
        "branch": branch,
        "head_sha": head_sha,
        "pr_number": int(pr_number),
        "pr_url": state["url"],
        "preview_deployment": deployment,
        "changed_paths": paths,
        "correction_integration_freeze_sha256": (
            hashlib.sha256(correction_freeze).hexdigest()
            if correction_freeze is not None
            else None
        ),
        "runtime_integration_freeze_sha256": (
            hashlib.sha256(runtime_freeze).hexdigest()
            if runtime_freeze is not None
            else None
        ),
    }
    (artifacts / "release-state.json").write_text(
        json.dumps(release_state, indent=2) + "\n",
        encoding="utf-8",
    )
    if card is not None and card["status"] != "PASS":
        print("APPROVED ARENA CARD CORRECTION REQUIRED — reuse existing approval; do not request Owner Gate 2.")
        return 0
    print("\nOWNER GATE 2 — PREVIEW VISUAL QA")
    print(f"PR:      {state['url']}")
    print(f"Preview: {deployment.get('environment_url') or '[open Vercel from the PR check]'}")
    print(f"Checklist:{artifacts / 'visual-qa.md'}")
    print("\nAfter the preview passes, run:")
    print(
        f"python tools/release_school.py {school_key} --merge --preview-approved"
    )
    return 0


def remote_json(url: str) -> Any:
    request = Request(
        url,
        headers={
            "Cache-Control": "no-cache",
            "User-Agent": "college-basketball-history-release-check",
        },
    )
    with urlopen(request, timeout=30) as response:
        return json.load(response)


PREVIEW_AUTH_ENV = "CBB_VERCEL_PREVIEW_AUTOMATION_BYPASS_SECRET"


class _RejectPreviewRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        # Never propagate an automation credential to a redirect destination,
        # including an unexpected same-host path.
        raise ValueError("authenticated Preview redirect refused")


def preview_remote_json(url: str) -> Any:
    credential = os.environ.get(PREVIEW_AUTH_ENV, "")
    if not credential:
        return remote_json(url)
    parts = urlsplit(url)
    # The caller already verifies the deployment identity. This guard restricts
    # the credential to an exact Vercel deployment HTTPS origin and one feed.
    if (
        parts.scheme != "https"
        or not re.fullmatch(r"college-basketball-history-[a-z0-9-]+-elliott-pollacks-projects\.vercel\.app", parts.netloc)
        or parts.path != "/data/primary-home-history.json"
        or not re.fullmatch(r"release=[0-9a-f]{40}", parts.query)
        or parts.fragment
    ):
        raise ValueError("authenticated Preview origin or feed path refused")
    if not credential.strip() or any(ord(ch) < 33 or ord(ch) > 126 for ch in credential):
        raise ValueError("invalid Preview automation credential format")
    request = Request(url, headers={
        "Cache-Control": "no-cache",
        "User-Agent": "college-basketball-history-release-check",
    })
    request.add_unredirected_header("x-vercel-protection-bypass", credential)
    with build_opener(_RejectPreviewRedirect()).open(request, timeout=30) as response:
        return json.load(response)


def preview_chronology_check(repo: Path, school_key: str, sha: str, url: str | None):
    """Verify the actual exact Preview feed for an accounted chronology."""
    from primary_home_history import FEED_PATH, verify_lifecycle_feed
    try:
        expected = verify_lifecycle_feed(repo, school_key)
        if expected is None:
            return None
        from urllib.parse import urlsplit
        parts = urlsplit(url or "")
        if parts.scheme != "https" or not parts.netloc or parts.query or parts.fragment:
            raise ValueError("exact Preview URL required for principal chronology")
        deployed = preview_remote_json(url.rstrip("/") + "/data/primary-home-history.json?release=" + quote(sha))
        local = json.loads((repo / FEED_PATH).read_text(encoding="utf-8"))
        if deployed != local:
            raise ValueError("Preview principal chronology differs from exact local feed")
        # The local feed was independently verified against sealed authority.
        return dict(expected, feed_sha256=hashlib.sha256((repo / FEED_PATH).read_bytes()).hexdigest())
    except (ValueError, KeyError, TypeError, OSError) as exc:
        raise WorkflowError(f"principal chronology Preview verification blocked: {exc}") from exc


def production_data_check(
    repo: Path,
    school_key: str,
    sha: str,
    changed_paths: list[str],
) -> list[str]:
    json_paths = sorted(
        path
        for path in changed_paths
        if path.startswith("site/data/") and path.endswith(".json")
    )
    required = {
        "site/data/manifest.json",
        "site/data/programs.json",
        f"site/data/teams/{school_key}.json",
    }
    from primary_home_history import FEED_PATH, verify_lifecycle_feed
    try:
        chronology = verify_lifecycle_feed(repo, school_key)
    except (ValueError, KeyError, TypeError, OSError) as exc:
        raise WorkflowError(f"principal chronology Production verification blocked: {exc}") from exc
    # Mandatory even if the aggregate feed did not change in this release.
    if chronology is not None or (repo / FEED_PATH).is_file():
        required.add(FEED_PATH)
    json_paths = sorted(set(json_paths) | required)
    checked: list[str] = []
    for relative in json_paths:
        local_path = repo / relative
        if not local_path.is_file():
            raise WorkflowError(f"production check has no local expected file: {relative}")
        public_path = "/" + relative.removeprefix("site/")
        separator = "&" if "?" in public_path else "?"
        remote = remote_json(
            PRODUCTION_BASE + public_path + separator + "release=" + quote(sha)
        )
        local = json.loads(local_path.read_text(encoding="utf-8"))
        if remote != local:
            raise WorkflowError(f"production JSON differs from merged main: {public_path}")
        checked.append(public_path)
    return checked


def merge(repo: Path, school_key: str, artifacts: Path, timeout: int, approved: bool) -> int:
    if not approved:
        raise WorkflowError(
            "--merge requires --preview-approved after the owner visually checks the exact PR preview"
        )
    state_path = artifacts / "release-state.json"
    if not state_path.is_file():
        raise WorkflowError("release-state.json is missing; run --prepare first")
    state = load_json(state_path)
    if state.get("school_key") != school_key:
        raise WorkflowError("release state belongs to another school")
    branch = git(repo, "branch", "--show-current").strip()
    if branch != state.get("branch"):
        raise WorkflowError(
            f"expected release branch {state.get('branch')!r}; current branch is {branch!r}"
        )
    if git(repo, "status", "--porcelain", "--untracked-files=all").strip():
        raise WorkflowError("release branch is not clean")
    head_sha = git(repo, "rev-parse", "HEAD").strip()
    if head_sha != state.get("head_sha"):
        raise WorkflowError("release branch HEAD changed after preview approval")
    pr_number = str(state["pr_number"])
    gh(repo, "pr", "checks", pr_number, "--watch", "--interval", "10", echo=True)
    pr = wait_for_pr_mergeable(
        repo,
        pr_number,
        expected_head_sha=head_sha,
        timeout_seconds=min(timeout, PR_MERGEABILITY_TIMEOUT_SECONDS),
    )

    manifest = load_json(artifacts / "release-manifest.json")
    approved_plan = load_json(artifacts / "approved-plan.json")
    correction_freeze, runtime_freeze = runtime_integration_freeze_bytes(
        repo, school_key, manifest, approved_plan
    )
    expected_freeze_hash = state.get("correction_integration_freeze_sha256")
    actual_freeze_hash = (
        hashlib.sha256(correction_freeze).hexdigest()
        if correction_freeze is not None
        else None
    )
    if expected_freeze_hash != actual_freeze_hash:
        raise WorkflowError(
            "correction Integration Freeze changed after Preview approval"
        )
    actual_runtime_hash = (
        hashlib.sha256(runtime_freeze).hexdigest()
        if runtime_freeze is not None
        else None
    )
    if "runtime_integration_freeze_sha256" in state:
        expected_runtime_hash = state["runtime_integration_freeze_sha256"]
        if expected_runtime_hash != actual_runtime_hash:
            raise WorkflowError(
                "runtime Integration Freeze authority changed after Preview approval"
            )

    from home_arena_presentation import verify_approved_card
    card = verify_approved_card(repo, head_sha, school_key)
    if card is not None and state.get("approved_home_arena_presentation") != card:
        raise WorkflowError("approved arena Preview equivalence missing or stale")
    display = program_display_name(repo, school_key)
    gh(
        repo,
        *protected_merge_args(
            pr_number,
            repository_slug(repo).split("/")[0],
            branch,
            display,
            head_sha,
        ),
        echo=True,
    )
    merged_pr = gh_json(
        repo,
        "pr",
        "view",
        pr_number,
        "--json",
        "state,mergedAt,mergeCommit,url",
    )
    if merged_pr.get("state") != "MERGED" or not merged_pr.get("mergeCommit"):
        raise WorkflowError(f"GitHub did not confirm PR #{pr_number} as merged")
    expected_merge_sha = merged_pr["mergeCommit"]["oid"]
    git(repo, "fetch", "origin", echo=True)
    merge_sha = git(repo, "rev-parse", "origin/main").strip()
    if merge_sha != expected_merge_sha:
        raise WorkflowError(
            "origin/main advanced beyond the visually approved merge before production "
            f"verification ({merge_sha} != {expected_merge_sha})"
        )

    with tempfile.TemporaryDirectory(
        prefix=f"production-proof-{school_key}-"
    ) as temporary:
        proof_repo = Path(temporary) / "repository"
        create_production_proof_repository(
            repo,
            proof_repo,
            merge_sha,
            school_key=school_key,
            correction_freeze=runtime_freeze,
        )
        print("\n=== merged-main reproducibility ===")
        run_gates(
            proof_repo, school_key, [], include_tests=True,
            approved_plan=approved_plan,
            **correction_gate_kwargs_from_manifest(manifest, school_key),
        )
        deployment = wait_for_deployment(
            proof_repo,
            repository_slug(repo),
            merge_sha,
            "Production",
            timeout,
        )
        production_card = verify_approved_card(proof_repo, merge_sha, school_key)
        if (production_card is None) != (card is None):
            raise WorkflowError("approved arena Production authority missing")
        if production_card is not None:
            if any(production_card[k] != card[k] for k in ("approved_model_sha256", "model_sha256", "preview_sha256")):
                raise WorkflowError("approved arena Production authority differs")
            request = Request(PRODUCTION_BASE + "/?release=" + merge_sha,
                              headers={"Cache-Control": "no-cache", "User-Agent": "college-basketball-history-release-check"})
            expected = (proof_repo / "site/index.html").read_bytes()
            with urlopen(request, timeout=30) as response:
                if response.read() != expected:
                    raise WorkflowError("approved arena Production HTML differs")
        checked = production_data_check(
            proof_repo,
            school_key,
            merge_sha,
            state.get("changed_paths", []) + (["site/data/venue-name-periods.json"] if production_card is not None else []),
        )

    git(repo, "fetch", "origin", echo=True)
    final_origin_main = git(repo, "rev-parse", "origin/main").strip()
    if final_origin_main != merge_sha:
        raise WorkflowError(
            "origin/main advanced during exact Production verification "
            f"({final_origin_main} != {merge_sha})"
        )
    if git(repo, "status", "--porcelain", "--untracked-files=all").strip():
        raise WorkflowError("release branch changed during Production verification")

    final = {
        **state,
        "merge_sha": merge_sha,
        "production_deployment": deployment,
        "production_json_checked": checked,
        **({"approved_home_arena_production": production_card} if production_card is not None else {}),
        "status": "COMPLETE",
    }
    (artifacts / "release-state.json").write_text(
        json.dumps(final, indent=2) + "\n",
        encoding="utf-8",
    )
    print("\nPRODUCTION QA PASSED")
    print(f"Merged SHA: {merge_sha}")
    print(f"Production: {deployment.get('environment_url') or PRODUCTION_BASE}")
    print(f"Exact JSON documents verified: {len(checked):,}")
    print("origin/main remains the exact merged SHA; release branch remains clean.")
    return 0


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Prepare or merge the sealed release for one onboarded school."
    )
    parser.add_argument("school_key")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--prepare", action="store_true")
    mode.add_argument("--merge", action="store_true")
    parser.add_argument("--preview-approved", action="store_true")
    parser.add_argument(
        "--committed-successor",
        default=None,
        help="Exact fresh-verified remote sealed-apply successor SHA; prepare only",
    )
    parser.add_argument("--repo", type=Path, default=None)
    parser.add_argument("--output-dir", type=Path, default=None)
    parser.add_argument("--deployment-timeout", type=int, default=900)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    repo = args.repo.resolve() if args.repo else Path(__file__).resolve().parents[1]
    artifacts = output_dir(repo, args.school_key, args.output_dir)
    try:
        if args.prepare:
            if args.preview_approved:
                raise WorkflowError("--preview-approved is valid only with --merge")
            return prepare(
                repo, args.school_key, artifacts, args.deployment_timeout,
                committed_successor_sha=args.committed_successor,
            )
        if args.committed_successor is not None:
            raise WorkflowError("--committed-successor is valid only with --prepare")
        return merge(
            repo,
            args.school_key,
            artifacts,
            args.deployment_timeout,
            args.preview_approved,
        )
    except (WorkflowError, KeyError, ValueError, OSError) as exc:
        print(f"FAIL: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
