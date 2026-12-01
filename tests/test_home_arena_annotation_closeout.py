"""Exact source-guarded presentation overlay regression."""
import csv
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from home_arena_annotation_overrides import ANNOTATION_HOME_OVERRIDES, build_annotation_overrides

class AnnotationCloseoutTest(unittest.TestCase):
    def rows(self, key):
        with (ROOT / "schools" / key / "venues.csv").open(newline="", encoding="utf-8-sig") as f:
            return list(csv.DictReader(f))

    def test_every_overlay_resolves_exact_accepted_identity(self):
        for key in ANNOTATION_HOME_OVERRIDES:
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
