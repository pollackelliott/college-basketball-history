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
