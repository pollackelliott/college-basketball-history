import io
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from home_chronology_accounting import (KIND, accounting_block, accounting_report,
                                        read_accounting_block, validate_accounting)
from home_chronology_contract import relationship_identity
from research_authoring_capsule import carry_authoring_capsule

BASE = "a" * 40
ROW = {"source_program_key": "example", "venue_key": "arena-a", "venue_id": "VEN-000001",
       "canonical_name": "Arena A", "relationship_type": "PRIMARY_HOME",
       "relationship_start": "1950", "relationship_end": "1970", "relationship_date_precision": "YEAR",
       "site_rule": "principal home", "source_basis": "institutional facility history"}


def declaration(rows=(ROW,), residuals=()):
    return {"kind": KIND, "school_key": "example", "research_base_sha": BASE,
            "scope_basis": "complete institutional history", "source_classes_examined": ["institutional record book"],
            "principal_relationships": [{"identity": list(relationship_identity(r)), "evidence_basis": "facility history"} for r in rows],
            "residuals": list(residuals)}


class AccountingTests(unittest.TestCase):
    def report(self, payload, rows=(ROW,), required=True):
        return accounting_report(payload, rows, school_key="example", research_base_sha=BASE, required=required)

    def test_missing_required_is_blocked_not_legacy(self):
        self.assertEqual(self.report(None)["status"], "BLOCKED")
        self.assertEqual(self.report(None, required=False)["status"], "NOT_EVALUATED")

    def test_valid_report_does_not_certify_historical_exhaustion(self):
        report = self.report(declaration())
        self.assertEqual(report["status"], "MECHANICALLY_READY")
        self.assertFalse(report["historical_source_exhaustion_verified"])

    def test_missing_declared_relationship(self):
        self.assertEqual(self.report(declaration(), ())["status"], "BLOCKED")

    def test_extra_projected_relationship(self):
        earlier = dict(ROW, relationship_start="1920", relationship_end="1930")
        self.assertEqual(self.report(declaration(), (ROW, earlier))["status"], "BLOCKED")

    def test_wrong_research_base(self):
        self.assertEqual(self.report(dict(declaration(), research_base_sha="b" * 40))["status"], "BLOCKED")

    def test_blocking_residual(self):
        residual = {"period": "1900-1910", "issue": "unresolved facility", "disposition": "BLOCKING", "evidence_basis": "archive"}
        self.assertEqual(self.report(declaration(residuals=[residual]))["status"], "BLOCKED")

    def test_empty_requires_accounting(self):
        self.assertEqual(self.report(declaration(()), ())["status"], "BLOCKED")

    def test_markdown_roundtrip_and_duplicate_rejection(self):
        value = declaration()
        block = accounting_block(value)
        self.assertEqual(read_accounting_block("# Notes\n" + block), value)
        with self.assertRaisesRegex(ValueError, "duplicate"):
            read_accounting_block(block + block)

    def test_capsule_carry_byte_equivalence(self):
        raw = b'{"kind":"example"}\n'
        memory = io.BytesIO()
        with zipfile.ZipFile(memory, "w") as archive:
            archive.writestr("stage4-authoring/home-chronology-accounting.json", raw)
        with tempfile.TemporaryDirectory() as tmp, zipfile.ZipFile(memory) as archive:
            records = carry_authoring_capsule(archive, Path(tmp))
            self.assertIn("home-chronology-accounting.json", records)
            self.assertEqual((Path(tmp) / "stage4-authoring/home-chronology-accounting.json").read_bytes(), raw)


class CheckpointAccountingTests(unittest.TestCase):
    def read(self, *, payload=None, prefix="", members=None, records=None, required=False, base=BASE):
        import hashlib
        import json
        from home_chronology_accounting import checkpoint_accounting
        logical = "stage4-authoring/home-chronology-accounting.json"
        raw = json.dumps(declaration() if payload is None else payload).encode()
        if members is None:
            members = [(prefix + logical, raw)]
        if records is None:
            records = {logical: {"sha256": hashlib.sha256(raw).hexdigest()}}
        memory = io.BytesIO()
        with zipfile.ZipFile(memory, "w") as archive:
            for name, data in members:
                archive.writestr(name, data)
        with zipfile.ZipFile(memory) as archive:
            return checkpoint_accounting(archive, prefix, {"files": records},
                school_key="example", research_base_sha=base, required=required)

    def test_exact_manifested_declaration_with_prefix(self):
        self.assertEqual(self.read(prefix="checkpoint/"), declaration())

    def test_absence_requires_independent_applicability_decision(self):
        self.assertIsNone(self.read(members=[], records={}))
        with self.assertRaisesRegex(ValueError, "required checkpoint"):
            self.read(members=[], records={}, required=True)

    def test_unmanifested_declaration_rejected(self):
        with self.assertRaisesRegex(ValueError, "absent or ambiguous"):
            self.read(records={})

    def test_missing_hash_rejected(self):
        with self.assertRaisesRegex(ValueError, "hash mismatch"):
            self.read(records={"stage4-authoring/home-chronology-accounting.json": {}})

    def test_duplicate_declaration_rejected(self):
        with self.assertRaisesRegex(ValueError, "ambiguous"):
            self.read(members=[("stage4-authoring/home-chronology-accounting.json", b"{}"),
                               ("other/home-chronology-accounting.json", b"{}")])

    def test_wrong_research_base_rejected(self):
        with self.assertRaisesRegex(ValueError, "Research base mismatch"):
            self.read(base="b" * 40)

    def test_package_cannot_replace_omit_or_invent_accounting(self):
        from home_chronology_accounting import verify_package_accounting
        value = self.read()
        self.assertEqual(verify_package_accounting(accounting_block(value), value), value)
        self.assertIsNone(verify_package_accounting("# Legacy notes", None))
        for notes, expected in [("# Removed", value), (accounting_block(value), None),
                                (accounting_block(dict(value, scope_basis="changed")), value)]:
            with self.assertRaisesRegex(ValueError, "differs from checkpoint"):
                verify_package_accounting(notes, expected)


if __name__ == "__main__":
    unittest.main()
