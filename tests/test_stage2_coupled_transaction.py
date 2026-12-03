"""Transaction regressions for coupled score/winner and literal overtime reviews."""
import csv
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import ingest_school
from onboarding_plan import apply_reconciliation_decisions, WorkflowError, _literal_overtime_review_decisions


def write(path, fields, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows({field: row.get(field, "") for field in fields} for row in rows)


def read(path):
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


class Stage2CoupledTransactionTests(unittest.TestCase):
    def fixture(self, root, overtime=False):
        canonical = dict(canonical_game_id="CBBG-1", season_label="2000-2001",
                         team_a_key="alpha", team_b_key="beta", team_a_score="60",
                         team_b_score="70", result_winner_team_key="beta",
                         site_type="UNKNOWN", game_type="REGULAR_SEASON",
                         overtime_periods="0")
        source = dict(source_program_key="alpha", source_game_id="S1",
                      season_label="2000-2001", normalized_opponent_key="beta",
                      normalized_opponent_name="Beta", team_score="71", opponent_score="70",
                      played_result="W", raw_text="Beta W 71-70",
                      curated_game_type="REGULAR_SEASON", curated_site_type="UNKNOWN")
        if overtime:
            canonical.update(team_a_score="71", result_winner_team_key="alpha")
            source["raw_text"] = "Beta W2ot 71-70"
        assertion = dict(source, assertion_id="ASRT-1", canonical_game_id="CBBG-1")
        write(root / "data/canonical/games.csv", ingest_school.CANONICAL_FIELDS, [canonical])
        write(root / "schools/alpha/source-games.csv", ingest_school.ASSERTION_FIELDS, [source])
        write(root / "data/evidence/game-assertions.csv", ingest_school.ASSERTION_FIELDS, [])
        write(root / "data/evidence/game-assertions-0002.csv", ingest_school.ASSERTION_FIELDS, [assertion])
        return source, canonical

    def paired(self, root, action):
        self.fixture(root)
        rows = []
        reviews = []
        for n, (field, src, can) in enumerate((("score", "71-70", "60-70"),
                                                ("result_winner_team_key", "alpha", "beta")), 1):
            rows.append(dict(discrepancy_id=f"DISC-{n:06d}", canonical_game_id="CBBG-1",
                             field_name=field, source_a_program_key="alpha",
                             source_a_value=src, canonical_value=can, status="UNDER_REVIEW"))
            reviews.append(dict(decision_id=f"REVIEW-{n}", category="discrepancy",
                                source_game_id="S1", canonical_game_id="CBBG-1",
                                field_name=field, source_value=src, canonical_value=can,
                                decision=action, resolution_basis="Explicit paired review.",
                                source_patch={}, canonical_patch={}))
        write(root / "data/reconciliation/discrepancies.csv", ingest_school.DISCREPANCY_FIELDS, rows)
        return dict(school_key="alpha", approved_plan_hash="a"*64, decisions=reviews)

    def test_coupled_score_winner_both_directions(self):
        for action, winner, score in (("NORMALIZE_SOURCE_TO_CANONICAL", "beta", "60"),
                                      ("USE_SOURCE", "alpha", "71")):
            with self.subTest(action=action), tempfile.TemporaryDirectory() as directory:
                root = Path(directory)
                approved = self.paired(root, action)
                counts = apply_reconciliation_decisions(root, approved)
                self.assertEqual(counts["processed"], 2)
                canonical, = read(root / "data/canonical/games.csv")
                source, = read(root / "schools/alpha/source-games.csv")
                assertion, = read(root / "data/evidence/game-assertions-0002.csv")
                self.assertEqual(canonical["result_winner_team_key"], winner)
                self.assertEqual(canonical["team_a_score"], score)
                self.assertEqual(source["team_score"], score)
                self.assertEqual(assertion["raw_text"], "Beta W 71-70")
                self.assertEqual(assertion["played_result"], "W" if winner == "alpha" else "L")
                rows = read(root / "data/reconciliation/discrepancies.csv")
                self.assertEqual([x["status"] for x in rows], ["RESOLVED", "RESOLVED"])
                self.assertEqual([x["source_a_value"] for x in rows], ["71-70", "alpha"])

    def test_drift_still_rejected_without_write(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            approved = self.paired(root, "NORMALIZE_SOURCE_TO_CANONICAL")
            approved["decisions"][1]["source_value"] = "beta"
            path = root / "data/evidence/game-assertions-0002.csv"
            before = path.read_bytes()
            with self.assertRaises(WorkflowError):
                apply_reconciliation_decisions(root, approved)
            self.assertEqual(path.read_bytes(), before)

    def test_overtime_through_full_reconciliation_and_shard_writer(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source, canonical = self.fixture(root, overtime=True)
            write(root / "data/reconciliation/discrepancies.csv", ingest_school.DISCREPANCY_FIELDS, [])
            item, = _literal_overtime_review_decisions(
                "alpha", [source], [], {"CBBG-1": [{"source_game_id": "S1"}]},
                {"CBBG-1": canonical}, {},
            )
            item.update(decision="APPLY_LITERAL_OVERTIME_PATCH",
                        resolution_basis="Literal score-bound overtime.",
                        source_patch={"overtime_periods": "2"}, canonical_patch={"overtime_periods": "2"})
            counts = apply_reconciliation_decisions(root, dict(
                school_key="alpha", approved_plan_hash="a"*64, decisions=[item]))
            self.assertEqual(counts["literal_overtime_patches"], 1)
            for name in ("data/canonical/games.csv", "schools/alpha/source-games.csv",
                         "data/evidence/game-assertions-0002.csv"):
                row, = read(root / name)
                self.assertEqual(row["overtime_periods"], "2")
            self.assertEqual(read(root / "data/evidence/game-assertions.csv"), [])
            self.assertEqual(read(root / "schools/alpha/source-games.csv")[0]["raw_text"], "Beta W2ot 71-70")

if __name__ == "__main__":
    unittest.main()
