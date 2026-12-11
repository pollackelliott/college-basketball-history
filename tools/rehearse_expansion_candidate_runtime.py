#!/usr/bin/env python3
"""Read-only candidate-runtime replay of a hash-bound expansion startup intent.

Use the already accepted control/Freeze authority and permanent Stage 1,
Integration Freeze and Phase 0 preview entrypoints. This is not the mutation
coordinator: it cannot queue a request, acquire a lock, publish or merge.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import tempfile
from pathlib import Path

from all_history_expansion_integration import (
    freeze_authority, STAGE1_REPORT, IntegrationAuthorityError, KNOWN_STAGE1_BLOCKER,
)
from all_history_expansion_phase0_preview import preview_phase0
from remote_implementation_expansion_phase0 import materialize_expansion_research_checkpoint
from remote_implementation_expansion_startup import (
    validate_startup_intent, require_startup_idle_control,
    _run_stage1, _require_deterministic_stage1, build_stage1_proof,
    require_stage1_control_authority,
)
from remote_implementation_control import canonical_json_bytes, sha256_file
from remote_implementation_io import ROOT, git


def require(condition, reason):
    if not condition:
        raise RuntimeError(reason)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    body = os.environ.get("EXPANSION_CANDIDATE_PR_BODY", "")
    controls = re.findall(r"(?m)^EXPANSION_CANDIDATE_CONTROL_SHA=([0-9a-f]{40})\s*$", body)
    id_lists = re.findall(r"(?m)^EXPANSION_CANDIDATE_EXPECTED_IDS=([A-Za-z0-9_-]+(?:,[A-Za-z0-9_-]+)*)\s*$", body)
    require(len(controls) == len(id_lists) == 1, "EXACT_CANDIDATE_BINDINGS_REQUIRED")
    control = controls[0]
    expected_ids = id_lists[0].split(",")
    require(len(expected_ids) == len(set(expected_ids)), "DUPLICATE_EXPECTED_IDS")
    residual_specs = re.findall(r"(?m)^EXPANSION_CANDIDATE_EXPECTED_RESIDUAL_IDS=([A-Za-z0-9_-]+(?:,[A-Za-z0-9_-]+)*)\s*$", body)
    require(len(residual_specs) <= 1, "DUPLICATE_RESIDUAL_SPEC")
    expected_residuals = residual_specs[0].split(",") if residual_specs else []
    require(len(expected_residuals) == len(set(expected_residuals)), "DUPLICATE_RESIDUAL_IDS")
    output = args.output.resolve()
    require(output != ROOT and ROOT not in output.parents, "EXTERNAL_OUTPUT_REQUIRED")
    output.mkdir(parents=True, exist_ok=False)
    os.chdir(ROOT)
    git("fetch", "--no-tags", "origin",
        "+refs/heads/control/remote-implementation:refs/remotes/origin/remote-control-live")
    require(git("merge-base", "--is-ancestor", control,
                "refs/remotes/origin/remote-control-live", check=False).returncode == 0,
            "CONTROL_AUTHORITY_NOT_IN_LIVE_HISTORY")
    intent = json.loads(git("show", control + ":.remote-implementation/expansion-startup.json").stdout)
    meta = validate_startup_intent(intent)
    main_sha = meta["expected_protected_main_sha"]
    require(git("rev-parse", "refs/remotes/origin/main").stdout.strip() == main_sha,
            "PROTECTED_MAIN_CHANGED")
    require(git("merge-base", "--is-ancestor", main_sha, "HEAD", check=False).returncode == 0,
            "CANDIDATE_NOT_BASED_ON_PROTECTED_MAIN")
    paths = git("diff", "--name-only", main_sha, "HEAD").stdout.splitlines()
    require(all(path.startswith(("tools/", "tests/", "docs/", ".github/workflows/"))
                for path in paths), "CANDIDATE_NOT_TOOLING_ONLY")
    require(git("rev-parse", control + "^").stdout.strip() == meta["transport_commit"],
            "STARTUP_TRANSPORT_NOT_IMMEDIATE_PREDECESSOR")
    state = json.loads(git("show", control + ":.remote-implementation/control-state.json").stdout)
    require_startup_idle_control(state)
    require(not intent.get("owner_correction") and not intent.get("venue_reconciliation"),
            "SIDECAR_STARTUP_NOT_SUPPORTED_BY_THIS_NARROW_REHEARSAL")
    git("update-ref", "refs/remotes/origin/remote-control", control)
    require(git("merge-base", "--is-ancestor", meta["target_sha"], main_sha,
                check=False).returncode == 0, "TARGET_PREDECESSOR_NOT_IN_MAIN")
    with tempfile.TemporaryDirectory(prefix="expansion-candidate-") as temp:
        scratch = Path(temp)
        freeze = scratch / "freeze.zip"
        materialize_expansion_research_checkpoint(intent, freeze)
        a, b = scratch / "stage1-a", scratch / "stage1-b"
        kw = dict(school=meta["school_key"], freeze=freeze,
                  freeze_sha=meta["research_freeze_sha256"],
                  research_base=meta["research_base_sha"], main_sha=main_sha)
        _run_stage1(**kw, output=a)
        report = _run_stage1(**kw, output=b)
        _require_deterministic_stage1(a, b)
        require_stage1_control_authority(report, control)
        shutil.copyfile(b / STAGE1_REPORT, output / STAGE1_REPORT)
        receipts = report["current_main_reconciliation"].get("completed_canonical_corrections", [])
        require(sorted(item["canonical_game_id"] for item in receipts) == sorted(expected_ids),
                "EXACT_COMPLETED_CANONICAL_CORRECTION_CENSUS_MISMATCH")
        proof = build_stage1_proof(
            report, b, protected_main_sha=main_sha,
            research_base_sha=meta["research_base_sha"],
            freeze_zip_sha256=meta["research_freeze_sha256"],
            stage1_control_authority_sha=control,
        )
        proof_path = output / "stage1-independent-proof.json"
        proof_path.write_bytes(canonical_json_bytes(proof))
        frozen = scratch / "integration-freeze"
        residuals = sorted(r["source_game_id"] for r in report["canonical_identity_census"]["game_rows"]
                           if r["classification"] == "IDENTITY_REVIEW_BLOCKER")
        require(residuals == sorted(expected_residuals), "EXACT_RESIDUAL_IDENTITY_CENSUS_MISMATCH")
        require(not report["canonical_identity_census"]["duplicate_canonical_reuse"],
                "CANDIDATE_DUPLICATE_CANONICAL_REUSE")
        require(not report["canonical_identity_census"]["possible_duplicate_supplemental_rows"],
                "CANDIDATE_DUPLICATE_SUPPLEMENTAL_ROWS")
        if expected_residuals:
            require({x["class"] for x in report["blockers"]} ==
                    {KNOWN_STAGE1_BLOCKER, "AMBIGUOUS_SUPPLEMENTAL_CANONICAL_IDENTITIES"},
                    "UNEXPECTED_CANDIDATE_BLOCKER")
            try:
                freeze_authority(
                    ROOT, meta["school_key"], freeze, meta["research_freeze_sha256"],
                    meta["research_base_sha"], main_sha, proof_path, sha256_file(proof_path), frozen,
                )
            except IntegrationAuthorityError as exc:
                require(str(exc) == "STAGE1_RECONCILIATION_NOT_UNAMBIGUOUS",
                        "WRONG_INTEGRATION_FREEZE_REJECTION")
            else:
                raise RuntimeError("AMBIGUOUS_IDENTITY_INTEGRATION_FREEZE_MUST_FAIL")
            require(not frozen.exists(), "BLOCKED_CANDIDATE_PUBLISHED_FREEZE")
            result = {
                "status": "BLOCKED_IDENTITY_DISPOSITION_VERIFIED",
                "school_key": meta["school_key"],
                "runtime_head": git("rev-parse", "HEAD").stdout.strip(),
                "runtime_tree": git("rev-parse", "HEAD^{tree}").stdout.strip(),
                "protected_main_sha": main_sha, "control_authority_sha": control,
                "freeze_sha256": meta["research_freeze_sha256"],
                "accepted_canonical_ids": sorted(expected_ids),
                "residual_source_ids": residuals,
                "identity_counts": report["canonical_identity_census"]["counts"],
                "stage1_independent_reproduction": "PASS",
                "integration_freeze": "REJECTED_EXPECTED_UNRESOLVED_IDENTITIES",
                "phase0_preview": "NOT_RUN", "mutation_authority": "NONE",
            }
            require(git("ls-remote", "origin", "refs/heads/main").stdout.split()[0] == main_sha,
                    "PROTECTED_MAIN_MOVED_DURING_CANDIDATE_REPLAY")
            require(not git("status", "--porcelain").stdout.strip(), "TRACKED_CANDIDATE_DRIFT")
            (output / "result.json").write_bytes(canonical_json_bytes(result))
            print(json.dumps(result, sort_keys=True))
            return
        manifest = freeze_authority(
            ROOT, meta["school_key"], freeze, meta["research_freeze_sha256"],
            meta["research_base_sha"], main_sha, proof_path, sha256_file(proof_path),
            frozen,
        )
        preview = preview_phase0(ROOT, frozen, scratch / "preview")
        (output / "integration-freeze.json").write_bytes(canonical_json_bytes(manifest))
        (output / "phase0-preview.json").write_bytes(canonical_json_bytes(preview))
        require(preview.get("status") == "DISPOSABLE_ONLY_NOT_PUBLISHED",
                "PHASE0_PREVIEW_STATUS_MISMATCH")
        result = {
            "status": "PASS", "school_key": meta["school_key"],
            "runtime_head": git("rev-parse", "HEAD").stdout.strip(),
            "runtime_tree": git("rev-parse", "HEAD^{tree}").stdout.strip(),
            "protected_main_sha": main_sha, "control_authority_sha": control,
            "freeze_sha256": meta["research_freeze_sha256"],
            "accepted_canonical_ids": sorted(expected_ids),
            "identity_counts": report["canonical_identity_census"]["counts"],
            "venue_counts": report["global_venue_reconciliation"]["counts"],
            "stage1_independent_reproduction": "PASS",
            "integration_freeze": manifest["status"],
            "phase0_preview": preview["status"],
            "mutation_authority": "NONE",
        }
        require(git("ls-remote", "origin", "refs/heads/main").stdout.split()[0] == main_sha,
                "PROTECTED_MAIN_MOVED_DURING_CANDIDATE_REPLAY")
        require(not git("status", "--porcelain").stdout.strip(), "TRACKED_CANDIDATE_DRIFT")
        (output / "result.json").write_bytes(canonical_json_bytes(result))
        print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
