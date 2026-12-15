"""Exact source-guarded presentation overlay regression."""
import csv
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from home_arena_annotation_overrides import ANNOTATION_HOME_OVERRIDES, ANNOTATION_CONTEXT_NOTES, build_annotation_overrides, build_annotation_note

class AnnotationCloseoutTest(unittest.TestCase):
    def rows(self, key):
        with (ROOT / "schools" / key / "venues.csv").open(newline="", encoding="utf-8-sig") as f:
            return list(csv.DictReader(f))

    def test_every_overlay_resolves_exact_accepted_identity(self):
        with (ROOT / "data/reference/programs.csv").open(newline="", encoding="utf-8-sig") as f:
            programs = {row["program_key"]: row for row in csv.DictReader(f)}
        for key in ANNOTATION_HOME_OVERRIDES:
            # An explicitly pending onboarding annotation is tested against a
            # synthetic exact ledger and the candidate rehearsal until publication.
            # Every published ledger must still exist and satisfy its guard.
            if key == "new-mexico" and not (ROOT / "schools" / key / "venues.csv").is_file():
                self.assertEqual(programs[key]["public_page_enabled"], "No")
                self.assertNotIn(key, json.loads((ROOT / "site/data/primary-home-history.json").read_text())["teams"])
                continue
            rows = self.rows(key)
            out = build_annotation_overrides(key, rows)
            self.assertEqual(len(out), len(ANNOTATION_HOME_OVERRIDES[key]))
            self.assertEqual(len({x["venue_id"] for x in out}), len(out))

    def test_northwestern_temporary_relocations(self):
        out = build_annotation_overrides("northwestern", self.rows("northwestern"))
        temporary = {x["display_years"] for x in out if x["role"] == "temporary"}
        self.assertEqual(temporary, {"1982–1983", "2017–2018"})
        self.assertTrue(any(x["role"] == "interim" for x in out))

    def test_guard_fails_closed(self):
        rows = self.rows("northwestern")
        for row in rows:
            row["source_program_key"] = "other"
        with self.assertRaises(ValueError):
            build_annotation_overrides("northwestern", rows)

    def test_texas_state_expanded_strahan_guard_preserves_display(self):
        rows = self.rows("texas-state")
        before = build_annotation_overrides("texas-state", rows)
        successor = next(row for row in rows if row["venue_id"] == "VEN-001008").copy()
        successor.update(relationship_start="1982-1983", first_assigned_game="1982-11-30")
        self.assertEqual(build_annotation_overrides("texas-state", [successor]), before)
        self.assertEqual(before[0]["display_years"], "1982–Present")
        self.assertEqual(before[0]["former_names"], ["Strahan Coliseum"])
        for field, value in (
            ("source_program_key", "other"), ("venue_id", "VEN-999999"),
            ("venue_key", "other-gym"), ("canonical_name", "Wrong arena"),
            ("aliases", "Wrong former name"), ("known_opened", "1981"),
            ("relationship_type", "ALTERNATE_HOME"), ("relationship_start", "1981-1982"),
            ("relationship_end", "2024-2025"), ("relationship_date_precision", "YEAR"),
            ("first_assigned_game", "1982-11-29"), ("site_rule", "unrelated evidence"),
        ):
            with self.subTest(field=field), self.assertRaises(ValueError):
                build_annotation_overrides("texas-state", [dict(successor, **{field: value})])
        with self.assertRaises(ValueError):
            build_annotation_overrides("texas-state", [successor, successor.copy()])

    def test_exact_strahan_current_tenure_display_reconciles_frozen_cutoff(self):
        from copy import deepcopy
        from home_chronology_contract import project_primary_rows
        from home_chronology_accounting import KIND
        from primary_home_history import reconcile_accounted_presentation
        school = "texas-state"
        successor = next(row for row in self.rows(school) if row["venue_id"] == "VEN-001008").copy()
        successor.update(relationship_start="1982-1983", first_assigned_game="1982-11-30")
        ledger = [successor]
        patches = build_annotation_overrides(school, ledger)
        projected = [dict(row, display_contract=KIND)
                     for row in project_primary_rows(school, ledger, strict=True)]
        self.assertEqual(projected[0]["display_years"], "1982–2026")
        result = reconcile_accounted_presentation(school, ledger, deepcopy(projected), patches, "", {})
        self.assertEqual(result[0]["display_years"], "1982–Present")
        self.assertEqual(result[0]["former_names"], ["Strahan Coliseum"])
        self.assertEqual(result[0]["relationship_end"], "2025-2026")
        self.assertEqual(result[0]["relationship_start"], "1982-1983")
        for field, value in (("relationship_end", "2026-2027"),
                             ("display_start_year", 1981), ("display_years", "1981–2026"),
                             ("display_contract", "untrusted"), ("canonical_name", "wrong")):
            altered = [dict(projected[0], **{field: value})]
            with self.subTest(field=field), self.assertRaises(ValueError):
                reconcile_accounted_presentation(school, ledger, altered, patches, "", {})
        for altered in ([], projected + deepcopy(projected)):
            with self.assertRaises(ValueError):
                reconcile_accounted_presentation(school, ledger, deepcopy(altered), patches, "", {})
        for field, value in (("display_years", "1981–Present"), ("start_year", 1981),
                             ("former_names", ["wrong"])):
            with self.assertRaises(ValueError):
                reconcile_accounted_presentation(school, ledger, deepcopy(projected),
                                                  [dict(patches[0], **{field: value})], "", {})
        with self.assertRaises(ValueError):
            reconcile_accounted_presentation("other", ledger, deepcopy(projected), patches, "", {})

    def test_unannotated_school_is_unchanged(self):
        self.assertEqual(build_annotation_overrides("alabama", self.rows("alabama")), [])

    def test_final_historical_notes_are_bounded_and_source_guarded(self):
        self.assertEqual(set(ANNOTATION_CONTEXT_NOTES), {"duquesne", "new-haven", "providence", "san-jose-state", "vcu"})
        for key in ANNOTATION_CONTEXT_NOTES:
            note = build_annotation_note(key, self.rows(key))
            self.assertTrue(note)
            self.assertLessEqual(len(note), 120)
            self.assertNotIn("\n", note)
            with self.assertRaises(ValueError):
                build_annotation_note(key, [])
        self.assertEqual(build_annotation_note("alabama", self.rows("alabama")), "")

    def test_final_historical_card_changes(self):
        richmond = build_annotation_overrides("richmond", self.rows("richmond"))
        self.assertEqual({x["venue_id"]: x["display_years"] for x in richmond},
                         {"VEN-001111": "1947–1950", "VEN-001114": "1950–1951"})
        la_salle = build_annotation_overrides("la-salle", self.rows("la-salle"))
        self.assertEqual(next(x for x in la_salle if x["venue_id"] == "VEN-000209")["rename"], "CoreStates Spectrum")
        self.assertEqual(build_annotation_overrides("texas-state", self.rows("texas-state"))[0]["display_years"], "1982–Present")
        self.assertEqual(build_annotation_overrides("new-haven", self.rows("new-haven"))[0]["former_names"], ["Charger Gymnasium"])
