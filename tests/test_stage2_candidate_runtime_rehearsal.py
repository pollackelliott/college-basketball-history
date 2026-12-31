import copy
import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from remote_implementation_io import Stop  # noqa: E402
from stage2_candidate_runtime_rehearsal import (  # noqa: E402
    authenticate_stage1_candidate_route,
    candidate_pr_idle_route,
    candidate_changed_paths,
    candidate_census_decision_universe,
    retain_candidate_census_artifacts,
    _rebound_decision_universe,
    validate_literal_overtime_shard_rebound,
    classify_candidate_result,
    validate_candidate_scope,
)


class CandidateRuntimeLiveMainScopeTests(unittest.TestCase):
    """Old frozen main ancestry must not count intervening main changes as PR edits."""

    @staticmethod
    def git(repo, *args):
        return subprocess.run(
            ["git", *args], cwd=repo, text=True, check=True,
            stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        ).stdout.strip()

    def prepare(self, root):
        repo, remote = root / "candidate", root / "remote.git"
        self.git(root, "init", "-q", "--bare", str(remote))
        self.git(root, "init", "-q", "-b", "main", str(repo))
        self.git(repo, "config", "user.email", "fixture@example.invalid")
        self.git(repo, "config", "user.name", "Fixture")
        (repo / "data/reference").mkdir(parents=True)
        (repo / "data/reference/example.csv").write_text("old\n")
        self.git(repo, "add", ".")
        self.git(repo, "commit", "-qm", "historical request main")
        old = self.git(repo, "rev-parse", "HEAD")
        (repo / "data/reference/research-home-location-exceptions.csv").write_text("intervening main\n")
        self.git(repo, "add", ".")
        self.git(repo, "commit", "-qm", "main-only reference edit")
        main = self.git(repo, "rev-parse", "HEAD")
        self.git(repo, "remote", "add", "origin", str(remote))
        self.git(repo, "push", "-q", "origin", "main")
        self.git(repo, "fetch", "-q", "origin", "main")
        (repo / "tools").mkdir()
        (repo / "tools/example.py").write_text("print('tooling')\n")
        self.git(repo, "add", ".")
        self.git(repo, "commit", "-qm", "candidate tooling")
        return repo, old, main, self.git(repo, "rev-parse", "HEAD")

    def test_main_only_data_change_excluded_from_pr_scope(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo, old, main, head = self.prepare(Path(tmp))
            paths, scoped_main = candidate_changed_paths(repo, old, head)
            self.assertEqual((paths, scoped_main), (["tools/example.py"], main))
            validate_candidate_scope(paths)

    def test_actual_candidate_data_edit_fails_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo, old, main, _ = self.prepare(Path(tmp))
            (repo / "data/reference/example.csv").write_text("candidate edit\n")
            self.git(repo, "add", ".")
            self.git(repo, "commit", "-qm", "forbidden candidate data change")
            paths, scoped_main = candidate_changed_paths(
                repo, old, self.git(repo, "rev-parse", "HEAD")
            )
            self.assertEqual(scoped_main, main)
            with self.assertRaisesRegex(Stop, "NON_TOOLING_PATHS"):
                validate_candidate_scope(paths)

    def test_candidate_without_current_main_ancestry_fails_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo, old, _, _ = self.prepare(Path(tmp))
            self.git(repo, "checkout", "-q", "-b", "old-base", old)
            (repo / "tools").mkdir(exist_ok=True)
            (repo / "tools/example.py").write_text("print('stale')\n")
            self.git(repo, "add", ".")
            self.git(repo, "commit", "-qm", "stale candidate")
            with self.assertRaisesRegex(Stop, "NOT_BASED_ON_CURRENT_MAIN"):
                candidate_changed_paths(repo, old, self.git(repo, "rev-parse", "HEAD"))


    def test_read_only_stage1_route_authenticates_terminal_statuses(self):
        for status, count in (("PASS", 0), ("BLOCKED", 1), ("MAINTENANCE_REQUIRED", 2)):
            with self.subTest(status=status), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                repo, old, main, head = self.prepare(root)
                state, control = self.stage1_fixture(root, old, status, count)
                checkpoint, scoped_main = authenticate_stage1_candidate_route(
                    state, control, repo, head, main)
                self.assertEqual(checkpoint, state["last_operation"]["checkpoint_manifest_path"])
                self.assertEqual(scoped_main, main)

    def stage1_fixture(self, root, base, status="BLOCKED", count=1):
        from remote_implementation_control import initial_control_state
        state = initial_control_state()
        rid, school = "example-stage1-0001", "example"
        control = root / "control"
        path = f".remote-implementation/checkpoints/{school}/{rid}/checkpoint-manifest.json"
        directory = (control / path).parent
        directory.mkdir(parents=True)
        def write(name, payload):
            raw = (json.dumps(payload, sort_keys=True) + "\n").encode()
            (directory / name).write_bytes(raw)
            return hashlib.sha256(raw).hexdigest()
        request = {
            "schema_version": 1, "kind": "REMOTE_IMPLEMENTATION_REQUEST",
            "request_id": rid, "school_key": school, "operation": "STAGE1_INVENTORY",
            "expected_protected_main_sha": base, "authority": {"phase0": False, "owner_gate_1": False},
            "research_checkpoint": {"sha256": "a" * 64, "research_base_sha": "b" * 40},
        }
        sidecars = {
            "request.json": write("request.json", request),
            "stage1-reconciliation.json": write("stage1-reconciliation.json", {
                "school_key": school, "status": status, "blocker_count": count,
                "research_zip_sha256": "a" * 64, "research_base_sha": "b" * 40,
            }),
        }
        digest = write("checkpoint-manifest.json", {
            "schema_version": 1, "kind": "REMOTE_IMPLEMENTATION_STAGE1_CHECKPOINT",
            "request_id": rid, "school_key": school, "protected_main_sha": base,
            "research_checkpoint_sha256": "a" * 64, "research_base_sha": "b" * 40,
            "stage1_status": status, "stage1_blocker_count": count, "sidecars": sidecars,
        })
        (control / ".remote-implementation/request.json").write_bytes(
            (directory / "request.json").read_bytes())
        state.update(current_sequence=1, accepted_request_ids=[rid], consumed_request_ids=[rid],
                     last_operation={"operation": "STAGE1_INVENTORY", "request_id": rid,
                                     "school_key": school, "protected_main_sha": base,
                                     "stage1_status": status, "checkpoint_manifest_path": path,
                                     "checkpoint_manifest_sha256": digest,
                                     "stage1_reconciliation_sha256": sidecars["stage1-reconciliation.json"]})
        return state, control

    def test_stage1_route_rejects_tampered_checkpoint_and_pending_request(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            repo, old, main, head = self.prepare(root)
            state, control = self.stage1_fixture(root, old)
            checkpoint = control / state["last_operation"]["checkpoint_manifest_path"]
            original = checkpoint.read_bytes()
            checkpoint.write_bytes(original + b" ")
            with self.assertRaisesRegex(Stop, "CHECKPOINT_HASH_MISMATCH"):
                authenticate_stage1_candidate_route(state, control, repo, head, main)
            checkpoint.write_bytes(original)
            report = checkpoint.parent / "stage1-reconciliation.json"
            original_report = report.read_bytes()
            report.write_bytes(original_report + b" ")
            with self.assertRaisesRegex(Stop, "SIDECAR_HASH_MISMATCH"):
                authenticate_stage1_candidate_route(state, control, repo, head, main)
            report.write_bytes(original_report)
            (control / ".remote-implementation/request.json").write_text("{}")
            with self.assertRaisesRegex(Stop, "LIVE_REQUEST_CHANGED"):
                authenticate_stage1_candidate_route(state, control, repo, head, main)

    def test_stage1_route_rejects_non_tooling_delta_and_stale_pr_base(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            repo, old, main, head = self.prepare(root)
            state, control = self.stage1_fixture(root, old)
            with self.assertRaisesRegex(Stop, "PR_BASE_OR_SCOPE_MISMATCH"):
                authenticate_stage1_candidate_route(state, control, repo, head, old)
            (repo / "data/reference/example.csv").write_text("forbidden edit\n")
            self.git(repo, "add", ".")
            self.git(repo, "commit", "-qm", "data edit")
            with self.assertRaisesRegex(Stop, "NON_TOOLING_PATHS"):
                authenticate_stage1_candidate_route(state, control, repo,
                                                    self.git(repo, "rev-parse", "HEAD"), main)

    def test_idle_route_preserves_stage2_and_rejects_unsafe_authority(self):
        from remote_implementation_control import initial_control_state, RemoteImplementationError
        from copy import deepcopy
        with tempfile.TemporaryDirectory() as tmp:
            state, _ = self.stage1_fixture(Path(tmp), "a" * 40)
            self.assertTrue(candidate_pr_idle_route(state))
            for field, value in (("recovery_required", True), ("active_lock_owner", "other"),
                                 ("active_request_id", "other"), ("active_lock_commit", "c" * 40),
                                 ("transaction_state", "STAGE2_CENSUS_RUNNING")):
                with self.subTest(field=field):
                    unsafe = deepcopy(state)
                    unsafe[field] = value
                    with self.assertRaises((Stop, RemoteImplementationError)):
                        candidate_pr_idle_route(unsafe)
            ambiguous = deepcopy(state)
            ambiguous["last_operation"]["operation"] = "STAGE2_CENSUS"
            with self.assertRaisesRegex(Stop, "UNSUPPORTED_IDLE_TRANSACTION"):
                candidate_pr_idle_route(ambiguous)
            for operation in ("STAGE2_CENSUS", "STAGE2_PROPOSAL_REHEARSAL",
                              "STAGE2_PRESEAL_REHEARSAL", "PHASE0"):
                complete = initial_control_state()
                complete.update(transaction_state="COMPLETE", last_operation={"operation": operation})
                self.assertFalse(candidate_pr_idle_route(complete))

    def test_stage1_workflow_route_preserves_explicit_dispatch(self):
        workflow = (ROOT / ".github/workflows/stage2-candidate-runtime-rehearsal.yml").read_text()
        self.assertIn("if candidate_pr_idle_route(state):", workflow)
        self.assertIn("mode = 'READ_ONLY_STAGE1'", workflow)
        self.assertIn("authenticate_stage1_candidate_route(", workflow)
        self.assertIn('elif [[ "$AUTHORITY_MODE" == "READ_ONLY_STAGE1" ]]; then', workflow)
        self.assertIn("elif event == 'workflow_dispatch':", workflow)
        self.assertIn("checkpoint = os.environ['INPUT_CHECKPOINT_PATH']", workflow)
        self.assertIn("mode = 'BLOCKED_PROPOSAL'", workflow)


class CandidateRuntimeScopeTests(unittest.TestCase):
    def test_generic_tooling_paths_are_allowed(self):
        validate_candidate_scope([
            "tools/onboarding_plan.py",
            "tests/test_example.py",
            "docs/implementation-efficiency-recovery.md",
            ".github/workflows/example.yml",
            "AGENTS.md",
        ])

    def test_basketball_data_path_is_rejected(self):
        with self.assertRaisesRegex(Stop, "NON_TOOLING_PATHS"):
            validate_candidate_scope([
                "tools/onboarding_plan.py",
                "schools/example/source-games.csv",
            ])

    def test_reference_data_path_is_rejected(self):
        with self.assertRaisesRegex(Stop, "NON_TOOLING_PATHS"):
            validate_candidate_scope([
                "data/reference/venues.csv",
            ])


class CandidateRuntimeDecisionUniverseTests(unittest.TestCase):
    def test_rebound_site_metadata_preserves_actions_and_fails_closed(self):
        for action in ("NORMALIZE_SOURCE_TO_CANONICAL", "LEAVE_UNRESOLVED"):
            row = {"decision_id": "S1", "category": "discrepancy", "field_name": "site_type",
                   "source_value": "NEUTRAL", "canonical_value": "TEAM_A_HOME",
                   "relevant_evidence": "No reciprocal assertion is yet available.",
                   "recommended_action": "LEAVE_UNRESOLVED",
                   "allowed_actions": ["NORMALIZE_SOURCE_TO_CANONICAL", "LEAVE_UNRESOLVED"]}
            old = {"decisions": [row]}
            new = {"decisions": [dict(row, relevant_evidence="beta: TEAM_A_HOME")]}
            old_map = {"decisions": {"S1": action}, "basis_by_decision": {"S1": "Prior evidence"},
                       "source_patch_by_decision": {}, "canonical_patch_by_decision": {}}
            rebound = copy.deepcopy(old_map)
            rebound["basis_by_decision"]["S1"] += " | Physical site evidence"
            rebound["canonical_patch_by_decision"]["S1"] = {
                "venue_key": "example-arena", "venue_id": "VEN-000001",
                "site_city": "Example", "site_state": "NM"}
            if action == "NORMALIZE_SOURCE_TO_CANONICAL":
                rebound["source_patch_by_decision"]["S1"] = {
                    "curated_venue_name": "Example Arena", "city": "Example", "state": "NM"}
            packet = {"kind": "STAGE2_LITERAL_OVERTIME_SHARD_REBOUND_MAP_V1",
                      "schema_version": 1,
                      "baseline_decision_universe_sha256": _rebound_decision_universe(old),
                      "candidate_decision_universe_sha256": _rebound_decision_universe(new),
                      "reassessed_decision_ids": ["S1"], "recommendation_map": rebound}
            self.assertEqual(validate_literal_overtime_shard_rebound(old, new, old_map, packet), rebound)
            for defect in ("partial", "site_type", "action", "source", "score"):
                with self.subTest(action=action, defect=defect):
                    bad = copy.deepcopy(packet)
                    before, after = copy.deepcopy(old), copy.deepcopy(new)
                    m = bad["recommendation_map"]
                    if defect == "partial":
                        m["canonical_patch_by_decision"]["S1"].pop("venue_id")
                    elif defect == "site_type":
                        m["canonical_patch_by_decision"]["S1"]["site_type"] = "NEUTRAL"
                    elif defect == "action":
                        m["decisions"]["S1"] = (
                            "LEAVE_UNRESOLVED" if action == "NORMALIZE_SOURCE_TO_CANONICAL"
                            else "NORMALIZE_SOURCE_TO_CANONICAL")
                    elif defect == "source":
                        m["source_patch_by_decision"]["S1"] = {
                            "curated_venue_name": "Example Arena", "city": "Wrong", "state": "NM"}
                    else:
                        before["decisions"][0]["field_name"] = "score"
                        after["decisions"][0]["field_name"] = "score"
                        bad["baseline_decision_universe_sha256"] = _rebound_decision_universe(before)
                        bad["candidate_decision_universe_sha256"] = _rebound_decision_universe(after)
                    with self.assertRaises(Stop):
                        validate_literal_overtime_shard_rebound(before, after, old_map, bad)

    def test_literal_overtime_shard_rebound_preserves_exact_baseline_and_fails_closed(self):
        row = {"decision_id": "D1", "category": "discrepancy", "field_name": "score",
               "source_value": "71-70", "canonical_value": "72-70",
               "relevant_evidence": "No reciprocal assertion is yet available.",
               "recommended_action": "LEAVE_UNRESOLVED",
               "allowed_actions": ["LEAVE_UNRESOLVED", "KEEP_CANONICAL"]}
        unchanged = {"decision_id": "P1", "category": "publication",
                     "allowed_actions": ["ENABLE_PUBLIC_PAGE"]}
        ot = {"decision_id": "OT1", "category": "literal_overtime_patch",
              "field_name": "overtime_periods", "literal_overtime_expected": "2",
              "allowed_actions": ["APPLY_LITERAL_OVERTIME_PATCH", "LEAVE_UNRESOLVED"]}
        old = {"decisions": [row, unchanged]}
        new = {"decisions": [dict(row, relevant_evidence="beta: 72-70",
                                  recommended_action="KEEP_CANONICAL"), unchanged, ot]}
        old_map = {"decisions": {"D1": "LEAVE_UNRESOLVED", "P1": "ENABLE_PUBLIC_PAGE"},
                   "basis_by_decision": {"D1": "Prior evidence", "P1": "Publication review"},
                   "source_patch_by_decision": {}, "canonical_patch_by_decision": {}}
        rebound = copy.deepcopy(old_map)
        rebound["decisions"].update(D1="KEEP_CANONICAL", OT1="APPLY_LITERAL_OVERTIME_PATCH")
        rebound["basis_by_decision"].update(D1="Prior evidence | reciprocal witness",
                                           OT1="Explicit literal 2OT")
        for field in ("source_patch_by_decision", "canonical_patch_by_decision"):
            rebound[field]["OT1"] = {"overtime_periods": "2"}
        packet = {"kind": "STAGE2_LITERAL_OVERTIME_SHARD_REBOUND_MAP_V1", "schema_version": 1,
                  "baseline_decision_universe_sha256": _rebound_decision_universe(old),
                  "candidate_decision_universe_sha256": _rebound_decision_universe(new),
                  "reassessed_decision_ids": ["D1"], "recommendation_map": rebound}
        self.assertEqual(validate_literal_overtime_shard_rebound(old, new, old_map, packet), rebound)
        for defect in ("removed", "changed_field", "new_category", "missing_map",
                       "old_action", "old_basis", "wrong_ot", "wrong_population", "wrong_hash"):
            with self.subTest(defect=defect):
                proposed = copy.deepcopy(new)
                bad = copy.deepcopy(packet)
                if defect == "removed":
                    proposed["decisions"].pop(1)
                elif defect == "changed_field":
                    proposed["decisions"][0]["canonical_value"] = "73-70"
                elif defect == "new_category":
                    proposed["decisions"][2]["category"] = "identity"
                elif defect == "missing_map":
                    bad["recommendation_map"]["decisions"].pop("OT1")
                elif defect == "old_action":
                    bad["recommendation_map"]["decisions"]["P1"] = "KEEP_DISABLED"
                elif defect == "old_basis":
                    bad["recommendation_map"]["basis_by_decision"]["D1"] = "Replaced"
                elif defect == "wrong_ot":
                    bad["recommendation_map"]["source_patch_by_decision"]["OT1"]["overtime_periods"] = "1"
                elif defect == "wrong_population":
                    bad["reassessed_decision_ids"] = []
                if defect == "wrong_hash":
                    bad["candidate_decision_universe_sha256"] = "0" * 64
                else:
                    bad["candidate_decision_universe_sha256"] = _rebound_decision_universe(proposed)
                with self.assertRaises(Stop):
                    validate_literal_overtime_shard_rebound(old, proposed, old_map, bad)

    def test_changed_universe_artifacts_retained_byte_exact_and_tamper_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            target = root / "target"
            original = target / ".onboarding" / "example"
            original.mkdir(parents=True)
            names = ("plan.json", "implementation-stage2-status.json",
                     "implementation-stage2-capability-census.json")
            hashes = {}
            for name in names:
                raw = json.dumps({"artifact": name}).encode() + b"\n"
                (original / name).write_bytes(raw)
                hashes[name] = hashlib.sha256(raw).hexdigest()
            result = {"artifact_sha256": hashes}
            diag = root / "retained"
            self.assertEqual(retain_candidate_census_artifacts(
                target, "example", result, diag), hashes)
            for name in names:
                self.assertEqual((diag / name).read_bytes(), (original / name).read_bytes())
            (original / "plan.json").write_bytes(b"changed")
            with self.assertRaisesRegex(Stop, "ARTIFACT_HASH_MISMATCH"):
                retain_candidate_census_artifacts(target, "example", result, root / "bad")
            self.assertFalse((root / "bad").exists())

    def test_candidate_census_exposes_recomputed_decision_universe(self):
        value = "a" * 64
        self.assertEqual(
            candidate_census_decision_universe(
                {
                    "status": {
                        "preflight": {
                            "decision_universe_sha256": value,
                        }
                    }
                }
            ),
            value,
        )

    def test_candidate_census_requires_decision_universe_fingerprint(self):
        with self.assertRaisesRegex(
            Stop,
            "CANDIDATE_REHEARSAL_DECISION_UNIVERSE_MISSING",
        ):
            candidate_census_decision_universe(
                {"status": {"preflight": {}}}
            )


    def test_repaired_nonempty_universe_need_not_equal_blocked_empty_universe(self):
        blocked_empty_universe = (
            "4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945"
        )
        repaired_universe = "a" * 64
        repaired = {
            "status": {
                "preflight": {
                    "decision_count": 12,
                    "decision_universe_sha256": repaired_universe,
                }
            }
        }
        self.assertEqual(
            candidate_census_decision_universe(repaired),
            repaired_universe,
        )
        self.assertNotEqual(repaired_universe, blocked_empty_universe)


class CandidateRuntimeClassificationTests(unittest.TestCase):
    def test_gate1_ready_is_terminal_success(self):
        self.assertEqual(
            classify_candidate_result(
                {"last_error": "old blocker"},
                {"stage2_status": "OWNER_GATE_1_READY", "status": {}},
            ),
            "RESOLVED_TO_GATE1",
        )

    def test_different_blocker_is_material_progress(self):
        self.assertEqual(
            classify_candidate_result(
                {"last_error": "old blocker"},
                {
                    "stage2_status": "BLOCKED",
                    "status": {"last_error": "different blocker"},
                },
            ),
            "ADVANCED_TO_DIFFERENT_BLOCKER",
        )

    def test_same_coarse_site_error_with_reduced_blocker_population_advances(self):
        baseline_site = {
            "counts": {
                "strict_home_gap_rows": 13,
                "unaccounted_public_gap_rows": 5,
            },
            "examples": {
                "strict_home_gap_rows": ["HOME-1"],
                "unaccounted_public_gap_rows": [
                    "NEUTRAL-1",
                    "NEUTRAL-2",
                    "HOME-1",
                    "HOME-2",
                    "HOME-3",
                ],
            },
        }
        candidate_site = {
            "counts": {
                "strict_home_gap_rows": 13,
                "unaccounted_public_gap_rows": 3,
            },
            "examples": {
                "strict_home_gap_rows": ["HOME-1"],
                "unaccounted_public_gap_rows": [
                    "HOME-1",
                    "HOME-2",
                    "HOME-3",
                ],
            },
        }
        self.assertEqual(
            classify_candidate_result(
                {
                    "last_error": "site_completeness failed with exit code 1",
                    "site_diagnostic": baseline_site,
                },
                {
                    "stage2_status": "BLOCKED",
                    "status": {
                        "last_error": "site_completeness failed with exit code 1",
                    },
                    "site_diagnostic": candidate_site,
                },
            ),
            "ADVANCED_TO_DIFFERENT_BLOCKER",
        )

    def test_same_coarse_site_error_with_same_structured_blocker_is_no_progress(self):
        site = {
            "counts": {
                "strict_home_gap_rows": 13,
                "unaccounted_public_gap_rows": 5,
            },
            "examples": {
                "strict_home_gap_rows": ["HOME-1"],
                "unaccounted_public_gap_rows": ["NEUTRAL-1", "HOME-1"],
            },
        }
        self.assertEqual(
            classify_candidate_result(
                {
                    "last_error": "site_completeness failed with exit code 1",
                    "site_diagnostic": site,
                },
                {
                    "stage2_status": "BLOCKED",
                    "status": {
                        "last_error": "site_completeness failed with exit code 1",
                    },
                    "site_diagnostic": site,
                },
            ),
            "NO_PROGRESS_SAME_BLOCKER",
        )

    def test_same_blocker_is_no_progress(self):
        self.assertEqual(
            classify_candidate_result(
                {"last_error": "same blocker"},
                {
                    "stage2_status": "BLOCKED",
                    "status": {"last_error": "same blocker"},
                },
            ),
            "NO_PROGRESS_SAME_BLOCKER",
        )

    def test_missing_baseline_error_still_classifies_new_blocker(self):
        self.assertEqual(
            classify_candidate_result(
                {},
                {
                    "stage2_status": "BLOCKED",
                    "status": {"last_error": "candidate blocker"},
                },
            ),
            "ADVANCED_TO_DIFFERENT_BLOCKER",
        )


class CandidateRuntimeWorkflowRecoveryTests(unittest.TestCase):
    def test_targetless_not_attempted_read_only_recovery_is_supported(self):
        workflow = (
            ROOT / ".github/workflows/stage2-candidate-runtime-rehearsal.yml"
        ).read_text(encoding="utf-8")
        self.assertIn("read_only_not_attempted = (", workflow)
        self.assertIn("classification == 'NOT_ATTEMPTED'", workflow)
        self.assertIn("recovery.get('target_branch') is None", workflow)
        self.assertIn("recovery.get('actual_target_sha') is None", workflow)
        self.assertIn(
            "not (read_only_not_attempted or mutation_target or absent_maintenance_target)",
            workflow,
        )
        self.assertIn("if mutation_target:", workflow)

    def test_fresh_opponent_display_successor_supports_live_census_rehearsal(self):
        workflow = (
            ROOT / ".github/workflows/stage2-candidate-runtime-rehearsal.yml"
        ).read_text(encoding="utf-8")
        self.assertIn(
            "last.get('operation') == 'STAGE2_OPPONENT_DISPLAY_NORMALIZE'",
            workflow,
        )
        self.assertIn(
            "mode = 'LIVE_CENSUS_AFTER_OPPONENT_DISPLAY'",
            workflow,
        )
        self.assertIn(
            "REMOTE_IMPLEMENTATION_STAGE2_OPPONENT_DISPLAY_SUCCESSOR",
            workflow,
        )
        self.assertIn(
            "stage2_opponent_display_successor",
            workflow,
        )
        self.assertIn(
            "EXACT_LIVE_CENSUS_AFTER_OPPONENT_DISPLAY_REPLAY=PASS",
            workflow,
        )
        self.assertIn(
            'elif [[ "$AUTHORITY_MODE" == "LIVE_CENSUS_AFTER_OPPONENT_DISPLAY" ]]',
            workflow,
        )


    def test_live_unaccepted_proposal_after_verified_census_is_rehearsed(self):
        workflow = (
            ROOT / ".github/workflows/stage2-candidate-runtime-rehearsal.yml"
        ).read_text(encoding="utf-8")
        self.assertIn(
            "mode = 'LIVE_PROPOSAL_AFTER_CENSUS'",
            workflow,
        )
        self.assertIn(
            "live_request.get('operation') != 'STAGE2_PROPOSAL_REHEARSAL'",
            workflow,
        )
        self.assertIn(
            "stage2_ref.get('sha256')",
            workflow,
        )
        self.assertIn(
            "verify_stage2_proposal_authority(",
            workflow,
        )
        self.assertIn(
            "run_stage2_proposal_tool(",
            workflow,
        )
        self.assertIn(
            "EXACT_LIVE_PROPOSAL_AFTER_CENSUS_REPLAY=PASS",
            workflow,
        )
        self.assertIn(
            'if [[ "$AUTHORITY_MODE" == "LIVE_PROPOSAL_AFTER_CENSUS" ]]',
            workflow,
        )


    def test_fresh_blocked_census_replays_candidate_before_specialized_repairs(self):
        workflow = (
            ROOT / ".github/workflows/stage2-candidate-runtime-rehearsal.yml"
        ).read_text(encoding="utf-8")
        self.assertIn(
            "last.get('operation') == 'STAGE2_CENSUS'",
            workflow,
        )
        self.assertIn(
            "mode = 'BLOCKED_CENSUS_OPPONENT_REPRESENTATION'",
            workflow,
        )
        self.assertIn(
            "EXACT_BLOCKED_CENSUS_CANDIDATE_REPLAY=PASS",
            workflow,
        )
        self.assertIn(
            "verify_phase0_authority(",
            workflow,
        )
        self.assertIn(
            "run_stage2_census_tool(",
            workflow,
        )
        self.assertIn(
            "scratch_branch = (",
            workflow,
        )
        self.assertIn(
            "['git', '-C', str(candidate), 'branch', '-D', scratch_branch]",
            workflow,
        )
        self.assertIn(
            "baseline_blockers <= candidate_blockers",
            workflow,
        )
        self.assertIn(
            "int(preflight.get('warning_count', -1)) < 0",
            workflow,
        )
        self.assertNotIn(
            "int(preflight.get('warning_count', -1)) != 0",
            workflow,
        )
        self.assertIn(
            "verify_census_and_freeze_authority(",
            workflow,
        )
        self.assertIn(
            "run_normalizer_dry_run(",
            workflow,
        )
        self.assertIn(
            "classification = 'RESOLVED_BY_OPPONENT_REPRESENTATION'",
            workflow,
        )
        self.assertIn(
            "'accepted_legacy_warnings': repair_authority[",
            workflow,
        )
        self.assertIn(
            "baseline_decision_count == 0",
            workflow,
        )
        self.assertIn(
            "repaired_decision_count > 0",
            workflow,
        )
        self.assertIn(
            "repaired_universe != baseline_universe",
            workflow,
        )
        self.assertIn(
            "repeated_universe == repaired_universe",
            workflow,
        )
        self.assertIn(
            "repeated_stage2['artifact_normalized_sha256']",
            workflow,
        )
        self.assertIn(
            "== 'CAPABILITY_CENSUS_READY'",
            workflow,
        )
        self.assertIn(
            "list(repaired_plan.get('warnings') or [])",
            workflow,
        )
        self.assertNotIn(
            "int(repaired_preflight.get('decision_count', 0) or 0)\n"
            "                      == baseline_decision_count",
            workflow,
        )
        self.assertNotIn(
            "repaired_preflight.get('decision_universe_sha256')\n"
            "                      == baseline_universe",
            workflow,
        )
        self.assertIn(
            "classification = 'ADVANCED_TO_DIFFERENT_BLOCKER'",
            workflow,
        )
        self.assertIn(
            'elif [[ "$AUTHORITY_MODE" == "BLOCKED_CENSUS_OPPONENT_REPRESENTATION" ]]',
            workflow,
        )
        self.assertIn(
            "'candidate_scope_main_sha': scoped_main",
            workflow,
        )
        self.assertIn(
            "blocked-census-candidate-summary.json",
            workflow,
        )
        self.assertNotIn(
            "assert scoped_main == expected_main, (scoped_main, expected_main)",
            workflow,
        )

    def test_prepared_recovery_still_requires_authenticated_data_target(self):
        workflow = (
            ROOT / ".github/workflows/stage2-candidate-runtime-rehearsal.yml"
        ).read_text(encoding="utf-8")
        self.assertIn("valid_sha(target_sha)", workflow)
        self.assertIn("school.startswith('data/')", workflow)
        self.assertIn(
            "recovered-idle target no longer equals classified unpublished target",
            workflow,
        )



class AbsentMaintenanceRecoveryTests(unittest.TestCase):
    def test_exact_absent_target_and_invalid_authority(self):
        from unittest.mock import patch
        import stage2_candidate_runtime_rehearsal as route
        from types import SimpleNamespace

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            control = root / "control"
            candidate = root / "candidate"
            school, rid, original = "sample", "sample-recovery-0001", "sample-maintenance-0001"
            target = "maintenance/sample-duplicate"
            main, lock, predecessor = "a"*40, "b"*40, "c"*40
            manifest = {"schema_version": 1, "kind": "REMOTE_IMPLEMENTATION_RECOVERY",
                        "request_id": rid, "recovered_request_id": original,
                        "lock_commit": lock, "protected_main_sha": main, "target_branch": target,
                        "actual_target_sha": None, "mutation_classification": "NOT_ATTEMPTED"}
            state = {"transaction_state": "ABANDONED_NOT_ATTEMPTED",
                     "accepted_request_ids": [original], "abandoned_request_ids": [original],
                     "consumed_request_ids": [rid], "last_operation": {
                         "operation": "RECOVER", "disposition": "ABANDONED_NOT_ATTEMPTED",
                         "recovered_request_id": original, "recovery_manifest": manifest}}
            request = {"operation": "VENUE_IDENTITY_MAINTENANCE", "request_id": original,
                       "school_key": school, "target_branch": target,
                       "expected_protected_main_sha": main,
                       "authority": {"venue_identity_maintenance": True}}
            raw = json.dumps(request).encode()
            locked = {"lifecycle_state": "ACTIVE", "transaction_state": "LOCKED",
                      "recovery_required": True, "active_operation": "VENUE_IDENTITY_MAINTENANCE",
                      "active_request_id": original, "active_school_key": school,
                      "active_lock_commit": lock, "active_expected_main_sha": main,
                      "active_target_branch": target,
                      "active_request_sha256": hashlib.sha256(raw).hexdigest()}
            old = json.dumps(locked).encode()
            recovery = {"operation": "RECOVER", "request_id": rid, "school_key": school,
                        "expected_protected_main_sha": main, "authority": {"recovery": True},
                        "previous_control_state_commit": predecessor,
                        "previous_control_state_sha256": hashlib.sha256(old).hexdigest(),
                        "recovery": {"abandoned_request_id": original, "lock_commit": lock,
                                     "target_branch": target}}

            def save(path, payload):
                path = control / path
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(payload)

            save(".remote-implementation/request.json", json.dumps(recovery).encode())
            save(f".remote-implementation/requests/{original}/request.json", raw)
            save(f".remote-implementation/recoveries/{school}/{rid}/recovery-manifest.json",
                 json.dumps(manifest).encode())

            def show(commit, path, **kwargs):
                return old if path.endswith("control-state.json") else raw

            # Isolate the added checks; schema and ordinary idle validation
            # have their own existing tests and are exercised in exact-head CI.
            with patch.object(route, "candidate_pr_idle_route", return_value=False), \
                 patch("remote_implementation_control.validate_control_state"), \
                 patch("remote_implementation_control.validate_request"), \
                 patch.object(route, "git_show_bytes", side_effect=show), \
                 patch.object(route, "_run_git", return_value=SimpleNamespace(
                     stdout="", returncode=0)) as git:
                check = lambda s=state: route.authenticate_absent_maintenance_recovery(s, control, candidate)
                self.assertTrue(check())
                git.assert_called_with(candidate, "ls-remote", "origin", "refs/heads/" + target)
                for key, value in (("consumed_request_ids", []), ("abandoned_request_ids", [])):
                    bad = copy.deepcopy(state)
                    bad[key] = value
                    with self.assertRaisesRegex(Stop, "REQUEST_DISPOSITION_MISMATCH"):
                        check(bad)
                for key, value in (("actual_target_sha", main), ("mutation_classification", "DIVERGED_STOP"),
                                   ("target_branch", "maintenance/other-duplicate"),
                                   ("lock_commit", "d"*40)):
                    bad = copy.deepcopy(state)
                    bad["last_operation"]["recovery_manifest"][key] = value
                    with self.assertRaises(Stop):
                        check(bad)
                git.return_value.stdout = main + " refs/heads/" + target
                with self.assertRaisesRegex(Stop, "TARGET_REF_PRESENT"):
                    check()
                git.return_value.stdout = ""
                git.side_effect = Stop("transport failure")
                with self.assertRaisesRegex(Stop, "transport failure"):
                    check()

    def test_exact_absent_phase0_target_and_invalid_authority(self):
        from unittest.mock import patch
        import stage2_candidate_runtime_rehearsal as route
        from types import SimpleNamespace

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            control = root / "control"
            candidate = root / "candidate"
            school, rid, original = "sample", "sample-recovery-0001", "sample-phase0-0001"
            target = "data/sample-onboarding"
            main, lock, predecessor = "a"*40, "b"*40, "c"*40
            manifest = {"schema_version": 1, "kind": "REMOTE_IMPLEMENTATION_RECOVERY",
                        "request_id": rid, "recovered_request_id": original,
                        "lock_commit": lock, "protected_main_sha": main, "target_branch": target,
                        "actual_target_sha": None, "mutation_classification": "NOT_ATTEMPTED"}
            state = {"transaction_state": "ABANDONED_NOT_ATTEMPTED",
                     "accepted_request_ids": [original], "abandoned_request_ids": [original],
                     "consumed_request_ids": [rid], "last_operation": {
                         "operation": "RECOVER", "disposition": "ABANDONED_NOT_ATTEMPTED",
                         "recovered_request_id": original, "recovery_manifest": manifest}}
            request = {"operation": "PHASE0", "request_id": original,
                       "school_key": school, "target_branch": target,
                       "expected_protected_main_sha": main,
                       "authority": {"phase0": True}}
            raw = json.dumps(request).encode()
            locked = {"lifecycle_state": "ACTIVE", "transaction_state": "INPUTS_VERIFIED",
                      "recovery_required": True, "active_operation": "PHASE0",
                      "active_request_id": original, "active_school_key": school,
                      "active_lock_commit": lock, "active_expected_main_sha": main,
                      "active_target_branch": target,
                      "active_request_sha256": hashlib.sha256(raw).hexdigest()}
            old = json.dumps(locked).encode()
            recovery = {"operation": "RECOVER", "request_id": rid, "school_key": school,
                        "expected_protected_main_sha": main, "authority": {"recovery": True},
                        "previous_control_state_commit": predecessor,
                        "previous_control_state_sha256": hashlib.sha256(old).hexdigest(),
                        "recovery": {"abandoned_request_id": original, "lock_commit": lock,
                                     "target_branch": target}}

            def save(path, payload):
                path = control / path
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(payload)

            save(".remote-implementation/request.json", json.dumps(recovery).encode())
            save(f".remote-implementation/requests/{original}/request.json", raw)
            save(f".remote-implementation/recoveries/{school}/{rid}/recovery-manifest.json",
                 json.dumps(manifest).encode())

            def show(commit, path, **kwargs):
                return old if path.endswith("control-state.json") else raw

            # Isolate the added checks; schema and ordinary idle validation
            # have their own existing tests and are exercised in exact-head CI.
            with patch.object(route, "candidate_pr_idle_route", return_value=False), \
                 patch("remote_implementation_control.validate_control_state"), \
                 patch("remote_implementation_control.validate_request"), \
                 patch.object(route, "git_show_bytes", side_effect=show), \
                 patch.object(route, "_run_git", return_value=SimpleNamespace(
                     stdout="", returncode=0)) as git:
                check = lambda s=state: route.authenticate_absent_maintenance_recovery(s, control, candidate, phase0=True)
                self.assertTrue(check())
                git.assert_called_with(candidate, "ls-remote", "origin", "refs/heads/" + target)
                for key, value in (("consumed_request_ids", []), ("abandoned_request_ids", [])):
                    bad = copy.deepcopy(state)
                    bad[key] = value
                    with self.assertRaisesRegex(Stop, "REQUEST_DISPOSITION_MISMATCH"):
                        check(bad)
                for key, value in (("actual_target_sha", main), ("mutation_classification", "DIVERGED_STOP"),
                                   ("target_branch", "data/other-onboarding"),
                                   ("lock_commit", "d"*40)):
                    bad = copy.deepcopy(state)
                    bad["last_operation"]["recovery_manifest"][key] = value
                    with self.assertRaises(Stop):
                        check(bad)
                git.return_value.stdout = main + " refs/heads/" + target
                with self.assertRaisesRegex(Stop, "TARGET_REF_PRESENT"):
                    check()
                git.return_value.stdout = ""
                git.side_effect = Stop("transport failure")
                with self.assertRaisesRegex(Stop, "transport failure"):
                    check()


if __name__ == "__main__":
    unittest.main()
