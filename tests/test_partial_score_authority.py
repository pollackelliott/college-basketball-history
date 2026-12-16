"""Partial-score authority, exact oriented ingestion and browser regression."""
import csv
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import partial_score_authority as auth
from ingest_school import build_new_canonical, build_assertion, scores_match
from build_site_data import perspective_game


class PartialScoreAuthorityTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.repo = Path(self.tmp.name)
        self.school = "sample"
        self.path = self.repo / "schools" / self.school
        self.path.mkdir(parents=True)
        self.row = {"source_program_key": self.school, "source_game_id": "S-1",
                    "normalized_opponent_key": "rival", "normalized_opponent_name": "Rival",
                    "season_label": "1930-1931", "game_date": "1930-12-13",
                    "team_score": "42", "opponent_score": "", "played_result": "L",
                    "source_page": "Two conflicting opponent scores, agreed 42 and loss",
                    "raw_text": "", "normalization_status": "RESEARCH_ACCEPTED",
                    "administrative_status": "", "curated_site_type": "UNKNOWN"}
        self.record = {"source_game_id": "S-1", "representation": "LEGACY_SOURCE_LOCATOR",
                       "source": "Contemporary reports", "locator": self.row["source_page"],
                       "source_row_sha256": "f"*64}
        data = {"ledger_commit": "a"*40, "ledger_git_blob": "b"*40,
                "ledger_sha256": "c"*64, "rows": [self.record]}
        raw = json.dumps(data, sort_keys=True) + "\n"
        self.notes = auth.LEDGER_HEADING + "\n\n```json\n" + raw + "```\n"
        (self.path / "source-notes.md").write_text(self.notes, encoding="utf-8")
        self.binding = (tuple(self.row[k] for k in auth.PROJECTION_FIELDS) + ("f"*64,))
        for name, value in (
            ("LEDGER_BINDINGS", {self.school: (hashlib.sha256(raw.encode()).hexdigest(),
                                               "a"*40, "b"*40, "c"*64, 1)}),
            ("SCORE_BINDINGS", {(self.school, "S-1"): self.binding}),
        ):
            p = patch.object(auth, name, value)
            p.start()
            self.addCleanup(p.stop)
        self.write_source(self.row)

    def write_source(self, row):
        with (self.path / "source-games.csv").open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(row))
            writer.writeheader()
            writer.writerow(row)

    def test_exact_partial_score_and_oriented_public_projection(self):
        accepted, errors = auth.source_score_authority(self.repo, self.school, [self.row])
        self.assertEqual(accepted, {"S-1": self.row})
        self.assertEqual(errors, [])
        game = build_new_canonical(self.row, "C-1", {}, {})
        assertion = build_assertion(self.row, "C-1", "NO_SAME_SEASON_TEAM_PAIR")
        self.assertEqual((game["team_a_score"], game["team_b_score"], game["result_winner_team_key"]),
                         ("", "42", "rival"))
        self.assertFalse(scores_match(self.row, game))  # no partial-score identity shortcut
        self.assertEqual(auth.canonical_score_errors(self.repo, [game], [assertion]), [])
        for team, scores, result in (("sample", (42, None), "L"), ("rival", (None, 42), "W")):
            public = perspective_game(game, team, {"sample":"Sample", "rival":"Rival"}, {}, {})
            self.assertEqual((public["team_score"], public["opponent_score"]), scores)
            self.assertFalse(public["score_known"])
            self.assertEqual(public["result"], result)

    def test_source_fail_closed(self):
        for field, value in (("team_score","43"), ("team_score",""), ("opponent_score","50"),
                             ("played_result","W"), ("played_result",""), ("game_date",""),
                             ("source_page","different"), ("raw_text","changed"),
                             ("source_program_key","other"), ("normalized_opponent_key","other"),
                             ("source_game_id","OTHER"), ("normalization_status","UNRESOLVED")):
            with self.subTest(field=field, value=value):
                accepted, errors = auth.source_score_authority(
                    self.repo, self.school, [dict(self.row, **{field:value})])
                self.assertFalse(accepted)
                self.assertTrue(errors)
        self.assertTrue(auth.source_score_authority(self.repo, self.school, [self.row,self.row])[1])
        (self.path / "source-notes.md").write_text(self.notes.replace("Contemporary reports","Changed"))
        self.assertTrue(auth.source_score_authority(self.repo, self.school, [self.row])[1])

    def test_canonical_fail_closed(self):
        game = build_new_canonical(self.row, "C-1", {}, {})
        assertion = build_assertion(self.row, "C-1", "NO_SAME_SEASON_TEAM_PAIR")
        for changed, linked in (
            (game, []), (game, [assertion, assertion]),
            (game, [dict(assertion, canonical_game_id="C-2")]),
            (game, [dict(assertion, team_score="43")]),
            (game, [dict(assertion, source_page="changed")]),
            (dict(game, team_b_score="43"), [assertion]),
            (dict(game, team_b_score=""), [assertion]),
            (dict(game, team_a_score="50"), [assertion]),
            (dict(game, result_winner_team_key="sample"), [assertion]),
            (dict(game, season_label="1931-1932"), [assertion]),
        ):
            with self.subTest(changed=changed, linked=linked):
                self.assertTrue(auth.canonical_score_errors(self.repo,[changed],linked))
        self.write_source(dict(self.row, played_result="W"))
        self.assertTrue(auth.canonical_score_errors(self.repo,[game],[assertion]))

    def test_ordinary_both_blank_and_complete_unchanged(self):
        for a,b in (("",""),("50","42")):
            row = dict(self.row, source_game_id="OTHER", team_score=a, opponent_score=b)
            self.assertEqual(auth.source_score_authority(self.repo,self.school,[row]), ({},[]))



class DirectPartialScoreAuthorityTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.repo = Path(self.tmp.name)
        self.school = "texas-state"
        self.path = self.repo / "schools" / self.school
        self.path.mkdir(parents=True)
        self.raw = "{\n  \"games\": [\n    {\n      \"aggregate_result_allocation_used\": false,\n      \"competitive_inclusion\": true,\n      \"direct_outcome_excerpt\": \"Southwestern basket ball team defeated Southwest Texas normal\",\n      \"evidence_kind\": \"DIRECT_OUTCOME_STATEMENT\",\n      \"literal_source_row\": \"The Southwestern basket ball team defeated Southwest Texas normal of San Marcos by a score of 3-1 to 14.\",\n      \"missing_field\": \"opponent_score\",\n      \"opponent_score\": \"\",\n      \"outcome_adjudication\": \"Explicit contemporary report states Southwestern defeated the target. Preserve 14; winning score OCR unresolved.\",\n      \"research_game_id\": \"TXST-EXP-S1-001461\",\n      \"result\": \"L\",\n      \"season\": \"1917-1918\",\n      \"source_citation\": \"https://texashistory.unt.edu/ark:/67531/metapth609231/m1/2/\",\n      \"team_score\": \"14\"\n    },\n    {\n      \"aggregate_result_allocation_used\": false,\n      \"competitive_inclusion\": true,\n      \"direct_outcome_excerpt\": \"SOUTHWEST TEXAS W 29-6\",\n      \"evidence_kind\": \"DIRECT_OUTCOME_STATEMENT\",\n      \"literal_source_row\": \"SOUTHWEST TEXAS W 29-6\",\n      \"missing_field\": \"opponent_score\",\n      \"opponent_score\": \"\",\n      \"outcome_adjudication\": \"Reciprocal Sam Houston annual-results row uses Sam Houston result orientation; W is a loss for Texas State. Series separately asserts 19-6; preserve 6 and unknown winning score.\",\n      \"research_game_id\": \"TXST-EXP-S1-001462\",\n      \"result\": \"L\",\n      \"season\": \"1919-1920\",\n      \"source_citation\": \"https://gobearkats.com/documents/download/2025/8/12/records_menbb_2025.pdf#page=30\",\n      \"team_score\": \"6\"\n    }\n  ],\n  \"research_base_sha\": \"439193f4434d276d553b60fdd0c55c9b4da32a4e\",\n  \"schema_version\": 1,\n  \"school_key\": \"texas-state\"\n}\n"
        self.notes = (auth.DIRECT_EVIDENCE_HEADING + "\n\n"
                      "- Evidence member SHA-256: 426b84dc73ff89baff9d3be8994e0d2d512ab085bd4243b3fdbc4df9c0e60c53\n\n"
                      "```json\n" + self.raw + "```\n")
        (self.path / "source-notes.md").write_text(self.notes, encoding="utf-8")
        self.rows = [
            dict(zip(auth.DIRECT_SOURCE_FIELDS, binding),
                 source_program_key=school, source_game_id=sid,
                 normalized_opponent_name="Opponent", normalization_status="RESEARCH_ACCEPTED",
                 administrative_status="", curated_site_type="UNKNOWN")
            for (school, sid), binding in auth.DIRECT_SCORE_BINDINGS.items()
        ]
        with (self.path / "source-games.csv").open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(self.rows[0]))
            writer.writeheader()
            writer.writerows(self.rows)

    def test_exact_direct_outcome_projection(self):
        accepted, errors = auth.source_score_authority(self.repo, self.school, self.rows)
        self.assertEqual(errors, [])
        self.assertEqual(set(accepted), {r["source_game_id"] for r in self.rows})
        games, assertions = [], []
        for i, row in enumerate(self.rows):
            cid = "C-" + str(i)
            game = build_new_canonical(row, cid, {}, {})
            games.append(game)
            assertions.append(build_assertion(row, cid, "NO_SAME_SEASON_TEAM_PAIR"))
            self.assertFalse(scores_match(row, game))
            public = perspective_game(game, self.school,
                                      {self.school: self.school, row["normalized_opponent_key"]: "Opponent"},
                                      {}, {})
            self.assertEqual((public["team_score"], public["opponent_score"], public["result"]),
                             (int(row["team_score"]), None, "L"))
            self.assertFalse(public["score_known"])
        self.assertEqual(auth.canonical_score_errors(self.repo, games, assertions), [])
        self.assertTrue(auth.canonical_score_errors(self.repo, games, assertions + [assertions[0]]))
        altered = [dict(games[0], result_winner_team_key=self.school), games[1]]
        self.assertTrue(auth.canonical_score_errors(self.repo, altered, assertions))

    def test_direct_evidence_fail_closed(self):
        for field, value in (("team_score", "15"), ("team_score", ""), ("opponent_score", "29"),
                             ("played_result", "W"), ("game_date", "1918-01-23"),
                             ("normalized_opponent_key", "other"), ("source_page", "changed"),
                             ("raw_text", "changed"), ("source_opponent_label", "changed"),
                             ("source_game_id", "unknown"), ("normalization_status", "UNRESOLVED")):
            with self.subTest(field=field, value=value):
                self.assertTrue(auth.source_score_authority(
                    self.repo, self.school, [dict(self.rows[0], **{field: value}), self.rows[1]])[1])
        self.assertTrue(auth.source_score_authority(self.repo, self.school, self.rows[:1])[1])
        self.assertTrue(auth.source_score_authority(self.repo, self.school, [])[1])
        self.assertTrue(auth.source_score_authority(self.repo, self.school, self.rows + self.rows[:1])[1])
        for notes in (self.notes.replace("DIRECT_OUTCOME_STATEMENT", "INFERRED"),
                      self.notes + self.notes, self.notes.replace("Evidence member SHA-256", "Unbound digest"),
                      self.notes.replace("Preserve 14", "Preserve 15")):
            (self.path / "source-notes.md").write_text(notes, encoding="utf-8")
            self.assertTrue(auth.source_score_authority(self.repo, self.school, self.rows)[1])

    def test_exact_mixed_candidate_scope(self):
        req = {"school_key": self.school, "request_id": "texas-state-expansion-stage2-census-0002",
               "target_sha": "0b9b594bc672430f772f41ef15d93fd267a399d4",
               "expected_protected_main_sha": "68c936f9104d2a42888c1998b4a601097adb3e94"}
        manifest = {"stage2_status": "BLOCKED", "capability_census_status": "PREFLIGHT_BLOCKED"}
        blockers = {f"{r['source_game_id']}: only one score is populated or registered partial-score authority changed"
                    for r in self.rows} | auth.DIRECT_PARTIAL_DISPLAY_BLOCKERS
        paths = auth.DIRECT_PARTIAL_CANDIDATE_PATHS
        self.assertTrue(auth.exact_direct_partial_score_candidate_scope(paths, req, manifest, blockers))
        for p, q, m, bl in ((paths | {"data/reference/programs.csv"}, req, manifest, blockers),
                            (paths, dict(req, target_sha="0"*40), manifest, blockers),
                            (paths, req, dict(manifest, stage2_status="CAPABILITY_CENSUS_READY"), blockers),
                            (paths, req, manifest, blockers | {"new blocker"}),
                            (paths, req, manifest, blockers - auth.DIRECT_PARTIAL_DISPLAY_BLOCKERS)):
            self.assertFalse(auth.exact_direct_partial_score_candidate_scope(p, q, m, bl))

class ReviewedPackagePartialScoreTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.repo = Path(self.tmp.name)
        self.school = "boise-state"
        self.path = self.repo / "schools" / self.school
        self.path.mkdir(parents=True)
        member = "# boise-state research package notes\n\n## Stage 4 deterministic authoring\n\n- Stage 3B checkpoint SHA-256: 78b7bd60c3f7f9632f4bd24751745ca09150a88dfe28f34845257bdb73ab75d0\n- Research base SHA: 1c3bb7f1d3231c604c413ed75a4afc17b0388089\n- Stage 3B status: COMPLETE\n- Competitive games: 254\n- Primary-source historical results cutoff: 1969-1970\n- Required completed-season cutoff: 2025-2026\n- Coverage cutoffs are explicit Research declarations; media-guide titles and filenames are not coverage inference rules.\n- Package authoring was mechanical from durable Stage 3B state; no historical research or reinterpretation was performed by Stage 4.\n\n## Final game census\n\n- POSTSEASON: 35\n- REGULAR_SEASON: 219\n\n## Final H/A/N census\n\n- NEUTRAL: 25\n- OPPONENT_HOME: 91\n- SOURCE_PROGRAM_HOME: 79\n- UNKNOWN: 59\n\n\n## Expansion Freeze authority\n\nresearch_base_sha: 1c3bb7f1d3231c604c413ed75a4afc17b0388089\nCompetitive varsity inception: 1932-1933\nThe baseline is inherited; this Freeze certifies only the accepted supplemental Research.\n"
        self.notes = "# Inherited notes\n\n" + auth.REVIEWED_PACKAGE_MARKER + "\n\n" + member
        self.notes_path = self.path / "notes.md"
        self.notes_path.write_text(self.notes, encoding="utf-8")
        # A fixture's actual bytes are bound; exact live digest is additionally
        # checked against the unchanged Phase 0 package in the candidate replay.
        binding = {self.school: (len(member.encode()), hashlib.sha256(member.encode()).hexdigest())}
        p = patch.object(auth, "REVIEWED_PACKAGE_NOTES", binding)
        p.start()
        self.addCleanup(p.stop)
        self.row = dict(zip(auth.DIRECT_SOURCE_FIELDS, auth.REVIEWED_PACKAGE_SCORES[
            (self.school, "BOISE-EXP-S1-ORE-1949-004")]),
            source_program_key=self.school, source_game_id="BOISE-EXP-S1-ORE-1949-004",
            normalized_opponent_name="Eastern Oregon", normalization_status="RESEARCH_ACCEPTED",
            administrative_status="", curated_site_type="UNKNOWN")
        with (self.path / "source-games.csv").open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(self.row))
            writer.writeheader()
            writer.writerow(self.row)

    def test_exact_reviewed_package_and_public_projection(self):
        self.assertEqual(auth.source_score_authority(self.repo, self.school, [self.row]),
                         ({self.row["source_game_id"]: self.row}, []))
        game = build_new_canonical(self.row, "C-1", {}, {})
        assertion = build_assertion(self.row, "C-1", "NO_SAME_SEASON_TEAM_PAIR")
        self.assertEqual(auth.canonical_score_errors(self.repo, [game], [assertion]), [])
        self.assertFalse(scores_match(self.row, game))
        for team, scores, result in ((self.school, (None, 34), "W"),
                                     ("eastern-oregon", (34, None), "L")):
            public = perspective_game(game, team, {self.school: "Boise State",
                                                   "eastern-oregon": "Eastern Oregon"}, {}, {})
            self.assertEqual((public["team_score"], public["opponent_score"]), scores)
            self.assertFalse(public["score_known"])
            self.assertEqual(public["result"], result)
        for altered, linked in ((dict(game, team_a_score="35"), [assertion]),
                                (dict(game, team_b_score=""), [assertion]),
                                (dict(game, result_winner_team_key="eastern-oregon"), [assertion]),
                                (game, []), (game, [assertion, assertion]),
                                (game, [dict(assertion, raw_text="changed")])):
            self.assertTrue(auth.canonical_score_errors(self.repo, [altered], linked))

    def test_reviewed_package_fail_closed(self):
        for field, value in (("team_score", "35"), ("opponent_score", "33"),
                             ("opponent_score", ""), ("played_result", "L"),
                             ("game_date", "1950-01-18"), ("season_label", "1950-1951"),
                             ("normalized_opponent_key", "other"), ("source_opponent_label", "other"),
                             ("raw_text", "changed"), ("source_page", "changed"),
                             ("source_game_id", "other"), ("source_program_key", "other"),
                             ("normalization_status", "UNRESOLVED"), ("administrative_status", "EXCLUDED")):
            with self.subTest(field=field, value=value):
                self.assertTrue(auth.source_score_authority(
                    self.repo, self.school, [dict(self.row, **{field: value})])[1])
        self.assertTrue(auth.source_score_authority(self.repo, self.school, [])[1])
        self.assertTrue(auth.source_score_authority(self.repo, self.school, [self.row, self.row])[1])
        for notes in (self.notes.replace("Competitive games: 254", "Competitive games: 255"),
                      self.notes + self.notes, "# Inherited notes only\n"):
            self.notes_path.write_text(notes, encoding="utf-8")
            self.assertTrue(auth.source_score_authority(self.repo, self.school, [self.row])[1])
        self.assertEqual(auth.source_score_authority(self.repo, self.school, []), ({}, []))

    def test_exact_reviewed_candidate_scope(self):
        request = {"school_key": self.school, "request_id": "boise-state-expansion-stage2-census-0001",
                   "target_sha": "4ddb59d72427e10423794a887ce1cdd11f039432", "expected_protected_main_sha": "36f787cb1546a75c48ce6978c57ca9867983cfb7"}
        manifest = {"stage2_status": "BLOCKED", "capability_census_status": "PREFLIGHT_BLOCKED"}
        blockers = {self.row["source_game_id"] + ": only one score is populated or registered partial-score authority changed"}
        paths = auth.DIRECT_PARTIAL_CANDIDATE_PATHS
        check = auth.exact_reviewed_package_partial_score_candidate_scope
        self.assertTrue(check(paths, request, manifest, blockers))
        self.assertFalse(check(paths | {"data/reference/programs.csv"}, request, manifest, blockers))
        self.assertFalse(check(paths, dict(request, target_sha="0"*40), manifest, blockers))
        self.assertFalse(check(paths, request, manifest, blockers | {"other blocker"}))


class BrowserPartialScoreTest(unittest.TestCase):
    def test_actual_render_and_margin_exclusion(self):
        if not shutil.which("node"):
            self.skipTest("Node required for actual browser function rehearsal")
        html = (ROOT / "site/index.html").read_text(encoding="utf-8")
        def function(name):
            marker = "function " + name + "("
            self.assertEqual(html.count(marker), 1)
            return marker + html.split(marker,1)[1].split("\nfunction ",1)[0]
        code = "\n".join(function(name) for name in ("scoreText", "largestVictoryFor"))
        code += """
const canonicalWinnerKey = (g) => g.winner;
const gameSortValue = (g) => g.id;
const a = {teamScore:42,oppScore:null,scoreKnown:false,overtimePeriods:0};
const b = {teamScore:null,oppScore:38,scoreKnown:false,overtimePeriods:0};
const full = {teamScore:60,oppScore:50,scoreKnown:true,overtimePeriods:1};
const missing = {teamScore:null,oppScore:null,scoreKnown:false,overtimePeriods:0};
const games = [{id:'partial',scoreKnown:false,scores:{a:99,b:null},winner:'a'},
               {id:'complete',scoreKnown:true,scores:{a:60,b:50},winner:'a'}];
process.stdout.write(JSON.stringify([scoreText(a),scoreText(b),scoreText(full),
                                    scoreText(missing),largestVictoryFor(games,'a','a','b').id]));
"""
        out = json.loads(subprocess.check_output(["node","-e",code],cwd=ROOT))
        self.assertEqual(out, ["42–?", "?–38", "60–50 (OT)", "—", "complete"])
        self.assertEqual(html.count('const scoreA = game.scores[teamA] ?? "—";'), 2)
        self.assertEqual(html.count('const scoreB = game.scores[teamB] ?? "—";'), 2)


class CandidateScopeTest(unittest.TestCase):
    def test_blocked_census_replay_transports_authenticated_preview(self):
        workflow = (ROOT / ".github/workflows/stage2-candidate-runtime-rehearsal.yml").read_text()
        marker = "print('EXACT_NINE_PARTIAL_SCORE_INGESTION_AND_PUBLIC_PROJECTION=PASS')"
        invocation = workflow.split(marker, 1)[1].split("          finally:", 1)[0]
        self.assertIn("phase0_preview_bytes=authority.get('phase0_preview_bytes')", invocation)

    def test_scope_exact_and_negative(self):
        req = {"school_key":"gonzaga", "request_id":"gonzaga-expansion-stage2-census-0001",
               "target_sha":"d3156241be8c1c2328c5d2d59bd21d56a46cbf92", "expected_protected_main_sha":"b59170fa6456d8352e97791eaaadeeb8e3892e4b"}
        manifest = {"stage2_status":"BLOCKED","capability_census_status":"PREFLIGHT_BLOCKED"}
        blockers = {f"{sid}: only one score is populated" for school,sid in auth.SCORE_BINDINGS}
        paths = auth.PARTIAL_CANDIDATE_PATHS
        self.assertTrue(auth.exact_partial_score_candidate_scope(paths,req,manifest,blockers))
        for p,q,m,b in ((paths|{"data/canonical/games.csv"},req,manifest,blockers),
                        (paths,dict(req, target_sha="x"*40),manifest,blockers),
                        (paths,req,dict(manifest,stage2_status="CAPABILITY_CENSUS_READY"),blockers),
                        (paths,req,manifest,blockers|{"other"})):
            self.assertFalse(auth.exact_partial_score_candidate_scope(p,q,m,b))


if __name__ == "__main__":
    unittest.main()
