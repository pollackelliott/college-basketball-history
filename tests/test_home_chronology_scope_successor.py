import hashlib
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import home_chronology_applicability as policy
from remote_implementation_scope_supersession import (
    SPEC_KIND, build_scope_superseded_package, deterministic_package_zip_bytes,
    verify_scope_successor_chronology_lineage,
)
from remote_implementation_io import Stop


class ScopeSuccessorChronologyTests(unittest.TestCase):
    def setUp(self):
        self.school = "air-force"
        self.base = policy.LEGACY_FREEZES[0]["research_base_sha"]
        self.members = {
            "source-games.csv": b"source_game_id,season_label,source_opponent_label,curated_venue_name\ng1,1950-1951,Old College,Arena A\ng2,1960-1961,Old College,Arena A\n",
            "opponents.csv": b"source_opponent_label,games_with_source_label\nOld College,2\n",
            "conferences.csv": b"start_season,end_season\n1950-1951,\n",
            "venues.csv": b"source_program_key,venue_key,venue_id,canonical_name,relationship_type,relationship_start,relationship_end,relationship_date_precision\nair-force,arena-a,VEN-000001,Arena A,PRIMARY_HOME,1950,Present,YEAR\n",
            "notes.md": b"# Notes\n",
            "source-notes.md": b"# Sources\n",
        }
        self.globals = b"venue_key,venue_id\narena-a,VEN-000001\n"
        self.spec = {"schema_version": 1, "kind": SPEC_KIND, "school_key": self.school,
                     "old_scope": "1950-51+", "new_scope": "1960-61+", "history_start_season": "1960-1961",
                     "authority_statement": "fixture owner scope ruling", "excluded_source_game_ids": ["g1"],
                     "expected_source_game_count_before": 2, "expected_source_game_count_after": 1}
        self.original = deterministic_package_zip_bytes(self.members)
        self.original_hash = hashlib.sha256(self.original).hexdigest()
        self.legacy = dict(policy.LEGACY_FREEZES[0], zip_sha256=self.original_hash)
        self.candidate = self.rebuild(self.members)

    def rebuild(self, members):
        candidate, _ = build_scope_superseded_package(members, self.globals, self.spec, school_key=self.school)
        return deterministic_package_zip_bytes(candidate)

    def verify(self, **changes):
        args = dict(original_zip=self.original, predecessor_members=self.members, candidate_zip=self.candidate,
                    current_main_venues=self.globals, spec=self.spec, school_key=self.school,
                    research_base_sha=self.base, expected_original_sha256=self.original_hash,
                    predecessor_commit_sha="a" * 40)
        with patch.object(policy, "LEGACY_FREEZES", (self.legacy,)):
            return verify_scope_successor_chronology_lineage(**(args | changes))

    def test_real_replay_binds_distinct_candidate_and_original(self):
        proof = self.verify()
        self.assertEqual(proof["original_applicability"]["status"], "AUTHENTICATED_LEGACY_FREEZE")
        self.assertEqual(proof["candidate_zip_sha256"], hashlib.sha256(self.candidate).hexdigest())
        self.assertNotEqual(proof["candidate_zip_sha256"], proof["original_zip_sha256"])
        self.assertEqual(proof["accounting_status"], "NOT_EVALUATED")
        self.assertEqual(len(proof["predecessor_member_sha256"]), 6)

    def test_tampered_candidate_rejected(self):
        with self.assertRaisesRegex(Stop, "CANDIDATE_REPLAY_MISMATCH"):
            self.verify(candidate_zip=self.candidate + b"changed")

    def test_claimed_original_digest_not_sufficient(self):
        with self.assertRaisesRegex(Stop, "ORIGINAL_HASH_MISMATCH"):
            self.verify(original_zip=self.original + b"changed")

    def test_predecessor_population_drift_rejected(self):
        members = dict(self.members, **{"source-games.csv": self.members["source-games.csv"].replace(b"g1,", b"g3,")})
        with self.assertRaisesRegex(Stop, "SOURCE_ID_DRIFT"):
            self.verify(predecessor_members=members)

    def test_unrecognized_original_cannot_use_legacy_lineage(self):
        unknown = deterministic_package_zip_bytes(dict(self.members, **{"notes.md": b"# Different archive\n"}))
        with self.assertRaisesRegex(Stop, "ACCOUNTING_BLOCKED"):
            self.verify(original_zip=unknown, expected_original_sha256=hashlib.sha256(unknown).hexdigest())

    def test_predecessor_invented_accounting_rejected(self):
        from home_chronology_accounting import accounting_block
        members = dict(self.members, **{"source-notes.md": accounting_block({"invented": True}).encode()})
        with self.assertRaisesRegex(Stop, "ACCOUNTING_DRIFT"):
            self.verify(predecessor_members=members, candidate_zip=self.rebuild(members))

    def test_wrong_base_rejected(self):
        with self.assertRaisesRegex(Stop, "lineage conflict"):
            self.verify(research_base_sha="b" * 40)

    def replay_inputs(self):
        return dict(original_zip=self.original, predecessor_members=self.members,
                    current_main_venues=self.globals, spec=self.spec,
                    expected_original_sha256=self.original_hash, predecessor_commit_sha="a" * 40)

    def test_derived_archive_requires_internal_replay_at_intake(self):
        import tempfile
        import onboarding_hardening as hard
        with tempfile.TemporaryDirectory() as tmp, patch.object(policy, "LEGACY_FREEZES", (self.legacy,)), patch.object(
                hard, "research_portfolio_report", return_value={"status": "PASS"}) as gate:
            path = Path(tmp) / "candidate.zip"
            path.write_bytes(self.candidate)
            hard.chronology_bound_research_report(path, school_key=self.school, research_base_sha=self.base)
            self.assertTrue(gate.call_args.kwargs["require_home_chronology_accounting"])
            result = hard.chronology_bound_research_report(path, school_key=self.school,
                research_base_sha=self.base, scope_successor_replay=self.replay_inputs())
            self.assertFalse(gate.call_args.kwargs["require_home_chronology_accounting"])
            self.assertEqual(result["principal_chronology_applicability"]["scope_successor_lineage"], self.verify())

    def test_intake_replays_actual_bytes_not_claimed_lineage(self):
        import tempfile
        import onboarding_hardening as hard
        with tempfile.TemporaryDirectory() as tmp, patch.object(policy, "LEGACY_FREEZES", (self.legacy,)):
            path = Path(tmp) / "candidate.zip"
            path.write_bytes(self.candidate + b"changed")
            with self.assertRaisesRegex(hard.WorkflowError, "CANDIDATE_REPLAY_MISMATCH"):
                hard.chronology_bound_research_report(path, school_key=self.school,
                    research_base_sha=self.base, scope_successor_replay=self.replay_inputs())
            path.write_bytes(self.candidate)
            with self.assertRaises(hard.WorkflowError):
                hard.chronology_bound_research_report(path, school_key=self.school,
                    research_base_sha=self.base, scope_successor_replay=self.verify())

    def test_original_freeze_must_match_prior_writeahead(self):
        import remote_implementation_scope_supersession_transaction as tx
        request = {"school_key": self.school, "research_checkpoint": {"sha256": self.original_hash, "research_base_sha": self.base}}
        phase0 = {"writeahead_manifest_path": "writeahead.json", "writeahead_manifest_sha256": "c" * 64,
                  "integration_freeze_sha256": "d" * 64}
        writeahead = {"school_key": self.school, "research_checkpoint_sha256": self.original_hash,
                      "research_base_sha": self.base, "integration_freeze_sha256": "d" * 64}
        with patch.object(tx, "_read_json_ref", return_value=(writeahead, b"")) as read:
            tx._verify_original_freeze_binding("a" * 40, phase0, request)
            self.assertEqual(read.call_args.args[1]["sha256"], "c" * 64)
            writeahead["research_checkpoint_sha256"] = "e" * 64
            with self.assertRaisesRegex(Stop, "ORIGINAL_FREEZE_BINDING_MISMATCH"):
                tx._verify_original_freeze_binding("a" * 40, phase0, request)

    def test_internal_adapter_requires_exact_entrypoint_bytes(self):
        import tempfile
        import implementation_stage1_inventory as inventory
        import stage_research_portfolio as staging
        from remote_implementation_io import run_scope_successor_intake
        with tempfile.TemporaryDirectory() as tmp:
            worktree = Path(tmp)
            (worktree / "tools").mkdir()
            for module in (inventory, staging):
                script = worktree / "tools" / Path(module.__file__).name
                script.write_bytes(Path(module.__file__).read_bytes())
                with patch.object(module, "main", return_value=0) as main:
                    result = run_scope_successor_intake([sys.executable, str(script), "fixture"],
                        worktree=worktree, scope_successor_replay=self.replay_inputs())
                    self.assertEqual(result.returncode, 0)
                    self.assertEqual(main.call_args.args[0], ["fixture"])
                    self.assertEqual(main.call_args.kwargs["scope_successor_replay"], self.replay_inputs())
                script.write_bytes(b"changed")
                with self.assertRaisesRegex(Stop, "INTAKE_RUNTIME_MISMATCH"):
                    run_scope_successor_intake([sys.executable, str(script), "fixture"],
                        worktree=worktree, scope_successor_replay=self.replay_inputs())


if __name__ == "__main__":
    unittest.main()
