"""Exact approved supersession preparation row comparison regressions."""
import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from remote_implementation_unpublished_seal_prepare import prove_rows


class UnpublishedPreparationDeltaTests(unittest.TestCase):
    def test_only_exact_bound_nit_and_seal_note_change(self):
        old = [{"id": "A", "game_type": "POSTSEASON", "score": "75-60", "raw_text": "NIT",
                "notes": "plan=" + "a"*12},
               {"id": "B", "game_type": "REGULAR_SEASON", "score": "60-59", "raw_text": "old", "notes": ""}]
        new = copy.deepcopy(old)
        new[0]["game_type"] = "NIT"
        new[0]["notes"] = "plan=" + "b"*12
        def prove(rows):
            return prove_rows(old, rows, lambda row: row["id"], {"A"}, "game_type", "a"*64, "b"*64)
        self.assertEqual(prove(new), 1)
        for i, key, value in ((0, "score", "77-60"), (0, "raw_text", "changed"),
                              (0, "notes", "unrelated"), (1, "game_type", "NIT"),
                              (0, "game_type", "POSTSEASON")):
            bad = copy.deepcopy(new)
            bad[i][key] = value
            with self.subTest(key=key), self.assertRaises(RuntimeError):
                prove(bad)
        with self.assertRaises(RuntimeError):
            prove(new + [new[0]])
