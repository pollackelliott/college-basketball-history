"""Exact owner-authorized Gonzaga pre-Freeze exception compatibility."""
import hashlib
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import onboarding_hardening as hardening


class GonzagaStage4AcceptanceCompatibilityTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.package = Path(self.temp.name) / "fixture.zip"
        self.package.write_bytes(b"exact fixture bytes")
        self.digest = hashlib.sha256(self.package.read_bytes()).hexdigest()
        self.rows = [
            dict(source_game_id=gid, source_program_key="gonzaga",
                 played_result=result, team_score=team, opponent_score=opp,
                 normalization_status="RESEARCH_ACCEPTED", source_page="accepted source",
                 notes="retained conflicting score evidence")
            for gid, (result, team, opp) in hardening._GONZAGA_REVIEWED_PARTIAL_SCORES.items()
        ]
        gid, day, venue = hardening._GONZAGA_REVIEWED_HOME
        self.rows.append(dict(source_game_id=gid, source_program_key="gonzaga",
            game_date=day, curated_venue_name=venue, curated_site_type="SOURCE_PROGRAM_HOME",
            normalized_opponent_key="montana-state", team_score="70", opponent_score="66",
            played_result="W", normalization_status="RESEARCH_ACCEPTED"))
        self.rows += [dict(source_game_id=f"other-{i}", source_program_key="gonzaga",
                           team_score="10", opponent_score="20") for i in range(558)]

    def verify(self, school="gonzaga", package=None):
        with patch.object(hardening, "_GONZAGA_REVIEWED_PACKAGE_SHA256", self.digest):
            return hardening.reviewed_stage4_acceptance_exceptions(
                package or self.package, school_key=school, games=self.rows)

    def test_exact_authority_preserves_all_rows(self):
        before = [dict(row) for row in self.rows]
        partial, home = self.verify()
        self.assertEqual(partial, set(hardening._GONZAGA_REVIEWED_PARTIAL_SCORES))
        self.assertEqual(home, {hardening._GONZAGA_REVIEWED_HOME})
        self.assertEqual(self.rows, before)

    def test_exact_original_and_date_only_successor_digests(self):
        self.assertEqual(hardening._GONZAGA_REVIEWED_PACKAGE_SHA256,
                         "b381f695be214779e9617ca5c561c13e2d9593f79feeb5edec6f6b5ef18d7658")
        self.assertEqual(hardening._GONZAGA_REVIEWED_DATE_SUCCESSOR_SHA256,
                         "808e7a987c0362ed91a390c527d530a86ac704b5caa14dacce013bad64c5ac73")
        for digest in (hardening._GONZAGA_REVIEWED_PACKAGE_SHA256,
                       hardening._GONZAGA_REVIEWED_DATE_SUCCESSOR_SHA256):
            with self.subTest(digest=digest), patch.object(hardening, "sha256_file", return_value=digest):
                partial, home = hardening.reviewed_stage4_acceptance_exceptions(
                    self.package, school_key="gonzaga", games=self.rows)
                self.assertEqual(partial, set(hardening._GONZAGA_REVIEWED_PARTIAL_SCORES))
                self.assertEqual(home, {hardening._GONZAGA_REVIEWED_HOME})
                self.rows[0]["team_score"] = "99"
                try:
                    with self.assertRaises(hardening.WorkflowError):
                        hardening.reviewed_stage4_acceptance_exceptions(
                            self.package, school_key="gonzaga", games=self.rows)
                finally:
                    self.rows[0]["team_score"] = hardening._GONZAGA_REVIEWED_PARTIAL_SCORES[
                        self.rows[0]["source_game_id"]][1]
        with patch.object(hardening, "sha256_file", return_value="f" * 64):
            self.assertEqual(hardening.reviewed_stage4_acceptance_exceptions(
                self.package, school_key="gonzaga", games=self.rows), (set(), set()))

    def test_wrong_school_wrong_package_and_directory_not_eligible(self):
        self.assertEqual(self.verify("other"), (set(), set()))
        self.assertEqual(self.verify(package=Path(self.temp.name)), (set(), set()))
        self.package.write_bytes(b"changed source evidence")
        self.assertEqual(self.verify(), (set(), set()))

    def test_partial_population_scores_outcome_and_evidence_fail_closed(self):
        for change in ({"team_score": "99"}, {"opponent_score": "20"},
                       {"played_result": "L"}, {"source_page": ""},
                       {"notes": ""}, {"normalization_status": "PENDING"}):
            with self.subTest(change=change):
                before = dict(self.rows[0])
                self.rows[0].update(change)
                with self.assertRaises(hardening.WorkflowError):
                    self.verify()
                self.rows[0] = before
        self.rows[-1]["team_score"] = ""
        with self.assertRaises(hardening.WorkflowError):
            self.verify()

    def test_home_exception_must_be_exact(self):
        for change in ({"game_date": "1956-01-14"}, {"curated_venue_name": "Spokane Coliseum"},
                       {"curated_site_type": "NEUTRAL"}, {"normalized_opponent_key": "other"},
                       {"team_score": "71"}, {"played_result": "L"}):
            with self.subTest(change=change):
                before = dict(self.rows[9])
                self.rows[9].update(change)
                with self.assertRaises(hardening.WorkflowError):
                    self.verify()
                self.rows[9] = before

    def test_duplicate_missing_and_foreign_rows_rejected(self):
        self.rows[-1] = dict(self.rows[0])
        with self.assertRaises(hardening.WorkflowError):
            self.verify()
        self.rows.pop()
        with self.assertRaises(hardening.WorkflowError):
            self.verify()


if __name__ == "__main__":
    unittest.main()
