import hashlib
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import home_chronology_applicability as policy
import onboarding_hardening as hardening


class ChronologyApplicabilityTests(unittest.TestCase):
    def setUp(self):
        self.entry = policy.LEGACY_FREEZES[0]
        self.args = dict(school_key=self.entry["school_key"], workflow_kind=policy.ORDINARY,
                         actual_zip_sha256=self.entry["zip_sha256"],
                         research_base_sha=self.entry["research_base_sha"])

    def resolve(self, **changes):
        return policy.chronology_applicability(**(self.args | changes))

    def test_exact_legacy_lineage(self):
        result = self.resolve()
        self.assertFalse(result["accounting_required"])
        self.assertEqual(result["authority"], self.entry)

    def test_legacy_school_and_old_base_do_not_exempt_new_archive(self):
        self.assertTrue(self.resolve(actual_zip_sha256="e" * 64)["accounting_required"])
        self.assertTrue(self.resolve(actual_zip_sha256=None)["accounting_required"])

    def test_exact_hash_under_wrong_identity_fails_closed(self):
        for changes in ({"school_key": "other"}, {"workflow_kind": policy.EXPANSION},
                        {"research_base_sha": "b" * 40}):
            with self.assertRaisesRegex(ValueError, "lineage conflict"):
                self.resolve(**changes)

    def test_duplicate_authority_fails_closed(self):
        with patch.object(policy, "LEGACY_FREEZES", (self.entry, dict(self.entry))):
            with self.assertRaisesRegex(ValueError, "ambiguous"):
                self.resolve()

    def test_invalid_hash_fails_closed(self):
        with self.assertRaisesRegex(ValueError, "archive SHA"):
            self.resolve(actual_zip_sha256="not-a-hash")

    def test_recorded_new_mexico_authority(self):
        e = policy.LEGACY_FREEZES[1]
        r = policy.chronology_applicability(school_key="new-mexico", workflow_kind=policy.ORDINARY,
                                           actual_zip_sha256=e["zip_sha256"])
        self.assertFalse(r["accounting_required"])
        self.assertEqual(r["research_base_sha"], e["research_base_sha"])

    def test_verified_expansion_phase0_census_is_exact_and_digest_scoped(self):
        entries = [e for e in policy.LEGACY_FREEZES if e["workflow_kind"] == policy.EXPANSION]
        self.assertEqual(len(entries), 10)
        self.assertEqual(sum(len(e["phase0_authorities"]) for e in entries), 11)
        self.assertEqual(len({e["zip_sha256"] for e in policy.LEGACY_FREEZES}),
                         len(policy.LEGACY_FREEZES))
        for entry in entries:
            args = dict(school_key=entry["school_key"], workflow_kind=policy.EXPANSION,
                        research_base_sha=entry["research_base_sha"],
                        actual_zip_sha256=entry["zip_sha256"])
            self.assertFalse(policy.chronology_applicability(**args)["accounting_required"])
            for digest in (None, "e" * 64):
                self.assertTrue(policy.chronology_applicability(
                    **(args | {"actual_zip_sha256": digest}))["accounting_required"])
            for changes in ({"school_key": "other"}, {"workflow_kind": policy.ORDINARY},
                            {"research_base_sha": "b" * 40}):
                with self.assertRaisesRegex(ValueError, "lineage conflict"):
                    policy.chronology_applicability(**(args | changes))
            self.assertRegex(entry["control_commit_sha"], r"^[0-9a-f]{40}$")
            for authority in entry["phase0_authorities"]:
                self.assertTrue(authority["request_id"].startswith(entry["school_key"] + "-expansion-phase0-"))
                for key in ("request_blob_sha", "successor_blob_sha", "verification_blob_sha",
                            "transport_commit_sha"):
                    self.assertRegex(authority[key], r"^[0-9a-f]{40}$")
        miami = next(e for e in entries if e["school_key"] == "miami")
        self.assertEqual({a["request_id"] for a in miami["phase0_authorities"]},
                         {"miami-expansion-phase0-0005", "miami-expansion-phase0-0006"})

    def test_intake_hash_recomputed_not_trusted_from_caller(self):
        with tempfile.TemporaryDirectory() as tmp:
            package = Path(tmp) / "frozen.zip"
            package.write_bytes(b"different archive bytes")
            with self.assertRaisesRegex(hardening.WorkflowError, "SHA-256 mismatch"):
                hardening.chronology_bound_research_report(
                    package, school_key=self.entry["school_key"], expected_sha256=self.entry["zip_sha256"])

    def test_intake_applies_exact_lineage_or_mandatory_accounting(self):
        with tempfile.TemporaryDirectory() as tmp:
            package = Path(tmp) / "frozen.zip"
            original = b"accepted fixture archive bytes"
            package.write_bytes(original)
            digest = hashlib.sha256(original).hexdigest()
            fixture = dict(self.entry, zip_sha256=digest)
            with patch.object(policy, "LEGACY_FREEZES", (fixture,)), patch.object(
                    hardening, "research_portfolio_report", return_value={"status": "PASS"}) as gate:
                report = hardening.chronology_bound_research_report(
                    package, school_key=fixture["school_key"], research_base_sha=fixture["research_base_sha"])
                self.assertFalse(gate.call_args.kwargs["require_home_chronology_accounting"])
                self.assertEqual(gate.call_args.kwargs["expected_sha256"], digest)
                self.assertEqual(report["principal_chronology_applicability"]["status"], "AUTHENTICATED_LEGACY_FREEZE")
                package.write_bytes(original + b"changed")
                hardening.chronology_bound_research_report(
                    package, school_key=fixture["school_key"], research_base_sha=fixture["research_base_sha"])
                self.assertTrue(gate.call_args.kwargs["require_home_chronology_accounting"])

    def test_new_directory_cannot_select_legacy(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(
                hardening, "research_portfolio_report", return_value={"status": "FAIL"}) as gate:
            hardening.chronology_bound_research_report(Path(tmp), school_key=self.entry["school_key"])
            self.assertTrue(gate.call_args.kwargs["require_home_chronology_accounting"])


    def test_real_acceptance_blocks_undeclared_new_six_file_directory(self):
        from onboarding_plan import REQUIRED_PACKAGE_FILES
        with tempfile.TemporaryDirectory() as tmp:
            package = Path(tmp)
            for name in REQUIRED_PACKAGE_FILES:
                (package / name).write_text("# Notes\n" if name.endswith(".md") else "source_program_key\n")
            report = hardening.chronology_bound_research_report(package, school_key="example")
            self.assertEqual(report["status"], "FAIL")
            self.assertEqual(report["principal_chronology_accounting"]["status"], "BLOCKED")
            self.assertIn("required chronology accounting absent", report["errors"])


if __name__ == "__main__":
    unittest.main()
