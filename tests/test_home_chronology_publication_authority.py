import copy
import csv
import io
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from home_chronology_accounting import KIND, accounting_block
from home_chronology_contract import relationship_identity
from home_chronology_publication_authority import build_identity_proof, verify_staged_identity_proof


def render(rows):
    out = io.StringIO(newline="")
    writer = csv.DictWriter(out, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue().encode()


class PublicationAuthorityTests(unittest.TestCase):
    def setUp(self):
        self.school = "sample"
        self.base = "a" * 40
        def row(key, vid, start, end):
            return {"source_program_key": self.school, "venue_key": key, "venue_id": vid,
                    "canonical_name": key.title(), "relationship_type": "PRIMARY_HOME",
                    "relationship_start": start, "relationship_end": end,
                    "relationship_date_precision": "YEAR", "source_basis": "facility history",
                    "site_rule": "principal home", "notes": "original", "games_currently_assigned": "0"}
        self.frozen = [row("provisional-a", "", "1950", "1960"),
                       row("arena-b", "VEN-000002", "1960", "1970"),
                       row("provisional-a", "", "1970", "1980")]
        self.staged = copy.deepcopy(self.frozen)
        for r in (self.staged[0], self.staged[2]):
            r.update(venue_key="registered-a", venue_id="VEN-000001", notes="rebased")
        self.mappings = [{"venue_key": "provisional-a", "research_venue_id": "",
                          "final_venue_key": "registered-a", "final_venue_id": "VEN-000001"}]
        self.registry = [{"venue_key": "registered-a", "venue_id": "VEN-000001"},
                         {"venue_key": "arena-b", "venue_id": "VEN-000002"}]
        self.declaration = {"kind": KIND, "school_key": self.school, "research_base_sha": self.base,
                            "scope_basis": "institutional history", "source_classes_examined": ["archives"],
                            "principal_relationships": [{"identity": list(relationship_identity(r)),
                                "evidence_basis": "accepted research"} for r in self.frozen], "residuals": []}

    def prove(self, **changes):
        args = dict(school_key=self.school, research_base_sha=self.base,
                    source_notes_bytes=accounting_block(self.declaration).encode(),
                    frozen_venues_bytes=render(self.frozen), staged_venues_bytes=render(self.staged),
                    registry_rows=self.registry, venue_mappings=self.mappings)
        return build_identity_proof(**(args | changes))

    def test_returning_tenures_and_inherited_unchanged_identity(self):
        proof = self.prove()
        self.assertEqual([r["identity"][1] for r in proof["resolved_accounting"]["principal_relationships"]],
                         ["registered-a", "arena-b", "registered-a"])
        self.assertEqual(len(proof["physical_bindings"]), 2)
        self.assertEqual(self.declaration["principal_relationships"][0]["identity"][1], "provisional-a")
        self.assertEqual(proof, self.prove())

    def test_repeated_identical_ordinary_mapping_allowed(self):
        self.assertEqual(self.prove(), self.prove(venue_mappings=self.mappings * 2))

    def test_unmapped_provisional_identity_fails(self):
        with self.assertRaisesRegex(ValueError, "exact registered"):
            self.prove(venue_mappings=[])

    def test_conflicting_mapping_fails(self):
        with self.assertRaisesRegex(ValueError, "ambiguous"):
            self.prove(venue_mappings=self.mappings + [dict(self.mappings[0], final_venue_id="VEN-000999")])

    def test_wrong_research_id_fails(self):
        with self.assertRaisesRegex(ValueError, "research ID mismatch"):
            self.prove(venue_mappings=[dict(self.mappings[0], research_venue_id="VEN-000999")])

    def test_historical_date_change_fails(self):
        self.staged[2]["relationship_end"] = "1981"
        with self.assertRaisesRegex(ValueError, "relationship not preserved"):
            self.prove()

    def test_historical_evidence_change_fails(self):
        self.staged[0]["source_basis"] = "new evidence"
        with self.assertRaisesRegex(ValueError, "historical evidence changed"):
            self.prove()

    def test_unaccounted_staged_principal_fails(self):
        self.staged.append(dict(self.staged[1], relationship_start="1990", relationship_end="2000"))
        with self.assertRaisesRegex(ValueError, "unaccounted staged"):
            self.prove()

    def test_registry_duplicate_fails(self):
        self.registry.append(dict(self.registry[0]))
        with self.assertRaisesRegex(ValueError, "exact registered"):
            self.prove()

    def test_wrong_base_fails(self):
        with self.assertRaisesRegex(ValueError, "Research base mismatch"):
            self.prove(research_base_sha="b" * 40)

    def test_legacy_declaration_not_invented(self):
        self.assertIsNone(self.prove(source_notes_bytes=b"# Old sources\n"))

    def verify(self, proof, **changes):
        args = dict(school_key=self.school, research_base_sha=self.base,
                    source_notes_bytes=accounting_block(self.declaration).encode(),
                    staged_venues_bytes=render(self.staged), registry_rows=self.registry)
        return verify_staged_identity_proof(proof, **(args | changes))

    def test_staged_proof_round_trip(self):
        proof = self.prove()
        self.assertEqual(self.verify(proof), proof["resolved_accounting"])

    def test_member_byte_change_fails(self):
        proof = self.prove()
        for change in ({"source_notes_bytes": accounting_block(self.declaration).encode() + b"\n"},
                       {"staged_venues_bytes": render(self.staged) + b"\n"}):
            with self.assertRaisesRegex(ValueError, "member hash mismatch"):
                self.verify(proof, **change)

    def test_resolved_declaration_cannot_replace_original_evidence(self):
        proof = self.prove()
        proof["resolved_accounting"]["principal_relationships"][0]["evidence_basis"] = "invented"
        with self.assertRaisesRegex(ValueError, "declaration drift"):
            self.verify(proof)

    def test_missing_binding_fails(self):
        proof = self.prove()
        proof["physical_bindings"].pop()
        with self.assertRaisesRegex(ValueError, "population mismatch"):
            self.verify(proof)

    def test_registered_id_substitution_fails(self):
        proof = self.prove()
        self.registry[0]["venue_id"] = "VEN-000999"
        with self.assertRaisesRegex(ValueError, "registry mismatch"):
            self.verify(proof)

    def preserved_card_fixture(self):
        import hashlib
        import json
        from home_arena_presentation import make_card_authority, card_authority_block, preview_text
        def card_row(vid, name, years, start):
            return dict(venue_id=vid, name=name, years=years, start_year=start,
                        current=False, role="primary", former_names=[], alternate_names=[])
        model = {"rows": [card_row("original-a", "Original A", "1950–1960; 1970–1980", 1950),
                          card_row("arena-b", "Arena B", "1960–1970", 1960)], "note": ""}
        model_raw = json.dumps(model, ensure_ascii=False).encode()
        approval = json.dumps(dict(exact_text="Approved", approved_checkpoint="0025",
            model_sha256=hashlib.sha256(model_raw).hexdigest(),
            preview_sha256=hashlib.sha256(preview_text(model).encode()).hexdigest())).encode()
        authority = make_card_authority(self.school, model_raw, approval)
        for rows in (self.frozen, self.staged):
            for index in (0, 2):
                rows[index]["notes"] = "Preserved ledger venue keys: original-a; provisional-a. Accepted."
        return model, (accounting_block(self.declaration) + card_authority_block(authority)).encode()

    def test_preserved_approved_card_key_round_trip(self):
        from home_arena_presentation import preview_text, rebase_approved_model
        model, source = self.preserved_card_fixture()
        proof = self.prove(source_notes_bytes=source)
        binding = next(b for b in proof["card_physical_bindings"] if b["research_venue_key"] == "provisional-a")
        self.assertEqual(binding["approved_card_research_key"], "original-a")
        self.assertEqual(binding["final_venue_id"], "VEN-000001")
        self.assertEqual(self.verify(proof, source_notes_bytes=source), proof["resolved_accounting"])
        self.assertEqual(preview_text(rebase_approved_model(model, proof["card_physical_bindings"])), preview_text(model))

    def test_preserved_approved_card_key_missing_or_wrong_identity_fails(self):
        _, source = self.preserved_card_fixture()
        for row in self.frozen:
            row["notes"] = "Unstructured reference to original-a"
        with self.assertRaisesRegex(ValueError, "not uniquely rebound"):
            self.prove(source_notes_bytes=source)

    def test_preserved_approved_card_key_ambiguous_fails(self):
        _, source = self.preserved_card_fixture()
        self.frozen[1]["notes"] = "Preserved ledger venue keys: original-a; arena-b. Accepted."
        with self.assertRaisesRegex(ValueError, "not uniquely rebound"):
            self.prove(source_notes_bytes=source)

    def test_preserved_approved_card_key_registered_collision_fails(self):
        _, source = self.preserved_card_fixture()
        self.registry.append({"venue_key": "original-a", "venue_id": "VEN-000099"})
        with self.assertRaisesRegex(ValueError, "collides"):
            self.prove(source_notes_bytes=source)

    def test_preserved_approved_card_key_changed_in_stage_fails(self):
        _, source = self.preserved_card_fixture()
        self.staged[2]["notes"] = "Preserved ledger venue keys: provisional-a. Accepted."
        with self.assertRaisesRegex(ValueError, "inconsistent"):
            self.prove(source_notes_bytes=source)

    def test_preserved_approved_card_key_forged_binding_fails(self):
        _, source = self.preserved_card_fixture()
        proof = self.prove(source_notes_bytes=source)
        binding = next(b for b in proof["card_physical_bindings"] if b["research_venue_key"] == "provisional-a")
        binding["approved_card_research_key"] = "invented"
        with self.assertRaisesRegex(ValueError, "proof mismatch"):
            self.verify(proof, source_notes_bytes=source)

    def test_card_concurrent_identity_not_added_to_principal_chronology(self):
        import hashlib
        import json
        from home_arena_presentation import make_card_authority, card_authority_block, preview_text
        model, _ = self.preserved_card_fixture()
        model["rows"].insert(1, dict(venue_id="old-secondary", name="Secondary",
            years="1955–1958", start_year=1955, current=False, role="concurrent",
            former_names=[], alternate_names=[]))
        raw = json.dumps(model, ensure_ascii=False).encode()
        approval = json.dumps(dict(exact_text="Approved", approved_checkpoint="0025",
            model_sha256=hashlib.sha256(raw).hexdigest(),
            preview_sha256=hashlib.sha256(preview_text(model).encode()).hexdigest())).encode()
        source = (accounting_block(self.declaration) + card_authority_block(
            make_card_authority(self.school, raw, approval))).encode()
        secondary = dict(self.frozen[0], venue_key="secondary", venue_id="VEN-000003",
            relationship_type="SECONDARY_HOME", relationship_start="1955", relationship_end="1958",
            notes="Preserved ledger venue keys: old-secondary; secondary. Approved card relationship: concurrent; 1955–1958.")
        self.frozen.append(secondary)
        self.staged.append(dict(secondary))
        self.registry.append({"venue_key": "secondary", "venue_id": "VEN-000003"})
        self.mappings.append(dict(venue_key="secondary", research_venue_id="VEN-000003",
                                  final_venue_key="secondary", final_venue_id="VEN-000003"))
        proof = self.prove(source_notes_bytes=source)
        self.assertEqual(len(proof["physical_bindings"]), 2)
        self.assertEqual(len(proof["card_physical_bindings"]), 3)
        self.assertEqual(self.verify(proof, source_notes_bytes=source), proof["resolved_accounting"])
        self.staged[-1]["relationship_end"] = "1959"
        with self.assertRaisesRegex(ValueError, "dates differ"):
            self.prove(source_notes_bytes=source)

    def test_empty_accounted_population_explicit(self):
        self.frozen[0]["relationship_type"] = "OCCASIONAL_HOME"
        self.staged[0]["relationship_type"] = "OCCASIONAL_HOME"
        self.frozen = self.frozen[:1]
        self.staged = self.staged[:1]
        self.declaration["principal_relationships"] = []
        self.declaration["residuals"] = [{"period": "early years", "issue": "not established",
            "disposition": "NONBLOCKING_RESEARCHED", "evidence_basis": "accepted research"}]
        proof = self.prove()
        self.assertEqual(proof["physical_bindings"], [])
        self.assertEqual(self.verify(proof), self.declaration)


if __name__ == "__main__":
    unittest.main()
