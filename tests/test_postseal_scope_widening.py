import copy
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from remote_implementation_io import Stop
from postseal_scope_widening import (
    digest, id_digest, load_object, source_index, strict_widening,
    _scope_declarations,
)


class PostsealWideningCoreTests(unittest.TestCase):
    def test_strict_superset(self):
        self.assertTrue(strict_widening("1947-48..1984-85|1989-90+", "INCEPTION+"))
        self.assertTrue(strict_widening("1970-71+", "1960-61+"))
        self.assertFalse(strict_widening("1950-51+", "1960-61+"))
        self.assertFalse(strict_widening("INCEPTION+", "INCEPTION+"))
        self.assertFalse(strict_widening("1950-51..1960-61|1970-71+", "1960-61+"))
        self.assertFalse(strict_widening("1950-51..1959-60|1960-61+", "1950-51+"))

    def test_source_identity_guard(self):
        header = b"source_game_id,source_program_key,season_label\n"
        row = b"r1,example,1905-1906\n"
        self.assertEqual(list(source_index(header + row, "example")), ["r1"])
        with self.assertRaises(Stop):
            source_index(header + row + row, "example")
        with self.assertRaises(Stop):
            source_index(header + b"r1,other,1905-1906\n", "example")
        with self.assertRaises(Stop):
            source_index(header + b"r1,example,1905-1907\n", "example")

    def test_duplicate_spec_keys_rejected(self):
        with self.assertRaises(Stop):
            load_object(b'{"old_scope":"INCEPTION+","old_scope":"1947-48+"}')

    def test_id_digest_sorted_and_lf_terminated(self):
        self.assertEqual(id_digest(["b", "a"]), digest(b"a\nb\n"))

    def test_only_scope_authority_notes_change(self):
        scope = {"kind":"COMPLETE_INSTITUTIONAL_RESEARCH_SCOPE_V1",
                 "school_key":"example", "top_level_scope":"1947-48+",
                 "program_inception_season":"1905-06",
                 "publication_universe":"INCEPTION_THROUGH_PRESENT"}
        members = {
            "notes.md": b"# Notes\n- Accepted top-level/D-I scope: 1947-48+\n"
                        b"- Primary-source historical results cutoff: 2025-2026\n",
            "source-notes.md": ("# Source\n" + "\x60\x60\x60json\n" +
                               json.dumps(scope, indent=2) + "\n\x60\x60\x60\n"
                               "\x60\x60\x60json\n{\"evidence\":1}\n\x60\x60\x60\n").encode(),
            "source-games.csv": b"unchanged source\n",
            "conferences.csv": b"unchanged membership\n",
            "opponents.csv": b"unchanged opponents\n",
            "venues.csv": b"unchanged venues\n",
        }
        spec = {"school_key":"example", "old_scope":"1947-48+", "new_scope":"INCEPTION+",
                "history_start_season":"1905-1906", "prior_approved_plan_hash":"1"*64}
        candidate = _scope_declarations(members, spec, "2"*64)
        for key in ("source-games.csv", "conferences.csv", "opponents.csv", "venues.csv"):
            self.assertEqual(candidate[key], members[key])
        self.assertIn(b"cutoff: 2025-2026", candidate["notes.md"])
        self.assertIn(b'"top_level_scope": "INCEPTION+"', candidate["source-notes.md"])
        self.assertIn(b'{"evidence":1}', candidate["source-notes.md"])
        self.assertIn(b"fresh Stage 2 and seal", candidate["notes.md"])
        self.assertNotIn(b"INCEPTION+", members["notes.md"])
        bad = copy.deepcopy(members)
        bad["notes.md"] = b"Missing exact scope declaration"
        with self.assertRaises(Stop):
            _scope_declarations(bad, spec, "2"*64)


if __name__ == "__main__":
    unittest.main()
