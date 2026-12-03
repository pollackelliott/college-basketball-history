"""New plan fingerprints bind home chronology runtime and exact revised Freeze."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from expansion_venue_phase0_contract import CONTRACT, ACTIONS
from onboarding_plan import (WorkflowError, canonical_json, input_fingerprint,
                             sha256_text, verify_approved_plan)


class ChronologySealedInputTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.repo = Path(self.tmp.name)
        self.freeze = self.repo / ".onboarding/sample/integration-freeze.json"
        self.freeze.parent.mkdir(parents=True)
        self.manifest = {"venue_relationship_contract": CONTRACT,
                         "venue_support_actions": {action: 0 for action in ACTIONS},
                         "venue_relationship_partition": {"inherited_relationship_count": 1,
                             "appended_relationship_count": 0, "physical_anchor_count": 0,
                             "physical_anchor_indexes": [], "appended_relationships": []},
                         "venue_relationship_rebase_inputs": []}

    def write(self, path, value):
        full = self.repo / path
        full.parent.mkdir(parents=True, exist_ok=True)
        full.write_bytes(value)

    def fingerprint(self):
        return input_fingerprint(self.repo, "sample")

    def seal(self):
        plan = {"school_key": "sample", "input_fingerprint": self.fingerprint()}
        plan["approved_plan_hash"] = sha256_text(canonical_json(plan))
        return plan

    def test_new_plan_binds_chronology_dependencies(self):
        paths = self.fingerprint()["files"]
        for path in ("tools/primary_home_history.py", "tools/home_arena_annotation_overrides.py",
                     "tools/home_chronology_contract.py", "tools/home_chronology_accounting.py",
                     "tools/home_chronology_applicability.py", "tools/expansion_venue_phase0_contract.py",
                     "tools/all_history_expansion_display_successor_guard.py", "data/reference/venues.csv",
                     "data/reference/venue-names.csv"):
            self.assertIn(path, paths)
            self.write(path, b"before")
            approved = self.seal()
            verify_approved_plan(self.repo, approved, approved["approved_plan_hash"])
            self.write(path, b"changed")
            with self.assertRaisesRegex(WorkflowError, "Repository inputs changed"):
                verify_approved_plan(self.repo, approved, approved["approved_plan_hash"])

    def test_exact_revised_freeze_bytes_are_sealed_even_for_zero_anchors(self):
        # Use actual Phase 0 and sealed-plan authority, even though the only
        # principal relationship is inherited and there are no physical anchors.
        from test_home_chronology_expansion_transport import ExpansionTransportTests, sha
        from test_home_chronology_publication_authority import render, accounting_block
        from home_chronology_publication_authority import PROOF_FIELD, SEALED_FIELD
        from remote_implementation_stage2_census import restore_integration_freeze
        from onboarding_plan import approve_plan

        transport = ExpansionTransportTests()
        transport.setUp()
        self.addCleanup(transport.doCleanups)
        fixture = transport.ordinary.fixture
        fixture.frozen = fixture.frozen[:1]
        fixture.staged = fixture.staged[:1]
        fixture.mappings = []
        fixture.declaration["principal_relationships"] = [
            r for r in fixture.declaration["principal_relationships"]
            if r["identity"][1] == "arena-b"
        ]
        notes = accounting_block(fixture.declaration).encode()
        venues = render(fixture.staged)
        school = transport.repo / "schools" / transport.school
        (school / "source-notes.md").write_bytes(notes)
        (school / "venues.csv").write_bytes(venues)
        partition = self.manifest["venue_relationship_partition"]
        census = {"venue_count": 0, "blocker_count": 0,
                  "classification_counts": {}, "rows": []}
        members = {"source-notes.md": sha(notes), "venues.csv": sha(venues)}
        transport.manifest.update(self.manifest)
        transport.manifest.update(venue_reconciliation_census=census,
                                  candidate_member_sha256=members)
        transport.preview.update(
            venue_relationship_partition=partition,
            supplemental_relationship_count=0, supplemental_venue_rows_rebased=0,
            rebased_venue_mapping_count=0, inherited_venue_rows_preserved_without_rebase=1,
            venue_reconciliation_census=census,
            venue_identity_census={"status": "PASS", "blocker_count": 0,
                                   "new_support_count": 0, "rows": []},
            six_file_preview_sha256=members,
        )
        transport.preview[PROOF_FIELD] = fixture.prove()
        raw, preview = transport.raw()
        freeze = restore_integration_freeze(transport.repo, transport.school, raw,
                                             phase0_preview_bytes=preview)
        plan = {"school_key": transport.school, "decisions": [],
                "input_fingerprint": input_fingerprint(transport.repo, transport.school)}
        transport.ordinary.plan.write_text(json.dumps(plan))
        approved, digest = approve_plan(
            transport.repo, transport.ordinary.plan, transport.ordinary.review,
            "fixture-owner", approved_at="2026-12-02T00:00:00Z",
        )
        self.assertIn(freeze.relative_to(transport.repo).as_posix(),
                      approved["input_fingerprint"]["files"])
        self.assertEqual(approved[SEALED_FIELD]["integration_freeze_sha256"], sha(raw))
        verify_approved_plan(transport.repo, approved, digest)
        freeze.write_bytes(raw + b"\n")
        with self.assertRaisesRegex(WorkflowError, "Repository inputs changed"):
            verify_approved_plan(transport.repo, approved, digest)
        freeze.unlink()
        with self.assertRaisesRegex(WorkflowError, "Repository inputs changed"):
            verify_approved_plan(transport.repo, approved, digest)

    def test_revised_freeze_without_original_declaration_rejected(self):
        self.freeze.write_text(json.dumps(self.manifest))
        approved = self.seal()
        with self.assertRaisesRegex(WorkflowError, "no original declaration"):
            verify_approved_plan(self.repo, approved, approved["approved_plan_hash"])

    def test_missing_restoration_blocks_new_plan(self):
        del self.manifest["venue_relationship_rebase_inputs"]
        self.freeze.write_text(json.dumps(self.manifest))
        with self.assertRaisesRegex(WorkflowError, "mandatory relationship restoration"):
            self.fingerprint()

    def test_legacy_ignored_freeze_transport_is_unchanged(self):
        self.freeze.write_text(json.dumps({"kind": "ALL_HISTORY_EXPANSION_INTEGRATION_FREEZE",
                                          "venue_support_actions": {"NEW_SUPPLEMENTAL": 1}}))
        self.assertNotIn(self.freeze.relative_to(self.repo).as_posix(), self.fingerprint()["files"])


if __name__ == "__main__":
    unittest.main()
