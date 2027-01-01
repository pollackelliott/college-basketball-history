"""Fail-closed Stage 4 compatibility for accepted literal, locality and partial evidence."""
import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import onboarding_hardening as hardening
from research_stage4 import _legacy_score_projection, _known_result_partial_score_evidence, _projection, _semantic_projection_defects
from research_stage4_closeout import (
    accepted_legacy_source_score_alias, accepted_contested_neutral_locality,
    boise_source_locator_evidence, BOISE_LOCATOR_PARENT_SHA256,
    _accepted_legacy_literal_enrichment_equivalent, project_administrative_status,
    compare_parent_semantics, accepted_structured_points,
)


class Stage4AcceptanceProjectionTests(unittest.TestCase):
    def test_accepted_structured_scores_and_source_evidence_end_to_end(self):
        parent = dict(research_game_id="g1", season="2021-22", game_date="2021-11-20",
                      source_opponent_label="Opponent", canonical_opponent_key="opponent",
                      points_for="64", points_against="76", result="L",
                      source_result="W", source_score="76-64",
                      captured_points_for="76", captured_points_against="64",
                      correction_fields="result_and_score_orientation",
                      source_url="https://example.edu/history", source_line="17",
                      source_date="11/20", source_opponent="Opponent",
                      source_note="literal source note", site_type="AWAY",
                      game_type="REGULAR_SEASON")
        opponents = [dict(canonical_opponent_key="opponent", canonical_opponent_name="Opponent")]
        games, defects = _projection([parent], opponents, [], school_key="example")
        self.assertEqual(defects, [])
        game = games[0]
        self.assertEqual((game["team_score"], game["opponent_score"], game["played_result"]),
                         ("64", "76", "L"))
        self.assertEqual(game["source_page"], "https://example.edu/history (source line 17)")
        self.assertEqual(game["raw_text"], "")
        self.assertIn('"source_score": "76-64"', game["notes"])
        self.assertIn('"captured_points_for": "76"', game["notes"])
        self.assertEqual(compare_parent_semantics([parent], games, [], school_key="example"), [])
        for change in (dict(team_score="", opponent_score=""),
                       dict(team_score="76", opponent_score="64", played_result="W"),
                       dict(played_result="W"), dict(source_page=""), dict(notes="")):
            tampered = dict(game, **change)
            self.assertTrue(_semantic_projection_defects(parent, tampered))
            self.assertTrue(compare_parent_semantics([parent], [tampered], [], school_key="example"))

    def test_explicit_unknown_pair_never_backfills_captured_or_literal_score(self):
        parent = dict(research_game_id="g2", season="1921-22", game_date="1922-01-07",
                      source_opponent_label="Opponent", canonical_opponent_key="opponent",
                      points_for="", points_against="", result="L", source_result="L",
                      source_score="24-16", captured_points_for="16", captured_points_against="24",
                      source_score_raw="24-16", source_line_raw="Opponent L 24-16",
                      correction_fields="result_and_score_uncertainty",
                      source_url="https://example.edu/history", source_line="9",
                      site_type="AWAY", game_type="REGULAR_SEASON")
        opponents = [dict(canonical_opponent_key="opponent", canonical_opponent_name="Opponent")]
        games, defects = _projection([parent], opponents, [], school_key="example")
        self.assertEqual(defects, [])
        self.assertEqual((games[0]["team_score"], games[0]["opponent_score"]), ("", ""))
        self.assertEqual(compare_parent_semantics([parent], games, [], school_key="example"), [])
        filled = dict(games[0], team_score="16", opponent_score="24")
        self.assertTrue(_semantic_projection_defects(parent, filled))
        self.assertTrue(compare_parent_semantics([parent], [filled], [], school_key="example"))
        with self.assertRaises(ValueError):
            accepted_structured_points(dict(points_for="16"))
        with self.assertRaises(ValueError):
            accepted_structured_points(dict(points_for="", points_against="", team_score="16"))
        self.assertTrue(_legacy_score_projection(
            dict(points_for="64", points_against="76", result="W"), game_id="g3")[3])

    def test_literal_score_alias_and_independent_comparison(self):
        row = dict(research_game_id="test", source_citation="source", game_inclusion="INCLUDED",
                   game_universe_state="IDENTIFIED_COMPETITIVE_GAME", source_result="W",
                   played_result="W", source_score="31-18", raw_text="Team W 31-18",
                   raw_source_row="Team W 31-18")
        team, opp, note, defects = _legacy_score_projection(row, game_id="test")
        self.assertEqual((team, opp, defects), ("31", "18", []))
        self.assertIn("source_score='31-18'", note)
        package = dict(team_score=team, opponent_score=opp, played_result="W")
        self.assertTrue(_accepted_legacy_literal_enrichment_equivalent(row, package, "team_score"))
        self.assertFalse(_accepted_legacy_literal_enrichment_equivalent(row, dict(package, opponent_score="19"), "team_score"))
        for changed in (dict(raw_source_row="Team W 31-19"), dict(source_result="L"),
                        dict(team_score="99"), dict(source_citation=""), dict(administrative_status="FORFEIT"),
                        dict(source_score="18-31", raw_text="Team W 18-31", raw_source_row="Team W 18-31"),
                        dict(raw_text="Team 32-19 W 31-18", raw_source_row="Team 32-19 W 31-18")):
            self.assertIsNone(accepted_legacy_source_score_alias(dict(row, **changed)))

    def test_contested_neutral_locality(self):
        terminal = "RESEARCHED_UNRESOLVED_NEUTRAL_LOCATION"
        row = dict(stage3a_final_site_type="NEUTRAL", stage3a_final_venue_state="TX",
                   stage3a3_venue_state="TX", stage3a_final_disposition=terminal,
                   stage3a3_historical_status=terminal, site_research_status=terminal,
                   stage3a_site_research_status="RESEARCHED_UNRESOLVED",
                   stage3a_site_research_basis="two accepted sources",
                   stage3a3_historical_evidence_basis="two accepted sources",
                   stage3a_final_research_basis="two accepted sources",
                   stage3a3_historical_notes="Competing cities; no exact city",
                   site_research_basis="two accepted sources; Competing cities; no exact city")
        self.assertEqual(accepted_contested_neutral_locality(row), ("TX", "two accepted sources", "Competing cities; no exact city"))
        package = dict(city="", state="", curated_site_type="NEUTRAL", curated_venue_name="",
                       site_research_status="RESEARCHED_UNRESOLVED", site_research_basis="two accepted sources",
                       notes="state='TX'; two accepted sources; accepted adjudication=Competing cities; no exact city")
        self.assertTrue(_accepted_legacy_literal_enrichment_equivalent(row, package, "state"))
        self.assertFalse(_accepted_legacy_literal_enrichment_equivalent(row, dict(package, city="Edinburg"), "state"))
        for changed in (dict(stage3a_final_site_type="HOME"), dict(stage3a_final_disposition="ACTIVE"),
                        dict(stage3a3_venue_city="Edinburg"), dict(curated_venue_name="Gym"),
                        dict(curated_venue_state="OK"), dict(stage3a3_historical_notes=""),
                        dict(stage3a_final_research_basis="different")):
            self.assertIsNone(accepted_contested_neutral_locality(dict(row, **changed)))

    def test_forfeit_direction_and_play_preserved(self):
        row = dict(administrative_status="OPPONENT_FORFEIT",
                   administrative_note="Institutional 2–0 W is later award; played result L 62–71.",
                   source_result="W", source_score="2-0", played_result="L",
                   team_score="62", opponent_score="71", raw_text="Team W 2-0",
                   raw_source_row="Team W 2-0")
        before = dict(row)
        status, note = project_administrative_status(row)
        self.assertEqual(status, "FORFEIT")
        self.assertIn(row["administrative_note"], note)
        self.assertIn("OPPONENT_FORFEIT", note)
        self.assertIn("played_result=L and score=62-71 unchanged", note)
        self.assertEqual(row, before)
        for changed in (dict(administrative_note=""), dict(played_result="W"),
                        dict(source_result="L"), dict(team_score="63"), dict(raw_source_row="different")):
            self.assertEqual(project_administrative_status(dict(row, **changed))[0], "OPPONENT_FORFEIT")

    def test_partial_evidence_population_and_literal_binding(self):
        row = dict(research_game_id="test", season_label="1917-1918", team_score="14",
                   opponent_score="", played_result="L", raw_text="Opponent defeated Team",
                   game_inclusion="INCLUDED", source_citation="source")
        item = dict(research_game_id="test", season="1917-1918", team_score="14", opponent_score="",
                    result="L", missing_field="opponent_score", evidence_kind="DIRECT_OUTCOME_STATEMENT",
                    aggregate_result_allocation_used=False, competitive_inclusion=True,
                    source_citation="source", literal_source_row=row["raw_text"],
                    direct_outcome_excerpt="defeated Team", outcome_adjudication="Winning score unknown")
        evidence = dict(schema_version=1, school_key="test", research_base_sha="a"*40, games=[item])
        def verify(value=evidence, ledger=None):
            return _known_result_partial_score_evidence(
                json.dumps(value).encode(), school_key="test", research_base_sha="a"*40,
                ledger=[row] if ledger is None else ledger)
        self.assertEqual(verify(), evidence)
        for changed in (dict(result="W"), dict(team_score="15"), dict(opponent_score="30"),
                        dict(aggregate_result_allocation_used=True), dict(source_citation="other"),
                        dict(direct_outcome_excerpt="absent"), dict(missing_field="team_score")):
            with self.assertRaises(ValueError):
                verify(dict(evidence, games=[dict(item, **changed)]))
        for items in ([], [item, item]):
            with self.assertRaises(ValueError):
                verify(dict(evidence, games=items))

    def test_exact_package_only_partial_exception(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "candidate.zip"
            p.write_bytes(b"exact fixture")
            digest = hashlib.sha256(p.read_bytes()).hexdigest()
            rows = [dict(source_game_id=gid, source_program_key="texas-state",
                         played_result=result, team_score=team, opponent_score=opp,
                         normalization_status="RESEARCH_ACCEPTED", source_page="source",
                         notes="Accepted original source_score='partial'.", raw_text="literal")
                    for gid, (result, team, opp) in hardening._TEXAS_STATE_REVIEWED_PARTIAL_SCORES.items()]
            rows += [dict(source_game_id=f"other-{i}", source_program_key="texas-state",
                          team_score="10", opponent_score="20") for i in range(1460)]
            with patch.object(hardening, "_TEXAS_STATE_REVIEWED_PACKAGE_SHA256", digest):
                verify = lambda: hardening.reviewed_stage4_acceptance_exceptions(p, school_key="texas-state", games=rows)
                self.assertEqual(verify(), (set(hardening._TEXAS_STATE_REVIEWED_PARTIAL_SCORES), set()))
                for changed in (dict(team_score="99"), dict(played_result="W"), dict(opponent_score="20"),
                                dict(notes=""), dict(source_page=""), dict(raw_text="")):
                    before = dict(rows[0])
                    rows[0].update(changed)
                    with self.assertRaises(hardening.WorkflowError):
                        verify()
                    rows[0] = before
                rows[-1]["team_score"] = ""
                with self.assertRaises(hardening.WorkflowError):
                    verify()
                rows[-1]["team_score"] = "10"
                p.write_bytes(b"changed fixture")
                self.assertEqual(verify(), (set(), set()))


    def test_exact_date_successor_keeps_original_partial_authority(self):
        self.assertEqual(hardening._TEXAS_STATE_REVIEWED_PACKAGE_SHA256,
                         "00373b8289d31c97c22bf8674fb53d44ee2c66f9196f308d50ecb3f1783f3e9d")
        self.assertEqual(hardening._TEXAS_STATE_REVIEWED_DATE_SUCCESSOR_SHA256,
                         "663ed3f63654e4f10976b6319e2a5c6d13830e3e2c8430aaada786318811d9d7")
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "candidate.zip"
            p.write_bytes(b"exact fixture")
            rows = [dict(source_game_id=gid, source_program_key="texas-state",
                         played_result=result, team_score=team, opponent_score=opp,
                         normalization_status="RESEARCH_ACCEPTED", source_page="source",
                         notes="Accepted original source_score='partial'.", raw_text="literal")
                    for gid, (result, team, opp) in hardening._TEXAS_STATE_REVIEWED_PARTIAL_SCORES.items()]
            rows += [dict(source_game_id=f"other-{i}", source_program_key="texas-state",
                          team_score="10", opponent_score="20") for i in range(1460)]
            for digest in (hardening._TEXAS_STATE_REVIEWED_PACKAGE_SHA256,
                           hardening._TEXAS_STATE_REVIEWED_DATE_SUCCESSOR_SHA256):
                with self.subTest(digest=digest), patch.object(hardening, "sha256_file", return_value=digest):
                    self.assertEqual(hardening.reviewed_stage4_acceptance_exceptions(
                        p, school_key="texas-state", games=rows),
                        (set(hardening._TEXAS_STATE_REVIEWED_PARTIAL_SCORES), set()))
                    self.assertEqual(hardening.reviewed_stage4_acceptance_exceptions(
                        p, school_key="other", games=rows), (set(), set()))
                    for change in (dict(team_score="99"), dict(played_result="W"),
                                   dict(opponent_score="20"), dict(notes=""),
                                   dict(source_page=""), dict(raw_text="")):
                        before = dict(rows[0])
                        rows[0].update(change)
                        with self.assertRaises(hardening.WorkflowError):
                            hardening.reviewed_stage4_acceptance_exceptions(
                                p, school_key="texas-state", games=rows)
                        rows[0] = before
                    rows[-1]["team_score"] = ""
                    with self.assertRaises(hardening.WorkflowError):
                        hardening.reviewed_stage4_acceptance_exceptions(
                            p, school_key="texas-state", games=rows)
                    rows[-1]["team_score"] = "10"
                    with self.assertRaises(hardening.WorkflowError):
                        hardening.reviewed_stage4_acceptance_exceptions(
                            p, school_key="texas-state", games=rows[:-1])
            with patch.object(hardening, "sha256_file", return_value="f" * 64):
                self.assertEqual(hardening.reviewed_stage4_acceptance_exceptions(
                    p, school_key="texas-state", games=rows), (set(), set()))



    def test_boise_exact_parent_package_and_distinct_score_authority(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "candidate.zip"
            p.write_bytes(b"exact fixture")
            digest = hashlib.sha256(p.read_bytes()).hexdigest()
            notes = "- Stage 3B checkpoint SHA-256: " + hardening._BOISE_REVIEWED_PARENT_SHA256
            fields = ("game_date", "normalized_opponent_key", "played_result",
                      "team_score", "opponent_score", "raw_text")
            rows = [dict(zip(fields, values), source_game_id=gid,
                         source_program_key="boise-state", normalization_status="RESEARCH_ACCEPTED")
                    for gid, values in hardening._BOISE_REVIEWED_SCORE_ROWS.items()]
            rows += [dict(source_game_id=f"other-{i}", source_program_key="boise-state",
                          team_score="10", opponent_score="20") for i in range(251)]
            def verify(*, school="boise-state", parent_notes=notes, population=rows):
                return hardening.reviewed_boise_score_exceptions(
                    p, school_key=school, games=population, notes=parent_notes)
            with patch.object(hardening, "_BOISE_REVIEWED_PACKAGE_SHA256", digest):
                self.assertEqual(verify(), ({"BOISE-EXP-S1-ORE-1949-004"},
                                            {"BOISE-EXP-S1-ORE-1939-002"}))
                self.assertEqual(verify(school="other"), (set(), set()))
                for bad in ("", notes.replace("78b7", "0000"), notes + "\n" + notes):
                    with self.assertRaises(hardening.WorkflowError):
                        verify(parent_notes=bad)
                for index, change in (
                    (0, dict(team_score="47", opponent_score="37")),
                    (0, dict(game_date="1940-02-20")),
                    (0, dict(raw_text="different evidence")),
                    (0, dict(played_result="L")),
                    (1, dict(team_score="48")),
                    (1, dict(normalized_opponent_key="other")),
                    (1, dict(normalization_status="")),
                    (2, dict(team_score="40")),
                    (2, dict(opponent_score="35")),
                    (2, dict(opponent_score="")),
                    (2, dict(raw_text="different evidence")),
                    (3, dict(team_score="")),
                ):
                    modified = [dict(row) for row in rows]
                    modified[index].update(change)
                    with self.subTest(index=index, change=change), self.assertRaises(hardening.WorkflowError):
                        verify(population=modified)
                with self.assertRaises(hardening.WorkflowError):
                    verify(population=rows[:-1])
                with self.assertRaises(hardening.WorkflowError):
                    verify(population=rows[:-1] + [rows[0]])
                p.write_bytes(b"changed package")
                self.assertEqual(verify(), (set(), set()))



    def test_boise_source_locator_projection_is_exact_and_missing_literals_stay_blank(self):
        parent = [dict(research_game_id=str(i), source_citation=f"Accepted source {i}",
                       raw_source_row="" if i < 62 else f"Literal {i}") for i in range(254)]
        original = [dict(source_game_id=str(i), source_program_key="boise-state",
                         source_page="", raw_text=row["raw_source_row"],
                         team_score="10", opponent_score="8")
                    for i, row in enumerate(parent)]
        rows = [dict(r) for r in original]
        self.assertEqual(boise_source_locator_evidence("other", BOISE_LOCATOR_PARENT_SHA256, parent, rows), "")
        self.assertEqual(boise_source_locator_evidence("boise-state", "0"*64, parent, rows), "")
        self.assertEqual(rows, original)
        evidence = boise_source_locator_evidence("boise-state", BOISE_LOCATOR_PARENT_SHA256, parent, rows)
        self.assertEqual(evidence, boise_source_locator_evidence(
            "boise-state", BOISE_LOCATOR_PARENT_SHA256, parent, rows, verify=True))
        records = json.loads(evidence.split("```json\n")[1].split("\n```")[0])["rows"]
        self.assertEqual(len(records), 62)
        self.assertEqual({r["source_game_id"] for r in records}, {str(i) for i in range(62)})
        for before, after, accepted in zip(original, rows, parent):
            self.assertEqual(after, dict(before, source_page=accepted["source_citation"]))
        for field, value in (("source_page", "wrong citation"), ("raw_text", "invented text"),
                             ("source_game_id", "wrong id"), ("source_program_key", "other")):
            altered = [dict(r) for r in rows]
            altered[0][field] = value
            with self.subTest(field=field), self.assertRaises(ValueError):
                boise_source_locator_evidence("boise-state", BOISE_LOCATOR_PARENT_SHA256, parent, altered, verify=True)
        with self.assertRaises(ValueError):
            boise_source_locator_evidence("boise-state", BOISE_LOCATOR_PARENT_SHA256, parent, rows[:-1], verify=True)

    def test_boise_locator_successor_keeps_exact_score_authority(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "candidate.zip"
            p.write_bytes(b"fixture")
            notes = "- Stage 3B checkpoint SHA-256: " + hardening._BOISE_REVIEWED_PARENT_SHA256
            fields = ("game_date", "normalized_opponent_key", "played_result", "team_score", "opponent_score", "raw_text")
            rows = [dict(zip(fields, values), source_game_id=gid,
                         source_program_key="boise-state", normalization_status="RESEARCH_ACCEPTED")
                    for gid, values in hardening._BOISE_REVIEWED_SCORE_ROWS.items()]
            rows += [dict(source_game_id=f"other-{i}", source_program_key="boise-state",
                          team_score="10", opponent_score="20") for i in range(251)]
            for digest in (hardening._BOISE_REVIEWED_PACKAGE_SHA256,
                           hardening._BOISE_REVIEWED_LOCATOR_SUCCESSOR_SHA256):
                with patch.object(hardening, "sha256_file", return_value=digest):
                    self.assertEqual(hardening.reviewed_boise_score_exceptions(
                        p, school_key="boise-state", games=rows, notes=notes),
                        ({"BOISE-EXP-S1-ORE-1949-004"}, {"BOISE-EXP-S1-ORE-1939-002"}))
                    altered = [dict(r) for r in rows]
                    altered[0]["team_score"] = "47"
                    with self.assertRaises(hardening.WorkflowError):
                        hardening.reviewed_boise_score_exceptions(
                            p, school_key="boise-state", games=altered, notes=notes)


if __name__ == "__main__":
    unittest.main()
