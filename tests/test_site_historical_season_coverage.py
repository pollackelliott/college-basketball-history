"""Historical season coverage must never create fictional games or distort series."""
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from build_site_data import (
    normalize_scope_season,
    validated_historical_accounting,
    validated_historical_coverage,
)


class HistoricalCoverageBuildTests(unittest.TestCase):
    def setUp(self):
        self.authority = {
            ("example", "1919-20"): {
                "institutional_record": {"wins": 6, "losses": 10, "games": 16},
                "identified_record": {"wins": 3, "losses": 7, "games": 10},
                "unidentified_record": {"wins": 3, "losses": 3, "games": 6},
                "owner_disposition": "https://github.com/example/history/issues/1",
            }
        }
        self.seasons = {"1919-1920": [{"result": "W"}] * 3 + [{"result": "L"}] * 7}
        self.row = {
            "program_key": "example", "season_label": "1919-20",
            "official_wins": "6", "official_losses": "10", "official_games": "16",
            "documented_wins": "3", "documented_losses": "7", "documented_games": "10",
            "unidentified_wins": "3", "unidentified_losses": "3", "unidentified_games": "6",
            "source_label": "Example institutional record book",
            "owner_disposition": "https://github.com/example/history/issues/1",
            "stage1_audit_sha256": "f" * 64,
            "public_note": "",
        }

    def build(self, rows=None, seasons=None, authority=None):
        return validated_historical_coverage(
            [self.row] if rows is None else rows,
            "example",
            self.seasons if seasons is None else seasons,
            self.authority if authority is None else authority,
        )

    def test_official_and_documented_records_remain_distinct(self):
        before = {key: list(value) for key, value in self.seasons.items()}
        result = self.build()
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["season_label"], "1919-1920")
        self.assertEqual(result[0]["unidentified_record"]["games"], 6)
        self.assertEqual(result[0]["official_record"]["wins"], 6)
        self.assertIn("10 individual game results", result[0]["note"])
        self.assertIn("six", result[0]["note"].lower().replace("6", "six"))
        self.assertEqual(self.seasons, before)

    def test_identified_unknown_result_does_not_inflate_unidentified_games(self):
        case=self.authority[("example","1919-20")]
        case.update({"coverage_schema":"IDENTIFIED_UNKNOWN_RESULTS_V1",
            "identified_record":{"wins":3,"losses":6,"games":10,"unknown_results":1},
            "unidentified_record":{"games":6},"identified_unknown_result_ids":["UNKNOWN-GAME"],
            "known_result_remainder":{"wins":3,"losses":4,"games":7}})
        self.row.update(documented_losses="6",unidentified_wins="",unidentified_losses="")
        self.seasons["1919-1920"]=[{"result":"W"}]*3+[{"result":"L"}]*6+[{"result":None}]
        result=self.build()[0]
        self.assertEqual(result["documented_record"]["unknown_results"],1)
        self.assertEqual(result["unidentified_record"],{"games":6})
        self.assertEqual(result["known_result_remainder"]["games"],7)
        self.row["unidentified_wins"]="3"
        with self.assertRaisesRegex(ValueError,"arithmetic/canonical discrepancy"):
            self.build()

    def test_no_coverage_row_preserves_current_build(self):
        self.assertEqual(self.build(rows=[]), [])

    def test_canonical_result_drift_is_rejected(self):
        games = {"1919-1920": [{"result": "W"}] * 4 + [{"result": "L"}] * 6}
        with self.assertRaisesRegex(ValueError, "arithmetic/canonical discrepancy"):
            self.build(seasons=games)

    def test_coverage_mismatch_reports_all_seasons_and_exact_bindings_without_admitting_games(self):
        second = dict(self.row, season_label="1920-21")
        authority = dict(self.authority)
        authority[("example", "1920-21")] = self.authority[("example", "1919-20")]
        canonical = {"1919-1920": [{"canonical_game_id": "EXTRA", "result": "W"}],
                     "1920-1921": []}
        sources = [{"source_game_id": "SOURCE", "season_label": "1919-1920",
                    "played_result": "L"}]
        assertions = [{"source_program_key": "example", "source_game_id": "SOURCE",
                       "canonical_game_id": "OTHER"}]
        with self.assertRaisesRegex(ValueError, "arithmetic/canonical discrepancy") as raised:
            validated_historical_coverage(
                [self.row, second], "example", canonical, authority,
                source_rows=sources, assertion_rows=assertions)
        details = json.loads(str(raised.exception).split("HISTORICAL_COVERAGE_MISMATCH_DETAILS=", 1)[1])
        self.assertEqual([item["season"] for item in details], ["1919-20", "1920-21"])
        self.assertEqual(details[0]["canonical_games"][0][0], "EXTRA")
        self.assertEqual(details[0]["source_games"][0][0], "SOURCE")
        self.assertEqual(details[0]["assertion_bindings"], [["example", "SOURCE", "OTHER"]])
        self.assertEqual(canonical["1919-1920"][0]["result"], "W")

    def test_reciprocal_extension_preserves_frozen_arithmetic_and_requires_exact_evidence(self):
        # Exact shape of the Gonzaga 1935-36 failure: 2-5 frozen, 3-5 canonical.
        named = {"wins": 2, "losses": 5, "games": 7}
        official = {"wins": 9, "losses": 10, "games": 19}
        remainder = {"wins": 7, "losses": 5, "games": 12}
        authority = {("example", "1919-20"): {
            **self.authority[("example", "1919-20")],
            "institutional_record": official, "identified_record": named,
            "unidentified_record": remainder}}
        row = dict(self.row)
        for prefix, record in (("official", official), ("documented", named), ("unidentified", remainder)):
            row.update({prefix + "_" + key: str(value) for key, value in record.items()})
        sources = [{"source_program_key": "example", "source_game_id": str(i),
                    "season_label": "1919-1920", "played_result": result,
                    "normalized_opponent_key": "opponent"}
                   for i, result in enumerate(["W"] * 2 + ["L"] * 5)]
        games = [{"canonical_game_id": "C" + row["source_game_id"],
                  "opponent_key": "opponent", "result": row["played_result"]}
                 for row in sources]
        games.append({"canonical_game_id": "RECIPROCAL", "opponent_key": "other", "result": "W"})
        assertions = [{"source_program_key": "example", "source_game_id": row["source_game_id"],
                       "canonical_game_id": "C" + row["source_game_id"]} for row in sources]
        assertions.append({"source_program_key": "other", "source_game_id": "R",
                           "canonical_game_id": "RECIPROCAL"})

        def run(g=games, a=assertions, s=sources, coverage=row):
            return validated_historical_coverage(
                [coverage], "example", {"1919-1920": g}, authority,
                source_rows=s, assertion_rows=a)[0]

        actual = run()
        self.assertEqual(actual["documented_record"], named)
        self.assertEqual(actual["unidentified_record"], remainder)
        self.assertEqual(actual["canonical_record"], {"wins": 3, "losses": 5, "games": 8})
        self.assertIn("not a current count", actual["note"])
        self.assertIn("Canonical game record: 3-5 (8 games)", actual["note"])
        for g, a, s, coverage in (
            (games, assertions[:-1], sources, row),
            (games, assertions + [dict(assertions[0])], sources, row),
            (games, assertions[1:], sources, row),
            ([dict(games[0], result="L")] + games[1:], assertions, sources, row),
            (games, assertions, sources[:-1], row),
            (games, assertions, sources, dict(row, unidentified_wins="6")),
            (games, assertions[:-1] + [dict(assertions[-1], source_program_key="unrelated")], sources, row),
            (games, assertions + [{"source_program_key":"example","source_game_id":"EXTRA",
                                   "canonical_game_id":"RECIPROCAL"}], sources, row),
        ):
            with self.subTest(g=g, a=a, s=s, coverage=coverage):
                with self.assertRaisesRegex(ValueError, "arithmetic/canonical discrepancy"):
                    run(g, a, s, coverage)

    def test_unauthorized_season_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "lacks owner authority"):
            self.build(authority={})

    def test_missing_closeout_hash_is_rejected(self):
        self.row["stage1_audit_sha256"] = ""
        with self.assertRaisesRegex(ValueError, "audit SHA-256 required"):
            self.build()

    def test_changed_source_aggregate_is_rejected(self):
        self.row["official_wins"] = "7"
        with self.assertRaisesRegex(ValueError, "arithmetic/canonical discrepancy"):
            self.build()

    def test_duplicate_coverage_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            self.build(rows=[self.row, dict(self.row)])

    def test_missing_or_phantom_canonical_games_rejected(self):
        with self.assertRaisesRegex(ValueError, "arithmetic/canonical discrepancy"):
            self.build(seasons={})

    def test_zero_documented_coverage_season_is_allowed(self):
        authority = {
            ("example", "1909-10"): {
                "institutional_record": {"wins": 2, "losses": 0, "games": 2},
                "identified_record": {"wins": 0, "losses": 0, "games": 0},
                "unidentified_record": {"wins": 2, "losses": 0, "games": 2},
                "owner_disposition": "https://github.com/example/history/issues/2",
            }
        }
        row = {
            "program_key": "example",
            "season_label": "1909-10",
            "official_wins": "2",
            "official_losses": "0",
            "official_games": "2",
            "documented_wins": "0",
            "documented_losses": "0",
            "documented_games": "0",
            "unidentified_wins": "2",
            "unidentified_losses": "0",
            "unidentified_games": "2",
            "source_label": "Institutional aggregate",
            "owner_disposition": "https://github.com/example/history/issues/2",
            "stage1_audit_sha256": "e" * 64,
            "public_note": "",
        }
        result = validated_historical_coverage(
            [row],
            "example",
            {},
            authority,
        )
        self.assertEqual(result[0]["season_label"], "1909-1910")
        self.assertEqual(result[0]["documented_record"]["games"], 0)
        self.assertEqual(result[0]["official_record"]["games"], 2)

    def test_accounting_contradiction_preserves_negative_delta(self):
        authority = {
            ("example", "1903-04"): {
                "institutional_record": {"wins": 0, "losses": 0, "games": 0},
                "identified_record": {"wins": 1, "losses": 0, "games": 1},
                "mechanical_delta": {"wins": -1, "losses": 0, "games": -1},
                "owner_disposition": "https://github.com/example/history/issues/2",
            }
        }
        rows = [
            {
                "program_key": "example",
                "season_label": "1903-04",
                "official_wins": "0",
                "official_losses": "0",
                "official_games": "0",
                "documented_wins": "1",
                "documented_losses": "0",
                "documented_games": "1",
                "delta_wins": "-1",
                "delta_losses": "0",
                "delta_games": "-1",
                "classification":
                    "EARLY_HISTORY_SOURCE_ACCOUNTING_CONTRADICTION",
                "source_label": "Conflicting institutional structures",
                "owner_disposition": "https://github.com/example/history/issues/2",
                "stage1_audit_sha256": "e" * 64,
                "public_note": "Diagnostic only",
            }
        ]
        seasons = {"1903-1904": [{"result": "W"}]}
        result = validated_historical_accounting(
            rows,
            "example",
            seasons,
            authority,
        )
        self.assertEqual(result[0]["season_label"], "1903-1904")
        self.assertEqual(result[0]["mechanical_delta"]["games"], -1)
        self.assertEqual(seasons["1903-1904"], [{"result": "W"}])

    def test_accounting_contradiction_ignores_reciprocal_canonical_union_drift(self):
        authority = {
            ("example", "1903-04"): {
                "institutional_record": {"wins": 0, "losses": 0, "games": 0},
                "identified_record": {"wins": 1, "losses": 0, "games": 1},
                "mechanical_delta": {"wins": -1, "losses": 0, "games": -1},
                "owner_disposition": "https://github.com/example/history/issues/2",
            }
        }
        row = {
            "program_key": "example",
            "season_label": "1903-04",
            "official_wins": "0",
            "official_losses": "0",
            "official_games": "0",
            "documented_wins": "1",
            "documented_losses": "0",
            "documented_games": "1",
            "delta_wins": "-1",
            "delta_losses": "0",
            "delta_games": "-1",
            "classification": "EARLY_HISTORY_SOURCE_ACCOUNTING_CONTRADICTION",
            "source_label": "Conflicting institutional structures",
            "owner_disposition": "https://github.com/example/history/issues/2",
            "stage1_audit_sha256": "e" * 64,
            "public_note": "Diagnostic only",
        }
        canonical_union = {
            "1903-1904": [
                {"result": "W"},
                {"result": "W"},
                {"result": "L"},
                {"result": "T"},
            ]
        }
        before = {key: list(value) for key, value in canonical_union.items()}
        result = validated_historical_accounting(
            [row],
            "example",
            canonical_union,
            authority,
        )
        self.assertEqual(result[0]["documented_record"], {
            "wins": 1, "losses": 0, "games": 1,
        })
        self.assertEqual(result[0]["mechanical_delta"]["games"], -1)
        self.assertEqual(canonical_union, before)

    def test_accounting_contradiction_source_arithmetic_still_fails_closed(self):
        authority = {
            ("example", "1903-04"): {
                "institutional_record": {"wins": 0, "losses": 0, "games": 0},
                "identified_record": {"wins": 1, "losses": 0, "games": 1},
                "mechanical_delta": {"wins": -1, "losses": 0, "games": -1},
                "owner_disposition": "https://github.com/example/history/issues/2",
            }
        }
        row = {
            "program_key": "example",
            "season_label": "1903-04",
            "official_wins": "0",
            "official_losses": "0",
            "official_games": "0",
            "documented_wins": "1",
            "documented_losses": "0",
            "documented_games": "1",
            "delta_wins": "0",
            "delta_losses": "0",
            "delta_games": "-1",
            "classification": "EARLY_HISTORY_SOURCE_ACCOUNTING_CONTRADICTION",
            "source_label": "Conflicting institutional structures",
            "owner_disposition": "https://github.com/example/history/issues/2",
            "stage1_audit_sha256": "e" * 64,
            "public_note": "Diagnostic only",
        }
        with self.assertRaisesRegex(ValueError, "arithmetic/authority discrepancy"):
            validated_historical_accounting(
                [row],
                "example",
                {"1903-1904": [{"result": "W"}, {"result": "T"}]},
                authority,
            )

    def test_accounting_contradiction_still_requires_owner_authority_and_canonical_season(self):
        authority = {
            ("example", "1903-04"): {
                "institutional_record": {"wins": 0, "losses": 0, "games": 0},
                "identified_record": {"wins": 1, "losses": 0, "games": 1},
                "mechanical_delta": {"wins": -1, "losses": 0, "games": -1},
                "owner_disposition": "https://github.com/example/history/issues/2",
            }
        }
        row = {
            "program_key": "example",
            "season_label": "1903-04",
            "official_wins": "0",
            "official_losses": "0",
            "official_games": "0",
            "documented_wins": "1",
            "documented_losses": "0",
            "documented_games": "1",
            "delta_wins": "-1",
            "delta_losses": "0",
            "delta_games": "-1",
            "classification": "EARLY_HISTORY_SOURCE_ACCOUNTING_CONTRADICTION",
            "source_label": "Conflicting institutional structures",
            "owner_disposition": "https://github.com/example/history/issues/2",
            "stage1_audit_sha256": "e" * 64,
            "public_note": "Diagnostic only",
        }
        with self.assertRaisesRegex(ValueError, "lacks owner authority"):
            validated_historical_accounting(
                [row], "example", {"1903-1904": [{"result": "W"}]}, {}
            )
        with self.assertRaisesRegex(ValueError, "has no documented canonical games"):
            validated_historical_accounting(
                [row], "example", {}, authority
            )

    def test_fordham_all_17_accounting_contradictions_allow_enriched_canonical_union(self):
        repo = Path(__file__).resolve().parents[1]
        registry = json.loads(
            (repo / "data/reference/early-history-accounting-authorities.json")
            .read_text(encoding="utf-8")
        )
        case = next(
            item for item in registry["cases"]
            if item.get("school_key") == "fordham"
        )
        contradictions = case["accounting_contradiction_seasons"]
        self.assertEqual(len(contradictions), 17)

        authority = {}
        rows = []
        seasons = {}
        for item in contradictions:
            season = item["season"]
            authority[("fordham", season)] = {
                "institutional_record": dict(item["institutional_record"]),
                "identified_record": dict(item["identified_record"]),
                "mechanical_delta": dict(item["mechanical_delta"]),
                "owner_disposition": case["owner_disposition"],
            }
            rows.append({
                "program_key": "fordham",
                "season_label": season,
                "official_wins": str(item["institutional_record"]["wins"]),
                "official_losses": str(item["institutional_record"]["losses"]),
                "official_games": str(item["institutional_record"]["games"]),
                "documented_wins": str(item["identified_record"]["wins"]),
                "documented_losses": str(item["identified_record"]["losses"]),
                "documented_games": str(item["identified_record"]["games"]),
                "delta_wins": str(item["mechanical_delta"]["wins"]),
                "delta_losses": str(item["mechanical_delta"]["losses"]),
                "delta_games": str(item["mechanical_delta"]["games"]),
                "classification": "EARLY_HISTORY_SOURCE_ACCOUNTING_CONTRADICTION",
                "source_label": "Fordham institutional early-history accounting",
                "owner_disposition": case["owner_disposition"],
                "stage1_audit_sha256": "a" * 64,
                "public_note": "Diagnostic only",
            })
            identified = item["identified_record"]
            seasons[normalize_scope_season(season)] = (
                [{"result": "W"}] * (identified["wins"] + 1)
                + [{"result": "L"}] * identified["losses"]
                + [{"result": "T"}]
            )

        before = {key: list(value) for key, value in seasons.items()}
        result = validated_historical_accounting(
            rows,
            "fordham",
            seasons,
            authority,
        )
        self.assertEqual(len(result), 17)
        self.assertEqual(
            {item["season_label"] for item in result},
            {normalize_scope_season(item["season"]) for item in contradictions},
        )
        self.assertEqual(seasons, before)

    def test_short_and_full_equivalent_coverage_rows_are_duplicate(self):
        duplicate = dict(self.row)
        duplicate["season_label"] = "1919-1920"
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            self.build(rows=[self.row, duplicate])

    def test_short_and_full_equivalent_authority_keys_are_duplicate(self):
        authority = dict(self.authority)
        authority[("example", "1919-1920")] = dict(
            self.authority[("example", "1919-20")]
        )
        with self.assertRaisesRegex(ValueError, "duplicated after season normalization"):
            self.build(authority=authority)

    def test_invalid_coverage_season_fails_closed(self):
        self.row["season_label"] = "1919-21"
        with self.assertRaisesRegex(ValueError, "season invalid"):
            self.build()


if __name__ == "__main__":
    unittest.main()
