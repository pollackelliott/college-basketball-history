import json
import os
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from remote_implementation_control import (  # noqa: E402
    OP_PHASE0,
    PHASE0_CENSUS_CONTINUATION_KIND,
    OP_STAGE2_CENSUS,
    OP_STAGE2_CURRENT_MAIN_REFRESH,
    OP_STAGE2_GATE1_FILL,
    OP_STAGE2_PRESEAL_REHEARSAL,
    OP_STAGE2_GATE1_SEAL,
    OP_STAGE2_SEALED_APPLY,
    OP_STAGE2_PROPOSAL_REHEARSAL,
    STAGE2_PHASE_CONTINUATION_KIND,
    STAGE2_POST_GATE1_CONTINUATION_KIND,
    RemoteImplementationError,
    validate_request,
    validate_stage2_phase_continuation,
)
from remote_implementation_io import Stop  # noqa: E402
import remote_implementation_stage2_continuation as continuation  # noqa: E402


def continuation_spec():
    return {
        "kind": STAGE2_PHASE_CONTINUATION_KIND,
        "census_request_id": "school-stage2-census-next",
        "proposal_request_id": "school-stage2-proposal-next",
        "expected_decision_universe_sha256": "d" * 64,
        "recommendation_map": {
            "path": ".remote-implementation/payloads/school/map.json",
            "sha256": "m" * 64,
        },
    }


class ContinuationValidationTests(unittest.TestCase):
    def test_refresh_continuation_is_valid(self):
        spec = continuation_spec()
        spec["recommendation_map"]["sha256"] = "a" * 64
        validate_stage2_phase_continuation(
            OP_STAGE2_CURRENT_MAIN_REFRESH,
            "school-stage2-refresh-next",
            spec,
        )

    def test_census_carries_same_census_identity(self):
        spec = continuation_spec()
        spec["recommendation_map"]["sha256"] = "a" * 64
        validate_stage2_phase_continuation(
            OP_STAGE2_CENSUS,
            spec["census_request_id"],
            spec,
        )

    def test_census_parent_mismatch_rejected(self):
        spec = continuation_spec()
        spec["recommendation_map"]["sha256"] = "a" * 64
        with self.assertRaisesRegex(RemoteImplementationError, "CENSUS_PARENT_MISMATCH"):
            validate_stage2_phase_continuation(
                OP_STAGE2_CENSUS,
                "different-census-id",
                spec,
            )

    def test_other_operation_cannot_carry_continuation(self):
        spec = continuation_spec()
        spec["recommendation_map"]["sha256"] = "a" * 64
        with self.assertRaisesRegex(RemoteImplementationError, "CONTINUATION_FORBIDDEN"):
            validate_stage2_phase_continuation(
                OP_STAGE2_PROPOSAL_REHEARSAL,
                "school-stage2-proposal-old",
                spec,
            )

    def test_child_ids_must_be_distinct_from_refresh_parent(self):
        spec = continuation_spec()
        spec["recommendation_map"]["sha256"] = "a" * 64
        spec["census_request_id"] = "school-stage2-refresh-next"
        with self.assertRaisesRegex(RemoteImplementationError, "REQUEST_IDS_NOT_DISTINCT"):
            validate_stage2_phase_continuation(
                OP_STAGE2_CURRENT_MAIN_REFRESH,
                "school-stage2-refresh-next",
                spec,
            )


class ContinuationPayloadBindingTests(unittest.TestCase):
    def test_refresh_payloads_bind_to_supplied_request_commit(self):
        spec = continuation_spec()
        spec["recommendation_map"]["sha256"] = "a" * 64
        request = {
            "request_id": "school-stage2-refresh-next",
            "operation": OP_STAGE2_CURRENT_MAIN_REFRESH,
            "phase_continuation": spec,
        }
        with patch.object(
            continuation,
            "_verify_payload_ref",
            return_value=b"payload",
        ) as verifier:
            continuation.verify_phase_continuation_payloads(
                request,
                "f" * 40,
            )
        verifier.assert_called_once_with(
            "f" * 40,
            spec["recommendation_map"],
            "RECOMMENDATION_MAP",
        )


class ContinuationDispatchTests(unittest.TestCase):
    def test_actions_authored_queue_explicitly_dispatches_control_workflow(self):
        completed = SimpleNamespace(returncode=0, stdout="")
        with patch.dict(
            os.environ,
            {
                "GITHUB_ACTIONS": "true",
                "GITHUB_REPOSITORY": "owner/repo",
                "GH_TOKEN": "token",
            },
            clear=True,
        ), patch.object(continuation, "run", return_value=completed) as runner:
            continuation._dispatch_child_workflow_if_actions("a" * 40)

        runner.assert_called_once_with(
            [
                "gh",
                "api",
                "--method",
                "POST",
                "repos/owner/repo/actions/workflows/remote-implementation.yml/dispatches",
                "-f",
                "ref=control/remote-implementation",
            ],
            check=False,
        )

    def test_external_queue_relies_on_push_and_does_not_dispatch(self):
        with patch.dict(os.environ, {}, clear=True), patch.object(
            continuation, "run"
        ) as runner:
            continuation._dispatch_child_workflow_if_actions("a" * 40)
        runner.assert_not_called()

    def test_actions_dispatch_failure_is_fail_closed(self):
        completed = SimpleNamespace(returncode=1, stdout="dispatch denied")
        with patch.dict(
            os.environ,
            {
                "GITHUB_ACTIONS": "true",
                "GITHUB_REPOSITORY": "owner/repo",
                "GH_TOKEN": "token",
            },
            clear=True,
        ), patch.object(continuation, "run", return_value=completed):
            with self.assertRaisesRegex(
                Stop, "STAGE2_CONTINUATION_WORKFLOW_DISPATCH_FAILED"
            ):
                continuation._dispatch_child_workflow_if_actions("a" * 40)

    def test_queue_dispatches_only_after_successful_control_push(self):
        request = {
            "request_id": "school-stage2-census-next",
            "operation": OP_STAGE2_CENSUS,
        }
        with patch.object(
            continuation, "_already_queued", return_value=False
        ), patch.object(
            continuation, "validate_request"
        ), patch.object(
            continuation, "write_json"
        ), patch.object(
            continuation,
            "git",
            return_value=SimpleNamespace(stdout="1" * 40 + "\n"),
        ), patch.object(
            continuation, "push_control", return_value="2" * 40
        ) as push, patch.object(
            continuation, "_dispatch_child_workflow_if_actions"
        ) as dispatch:
            result = continuation._queue_request(
                request,
                expected_control_head="1" * 40,
                state={},
            )

        self.assertEqual(result, "2" * 40)
        push.assert_called_once_with("1" * 40)
        dispatch.assert_called_once_with("2" * 40)

    def test_already_queued_request_does_not_dispatch_again(self):
        with patch.object(
            continuation, "_already_queued", return_value=True
        ), patch.object(
            continuation, "_dispatch_child_workflow_if_actions"
        ) as dispatch:
            result = continuation._queue_request(
                {
                    "request_id": "school-stage2-census-next",
                    "operation": OP_STAGE2_CENSUS,
                },
                expected_control_head="1" * 40,
                state={},
            )
        self.assertEqual(result, "1" * 40)
        dispatch.assert_not_called()

    def test_control_workflow_exposes_dispatch_and_actions_write(self):
        workflow = (
            ROOT / ".github/workflows/remote-implementation.yml"
        ).read_text(encoding="utf-8")
        self.assertIn("workflow_dispatch:", workflow)
        self.assertIn("actions: write", workflow)
        self.assertIn("github.event_name == 'workflow_dispatch'", workflow)


class ContinuationMainAdvanceTests(unittest.TestCase):
    def test_verified_refresh_with_newer_live_main_does_not_queue_stale_census(self):
        state = {
            "lifecycle_state": "IDLE",
            "last_operation": {
                "operation": OP_STAGE2_CURRENT_MAIN_REFRESH,
                "fresh_runner_verification": "PASS",
                "protected_main_sha": "a" * 40,
            },
        }
        with patch.object(
            continuation, "configure_git"
        ), patch.object(
            continuation,
            "fetch_operational_refs",
            return_value=("b" * 40, "c" * 40),
        ), patch.object(
            continuation,
            "git_show_bytes",
            return_value=json.dumps(state).encode(),
        ), patch.object(
            continuation, "validate_control_state"
        ), patch.object(
            continuation, "queue_after_refresh"
        ) as queue:
            code = continuation.main()
        self.assertEqual(code, 0)
        queue.assert_not_called()


class DisplayChainValidationTests(unittest.TestCase):
    def test_spec_is_single_batch_and_bound_to_parent(self):
        spec = {"kind": continuation.DISPLAY_CENSUS_CONTINUATION_KIND,
                "initial_census_request_id": "school-census",
                "display_request_id": "school-display",
                "recensus_request_id": "school-recensus"}
        validate_stage2_phase_continuation(OP_STAGE2_CENSUS, "school-census", spec)
        validate_stage2_phase_continuation(continuation.OP_STAGE2_OPPONENT_DISPLAY_NORMALIZE,
                                           "school-display", spec)
        for operation, rid, value in (
            (OP_PHASE0, "school-census", spec),
            (OP_STAGE2_CENSUS, "school-recensus", spec),
            (OP_STAGE2_CENSUS, "school-census", dict(spec, recensus_request_id="school-display")),
            (OP_STAGE2_CENSUS, "school-census", dict(spec, recommendation_map={})),
            (OP_STAGE2_CENSUS, "school-census", dict(spec, display_request_id=None)),
        ):
            with self.subTest(operation=operation, rid=rid, value=value):
                with self.assertRaises(RemoteImplementationError):
                    validate_stage2_phase_continuation(operation, rid, value)

    def test_ready_census_does_not_schedule_display(self):
        with patch.object(continuation, "_queue_request") as queue:
            self.assertEqual(continuation.queue_display_after_census(
                parent={}, spec={}, live_main="", control_head="", state={},
                state_bytes=b"", last={"stage2_status": "CAPABILITY_CENSUS_READY"}), 0)
            queue.assert_not_called()

    def test_duplicate_repair_is_not_replayed(self):
        spec = {"display_request_id": "school-display"}
        with patch.object(continuation, "_already_queued", return_value=True), \
             patch.object(continuation, "_queue_request") as queue:
            self.assertEqual(continuation.queue_display_after_census(
                parent={}, spec=spec, live_main="", control_head="", state={},
                state_bytes=b"", last={"stage2_status": "BLOCKED"}), 0)
            queue.assert_not_called()


def display_spec(census_id):
    return {"kind": continuation.DISPLAY_CENSUS_CONTINUATION_KIND,
            "initial_census_request_id": census_id,
            "display_request_id": "school-display-next",
            "recensus_request_id": "school-recensus-next"}


class OrdinaryStage1StartupContinuationTests(unittest.TestCase):
    def setUp(self):
        self.main = "a" * 40
        self.control = "b" * 40
        self.rid = "school-stage1-next"
        self.directory = f".remote-implementation/checkpoints/school/{self.rid}"
        self.parent = {
            "schema_version": 1, "kind": "REMOTE_IMPLEMENTATION_REQUEST",
            "request_id": self.rid, "school_key": "school",
            "operation": continuation.OP_STAGE1,
            "previous_control_state_commit": "1" * 40,
            "previous_control_state_sha256": "2" * 64,
            "expected_protected_main_sha": self.main,
            "creation_provenance": {"origin": "test", "authorization": "explicit startup"},
            "authority": continuation._base_authority(),
            "research_checkpoint": {
                "sha256": "c" * 64, "research_base_sha": "d" * 40,
                "transport": {"kind": "git_base64_parts", "commit_sha": "e" * 40,
                              "part_count": 1, "path_prefix": "transport/school/part-"},
            },
            "phase_continuation": {
                "kind": continuation.ORDINARY_STARTUP_CONTINUATION_KIND,
                "phase0_request_id": "school-phase0-next",
                "census_request_id": "school-census-next",
                "history_scope": {"start_season": "1914-1915",
                                  "basis": "ALWAYS_TOP_LEVEL_FROM_INCEPTION",
                                  "notes": "explicitly authorized"},
            },
        }
        self.report = {"school_key": "school", "status": "PASS", "blocker_count": 0,
                       "ambiguous_stop_count": 0, "maintenance_required_count": 0,
                       "origin_main_sha": self.main, "integration_base_sha": self.main,
                       "research_zip_sha256": "c" * 64, "research_base_sha": "d" * 40}
        self.last = {"request_id": self.rid, "operation": continuation.OP_STAGE1,
                     "school_key": "school", "protected_main_sha": self.main,
                     "stage1_status": "PASS",
                     "checkpoint_manifest_path": self.directory + "/checkpoint-manifest.json"}
        self.state = {"lifecycle_state": "IDLE", "transaction_state": "IDLE",
                      "recovery_required": False, "last_operation": self.last,
                      "accepted_request_ids": [self.rid], "consumed_request_ids": [self.rid],
                      "abandoned_request_ids": []}
        self.live_target = None
        self.live_main = self.main
        self.pending_override = None
        self.tamper = False

    def invoke(self):
        raw = json.dumps(self.parent).encode()
        report = json.dumps(self.report).encode()
        sidecars = {"request.json": continuation.sha256_bytes(raw),
                    "stage1-reconciliation.json": continuation.sha256_bytes(report)}
        manifest = {"kind": "REMOTE_IMPLEMENTATION_STAGE1_CHECKPOINT",
                    "request_id": self.rid, "school_key": "school",
                    "protected_main_sha": self.main, "research_checkpoint_sha256": "c" * 64,
                    "research_base_sha": "d" * 40, "stage1_status": "PASS",
                    "stage1_blocker_count": 0, "sidecars": sidecars}
        encoded = json.dumps(manifest).encode()
        self.last["checkpoint_manifest_sha256"] = continuation.sha256_bytes(encoded)
        self.last["stage1_reconciliation_sha256"] = sidecars["stage1-reconciliation.json"]
        paths = {self.directory + "/checkpoint-manifest.json": encoded,
                 self.directory + "/request.json": raw,
                 self.directory + "/stage1-reconciliation.json": report,
                 continuation.REQUEST_PATH.as_posix():
                     json.dumps(self.pending_override or self.parent).encode(),
                 continuation._archived_request_path(self.rid): raw}
        if self.tamper:
            paths[self.directory + "/stage1-reconciliation.json"] += b" "
        with patch.object(continuation, "git_show_bytes", side_effect=lambda h, p: paths[p]), \
             patch.object(continuation, "git_show_json",
                          side_effect=lambda h, p: json.loads(paths[p])), \
             patch.object(continuation, "remote_head", return_value=self.live_target), \
             patch.object(continuation, "_queue_request") as queue:
            self.queue = queue
            result = continuation.queue_after_stage1(
                live_main=self.live_main, control_head=self.control,
                state=self.state, state_bytes=b"{}", last=self.last)
            self.assertEqual(result, 0)
            return queue

    def test_pass_queues_exact_scope_and_census_opt_in(self):
        q = self.invoke()
        q.assert_called_once()
        req = q.call_args.args[0]
        validate_request(req)
        self.assertEqual(req["operation"], OP_PHASE0)
        self.assertEqual(req["history_scope"], self.parent["phase_continuation"]["history_scope"])
        self.assertEqual(req["research_checkpoint"], self.parent["research_checkpoint"])
        self.assertEqual(req["phase_continuation"]["census_request_id"], "school-census-next")
        self.assertEqual({k for k, v in req["authority"].items() if v}, {"phase0"})

    def test_blocked_does_not_queue(self):
        self.last["stage1_status"] = "MAINTENANCE_REQUIRED"
        self.invoke().assert_not_called()

    def test_report_blocker_stops(self):
        self.report["blocker_count"] = 1
        with self.assertRaisesRegex(Stop, "REPORT_MISMATCH"):
            self.invoke()
        self.queue.assert_not_called()

    def test_main_changed_stops(self):
        self.live_main = "9" * 40
        with self.assertRaisesRegex(Stop, "AUTHORITY_CHANGED"):
            self.invoke()
        self.queue.assert_not_called()

    def test_target_exists_stops(self):
        self.live_target = "9" * 40
        with self.assertRaisesRegex(Stop, "TARGET_ALREADY_EXISTS"):
            self.invoke()
        self.queue.assert_not_called()

    def test_recovery_stops(self):
        self.state["recovery_required"] = True
        with self.assertRaisesRegex(Stop, "CONTROL_NOT_READY"):
            self.invoke()

    def test_tampered_report_stops(self):
        self.tamper = True
        with self.assertRaisesRegex(Stop, "HASH_MISMATCH"):
            self.invoke()

    def test_conflicting_pending_request_stops(self):
        self.pending_override = {"request_id": "other"}
        with self.assertRaisesRegex(Stop, "PENDING_REQUEST_CHANGED"):
            self.invoke()

    def test_legacy_no_opt_in(self):
        self.parent.pop("phase_continuation")
        self.invoke().assert_not_called()

    def test_used_child_not_replayed(self):
        self.state["consumed_request_ids"].append("school-phase0-next")
        self.invoke().assert_not_called()

    def test_used_census_id_stops(self):
        self.state["consumed_request_ids"].append("school-census-next")
        with self.assertRaisesRegex(Stop, "CENSUS_ID_ALREADY_USED"):
            self.invoke()

    def test_startup_preserves_exact_nested_display_spec(self):
        spec = self.parent["phase_continuation"]
        nested = display_spec(spec["census_request_id"])
        spec["display_continuation"] = nested
        req = self.invoke().call_args.args[0]
        validate_request(req)
        self.assertEqual(req["phase_continuation"]["display_continuation"], nested)
        self.assertEqual({k for k,v in req["authority"].items() if v}, {"phase0"})

    def test_used_nested_child_blocks_startup(self):
        spec = self.parent["phase_continuation"]
        spec["display_continuation"] = display_spec(spec["census_request_id"])
        self.state["consumed_request_ids"].append("school-display-next")
        with self.assertRaisesRegex(Stop, "DISPLAY_CHILD_ID_USED"):
            self.invoke()

    def test_nested_scope_id_and_parent_collisions_rejected(self):
        spec = self.parent["phase_continuation"]
        nested = display_spec(spec["census_request_id"])
        for value in (None, {}, dict(nested, initial_census_request_id="other"),
                      dict(nested, display_request_id=self.rid),
                      dict(nested, recensus_request_id=spec["phase0_request_id"]),
                      dict(nested, owner_gate_1=True)):
            spec["display_continuation"] = value
            with self.subTest(value=value), self.assertRaises(RemoteImplementationError):
                validate_request(self.parent)

    def test_invalid_scope_or_id_collision(self):
        spec = self.parent["phase_continuation"]
        spec["history_scope"]["start_season"] = "1914-15"
        with self.assertRaises(RemoteImplementationError):
            validate_request(self.parent)
        spec["history_scope"]["start_season"] = "1914-1915"
        spec["census_request_id"] = spec["phase0_request_id"]
        with self.assertRaises(RemoteImplementationError):
            validate_request(self.parent)


class OrdinaryPhase0CensusContinuationTests(unittest.TestCase):
    def setUp(self):
        self.main = "a" * 40
        self.target = "b" * 40
        self.branch = "data/school-onboarding"
        self.parent = {
            "request_id": "school-phase0-next",
            "school_key": "school",
            "operation": OP_PHASE0,
            "target_branch": self.branch,
            "expected_protected_main_sha": self.main,
            "phase_continuation": {
                "kind": PHASE0_CENSUS_CONTINUATION_KIND,
                "census_request_id": "school-stage2-census-next",
            },
        }
        self.parent_bytes = json.dumps(self.parent).encode()
        self.last = {
            "operation": OP_PHASE0,
            "request_id": self.parent["request_id"],
            "school_key": "school",
            "target_branch": self.branch,
            "target_sha": self.target,
            "protected_main_sha": self.main,
            "integration_freeze_sha256": "c" * 64,
            "successor_manifest_path": ".remote-implementation/successors/school/school-phase0-next/successor-manifest.json",
            "successor_manifest_sha256": "d" * 64,
            "fresh_runner_verification": "PASS",
            "remote_phase0_equivalence": "PASS",
        }
        self.state = {
            "transaction_state": "COMPLETE",
            "lifecycle_state": "IDLE",
            "recovery_required": False,
            "last_operation": self.last,
        }
        self.successor = {
            "kind": "REMOTE_IMPLEMENTATION_SUCCESSOR",
            "request_sha256": continuation.sha256_bytes(self.parent_bytes),
            "final_transaction_state": "COMPLETE",
            "repository_validation": "PASS",
            "actual_published_target_sha": self.target,
            "prepared_commit_sha": self.target,
            "protected_main_sha": self.main,
            "school_key": "school",
            "request_id": self.parent["request_id"],
            "target_branch": self.branch,
            "integration_freeze_sha256": "c" * 64,
            "semantic_snapshot_sha256": "e" * 64,
        }
        self.verification = {
            key: self.successor[key] for key in (
                "request_id", "school_key", "protected_main_sha", "target_branch",
                "integration_freeze_sha256", "semantic_snapshot_sha256",
                "repository_validation",
            )
        }
        self.verification.update(
            target_sha=self.target, remote_phase0_equivalence="PASS",
            exact_sidecars_verified=True, package_member_hashes_verified=True,
        )
        self.current_request = self.parent
        self.live_target = self.target
        self.used = False

    def invoke(self):
        def read_json(_head, path):
            if path == continuation.REQUEST_PATH.as_posix():
                return self.current_request
            return self.verification

        with patch.object(
            continuation, "_load_archived_request",
            return_value=(self.parent, self.parent_bytes),
        ), patch.object(
            continuation, "_already_queued", return_value=self.used,
        ), patch.object(
            continuation, "git_show_json", side_effect=read_json,
        ), patch.object(
            continuation, "_verify_payload_ref",
            return_value=json.dumps(self.successor).encode(),
        ), patch.object(
            continuation, "remote_head", return_value=self.live_target,
        ), patch.object(continuation, "_queue_request") as queue:
            self.queue = queue
            code = continuation.queue_after_phase0(
                live_main=self.main, control_head="f" * 40,
                state=self.state, state_bytes=b"{}", last=self.last,
            )
            self.assertEqual(code, 0)
            return queue

    def test_exact_fresh_phase0_queues_only_read_only_census(self):
        queue = self.invoke()
        queue.assert_called_once()
        req = queue.call_args.args[0]
        validate_request(req)
        self.assertEqual(req["operation"], OP_STAGE2_CENSUS)
        self.assertEqual(req["target_sha"], self.target)
        self.assertEqual(req["phase0_successor"]["sha256"], "d" * 64)
        self.assertEqual(req["integration_freeze_sha256"], "c" * 64)
        self.assertEqual(req["semantic_snapshot_sha256"], "e" * 64)
        self.assertEqual(
            {key for key, value in req["authority"].items() if value},
            {"stage2_census"},
        )
        self.assertNotIn("phase_continuation", req)
        self.assertNotIn("recommendation_map", req)

    def test_phase0_transports_exact_nested_display_spec_without_mutation_authority(self):
        spec = self.parent["phase_continuation"]
        nested = display_spec(spec["census_request_id"])
        spec["display_continuation"] = nested
        self.parent_bytes = json.dumps(self.parent).encode()
        self.successor["request_sha256"] = continuation.sha256_bytes(self.parent_bytes)
        req = self.invoke().call_args.args[0]
        validate_request(req)
        self.assertEqual(req["phase_continuation"], nested)
        self.assertEqual({k for k,v in req["authority"].items() if v}, {"stage2_census"})

    def test_phase0_rejects_nested_child_collision_and_reuse(self):
        spec = self.parent["phase_continuation"]
        nested = display_spec(spec["census_request_id"])
        spec["display_continuation"] = dict(nested, display_request_id=self.parent["request_id"])
        with self.assertRaises(RemoteImplementationError):
            validate_stage2_phase_continuation(OP_PHASE0, self.parent["request_id"], spec)
        spec["display_continuation"] = nested
        self.state["consumed_request_ids"] = [nested["recensus_request_id"]]
        with self.assertRaisesRegex(Stop, "DISPLAY_CHILD_ID_USED"):
            self.invoke()

    def test_unverified_phase0_stops(self):
        self.last["remote_phase0_equivalence"] = "PENDING"
        with self.assertRaisesRegex(Stop, "NOT_VERIFIED"):
            self.invoke()
        self.queue.assert_not_called()

    def test_changed_target_stops(self):
        self.live_target = "1" * 40
        with self.assertRaisesRegex(Stop, "LIVE_TARGET_CHANGED"):
            self.invoke()
        self.queue.assert_not_called()

    def test_changed_main_stops(self):
        self.main = "1" * 40
        with self.assertRaisesRegex(Stop, "AUTHORITY_CHANGED"):
            self.invoke()
        self.queue.assert_not_called()

    def test_conflicting_pending_request_stops(self):
        self.current_request = {"request_id": "another-request"}
        with self.assertRaisesRegex(Stop, "PENDING_REQUEST_CHANGED"):
            self.invoke()
        self.queue.assert_not_called()

    def test_wrong_verification_binding_stops(self):
        self.verification["semantic_snapshot_sha256"] = "1" * 64
        with self.assertRaisesRegex(Stop, "VERIFICATION_MISMATCH"):
            self.invoke()
        self.queue.assert_not_called()

    def test_archived_request_hash_mismatch_stops(self):
        self.successor["request_sha256"] = "1" * 64
        with self.assertRaisesRegex(Stop, "SUCCESSOR_MISMATCH"):
            self.invoke()
        self.queue.assert_not_called()

    def test_duplicate_child_does_not_queue(self):
        self.used = True
        self.invoke().assert_not_called()

    def test_legacy_phase0_does_not_queue(self):
        self.parent.pop("phase_continuation")
        self.invoke().assert_not_called()

    def test_spec_cannot_appear_on_other_operation_or_carry_gate_authority(self):
        spec = self.parent["phase_continuation"]
        validate_stage2_phase_continuation(OP_PHASE0, self.parent["request_id"], spec)
        with self.assertRaises(RemoteImplementationError):
            validate_stage2_phase_continuation(OP_STAGE2_CENSUS, self.parent["request_id"], spec)
        with self.assertRaises(RemoteImplementationError):
            validate_stage2_phase_continuation(OP_PHASE0, self.parent["request_id"],
                                               dict(spec, owner_gate_1=True))
        with self.assertRaises(RemoteImplementationError):
            validate_stage2_phase_continuation(OP_PHASE0, self.parent["request_id"],
                                               dict(spec, census_request_id=self.parent["request_id"]))


class QueueAfterRefreshTests(unittest.TestCase):
    def parent(self):
        spec = continuation_spec()
        spec["recommendation_map"]["sha256"] = "a" * 64
        return {
            "schema_version": 1,
            "kind": "REMOTE_IMPLEMENTATION_REQUEST",
            "request_id": "school-stage2-refresh-next",
            "school_key": "school",
            "operation": OP_STAGE2_CURRENT_MAIN_REFRESH,
            "target_branch": "data/school-onboarding",
            "target_sha": "1" * 40,
            "phase0_successor": {
                "path": ".remote-implementation/successors/school/phase0.json",
                "sha256": "2" * 64,
            },
            "integration_freeze_sha256": "3" * 64,
            "semantic_snapshot_sha256": "4" * 64,
            "phase_continuation": spec,
        }

    def test_queues_census_against_refreshed_target(self):
        parent = self.parent()
        successor = {
            "actual_published_target_sha": "5" * 40,
        }
        captured = {}

        def fake_verify(_head, ref, label):
            if label == "REFRESH_SUCCESSOR":
                return json.dumps(successor).encode()
            return b"payload"

        def fake_queue(request, **kwargs):
            captured["request"] = request
            return "queued"

        with patch.object(
            continuation, "_load_archived_request", return_value=(parent, b"{}")
        ), patch.object(
            continuation, "_verify_payload_ref", side_effect=fake_verify
        ), patch.object(
            continuation, "_queue_request", side_effect=fake_queue
        ):
            code = continuation.queue_after_refresh(
                live_main="6" * 40,
                control_head="7" * 40,
                state={"accepted_request_ids": [], "consumed_request_ids": [], "abandoned_request_ids": []},
                state_bytes=b"{}",
                last={
                    "request_id": parent["request_id"],
                    "successor_manifest_path": ".remote-implementation/successors/school/refresh.json",
                    "successor_manifest_sha256": "8" * 64,
                    "target_sha": "5" * 40,
                },
            )

        self.assertEqual(code, 0)
        request = captured["request"]
        self.assertEqual(request["operation"], OP_STAGE2_CENSUS)
        self.assertEqual(
            request["request_id"],
            parent["phase_continuation"]["census_request_id"],
        )
        self.assertEqual(request["target_sha"], "5" * 40)
        self.assertTrue(request["authority"]["stage2_census"])
        self.assertEqual(
            request["stage2_current_main_refresh_successor"]["sha256"],
            "8" * 64,
        )
        self.assertEqual(
            request["phase_continuation"],
            parent["phase_continuation"],
        )


class QueueAfterCensusTests(unittest.TestCase):
    def parent(self):
        spec = continuation_spec()
        spec["recommendation_map"]["sha256"] = "a" * 64
        return {
            "schema_version": 1,
            "kind": "REMOTE_IMPLEMENTATION_REQUEST",
            "request_id": spec["census_request_id"],
            "school_key": "school",
            "operation": OP_STAGE2_CENSUS,
            "target_branch": "data/school-onboarding",
            "target_sha": "5" * 40,
            "integration_freeze_sha256": "3" * 64,
            "semantic_snapshot_sha256": "4" * 64,
            "phase_continuation": spec,
        }

    def test_queues_proposal_only_after_exact_universe(self):
        parent = self.parent()
        captured = {}

        def fake_queue(request, **kwargs):
            captured["request"] = request
            return "queued"

        with patch.object(
            continuation, "_load_archived_request", return_value=(parent, b"{}")
        ), patch.object(
            continuation, "_verify_payload_ref", return_value=b"payload"
        ), patch.object(
            continuation, "_queue_request", side_effect=fake_queue
        ):
            code = continuation.queue_after_census(
                live_main="6" * 40,
                control_head="7" * 40,
                state={"accepted_request_ids": [], "consumed_request_ids": [], "abandoned_request_ids": []},
                state_bytes=b"{}",
                last={
                    "request_id": parent["request_id"],
                    "stage2_status": "CAPABILITY_CENSUS_READY",
                    "decision_universe_sha256": parent["phase_continuation"][
                        "expected_decision_universe_sha256"
                    ],
                    "checkpoint_manifest_path": ".remote-implementation/checkpoints/school/census/checkpoint-manifest.json",
                    "checkpoint_manifest_sha256": "8" * 64,
                },
            )

        self.assertEqual(code, 0)
        request = captured["request"]
        self.assertEqual(request["operation"], OP_STAGE2_PROPOSAL_REHEARSAL)
        self.assertEqual(
            request["request_id"],
            parent["phase_continuation"]["proposal_request_id"],
        )
        self.assertEqual(
            request["decision_universe_sha256"],
            parent["phase_continuation"]["expected_decision_universe_sha256"],
        )
        self.assertTrue(request["authority"]["stage2_proposal_rehearsal"])
        self.assertNotIn("phase_continuation", request)

    def test_changed_decision_universe_stops_chain(self):
        parent = self.parent()
        with patch.object(
            continuation, "_load_archived_request", return_value=(parent, b"{}")
        ):
            with self.assertRaisesRegex(Stop, "DECISION_UNIVERSE_CHANGED"):
                continuation.queue_after_census(
                    live_main="6" * 40,
                    control_head="7" * 40,
                    state={"accepted_request_ids": [], "consumed_request_ids": [], "abandoned_request_ids": []},
                    state_bytes=b"{}",
                    last={
                        "request_id": parent["request_id"],
                        "stage2_status": "CAPABILITY_CENSUS_READY",
                        "decision_universe_sha256": "e" * 64,
                        "checkpoint_manifest_path": ".remote-implementation/checkpoints/school/census/checkpoint-manifest.json",
                        "checkpoint_manifest_sha256": "8" * 64,
                    },
                )

    def test_blocked_census_stops_chain(self):
        parent = self.parent()
        with patch.object(
            continuation, "_load_archived_request", return_value=(parent, b"{}")
        ):
            with self.assertRaisesRegex(Stop, "CENSUS_NOT_READY"):
                continuation.queue_after_census(
                    live_main="6" * 40,
                    control_head="7" * 40,
                    state={"accepted_request_ids": [], "consumed_request_ids": [], "abandoned_request_ids": []},
                    state_bytes=b"{}",
                    last={
                        "request_id": parent["request_id"],
                        "stage2_status": "BLOCKED",
                        "decision_universe_sha256": parent["phase_continuation"][
                            "expected_decision_universe_sha256"
                        ],
                    },
                )


def post_gate1_spec():
    return {
        "kind": STAGE2_POST_GATE1_CONTINUATION_KIND,
        "preseal_request_id": "school-stage2-preseal-next",
        "seal_request_id": "school-stage2-seal-next",
        "apply_request_id": "school-stage2-apply-next",
    }


class PostGate1ContinuationValidationTests(unittest.TestCase):
    def test_fill_can_start_post_gate1_chain(self):
        validate_stage2_phase_continuation(
            OP_STAGE2_GATE1_FILL,
            "school-stage2-fill-approved",
            post_gate1_spec(),
        )

    def test_preseal_and_seal_must_carry_exact_child_identity(self):
        spec = post_gate1_spec()
        validate_stage2_phase_continuation(
            OP_STAGE2_PRESEAL_REHEARSAL,
            spec["preseal_request_id"],
            spec,
        )
        validate_stage2_phase_continuation(
            OP_STAGE2_GATE1_SEAL,
            spec["seal_request_id"],
            spec,
        )

    def test_post_gate1_chain_cannot_start_before_owner_gate(self):
        with self.assertRaisesRegex(
            RemoteImplementationError,
            "POST_GATE1_CONTINUATION_FORBIDDEN",
        ):
            validate_stage2_phase_continuation(
                OP_STAGE2_PROPOSAL_REHEARSAL,
                "school-stage2-proposal",
                post_gate1_spec(),
            )

    def test_apply_is_terminal_and_cannot_carry_continuation(self):
        with self.assertRaisesRegex(
            RemoteImplementationError,
            "POST_GATE1_CONTINUATION_FORBIDDEN",
        ):
            validate_stage2_phase_continuation(
                OP_STAGE2_SEALED_APPLY,
                "school-stage2-apply-next",
                post_gate1_spec(),
            )


def _post_gate_parent(operation, request_id):
    return {
        "schema_version": 1,
        "kind": "REMOTE_IMPLEMENTATION_REQUEST",
        "request_id": request_id,
        "school_key": "school",
        "operation": operation,
        "target_branch": "data/school-onboarding",
        "target_sha": "1" * 40,
        "phase_continuation": post_gate1_spec(),
    }


class QueueAfterGate1FillTests(unittest.TestCase):
    def test_fill_queues_preseal_from_fresh_checkpoint(self):
        parent = _post_gate_parent(
            OP_STAGE2_GATE1_FILL,
            "school-stage2-fill-approved",
        )
        manifest = {
            "kind": "REMOTE_IMPLEMENTATION_STAGE2_GATE1_FILL_CHECKPOINT",
            "request_id": parent["request_id"],
            "school_key": "school",
            "target_branch": parent["target_branch"],
            "target_sha": parent["target_sha"],
            "gate1_fill_status": "FILLED",
            "integration_freeze_sha256": "2" * 64,
            "semantic_snapshot_sha256": "3" * 64,
            "decision_universe_sha256": "4" * 64,
            "recommendation_map_sha256": "5" * 64,
            "approved_plan_hash_preview": "6" * 64,
            "filled_review_sha256": "7" * 64,
            "decision_id_set_sha256": "8" * 64,
        }
        captured = {}
        with patch.object(
            continuation, "_load_archived_request", return_value=(parent, b"{}")
        ), patch.object(
            continuation,
            "_checkpoint_manifest",
            return_value=(
                manifest,
                {"path": "fill.json", "sha256": "9" * 64},
            ),
        ), patch.object(
            continuation,
            "_verification_ref",
            return_value={"path": "fill-verification.json", "sha256": "a" * 64},
        ), patch.object(
            continuation,
            "_queue_request",
            side_effect=lambda request, **kwargs: captured.setdefault("request", request),
        ):
            continuation.queue_after_gate1_fill(
                live_main="b" * 40,
                control_head="c" * 40,
                state={},
                state_bytes=b"{}",
                last={"request_id": parent["request_id"]},
            )
        request = captured["request"]
        self.assertEqual(request["operation"], OP_STAGE2_PRESEAL_REHEARSAL)
        self.assertEqual(
            request["request_id"],
            parent["phase_continuation"]["preseal_request_id"],
        )
        self.assertTrue(request["authority"]["stage2_preseal_rehearsal"])
        self.assertEqual(request["phase_continuation"], parent["phase_continuation"])
        validate_request(request)


class QueueAfterPresealTests(unittest.TestCase):
    def test_ready_preseal_queues_seal(self):
        spec = post_gate1_spec()
        parent = _post_gate_parent(OP_STAGE2_PRESEAL_REHEARSAL, spec["preseal_request_id"])
        manifest = {
            "kind": "REMOTE_IMPLEMENTATION_STAGE2_PRESEAL_REHEARSAL_CHECKPOINT",
            "request_id": parent["request_id"],
            "school_key": "school",
            "target_branch": parent["target_branch"],
            "target_sha": parent["target_sha"],
            "preseal_status": "READY_TO_SEAL",
            "integration_freeze_sha256": "2" * 64,
            "semantic_snapshot_sha256": "3" * 64,
            "decision_universe_sha256": "4" * 64,
            "recommendation_map_sha256": "5" * 64,
            "approved_plan_hash_preview": "6" * 64,
            "filled_review_sha256": "7" * 64,
            "decision_id_set_sha256": "8" * 64,
            "owner_gate_1_approval_sha256": "9" * 64,
            "equivalence_sha256": "a" * 64,
        }
        captured = {}
        with patch.object(
            continuation, "_load_archived_request", return_value=(parent, b"{}")
        ), patch.object(
            continuation,
            "_checkpoint_manifest",
            return_value=(manifest, {"path": "preseal.json", "sha256": "b" * 64}),
        ), patch.object(
            continuation,
            "_verification_ref",
            return_value={"path": "preseal-verification.json", "sha256": "c" * 64},
        ), patch.object(
            continuation,
            "_queue_request",
            side_effect=lambda request, **kwargs: captured.setdefault("request", request),
        ):
            continuation.queue_after_preseal(
                live_main="d" * 40,
                control_head="e" * 40,
                state={},
                state_bytes=b"{}",
                last={"request_id": parent["request_id"]},
            )
        request = captured["request"]
        self.assertEqual(request["operation"], OP_STAGE2_GATE1_SEAL)
        self.assertTrue(request["authority"]["stage2_gate1_seal"])
        self.assertEqual(request["equivalence_sha256"], "a" * 64)
        validate_request(request)

    def test_blocked_preseal_stops_before_seal(self):
        spec = post_gate1_spec()
        parent = _post_gate_parent(OP_STAGE2_PRESEAL_REHEARSAL, spec["preseal_request_id"])
        manifest = {
            "kind": "REMOTE_IMPLEMENTATION_STAGE2_PRESEAL_REHEARSAL_CHECKPOINT",
            "preseal_status": "BLOCKED",
        }
        with patch.object(
            continuation, "_load_archived_request", return_value=(parent, b"{}")
        ), patch.object(
            continuation,
            "_checkpoint_manifest",
            return_value=(manifest, {"path": "preseal.json", "sha256": "b" * 64}),
        ):
            with self.assertRaisesRegex(Stop, "PRESEAL_NOT_READY"):
                continuation.queue_after_preseal(
                    live_main="d" * 40,
                    control_head="e" * 40,
                    state={},
                    state_bytes=b"{}",
                    last={"request_id": parent["request_id"]},
                )


class QueueAfterGate1SealTests(unittest.TestCase):
    def test_fresh_seal_queues_apply(self):
        spec = post_gate1_spec()
        parent = _post_gate_parent(OP_STAGE2_GATE1_SEAL, spec["seal_request_id"])
        manifest = {
            "kind": "REMOTE_IMPLEMENTATION_STAGE2_GATE1_SEAL_CHECKPOINT",
            "request_id": parent["request_id"],
            "school_key": "school",
            "target_branch": parent["target_branch"],
            "target_sha": parent["target_sha"],
            "seal_status": "SEALED",
            "approved_plan_hash": "2" * 64,
            "approved_plan_sha256": "3" * 64,
            "owner_gate_1_approval_sha256": "4" * 64,
            "integration_freeze_sha256": "5" * 64,
            "semantic_snapshot_sha256": "6" * 64,
            "decision_universe_sha256": "7" * 64,
            "recommendation_map_sha256": "8" * 64,
            "filled_review_sha256": "9" * 64,
            "decision_id_set_sha256": "a" * 64,
        }
        captured = {}
        with patch.object(
            continuation, "_load_archived_request", return_value=(parent, b"{}")
        ), patch.object(
            continuation,
            "_checkpoint_manifest",
            return_value=(manifest, {"path": "seal.json", "sha256": "b" * 64}),
        ), patch.object(
            continuation,
            "_verification_ref",
            return_value={"path": "seal-verification.json", "sha256": "c" * 64},
        ), patch.object(
            continuation,
            "_queue_request",
            side_effect=lambda request, **kwargs: captured.setdefault("request", request),
        ):
            continuation.queue_after_gate1_seal(
                live_main="d" * 40,
                control_head="e" * 40,
                state={},
                state_bytes=b"{}",
                last={"request_id": parent["request_id"]},
            )
        request = captured["request"]
        self.assertEqual(request["operation"], OP_STAGE2_SEALED_APPLY)
        self.assertEqual(request["request_id"], spec["apply_request_id"])
        self.assertTrue(request["authority"]["stage2_sealed_apply"])
        self.assertNotIn("phase_continuation", request)
        self.assertEqual(request["approved_plan_hash"], "2" * 64)
        validate_request(request)


if __name__ == "__main__":
    unittest.main()
