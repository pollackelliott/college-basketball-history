"""Exact terminal source-accounting publication preserves uncertainty, not counts."""
import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from build_site_data import validated_terminal_accounting
from publish_historical_season_coverage import (
    HEADING, TERMINAL_ACCOUNTING_AUTHORITY, integrate_approved_coverage,
)
from research_stage1_owner_source_accounting import terminal_record


class TerminalAccountingPublicationTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.repo = Path(temporary.name)
        self.school = "fresno-state"
        self.notes = self.repo / "schools" / self.school / "source-notes.md"
        self.notes.parent.mkdir(parents=True)
        self.registry = self.repo / TERMINAL_ACCOUNTING_AUTHORITY
        self.registry.parent.mkdir(parents=True)
        self.registry.write_bytes((ROOT / TERMINAL_ACCOUNTING_AUTHORITY).read_bytes())
        self.payload = {
            "schema_version": 1,
            "school_key": self.school,
            "terminal_source_accounting_uncertainties": [terminal_record()],
            "identified_games_only": True,
            "carry_through_research_freeze_implementation_and_publication": True,
        }
        self.write_notes()

    def write_notes(self):
        self.notes.write_text(
            HEADING + "\n\n" + chr(96) * 3 + "json\n"
            + json.dumps(self.payload, indent=2, sort_keys=True)
            + "\n" + chr(96) * 3 + "\n", encoding="utf-8"
        )

    def snapshot(self):
        return {p.relative_to(self.repo): p.read_bytes()
                for p in self.repo.rglob("*") if p.is_file()}

    def test_exact_record_noop_and_public_caveat(self):
        before = self.snapshot()
        games = {"1965-1966": [{"result": "W"}] * 21 + [{"result": "L"}] * 7}
        saved_games = copy.deepcopy(games)
        result = integrate_approved_coverage(self.repo, self.school)
        self.assertEqual(result["status"], "VERIFIED_TERMINAL_SOURCE_ACCOUNTING_UNCERTAINTY")
        self.assertEqual(result["anonymous_games_created"], 0)
        self.assertEqual(integrate_approved_coverage(self.repo, self.school), result)
        published = validated_terminal_accounting(self.repo, self.school, games)[0]
        self.assertEqual(published["season_label"], "1965-1966")
        self.assertEqual(published["reported_institutional_record"]["games"], 29)
        self.assertEqual(published["identified_source_record"]["games"], 28)
        self.assertEqual(published["note"], terminal_record()["publication_caveat"])
        self.assertTrue(published["independent_additional_loss_possible"])
        self.assertFalse(published["unidentified_game_count_asserted"])
        self.assertNotIn("unidentified_record", published)
        self.assertNotIn("mechanical_delta", published)
        self.assertEqual(games, saved_games)
        self.assertEqual(self.snapshot(), before)

    def test_unauthorized_variants_fail_closed(self):
        for field, value in (
            ("unidentified_game_count_asserted", True),
            ("anonymous_games_created", 1),
            ("independent_additional_loss_possible", False),
            ("publication_caveat", "An extra game occurred."),
            ("owner_disposition", "unapproved"),
            ("season", "1964-65"),
        ):
            with self.subTest(field=field):
                original = copy.deepcopy(self.payload)
                self.payload["terminal_source_accounting_uncertainties"][0][field] = value
                self.write_notes()
                with self.assertRaisesRegex(ValueError, "PAYLOAD_AUTHORITY_MISMATCH"):
                    integrate_approved_coverage(self.repo, self.school)
                with self.assertRaisesRegex(ValueError, "PAYLOAD_AUTHORITY_MISMATCH"):
                    validated_terminal_accounting(self.repo, self.school, {"1965-1966": [{}]})
                self.payload = original

    def test_mixed_empty_or_duplicate_payload_rejected(self):
        for field, value in (
            ("coverage", []),
            ("accounting_contradictions", []),
            ("terminal_source_accounting_uncertainties", []),
            ("terminal_source_accounting_uncertainties", [terminal_record(), terminal_record()]),
        ):
            with self.subTest(field=field, value=value):
                original = copy.deepcopy(self.payload)
                self.payload[field] = value
                self.write_notes()
                with self.assertRaisesRegex(ValueError, "PAYLOAD_AUTHORITY_MISMATCH"):
                    integrate_approved_coverage(self.repo, self.school)
                self.payload = original

    def test_wrong_school_or_registry_rejected(self):
        wrong = self.repo / "schools" / "example" / "source-notes.md"
        wrong.parent.mkdir(parents=True)
        wrong.write_bytes(self.notes.read_bytes())
        with self.assertRaisesRegex(ValueError, "PAYLOAD_AUTHORITY_MISMATCH"):
            integrate_approved_coverage(self.repo, "example")
        registry = json.loads(self.registry.read_text())
        registry["cases"][0]["source_explicit_missing_game_count"] = True
        self.registry.write_text(json.dumps(registry))
        with self.assertRaisesRegex(ValueError, "OWNER_AUTHORITY_MISMATCH"):
            integrate_approved_coverage(self.repo, self.school)
        self.registry.unlink()
        with self.assertRaisesRegex(ValueError, "OWNER_AUTHORITY_MISSING"):
            integrate_approved_coverage(self.repo, self.school)

    def test_no_phantom_season(self):
        with self.assertRaisesRegex(ValueError, "lacks documented canonical games"):
            validated_terminal_accounting(self.repo, self.school, {})

    def test_empty_ordinary_payload_still_rejected(self):
        self.payload = {"schema_version": 1, "coverage": []}
        self.write_notes()
        with self.assertRaisesRegex(ValueError, "HISTORICAL_ACCOUNTING_PAYLOAD_EMPTY"):
            integrate_approved_coverage(self.repo, self.school)


if __name__ == "__main__":
    unittest.main()
