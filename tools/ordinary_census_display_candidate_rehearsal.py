#!/usr/bin/env python3
"""Read-only scheduling rehearsal from the accepted UTEP census and display checkpoints."""
import copy
import json
import subprocess
import sys
from pathlib import Path
from unittest.mock import patch

import remote_implementation_stage2_continuation as c
import remote_implementation_stage2_opponent_display as display
from remote_implementation_control import validate_request, validate_stage2_phase_continuation
from remote_implementation_io import Stop

CONTROL = "556308a30b2f3d0e8b3edf5d1833f72b5da8ae1d"
CENSUS = "b7f15f8e0047faaabb0fb7017b9224c30517ed36"
REPAIR = "a5cef3ee96e6231288271effbbcad5a5f87873ae"
INITIAL_ID = "utep-stage2-census-0001"
DISPLAY_ID = "utep-stage2-display-0001"
RECENSUS_ID = "utep-ordinary-recensus-candidate-0001"
SPEC = {"kind": c.DISPLAY_CENSUS_CONTINUATION_KIND,
        "initial_census_request_id": INITIAL_ID,
        "display_request_id": DISPLAY_ID, "recensus_request_id": RECENSUS_ID}


def encode(obj):
    return (json.dumps(obj, sort_keys=True, indent=2) + "\n").encode()


def main():
    repo = Path(sys.argv[1]).resolve()
    def git(*args):
        return subprocess.check_output(["git", "-C", str(repo), *args])
    assert git("rev-parse", "HEAD").decode().strip() == CONTROL
    for commit in (CENSUS, REPAIR):
        subprocess.run(["git", "-C", str(repo), "merge-base", "--is-ancestor",
                        commit, CONTROL], check=True)

    def original(commit, path):
        return git("show", f"{commit}:{path}")

    def load(commit, path):
        return json.loads(original(commit, path))

    initial_path = c._archived_request_path(INITIAL_ID)
    repair_path = c._archived_request_path(DISPLAY_ID)
    initial = load(CENSUS, initial_path)
    repair = load(REPAIR, repair_path)
    assert initial == load(CENSUS, c.REQUEST_PATH.as_posix())
    assert repair == load(REPAIR, c.REQUEST_PATH.as_posix())
    initial["phase_continuation"] = SPEC
    repair["phase_continuation"] = SPEC
    validate_request(initial)
    validate_request(repair)
    for operation, request_id in ((c.OP_STAGE2_CENSUS, INITIAL_ID),
                                  (c.OP_STAGE2_OPPONENT_DISPLAY_NORMALIZE, DISPLAY_ID)):
        validate_stage2_phase_continuation(operation, request_id, SPEC)

    def exercise(commit, parent, *, alter=None, expected=None):
        state = load(commit, c.STATE_PATH.as_posix())
        last = state["last_operation"]
        overrides = {initial_path: encode(initial),
                     c._archived_request_path(parent["request_id"]): encode(parent),
                     c.REQUEST_PATH.as_posix(): encode(parent)}
        if commit == REPAIR:
            path = last["successor_manifest_path"]
            successor = load(commit, path)
            # Only the synthetic opt-in changes the archived request binding.
            assert successor["request_sha256"] == c.sha256_bytes(original(commit, repair_path))
            successor["request_sha256"] = c.sha256_bytes(encode(parent))
            overrides[path] = encode(successor)
            last["successor_manifest_sha256"] = c.sha256_bytes(overrides[path])
        if alter:
            alter(state, last, overrides)
        def show(commit_arg, path, **kwargs):
            assert commit_arg == commit
            return overrides[path] if path in overrides else original(commit, path)
        calls = []
        def capture(request, **kwargs):
            validate_request(request)
            calls.append(request)
        with patch.object(c, "git_show_bytes", side_effect=show), \
             patch.object(c, "git_show_json", side_effect=lambda k,p: json.loads(show(k,p))), \
             patch.object(display, "git_show_bytes", side_effect=show), \
             patch.object(c, "remote_head", return_value=last["target_sha"]), \
             patch.object(c, "_queue_request", side_effect=capture):
            fn = c.queue_after_census if commit == CENSUS else c.queue_after_display
            try:
                fn(live_main=last["protected_main_sha"], control_head=commit,
                   state=state, state_bytes=encode(state), last=last)
            except Stop:
                if expected != "STOP":
                    raise
                assert not calls
                return
        if expected == "STOP":
            raise AssertionError("expected STOP")
        if expected is None:
            assert not calls
            return
        assert len(calls) == 1
        child = calls[0]
        assert child["operation"] == expected
        assert child["target_sha"] == last["target_sha"]
        assert child["previous_control_state_commit"] == commit
        assert child["previous_control_state_sha256"] == c.sha256_bytes(encode(state))
        enabled = {k for k,v in child["authority"].items() if v}
        if commit == CENSUS:
            assert enabled == {"stage2_opponent_display_normalize"}
            for key in ("request_id", "target_branch", "target_sha",
                        "integration_freeze_sha256", "semantic_snapshot_sha256",
                        "stage2_census_checkpoint"):
                assert child[key] == repair[key], key
            assert child["phase_continuation"] == SPEC
        else:
            assert enabled == {"stage2_census"}
            assert child["request_id"] == RECENSUS_ID
            assert child["phase0_successor"] == initial["phase0_successor"]
            assert child["stage2_opponent_display_successor"]["sha256"] == last["successor_manifest_sha256"]
            assert "phase_continuation" not in child
        assert "recommendation_map" not in child

    exercise(CENSUS, initial, expected=c.OP_STAGE2_OPPONENT_DISPLAY_NORMALIZE)
    exercise(REPAIR, repair, expected=c.OP_STAGE2_CENSUS)
    exercise(CENSUS, initial, alter=lambda s,l,o: l.update(stage2_status="CAPABILITY_CENSUS_READY"))
    exercise(CENSUS, initial, alter=lambda s,l,o: l.update(remote_stage2_census_equivalence="PENDING"), expected="STOP")
    exercise(REPAIR, repair, alter=lambda s,l,o: l.update(remote_stage2_opponent_display_equivalence="PENDING"), expected="STOP")
    exercise(REPAIR, repair, alter=lambda s,l,o: s.update(recovery_required=True), expected="STOP")
    exercise(CENSUS, initial, alter=lambda s,l,o: l.update(checkpoint_manifest_sha256="0"*64), expected="STOP")
    exercise(REPAIR, repair, alter=lambda s,l,o: l.update(successor_manifest_sha256="0"*64), expected="STOP")
    exercise(CENSUS, initial, alter=lambda s,l,o: o.update({c.REQUEST_PATH.as_posix(): b"{}"}), expected="STOP")
    # Rebind synthetic manifest/status solely to exercise the eligibility gate.
    def mixed_blocker(state,last,overrides):
        path = last["checkpoint_manifest_path"]
        manifest = load(CENSUS,path)
        status_path = str(Path(path).parent / "implementation-stage2-status.json")
        status = load(CENSUS,status_path)
        status["blockers"][0] = "non-display historical blocker"
        overrides[status_path] = encode(status)
        manifest["artifact_sha256"]["implementation-stage2-status.json"] = c.sha256_bytes(overrides[status_path])
        overrides[path] = encode(manifest)
        last["checkpoint_manifest_sha256"] = c.sha256_bytes(overrides[path])
    exercise(CENSUS, initial, alter=mixed_blocker)
    def warning(state,last,overrides):
        path = last["checkpoint_manifest_path"]
        manifest = load(CENSUS,path)
        manifest["preflight"]["warning_count"] = 1
        overrides[path] = encode(manifest)
        last["checkpoint_manifest_sha256"] = c.sha256_bytes(overrides[path])
    exercise(CENSUS, initial, alter=warning)
    assert not git("status", "--porcelain")
    print("UTEP_ARCHIVED_DISPLAY_RECENSUS_SCHEDULING_EQUIVALENCE=PASS")
    print("SYNTHETIC_OPT_IN_ONLY=true LIVE_MUTATION=NONE LIVE_AUTHORITY=false")


if __name__ == "__main__":
    main()
