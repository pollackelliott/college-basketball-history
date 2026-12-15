#!/usr/bin/env python3
"""Read-only candidate-runtime replay of a hash-bound expansion startup intent.

Use the already accepted control/Freeze authority and permanent Stage 1,
Integration Freeze and Phase 0 preview entrypoints. This is not the mutation
coordinator: it cannot queue a request, acquire a lock, publish or merge.
"""
from __future__ import annotations

import argparse
import hashlib
import subprocess
import sys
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
from expansion_identity_dispositions import (
    KIND as DISPOSITION_KIND, DEFERRED, load_frozen_identity_bindings,
    validate_disposition_reference,
)
from expansion_implementation_stage1 import PACKAGE_FILES, read_csv_at_git
from game_assertion_store import read_game_assertions_at_git


def require(condition, reason):
    if not condition:
        raise RuntimeError(reason)


def body_value(body, key, pattern, *, required=False):
    values = re.findall(r"(?m)^" + key + r"=(" + pattern + r")\s*$", body)
    require(len(values) <= 1 and (not required or len(values) == 1), "EXACT_BINDING_REQUIRED:" + key)
    return values[0] if values else None


def read_disposition_authority(body, intent):
    commit = body_value(body, "EXPANSION_CANDIDATE_DISPOSITION_COMMIT", "[0-9a-f]{40}")
    if commit is None:
        return None, None, None
    blob = body_value(body, "EXPANSION_CANDIDATE_DISPOSITION_BLOB", "[0-9a-f]{40}", required=True)
    path = body_value(body, "EXPANSION_CANDIDATE_DISPOSITION_PATH", "[A-Za-z0-9_./-]+", required=True)
    main = body_value(body, "EXPANSION_CANDIDATE_MAIN_SHA", "[0-9a-f]{40}", required=True)
    approved = body_value(body, "EXPANSION_CANDIDATE_APPROVED_SOURCE_IDS", "[A-Za-z0-9_,-]+", required=True).split(",")
    deferred = body_value(body, "EXPANSION_CANDIDATE_DEFERRED_SOURCE_IDS", "[A-Za-z0-9_,-]+", required=True).split(",")
    require(".." not in path and path.startswith(".remote-implementation/diagnostics/"),
            "DISPOSITION_APPROVAL_PATH_INVALID")
    git("fetch", "--no-tags", "origin", commit)
    require(git("rev-parse", commit + ":" + path).stdout.strip() == blob,
            "DISPOSITION_APPROVAL_BLOB_MISMATCH")
    raw = git("show", commit + ":" + path, text=False).stdout
    packet = json.loads(raw)
    require(packet.get("observed_protected_main_sha") == main
            and packet.get("observed_control_sha") == body_value(body, "EXPANSION_CANDIDATE_CONTROL_SHA", "[0-9a-f]{40}", required=True)
            and packet.get("school_key") == intent["school_key"]
            and packet.get("freeze_sha256") == intent["research_freeze_sha256"],
            "DISPOSITION_APPROVAL_AUTHORITY_MISMATCH")
    digest = hashlib.sha256(raw).hexdigest()
    reference = dict(authority_kind=DISPOSITION_KIND, school_key=intent["school_key"],
                     freeze_sha256=intent["research_freeze_sha256"], approval_main_sha=main,
                     path=path, sha256=digest, owner_checkpoint_sha256=digest,
                     approval_checkpoint_commit=commit, approval_checkpoint_git_blob=blob,
                     approved_identity_source_ids=sorted(approved), deferred_source_ids=sorted(deferred),
                     approved_source_game_ids=sorted(approved + deferred))
    validate_disposition_reference(reference, school=intent["school_key"], freeze_sha=intent["research_freeze_sha256"])
    return raw, reference, packet


def verify_projected_dispositions(preview_dir, manifest, preview, output, main):
    school = manifest["school_key"]
    receipt = manifest["owner_preintegration_correction"]
    with tempfile.TemporaryDirectory(prefix="expansion-disposition-validation-") as temp:
        candidate = Path(temp) / "candidate"
        git("worktree", "add", "--detach", str(candidate), main)
        try:
            for name in PACKAGE_FILES:
                shutil.copyfile(preview_dir / name, candidate / "schools" / school / name)
            for relative in preview["global_reference_preview_sha256"]:
                shutil.copyfile(preview_dir / "references" / Path(relative).name, candidate / relative)
            manifest_path = candidate / ".onboarding" / school / "integration-freeze.json"
            manifest_path.parent.mkdir(parents=True, exist_ok=True)
            manifest_path.write_bytes(canonical_json_bytes(manifest))
            # This is the exact shared resolver used by Stage 2 and sealed ingest.
            from expansion_implementation_stage1 import csv_rows
            sources = csv_rows((preview_dir / "source-games.csv").read_bytes(), "preview sources")[1]
            canonical = read_csv_at_git(ROOT, main, "data/canonical/games.csv")
            assertions = read_game_assertions_at_git(ROOT, main, read_csv_at_git)
            bindings = load_frozen_identity_bindings(candidate, school, sources, canonical, assertions)
            expected = {row["source_game_id"]: row["canonical_game_id"] for row in receipt["identity_assignments"]}
            require(bindings == expected, "DOWNSTREAM_IDENTITY_BINDINGS_MISMATCH")
            require(len(sources) == receipt["counts"]["admitted_combined_source_games"],
                    "DOWNSTREAM_ADMITTED_POPULATION_MISMATCH")
            if preview.get("scope_mutation_authorized"):
                cp = subprocess.run([sys.executable, str(ROOT / "tools" / "build_site_data.py"), str(candidate),
                                     "--apply", "--pending-opponent-display-school", school],
                                    capture_output=True, text=True)
                (output / "scope-projection.log").write_text(cp.stdout + cp.stderr)
                require(cp.returncode == 0, "CANDIDATE_SCOPE_PROJECTION_FAILED")
            cp = subprocess.run([sys.executable, str(ROOT / "tools" / "validate_data.py"), str(candidate)],
                                capture_output=True, text=True)
            (output / "repository-validation.log").write_text(cp.stdout + cp.stderr)
            require(cp.returncode == 0 and "PASS" in cp.stdout, "CANDIDATE_REPOSITORY_VALIDATION_FAILED")
            return {"bindings": len(bindings), "deferred": len(receipt["deferred_claims"]),
                    "admitted_source_count": len(sources), "repository_validation": "PASS"}
        finally:
            git("worktree", "remove", "--force", str(candidate))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    body = os.environ.get("EXPANSION_CANDIDATE_PR_BODY", "")
    controls = re.findall(r"(?m)^EXPANSION_CANDIDATE_CONTROL_SHA=([0-9a-f]{40})\s*$", body)
    id_lists = re.findall(r"(?m)^EXPANSION_CANDIDATE_EXPECTED_IDS=([A-Za-z0-9_-]+(?:,[A-Za-z0-9_-]+)*)\s*$", body)
    require(len(controls) == len(id_lists) == 1, "EXACT_CANDIDATE_BINDINGS_REQUIRED")
    control = controls[0]
    expected_ids = [] if id_lists[0] == "NONE" else id_lists[0].split(",")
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
    disposition_raw, disposition_ref, disposition_packet = read_disposition_authority(body, intent)
    if disposition_ref is not None:
        # Only a read-only candidate replay may rebind the old intent to the
        # exact newly approved current main. The original transport is unchanged.
        intent = dict(intent, expected_protected_main_sha=disposition_ref["approval_main_sha"])
    # A read-only replay may explicitly bind a stale diagnostic intent to a
    # newer protected main. Do not change its transport or any live request.
    replay_main = body_value(body, "EXPANSION_CANDIDATE_MAIN_SHA", "[0-9a-f]{40}")
    if replay_main is not None and disposition_ref is None:
        require(git("merge-base", "--is-ancestor",
                    intent["expected_protected_main_sha"], replay_main,
                    check=False).returncode == 0, "CANDIDATE_MAIN_NOT_DESCENDANT")
        intent = dict(intent, expected_protected_main_sha=replay_main)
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
    # Replay an existing accepted identity-disposition sidecar byte-for-byte,
    # rather than inventing a replacement approval. A separately reachable
    # hash-bound venue authority may be supplied for the candidate-only proof.
    if intent.get("owner_correction") is not None:
        require(disposition_ref is None, "DUPLICATE_DISPOSITION_AUTHORITY")
        disposition_ref = intent["owner_correction"]
        validate_disposition_reference(disposition_ref, school=meta["school_key"],
                                       freeze_sha=meta["research_freeze_sha256"])
        disposition_raw = git("show", meta["transport_commit"] + ":" + disposition_ref["path"],
                              text=False).stdout
        require(hashlib.sha256(disposition_raw).hexdigest() == disposition_ref["sha256"],
                "EXISTING_DISPOSITION_HASH_MISMATCH")
        disposition_packet = json.loads(disposition_raw)
    require(not intent.get("venue_reconciliation"),
            "DUPLICATE_OR_UNSUPPORTED_VENUE_AUTHORITY")
    venue_commit = body_value(body, "EXPANSION_CANDIDATE_VENUE_COMMIT", "[0-9a-f]{40}")
    venue_raw = None
    if venue_commit is not None:
        venue_path = body_value(body, "EXPANSION_CANDIDATE_VENUE_PATH", "[A-Za-z0-9_./-]+", required=True)
        venue_blob = body_value(body, "EXPANSION_CANDIDATE_VENUE_BLOB", "[0-9a-f]{40}", required=True)
        venue_digest = body_value(body, "EXPANSION_CANDIDATE_VENUE_SHA256", "[0-9a-f]{64}", required=True)
        require(venue_path.startswith(".remote-implementation/") and ".." not in venue_path,
                "VENUE_APPROVAL_PATH_INVALID")
        git("fetch", "--no-tags", "origin", venue_commit)
        require(git("rev-parse", venue_commit + ":" + venue_path).stdout.strip() == venue_blob,
                "VENUE_APPROVAL_BLOB_MISMATCH")
        venue_raw = git("show", venue_commit + ":" + venue_path, text=False).stdout
        require(hashlib.sha256(venue_raw).hexdigest() == venue_digest,
                "VENUE_APPROVAL_HASH_MISMATCH")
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
        sidecar_kwargs = {}
        stage1_sidecar_kwargs = {}
        if disposition_ref is not None:
            owner_path = scratch / "owner-dispositions.json"
            owner_path.write_bytes(disposition_raw)
            ref_path = scratch / "owner-reference.json"
            ref_path.write_bytes(canonical_json_bytes(disposition_ref))
            sidecar_kwargs = dict(owner_correction_path=owner_path, owner_correction_reference=disposition_ref)
            stage1_sidecar_kwargs = dict(owner_correction_path=owner_path, owner_correction_reference_path=ref_path)
        if venue_raw is not None:
            candidate_venue = scratch / "venue-reconciliation.json"
            candidate_venue.write_bytes(venue_raw)
            sidecar_kwargs["venue_reconciliation_path"] = candidate_venue
        _run_stage1(**kw, output=a, **stage1_sidecar_kwargs)
        report = _run_stage1(**kw, output=b, **stage1_sidecar_kwargs)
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
        distinct = body_value(body, "EXPANSION_CANDIDATE_EXPECTED_DISTINCT_IDS",
                              "[A-Za-z0-9_-]+(?:,[A-Za-z0-9_-]+)*")
        if distinct is not None:
            expected_distinct = distinct.split(",")
            actual_distinct = sorted(r["source_game_id"] for r in report["canonical_identity_census"]["game_rows"]
                                     if r["classification"] == "PROVISIONAL_NEW_CANONICAL"
                                     and r["match_method"] == "DISTINCT_FROZEN_COHORT_FULL_SCORE_CLAIMS")
            require(actual_distinct == sorted(set(expected_distinct)),
                    "EXACT_DISTINCT_COHORT_CENSUS_MISMATCH")
        if disposition_ref is not None:
            disposition_receipt = report["owner_preintegration_correction"]
            require(disposition_receipt["counts"] == disposition_packet["counts"], "EXACT_DISPOSITION_COUNTS_MISMATCH")
            require(sorted(row["source_game_id"] for row in disposition_receipt["identity_assignments"]) == disposition_ref["approved_identity_source_ids"], "EXACT_APPROVED_IDENTITY_POPULATION_MISMATCH")
            require(sorted(row["source_game_id"] for row in disposition_receipt["deferred_claims"]) == disposition_ref["deferred_source_ids"], "EXACT_DEFERRED_CLAIM_POPULATION_MISMATCH")
            require(report["canonical_identity_census"]["counts"][DEFERRED] == len(disposition_ref["deferred_source_ids"]), "DEFERRED_IDENTITY_COUNT_MISMATCH")
            (output / "owner-disposition-receipt.json").write_bytes(canonical_json_bytes(disposition_receipt))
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
            frozen, **sidecar_kwargs,
        )
        preview_dir = scratch / "preview"
        preview = preview_phase0(ROOT, frozen, preview_dir)
        disposition_validation = (verify_projected_dispositions(preview_dir, manifest, preview, output, main_sha)
                                  if disposition_ref is not None else None)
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
            **({"identity_disposition_validation": disposition_validation}
               if disposition_validation is not None else {}),
            "mutation_authority": "NONE",
        }
        require(git("ls-remote", "origin", "refs/heads/main").stdout.split()[0] == main_sha,
                "PROTECTED_MAIN_MOVED_DURING_CANDIDATE_REPLAY")
        require(not git("status", "--porcelain").stdout.strip(), "TRACKED_CANDIDATE_DRIFT")
        (output / "result.json").write_bytes(canonical_json_bytes(result))
        print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
