import copy
import json
import unittest
import tempfile
from pathlib import Path

from tools.expansion_identity_dispositions import (
    APPROVED, BLOCKED, DEFER, DEFERRED, KIND, REUSE, IdentityDispositionStop,
    canonical_bytes, digest, project_dispositions, append_receipt,
    load_frozen_identity_bindings, validate_disposition_reference, validate_receipt_population,
)


class ExpansionIdentityDispositionTests(unittest.TestCase):
    def fixture(self):
        school, freeze, main = "school", "a" * 64, "b" * 40
        def source(sid, opp):
            return dict(source_game_id=sid, source_program_key=school,
                        normalized_opponent_key=opp, season_label="1930-1931",
                        game_date="", team_score="30", opponent_score="20",
                        played_result="W", curated_site_type="SOURCE_PROGRAM_HOME",
                        raw_text="W 30-20", source_page="p.1")
        def census(sid):
            return dict(source_game_id=sid, classification=BLOCKED,
                        canonical_game_id="", candidate_canonical_game_id="",
                        match_method="UNIQUE_PAIR_SEASON_ONLY",
                        field_disagreements=[], same_pair_season_candidate_count=1)
        rows = [source("a", "opp-a"), source("b", "opp-b")]
        game_rows = [census("a"), census("b")]
        games = [dict(canonical_game_id=cid, team_a_key=school, team_b_key=opp,
                      season_label="1930-1931", game_date="", team_a_score="31")
                 for cid, opp in [("c1", "opp-a"), ("c2", "opp-b")]]
        dispositions = []
        for row, item, cid, action in zip(rows, game_rows, ["c1", "c2"], [APPROVED, DEFER]):
            sid = row["source_game_id"]
            dispositions.append(dict(
                source_game_id=sid, season=row["season_label"],
                opponent=row["normalized_opponent_key"],
                historical_field_changes=[], disposition=action,
                approved_canonical_game_id=cid if action == APPROVED else None,
                frozen=dict(date="", team_score="30", opponent_score="20",
                            result="W", site="SOURCE_PROGRAM_HOME",
                            raw_text="W 30-20", source_page="p.1"),
                reciprocal_candidates=[dict(canonical_game_id=cid,
                                             reciprocal_source_game_id="r"+sid)],
                anchored_peers=[], verified_stage1_row=copy.deepcopy(item)))
        packet = dict(kind=KIND, status="OWNER_APPROVED_NOT_EXECUTABLE_UNTIL_PERMANENT_VALIDATION",
                      school_key=school, freeze_sha256=freeze, observed_protected_main_sha=main,
                      owner_gate_1_approval=False, owner_gate_2_approval=False,
                      authorization="OWNER APPROVED: exact fixture dispositions.",
                      source_population=dict(frozen=2, inherited=7),
                      counts=dict(approved_identity_only=1, deferred_claims=1,
                                  original_supplemental_claims=2, inherited_source_games=7,
                                  admitted_supplemental_claims=1, admitted_combined_source_games=8),
                      rows=dispositions)
        reference = dict(authority_kind=KIND, school_key=school, freeze_sha256=freeze,
                         approval_main_sha=main, approved_identity_source_ids=["a"],
                         deferred_source_ids=["b"])
        kwargs = dict(school=school, freeze_sha=freeze, approval_main_sha=main,
                      inherited_count=7, frozen_rows=rows, effective_rows=copy.deepcopy(rows),
                      identity=dict(game_rows=game_rows, counts={BLOCKED: 2},
                                    duplicate_canonical_reuse={}, possible_duplicate_supplemental_rows=[]),
                      approval_canonical=games, current_canonical=copy.deepcopy(games),
                      current_assertions=[dict(assertion_id="asrt", source_program_key="opp-a",
                                               source_game_id="ra", canonical_game_id="c1",
                                               normalized_opponent_key=school, season_label="1930-1931")],
                      compare_fields=lambda source, canonical: ["score-conflict"])
        return packet, reference, kwargs

    def invoke(self, packet, reference, kwargs):
        raw = canonical_bytes(packet)
        return project_dispositions(raw, dict(reference, sha256=digest(raw)), **kwargs)

    def test_exact_partition_preserves_evidence_and_conflicts(self):
        p, r, k = self.fixture()
        before = copy.deepcopy(k["identity"])
        admitted, census, receipt = self.invoke(p, r, k)
        self.assertEqual(admitted, [k["frozen_rows"][0]])
        self.assertEqual(census["counts"][REUSE], 1)
        self.assertEqual(census["counts"][DEFERRED], 1)
        self.assertEqual(census["counts"][BLOCKED], 0)
        self.assertEqual(census["game_rows"][0]["field_disagreements"], ["score-conflict"])
        self.assertEqual(receipt["deferred_claims"][0]["immutable_frozen_source_row"],
                         k["frozen_rows"][1])
        self.assertFalse(receipt["deferred_claims"][0]["publication_count"])
        self.assertEqual(k["identity"], before)
        self.assertFalse(receipt["owner_gate_1_approval"])
        self.assertFalse(receipt["owner_gate_2_approval"])

    def test_unapproved_deferral_rejected(self):
        p, r, k = self.fixture()
        r["deferred_source_ids"] = []
        with self.assertRaisesRegex(IdentityDispositionStop, "EXACT_AUTHORIZED_PARTITION"):
            self.invoke(p, r, k)

    def test_canonical_drift_rejected(self):
        p, r, k = self.fixture()
        k["current_canonical"][0]["team_a_score"] = "32"
        with self.assertRaisesRegex(IdentityDispositionStop, "CANONICAL_PAIR_SEASON_DRIFT"):
            self.invoke(p, r, k)

    def test_duplicate_source_rejected(self):
        p, r, k = self.fixture()
        p["rows"].append(copy.deepcopy(p["rows"][0]))
        with self.assertRaisesRegex(IdentityDispositionStop, "NONUNIQUE"):
            self.invoke(p, r, k)

    def test_duplicate_canonical_assignment_rejected(self):
        p, r, k = self.fixture()
        row = dict(k["frozen_rows"][0], source_game_id="other")
        k["frozen_rows"].append(row)
        k["effective_rows"].append(copy.deepcopy(row))
        k["identity"]["game_rows"].append(dict(source_game_id="other",
                                               classification=REUSE, canonical_game_id="c1"))
        p["source_population"]["frozen"] = 3
        p["counts"].update(original_supplemental_claims=3,
                           admitted_supplemental_claims=2, admitted_combined_source_games=9)
        with self.assertRaisesRegex(IdentityDispositionStop, "DUPLICATE_CANONICAL_ASSIGNMENT"):
            self.invoke(p, r, k)

    def test_wrong_assertion_rejected(self):
        p, r, k = self.fixture()
        k["current_assertions"][0]["canonical_game_id"] = "c2"
        with self.assertRaisesRegex(IdentityDispositionStop, "RECIPROCAL_ASSERTION_DRIFT"):
            self.invoke(p, r, k)

    def test_frozen_evidence_drift_rejected(self):
        p, r, k = self.fixture()
        k["effective_rows"][1]["raw_text"] = "changed"
        with self.assertRaisesRegex(IdentityDispositionStop, "DISPOSITION_SOURCE_DRIFT"):
            self.invoke(p, r, k)

    def test_durable_evidence_and_binding_survive_planning(self):
        p, r, k = self.fixture()
        admitted, _, receipt = self.invoke(p, r, k)
        inherited = [{"source_game_id": "inherited-"+str(n)} for n in range(7)]
        sources = inherited + admitted
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            package = repo / "schools" / "school"
            package.mkdir(parents=True)
            path = package / "source-notes.md"
            path.write_bytes(append_receipt(b"original notes\\n", receipt))
            manifest = repo / ".onboarding" / "school" / "integration-freeze.json"
            manifest.parent.mkdir(parents=True)
            manifest.write_text(json.dumps(dict(kind="ALL_HISTORY_EXPANSION_INTEGRATION_FREEZE",
                status="INTEGRATION_FROZEN", school_key="school",
                research_freeze_zip_sha256=k["freeze_sha"],
                owner_preintegration_correction=receipt,
                owner_preintegration_correction_sha256=receipt["artifact_sha256"],
                package_member_sha256={"source-notes.md": digest(path.read_bytes())})))
            validate_receipt_population(receipt, "school", sources, path.read_bytes(), exact=True)
            args = (repo, "school", sources, k["current_canonical"], k["current_assertions"])
            self.assertEqual(load_frozen_identity_bindings(*args), {"a": "c1"})
            with self.assertRaisesRegex(IdentityDispositionStop, "RECEIPT_PARTITION_DRIFT"):
                load_frozen_identity_bindings(repo, "school", sources + [k["frozen_rows"][1]],
                                              k["current_canonical"], k["current_assertions"])
            manifest.unlink()
            with self.assertRaisesRegex(IdentityDispositionStop, "UNAUTHENTICATED_NEW_BINDING"):
                load_frozen_identity_bindings(*args)
            k["current_assertions"].append(dict(source_program_key="school", source_game_id="a",
                                                canonical_game_id="c1"))
            self.assertEqual(load_frozen_identity_bindings(*args), {"a": "c1"})

    def test_two_indistinguishable_games_use_exact_distinct_assertion_ids(self):
        p, r, k = self.fixture()
        # Both games have the same pair/season and no distinguishing score/date;
        # ordinal-specific reciprocal assertions, not ordering, bind identity.
        row = k["frozen_rows"][1]
        row["normalized_opponent_key"] = "opp-a"
        k["effective_rows"][1] = copy.deepcopy(row)
        for rows in (k["approval_canonical"], k["current_canonical"]):
            rows[1]["team_b_key"] = "opp-a"
        for j, d in enumerate(p["rows"]):
            d.update(opponent="opp-a", disposition=APPROVED,
                     category="AUTHENTICATED_EXISTING_ASSERTION_BINDING",
                     approved_canonical_game_id="c"+str(j+1))
            d["reciprocal_candidates"][0]["assertion_id"] = "asrt"+str(j+1)
            k["identity"]["game_rows"][j]["same_pair_season_candidate_count"] = 2
            d["verified_stage1_row"] = copy.deepcopy(k["identity"]["game_rows"][j])
        k["current_assertions"][0]["assertion_id"] = "asrt1"
        k["current_assertions"].append(dict(assertion_id="asrt2", source_program_key="opp-a",
                                             source_game_id="rb", canonical_game_id="c2",
                                             normalized_opponent_key="school", season_label="1930-1931"))
        r.update(approved_identity_source_ids=["a","b"], deferred_source_ids=[])
        p["counts"].update(approved_identity_only=2, deferred_claims=0,
                           admitted_supplemental_claims=2, admitted_combined_source_games=9)
        _, result, receipt = self.invoke(p, r, k)
        self.assertEqual(result["counts"][REUSE], 2)
        self.assertEqual([x["canonical_game_id"] for x in receipt["identity_assignments"]], ["c1","c2"])
        k["current_assertions"][1]["canonical_game_id"] = "c1"
        with self.assertRaisesRegex(IdentityDispositionStop, "RECIPROCAL_ASSERTION_DRIFT"):
            self.invoke(p, r, k)

    def test_reference_requires_exact_checkpoint_and_partition(self):
        p, r, k = self.fixture()
        raw = canonical_bytes(p)
        from hashlib import sha1
        blob = sha1(("blob " + str(len(raw)) + "\0").encode("ascii") + raw).hexdigest()
        r.update(sha256=digest(raw), owner_checkpoint_sha256=digest(raw),
                 approval_checkpoint_commit="c"*40, approval_checkpoint_git_blob=blob,
                 path=".remote-implementation/approved/disposition.json",
                 approved_source_game_ids=["a", "b"])
        validate_disposition_reference(r, school="school", freeze_sha=k["freeze_sha"])
        project_dispositions(raw, r, **k)
        with self.assertRaisesRegex(IdentityDispositionStop, "APPROVAL_GIT_BLOB_MISMATCH"):
            project_dispositions(raw, dict(r, approval_checkpoint_git_blob="d"*40), **k)
        with self.assertRaisesRegex(IdentityDispositionStop, "REFERENCE_POPULATION_MISMATCH"):
            validate_disposition_reference(dict(r, approved_source_game_ids=["a"]),
                                           school="school", freeze_sha=k["freeze_sha"])

    def test_artifact_cannot_self_authorize(self):
        p, r, k = self.fixture()
        with self.assertRaisesRegex(IdentityDispositionStop, "AUTHORITY_REFERENCE_MISMATCH"):
            project_dispositions(canonical_bytes(p), dict(r, sha256="0"*64), **k)


if __name__ == "__main__":
    unittest.main()
