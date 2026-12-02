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
