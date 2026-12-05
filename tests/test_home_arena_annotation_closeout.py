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
