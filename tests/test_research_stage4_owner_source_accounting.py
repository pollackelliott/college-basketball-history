"""Exact issue #732 Stage 1 handoff compatibility; never allocate an unknown game."""
import io
import json
import sys
import unittest
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import research_stage4 as mod
from research_stage1_owner_source_accounting import canonical, terminal_record


class OwnerSourceAccountingTests(unittest.TestCase):
    member = "stage4-authoring/season-coverage.json"
    base = "087ac5dedc65780b65b7ae8d61e239d2033e2eea"
    digest = "b492f7ee8955ce37aa34fb5330f2ed96d67247bf9e3a392a555991aa004f9278"

    def setUp(self):
        self.payload = {"schema_version": 1, "school_key": "fresno-state",
                        "terminal_source_accounting_uncertainties": [terminal_record()],
                        "identified_games_only": True,
                        "carry_through_research_freeze_implementation_and_publication": True}
        self.raw = canonical(self.payload)
        self.assertEqual(mod.sha256_bytes(self.raw), self.digest)

    def inspect(self, raw, school="fresno-state", base=None, manifested=True):
        buffer = io.BytesIO()
        with zipfile.ZipFile(buffer, "w") as z:
            if raw is not None:
                z.writestr(self.member, raw)
        manifest = {"files": {self.member: {"sha256": self.digest}} if manifested else {}}
        with zipfile.ZipFile(buffer) as z:
            return mod._aggregate_coverage_payload(z, "", manifest,
                                                   school_key=school,
                                                   research_base_sha=self.base if base is None else base)

    def test_exact_authority_retains_uncertainty(self):
        payload, defects, summary = self.inspect(self.raw)
        self.assertEqual(defects, [])
        self.assertEqual(payload, self.payload)
        self.assertEqual(summary["unidentified_games"], 0)
        self.assertEqual(summary["terminal_source_accounting_uncertainty_seasons"], ["1965-66"])
        self.assertIs(summary["independent_additional_loss_possible"], True)
        self.assertIs(summary["unidentified_game_count_asserted"], False)

    def test_wrong_school_and_base_fail_closed(self):
        for kwargs in ({"school": "other"}, {"base": "a" * 40}):
            with self.subTest(kwargs=kwargs):
                _, defects, _ = self.inspect(self.raw, **kwargs)
                self.assertIn("OWNER_SOURCE_ACCOUNTING_AUTHORITY_MISMATCH", {d["reason"] for d in defects})

    def test_missing_and_unmanifested_authority_fail_closed(self):
        _, defects, _ = self.inspect(None)
        self.assertIn("OWNER_SOURCE_ACCOUNTING_MISSING", {d["reason"] for d in defects})
        _, defects, _ = self.inspect(self.raw, manifested=False)
        self.assertIn("AGGREGATE_COVERAGE_NOT_MANIFESTED", {d["reason"] for d in defects})

    def test_altered_bytes_and_mixed_aggregate_fail_closed(self):
        mixed = dict(self.payload, coverage=[{"season": "1965-66"}])
        altered = json.loads(self.raw)
        altered["terminal_source_accounting_uncertainties"][0]["unidentified_game_count_asserted"] = True
        for raw in (self.raw + b"\n", canonical(mixed), canonical(altered), canonical({"schema_version": 1, "coverage": []})):
            with self.subTest(raw=raw):
                _, defects, summary = self.inspect(raw)
                self.assertIn("OWNER_SOURCE_ACCOUNTING_AUTHORITY_MISMATCH", {d["reason"] for d in defects})
                self.assertEqual(summary["terminal_source_accounting_uncertainty_seasons"], [])


if __name__ == "__main__":
    unittest.main()
