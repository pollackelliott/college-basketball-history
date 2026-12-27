import sys
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from ci_stage2_rehearsal_scope import (RESEARCH_PATHS, BOOTSTRAP_PATHS, PRESENTATION_BLOBS,
                                      route_for_paths, exact_scope, exact_presentation_blobs,
                                      exact_expansion_successor, EXPANSION_BASE,
                                      EXPANSION_WITNESS, EXPANSION_CONTROL, EXPANSION_IDS,
                                      EXPANSION_REPAIR_PATHS, EXPANSION_ROUTING_PATHS)


class ScopeTests(unittest.TestCase):

    def test_tulane_widening_exact_scope_rejects_mixed_paths_moved_refs_and_tampering(self):
        import hashlib
        import json
        import ci_stage2_rehearsal_scope as guard
        head = "a" * 40
        ref = "tooling/test"
        base, witness = guard.TULANE_WIDENING_BASE, guard.TULANE_WIDENING_WITNESS
        paths = guard.TULANE_WIDENING_BLOBS.keys() | guard.TULANE_WIDENING_ROUTING
        refs = {"refs/heads/main": base, "refs/heads/" + ref: head,
                "refs/heads/control/remote-implementation": guard.TULANE_WIDENING_CONTROL,
                "refs/heads/data/tulane-onboarding": guard.TULANE_WIDENING_TARGET}
        blobs = dict(guard.TULANE_WIDENING_BLOBS)
        control = {"current_sequence": 1150, "lifecycle_state": "IDLE",
                   "transaction_state": "COMPLETE", "recovery_required": False,
                   "last_operation": {"operation": "RELEASE_PREVIEW_VERIFY",
                                      "school_key": "tulane", "target_sha": guard.TULANE_WIDENING_TARGET,
                                      "pr_number": 862, "owner_gate_2_approved": False,
                                      "fresh_runner_verification": "PASS"}}
        control_raw = json.dumps(control).encode()
        control_hash = hashlib.sha256(control_raw).hexdigest()
        spec = {"school_key": "tulane", "protected_main_sha": base,
                "target_sha": guard.TULANE_WIDENING_TARGET, "target_branch": "data/tulane-onboarding",
                "control_checkpoint": {"sequence": 1150, "commit_sha": guard.TULANE_WIDENING_CONTROL,
                                       "control_state_sha256": control_hash},
                "execution_authorized": False, "new_scope": "INCEPTION+",
                "expected_source_game_count_after": 2730, "newly_eligible_source_game_count": 649,
                "excluded_source_game_ids": []}
        raw = json.dumps(spec).encode()
        replies = {"spec": raw, "control": control_raw}
        parent = [witness]
        def fake_git(repo, command, *args):
            if command == "rev-list":
                return " ".join([head, *parent]).encode()
            if command == "rev-parse":
                if args[0] == witness + "^{tree}":
                    return guard.TULANE_WIDENING_TREE.encode()
                return blobs[args[0].split(":", 1)[1]].encode()
            if command == "diff":
                selected = blobs if args[-1] == base + ".." + witness else guard.TULANE_WIDENING_ROUTING
                return b"\0".join(p.encode() for p in selected) + b"\0"
            if command == "ls-remote":
                return (refs[args[-1]] + " " + args[-1]).encode()
            if command == "fetch":
                return b""
            if command == "show":
                return replies["control" if args[0].endswith("control-state.json") else "spec"]
            raise AssertionError(command)
        with patch.object(guard, "git", side_effect=fake_git), \
                patch.object(guard, "TULANE_WIDENING_SPEC_SHA", hashlib.sha256(raw).hexdigest()), \
                patch.object(guard, "TULANE_WIDENING_CONTROL_SHA", control_hash):
            check = lambda: guard.exact_tulane_widening_scope(ROOT, base, head, paths, ref)
            self.assertTrue(check())
            self.assertFalse(guard.exact_tulane_widening_scope(ROOT, base, head, paths | {"tools/other.py"}, ref))
            self.assertFalse(guard.exact_tulane_widening_scope(ROOT, base, head, paths - {next(iter(paths))}, ref))
            self.assertFalse(guard.exact_tulane_widening_scope(ROOT, "b"*40, head, paths, ref))
            for key, value in list(refs.items()):
                refs[key] = "f"*40
                self.assertFalse(check(), key)
                refs[key] = value
            for key, value in list(blobs.items()):
                blobs[key] = "f"*40
                self.assertFalse(check(), key)
                blobs[key] = value
            for key, value in list(replies.items()):
                replies[key] = value + b" "
                self.assertFalse(check(), key)
                replies[key] = value
            parent[:] = ["f"*40]
            self.assertFalse(check())
        self.assertEqual(guard.route_for_paths(paths, "workflow_dispatch"), "REPLAY")

    def test_tulane_widening_proof_requires_fresh_exact_reports(self):
        import hashlib
        import json
        import ci_stage2_rehearsal_scope as guard
        head = "a"*40
        phase = {"runtime_sha": head, "authenticated_protected_main_sha": guard.TULANE_WIDENING_BASE,
                 "prepared_parent_sha": guard.TULANE_WIDENING_TARGET, "prepared_main_parent_sha": head,
                 "fresh_local_exact_replay": "PASS", "repository_validation": "PASS",
                 "source_count": 2730, "live_transaction": "NOT_EXECUTED", "prepared_tree_sha": "b"*40}
        plan = b"{}\n"
        mapping = b"{}\n"
        data = [
            {"status": "READ_ONLY_DERIVATION_PASS", "candidate_runtime_sha": head,
             "spec_sha256": guard.TULANE_WIDENING_SPEC_SHA, "predecessor_sha": guard.TULANE_WIDENING_TARGET,
             "source_game_count": 2730, "source_game_bytes_unchanged": True,
             "newly_eligible_count": 649, "mutation_authorized": False, "ref_mutation": "NONE",
             "phase0_rehearsal": phase},
            {"runtime_sha": head, "spec_sha256": guard.TULANE_WIDENING_SPEC_SHA,
             "target_sha": guard.TULANE_WIDENING_TARGET, "status": "READ_ONLY_PUBLICATION_PROJECTION_PASS",
             "full_generated_site_rebuild": "SEALED_DATA_SCOPE_PROJECTION_PASS",
             "desktop_mobile_grouping": "PASS", "title": "SINCE 1905-06",
             "full_site_projection": {"prior_tournament_flags": 19, "new_tournament_flags": []},
             "mutation_authorized": False},
            {"runtime_sha": head, "prepared_tree_sha": "b"*40, "census_status": "CAPABILITY_CENSUS_READY",
             "fresh_decision_count": 381, "tracked_mutation_proof": {"tracked_stage2_mutation": "NONE"},
             "fresh_plan_sha256": hashlib.sha256(plan).hexdigest(), "owner_gate1_authorized": False,
             "mutation_authorized": False},
            {"status": "TECHNICAL_CARRY_FORWARD_PROPOSAL_REHEARSAL_PASS",
             "candidate_map_sha256": hashlib.sha256(mapping).hexdigest(), "carried_decisions": 364,
             "new_review_dispositions": {"CONDITIONAL_NOT_APPLICABLE": 10, "PROPOSE_LEAVE_UNRESOLVED": 7},
             "owner_gate1_authorized": False, "mutation_authorized": False},
        ]
        payloads = [json.dumps(item).encode() for item in data] + [plan, mapping]
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            with self.assertRaises(OSError):
                guard.verify_tulane_widening_reports(root, head)
            for name, raw in zip(guard.WIDENING_PROOF_NAMES, payloads):
                (root / name).write_bytes(raw)
            self.assertEqual(len(guard.verify_tulane_widening_reports(root, head)), 6)
            with self.assertRaises(SystemExit):
                guard.verify_tulane_widening_reports(root, "f"*40)
            for name, raw in zip(guard.WIDENING_PROOF_NAMES, payloads):
                (root / name).write_bytes(b"{}")
                with self.assertRaises(KeyError if name in guard.WIDENING_PROOF_NAMES[:4] else SystemExit, msg=name):
                    guard.verify_tulane_widening_reports(root, head)
                (root / name).write_bytes(raw)


    def test_exact_preintegration_venue_coverage_route(self):
        import hashlib
        import json
        from ci_stage2_rehearsal_scope import (
            exact_preintegration_venue_coverage_scope, PREINTEGRATION_VENUE_COVERAGE_PATHS,
        )
        base, control, venue, blob = ("a"*40, "b"*40, "c"*40, "d"*40)
        path = ".remote-implementation/authority/venue.json"
        freeze = "e"*64
        raw = json.dumps({"school_key": "school", "expected_research_zip_sha256": freeze}).encode()
        state = {"lifecycle_state": "IDLE", "transaction_state": "COMPLETE", "recovery_required": False}
        intent = {"expected_protected_main_sha": base, "school_key": "school",
                  "research_freeze_sha256": freeze,
                  "owner_correction": {"authority_kind": "CONTROL_CENTER_OWNER_APPROVED_EXPANSION_IDENTITY_DISPOSITIONS_V1"}}
        body = "".join("EXPANSION_CANDIDATE_"+k+"="+v+"\n" for k,v in (
            ("CONTROL_SHA",control),("MAIN_SHA",base),("EXPECTED_IDS","NONE"),
            ("VENUE_COMMIT",venue),("VENUE_PATH",path),("VENUE_BLOB",blob),
            ("VENUE_SHA256",hashlib.sha256(raw).hexdigest())))
        def fake_git(repo, command, *args):
            if command == "ls-remote":
                return (control+" "+args[-1]).encode()
            if command == "fetch":
                return b""
            if command == "rev-parse":
                return blob.encode()
            if command == "show":
                if args[-1].endswith("control-state.json"):
                    return json.dumps(state).encode()
                if args[-1].endswith("expansion-startup.json"):
                    return json.dumps(intent).encode()
                return raw
            raise AssertionError(command)
        paths = PREINTEGRATION_VENUE_COVERAGE_PATHS
        with patch("ci_stage2_rehearsal_scope.git", side_effect=fake_git):
            self.assertTrue(exact_preintegration_venue_coverage_scope(ROOT,base,paths,body))
            for altered in (paths | {"tools/ingest_school.py"}, paths - {"tools/validate_data.py"}):
                self.assertFalse(exact_preintegration_venue_coverage_scope(ROOT,base,altered,body))
            for altered in ("", body+body, body.replace(base,"f"*40), body.replace(blob,"f"*40)):
                self.assertFalse(exact_preintegration_venue_coverage_scope(ROOT,base,paths,altered))
            state["lifecycle_state"] = "STAGE2"
            self.assertFalse(exact_preintegration_venue_coverage_scope(ROOT,base,paths,body))
            state["lifecycle_state"] = "IDLE"
            intent["owner_correction"] = {}
            self.assertFalse(exact_preintegration_venue_coverage_scope(ROOT,base,paths,body))

    def test_exact_tulsa_interim_scope_requires_witness_and_runs_regressions(self):
        from ci_stage2_rehearsal_scope import (
            exact_tulsa_interim_scope, TULSA_INTERIM_BASE, TULSA_INTERIM_BLOBS,
            TULSA_INTERIM_ROUTING, TULSA_INTERIM_PROOF, TULSA_INTERIM_PROOF_PATH,
            TULSA_INTERIM_PROOF_BLOB,
        )
        head = "a" * 40
        paths = TULSA_INTERIM_BLOBS.keys() | TULSA_INTERIM_ROUTING
        proof_spec = TULSA_INTERIM_PROOF + ":" + TULSA_INTERIM_PROOF_PATH
        blobs = {head + ":" + path: blob for path, blob in TULSA_INTERIM_BLOBS.items()}
        blobs[proof_spec] = TULSA_INTERIM_PROOF_BLOB

        def fake_git(repo, command, *args):
            if command == "fetch":
                self.assertEqual(args, ("--no-tags", "origin", TULSA_INTERIM_PROOF))
                return b""
            if command == "rev-parse":
                return blobs[args[0]].encode()
            raise AssertionError(command)

        with patch("ci_stage2_rehearsal_scope.git", side_effect=fake_git), \
                patch("ci_stage2_rehearsal_scope.subprocess.run") as replay:
            self.assertTrue(exact_tulsa_interim_scope(ROOT, TULSA_INTERIM_BASE, head, paths))
            replay.assert_called_once_with(
                ["python", str((ROOT / "tests/test_home_chronology_contract.py").resolve()), "-v"],
                cwd=ROOT, check=True)
            replay.reset_mock()
            for altered in (paths | {"tools/validate_data.py"},
                            paths - {"tests/test_home_chronology_contract.py"},
                            set(TULSA_INTERIM_ROUTING), set()):
                self.assertFalse(exact_tulsa_interim_scope(ROOT, TULSA_INTERIM_BASE, head, altered))
            self.assertFalse(exact_tulsa_interim_scope(ROOT, "b"*40, head, paths))
            for spec, correct in list(blobs.items()):
                blobs[spec] = "f"*40
                self.assertFalse(exact_tulsa_interim_scope(ROOT, TULSA_INTERIM_BASE, head, paths))
                blobs[spec] = correct
            replay.assert_not_called()
            replay.side_effect = subprocess.CalledProcessError(1, "regression")
            with self.assertRaises(subprocess.CalledProcessError):
                exact_tulsa_interim_scope(ROOT, TULSA_INTERIM_BASE, head, paths)
        with patch("ci_stage2_rehearsal_scope.git",
                   side_effect=subprocess.CalledProcessError(1, "git")):
            with self.assertRaises(subprocess.CalledProcessError):
                exact_tulsa_interim_scope(ROOT, TULSA_INTERIM_BASE, head, paths)
        self.assertEqual(route_for_paths(paths, "workflow_dispatch"), "REPLAY")

    def test_exact_research_transport_scope(self):
        self.assertEqual(route_for_paths(RESEARCH_PATHS, "pull_request"), "DISJOINT")
        self.assertEqual(route_for_paths(BOOTSTRAP_PATHS, "pull_request", bootstrap=True), "DISJOINT")
        self.assertEqual(route_for_paths(BOOTSTRAP_PATHS, "pull_request"), "REPLAY")
        self.assertEqual(route_for_paths(BOOTSTRAP_PATHS - {
            "tests/test_frozen_release_pr_revalidation_workflow.py"
        }, "pull_request", bootstrap=True), "REPLAY")
        self.assertEqual(route_for_paths(RESEARCH_PATHS | BOOTSTRAP_PATHS, "pull_request",
                                         bootstrap=True), "REPLAY")
        self.assertEqual(route_for_paths({".github/workflows/stage2-candidate-runtime-rehearsal.yml"},
                                         "pull_request", bootstrap=True), "REPLAY")

    def test_exact_postseal_presentation_only(self):
        paths = set(PRESENTATION_BLOBS)
        self.assertEqual(route_for_paths(paths, "pull_request"), "REPLAY")
        self.assertEqual(route_for_paths(paths, "pull_request", presentation_verified=True), "DISJOINT")
        for altered in (paths - {"site/index.html"},
                        paths - {"tests/test_rice_postseal_presentation.py"},
                        paths | {"data/canonical/games.csv"},
                        paths | RESEARCH_PATHS):
            self.assertEqual(route_for_paths(altered, "pull_request",
                                             presentation_verified=True), "REPLAY")
        self.assertEqual(route_for_paths(paths, "workflow_dispatch",
                                         presentation_verified=True), "REPLAY")
        head = "a" * 40
        def read_blob(repo, command, spec):
            self.assertEqual(command, "rev-parse")
            return (PRESENTATION_BLOBS[spec.split(":", 1)[1]] + "\n").encode()
        with patch("ci_stage2_rehearsal_scope.git", side_effect=read_blob):
            self.assertTrue(exact_presentation_blobs(ROOT, head))
        for wrong in (b"", b"0" * 40):
            with patch("ci_stage2_rehearsal_scope.git", return_value=wrong):
                self.assertFalse(exact_presentation_blobs(ROOT, head))

    def test_exact_expansion_startup_successor_only(self):
        paths = EXPANSION_REPAIR_PATHS | EXPANSION_ROUTING_PATHS
        head = "a" * 40
        body = ("EXPANSION_CANDIDATE_CONTROL_SHA=" + EXPANSION_CONTROL +
                "\nEXPANSION_CANDIDATE_EXPECTED_IDS=" + EXPANSION_IDS + "\n")
        ref = "refs/heads/control/remote-implementation"
        def read_git(repo, command, *args):
            if command == "rev-list":
                return (head + " " + EXPANSION_WITNESS).encode()
            if command == "diff":
                selected = (EXPANSION_REPAIR_PATHS if args[-1] ==
                            EXPANSION_BASE + ".." + EXPANSION_WITNESS else
                            EXPANSION_ROUTING_PATHS)
                return b"\0".join(p.encode() for p in sorted(selected)) + b"\0"
            if command == "ls-remote":
                return (EXPANSION_CONTROL + " " + ref).encode()
            raise AssertionError(command)
        with patch("ci_stage2_rehearsal_scope.git", side_effect=read_git):
            self.assertTrue(exact_expansion_successor(ROOT, EXPANSION_BASE, head, paths, body))
            for base, changed, bindings in (
                    ("b" * 40, paths, body),
                    (EXPANSION_BASE, paths | {"tools/onboarding_plan.py"}, body),
                    (EXPANSION_BASE, paths - {next(iter(EXPANSION_REPAIR_PATHS))}, body),
                    (EXPANSION_BASE, paths, ""),
                    (EXPANSION_BASE, paths, body + body),
                    (EXPANSION_BASE, paths, body.replace(EXPANSION_CONTROL, "b" * 40))):
                self.assertFalse(exact_expansion_successor(ROOT, base, head, changed, bindings))
        for wrong in (b"wrong parent", b"wrong scope", b"wrong control"):
            calls = [read_git(ROOT, "rev-list"), read_git(ROOT, "diff", EXPANSION_BASE + ".." + EXPANSION_WITNESS),
                     read_git(ROOT, "diff", EXPANSION_WITNESS + ".." + head),
                     read_git(ROOT, "ls-remote")]
            index = {b"wrong parent": 0, b"wrong scope": 2, b"wrong control": 3}[wrong]
            calls[index] = wrong
            with patch("ci_stage2_rehearsal_scope.git", side_effect=calls):
                self.assertFalse(exact_expansion_successor(ROOT, EXPANSION_BASE, head, paths, body))
        self.assertEqual(route_for_paths(paths, "pull_request"), "REPLAY")
        self.assertEqual(route_for_paths(paths, "pull_request", expansion_verified=True), "DISJOINT")
        self.assertEqual(route_for_paths(paths, "workflow_dispatch", expansion_verified=True), "REPLAY")
        self.assertEqual(route_for_paths(paths | {"tools/onboarding_plan.py"}, "pull_request",
                                         expansion_verified=True), "REPLAY")

    def test_exact_gonzaga_freeze_witness_only(self):
        from ci_stage2_rehearsal_scope import (
            exact_gonzaga_freeze_successor, GONZAGA_FREEZE_BASE, GONZAGA_FREEZE_WITNESS,
            GONZAGA_FREEZE_BLOBS, GONZAGA_FREEZE_ROUTING, GONZAGA_FREEZE_CONTROL,
            GONZAGA_FREEZE_PROOF_REF, GONZAGA_FREEZE_PROOF,
        )
        paths = GONZAGA_FREEZE_BLOBS.keys() | GONZAGA_FREEZE_ROUTING
        head = "a" * 40
        def read_git(repo, command, *args):
            if command == "rev-list":
                return (head + " " + GONZAGA_FREEZE_WITNESS).encode()
            if command == "diff":
                selected = (GONZAGA_FREEZE_BLOBS.keys() if args[-1] ==
                            GONZAGA_FREEZE_BASE + ".." + GONZAGA_FREEZE_WITNESS else
                            GONZAGA_FREEZE_ROUTING)
                return b"\0".join(p.encode() for p in sorted(selected)) + b"\0"
            if command == "rev-parse":
                return GONZAGA_FREEZE_BLOBS[args[0].split(":", 1)[1]].encode()
            if command == "ls-remote":
                ref = args[-1]
                sha = GONZAGA_FREEZE_PROOF if ref == GONZAGA_FREEZE_PROOF_REF else GONZAGA_FREEZE_CONTROL
                return (sha + " " + ref).encode()
            raise AssertionError(command)
        def check():
            return exact_gonzaga_freeze_successor(ROOT, GONZAGA_FREEZE_BASE, head, paths)
        with patch("ci_stage2_rehearsal_scope.git", side_effect=read_git):
            self.assertTrue(check())
            self.assertFalse(exact_gonzaga_freeze_successor(ROOT, "b" * 40, head, paths))
            for altered in (paths | {"tools/onboarding_plan.py"}, paths - {next(iter(GONZAGA_FREEZE_ROUTING))}):
                self.assertFalse(exact_gonzaga_freeze_successor(ROOT, GONZAGA_FREEZE_BASE, head, altered))
        for defect in ("parent", "witness_paths", "routing_paths", "blob", "control", "proof"):
            def altered_git(repo, command, *args):
                if ((defect == "parent" and command == "rev-list") or
                    (defect == "witness_paths" and command == "diff" and args[-1].endswith(GONZAGA_FREEZE_WITNESS)) or
                    (defect == "routing_paths" and command == "diff" and args[-1].endswith(head)) or
                    (defect == "blob" and command == "rev-parse") or
                    (defect == "control" and command == "ls-remote" and args[-1] == "refs/heads/control/remote-implementation") or
                    (defect == "proof" and command == "ls-remote" and args[-1] == GONZAGA_FREEZE_PROOF_REF)):
                    return b"changed"
                return read_git(repo, command, *args)
            with self.subTest(defect=defect), patch("ci_stage2_rehearsal_scope.git", side_effect=altered_git):
                self.assertFalse(check())
        self.assertEqual(route_for_paths(paths, "pull_request"), "REPLAY")
        self.assertEqual(route_for_paths(paths, "pull_request", gonzaga_freeze_verified=True), "DISJOINT")
        self.assertEqual(route_for_paths(paths, "workflow_dispatch", gonzaga_freeze_verified=True), "REPLAY")
        self.assertEqual(route_for_paths(paths | {"tools/onboarding_plan.py"}, "pull_request",
                                         gonzaga_freeze_verified=True), "REPLAY")

    def test_exact_stage7_independence_witness_only(self):
        from ci_stage2_rehearsal_scope import (
            exact_stage7_independence_successor, STAGE7_INDEPENDENCE_BASE,
            STAGE7_INDEPENDENCE_WITNESS, STAGE7_INDEPENDENCE_BLOBS,
            STAGE7_INDEPENDENCE_PROOF_REF, STAGE7_INDEPENDENCE_PROOF,
            STAGE7_INDEPENDENCE_REQUEST_REF, STAGE7_INDEPENDENCE_REQUEST,
            REMOTE_FREEZE_ROUTING,
        )
        paths = STAGE7_INDEPENDENCE_BLOBS.keys() | REMOTE_FREEZE_ROUTING
        head = "a" * 40
        def read_git(repo, command, *args):
            if command == "rev-list":
                child = args[-1]
                parent = STAGE7_INDEPENDENCE_WITNESS if child == head else STAGE7_INDEPENDENCE_BASE
                return (child + " " + parent).encode()
            if command == "diff":
                selected = (STAGE7_INDEPENDENCE_BLOBS.keys() if args[-1] ==
                            STAGE7_INDEPENDENCE_BASE + ".." + STAGE7_INDEPENDENCE_WITNESS
                            else REMOTE_FREEZE_ROUTING)
                return b"\0".join(p.encode() for p in sorted(selected)) + b"\0"
            if command == "rev-parse":
                return STAGE7_INDEPENDENCE_BLOBS[args[0].split(":", 1)[1]].encode()
            if command == "ls-remote":
                ref = args[-1]
                sha = {STAGE7_INDEPENDENCE_PROOF_REF: STAGE7_INDEPENDENCE_PROOF,
                       STAGE7_INDEPENDENCE_REQUEST_REF: STAGE7_INDEPENDENCE_REQUEST}[ref]
                return (sha + " " + ref).encode()
            raise AssertionError(command)
        def check():
            return exact_stage7_independence_successor(ROOT, STAGE7_INDEPENDENCE_BASE, head, paths)
        with patch("ci_stage2_rehearsal_scope.git", side_effect=read_git):
            self.assertTrue(check())
            self.assertFalse(exact_stage7_independence_successor(ROOT, "b"*40, head, paths))
            self.assertFalse(exact_stage7_independence_successor(
                ROOT, STAGE7_INDEPENDENCE_BASE, head, paths | {"tools/onboarding_plan.py"}))
        for defect in ("rev-list", "diff", "rev-parse", "ls-remote"):
            def altered(repo, command, *args):
                if command == defect:
                    return b"changed"
                return read_git(repo, command, *args)
            with self.subTest(defect=defect), patch("ci_stage2_rehearsal_scope.git", side_effect=altered):
                self.assertFalse(check())
        self.assertEqual(route_for_paths(paths, "pull_request"), "REPLAY")
        self.assertEqual(route_for_paths(paths, "pull_request", remote_freeze_verified=True), "DISJOINT")
        self.assertEqual(route_for_paths(paths, "workflow_dispatch", remote_freeze_verified=True), "REPLAY")
        self.assertEqual(route_for_paths(paths | {"tools/onboarding_plan.py"}, "pull_request",
                                         remote_freeze_verified=True), "REPLAY")

    def test_exact_remote_freeze_witness_only(self):
        from ci_stage2_rehearsal_scope import (
            exact_remote_freeze_successor, REMOTE_FREEZE_BASE, REMOTE_FREEZE_WITNESS,
            REMOTE_FREEZE_BLOBS, REMOTE_FREEZE_ROUTING, REMOTE_FREEZE_PROOF_REF,
            REMOTE_FREEZE_PROOF, REMOTE_FREEZE_REQUEST_REF, REMOTE_FREEZE_REQUEST,
        )
        paths = REMOTE_FREEZE_BLOBS.keys() | REMOTE_FREEZE_ROUTING
        head = "a" * 40
        def read_git(repo, command, *args):
            if command == "rev-list":
                child = args[-1]
                parent = REMOTE_FREEZE_WITNESS if child == head else REMOTE_FREEZE_BASE
                return (child + " " + parent).encode()
            if command == "diff":
                selected = (REMOTE_FREEZE_BLOBS.keys() if args[-1] ==
                            REMOTE_FREEZE_BASE + ".." + REMOTE_FREEZE_WITNESS else
                            REMOTE_FREEZE_ROUTING)
                return b"\0".join(p.encode() for p in sorted(selected)) + b"\0"
            if command == "rev-parse":
                return REMOTE_FREEZE_BLOBS[args[0].split(":", 1)[1]].encode()
            if command == "ls-remote":
                ref = args[-1]
                sha = {REMOTE_FREEZE_PROOF_REF: REMOTE_FREEZE_PROOF,
                       REMOTE_FREEZE_REQUEST_REF: REMOTE_FREEZE_REQUEST}[ref]
                return (sha + " " + ref).encode()
            raise AssertionError(command)
        def check():
            return exact_remote_freeze_successor(ROOT, REMOTE_FREEZE_BASE, head, paths)
        with patch("ci_stage2_rehearsal_scope.git", side_effect=read_git):
            self.assertTrue(check())
            self.assertFalse(exact_remote_freeze_successor(ROOT, "b"*40, head, paths))
            for altered in (paths | {"tools/onboarding_plan.py"},
                            paths - {next(iter(REMOTE_FREEZE_ROUTING))}):
                self.assertFalse(exact_remote_freeze_successor(ROOT, REMOTE_FREEZE_BASE, head, altered))
        for defect in ("parent", "witness_parent", "witness_paths", "routing_paths",
                       "blob", "proof", "request"):
            def altered_git(repo, command, *args):
                if ((defect == "parent" and command == "rev-list" and args[-1] == head) or
                    (defect == "witness_parent" and command == "rev-list" and args[-1] == REMOTE_FREEZE_WITNESS) or
                    (defect == "witness_paths" and command == "diff" and args[-1].endswith(REMOTE_FREEZE_WITNESS)) or
                    (defect == "routing_paths" and command == "diff" and args[-1].endswith(head)) or
                    (defect == "blob" and command == "rev-parse") or
                    (defect == "proof" and command == "ls-remote" and args[-1] == REMOTE_FREEZE_PROOF_REF) or
                    (defect == "request" and command == "ls-remote" and args[-1] == REMOTE_FREEZE_REQUEST_REF)):
                    return b"changed"
                return read_git(repo, command, *args)
            with self.subTest(defect=defect), patch("ci_stage2_rehearsal_scope.git", side_effect=altered_git):
                self.assertFalse(check())
        self.assertEqual(route_for_paths(paths, "pull_request"), "REPLAY")
        self.assertEqual(route_for_paths(paths, "pull_request", remote_freeze_verified=True), "DISJOINT")
        self.assertEqual(route_for_paths(paths, "workflow_dispatch", remote_freeze_verified=True), "REPLAY")
        self.assertEqual(route_for_paths(paths | {"tools/onboarding_plan.py"}, "pull_request",
                                         remote_freeze_verified=True), "REPLAY")

    def test_mixed_unknown_empty_and_explicit_dispatch_replay(self):
        for path in ("tools/onboarding_plan.py", "tools/remote_implementation_control.py",
                     "tools/research_stage5.py", "data/canonical/games.csv",
                     "tests/test_stage2_candidate_runtime_rehearsal.py",
                     ".github/workflows/remote-implementation.yml"):
            with self.subTest(path=path):
                self.assertEqual(route_for_paths(RESEARCH_PATHS | {path}, "pull_request"), "REPLAY")
        self.assertEqual(route_for_paths([], "pull_request"), "REPLAY")
        self.assertEqual(route_for_paths(RESEARCH_PATHS, "workflow_dispatch"), "REPLAY")

    def test_exact_git_scope_and_moved_authority(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            repo, remote = root / "candidate", root / "remote"
            def git(*args, cwd=root):
                return subprocess.check_output(["git", *args], cwd=cwd, stderr=subprocess.STDOUT,
                                               text=True).strip()
            git("init", "--bare", str(remote))
            git("init", "-b", "main", str(repo))
            git("config", "user.email", "fixture@example.invalid", cwd=repo)
            git("config", "user.name", "Fixture", cwd=repo)
            git("commit", "--allow-empty", "-m", "main", cwd=repo)
            base = git("rev-parse", "HEAD", cwd=repo)
            git("remote", "add", "origin", str(remote), cwd=repo)
            git("push", "origin", "main", cwd=repo)
            git("checkout", "-b", "tooling/research", cwd=repo)
            path = repo / "tools/research_stage4.py"
            path.parent.mkdir()
            path.write_text("# fixture\n")
            git("add", ".", cwd=repo)
            git("commit", "-m", "research", cwd=repo)
            head = git("rev-parse", "HEAD", cwd=repo)
            git("push", "origin", "tooling/research", cwd=repo)
            self.assertEqual(exact_scope(repo, base, head, "tooling/research", "pull_request"), "DISJOINT")
            git("push", "origin", "HEAD:main", cwd=repo)
            with self.assertRaisesRegex(SystemExit, "authority moved"):
                exact_scope(repo, base, head, "tooling/research", "pull_request")

    def test_existing_replay_stays_guarded_and_disjoint_route_rechecks(self):
        text = (ROOT / ".github/workflows/stage2-candidate-runtime-rehearsal.yml").read_text()
        section = text.split("      - name: Resolve exact PR-head", 1)[1].split(
            "      - name: Prove disjoint Research", 1)[0]
        self.assertEqual(section.count("steps.scope.outputs.route != 'DISJOINT'"), 20)
        self.assertIn("--require-disjoint", text)
        self.assertIn("github.event_name == 'workflow_dispatch'", section)
        self.assertIn("Test read-only Stage 1 applicability and existing candidate safety", text)

    def test_full_suite_and_transaction_share_runtime(self):
        text = (ROOT / ".github/workflows/opponent-identity-tooling-validation.yml").read_text()
        validation, rest = text.split("  rehearse-transaction:", 1)
        transaction, join = rest.split("  rehearse:", 1)
        self.assertNotIn("Run full repository test suite", validation)
        self.assertIn("Run full repository test suite on transaction runtime", transaction)
        self.assertIn("python -m unittest discover -s tests -v", transaction)
        self.assertIn("EXACT_TRANSACTION_RUNTIME_STABILITY=PASS", transaction)
        self.assertIn('"$ImageOS" "$ImageVersion" "$RUNNER_OS" "$RUNNER_ARCH" "$python_version"', transaction)
        for assertion in ('test "$VALIDATE_CANDIDATE" = "$TRANSACTION_CANDIDATE"',
                          'test "$TRANSACTION_BINDING" = "$FULL_SUITE_BINDING"',
                          'test "$TRANSACTION_BINDING" = "$FINAL_TRANSACTION_BINDING"',
                          'test "$VALIDATE_RESULT" = success',
                          'test "$TRANSACTION_RESULT" = success',
                          'test "$live_main" = "$VALIDATE_MAIN"'):
            self.assertIn(assertion, join)



class InheritedCardRouteTests(unittest.TestCase):
    def test_exact_route_requires_actual_proof_and_exact_paths(self):
        from ci_stage2_rehearsal_scope import INHERITED_CARD_REPAIR_PATHS
        paths = INHERITED_CARD_REPAIR_PATHS
        self.assertEqual(route_for_paths(paths, "pull_request"), "REPLAY")
        self.assertEqual(route_for_paths(paths, "pull_request", inherited_card_verified=True), "DISJOINT")
        self.assertEqual(route_for_paths(paths | {"tools/onboarding_plan.py"}, "pull_request",
                                        inherited_card_verified=True), "REPLAY")
        self.assertEqual(route_for_paths(paths - {"tools/inherited_card_projection.py"}, "pull_request",
                                        inherited_card_verified=True), "REPLAY")
        self.assertEqual(route_for_paths(paths, "workflow_dispatch",
                                        inherited_card_verified=True), "REPLAY")

class GonzagaInheritedCardRouteTests(unittest.TestCase):
    def test_exact_route_and_negative_scope(self):
        import ci_stage2_rehearsal_scope as guard
        paths = guard.GONZAGA_INHERITED_CARD_PATHS
        self.assertEqual(route_for_paths(paths, "pull_request"), "REPLAY")
        self.assertEqual(route_for_paths(paths, "pull_request", inherited_card_verified=True), "DISJOINT")
        for altered in (paths | {"tools/onboarding_plan.py"}, paths - {"tools/inherited_card_projection.py"}):
            self.assertEqual(route_for_paths(altered, "pull_request", inherited_card_verified=True), "REPLAY")
        self.assertEqual(route_for_paths(paths, "workflow_dispatch", inherited_card_verified=True), "REPLAY")
        self.assertFalse(guard.verify_inherited_card_candidate(ROOT, "0"*40, paths))


class FresnoReconciliationRouteTests(unittest.TestCase):
    def test_exact_witness_only_and_negative_bindings(self):
        import ci_stage2_rehearsal_scope as guard
        base = guard.FRESNO_RECONCILIATION_BASE
        witness = guard.FRESNO_RECONCILIATION_WITNESS
        head = "a" * 40
        paths = guard.FRESNO_RECONCILIATION_BLOBS.keys() | guard.FRESNO_RECONCILIATION_ROUTING
        body = (
            "EXPANSION_CANDIDATE_CONTROL_SHA=" + guard.FRESNO_RECONCILIATION_CONTROL +
            "\nEXPANSION_CANDIDATE_EXPECTED_IDS=" + guard.FRESNO_RECONCILIATION_IDS +
            "\nEXPANSION_CANDIDATE_EXPECTED_RESIDUAL_IDS=" + guard.FRESNO_RECONCILIATION_RESIDUAL_IDS + "\n"
        )
        def read_git(repo, command, *args):
            if command == "rev-list":
                return (head + " " + witness if args[-1] == head else witness + " " + base).encode()
            if command == "diff":
                selected = (guard.FRESNO_RECONCILIATION_BLOBS.keys() if args[-1] ==
                            base + ".." + witness else guard.FRESNO_RECONCILIATION_ROUTING)
                return b"\0".join(p.encode() for p in sorted(selected)) + b"\0"
            if command == "rev-parse":
                if args[-1] == witness + "^{tree}":
                    return guard.FRESNO_RECONCILIATION_TREE.encode()
                return guard.FRESNO_RECONCILIATION_BLOBS[args[-1].split(":", 1)[1]].encode()
            if command == "ls-remote":
                ref = args[-1]
                sha = (guard.FRESNO_RECONCILIATION_CONTROL if ref.endswith("remote-implementation")
                       else guard.FRESNO_RECONCILIATION_TARGET)
                return (sha + " " + ref).encode()
            raise AssertionError(command)
        with patch("ci_stage2_rehearsal_scope.git", side_effect=read_git):
            self.assertTrue(guard.exact_fresno_reconciliation_successor(ROOT, base, head, paths, body))
            for b, changed, bindings in (
                ("b" * 40, paths, body),
                (base, paths | {"data/canonical/games.csv"}, body),
                (base, paths - {"tools/rehearse_expansion_candidate_runtime.py"}, body),
                (base, paths, body + body),
                (base, paths, body.replace(guard.FRESNO_RECONCILIATION_CONTROL, "b" * 40)),
                (base, paths, body.replace(guard.FRESNO_RECONCILIATION_IDS, "CBBG-OTHER")),
                (base, paths, body.replace(guard.FRESNO_RECONCILIATION_RESIDUAL_IDS, "OTHER")),
            ):
                self.assertFalse(guard.exact_fresno_reconciliation_successor(ROOT, b, head, changed, bindings))
        for bad in ("rev-list", "diff", "rev-parse", "ls-remote"):
            def drift(repo, command, *args):
                return b"wrong" if command == bad else read_git(repo, command, *args)
            with patch("ci_stage2_rehearsal_scope.git", side_effect=drift):
                self.assertFalse(guard.exact_fresno_reconciliation_successor(ROOT, base, head, paths, body))
        self.assertEqual(route_for_paths(paths, "pull_request"), "REPLAY")
        self.assertEqual(route_for_paths(paths, "pull_request", fresno_reconciliation_verified=True), "DISJOINT")
        self.assertEqual(route_for_paths(paths, "workflow_dispatch", fresno_reconciliation_verified=True), "REPLAY")
        self.assertEqual(route_for_paths(paths | {"tools/onboarding_plan.py"}, "pull_request",
                                        fresno_reconciliation_verified=True), "REPLAY")


    def test_exact_gonzaga_startup_witness_and_negative_bindings(self):
        import ci_stage2_rehearsal_scope as guard
        base = guard.GONZAGA_STARTUP_BASE
        witness = guard.GONZAGA_STARTUP_WITNESS
        head = "a" * 40
        paths = guard.GONZAGA_STARTUP_BLOBS.keys() | guard.GONZAGA_STARTUP_ROUTING
        body = (
            "EXPANSION_CANDIDATE_CONTROL_SHA=" + guard.GONZAGA_STARTUP_CONTROL +
            "\nEXPANSION_CANDIDATE_MAIN_SHA=" + guard.GONZAGA_STARTUP_BASE +
            "\nEXPANSION_CANDIDATE_EXPECTED_IDS=" + guard.GONZAGA_STARTUP_IDS +
            "\nEXPANSION_CANDIDATE_EXPECTED_DISTINCT_IDS=" + guard.GONZAGA_STARTUP_DISTINCT_IDS + "\n"
        )
        def read_git(repo, command, *args):
            if command == "rev-list":
                return (head + " " + witness if args[-1] == head else witness + " " + base).encode()
            if command == "diff":
                selected = (guard.GONZAGA_STARTUP_BLOBS.keys() if args[-1] ==
                            base + ".." + witness else guard.GONZAGA_STARTUP_ROUTING)
                return b"\0".join(p.encode() for p in sorted(selected)) + b"\0"
            if command == "rev-parse":
                if args[-1] == witness + "^{tree}":
                    return guard.GONZAGA_STARTUP_TREE.encode()
                return guard.GONZAGA_STARTUP_BLOBS[args[-1].split(":", 1)[1]].encode()
            if command == "ls-remote":
                ref = args[-1]
                sha = (guard.GONZAGA_STARTUP_CONTROL if ref.endswith("remote-implementation")
                       else guard.GONZAGA_STARTUP_TARGET)
                return (sha + " " + ref).encode()
            raise AssertionError(command)
        with patch("ci_stage2_rehearsal_scope.git", side_effect=read_git):
            self.assertTrue(guard.exact_gonzaga_startup_successor(ROOT, base, head, paths, body))
            for b, changed, bindings in (
                ("b" * 40, paths, body),
                (base, paths | {"data/canonical/games.csv"}, body),
                (base, paths - {"tools/rehearse_expansion_candidate_runtime.py"}, body),
                (base, paths, body + body),
                (base, paths, body.replace(guard.GONZAGA_STARTUP_BASE, "b" * 40)),
                (base, paths, body.replace(guard.GONZAGA_STARTUP_CONTROL, "b" * 40)),
                (base, paths, body.replace(guard.GONZAGA_STARTUP_IDS, "CBBG-OTHER")),
                (base, paths, body.replace(guard.GONZAGA_STARTUP_DISTINCT_IDS, "OTHER")),
            ):
                self.assertFalse(guard.exact_gonzaga_startup_successor(ROOT, b, head, changed, bindings))
        for bad in ("rev-list", "diff", "rev-parse", "ls-remote"):
            def drift(repo, command, *args):
                return b"wrong" if command == bad else read_git(repo, command, *args)
            with patch("ci_stage2_rehearsal_scope.git", side_effect=drift):
                self.assertFalse(guard.exact_gonzaga_startup_successor(ROOT, base, head, paths, body))
        self.assertEqual(route_for_paths(paths, "pull_request"), "REPLAY")
        self.assertEqual(route_for_paths(paths, "pull_request", gonzaga_startup_verified=True), "DISJOINT")
        self.assertEqual(route_for_paths(paths, "workflow_dispatch", gonzaga_startup_verified=True), "REPLAY")
        self.assertEqual(route_for_paths(paths | {"tools/onboarding_plan.py"}, "pull_request",
                                        gonzaga_startup_verified=True), "REPLAY")


    def test_exact_wichita_documented_scope_requires_checkpoint_and_runs_rehearsal(self):
        import ci_stage2_rehearsal_scope as guard
        base = guard.WICHITA_DOCUMENTED_BASE
        head = "a" * 40
        paths = guard.WICHITA_DOCUMENTED_BLOBS.keys() | guard.WICHITA_DOCUMENTED_ROUTING

        def read_git(repo, command, *args):
            if command == "fetch":
                self.assertEqual(args, ("--no-tags", "origin", guard.WICHITA_DOCUMENTED_PROOF))
                return b""
            if command == "rev-parse":
                ref, path = args[-1].split(":", 1)
                if ref == guard.WICHITA_DOCUMENTED_PROOF:
                    self.assertEqual(path, guard.WICHITA_DOCUMENTED_PROOF_PATH)
                    return guard.WICHITA_DOCUMENTED_PROOF_BLOB.encode()
                self.assertEqual(ref, head)
                return guard.WICHITA_DOCUMENTED_BLOBS[path].encode()
            raise AssertionError(command)

        with patch("ci_stage2_rehearsal_scope.git", side_effect=read_git), \
                patch("ci_stage2_rehearsal_scope.subprocess.run") as run:
            self.assertTrue(guard.exact_wichita_documented_scope(ROOT, base, head, paths))
            run.assert_called_once_with(
                ["python", str((ROOT / "tests/test_home_chronology_contract.py").resolve()), "-v"],
                cwd=ROOT, check=True)
            run.reset_mock()
            for wrong_base, changed in (
                ("b" * 40, paths),
                (base, paths | {"data/canonical/games.csv"}),
                (base, paths - {"site/index.html"}),
                (base, paths - {"tests/test_home_chronology_contract.py"}),
            ):
                self.assertFalse(guard.exact_wichita_documented_scope(ROOT, wrong_base, head, changed))
            run.assert_not_called()
        for wrong in list(guard.WICHITA_DOCUMENTED_BLOBS) + [guard.WICHITA_DOCUMENTED_PROOF_PATH]:
            def drift(repo, command, *args):
                if command == "rev-parse" and args[-1].endswith(":" + wrong):
                    return b"wrong"
                return read_git(repo, command, *args)
            with patch("ci_stage2_rehearsal_scope.git", side_effect=drift), \
                    patch("ci_stage2_rehearsal_scope.subprocess.run") as run:
                self.assertFalse(guard.exact_wichita_documented_scope(ROOT, base, head, paths))
                run.assert_not_called()
        def unavailable(repo, command, *args):
            if command == "fetch":
                raise subprocess.CalledProcessError(1, "git fetch")
            return read_git(repo, command, *args)
        with patch("ci_stage2_rehearsal_scope.git", side_effect=unavailable), \
                patch("ci_stage2_rehearsal_scope.subprocess.run") as run:
            self.assertFalse(guard.exact_wichita_documented_scope(ROOT, base, head, paths))
            run.assert_not_called()
        with patch("ci_stage2_rehearsal_scope.git", side_effect=read_git), \
                patch("ci_stage2_rehearsal_scope.subprocess.run",
                      side_effect=subprocess.CalledProcessError(1, "candidate tests")):
            with self.assertRaises(subprocess.CalledProcessError):
                guard.exact_wichita_documented_scope(ROOT, base, head, paths)
        self.assertEqual(route_for_paths(paths, "pull_request"), "REPLAY")
        self.assertEqual(route_for_paths(paths, "workflow_dispatch"), "REPLAY")



class ResearchDeliveryScopeTests(unittest.TestCase):
    def test_exact_delivery_and_fail_closed_variants(self):
        import ci_stage2_rehearsal_scope as guard
        base = guard.RESEARCH_DELIVERY_BASE
        witness = guard.RESEARCH_DELIVERY_WITNESS
        head = "a" * 40
        paths = set(guard.RESEARCH_DELIVERY_BLOBS) | set(guard.RESEARCH_DELIVERY_ROUTING)

        def read_git(repo, *args):
            if args == ("rev-list", "--parents", "-n", "1", head):
                return (head + " " + witness).encode()
            if args == ("rev-list", "--parents", "-n", "1", witness):
                return (witness + " " + base).encode()
            if args == ("diff", "--no-renames", "--name-only", "-z", base + ".." + witness):
                return ("\0".join(sorted(guard.RESEARCH_DELIVERY_BLOBS)) + "\0").encode()
            if args == ("diff", "--no-renames", "--name-only", "-z", witness + ".." + head):
                return ("\0".join(sorted(guard.RESEARCH_DELIVERY_ROUTING)) + "\0").encode()
            if args[0] == "rev-parse" and args[1].startswith(head + ":"):
                return guard.RESEARCH_DELIVERY_BLOBS[args[1].split(":", 1)[1]].encode()
            raise AssertionError(args)

        with patch("ci_stage2_rehearsal_scope.git", side_effect=read_git), \
                patch("ci_stage2_rehearsal_scope.subprocess.run") as run:
            self.assertTrue(guard.exact_research_delivery_scope(ROOT, base, head, paths))
            self.assertEqual(run.call_count, 2)
            for b, p in (("b" * 40, paths), (base, paths | {"data/canonical/games.csv"}),
                         (base, paths - {next(iter(guard.RESEARCH_DELIVERY_BLOBS))})):
                self.assertFalse(guard.exact_research_delivery_scope(ROOT, b, head, p))
        for defect in ("parent", "routing", "blob"):
            def altered(repo, *args):
                if defect == "parent" and args == ("rev-list", "--parents", "-n", "1", head):
                    return b"wrong parent"
                if defect == "routing" and args == ("diff", "--no-renames", "--name-only", "-z", witness + ".." + head):
                    return b"unexpected.txt\0"
                if defect == "blob" and args[0] == "rev-parse":
                    return b"wrong blob"
                return read_git(repo, *args)
            with self.subTest(defect=defect), patch("ci_stage2_rehearsal_scope.git", side_effect=altered), \
                    patch("ci_stage2_rehearsal_scope.subprocess.run") as run:
                self.assertFalse(guard.exact_research_delivery_scope(ROOT, base, head, paths))
                run.assert_not_called()

    def test_regression_failure_is_not_disjoint(self):
        import ci_stage2_rehearsal_scope as guard
        base, witness, head = guard.RESEARCH_DELIVERY_BASE, guard.RESEARCH_DELIVERY_WITNESS, "a"*40
        paths = set(guard.RESEARCH_DELIVERY_BLOBS) | set(guard.RESEARCH_DELIVERY_ROUTING)
        def read_git(repo, *args):
            if args[0] == "rev-list":
                return ((head+" "+witness) if args[-1] == head else (witness+" "+base)).encode()
            if args[0] == "diff":
                return ("\0".join(sorted(guard.RESEARCH_DELIVERY_BLOBS if args[-1] == base+".."+witness else guard.RESEARCH_DELIVERY_ROUTING))+"\0").encode()
            return guard.RESEARCH_DELIVERY_BLOBS[args[1].split(":",1)[1]].encode()
        with patch("ci_stage2_rehearsal_scope.git", side_effect=read_git), \
                patch("ci_stage2_rehearsal_scope.subprocess.run", side_effect=subprocess.CalledProcessError(1, "regression")):
            with self.assertRaises(subprocess.CalledProcessError):
                guard.exact_research_delivery_scope(ROOT, base, head, paths)



class ResearchInstallationScopeTests(unittest.TestCase):
    def test_exact_witness_and_stable_control_only(self):
        import ci_stage2_rehearsal_scope as guard
        base, witness, head = guard.RESEARCH_INSTALLATION_BASE, guard.RESEARCH_INSTALLATION_WITNESS, "a"*40
        paths = set(guard.RESEARCH_DELIVERY_BLOBS) | set(guard.RESEARCH_DELIVERY_ROUTING)

        def read_git(repo, *args):
            if args[0] == "ls-remote":
                return (guard.RESEARCH_INSTALLATION_CONTROL + " " + guard.RESEARCH_INSTALLATION_CONTROL_REF).encode()
            if args[0] == "rev-list":
                return ((head + " " + witness) if args[-1] == head else
                        (witness + " 139e208f189e5966f371e8bf9283956c58a8a272 " + base)).encode()
            if args[0] == "diff":
                return ("\0".join(sorted(guard.RESEARCH_DELIVERY_ROUTING)) + "\0").encode()
            if args[0] == "rev-parse":
                if args[-1] == witness + "^{tree}":
                    return guard.RESEARCH_INSTALLATION_TREE.encode()
                return guard.RESEARCH_DELIVERY_BLOBS[args[-1].split(":", 1)[1]].encode()
            raise AssertionError(args)

        with patch("ci_stage2_rehearsal_scope.git", side_effect=read_git), \
                patch("ci_stage2_rehearsal_scope.subprocess.run") as run:
            self.assertTrue(guard.exact_research_installation_scope(ROOT, base, head, paths))
            self.assertEqual(run.call_count, 2)
            run.reset_mock()
            for wrong_base, changed in (("b"*40, paths),
                    (base, paths | {"data/canonical/games.csv"}),
                    (base, paths - {"tools/research_repair_certification.py"})):
                self.assertFalse(guard.exact_research_installation_scope(ROOT, wrong_base, head, changed))
            run.assert_not_called()
        for defect in ("ls-remote", "rev-list", "diff", "tree", "blob"):
            def drift(repo, *args):
                if (args[0] == defect or
                        (defect == "tree" and args[-1] == witness + "^{tree}") or
                        (defect == "blob" and args[0] == "rev-parse" and args[-1].startswith(head + ":"))):
                    return b"wrong"
                return read_git(repo, *args)
            with self.subTest(defect=defect), patch("ci_stage2_rehearsal_scope.git", side_effect=drift), \
                    patch("ci_stage2_rehearsal_scope.subprocess.run") as run:
                self.assertFalse(guard.exact_research_installation_scope(ROOT, base, head, paths))
                run.assert_not_called()
        with patch("ci_stage2_rehearsal_scope.git", side_effect=read_git), \
                patch("ci_stage2_rehearsal_scope.subprocess.run",
                      side_effect=subprocess.CalledProcessError(1, "regression")):
            with self.assertRaises(subprocess.CalledProcessError):
                guard.exact_research_installation_scope(ROOT, base, head, paths)
        calls = 0
        def moved_control(repo, *args):
            nonlocal calls
            if args[0] == "ls-remote":
                calls += 1
                if calls == 2:
                    return b"moved"
            return read_git(repo, *args)
        with patch("ci_stage2_rehearsal_scope.git", side_effect=moved_control), \
                patch("ci_stage2_rehearsal_scope.subprocess.run"):
            with self.assertRaises(SystemExit):
                guard.exact_research_installation_scope(ROOT, base, head, paths)
        self.assertEqual(route_for_paths(paths, "workflow_dispatch"), "REPLAY")


    def test_exact_approved_card_scope_repeats_renderer_and_release_proof(self):
        import ci_stage2_rehearsal_scope as guard
        base, witness, head = guard.APPROVED_CARD_BASE, guard.APPROVED_CARD_WITNESS, "a" * 40
        paths = guard.APPROVED_CARD_PATHS | guard.APPROVED_CARD_ROUTING
        def read_git(repo, *args):
            if args[0] == "ls-remote":
                return (guard.APPROVED_CARD_CONTROL + " " + guard.APPROVED_CARD_CONTROL_REF).encode()
            if args[0] == "rev-list":
                values = ([head, witness] if args[-1] == head else
                          [witness, guard.APPROVED_CARD_ORIGINAL, base])
                return " ".join(values).encode()
            if args[0] == "rev-parse":
                if args[-1] == witness + "^{tree}":
                    return guard.APPROVED_CARD_TREE.encode()
                return args[-1].split(":", 1)[1].encode()
            if args[0] == "diff":
                selected = guard.APPROVED_CARD_PATHS if args[-1] == base + ".." + witness else guard.APPROVED_CARD_ROUTING
                return b"\0".join(p.encode() for p in selected) + b"\0"
            raise AssertionError(args)
        with patch.object(guard, "git", side_effect=read_git), \
                patch.object(guard.shutil, "which", return_value="/usr/bin/node"), \
                patch.object(guard.subprocess, "run") as run:
            self.assertTrue(guard.exact_approved_card_scope(ROOT, base, head, paths))
            self.assertEqual(run.call_count, 4)
            run.reset_mock()
            self.assertFalse(guard.exact_approved_card_scope(ROOT, "b"*40, head, paths))
            self.assertFalse(guard.exact_approved_card_scope(ROOT, base, head, paths | {"site/index.html"}))
            run.assert_not_called()
        for defect in ("ls-remote", "rev-list", "tree", "blob", "diff"):
            def drift(repo, *args):
                if (args[0] == defect or
                        (defect == "tree" and args[-1] == witness + "^{tree}") or
                        (defect == "blob" and args[0] == "rev-parse" and args[-1].startswith(head + ":"))):
                    return b"wrong"
                return read_git(repo, *args)
            with self.subTest(defect=defect), patch.object(guard, "git", side_effect=drift), \
                    patch.object(guard.subprocess, "run") as run:
                self.assertFalse(guard.exact_approved_card_scope(ROOT, base, head, paths))
                run.assert_not_called()
        with patch.object(guard, "git", side_effect=read_git), \
                patch.object(guard.shutil, "which", return_value="/usr/bin/node"), \
                patch.object(guard.subprocess, "run", side_effect=subprocess.CalledProcessError(1, "regression")):
            with self.assertRaises(subprocess.CalledProcessError):
                guard.exact_approved_card_scope(ROOT, base, head, paths)
        self.assertEqual(route_for_paths(paths, "workflow_dispatch"), "REPLAY")



if __name__ == "__main__":
    unittest.main()
