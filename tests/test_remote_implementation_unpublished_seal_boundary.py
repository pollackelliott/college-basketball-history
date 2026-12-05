"""Regression for preserving original G while proving corrected P->S tree."""
import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from remote_implementation_unpublished_seal_boundary import (
    prepare_local_envelope, verify_apply_boundary, verify_supersession_envelope,
    verify_supplemental_decisions,
)
from remote_implementation_io import Stop, sha256_bytes


class UnpublishedSealBoundaryTests(unittest.TestCase):
    def git(self, *args):
        return subprocess.check_output(["git", "-C", str(self.repo), *args], text=True).strip()

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.repo = Path(temp.name)
        self.git("init", "-b", "data/example-onboarding")
        self.git("config", "user.name", "test")
        self.git("config", "user.email", "test@example.invalid")
        (self.repo / "game.txt").write_text("unapplied")
        self.git("add", "game.txt")
        self.git("commit", "-m", "preapply")
        self.p = self.git("rev-parse", "HEAD")

    def make_apply(self, seal, value, branch):
        self.git("switch", "-c", branch, self.p)
        approved = {"school_key": "example", "approved_plan_hash": seal,
                    "approval": {"approved_by": "project-owner"}, "decisions": []}
        raw = (json.dumps(approved) + "\n").encode()
        path = f"data/reconciliation/onboarding-decisions/example-{seal[:12]}.json"
        archive = self.repo / path
        archive.parent.mkdir(parents=True, exist_ok=True)
        archive.write_bytes(raw)
        (self.repo / "game.txt").write_text(value)
        self.git("add", path, "game.txt")
        self.git("commit", "-m", branch)
        head = self.git("rev-parse", "HEAD")
        paths = sorted([path, "game.txt"])
        proof = {"prepared_commit_sha": head, "prepared_parent_sha": self.p,
                 "prepared_tree_sha": self.git("rev-parse", "HEAD^{tree}"),
                 "changed_paths": paths, "deleted_paths": [],
                 "changed_file_sha256": {p: sha256_bytes((self.repo / p).read_bytes()) for p in paths},
                 "release_manifest": {"school_key": "example", "approved_plan_hash": seal,
                                      "base_commit": self.p, "changed_paths": paths}}
        return head, raw, proof

    def test_exact_two_parent_successor_preserves_live_ref_and_rejects_wrong_tree(self):
        g, old_bytes, old_proof = self.make_apply("a"*64, "POSTSEASON", "old-apply")
        s, new_bytes, new_proof = self.make_apply("b"*64, "NIT", "corrected-apply")
        original = verify_apply_boundary(self.repo, school_key="example",
            predecessor_sha=self.p, applied_sha=g, proof=old_proof, approved_bytes=old_bytes)
        corrected = verify_apply_boundary(self.repo, school_key="example",
            predecessor_sha=self.p, applied_sha=s, proof=new_proof, approved_bytes=new_bytes)
        self.git("switch", "old-apply")
        refs = self.git("show-ref")
        result = prepare_local_envelope(self.repo, predecessor_sha=self.p,
                                        original=original, corrected=corrected)
        self.assertEqual(result["successor_parents"], [g, s])
        self.assertEqual(result["successor_tree_sha"], new_proof["prepared_tree_sha"])
        self.assertEqual(self.git("show-ref"), refs)
        self.assertEqual(self.git("rev-parse", "HEAD"), g)
        self.assertEqual(self.git("status", "--porcelain"), "")
        for wrong in (
            self.git("commit-tree", old_proof["prepared_tree_sha"], "-p", g, "-p", s, "-m", "bad tree"),
            self.git("commit-tree", new_proof["prepared_tree_sha"], "-p", s, "-p", g, "-m", "bad order"),
            self.git("commit-tree", new_proof["prepared_tree_sha"], "-p", g, "-m", "lost corrected parent"),
        ):
            with self.assertRaises(Stop):
                verify_supersession_envelope(self.repo, predecessor_sha=self.p,
                    original=original, corrected=corrected, successor_sha=wrong)
        with self.assertRaises(Stop):
            verify_apply_boundary(self.repo, school_key="example", predecessor_sha=self.p,
                applied_sha=g, proof=old_proof, approved_bytes=new_bytes)

    def test_only_explicit_literal_nit_delta_preserves_all_old_rows(self):
        old_row = {"decision_id": "OLD", "decision": "USE_SOURCE"}
        old = {"school_key": "example", "approved_plan_hash": "a"*64,
               "approval": {"approved_by": "project-owner"}, "decisions": [old_row]}
        spec = {"decision_id": "POSTSEASON-CLASSIFICATION-S1", "source_game_id": "S1",
                "sealed_canonical_game_id": "CBBG-123", "date": "2026-03-18", "opponent": "other",
                "prior": "POSTSEASON", "proposed": "NIT",
                "action": "APPLY_POSTSEASON_CLASSIFICATION_PATCH",
                "source_patch": {"curated_game_type": "NIT"}, "raw_text": "M18 Other NIT W 75-60"}
        row = {"decision_id": spec["decision_id"], "category": "postseason_classification",
               "source_game_id": "S1", "source_value": "POSTSEASON", "proposed_game_type": "NIT",
               "literal_nit_challenge": True, "historical_game_type_challenge": True,
               "planned_identity_status": "NEW_GAME", "decision": spec["action"],
               "allowed_actions": [spec["action"]], "source_patch": spec["source_patch"],
               "canonical_patch": {}, "venue_relationship_patch": {},
               "frozen_source_row": {"source_game_id": "S1", "source_program_key": "example",
                   "game_date": spec["date"], "normalized_opponent_key": spec["opponent"],
                   "raw_text": spec["raw_text"], "curated_game_type": "POSTSEASON",
                   "curated_postseason_round": "", "event_or_tournament": "National Invitation Tournament"}}
        new = {**old, "approved_plan_hash": "b"*64, "decisions": [copy.deepcopy(old_row), row]}
        self.assertEqual(verify_supplemental_decisions("example", old, new, [spec])[
            "preserved_decision_count"], 1)
        for key, value in (("canonical_patch", {"game_type": "NIT"}),
                           ("source_patch", {"curated_game_type": "NIT", "city": "Other"}),
                           ("literal_nit_challenge", False),
                           ("planned_identity_status", "CONFIDENT_MATCH")):
            bad = copy.deepcopy(new)
            bad["decisions"][1][key] = value
            with self.assertRaises(Stop):
                verify_supplemental_decisions("example", old, bad, [spec])
        bad = copy.deepcopy(new)
        bad["decisions"][0]["decision"] = "LEAVE_UNRESOLVED"
        with self.assertRaises(Stop):
            verify_supplemental_decisions("example", old, bad, [spec])


if __name__ == "__main__":
    unittest.main()
