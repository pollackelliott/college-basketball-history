"""Revised expansion preview transport binds exact bytes to ordinary seal machinery."""
import copy
import hashlib
import json
import subprocess
import unittest
from pathlib import Path
from unittest.mock import patch

import test_home_chronology_sealed_archive as ordinary_fixtures
from test_home_chronology_publication_authority import render, accounting_block
from expansion_venue_phase0_contract import ACTIONS, CONTRACT, frozen_relationship_rebase_inputs
from home_chronology_publication_authority import (
    PROOF_FIELD, SEALED_FIELD, validate_expansion_preview_binding,
)
from remote_implementation_stage2_census import authenticated_chronology_preview_bytes, restore_integration_freeze
from remote_implementation_io import Stop
from onboarding_plan import archive_approved_plan, verify_approved_plan, WorkflowError
from onboard_school import copy_repository


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


class ExpansionTransportTests(unittest.TestCase):
    def setUp(self):
        ordinary = ordinary_fixtures.OrdinarySealedArchiveTests()
        ordinary.setUp()
        self.addCleanup(ordinary.doCleanups)
        self.ordinary = ordinary
        self.repo = ordinary.repo
        self.school = ordinary.school
        f = ordinary.fixture
        # Place the inherited row first, then the two added tenures of the
        # single physical anchor. Rebase representation only.
        f.frozen = [f.frozen[i] for i in (1, 0, 2)]
        f.staged = [f.staged[i] for i in (1, 0, 2)]
        for row in f.frozen + f.staged:
            row.update(city="Example", state="VA")
        self.frozen_venues = render(f.frozen)
        self.staged_venues = render(f.staged)
        school = self.repo / "schools" / self.school
        (school / "venues.csv").write_bytes(self.staged_venues)
        self.notes = (school / "source-notes.md").read_bytes()
        partition = {"inherited_relationship_count": 1, "appended_relationship_count": 2,
            "physical_anchor_count": 1, "physical_anchor_indexes": [1], "appended_relationships": [
                {"index": 1, "action": "NEW_SUPPLEMENTAL", "venue_key": "provisional-a"},
                {"index": 2, "action": "ADD_SUPPLEMENTAL_RELATIONSHIP", "venue_key": "provisional-a"}]}
        census = {"venue_count": 1, "blocker_count": 0, "classification_counts": {"SAFE_REPRESENTATION_REUSE": 1},
                  "rows": [{"venue_key": "provisional-a", "classification": "SAFE_REPRESENTATION_REUSE"}]}
        self.manifest = {"kind": "ALL_HISTORY_EXPANSION_INTEGRATION_FREEZE", "status": "INTEGRATION_FROZEN",
            "school_key": self.school, "research_base_sha": f.base, "protected_main_sha": "b"*40,
            "research_freeze_zip_sha256": "c"*64, "venue_relationship_contract": CONTRACT,
            "venue_relationship_partition": partition,
            "venue_relationship_rebase_inputs": frozen_relationship_rebase_inputs(f.frozen, partition),
            "venue_support_actions": {a: int(a in {"NEW_SUPPLEMENTAL", "ADD_SUPPLEMENTAL_RELATIONSHIP"}) for a in ACTIONS},
            "venue_reconciliation_census": census,
            "candidate_member_sha256": {"source-notes.md": sha(self.notes), "venues.csv": sha(self.frozen_venues)}}
        self.preview = {"kind": "ALL_HISTORY_EXPANSION_PHASE0_DISPOSABLE_PREVIEW", "status": "DISPOSABLE_ONLY_NOT_PUBLISHED",
            "school_key": self.school, "research_base_sha": f.base, "protected_main_sha": "b"*40,
            "venue_relationship_contract": CONTRACT, "venue_relationship_partition": copy.deepcopy(partition),
            "supplemental_relationship_count": 2, "supplemental_venue_rows_rebased": 1, "rebased_venue_mapping_count": 1,
            "inherited_venue_rows_preserved_without_rebase": 1, "venue_reconciliation_census": copy.deepcopy(census),
            "venue_identity_census": {"status": "PASS", "blocker_count": 0, "new_support_count": 1,
                "rows": [{"venue_key": "provisional-a"}]},
            "global_venue_registration_count": 0, "new_global_venue_ids_and_keys": [],
            "authorized_live_mutation": False, "branch_published": False, "lock_acquired": False,
            "six_file_preview_sha256": {"source-notes.md": sha(self.notes), "venues.csv": sha(self.staged_venues)},
            PROOF_FIELD: f.prove()}

    def raw(self):
        freeze = json.dumps(self.manifest, indent=2).encode() + b"\n"
        self.preview["integration_freeze_sha256"] = sha(freeze)
        return freeze, json.dumps(self.preview, indent=3).encode() + b"\n"

    def archive_bytes(self, freeze, preview, *, expected=None):
        # Real synthetic Git object lookup, not a mock of git_show_bytes.
        if not (self.repo / ".git").exists():
            subprocess.run(["git", "init", "-q", str(self.repo)], check=True)
        path = self.repo / "archive/phase0-preview.json"
        path.parent.mkdir(exist_ok=True)
        path.write_bytes(preview)
        def git(*args):
            return subprocess.check_output(["git", "-C", str(self.repo), "-c", "user.name=Fixture", "-c",
                "user.email=fixture@example.invalid", *args], stderr=subprocess.STDOUT).decode().strip()
        git("add", "archive/phase0-preview.json")
        git("commit", "--allow-empty", "-qm", "Synthetic preview")
        return authenticated_chronology_preview_bytes(git("rev-parse", "HEAD"), "archive/writeahead-manifest.json",
            {"sidecars": {"phase0-preview.json": sha(preview) if expected is None else expected}}, freeze, source_repo=self.repo)

    def test_real_guarded_intent_requires_exact_chronology_proof(self):
        from all_history_expansion_integration import (
            MANIFEST_NAME, PACKAGE_FILES, STAGE1_REPORT, canonical_bytes, IntegrationAuthorityError,
        )
        from all_history_expansion_remote_contract import authenticate_intent, MUTABLE_GLOBALS
        frozen = self.repo / "frozen"; frozen.mkdir()
        preview = self.repo / "preview"; preview.mkdir()
        (preview / "references").mkdir()
        for name in PACKAGE_FILES:
            (frozen / name).write_bytes(b"fixture\n")
            (preview / name).write_bytes(b"fixture\n")
        for folder, venues in ((frozen, self.frozen_venues), (preview, self.staged_venues)):
            (folder / "venues.csv").write_bytes(venues)
            (folder / "source-notes.md").write_bytes(self.notes)
        for name in MUTABLE_GLOBALS:
            (preview / "references" / Path(name).name).write_bytes(b"fixture\n")
        (preview / "references/venues.csv").write_bytes(render(self.ordinary.fixture.registry))
        stage1 = canonical_bytes({"census": {"venue_relationship_contract": CONTRACT,
            "venue_relationship_partition": self.manifest["venue_relationship_partition"]}})
        (frozen / STAGE1_REPORT).write_bytes(stage1)
        self.manifest.update(stage1_report_sha256=sha(stage1), independent_stage1_proof_sha256="e"*64,
            candidate_member_sha256={n: sha((frozen / n).read_bytes()) for n in PACKAGE_FILES},
            tracked_mutation="NONE", release_authority=False, venue_reconciliation=None, venue_reconciliation_sha256="",
            canonical_identity_counts={"IDENTITY_REVIEW_BLOCKER": 0},
            global_venue_reconciliation={"GLOBAL_VENUE_IDENTITY_REVIEW_BLOCKER": 0},
            source_preservation={"combined_count": 3, "inherited_count": 1, "supplemental_count": 2})
        self.manifest["manifest_self_fingerprint_sha256"] = ""
        self.manifest["manifest_self_fingerprint_sha256"] = sha(canonical_bytes(self.manifest))
        raw = canonical_bytes(self.manifest)
        (frozen / MANIFEST_NAME).write_bytes(raw)
        self.preview.update(integration_freeze_sha256=sha(raw), source_game_count=3,
            inherited_source_game_count=1, supplemental_source_game_count=2,
            permitted_new_coverage_status="COMPLETE_INSTITUTIONAL", scope_mutation_authorized=False,
            protected_top_level_and_accomplishments="UNCHANGED", venue_reconciliation_sha256="",
            six_file_preview_sha256={n: sha((preview / n).read_bytes()) for n in PACKAGE_FILES},
            global_reference_preview_sha256={n: sha((preview / "references" / Path(n).name).read_bytes()) for n in MUTABLE_GLOBALS})
        request = {"operation": "EXPANSION_PHASE0", "school_key": self.school, "target_branch": "data/sample-onboarding",
            "expected_protected_main_sha": "b"*40, "target_sha": "b"*40, "integration_freeze_sha256": sha(raw),
            "research_freeze_sha256": "c"*64, "stage1_independent_proof_sha256": "e"*64,
            "authority": dict.fromkeys(("owner_gate_1", "owner_gate_2", "release", "stage2_census", "phase0", "recovery", "stage2_sealed_apply"), False)}
        request["authority"]["expansion_phase0"] = True
        def verify():
            (preview / "phase0-preview.json").write_bytes(canonical_bytes(self.preview))
            return authenticate_intent(request=request, current_main="b"*40, current_target="b"*40,
                target_is_ancestor_of_main=True, freeze=frozen, phase0_preview=preview,
                original_research_sha256="c"*64, accepted_stage1_proof_sha256="e"*64,
                exact_freeze_manifest_sha256=sha(raw))
        self.assertEqual(verify()["status"], "RECONCILED_PREPARATION_ONLY")
        del self.preview[PROOF_FIELD]
        with self.assertRaisesRegex(IntegrationAuthorityError, "CHRONOLOGY_PREVIEW_PROOF_INVALID"):
            verify()

    def test_archive_read_and_restore_exact_bytes(self):
        freeze, preview = self.raw()
        raw = self.archive_bytes(freeze, preview)
        self.assertEqual(raw, preview)
        path = restore_integration_freeze(self.repo, self.school, freeze, phase0_preview_bytes=raw)
        self.assertEqual(path.read_bytes(), freeze)
        self.assertEqual(path.with_name("phase0-preview.json").read_bytes(), preview)

    def test_archived_hash_substitution_rejected(self):
        freeze, preview = self.raw()
        with self.assertRaisesRegex(Stop, "SIDECAR_HASH_MISMATCH"):
            self.archive_bytes(freeze, preview, expected="a"*64)

    def test_missing_sidecar_fails_closed(self):
        freeze, _ = self.raw()
        with self.assertRaisesRegex(Stop, "SIDECAR_MISSING"):
            authenticated_chronology_preview_bytes("unused", "archive/writeahead-manifest.json", {}, freeze, source_repo=self.repo)
        with self.assertRaisesRegex(Stop, "TRANSPORT_MISSING"):
            restore_integration_freeze(self.repo, self.school, freeze)

    def test_missing_proof_rejected(self):
        del self.preview[PROOF_FIELD]
        freeze, preview = self.raw()
        with self.assertRaisesRegex(Stop, "BINDING_INVALID"):
            self.archive_bytes(freeze, preview)

    def test_proof_frozen_hash_and_preview_hash_checked(self):
        freeze, preview = self.raw()
        doc = json.loads(preview)
        for target, field in ((doc, "integration_freeze_sha256"), (doc[PROOF_FIELD], "frozen_venues_sha256")):
            old = target[field]
            target[field] = "d"*64
            with self.assertRaisesRegex(ValueError, "binding mismatch|authority mismatch"):
                validate_expansion_preview_binding(freeze, json.dumps(doc).encode(), school_key=self.school)
            target[field] = old

    def test_restore_checks_current_staged_member_bytes(self):
        freeze, preview = self.raw()
        path = self.repo / "schools" / self.school / "venues.csv"
        path.write_bytes(path.read_bytes() + b"\n")
        with self.assertRaisesRegex(Stop, "member hash mismatch"):
            restore_integration_freeze(self.repo, self.school, freeze, phase0_preview_bytes=preview)
        self.assertFalse(self.ordinary.freeze.exists())

    def test_actual_approval_and_archive_bind_preview(self):
        freeze, preview = self.raw()
        restore_integration_freeze(self.repo, self.school, freeze, phase0_preview_bytes=preview)
        self.ordinary.manifest = self.manifest
        # Preserve the same exact raw bytes at approval; fixture's helper uses
        # its own JSON formatting, so invoke the actual approval directly.
        from onboarding_plan import approve_plan, input_fingerprint
        plan = {"school_key": self.school, "decisions": [], "input_fingerprint": input_fingerprint(self.repo, self.school)}
        self.ordinary.plan.write_text(json.dumps(plan))
        approved, digest = approve_plan(self.repo, self.ordinary.plan, self.ordinary.review, "fixture-owner", approved_at="2026-12-02T00:00:00Z")
        self.assertEqual(approved[SEALED_FIELD]["workflow"], "ALL_HISTORY_EXPANSION")
        self.assertEqual(approved[SEALED_FIELD]["phase0_preview_sha256"], sha(preview))
        verify_approved_plan(self.repo, approved, digest)
        archive = archive_approved_plan(self.repo, approved)
        self.assertEqual(json.loads(archive.read_bytes()), approved)
        path = self.ordinary.freeze.with_name("phase0-preview.json")
        path.write_bytes(preview + b"\n")
        with self.assertRaisesRegex(WorkflowError, "Repository inputs changed"):
            verify_approved_plan(self.repo, approved, digest)

    def test_applied_expansion_archive_survives_without_ignored_authority(self):
        from home_chronology_publication_authority import verify_archived_chronology
        from onboarding_plan import approve_plan, input_fingerprint
        freeze, preview = self.raw()
        restore_integration_freeze(self.repo, self.school, freeze, phase0_preview_bytes=preview)
        plan = {"school_key": self.school, "decisions": [],
                "input_fingerprint": input_fingerprint(self.repo, self.school)}
        self.ordinary.plan.write_text(json.dumps(plan))
        approved, _ = approve_plan(self.repo, self.ordinary.plan, self.ordinary.review,
                                   "fixture-owner", approved_at="2026-12-02T00:00:00Z")
        archive_approved_plan(self.repo, approved, chronology_preapply_venues=self.staged_venues)
        self.ordinary.freeze.unlink()
        self.ordinary.freeze.with_name("phase0-preview.json").unlink()
        proof = verify_archived_chronology(self.repo, approved, staged_venues_bytes=self.staged_venues)
        self.assertEqual(proof["workflow"], "ALL_HISTORY_EXPANSION")
        self.assertEqual(proof["status"], "PASS")
        from primary_home_history import build_lifecycle_payload, verify_lifecycle_feed
        feed = build_lifecycle_payload(self.repo, [self.school])
        rows = feed["teams"][self.school]
        self.assertEqual([row["display_years"] for row in rows],
                         ["1950–1960", "1960–1970", "1970–1980"])
        self.assertEqual([row["venue_id"] for row in rows],
                         ["VEN-000001", "VEN-000002", "VEN-000001"])
        self.assertEqual(verify_lifecycle_feed(self.repo, self.school, approved_plan=approved,
                                               payload=feed)["status"], "PASS")

    def test_nested_copy_preserves_exact_preview_after_existing_freeze_validator(self):
        freeze, preview = self.raw()
        restore_integration_freeze(self.repo, self.school, freeze, phase0_preview_bytes=preview)
        destination = self.repo.parent / (self.repo.name + "-copy")
        import shutil
        self.addCleanup(shutil.rmtree, destination, True)
        # The preexisting complete Integration Freeze/Git ancestry check is
        # separately exercised by the Phase 0/display fixtures. Isolate the
        # new copy transport here, without mocking its chronology verification.
        with patch("onboard_school._validated_correction_freeze_bytes", return_value=None), patch(
                "onboard_school._validated_expansion_freeze_bytes", return_value=freeze):
            copy_repository(self.repo, destination, school_key=self.school)
            self.assertEqual((destination / ".onboarding" / self.school / "phase0-preview.json").read_bytes(), preview)
            self.ordinary.freeze.with_name("phase0-preview.json").unlink()
            with self.assertRaisesRegex(WorkflowError, "preview transport blocked"):
                copy_repository(self.repo, destination, school_key=self.school)

    def test_exceptional_display_dry_run_requires_and_restores_exact_preview(self):
        from remote_implementation_stage2_opponent_display import run_normalizer_dry_run
        freeze, preview = self.raw()
        diag = self.repo / "diagnostics"
        with self.assertRaisesRegex(Stop, "TRANSPORT_MISSING"):
            run_normalizer_dry_run(self.repo, self.school, freeze, [], diag)
        # Stop immediately after real restoration, before running the unrelated
        # normalizer. This isolates the repaired transport entry point.
        with patch("remote_implementation_stage2_opponent_display._require_semantic_pass",
                   side_effect=Stop("fixture semantic boundary")):
            with self.assertRaisesRegex(Stop, "fixture semantic boundary"):
                run_normalizer_dry_run(self.repo, self.school, freeze, [], diag,
                                       phase0_preview_bytes=preview)
        self.assertEqual(self.ordinary.freeze.read_bytes(), freeze)
        self.assertEqual(self.ordinary.freeze.with_name("phase0-preview.json").read_bytes(), preview)

    def test_display_regeneration_threads_authenticated_preview(self):
        from remote_implementation_stage2_opponent_display import post_repair_stage2_result
        freeze, preview = self.raw()
        with patch("remote_implementation_stage2_opponent_display.run_stage2_census_tool") as census:
            post_repair_stage2_result(self.repo, self.school, freeze, self.repo / "diagnostics",
                                      phase0_preview_bytes=preview)
        self.assertEqual(census.call_args.kwargs["phase0_preview_bytes"], preview)

    def test_legacy_restore_does_not_require_preview(self):
        raw = b'{"status":"INTEGRATION_FROZEN"}\n'
        self.assertIsNone(authenticated_chronology_preview_bytes("unused", "archive/writeahead.json", {}, raw))
        path = restore_integration_freeze(self.repo, self.school, raw)
        self.assertEqual(path.read_bytes(), raw)
        self.assertFalse(path.with_name("phase0-preview.json").exists())


if __name__ == "__main__":
    unittest.main()
