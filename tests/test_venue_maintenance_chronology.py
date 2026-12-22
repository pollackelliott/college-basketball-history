"""Exact maintenance compatibility, preserving original sealed chronology."""
import copy
import json
import unittest
from unittest.mock import patch

import test_home_chronology_sealed_archive as sealed_fixture
from test_home_chronology_publication_authority import render
from test_venue_identity_transaction import write_csv
import venue_identity_transaction as transaction
from home_chronology_publication_authority import archived_publication_accounting, PROOF_FIELD
from onboarding_plan import archive_approved_plan
from venue_maintenance_chronology import digest, receipt_path


class MaintenanceChronologyTests(unittest.TestCase):
    def setUp(self):
        self.fixture = sealed_fixture.OrdinarySealedArchiveTests()
        self.fixture.setUp()
        self.addCleanup(self.fixture.doCleanups)
        f = self.fixture.fixture
        self.repo = self.fixture.repo
        self.school = self.fixture.school
        self.venues = self.repo / "schools" / self.school / "venues.csv"
        for row in f.frozen + f.staged:
            row.update(city="Example", state="VA", aliases="")
        for group in (f.frozen, f.staged):
            row = dict(group[0])
            row.update(venue_id="VEN-000003", venue_key="duplicate",
                       canonical_name="Neutral gym", city="Test City", state="Island",
                       relationship_type="NEUTRAL_SITE", relationship_start="",
                       relationship_end="", relationship_date_precision="",
                       site_rule="NEUTRAL", source_basis="literal site evidence", notes="literal")
            group.append(row)
        for row in f.registry:
            row.update(city="Example", state="VA", display_name=row["venue_key"],
                       source_basis="", notes="")
        f.registry.extend([
            dict(venue_key="duplicate", venue_id="VEN-000003", city="Test City",
                 state="Island", display_name="Neutral gym", source_basis="evidence", notes=""),
            dict(venue_key="survivor", venue_id="VEN-000004", city="Test City",
                 state="Territory", display_name="Neutral gym", source_basis="evidence", notes="")])
        self.before = render(f.staged)
        self.venues.write_bytes(self.before)
        self.fixture.manifest["package_member_sha256"]["venues.csv"] = digest(self.before)
        self.fixture.manifest[PROOF_FIELD] = f.prove()
        (self.repo / "data/reference/venues.csv").write_bytes(render(f.registry))
        write_csv(self.repo / "data/reference/venue-names.csv",
                  ["venue_id", "venue_name", "normalized_name", "name_type", "notes"],
                  [{"venue_id": "VEN-000004", "venue_name": "Neutral gym",
                    "normalized_name": "neutralgym", "name_type": "PROJECT_DISPLAY", "notes": ""},
                   {"venue_id": "VEN-000003", "venue_name": "Neutral gym",
                    "normalized_name": "neutralgym", "name_type": "PROJECT_DISPLAY", "notes": ""}])
        write_csv(self.repo / "data/canonical/games.csv",
                  ["canonical_game_id", "venue_id", "venue_key", "site_city", "site_state", "notes"],
                  [{"canonical_game_id": "G1", "venue_id": "VEN-000003", "venue_key": "duplicate",
                    "site_city": "Test City", "site_state": "Island", "notes": ""}])
        self.approved, _ = self.fixture.approve()
        self.archive = archive_approved_plan(self.repo, self.approved, chronology_preapply_venues=self.before)
        self.archive_before = self.archive.read_bytes()
        self.freeze_before = self.fixture.freeze.read_bytes()
        self.spec = self.repo / "data/reconciliation/venue-identity-maintenance/sample.json"
        self.spec.parent.mkdir(parents=True)
        self.spec.write_text(json.dumps({"schema_version": 1,
            "geography_corrections": [{"venue_id": "VEN-000003", "venue_key": "duplicate",
                "from_city": "Test City", "from_state": "Island", "to_city": "Test City",
                "to_state": "Territory", "expected_canonical_rows": 1, "expected_school_rows": 1,
                "resolution_basis": "fixture exact geography"}],
            "merges": [{"absorbed_venue_id": "VEN-000003", "survivor_venue_id": "VEN-000004",
                "expected_canonical_rows": 1, "expected_school_rows": 1,
                "resolution_basis": "fixture exact duplicate"}]}))
        self.receipt = self.repo / receipt_path(self.spec.relative_to(self.repo))
        self.plan = transaction.build_plan(self.repo, self.spec)
        self.assertEqual(self.plan["blockers"], [])

    def apply(self):
        return transaction.apply_transaction(self.repo, self.spec, self.plan["plan_sha256"], run_validation=False)

    def accounting(self):
        return archived_publication_accounting(self.repo, self.school)

    def test_mixed_replay_preserves_sealed_accounting_and_freeze(self):
        expected = self.accounting()
        self.apply()
        self.assertTrue(self.receipt.is_file())
        self.assertEqual(self.accounting(), expected)
        self.assertEqual(self.archive.read_bytes(), self.archive_before)
        self.assertEqual(self.fixture.freeze.read_bytes(), self.freeze_before)
        self.assertIn(b"survivor,VEN-000004", self.venues.read_bytes())
        self.assertNotIn(b"duplicate,VEN-000003", self.venues.read_bytes())

    def test_missing_receipt_and_unrelated_ledger_drift_fail_closed(self):
        self.apply()
        after = self.venues.read_bytes()
        receipt = self.receipt.read_bytes()
        self.receipt.unlink()
        with self.assertRaisesRegex(ValueError, "outside exact sealed"):
            self.accounting()
        self.receipt.write_bytes(receipt)
        for raw in (after + b"\\n", after.replace(b"facility history", b"invented history"),
                    after.replace(b"1950", b"1951"), after.replace(b"literal site evidence", b"invented site evidence")):
            with self.subTest(raw=raw[-50:]):
                self.venues.write_bytes(raw)
                with self.assertRaises(ValueError):
                    self.accounting()

    def test_plan_spec_or_receipt_tamper_fails_closed(self):
        self.apply()
        raw = self.receipt.read_bytes()
        doc = json.loads(raw)
        doc["plan"]["merges"][0]["city"] = "Wrong"
        self.receipt.write_text(json.dumps(doc))
        with self.assertRaisesRegex(ValueError, "plan hash mismatch"):
            self.accounting()
        self.receipt.write_bytes(raw)
        self.spec.write_text(self.spec.read_text() + " ")
        with self.assertRaisesRegex(ValueError, "spec hash mismatch"):
            self.accounting()

    def test_game_site_delta_rejected_and_transaction_rolled_back(self):
        self.venues.write_bytes(self.before.replace(b"NEUTRAL_SITE", b"GAME_SITE"))
        old = self.venues.read_bytes()
        plan = transaction.build_plan(self.repo, self.spec)
        with self.assertRaisesRegex(ValueError, "principal or sealed GAME_SITE"):
            transaction.apply_transaction(self.repo, self.spec, plan["plan_sha256"], run_validation=False)
        self.assertEqual(self.venues.read_bytes(), old)
        self.assertFalse(self.receipt.exists())

    def test_validation_failure_removes_receipt_and_restores_ledger(self):
        with patch.object(transaction, "_run_validation"), patch.object(
                transaction, "_run_site_refresh", side_effect=transaction.TransactionError("fixture fail")):
            with self.assertRaisesRegex(transaction.TransactionError, "fixture fail"):
                transaction.apply_transaction(self.repo, self.spec, self.plan["plan_sha256"])
        self.assertEqual(self.venues.read_bytes(), self.before)
        self.assertFalse(self.receipt.exists())


if __name__ == "__main__":
    unittest.main()
