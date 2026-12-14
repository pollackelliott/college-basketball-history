import csv
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import all_history_expansion_freeze as freeze
import expansion_implementation_stage1 as stage1
from expansion_venue_relationships import CONTRACT, materialize_venue_relationships
from home_chronology_accounting import KIND, accounting_block
from home_chronology_contract import relationship_identity

BASE = "a" * 40
SCHOOL = "example"


def row(start="1980", end="1990", **changes):
    return {"source_program_key": SCHOOL, "venue_key": "arena-a", "venue_id": "VEN-000001",
            "canonical_name": "Arena A", "city": "Example", "state": "IL", "aliases": "",
            "relationship_type": "PRIMARY_HOME", "relationship_start": start, "relationship_end": end,
            "relationship_date_precision": "YEAR", "source_basis": "institutional history",
            "notes": "accepted", "site_rule": "principal home chronology", "games_currently_assigned": "0",
            "first_assigned_game": "", "last_assigned_game": "", **changes}


def support(candidate, action="ADD_INHERITED_RELATIONSHIP", predecessor=None, sid="s1", changed=""):
    return {"support_id": sid, "support_action": action, "venue_key": candidate["venue_key"],
            "baseline_row_sha256": freeze.canonical_row_sha256(predecessor) if predecessor is not None else "",
            "changed_fields": changed, "candidate_row_json": json.dumps(candidate), "evidence_basis": "facility records"}


def render(fields, rows=()):
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=fields, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return buffer.getvalue().encode()


class ExpansionRelationshipTests(unittest.TestCase):
    def setUp(self):
        self.later = row()
        self.middle = row("1970", "1980", venue_key="arena-b", venue_id="VEN-000002", canonical_name="Arena B")
        self.earlier = row("1960", "1970")
        self.inherited = [self.middle, self.later]
        self.addition = support(self.earlier, predecessor=self.later)

    def materialize(self, supports, inherited=None):
        return materialize_venue_relationships(self.inherited if inherited is None else inherited,
            list(self.later), supports, freeze.VENUE_EXTENSION_FIELDS, SCHOOL)

    def test_add_earlier_tenure_keeps_inherited_rows_exact(self):
        rows, counts, proof = self.materialize([self.addition])
        self.assertEqual(rows, self.inherited + [self.earlier])
        self.assertEqual(counts["ADD_INHERITED_RELATIONSHIP"], 1)
        self.assertEqual(counts["NEW_SUPPLEMENTAL"], 0)
        self.assertEqual(proof[0]["baseline_row_sha256"], freeze.canonical_row_sha256(self.later))

    def test_exact_extension_targets_one_of_multiple_inherited_tenures(self):
        inherited = self.inherited + [self.earlier]
        candidate = dict(self.earlier, source_basis="institutional history; additional evidence")
        extension = support(candidate, "EXTEND_INHERITED", self.earlier, changed="source_basis")
        reuse = support(self.later, "REUSE_INHERITED", self.later, sid="s2")
        rows, counts, _ = self.materialize([extension, reuse], inherited)
        self.assertEqual(rows, self.inherited + [candidate])
        self.assertEqual(counts["EXTEND_INHERITED"], 1)

    def test_reviewed_role_normalization_requires_exact_inherited_and_successor_rows(self):
        prior = row("1970-12-01", "1982-02-27",
                    source_program_key="boise-state", venue_key="bronco-gym",
                    venue_id="VEN-000974", canonical_name="Bronco Gym",
                    relationship_type="source_program_home",
                    relationship_date_precision="EXACT")
        accepted = dict(prior, relationship_type="PRIMARY_HOME",
                        relationship_start="1956-01-13",
                        source_basis=prior["source_basis"] + "; reviewed institutional evidence",
                        notes=prior["notes"] + "; owner-approved continuous tenure")
        changes = "relationship_type;relationship_start;source_basis;notes"
        pair = tuple(freeze.canonical_row_sha256(r) for r in (prior, accepted))

        def materialize(old, new, school="boise-state"):
            actual_changes = ";".join(k for k in old if old[k] != new[k])
            return materialize_venue_relationships(
                [old], list(old),
                [support(new, "EXTEND_INHERITED", old, changed=actual_changes)],
                freeze.VENUE_EXTENSION_FIELDS, school)

        # A fixture is not historical authority even when dates and labels match.
        with self.assertRaisesRegex(ValueError, "relationship classification"):
            materialize(prior, accepted)
        with patch("expansion_venue_relationships._BOISE_REVIEWED_ROLE_PAIR", pair):
            result, counts, _ = materialize(prior, accepted)
            self.assertEqual(result, [accepted])
            self.assertEqual(counts["EXTEND_INHERITED"], 1)
            for old, new in (
                (dict(prior, notes="unreviewed"), dict(accepted, notes="unreviewed; owner-approved")),
                (prior, dict(accepted, notes=accepted["notes"]+"; unreviewed")),
                (prior, dict(accepted, relationship_start="1955-01-01")),
                (prior, dict(accepted, relationship_end="1982-02-26")),
                (prior, dict(accepted, relationship_type="TEMPORARY_PRIMARY_HOME")),
                (prior, dict(accepted, venue_id="VEN-999999")),
            ):
                with self.subTest(old=old, new=new), self.assertRaises(ValueError):
                    materialize(old, new)
            with self.assertRaises(ValueError):
                materialize(dict(prior, source_program_key="other"),
                            dict(accepted, source_program_key="other"), "other")

    def test_ambiguous_or_wrong_inherited_hash_rejected(self):
        for inherited in ([self.middle, self.later, self.later], [self.middle]):
            with self.assertRaisesRegex(ValueError, "absent or ambiguous"):
                self.materialize([self.addition], inherited)

    def test_duplicate_tenure_and_repeated_target_rejected(self):
        with self.assertRaisesRegex(ValueError, "duplicate institutional"):
            self.materialize([self.addition], self.inherited + [self.earlier])
        reuse = support(self.later, "REUSE_INHERITED", self.later)
        with self.assertRaisesRegex(ValueError, "targeted more than once"):
            self.materialize([reuse, dict(reuse, support_id="s2")])

    def test_physical_id_or_geography_change_rejected(self):
        for candidate in (dict(self.earlier, venue_id="VEN-999999"), dict(self.earlier, city="Other")):
            with self.assertRaisesRegex(ValueError, "physical identity"):
                self.materialize([support(candidate, predecessor=self.later)])

    def test_new_support_cannot_collide_with_inherited_key_or_id(self):
        with self.assertRaisesRegex(ValueError, "collides"):
            self.materialize([support(self.earlier, "NEW_SUPPLEMENTAL")])
        other = dict(self.earlier, venue_key="arena-c")
        with self.assertRaisesRegex(ValueError, "collides"):
            self.materialize([support(other, "NEW_SUPPLEMENTAL")])

    def test_new_physical_anchor_with_two_zero_game_tenures(self):
        first = row("1950", "1960", venue_key="arena-c", venue_id="", canonical_name="Arena C")
        second = dict(first, relationship_start="1991", relationship_end="2000")
        rows, counts, _ = self.materialize([support(first, "NEW_SUPPLEMENTAL"),
            support(second, "ADD_SUPPLEMENTAL_RELATIONSHIP", sid="s2")])
        self.assertEqual(rows[-2:], [first, second])
        self.assertEqual(counts["NEW_SUPPLEMENTAL"], 1)
        self.assertEqual(counts["ADD_SUPPLEMENTAL_RELATIONSHIP"], 1)

    def test_extension_cannot_contract_tenure_or_erase_evidence(self):
        for candidate, changed in ((dict(self.later, relationship_start="1981"), "relationship_start"),
                                    (dict(self.later, source_basis="new"), "source_basis")):
            with self.assertRaisesRegex(ValueError, "contracts|discards"):
                self.materialize([support(candidate, "EXTEND_INHERITED", self.later, changed=changed)])

    def fixture(self, support_rows, expected, *, declaration=True, v2=False):
        source_fields = ["source_game_id", "source_program_key", "season_label"]
        opponent_fields = ["source_program_key", "source_opponent_label", "canonical_opponent_key", "current_d1"]
        source_rows = [{"source_game_id": "inherited-game", "source_program_key": SCHOOL, "season_label": "1961-1962"}]
        program = {"program_key": SCHOOL, "public_page_enabled": "Yes", "history_coverage_status": "LEGACY_TOP_LEVEL_ONLY",
                   "history_start_season": "1961-1962", "history_scope_status": "OWNER_CONFIRMED", "history_scope_basis": "FIRST_TOP_LEVEL_SEASON"}
        scope = {"top_level_scope": "1961-62+"}
        package = {"source-games.csv": render(source_fields, source_rows), "opponents.csv": render(opponent_fields),
                   "venues.csv": render(list(self.later), self.inherited), "conferences.csv": b"unchanged\n",
                   "notes.md": b"# inherited\n", "source-notes.md": b"# inherited sources\n"}
        baseline = {"research_base_sha": BASE, "program": program, "scope_row": scope,
                    "baseline_terminal_season": "1961-1962", "source_fields": source_fields, "source_rows": source_rows,
                    "source_ids": ["inherited-game"], "opponent_fields": opponent_fields, "opponent_rows": [],
                    "venue_fields": list(self.later), "venue_rows": self.inherited, "package_bytes": package,
                    "program_row_sha256": "b"*64, "scope_row_sha256": "c"*64, "accomplishment_status": "ABSENT",
                    "accomplishment_row_sha256": "", "package_member_sha256": {}, "source_game_count": 1,
                    "source_id_population_sha256": "d"*64, "published_canonical_game_count": 1,
                    "published_canonical_id_population_sha256": "e"*64}
        accounting = {"kind": KIND, "school_key": SCHOOL, "research_base_sha": BASE,
            "scope_basis": "complete institutional history", "source_classes_examined": ["institutional history"],
            "principal_relationships": [{"identity": list(relationship_identity(r)), "evidence_basis": "facility records"} for r in expected], "residuals": []}
        payload = {"expansion-source-games.csv": render(source_fields), "expansion-opponents.csv": render(freeze.OPPONENT_SUPPORT_FIELDS),
            "expansion-venues.csv": render(freeze.VENUE_SUPPORT_FIELDS, support_rows),
            "expansion-season-accounting.csv": render(freeze.SEASON_ACCOUNTING_FIELDS, [{"season_label": "1960-1961",
                "activity_disposition": "DORMANT_OR_NO_TEAM", "identified_competitive_game_count": "0", "accounting_basis": "institutional record"}]),
            "expansion-exclusions.csv": render(freeze.EXCLUSION_FIELDS), "expansion-residuals.csv": render(freeze.RESIDUAL_FIELDS),
            "expansion-non-d1-scan.csv": render(freeze.NON_D1_SCAN_FIELDS),
            "expansion-baseline-correction-questions.csv": render(freeze.CORRECTION_QUESTION_FIELDS),
            "expansion-notes.md": f"Inherited baseline {BASE}; inception 1960-1961\n".encode(),
            "expansion-source-notes.md": ("# Supplemental evidence\n" + (accounting_block(accounting) if declaration else "")).encode()}
        if v2:
            payload["expansion-inherited-source-references.csv"] = render(freeze.INHERITED_SOURCE_REFERENCE_FIELDS)
            payload["expansion-scope-authority.json"] = json.dumps({"baseline_scope": "1961-62+", "accepted_scope": "1961-62+",
                "authority_kind": "BASELINE_CONFIRMED", "owner_decision_reference": "", "scope_notes": ""}).encode()
        return baseline, payload

    def test_freeze_verify_and_stage1_preserve_combined_tenures(self):
        for v2 in (False, True):
            baseline, payload = self.fixture([self.addition], self.inherited + [self.earlier], v2=v2)
            validated = freeze.validate_delta_payload(payload, baseline, SCHOOL, "1960-1961")
            manifest = freeze.build_manifest(baseline, payload, validated, SCHOOL, "1960-1961")
            self.assertEqual(manifest["venue_relationship_contract"], CONTRACT)
            with tempfile.TemporaryDirectory() as tmp, patch.object(freeze, "authenticate_baseline", return_value=baseline):
                root = Path(tmp); delta = root / "delta"; delta.mkdir()
                for name, data in payload.items():
                    (delta / name).write_bytes(data)
                artifact = root / "frozen.zip"
                freeze.freeze_expansion(root, SCHOOL, delta, BASE, "1960-1961", artifact)
                self.assertEqual(freeze.verify_expansion(root, artifact)["status"], "VERIFIED_EXPANSION_RESEARCH_FROZEN")
            package, census = stage1.build_candidate(baseline, payload, validated)
            self.assertEqual(stage1.csv_rows(package["venues.csv"], "fixture")[1], self.inherited + [self.earlier])
            self.assertEqual(census["venue_support_actions"]["ADD_INHERITED_RELATIONSHIP"], 1)
            self.assertEqual(package["source-games.csv"], baseline["package_bytes"]["source-games.csv"])

    def test_freeze_rejects_overlapping_tenure(self):
        overlap = dict(self.earlier, relationship_end="1985")
        baseline, payload = self.fixture([support(overlap, predecessor=self.later)], self.inherited + [overlap])
        with self.assertRaisesRegex(freeze.ExpansionFreezeError, "unsupported principal tenure overlap"):
            freeze.validate_delta_payload(payload, baseline, SCHOOL, "1960-1961")

    def test_freeze_rejects_new_action_without_accounting(self):
        baseline, payload = self.fixture([self.addition], [], declaration=False)
        with self.assertRaisesRegex(freeze.ExpansionFreezeError, "required chronology accounting absent"):
            freeze.validate_delta_payload(payload, baseline, SCHOOL, "1960-1961")
        with self.assertRaisesRegex(freeze.ExpansionFreezeError, "invalid support_action"):
            freeze.validate_delta_payload(payload, baseline, SCHOOL, "1960-1961",
                                          require_chronology_accounting=False)

    def test_legacy_freeze_keeps_original_manifest_shape_and_actions(self):
        for v2 in (False, True):
            baseline, payload = self.fixture([], [], declaration=False, v2=v2)
            validated = freeze.validate_delta_payload(payload, baseline, SCHOOL, "1960-1961",
                                                      require_chronology_accounting=False)
            manifest = freeze.build_manifest(baseline, payload, validated, SCHOOL, "1960-1961")
            self.assertNotIn("venue_relationship_contract", manifest)
            _, census = stage1.build_candidate(baseline, payload, validated)
            self.assertEqual(set(census["venue_support_actions"]), set(stage1.SUPPORT_ACTIONS))


if __name__ == "__main__":
    unittest.main()
