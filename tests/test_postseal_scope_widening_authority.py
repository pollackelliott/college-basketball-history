"""Post-seal widening request authority is distinct from rehearsal and release."""
import copy
import json
import unittest

from test_remote_implementation_scope_supersession import request, MAIN, PRED, TARGET, HASH
from postseal_scope_widening import digest
from postseal_scope_widening_authority import (
    validate_widening_request_binding, validate_widening_runtime_paths,
)
from remote_implementation_control import RemoteImplementationError, validate_request
from remote_implementation_io import Stop


def fixture():
    req = request()
    scope = {"kind":"REMOTE_IMPLEMENTATION_SCOPE_SUPERSESSION","schema_version":1,
             "execution_authorized":False,"school_key":req["school_key"],
             "target_sha":TARGET,"target_branch":req["target_branch"],
             "old_scope":"1970-71+","new_scope":"INCEPTION+",
             "history_start_season":"1955-1956","protected_main_sha":"d"*40,
             "release_hold_url":"test-hold-only",
             "excluded_source_game_ids":[],"drop_school_venue_keys":[],
             "expected_source_game_count_before":4,"expected_source_game_count_after":4,
             "control_checkpoint":{"commit_sha":PRED,"control_state_sha256":HASH},
             "target_metadata_expected":{
                "history_start_season":"1955-1956","history_scope_basis":"ALWAYS_TOP_LEVEL_FROM_INCEPTION",
                "history_scope_intervals":"","reference_top_level_scope":"INCEPTION+",
                "history_coverage_status":"COMPLETE_INSTITUTIONAL","history_scope_status":"OWNER_CONFIRMED",
                "publication_universe":"INCEPTION_THROUGH_PRESENT"}}
    for k in ("superseded_phase0_successor","superseded_successor",
              "superseded_successor_verification","superseded_integration_freeze_sha256",
              "superseded_semantic_snapshot_sha256","research_checkpoint"):
        scope[k] = copy.deepcopy(req[k])
    req["history_scope"].update(start_season="1955-1956",
        basis="ALWAYS_TOP_LEVEL_FROM_INCEPTION",intervals="")
    raw = (json.dumps(scope,sort_keys=True)+"\n").encode()
    h = digest(raw)
    req["scope_supersession_spec"]["sha256"] = h
    req["scope_supersession_authorization"]["spec_sha256"] = h
    req["postseal_scope_widening"] = {
        "kind":"POSTSEAL_SCOPE_WIDENING_V1", "live_execution_approved":True,
        "spec_sha256":h, "approved_runtime_main_sha":MAIN,
        "authorization_reference":"synthetic-test-only-not-an-execution-grant",
        "owner_scope_ruling":"INCEPTION+", "release_hold_url":"test-hold-only",
        "fresh_stage2_required":True}
    return req,raw


class WideningAuthorityTests(unittest.TestCase):
    def test_exact_binding(self):
        req,raw = fixture()
        self.assertEqual(validate_widening_request_binding(req,raw,MAIN)["new_scope"],"INCEPTION+")

    def test_tampered_spec(self):
        req,raw = fixture()
        with self.assertRaises(Stop):
            validate_widening_request_binding(req,raw+b" ",MAIN)

    def test_wrong_predecessor(self):
        req,raw = fixture()
        req["target_sha"] = "e"*40
        with self.assertRaises(Stop):
            validate_widening_request_binding(req,raw,MAIN)

    def test_wrong_control_predecessor(self):
        req,raw = fixture()
        req["previous_control_state_commit"] = "e"*40
        with self.assertRaises(Stop):
            validate_widening_request_binding(req,raw,MAIN)

    def test_wrong_runtime(self):
        req,raw = fixture()
        with self.assertRaises(Stop):
            validate_widening_request_binding(req,raw,"e"*40)

    def test_live_authority_absent_or_withheld(self):
        req,raw = fixture()
        req.pop("postseal_scope_widening")
        with self.assertRaises(Stop):
            validate_widening_request_binding(req,raw,MAIN)
        req,raw = fixture()
        req["postseal_scope_widening"]["live_execution_approved"] = False
        with self.assertRaises(RemoteImplementationError):
            validate_request(req)

    def test_hold_is_not_live_approval(self):
        req,_ = fixture()
        req["postseal_scope_widening"]["authorization_reference"] = "test-hold-only"
        with self.assertRaises(RemoteImplementationError):
            validate_request(req)

    def test_stale_gate_authority_rejected(self):
        for name in ("owner_gate_1","owner_gate_2","release","stage2_sealed_apply"):
            req,_ = fixture()
            req["authority"][name] = True
            with self.subTest(name=name), self.assertRaises(RemoteImplementationError):
                validate_request(req)

    def test_runtime_paths_no_historical_data(self):
        validate_widening_runtime_paths(["tools/example.py","tests/test_example.py","site/index.html"])
        for path in ("data/reference/programs.csv","schools/example-school/source-games.csv",
                     "site/data/teams/example-school.json"):
            with self.subTest(path=path),self.assertRaises(Stop):
                validate_widening_runtime_paths(["tools/example.py",path])
