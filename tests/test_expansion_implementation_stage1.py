"""Fail-closed Stage 1 adapter tests. Synthetic authority is never published."""
import json
import tempfile
import subprocess
import unittest
from pathlib import Path

import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from expansion_implementation_stage1 import (
    Stage1Stop, build_candidate, classify_current_main_canonical_drift,
    csv_rows, materialize_support, prepare_current_main_identity_rebase,
    canonical_bytes, reconcile_canonical, render_csv, sha256, stage1,
)
from all_history_expansion_freeze import canonical_row_sha256, OPPONENT_EXTENSION_FIELDS


def support(action, candidate, original=None, changed="", identity_label="A"):
    return {"support_id": "support-" + identity_label, "support_action": action,
            "source_opponent_label": candidate["source_opponent_label"],
            "canonical_opponent_key": candidate["canonical_opponent_key"],
            "baseline_row_sha256": canonical_row_sha256(original) if original is not None else "",
            "changed_fields": changed, "candidate_row_json": json.dumps(candidate),
            "evidence_basis": "mock fixture"}


class Stage1FoundationTests(unittest.TestCase):
    def setUp(self):
        self.original = {"source_program_key":"sample", "source_opponent_label":"Team A",
                         "canonical_opponent_key":"a", "audit_note":"old", "games_currently_assigned":"1"}
        self.opp_fields = list(self.original)
        self.source1 = {"source_game_id":"OLD-1", "source_program_key":"sample",
                        "season_label":"1978-1979", "normalized_opponent_key":"a", "game_date":"1978-12-01",
                        "team_score":"60", "opponent_score":"40"}
        self.source2 = {**self.source1, "source_game_id":"NEW-1", "season_label":"1966-1967"}
        self.venue = {"venue_key":"hall", "source_program_key":"sample", "notes":"old",
                      "games_currently_assigned":"1"}

    def test_reuse_inherited_is_nonmutating(self):
        original = self.original.copy()
        rows, counts, _ = materialize_support([original], self.opp_fields,
            [support("REUSE_INHERITED", original, original)],
            ("source_opponent_label", "canonical_opponent_key"), OPPONENT_EXTENSION_FIELDS,"opponent")
        self.assertEqual(rows, [original])
        self.assertEqual(counts["REUSE_INHERITED"],1)
        self.assertEqual(self.original, original)

    def test_allowed_extension_is_additive_and_does_not_touch_baseline(self):
        original = self.original.copy()
        extension = {**original,"audit_note":"old; new evidence"}
        rows, counts, _ = materialize_support([original],self.opp_fields,
            [support("EXTEND_INHERITED", extension, original, "audit_note")],
            ("source_opponent_label", "canonical_opponent_key"), OPPONENT_EXTENSION_FIELDS,"opponent")
        self.assertEqual(rows,[extension]);self.assertEqual(original,self.original)
        self.assertEqual(counts["EXTEND_INHERITED"],1)

    def test_changed_baseline_rejected(self):
        candidate={**self.original,"audit_note":"new"}
        item=support("EXTEND_INHERITED",candidate,self.original,"audit_note")
        item["baseline_row_sha256"]="0"*64
        with self.assertRaisesRegex(Stage1Stop,"hash changed"):
            materialize_support([self.original],self.opp_fields,[item],
                ("source_opponent_label","canonical_opponent_key"),OPPONENT_EXTENSION_FIELDS,"opponent")

    def test_unsupported_extension_rejected(self):
        item=support("EXTEND_INHERITED",{**self.original,"canonical_opponent_key":"renamed"},self.original,"canonical_opponent_key")
        with self.assertRaises(Stage1Stop):
            materialize_support([self.original],self.opp_fields,[item],
                ("source_opponent_label","canonical_opponent_key"),OPPONENT_EXTENSION_FIELDS,"opponent")

    def test_new_support_collision_and_duplicate_identity_refused(self):
        item=support("NEW_SUPPLEMENTAL",self.original)
        with self.assertRaisesRegex(Stage1Stop,"collides"):
            materialize_support([self.original],self.opp_fields,[item],
                ("source_opponent_label","canonical_opponent_key"),OPPONENT_EXTENSION_FIELDS,"opponent")
        distinct={**self.original,"source_opponent_label":"Team B"}
        two=[support("NEW_SUPPLEMENTAL",distinct,identity_label="1"),support("NEW_SUPPLEMENTAL",distinct,identity_label="2")]
        with self.assertRaisesRegex(Stage1Stop,"duplicate"):
            materialize_support([self.original],self.opp_fields,two,
                ("source_opponent_label","canonical_opponent_key"),OPPONENT_EXTENSION_FIELDS,"opponent")

    def fixture(self):
        b={"source_fields":list(self.source1),"source_rows":[self.source1],
            "opponent_fields":self.opp_fields,"opponent_rows":[self.original],
            "venue_fields":list(self.venue),"venue_rows":[self.venue]}
        b["package_bytes"]={"source-games.csv":render_csv(b["source_fields"],b["source_rows"]),
             "opponents.csv":render_csv(self.opp_fields,[self.original]),
             "venues.csv":render_csv(list(self.venue),[self.venue]),
             "conferences.csv":b"school,conference\nsample,Independent\n",
             "notes.md":b"Original notes\n", "source-notes.md":b"Original source notes\n"}
        new_opp={**self.original,"source_opponent_label":"Team B","canonical_opponent_key":"b"}
        v={"source_game_id":"NEW-1", "source_program_key":"sample", "season_label":"1966-1967",
           "normalized_opponent_key":"b", "game_date":"1966-12-01", "team_score":"60", "opponent_score":"40"}
        validated={"source_rows":[v],"opponent_support_rows":[support("NEW_SUPPLEMENTAL",new_opp)],
                   "venue_support_rows":[], "season_accounting_rows":[],"non_d1_scan_rows":[],"residual_rows":[]}
        payload={"expansion-notes.md":b"Additional historical notes\n",
                 "expansion-source-notes.md":b"Additional source notes\n"}
        return b,validated,payload

    def test_complete_candidate_preserves_inherited_ids_and_conference(self):
        base,valid,payload=self.fixture()
        candidate,census=build_candidate(base,payload,valid)
        _,sources=csv_rows(candidate["source-games.csv"],"candidate")
        self.assertEqual([r["source_game_id"] for r in sources],["OLD-1","NEW-1"])
        self.assertEqual(sources[0],self.source1)
        self.assertEqual(candidate["conferences.csv"],base["package_bytes"]["conferences.csv"])
        self.assertTrue(candidate["notes.md"].startswith(base["package_bytes"]["notes.md"]))
        self.assertEqual(census["opponent_support_actions"]["NEW_SUPPLEMENTAL"],1)

    def test_duplicate_source_game_id_rejected(self):
        base,valid,payload=self.fixture()
        valid["source_rows"][0]["source_game_id"]="OLD-1"
        with self.assertRaisesRegex(Stage1Stop,"Duplicate"):
            build_candidate(base,payload,valid)

    def test_existing_canonical_reuse_and_ambiguity(self):
        src={**self.source2, "normalized_opponent_key":"a"}
        can={"canonical_game_id":"CB-1","season_label":"1966-1967","team_a_key":"a","team_b_key":"sample",
             "team_a_score":"40","team_b_score":"60","game_date":"1978-12-01"}
        src["game_date"]="1978-12-01"
        match=reconcile_canonical("sample",[src],[can])
        self.assertEqual(match["counts"]["REUSE_CANONICAL"],1)
        self.assertEqual(match["game_rows"][0]["canonical_game_id"],"CB-1")
        multiple=reconcile_canonical("sample",[src],[can,{**can,"canonical_game_id":"CB-2"}])
        self.assertEqual(multiple["counts"]["IDENTITY_REVIEW_BLOCKER"],1)

    def test_frozen_two_game_claim_recovers_distinct_other_game(self):
        # These are generic fixtures for a known score-claim plus a second
        # independently frozen game from the same opponent/season; no school
        # key or game ID is encoded in the production implementation.
        cases = (
            ("1914-1915", "31", "36", "16", "23", ""),
            ("1942-1943", "20", "50", "32", "43", ""),
            ("1947-1948", "42", "58", "39", "54", "1947-12-13"),
        )
        for season, claim_score, claim_opp, other_score, other_opp, claim_date in cases:
            with self.subTest(season=season):
                claimed = {
                    "source_game_id": "CLAIMED", "source_program_key": "sample",
                    "season_label": season, "normalized_opponent_key": "a",
                    "game_date": claim_date, "team_score": claim_score,
                    "opponent_score": claim_opp, "played_result": "L",
                    "curated_site_type": "OPPONENT_HOME",
                }
                separate = {
                    **claimed, "source_game_id": "SEPARATE", "game_date": "",
                    "team_score": other_score, "opponent_score": other_opp,
                    "curated_site_type": "UNKNOWN",
                }
                can = {
                    "canonical_game_id": "CB-1", "season_label": season,
                    "team_a_key": "a", "team_b_key": "sample",
                    "team_a_score": claim_opp, "team_b_score": claim_score,
                    "game_date": claim_date, "site_type": "TEAM_A_HOME",
                    "designated_home_team_key": "a", "overtime_periods": "0",
                }
                original = separate.copy(), claimed.copy(), can.copy()
                result = reconcile_canonical("sample", [separate, claimed], [can])
                self.assertEqual(result["counts"]["REUSE_CANONICAL"], 1)
                self.assertEqual(result["counts"]["PROVISIONAL_NEW_CANONICAL"], 1)
                self.assertEqual(result["counts"]["IDENTITY_REVIEW_BLOCKER"], 0)
                rows = {r["source_game_id"]: r for r in result["game_rows"]}
                self.assertEqual(rows["CLAIMED"]["canonical_game_id"], "CB-1")
                self.assertEqual(rows["SEPARATE"]["classification"], "PROVISIONAL_NEW_CANONICAL")
                self.assertEqual(rows["SEPARATE"]["canonical_game_id"], "")
                self.assertEqual(rows["SEPARATE"]["candidate_canonical_game_id"], "")
                self.assertEqual(rows["SEPARATE"]["match_method"],
                                 "DISTINCT_FROZEN_PEER_FULL_SCORE_CANONICAL_CLAIM")
                self.assertEqual((separate, claimed, can), original)

    def test_frozen_peer_identity_never_assumes_distinct_without_full_proof(self):
        claim = {
            "source_game_id": "CLAIMED", "source_program_key": "sample",
            "season_label": "1942-1943", "normalized_opponent_key": "a",
            "game_date": "", "team_score": "20", "opponent_score": "50",
            "played_result": "L", "curated_site_type": "OPPONENT_HOME",
        }
        other = {
            **claim, "source_game_id": "OTHER", "team_score": "32",
            "opponent_score": "43", "curated_site_type": "UNKNOWN",
        }
        can = {
            "canonical_game_id": "CB-1", "season_label": "1942-1943",
            "team_a_key": "a", "team_b_key": "sample",
            "team_a_score": "50", "team_b_score": "20",
            "game_date": "", "site_type": "TEAM_A_HOME",
            "designated_home_team_key": "a",
        }
        # One frozen row only: a score disagreement is not an identity proof.
        lone = reconcile_canonical("sample", [other], [can])
        self.assertEqual(lone["counts"]["IDENTITY_REVIEW_BLOCKER"], 1)

        # A shared exact source score may be a transcription disagreement.
        partial = reconcile_canonical(
            "sample", [{**other, "team_score": "20"}, claim], [can],
        )
        self.assertEqual(partial["counts"]["PROVISIONAL_NEW_CANONICAL"], 0)

        # Three same-pair frozen rows no longer provide the exact two-row proof.
        third = {**other, "source_game_id": "THIRD",
                 "team_score": "33", "opponent_score": "42"}
        triple = reconcile_canonical("sample", [other, claim, third], [can])
        self.assertEqual(triple["counts"]["IDENTITY_REVIEW_BLOCKER"], 2)

        # Two plausible published candidates: no unique-identity assertion.
        alternate = {**can, "canonical_game_id": "CB-2",
                     "team_a_score": "62", "team_b_score": "44"}
        ambiguous = reconcile_canonical("sample", [other, claim], [can, alternate])
        self.assertEqual(ambiguous["counts"]["PROVISIONAL_NEW_CANONICAL"], 0)

        # A full-score peer matched by exact date but conflicting with canonical
        # scores cannot release the second row.
        dated_can = {**can, "game_date": "1942-12-04",
                     "team_a_score": "51", "team_b_score": "21"}
        dated_claim = {**claim, "game_date": "1942-12-04"}
        conflicted = reconcile_canonical(
            "sample", [other, dated_claim], [dated_can],
        )
        self.assertEqual(conflicted["counts"]["PROVISIONAL_NEW_CANONICAL"], 0)

        # Explicit same-day rows must never be auto-split by this rule.
        same_day_other = {**other, "game_date": "1942-12-04"}
        same_day = reconcile_canonical(
            "sample", [same_day_other, dated_claim], [dated_can],
        )
        self.assertEqual(same_day["counts"]["PROVISIONAL_NEW_CANONICAL"], 0)

        # A frozen asserted-identity override is not silently replaced.
        asserted = {**other, "identity_override": "MATCH_SOURCE_ASSERTION"}
        overridden = reconcile_canonical("sample", [asserted, claim], [can])
        self.assertEqual(overridden["counts"]["PROVISIONAL_NEW_CANONICAL"], 0)

    def test_complete_multi_candidate_cohort_distinct_provisional_game(self):
        base = {"source_program_key": "sample", "normalized_opponent_key": "a",
                "season_label": "1930-1931", "game_date": "", "played_result": "L",
                "normalization_status": "RESEARCH_ACCEPTED"}
        extra = dict(base, source_game_id="EXTRA", team_score="30", opponent_score="32",
                     curated_site_type="SOURCE_PROGRAM_HOME", source_page="Series A W 32-30")
        peer1 = dict(base, source_game_id="PEER1", team_score="30", opponent_score="43",
                     curated_site_type="OPPONENT_HOME", source_page="Series H W 43-30")
        peer2 = dict(base, source_game_id="PEER2", team_score="24", opponent_score="47",
                     curated_site_type="UNKNOWN", source_page="Series W 47-24")
        can1 = {"canonical_game_id": "CB-1", "season_label": base["season_label"],
                "team_a_key": "a", "team_b_key": "sample", "team_a_score": "43",
                "team_b_score": "30", "site_type": "TEAM_A_HOME", "game_date": "",
                "designated_home_team_key": "a"}
        can2 = dict(can1, canonical_game_id="CB-2", team_a_score="47", team_b_score="24",
                    site_type="UNKNOWN", designated_home_team_key="")
        source = [extra, peer1, peer2]
        canonical = [can1, can2]
        original = json.dumps([source, canonical], sort_keys=True)
        result = reconcile_canonical("sample", source, canonical)
        self.assertEqual(result["counts"], {"REUSE_CANONICAL": 2,
                         "PROVISIONAL_NEW_CANONICAL": 1, "IDENTITY_REVIEW_BLOCKER": 0})
        self.assertEqual(result["game_rows"][0]["match_method"],
                         "DISTINCT_FROZEN_COHORT_FULL_SCORE_CLAIMS")
        self.assertEqual(json.dumps([source, canonical], sort_keys=True), original)
        for bad_sources, bad_candidates in (
            ([dict(extra, curated_site_type="UNKNOWN"), peer1, peer2], canonical),
            ([dict(extra, curated_site_type="OPPONENT_HOME"), peer1, peer2], canonical),
            ([extra, dict(peer1, curated_site_type="UNKNOWN"), peer2], canonical),
            ([dict(extra, source_page=peer1["source_page"]), peer1, peer2], canonical),
            ([dict(extra, normalization_status="UNRESOLVED"), peer1, peer2], canonical),
            ([extra, peer1, dict(peer2, opponent_score="49")], canonical),
            ([extra, peer1, peer2], canonical + [dict(can2, canonical_game_id="CB-3")]),
            ([extra, peer1, peer2], [dict(can1, site_type="UNKNOWN",
                                         designated_home_team_key=""), can2]),
        ):
            with self.subTest(sources=bad_sources, candidates=bad_candidates):
                bad = reconcile_canonical("sample", bad_sources, bad_candidates)
                self.assertNotEqual(bad["game_rows"][0]["classification"],
                                    "PROVISIONAL_NEW_CANONICAL")

    def test_frozen_reciprocal_source_assertion_resolves_unique_candidate(self):
        from unittest.mock import patch

        src = {
            "source_game_id": "EXP-1", "source_program_key": "sample",
            "season_label": "1946-1947", "normalized_opponent_key": "a",
            "game_date": "1946-12-28", "team_score": "62", "opponent_score": "41",
            "played_result": "W", "curated_game_type": "REGULAR_SEASON",
            "identity_override": "MATCH_SOURCE_ASSERTION",
            "identity_override_basis": "accepted reciprocal identity research",
            "identity_match_program_key": "a",
            "identity_match_source_game_id": "A-1",
        }
        reciprocal = {
            "source_game_id": "A-1", "source_program_key": "a",
            "season_label": "1946-1947", "normalized_opponent_key": "sample",
            "game_date": "", "team_score": "41", "opponent_score": "60",
            "played_result": "L", "curated_game_type": "REGULAR_SEASON",
        }
        fields = list(reciprocal)
        canonical = {
            "canonical_game_id": "CB-1", "season_label": "1946-1947",
            "team_a_key": "a", "team_b_key": "sample",
            "team_a_score": "41", "team_b_score": "60", "game_date": "",
            "overtime_periods": "0",
        }
        reciprocal_csv = render_csv(fields, [reciprocal])
        with patch("expansion_implementation_stage1.git_bytes", return_value=reciprocal_csv):
            result = reconcile_canonical(
                "sample", [src], [canonical], repo=Path("/repo"), research_base="a" * 40,
            )
        row = result["game_rows"][0]
        self.assertEqual(result["counts"]["REUSE_CANONICAL"], 1)
        self.assertEqual(row["canonical_game_id"], "CB-1")
        self.assertEqual(
            row["match_method"],
            "FROZEN_RECIPROCAL_SOURCE_ASSERTION_UNIQUE_PAIR_SEASON_SCORE_DATE_INCOMPLETE",
        )
        self.assertEqual(row["field_disagreements"], ["score"])

    def test_frozen_reciprocal_source_assertion_fails_closed_on_result_conflict(self):
        from unittest.mock import patch

        src = {
            "source_game_id": "EXP-1", "source_program_key": "sample",
            "season_label": "1946-1947", "normalized_opponent_key": "a",
            "game_date": "1946-12-28", "team_score": "62", "opponent_score": "41",
            "played_result": "W", "curated_game_type": "REGULAR_SEASON",
            "identity_override": "MATCH_SOURCE_ASSERTION",
            "identity_override_basis": "accepted reciprocal identity research",
            "identity_match_program_key": "a",
            "identity_match_source_game_id": "A-1",
        }
        reciprocal = {
            "source_game_id": "A-1", "source_program_key": "a",
            "season_label": "1946-1947", "normalized_opponent_key": "sample",
            "game_date": "", "team_score": "60", "opponent_score": "41",
            "played_result": "W", "curated_game_type": "REGULAR_SEASON",
        }
        canonical = {
            "canonical_game_id": "CB-1", "season_label": "1946-1947",
            "team_a_key": "a", "team_b_key": "sample",
            "team_a_score": "41", "team_b_score": "60", "game_date": "",
        }
        reciprocal_csv = render_csv(list(reciprocal), [reciprocal])
        with patch("expansion_implementation_stage1.git_bytes", return_value=reciprocal_csv):
            result = reconcile_canonical(
                "sample", [src], [canonical], repo=Path("/repo"), research_base="a" * 40,
            )
        row = result["game_rows"][0]
        self.assertEqual(result["counts"]["IDENTITY_REVIEW_BLOCKER"], 1)
        self.assertEqual(row["match_method"], "SOURCE_ASSERTION_RECIPROCAL_RESULT_MISMATCH")

    def test_new_game_is_provisional_not_published(self):
        match=reconcile_canonical("sample",[self.source2],[])
        self.assertEqual(match["counts"]["PROVISIONAL_NEW_CANONICAL"],1)
        self.assertEqual(match["game_rows"][0]["canonical_game_id"],"")

    def test_no_output_under_repository_or_over_existing_output(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp)
            with self.assertRaisesRegex(Stage1Stop,"outside"):
                stage1(root,"sample",root/"artifact.zip","", "", "",root/"inside")
            with self.assertRaisesRegex(Stage1Stop,"already exists"):
                stage1(root,"sample",root/"artifact.zip","", "", "",root.parent)

    def test_reject_modified_or_unauthenticated_freeze_before_projection(self):
        from unittest.mock import patch
        from expansion_implementation_stage1 import stage1
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp)
            artifact=root/"freeze.zip";artifact.write_bytes(b"tampered")
            with patch("expansion_implementation_stage1.git_revision",return_value="a"*40):
                with self.assertRaisesRegex(Stage1Stop,"SHA-256 mismatch"):
                    stage1(root,"sample",artifact,"0"*64,"b"*40,"a"*40,root.parent/"new-expansion-test-output")
        

class PostFreezePackageCorrectionTests(unittest.TestCase):
    def _git(self, repo: Path, *args: str) -> str:
        cp = subprocess.run(
            ["git", "-C", str(repo), *args],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            check=True,
        )
        return cp.stdout.strip()

    def _build_repo(
        self,
        root: Path,
        package: dict[str, bytes],
        *,
        publish_proof: bool = True,
        target_branch: str = "data/sample-correction",
        mutate_after: bytes | None = None,
    ) -> tuple[str, str, bytes]:
        repo = root / "repo"
        repo.mkdir()
        self._git(repo, "init")
        self._git(repo, "config", "user.email", "test@example.com")
        self._git(repo, "config", "user.name", "Test")
        school = repo / "schools" / "sample"
        school.mkdir(parents=True)
        for name, raw in package.items():
            (school / name).write_bytes(raw)
        self._git(repo, "add", ".")
        self._git(repo, "commit", "-m", "research baseline")
        base = self._git(repo, "rev-parse", "HEAD")

        self._git(repo, "checkout", "-b", "correction")
        corrected = b"school,conference\nsample,Accepted Conference\n"
        (school / "conferences.csv").write_bytes(corrected)
        self._git(repo, "add", "schools/sample/conferences.csv")
        self._git(repo, "commit", "-m", "correct conference")
        correction_head = self._git(repo, "rev-parse", "HEAD")

        self._git(repo, "checkout", "-b", "main", base)
        self._git(repo, "merge", "--no-ff", "correction", "-m", "merge correction")
        merge_sha = self._git(repo, "rev-parse", "HEAD")
        parents = self._git(repo, "rev-list", "--parents", "-n", "1", merge_sha).split()
        self.assertEqual(len(parents), 3)
        main_sha = merge_sha
        if mutate_after is not None:
            (school / "conferences.csv").write_bytes(mutate_after)
            self._git(repo, "add", "schools/sample/conferences.csv")
            self._git(repo, "commit", "-m", "later unproven conference drift")
            main_sha = self._git(repo, "rev-parse", "HEAD")

        if publish_proof:
            self._git(repo, "checkout", "-b", "control")
            request_id = "sample-correction-release-production-proof-0001"
            request = {
                "schema_version": 1,
                "kind": "REMOTE_IMPLEMENTATION_REQUEST",
                "request_id": request_id,
                "school_key": "sample",
                "operation": "RELEASE_PRODUCTION_PROOF",
                "target_branch": target_branch,
                "target_sha": correction_head,
                "merge_sha": merge_sha,
                "pr_number": 1,
            }
            request_raw = canonical_bytes(request)
            checkpoint = {
                "schema_version": 1,
                "kind": "REMOTE_IMPLEMENTATION_EXACT_PRODUCTION_CHECKPOINT",
                "status": "PRODUCTION_PROOF_PASS",
                "request_id": request_id,
                "request_sha256": sha256(request_raw),
                "school_key": "sample",
                "merge_sha": merge_sha,
                "merge_parent_main": parents[1],
                "merge_parent_onboarding": parents[2],
                "pr_number": 1,
                "pr_head_sha": correction_head,
                "production_deployment_id": 123,
                "merged": True,
                "production_proof": True,
            }
            checkpoint_raw = canonical_bytes(checkpoint)
            verification = {
                "schema_version": 1,
                "kind": "REMOTE_IMPLEMENTATION_EXACT_PRODUCTION_VERIFICATION",
                "status": "COMPLETE",
                "exact_production_equivalence": "PASS",
                "request_id": request_id,
                "school_key": "sample",
                "merge_sha": merge_sha,
                "pr_number": 1,
                "pr_head_sha": correction_head,
                "production_deployment_id": 123,
                "checkpoint_sha256": sha256(checkpoint_raw),
                "merged": True,
                "production_proof": True,
            }
            checkpoint_dir = (
                repo / ".remote-implementation" / "checkpoints" / "sample" / request_id
            )
            verification_dir = (
                repo / ".remote-implementation" / "verifications" / "sample" / request_id
            )
            checkpoint_dir.mkdir(parents=True)
            verification_dir.mkdir(parents=True)
            (checkpoint_dir / "request.json").write_bytes(request_raw)
            (checkpoint_dir / "checkpoint-manifest.json").write_bytes(checkpoint_raw)
            (verification_dir / "production-verification.json").write_bytes(
                canonical_bytes(verification)
            )
            self._git(repo, "add", ".remote-implementation")
            self._git(repo, "commit", "-m", "preserve correction production proof")
            control = self._git(repo, "rev-parse", "HEAD")
            self._git(
                repo, "update-ref",
                "refs/remotes/origin/remote-control",
                control,
            )
        self._git(repo, "checkout", "--detach", main_sha)
        return base, main_sha, corrected

    def test_completed_post_freeze_conference_correction_is_inherited(self):
        fixture = Stage1FoundationTests()
        fixture.setUp()
        baseline, validated, payload = fixture.fixture()
        with tempfile.TemporaryDirectory() as temporary:
            repo = Path(temporary) / "fixture"
            repo.mkdir()
            base, main, corrected = self._build_repo(
                repo,
                baseline["package_bytes"],
            )
            rebased, adjusted, metadata, blockers = (
                prepare_current_main_identity_rebase(
                    repo / "repo",
                    "sample",
                    main,
                    baseline,
                    validated,
                    research_base_sha=base,
                )
            )
        self.assertEqual(blockers, [])
        self.assertEqual(
            metadata["status"],
            "APPLIED_RESOLVED_EXTERNAL_PACKAGE_CORRECTION",
        )
        self.assertEqual(metadata["accepted_package_members"], ["conferences.csv"])
        self.assertEqual(
            metadata["completed_package_corrections"][0]["member"],
            "conferences.csv",
        )
        self.assertEqual(rebased["package_bytes"]["conferences.csv"], corrected)
        candidate, _ = build_candidate(rebased, payload, adjusted)
        self.assertEqual(candidate["conferences.csv"], corrected)

    def test_unproven_post_freeze_conference_drift_remains_blocking(self):
        fixture = Stage1FoundationTests()
        fixture.setUp()
        baseline, validated, _ = fixture.fixture()
        with tempfile.TemporaryDirectory() as temporary:
            repo = Path(temporary) / "fixture"
            repo.mkdir()
            base, main, _ = self._build_repo(
                repo,
                baseline["package_bytes"],
                publish_proof=False,
            )
            _, _, _, blockers = prepare_current_main_identity_rebase(
                repo / "repo",
                "sample",
                main,
                baseline,
                validated,
                research_base_sha=base,
            )
        self.assertEqual(
            blockers[0]["reason"],
            "NO_COMPLETED_POST_FREEZE_PACKAGE_CORRECTION_AUTHORITY",
        )

    def test_wrong_correction_branch_proof_is_not_authority(self):
        fixture = Stage1FoundationTests()
        fixture.setUp()
        baseline, validated, _ = fixture.fixture()
        with tempfile.TemporaryDirectory() as temporary:
            repo = Path(temporary) / "fixture"
            repo.mkdir()
            base, main, _ = self._build_repo(
                repo,
                baseline["package_bytes"],
                target_branch="data/sample-onboarding",
            )
            _, _, _, blockers = prepare_current_main_identity_rebase(
                repo / "repo",
                "sample",
                main,
                baseline,
                validated,
                research_base_sha=base,
            )
        self.assertEqual(
            blockers[0]["reason"],
            "NO_COMPLETED_POST_FREEZE_PACKAGE_CORRECTION_AUTHORITY",
        )

    def test_later_unproven_change_after_completed_correction_is_blocking(self):
        fixture = Stage1FoundationTests()
        fixture.setUp()
        baseline, validated, _ = fixture.fixture()
        with tempfile.TemporaryDirectory() as temporary:
            repo = Path(temporary) / "fixture"
            repo.mkdir()
            base, main, _ = self._build_repo(
                repo,
                baseline["package_bytes"],
                mutate_after=b"school,conference\nsample,Unproven Later Value\n",
            )
            _, _, _, blockers = prepare_current_main_identity_rebase(
                repo / "repo",
                "sample",
                main,
                baseline,
                validated,
                research_base_sha=base,
            )
        self.assertEqual(
            blockers[0]["reason"],
            "NO_COMPLETED_POST_FREEZE_PACKAGE_CORRECTION_AUTHORITY",
        )


class CurrentMainIdentityRebaseTests(unittest.TestCase):
    def test_resolved_external_identity_correction_is_preserved_and_extended(self):
        from unittest.mock import patch

        source_fields = [
            "source_game_id", "source_program_key", "season_label",
            "source_opponent_label", "normalized_opponent_key",
            "normalized_opponent_name",
        ]
        old_source = {
            "source_game_id": "OLD-1",
            "source_program_key": "sample",
            "season_label": "1978-1979",
            "source_opponent_label": "SOUTHEASTERN",
            "normalized_opponent_key": "old-key",
            "normalized_opponent_name": "Old Identity",
        }
        current_source = dict(
            old_source,
            normalized_opponent_key="new-key",
            normalized_opponent_name="New Identity",
        )
        opponent_fields = [
            "source_program_key", "source_opponent_label",
            "canonical_opponent_key", "canonical_opponent_name", "current_d1",
            "games_with_source_label", "first_season", "last_season",
            "resolution_status", "resolution_method", "user_choice", "audit_note",
        ]
        old_opponent = {
            "source_program_key": "sample",
            "source_opponent_label": "SOUTHEASTERN",
            "canonical_opponent_key": "old-key",
            "canonical_opponent_name": "Old Identity",
            "current_d1": "Yes",
            "games_with_source_label": "4",
            "first_season": "1973-74",
            "last_season": "1978-79",
            "resolution_status": "RESOLVED_PROJECT_AUTHORITY",
            "resolution_method": "OLD_METHOD",
            "user_choice": "",
            "audit_note": "old authority",
        }
        current_opponent = dict(
            old_opponent,
            canonical_opponent_key="new-key",
            canonical_opponent_name="New Identity",
            current_d1="No",
            resolution_status="RESOLVED_RESEARCHED_IDENTITY",
            resolution_method="LIVE_CORRECTION",
            audit_note="accepted live correction",
        )
        supplemental_opponent = dict(
            current_opponent,
            games_with_source_label="6",
            first_season="1968-69",
            last_season="1972-73",
            resolution_method="EXPANSION_RESEARCH",
            audit_note="frozen expansion evidence",
        )

        package = {
            "source-games.csv": render_csv(source_fields, [old_source]),
            "opponents.csv": render_csv(opponent_fields, [old_opponent]),
            "venues.csv": b"venue_key\n",
            "conferences.csv": b"school,conference\nsample,Independent\n",
            "notes.md": b"notes\n",
            "source-notes.md": b"source notes\n",
        }
        current_package = dict(package)
        current_package["source-games.csv"] = render_csv(
            source_fields, [current_source]
        )
        current_package["opponents.csv"] = render_csv(
            opponent_fields, [current_opponent]
        )
        baseline = {
            "package_bytes": package,
            "source_fields": source_fields,
            "source_rows": [old_source],
            "source_ids": ["OLD-1"],
            "source_game_count": 1,
            "opponent_fields": opponent_fields,
            "opponent_rows": [old_opponent],
            "venue_fields": ["venue_key"],
            "venue_rows": [],
        }
        validated = {
            "opponent_support_rows": [{
                "support_id": "SUP-1",
                "support_action": "NEW_SUPPLEMENTAL",
                "source_opponent_label": "SOUTHEASTERN",
                "canonical_opponent_key": "new-key",
                "baseline_row_sha256": "",
                "changed_fields": "",
                "candidate_row_json": json.dumps(supplemental_opponent),
                "evidence_basis": "frozen evidence",
            }],
            "correction_question_rows": [{
                "inherited_source_game_id": "OLD-1",
                "expansion_impact": "NO_EXPANSION_IMPACT",
                "disposition": "RESOLVED_EXTERNALLY: accepted correction is already live",
            }],
        }

        def git_show(_repo, _sha, path):
            return current_package[path.rsplit("/", 1)[-1]]

        with patch(
            "expansion_implementation_stage1.git_bytes",
            side_effect=git_show,
        ):
            rebased, adjusted, metadata, blockers = (
                prepare_current_main_identity_rebase(
                    Path("/tmp/repo"),
                    "sample",
                    "a" * 40,
                    baseline,
                    validated,
                )
            )

        self.assertEqual(blockers, [])
        self.assertEqual(
            metadata["status"],
            "APPLIED_RESOLVED_EXTERNAL_IDENTITY_CORRECTION",
        )
        self.assertEqual(metadata["changed_source_game_ids"], ["OLD-1"])
        self.assertEqual(rebased["source_rows"], [current_source])
        rewritten = adjusted["opponent_support_rows"][0]
        self.assertEqual(rewritten["support_action"], "EXTEND_INHERITED")
        merged = json.loads(rewritten["candidate_row_json"])
        self.assertEqual(merged["games_with_source_label"], "10")
        self.assertEqual(merged["first_season"], "1968-69")
        self.assertEqual(merged["last_season"], "1978-79")
        self.assertEqual(merged["resolution_method"], "LIVE_CORRECTION")
        self.assertIn("accepted live correction", merged["audit_note"])
        self.assertIn("frozen expansion evidence", merged["audit_note"])



class CurrentMainCanonicalDriftTests(unittest.TestCase):
    def canonical(self, game_id="CB-1", **updates):
        row = {
            "canonical_game_id": game_id,
            "season_label": "2009-2010",
            "game_date": "2010-02-09",
            "date_precision": "EXACT",
            "team_a_key": "george-mason",
            "team_b_key": "sample",
            "team_a_score": "82",
            "team_b_score": "77",
            "result_winner_team_key": "george-mason",
            "overtime_periods": "",
            "site_type": "TEAM_A_HOME",
            "designated_home_team_key": "george-mason",
            "venue_key": "",
            "venue_id": "",
            "site_city": "",
            "site_state": "",
            "game_type": "REGULAR_SEASON",
            "postseason_round": "",
            "administrative_status": "",
            "administrative_note": "",
            "canonical_status": "PROVISIONAL",
            "notes": "",
        }
        row.update(updates)
        return row

    def test_accepted_venue_locality_provenance_enrichment_is_nonhistorical(self):
        before = self.canonical()
        after = self.canonical(
            venue_key="eaglebank-arena",
            venue_id="VEN-000576",
            site_city="Fairfax",
            site_state="VA",
            notes="[RESOLVED_TARGET_HOME_CHRONOLOGY_BACKFILL]",
        )
        accepted, unresolved = classify_current_main_canonical_drift(
            {"CB-1": before}, {"CB-1": after}, ["CB-1"]
        )
        self.assertEqual(unresolved, [])
        self.assertEqual(accepted, [{
            "canonical_game_id": "CB-1",
            "changed_fields": [
                "notes", "site_city", "site_state", "venue_id", "venue_key",
            ],
        }])

    def test_historical_semantic_drift_remains_blocking(self):
        before = self.canonical()
        for field, value in (
            ("team_a_key", "different-opponent"),
            ("team_a_score", "83"),
            ("site_type", "NEUTRAL"),
            ("game_type", "POSTSEASON"),
        ):
            after = self.canonical(**{field: value})
            accepted, unresolved = classify_current_main_canonical_drift(
                {"CB-1": before}, {"CB-1": after}, ["CB-1"]
            )
            self.assertEqual(accepted, [], field)
            self.assertEqual(unresolved, ["CB-1"], field)

    def test_missing_or_schema_changed_row_remains_blocking(self):
        before = self.canonical()
        accepted, unresolved = classify_current_main_canonical_drift(
            {"CB-1": before}, {}, ["CB-1"]
        )
        self.assertEqual(accepted, [])
        self.assertEqual(unresolved, ["CB-1"])
        after = dict(before)
        after["new_field"] = "x"
        accepted, unresolved = classify_current_main_canonical_drift(
            {"CB-1": before}, {"CB-1": after}, ["CB-1"]
        )
        self.assertEqual(accepted, [])
        self.assertEqual(unresolved, ["CB-1"])


class Stage1AuthenticatedWorkflowTests(unittest.TestCase):
    """Synthetic Git and verifier surfaces test Stage 1 stop boundaries."""

    def _invoke(self, *, drift=False, verify_error=None, accounting_error=None,
                schema_version=1):
        import zipfile
        from unittest.mock import patch
        fixture = Stage1FoundationTests()
        fixture.setUp()
        baseline, validated, payload = fixture.fixture()
        baseline.update({
            "program": {"program_key": "sample"},
            "scope_row": {"school": "Sample"},
            "accomplishment_row": None,
            "published_canonical_ids": [],
            "package_member_sha256": {k: sha256(v) for k, v in baseline["package_bytes"].items()},
        })
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            repo = root / "checkout"
            repo.mkdir()
            artifact = root / "accepted.zip"
            with zipfile.ZipFile(artifact, "w") as archive:
                archive.writestr("expansion-freeze.json", json.dumps({
                    "researched_inception_season": "1966-1967",
                    "schema_version": schema_version,
                }))
                for name, raw in payload.items():
                    archive.writestr(name, raw)
            main = "a" * 40
            base = "b" * 40
            expected = sha256(artifact.read_bytes())
            output = root / "rehearsal"

            def git_show(_repo, commit, path):
                name = path.rsplit("/", 1)[-1]
                if name in baseline["package_bytes"]:
                    content = baseline["package_bytes"][name]
                    if drift and commit == main and name == "source-games.csv":
                        return content + b"current-main-drift"
                    return content
                raise AssertionError(path)

            def read_rows(_repo, _sha, path):
                if path.endswith("programs.csv"):
                    return [baseline["program"]]
                if path.endswith("program-top-level-scope.csv"):
                    return [baseline["scope_row"]]
                return []

            def verification(_repo, _artifact):
                if verify_error:
                    raise ValueError(verify_error)
                return {"status": "VERIFIED_EXPANSION_RESEARCH_FROZEN",
                        "school_key": "sample", "research_base_sha": base,
                        "zip_sha256": expected,
                        "principal_chronology_applicability": {"accounting_required": True}}

            def validated_delta(*_args, **kwargs):
                self.assertTrue(kwargs["require_chronology_accounting"])
                if accounting_error:
                    raise ValueError(accounting_error)
                return validated

            with patch("expansion_implementation_stage1.git_revision", return_value=main), \
                 patch("expansion_implementation_stage1.git_bytes", side_effect=git_show), \
                 patch("expansion_implementation_stage1.read_csv_at_git", side_effect=read_rows), \
                 patch("game_assertion_store.assertion_relative_paths_at_git", return_value=["data/evidence/game-assertions.csv"]), \
                 patch("expansion_implementation_stage1.verify_expansion", side_effect=verification), \
                 patch("expansion_implementation_stage1.authenticate_baseline", return_value=baseline), \
                 patch("expansion_implementation_stage1.validate_delta_payload", side_effect=validated_delta):
                if verify_error or accounting_error:
                    with self.assertRaisesRegex(ValueError, verify_error or accounting_error):
                        stage1(repo, "sample", artifact, expected, base, main, output)
                    self.assertFalse(output.exists(), "Rejected inputs cannot materialize candidate")
                    return None
                result = stage1(repo, "sample", artifact, expected, base, main, output)
                self.assertEqual(result["status"], "BLOCKED")
                self.assertEqual(result["write_authority"], "NONE_REHEARSAL_ONLY")
                self.assertFalse((repo / "schools").exists())
                self.assertTrue((output / "expansion-stage1-reconciliation.json").exists())
                return result

    def test_explicit_correction_can_coexist_with_current_main_venue_enrichment(self):
        import zipfile
        from unittest.mock import patch
        fixture = Stage1FoundationTests()
        fixture.setUp()
        baseline, validated, payload = fixture.fixture()
        baseline.update({
            "program": {"program_key": "sample"},
            "scope_row": {"school": "Sample"},
            "accomplishment_row": None,
            "package_member_sha256": {
                k: sha256(v) for k, v in baseline["package_bytes"].items()
            },
            "published_canonical_ids": ["CB-CORR", "CB-ENRICH"],
        })
        fields = [
            "canonical_game_id", "season_label", "game_date", "date_precision",
            "team_a_key", "team_b_key", "team_a_score", "team_b_score",
            "result_winner_team_key", "overtime_periods", "site_type",
            "designated_home_team_key", "venue_key", "venue_id", "site_city",
            "site_state", "game_type", "postseason_round",
            "administrative_status", "administrative_note",
            "canonical_status", "notes",
        ]
        def canonical(game_id, team_a):
            return dict.fromkeys(fields, "") | {
                "canonical_game_id": game_id,
                "season_label": "1978-1979",
                "game_date": "1978-12-09",
                "date_precision": "EXACT",
                "team_a_key": team_a,
                "team_b_key": "sample",
                "team_a_score": "69",
                "team_b_score": "120",
                "result_winner_team_key": "sample",
                "site_type": "TEAM_B_HOME",
                "designated_home_team_key": "sample",
                "game_type": "REGULAR_SEASON",
                "canonical_status": "PROVISIONAL",
            }
        base_corr = canonical("CB-CORR", "old-key")
        main_corr = canonical("CB-CORR", "new-key")
        main_corr["notes"] = "accepted correction"
        base_enrich = canonical("CB-ENRICH", "george-mason")
        main_enrich = dict(
            base_enrich,
            venue_key="eaglebank-arena",
            venue_id="VEN-000576",
            site_city="Fairfax",
            site_state="VA",
            notes="accepted reciprocal venue enrichment",
        )
        base_rows = [base_corr, base_enrich]
        main_rows = [main_corr, main_enrich]
        validated = dict(validated)
        validated["source_rows"] = []
        validated["opponent_support_rows"] = []
        validated["venue_support_rows"] = []
        validated["season_accounting_rows"] = []
        validated["non_d1_scan_rows"] = []
        validated["residual_rows"] = []
        metadata = {
            "status": "APPLIED_RESOLVED_EXTERNAL_IDENTITY_CORRECTION",
            "changed_members": ["source-games.csv", "opponents.csv"],
            "changed_source_game_ids": ["OLD-1"],
            "accepted_canonical_game_ids": [],
            "support_action_rebases": [],
            "resolved_external_source_game_ids": ["OLD-1"],
            "current_package_member_sha256": baseline["package_member_sha256"],
        }

        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            repo = root / "checkout"; repo.mkdir()
            artifact = root / "accepted.zip"
            with zipfile.ZipFile(artifact, "w") as archive:
                archive.writestr("expansion-freeze.json", json.dumps({
                    "researched_inception_season": "1966-1967",
                    "schema_version": 1,
                }))
                for name, raw in payload.items():
                    archive.writestr(name, raw)
            output = root / "rehearsal"
            main = "a" * 40
            base = "b" * 40

            def read_rows(_repo, sha, path):
                if path.endswith("programs.csv"):
                    return [baseline["program"]]
                if path.endswith("program-top-level-scope.csv"):
                    return [baseline["scope_row"]]
                if path.endswith("program-accomplishments.csv"):
                    return []
                if path.endswith("data/canonical/games.csv"):
                    return base_rows if sha == base else main_rows
                if path.endswith("data/evidence/game-assertions.csv"):
                    return [{
                        "source_program_key": "sample",
                        "source_game_id": "OLD-1",
                        "canonical_game_id": "CB-CORR",
                    }]
                if path.endswith("data/reference/venues.csv"):
                    return []
                raise AssertionError((sha, path))

            with patch("expansion_implementation_stage1.git_revision", return_value=main), \
                 patch("expansion_implementation_stage1.verify_expansion",
                       return_value={"status":"VERIFIED_EXPANSION_RESEARCH_FROZEN",
                                     "school_key":"sample",
                                     "research_base_sha":base,
                                     "zip_sha256":sha256(artifact.read_bytes()),
                                     "principal_chronology_applicability": {"accounting_required": True}}), \
                 patch("expansion_implementation_stage1.authenticate_baseline",
                       return_value=baseline), \
                 patch("expansion_implementation_stage1.validate_delta_payload",
                       return_value=validated), \
                 patch("expansion_implementation_stage1.prepare_current_main_identity_rebase",
                       return_value=(baseline, validated, metadata, [])), \
                 patch("expansion_implementation_stage1.read_csv_at_git",
                       side_effect=read_rows), \
                 patch("game_assertion_store.assertion_relative_paths_at_git",
                       return_value=["data/evidence/game-assertions.csv"]):
                result = stage1(
                    repo, "sample", artifact, sha256(artifact.read_bytes()),
                    base, main, output,
                )

        self.assertEqual(
            [b["class"] for b in result["blockers"]],
            ["DOWNSTREAM_EXPANSION_INTEGRATION_FREEZE_AND_GUARDED_PHASE0_MISSING"],
        )
        reconciled = result["current_main_reconciliation"]
        self.assertEqual(reconciled["accepted_canonical_game_ids"], ["CB-CORR"])
        self.assertEqual(reconciled["accepted_canonical_enrichment"], [{
            "canonical_game_id": "CB-ENRICH",
            "changed_fields": [
                "notes", "site_city", "site_state", "venue_id", "venue_key",
            ],
        }])

    def test_authenticated_v2_reaches_only_downstream_integration_boundary(self):
        result=self._invoke(schema_version=2)
        self.assertEqual(
            [b["class"] for b in result["blockers"]],
            ["DOWNSTREAM_EXPANSION_INTEGRATION_FREEZE_AND_GUARDED_PHASE0_MISSING"],
        )
        self.assertEqual(result["research_freeze_schema_version"],2)

    def test_changed_inherited_package_is_explicit_blocker(self):
        result = self._invoke(drift=True)
        self.assertIn("CURRENT_MAIN_INHERITED_PACKAGE_DRIFT",
                      [b["class"] for b in result["blockers"]])

    def test_modified_member_fails_permanent_freeze_verification(self):
        self._invoke(verify_error="frozen payload member SHA-256 map mismatch")

    def test_missing_season_accounting_fails_before_projection(self):
        self._invoke(accounting_error="season accounting mismatch")

    def test_unblocked_source_projection_still_cannot_publish(self):
        result = self._invoke()
        self.assertEqual([b["class"] for b in result["blockers"]], [
            "DOWNSTREAM_EXPANSION_INTEGRATION_FREEZE_AND_GUARDED_PHASE0_MISSING"])


class GlobalVenueReconciliationTests(unittest.TestCase):
    def row(self, key="town-hall", name="Town Hall", city="Midtown", state="VA", vid=""):
        return {"support_id": "venue-1", "support_action": "NEW_SUPPLEMENTAL",
                "venue_key": key,
                "candidate_row_json": json.dumps({
                    "venue_key": key, "venue_id": vid,
                    "canonical_name": name, "city": city, "state": state})}

    def global_row(self, key="town-hall", name="Town Hall", city="Midtown", state="VA", vid="VEN-000001"):
        return {"venue_key": key, "venue_id": vid, "display_name": name,
                "city": city, "state": state}

    def run_census(self, supp, global_rows):
        from expansion_implementation_stage1 import reconcile_global_venues
        return reconcile_global_venues(supp, global_rows)

    def test_registered_physical_identity_reused_with_blank_candidate_id(self):
        result = self.run_census([self.row()], [self.global_row()])
        self.assertEqual(result["counts"]["REUSE_REGISTERED_GLOBAL_VENUE"], 1)
        self.assertEqual(result["rows"][0]["existing_global_venue_id"], "VEN-000001")
        self.assertEqual(result["blockers"], [])

    def test_new_school_venue_requires_future_global_registration(self):
        result = self.run_census([self.row()], [])
        self.assertEqual(result["counts"]["NEW_GLOBAL_VENUE_REGISTRATION_REQUIRED"], 1)
        self.assertEqual(result["rows"][0]["existing_global_venue_id"], "")
        self.assertFalse(result["blockers"])

    def test_conflicting_geography_is_not_silent_reuse(self):
        result = self.run_census([self.row(city="Elsewhere")], [self.global_row()])
        self.assertEqual(result["counts"]["GLOBAL_VENUE_IDENTITY_REVIEW_BLOCKER"], 1)
        self.assertIn("REGISTERED_VENUE_GEOGRAPHY_REVIEW", [b["class"] for b in result["blockers"]])

    def test_conflicting_global_id_is_not_reassigned(self):
        result = self.run_census([self.row(vid="VEN-999999")], [self.global_row()])
        self.assertIn("REGISTERED_VENUE_ID_CONFLICT", [b["class"] for b in result["blockers"]])

    def test_conflicting_canonical_name_requires_review(self):
        result = self.run_census([self.row(name="Another Building")], [self.global_row()])
        self.assertIn("REGISTERED_VENUE_NAME_REVIEW", [b["class"] for b in result["blockers"]])

    def test_duplicate_registered_global_venue_keys_are_rejected(self):
        result = self.run_census([self.row()], [self.global_row(), self.global_row(vid="VEN-000002")])
        self.assertIn("DUPLICATE_GLOBAL_VENUE_KEY", [b["class"] for b in result["blockers"]])

    def test_new_candidate_cannot_reuse_id_of_different_venue(self):
        result = self.run_census([self.row(vid="VEN-000001")],
                                 [self.global_row(key="other-key")])
        self.assertIn("GLOBAL_VENUE_ID_USED_BY_DIFFERENT_KEY",
                      [b["class"] for b in result["blockers"]])

if __name__=="__main__":
    unittest.main()
