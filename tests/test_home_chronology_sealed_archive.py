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


    def scope_successor_manifest(self, *, widening):
        from home_chronology_applicability import ORDINARY, chronology_applicability
        from integration_freeze_guard import (build_source_game_semantic_snapshot,
                                              semantic_snapshot_sha256)
        school = self.repo / "schools" / self.school
        for name in ("conferences.csv", "notes.md", "opponents.csv"):
            (school / name).write_text("fixture\n")
        (school / "source-games.csv").write_text("source_game_id,game_date\ngame-1,2020-01-01\n")
        snapshot = build_source_game_semantic_snapshot(school / "source-games.csv")
        semantic = semantic_snapshot_sha256(snapshot)
        members = {name: hashlib.sha256((school / name).read_bytes()).hexdigest()
                   for name in ("conferences.csv", "notes.md", "opponents.csv",
                                "source-games.csv", "source-notes.md", "venues.csv")}
        self.manifest["package_member_sha256"] = members
        self.manifest["history_scope"].update(
            history_start_season="1905-1906", history_scope_basis="fixture",
            history_scope_intervals="", history_scope_notes="fixture",
            top_level_scope_reference={})
        self.manifest["program_alias_mapping"] = []
        self.manifest["conference_mapping"] = []
        self.manifest["source_game_semantic_guard"] = {
            "schema_version": 1, "snapshot": snapshot, "snapshot_sha256": semantic}
        original = chronology_applicability(
            school_key=self.school, workflow_kind=ORDINARY, actual_zip_sha256="d"*64,
            research_base_sha=self.fixture.base)
        lineage = {
            "kind": "SCOPE_SUCCESSOR_CHRONOLOGY_LINEAGE_V1",
            "school_key": self.school, "research_base_sha": self.fixture.base,
            "original_zip_sha256": "d"*64, "candidate_zip_sha256": "c"*64,
            "predecessor_commit_sha": "e"*40, "predecessor_member_sha256": members,
            "current_main_venues_sha256": "1"*64, "scope_spec_sha256": "2"*64,
            "scope_replay_proof_sha256": "3"*64, "original_applicability": original,
            "accounting_status": "MECHANICALLY_READY"}
        scope = {field: "a"*64 for field in (
            "scope_supersession_spec_sha256", "superseded_phase0_successor_sha256",
            "superseded_successor_sha256", "superseded_successor_verification_sha256",
            "superseded_integration_freeze_sha256", "superseded_semantic_snapshot_sha256",
            "retained_source_game_ids_sha256", "excluded_source_game_ids_sha256",
            "predecessor_retained_semantic_sha256", "proof_sha256")}
        scope.update(schema_version=1, authority_kind="OWNER_AND_CONTROL_CENTER_SUPERSESSION",
                     retained_semantic_equivalence="PASS", research_base_sha=self.fixture.base,
                     target_predecessor_sha="e"*40, original_research_zip_sha256="d"*64,
                     candidate_zip_sha256="c"*64, candidate_semantic_sha256=semantic,
                     excluded_source_game_count=0 if widening else 1)
        if widening:
            scope["postseal_widening"] = {
                "kind": "POSTSEAL_SCOPE_WIDENING_V1", "old_release_authority": "SUPERSEDED",
                "prior_approved_plan_sha256": "f"*64,
                "fresh_stage2_required": True, "fresh_gate1_required": True,
                "fresh_seal_required": True, "fresh_gate2_required": True,
                "prior_sealed_decisions": {
                    "kind": "PRIOR_SEALED_DECISIONS_CARRY_FORWARD_EVIDENCE",
                    "reuse_as_release_authority": False,
                    "fresh_stage2_decision_equivalence_required": True,
                    "approved_plan_sha256": "f"*64}}
        self.manifest.update(workflow_kind="PRE_PUBLICATION_SCOPE_SUPERSESSION",
                             scope_supersession=scope,
                             principal_chronology_applicability=dict(
                                 original, status="AUTHENTICATED_SCOPE_SUCCESSOR",
                                 scope_successor_lineage=lineage))

    def test_scope_successor_seal_and_nested_copy_share_exact_authority(self):
        from onboard_school import copy_repository
        from home_chronology_publication_authority import ordinary_seal_authority
        for widening in (False, True):
            with self.subTest(widening=widening):
                self.scope_successor_manifest(widening=widening)
                approved, digest = self.approve()
                verify_approved_plan(self.repo, approved, digest)
                with tempfile.TemporaryDirectory() as tmp:
                    destination = Path(tmp) / "copy"
                    copy_repository(self.repo, destination, school_key=self.school)
                    copied = destination / self.freeze.relative_to(self.repo)
                    self.assertEqual(copied.read_bytes(), self.freeze.read_bytes())
                    self.assertEqual(ordinary_seal_authority(destination, self.school),
                                     approved[SEALED_FIELD])

    def test_scope_successor_rejects_tampered_authority_at_both_consumers(self):
        from onboard_school import copy_repository
        self.scope_successor_manifest(widening=True)
        original = copy.deepcopy(self.manifest)
        cases = (
            ("unknown kind", lambda m: m.update(workflow_kind="UNKNOWN")),
            ("missing marker", lambda m: m.pop("workflow_kind")),
            ("missing lineage", lambda m: m["principal_chronology_applicability"].pop("scope_successor_lineage")),
            ("wrong original", lambda m: m["scope_supersession"].update(original_research_zip_sha256="9"*64)),
            ("wrong candidate", lambda m: m.update(research_zip_sha256="9"*64)),
            ("wrong predecessor", lambda m: m["scope_supersession"].update(target_predecessor_sha="9"*40)),
            ("changed semantic hash", lambda m: m["scope_supersession"].update(candidate_semantic_sha256="9"*64)),
            ("missing proof", lambda m: m.pop(PROOF_FIELD)),
            ("stale Gate 1", lambda m: m["scope_supersession"]["postseal_widening"].update(fresh_gate1_required=False)),
            ("prior release reused", lambda m: m["scope_supersession"]["postseal_widening"]["prior_sealed_decisions"].update(reuse_as_release_authority=True)),
        )
        for name, mutate in cases:
            with self.subTest(name=name):
                self.manifest = copy.deepcopy(original)
                mutate(self.manifest)
                with self.assertRaisesRegex(WorkflowError, "scope successor"):
                    self.approve()
                with tempfile.TemporaryDirectory() as tmp:
                    destination = Path(tmp) / "copy"
                    with self.assertRaisesRegex(WorkflowError, "scope successor"):
                        copy_repository(self.repo, destination, school_key=self.school)
                    self.assertFalse(destination.exists())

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
        from primary_home_history import build_lifecycle_payload
        feed = build_lifecycle_payload(self.repo, [self.school])
        self.assertEqual([row["venue_id"] for row in feed["teams"][self.school]],
                         ["VEN-000001", "VEN-000002", "VEN-000001"])
        # An actual approved addition still requires the complete suffix.
        # Exact original bytes alone cannot satisfy that approved plan.
        for altered in (staged, applied.replace(b"exact owner-approved site", b"unapproved basis"),
                        applied.replace(b"facility history", b"altered history", 1),
                        applied + b"\n"):
            venues.write_bytes(altered)
            with self.assertRaisesRegex(ValueError, "outside exact sealed"):
                verify_archived_chronology(self.repo, approved, staged_venues_bytes=staged)
            with self.assertRaisesRegex(ValueError, "outside exact sealed"):
                build_lifecycle_payload(self.repo, [self.school])

    def test_lifecycle_generation_and_deployment_proof_without_sidecars(self):
        from unittest.mock import patch
        from primary_home_history import FEED_PATH, build_lifecycle_payload, verify_lifecycle_feed
        import release_school
        approved, _ = self.approve()
        staged = (self.repo / "schools" / self.school / "venues.csv").read_bytes()
        archive = archive_approved_plan(self.repo, approved, chronology_preapply_venues=staged)
        self.freeze.unlink()
        feed = build_lifecycle_payload(self.repo, [self.school])
        self.assertEqual([row["display_years"] for row in feed["teams"][self.school]],
                         ["1950–1960", "1960–1970", "1970–1980"])
        self.assertEqual([row["venue_id"] for row in feed["teams"][self.school]],
                         ["VEN-000001", "VEN-000002", "VEN-000001"])
        path = self.repo / FEED_PATH
        path.parent.mkdir(parents=True)
        path.write_text(json.dumps(feed), encoding="utf-8")
        self.assertEqual(build_lifecycle_payload(self.repo, [self.school]), feed)
        self.assertEqual(verify_lifecycle_feed(self.repo, self.school, approved_plan=approved)["status"], "PASS")
        # No additions: the exact frozen file is sufficient, but even a blank
        # appended line is not authorized. No extra naming registry required.
        self.assertFalse((self.repo / "data/reference/venue-names.csv").exists())
        venues = self.repo / "schools" / self.school / "venues.csv"
        venues.write_bytes(staged + b"\n")
        with self.assertRaisesRegex(ValueError, "outside exact sealed"):
            build_lifecycle_payload(self.repo, [self.school])
        venues.write_bytes(staged)
        with patch.object(release_school, "remote_json", return_value=feed) as remote:
            proof = release_school.preview_chronology_check(self.repo, self.school, "b"*40, "https://preview.example")
            self.assertEqual(proof["status"], "PASS")
            remote.assert_called_once_with("https://preview.example/data/primary-home-history.json?release=" + "b"*40)
        for relative in ("manifest.json", "programs.json", f"teams/{self.school}.json"):
            target = path.parent / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text("{}")
        with patch.object(release_school, "remote_json", side_effect=lambda url:
                          feed if "/primary-home-history.json?" in url else {}):
            checked = release_school.production_data_check(self.repo, self.school, "b"*40, [])
            self.assertIn("/data/primary-home-history.json", checked)
        bad = copy.deepcopy(feed)
        bad["teams"][self.school].pop()
        with patch.object(release_school, "remote_json", return_value=bad):
            with self.assertRaisesRegex(WorkflowError, "Preview.*differs"):
                release_school.preview_chronology_check(self.repo, self.school, "b"*40, "https://preview.example")
        with patch.object(release_school, "remote_json", side_effect=lambda url:
                          bad if "/primary-home-history.json?" in url else {}):
            with self.assertRaisesRegex(WorkflowError, "production JSON differs"):
                release_school.production_data_check(self.repo, self.school, "b"*40, [])
        path.write_text(json.dumps(bad))
        with self.assertRaisesRegex(ValueError, "differs from authenticated projection"):
            verify_lifecycle_feed(self.repo, self.school, approved_plan=approved)
        path.write_text(json.dumps(feed))
        raw = archive.read_bytes()
        archive.unlink()
        with self.assertRaisesRegex(ValueError, "required sealed chronology archive absent"):
            build_lifecycle_payload(self.repo, [self.school])
        archive.write_bytes(raw + b"\n")
        with self.assertRaisesRegex(ValueError, "archive differs"):
            build_lifecycle_payload(self.repo, [self.school])

    def test_provisional_expansion_retains_exact_inherited_feed(self):
        from primary_home_history import FEED_PATH, build_lifecycle_payload
        path = self.repo / FEED_PATH
        path.parent.mkdir(parents=True)
        prior = {"schema_version": 1, "teams": {self.school: [{"venue_id": "inherited"}]},
                 "annotation_overrides": {self.school: [{"name": "accepted display"}]}}
        path.write_text(json.dumps(prior))
        self.assertEqual(build_lifecycle_payload(self.repo, [self.school], pending_school=self.school), prior)
        with self.assertRaisesRegex(ValueError, "required sealed chronology archive absent"):
            build_lifecycle_payload(self.repo, [self.school])

    def test_legacy_generation_unchanged_without_chronology_archive(self):
        from primary_home_history import build_payload, build_lifecycle_payload
        (self.repo / "schools" / self.school / "source-notes.md").write_text("# Legacy")
        del self.manifest[PROOF_FIELD]
        approved, _ = self.approve()
        archive_approved_plan(self.repo, approved)
        self.assertEqual(build_payload(self.repo, [self.school]), build_lifecycle_payload(self.repo, [self.school]))

    def test_zero_delta_feed_requires_exact_target_only_change(self):
        import subprocess
        from primary_home_history import FEED_PATH, build_lifecycle_payload, verify_zero_delta_feed_boundary
        path = self.repo / FEED_PATH
        path.parent.mkdir(parents=True)
        prior = {"schema_version": 1, "teams": {"other": [{"venue_id": "untouched"}]}}
        path.write_text(json.dumps(prior))
        def git(*args):
            return subprocess.check_output(["git", "-C", str(self.repo),
                "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid", *args])
        git("init", "-q")
        git("add", FEED_PATH)
        git("commit", "-qm", "fixture predecessor")
        approved, _ = self.approve()
        archive_approved_plan(self.repo, approved)
        generated = build_lifecycle_payload(self.repo, [self.school])
        generated["teams"]["other"] = prior["teams"]["other"]
        path.write_text(json.dumps(generated))
        verify_zero_delta_feed_boundary(self.repo, self.school, approved)
        generated["teams"]["other"] = []
        path.write_text(json.dumps(generated))
        with self.assertRaisesRegex(ValueError, "changed another school"):
            verify_zero_delta_feed_boundary(self.repo, self.school, approved)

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
