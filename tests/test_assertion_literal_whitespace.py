"""Regression for literal multiline evidence versus structural whitespace."""
import csv
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from onboard_school import whitespace_errors


class AssertionLiteralWhitespaceTests(unittest.TestCase):
    fields = ["source_program_key", "source_game_id", "notes", "raw_text", "match_method"]

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.repo = Path(self.temp.name)
        self.source = self.repo / "schools/example/source-games.csv"
        self.source.parent.mkdir(parents=True)
        self.relative = "data/evidence/game-assertions-0002.csv"
        self.assertions = self.repo / self.relative
        self.assertions.parent.mkdir(parents=True)

    def write(self, path, rows, ending="\n"):
        with path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.writer(handle, lineterminator=ending)
            writer.writerow(self.fields)
            writer.writerows(rows)

    def row(self, literal, notes="", method="exact"):
        return ["example", "G-1", notes, literal, method]

    def test_exact_frozen_literal_preserved_for_legacy_and_shard(self):
        literal = 'Baylor\t\n"quoted",  \nW 73-54'
        row = self.row(literal)
        self.write(self.source, [row])
        for relative in (self.relative, "data/evidence/game-assertions.csv"):
            for ending in ("\n", "\r\n"):
                with self.subTest(relative=relative, ending=ending):
                    path = self.repo / relative
                    self.write(path, [row], ending)
                    before = path.read_bytes()
                    self.assertEqual(whitespace_errors(self.repo, [relative]), [])
                    self.assertEqual(path.read_bytes(), before)

    def test_unbacked_literal_fails(self):
        self.write(self.source, [self.row("Baylor\nW 73-54")])
        self.write(self.assertions, [self.row("Baylor\t\nW 73-54")])
        self.assertEqual(whitespace_errors(self.repo, [self.relative]),
                         [f"{self.relative}:2"])

    def test_other_field_and_record_whitespace_still_fail(self):
        row = self.row("Baylor\t\nW 73-54", "not literal \ncontinued", "exact ")
        self.write(self.source, [row])
        self.write(self.assertions, [row])
        self.assertEqual(whitespace_errors(self.repo, [self.relative]),
                         [f"{self.relative}:2", f"{self.relative}:4"])

    def test_malformed_record_fails(self):
        row = self.row("Baylor\t\nW 73-54")
        self.write(self.source, [row])
        self.write(self.assertions, [row])
        self.assertions.write_bytes(
            self.assertions.read_bytes().replace(b'54",exact', b'54" ,exact')
        )
        self.assertEqual(whitespace_errors(self.repo, [self.relative]),
                         [f"{self.relative}:2"])

    def test_duplicate_source_identity_fails(self):
        row = self.row("Baylor\t\nW 73-54")
        self.write(self.source, [row, row])
        self.write(self.assertions, [row])
        self.assertEqual(whitespace_errors(self.repo, [self.relative]),
                         [f"{self.relative}:2"])

    def test_unrelated_csv_and_text_remain_strict(self):
        relative = "unrelated.csv"
        row = self.row("Baylor\t\nW 73-54")
        self.write(self.source, [row])
        self.write(self.repo / relative, [row])
        (self.repo / "notes.md").write_bytes(b"ordinary text \n")
        self.assertEqual(whitespace_errors(self.repo, [relative, "notes.md"]),
                         ["unrelated.csv:2", "notes.md:1"])




class SourceLiteralWhitespaceTests(unittest.TestCase):
    fields = [
        "source_program_key", "source_game_id", "notes", "raw_text",
        "site_research_basis", "match_method",
    ]

    def row(self, literal, notes="", method="exact", basis=""):
        return ["example", "G-1", notes, literal, basis, method]

    setUp = AssertionLiteralWhitespaceTests.setUp
    write = AssertionLiteralWhitespaceTests.write

    def test_source_evidence_fields_preserve_exact_bytes(self):
        for ending in ("\n", "\r\n"):
            with self.subTest(ending=ending):
                self.write(self.source, [self.row(
                    'Baylor\t\n"quoted",  \nW 73-54',
                    notes="ordinary\nmultiline",
                    basis='dated row: Dec 10 \t\n"West Virginia",  \nlegend',
                )], ending)
                before = self.source.read_bytes()
                self.assertEqual(
                    whitespace_errors(self.repo, ["schools/example/source-games.csv"]),
                    [],
                )
                self.assertEqual(self.source.read_bytes(), before)

    def test_source_non_evidence_and_record_boundary_stay_strict(self):
        self.write(self.source, [self.row(
            "Baylor\t\nW 73-54", "not evidence \ncontinued",
            "exact ", "dated row \t\nlegend",
        )])
        self.assertEqual(
            whitespace_errors(self.repo, ["schools/example/source-games.csv"]),
            ["schools/example/source-games.csv:2", "schools/example/source-games.csv:5"],
        )

    def test_source_malformed_record_cannot_hide_literal_whitespace(self):
        self.write(self.source, [self.row("Baylor\t\nW 73-54")])
        self.source.write_bytes(
            self.source.read_bytes().replace(b'54",,exact', b'54" ,,exact')
        )
        self.assertEqual(
            whitespace_errors(self.repo, ["schools/example/source-games.csv"]),
            ["schools/example/source-games.csv:2"],
        )

    def test_source_duplicate_identity_fails_closed(self):
        row = self.row("Baylor\t\nW 73-54")
        self.write(self.source, [row, row])
        self.assertEqual(
            whitespace_errors(self.repo, ["schools/example/source-games.csv"]),
            ["schools/example/source-games.csv:2", "schools/example/source-games.csv:4"],
        )

    def test_source_wrong_school_fails_closed(self):
        row = self.row("Baylor\t\nW 73-54")
        row[0] = "other"
        self.write(self.source, [row])
        self.assertEqual(
            whitespace_errors(self.repo, ["schools/example/source-games.csv"]),
            ["schools/example/source-games.csv:2"],
        )

    def test_assertion_basis_not_exempt(self):
        row = self.row("Baylor\t\nW 73-54", basis="basis \ncontinued")
        self.write(self.source, [row])
        self.write(self.assertions, [row])
        self.assertEqual(
            whitespace_errors(self.repo, [self.relative]),
            [f"{self.relative}:3"],
        )




class VenueLiteralWhitespaceTests(unittest.TestCase):
    fields = [
        "source_program_key", "venue_key", "venue_id", "source_basis", "notes",
    ]
    setUp = AssertionLiteralWhitespaceTests.setUp
    write = AssertionLiteralWhitespaceTests.write

    def row(self, basis, notes=""):
        return ["example", "gym", "VEN-000001", basis, notes]

    def test_exact_venue_evidence_and_repeated_relationship_identity(self):
        path = self.source.with_name("venues.csv")
        for ending in ("\n", "\r\n"):
            with self.subTest(ending=ending):
                self.write(path, [
                    self.row('game row \t\n"Opponent",  \nlegend'),
                    self.row("same venue, separate relationship \t\ncitation"),
                ], ending)
                before = path.read_bytes()
                self.assertEqual(
                    whitespace_errors(self.repo, ["schools/example/venues.csv"]), [],
                )
                self.assertEqual(path.read_bytes(), before)

    def test_venue_notes_and_record_boundary_still_fail(self):
        path = self.source.with_name("venues.csv")
        self.write(path, [self.row("literal \t\ncitation", "ordinary \nnotes"),
                          self.row("ordinary citation", "notes ")])
        self.assertEqual(
            whitespace_errors(self.repo, ["schools/example/venues.csv"]),
            ["schools/example/venues.csv:3", "schools/example/venues.csv:5"],
        )

    def test_venue_malformed_record_fails(self):
        path = self.source.with_name("venues.csv")
        self.write(path, [self.row("literal \t\ncitation")])
        path.write_bytes(path.read_bytes().replace(b'citation",', b'citation" ,'))
        self.assertEqual(
            whitespace_errors(self.repo, ["schools/example/venues.csv"]),
            ["schools/example/venues.csv:2"],
        )

    def test_venue_missing_identity_fails(self):
        path = self.source.with_name("venues.csv")
        row = self.row("literal \t\ncitation")
        row[2] = ""
        self.write(path, [row])
        self.assertEqual(
            whitespace_errors(self.repo, ["schools/example/venues.csv"]),
            ["schools/example/venues.csv:2"],
        )

    def test_venue_wrong_school_fails(self):
        path = self.source.with_name("venues.csv")
        row = self.row("literal \t\ncitation")
        row[0] = "other"
        self.write(path, [row])
        self.assertEqual(
            whitespace_errors(self.repo, ["schools/example/venues.csv"]),
            ["schools/example/venues.csv:2"],
        )

    def test_other_package_file_not_exempt(self):
        path = self.source.with_name("opponents.csv")
        self.write(path, [self.row("literal \t\ncitation")])
        self.assertEqual(
            whitespace_errors(self.repo, ["schools/example/opponents.csv"]),
            ["schools/example/opponents.csv:2"],
        )


if __name__ == "__main__":
    unittest.main()
