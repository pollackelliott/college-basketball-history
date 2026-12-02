"""Bind ordinary Phase 0 chronology into actual permanent approval and archive."""
import copy
import hashlib
import json
import tempfile
import unittest
from pathlib import Path

import test_home_chronology_publication_authority as fixtures
from test_home_chronology_publication_authority import render, accounting_block
from home_chronology_publication_authority import SEALED_FIELD, PROOF_FIELD
from onboarding_plan import (approve_plan, archive_approved_plan, canonical_json,
                             input_fingerprint, sha256_text, verify_approved_plan, WorkflowError)


class OrdinarySealedArchiveTests(unittest.TestCase):
    def setUp(self):
        fixture = fixtures.PublicationAuthorityTests()
        fixture.setUp()
        self.fixture = fixture
        self.school = fixture.school
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.repo = Path(self.tmp.name)
        school = self.repo / 'schools' / self.school
        school.mkdir(parents=True)
        notes = accounting_block(fixture.declaration).encode()
        venues = render(fixture.staged)
        (school / 'source-notes.md').write_bytes(notes)
        (school / 'venues.csv').write_bytes(venues)
        registry = self.repo / 'data/reference/venues.csv'
        registry.parent.mkdir(parents=True)
        registry.write_bytes(render(fixture.registry))
        self.freeze = self.repo / '.onboarding' / self.school / 'integration-freeze.json'
        self.freeze.parent.mkdir(parents=True)
        self.manifest = {'schema_version': 2, 'school_key': self.school, 'status': 'INTEGRATION_FROZEN',
                         'research_base_sha': fixture.base, 'integration_base_sha': 'b'*40,
                         'origin_main_sha': 'b'*40, 'research_zip_sha256': 'c'*64,
                         'history_scope': {'history_scope_status': 'OWNER_CONFIRMED'},
                         'package_member_sha256': {'source-notes.md': hashlib.sha256(notes).hexdigest(),
                                                   'venues.csv': hashlib.sha256(venues).hexdigest()},
                         'venue_mapping': fixture.mappings + [{'venue_key': 'arena-b', 'research_venue_id': 'VEN-000002',
                                                              'final_venue_key': 'arena-b', 'final_venue_id': 'VEN-000002'}],
                         PROOF_FIELD: fixture.prove()}
        self.plan = self.freeze.parent / 'plan.json'
        self.review = self.freeze.parent / 'review.csv'
        self.review.write_text('decision_id\n')

    def approve(self, **extra):
        self.freeze.write_text(json.dumps(self.manifest))
        plan = {'school_key': self.school, 'decisions': [], 'input_fingerprint': input_fingerprint(self.repo, self.school), **extra}
        self.plan.write_text(json.dumps(plan))
        return approve_plan(self.repo, self.plan, self.review, 'fixture-owner', approved_at='2026-12-02T00:00:00Z')

    def test_real_approval_and_archive_bind_exact_proof(self):
        approved, digest = self.approve()
        self.assertEqual(approved[SEALED_FIELD]['identity_proof'], self.manifest[PROOF_FIELD])
        self.assertEqual(approved[SEALED_FIELD]['integration_freeze_sha256'], hashlib.sha256(self.freeze.read_bytes()).hexdigest())
        self.assertIn(self.freeze.relative_to(self.repo).as_posix(), approved['input_fingerprint']['files'])
        verify_approved_plan(self.repo, approved, digest)
        path = archive_approved_plan(self.repo, approved)
        self.assertEqual(json.loads(path.read_bytes()), approved)
        self.assertEqual(archive_approved_plan(self.repo, approved), path)
        path.write_text('different')
        with self.assertRaisesRegex(WorkflowError, 'overwrite sealed chronology archive'):
            archive_approved_plan(self.repo, approved)

    def test_applied_archive_survives_without_ignored_freeze(self):
        from home_chronology_publication_authority import verify_archived_chronology
        approved, _ = self.approve()
        staged = (self.repo / "schools" / self.school / "venues.csv").read_bytes()
        archive = archive_approved_plan(self.repo, approved, chronology_preapply_venues=staged)
        self.freeze.unlink()
        proof = verify_archived_chronology(self.repo, approved, staged_venues_bytes=staged)
        self.assertEqual(proof["status"], "PASS")
        self.assertEqual(proof["workflow"], "ORDINARY_RESEARCH")
        self.assertEqual(proof["archive_sha256"], hashlib.sha256(archive.read_bytes()).hexdigest())
        venues = self.repo / "schools" / self.school / "venues.csv"
        venues.write_bytes(staged + b"\n")
        with self.assertRaisesRegex(ValueError, "outside exact sealed"):
            verify_archived_chronology(self.repo, approved, staged_venues_bytes=staged)
        venues.write_bytes(staged)
        archive.write_text("{}")
        with self.assertRaisesRegex(ValueError, "differs from exact approved"):
            verify_archived_chronology(self.repo, approved, staged_venues_bytes=staged)

    def test_exact_owner_sealed_game_site_suffix_preserves_all_original_venues(self):
        from home_chronology_publication_authority import verify_archived_chronology
        from onboarding_plan import _apply_sealed_game_site_venue_relationship_patches
        from venue_reference import REQUIRED_VENUE_COLUMNS, REQUIRED_NAME_COLUMNS, normalized_venue_name
        f = self.fixture
        for row in f.frozen + f.staged:
            row.update(aliases="", city="Example", state="VA",
                       first_assigned_game="", last_assigned_game="")
        for row in f.registry:
            row.update({name: row.get(name, "") for name in REQUIRED_VENUE_COLUMNS})
            row.update(display_name=row["venue_key"].title(), city="Example", state="VA")
        new = {name: "" for name in REQUIRED_VENUE_COLUMNS}
        new.update(venue_key="tournament-hall", venue_id="VEN-000003",
                   display_name="Tournament Hall", city="Example", state="VA")
        f.registry.append(new)
        refs = self.repo / "data/reference"
        (refs / "venues.csv").write_bytes(render(f.registry))
        names = []
        for venue in f.registry:
            row = {name: "" for name in REQUIRED_NAME_COLUMNS}
            row.update(venue_id=venue["venue_id"], venue_name=venue["display_name"],
                       normalized_name=normalized_venue_name(venue["display_name"]),
                       name_type="PROJECT_DISPLAY")
            names.append(row)
        (refs / "venue-names.csv").write_bytes(render(names))
        venues = self.repo / "schools" / self.school / "venues.csv"
        staged = render(f.staged)
        venues.write_bytes(staged)
        self.manifest["package_member_sha256"]["venues.csv"] = hashlib.sha256(staged).hexdigest()
        self.manifest[PROOF_FIELD] = f.prove()
        approved, _ = self.approve()
        # This synthetic seal represents an already-approved exact game-site
        # delta. The real appender and independent existing suffix verifier
        # must agree; the original principal chronology remains untouched.
        approved["decisions"] = [{
            "decision_id": "fixture-1", "category": "discrepancy",
            "decision": "NORMALIZE_SOURCE_TO_CANONICAL",
            "source_game_id": "fixture-game", "source_game_date": "1975-01-01",
            "resolution_basis": "exact owner-approved site",
            "source_patch": {"curated_venue_name": "Tournament Hall", "city": "Example", "state": "VA"},
            "venue_relationship_patch": {"venue_id": "VEN-000003", "venue_key": "tournament-hall"},
        }]
        approved.pop("approved_plan_hash")
        approved["approved_plan_hash"] = sha256_text(canonical_json(approved))
        self.assertEqual(_apply_sealed_game_site_venue_relationship_patches(self.repo, approved), 1)
        applied = venues.read_bytes()
        self.assertTrue(applied.startswith(staged))
        archive_approved_plan(self.repo, approved, chronology_preapply_venues=staged)
        self.freeze.unlink()
        proof = verify_archived_chronology(self.repo, approved, staged_venues_bytes=staged)
        self.assertEqual(proof["sealed_game_site_additions"], 1)
        for altered in (applied.replace(b"exact owner-approved site", b"unapproved basis"),
                        applied.replace(b"facility history", b"altered history", 1),
                        applied + b"\n"):
            venues.write_bytes(altered)
            with self.assertRaisesRegex(ValueError, "outside exact sealed"):
                verify_archived_chronology(self.repo, approved, staged_venues_bytes=staged)

    def test_missing_proof_blocks_approval(self):
        del self.manifest[PROOF_FIELD]
        with self.assertRaisesRegex(WorkflowError, 'identity proof absent'):
            self.approve()

    def test_proof_cannot_replace_phase0_mappings(self):
        self.manifest['venue_mapping'][0] = dict(self.manifest['venue_mapping'][0], final_venue_id='VEN-999999')
        with self.assertRaisesRegex(WorkflowError, 'differs from ordinary Phase 0 venue mapping'):
            self.approve()

    def test_rehashed_plan_cannot_replace_or_omit_proof(self):
        approved, _ = self.approve()
        for omit in (True, False):
            altered = copy.deepcopy(approved)
            if omit:
                del altered[SEALED_FIELD]
            else:
                altered[SEALED_FIELD]['research_zip_sha256'] = 'f'*64
            del altered['approved_plan_hash']
            altered['approved_plan_hash'] = sha256_text(canonical_json(altered))
            with self.assertRaisesRegex(WorkflowError, 'differs from Phase 0 proof'):
                verify_approved_plan(self.repo, altered, altered['approved_plan_hash'])

    def test_preflight_cannot_supply_authority(self):
        with self.assertRaisesRegex(WorkflowError, 'preflight cannot supply'):
            self.approve(**{SEALED_FIELD: {}})

    def test_staged_member_drift_blocks_archive(self):
        approved, _ = self.approve()
        notes = self.repo / 'schools' / self.school / 'source-notes.md'
        notes.write_bytes(notes.read_bytes()+b'\n')
        with self.assertRaisesRegex(WorkflowError, 'member hash mismatch'):
            archive_approved_plan(self.repo, approved)

    def test_revised_expansion_fails_closed_without_preview_transport(self):
        self.manifest['kind'] = 'ALL_HISTORY_EXPANSION_INTEGRATION_FREEZE'
        with self.assertRaisesRegex(WorkflowError, 'authenticated Phase 0 preview transport'):
            self.approve()

    def test_legacy_approval_and_archive_have_no_new_field(self):
        (self.repo / 'schools' / self.school / 'source-notes.md').write_text('# Legacy sources\n')
        del self.manifest[PROOF_FIELD]
        approved, digest = self.approve()
        self.assertNotIn(SEALED_FIELD, approved)
        verify_approved_plan(self.repo, approved, digest)
        self.assertEqual(json.loads(archive_approved_plan(self.repo, approved).read_bytes()), approved)


if __name__ == '__main__':
    unittest.main()
