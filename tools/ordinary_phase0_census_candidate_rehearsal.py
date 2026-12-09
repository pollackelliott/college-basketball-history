#!/usr/bin/env python3
"""Read-only candidate witness for the historical UTEP ordinary Phase 0 handoff.

Replay scheduling, not the Phase 0 mutation or a live census. The historical
request predates opt-in, so only in memory add the scheduling spec and rebind
the affected request/successor/control hashes. Compare the resulting ordinary
child against the actual next archived request. Never publish candidate state.
"""
import json
import subprocess
import sys
from pathlib import Path
from unittest.mock import patch

import remote_implementation_stage2_continuation as c
from remote_implementation_control import validate_request, validate_control_state

HISTORICAL = "b54d2cfd166dbfde0857b3600042c6e0b80d0a06"
ARCHIVE = "556308a30b2f3d0e8b3edf5d1833f72b5da8ae1d"
PARENT_ID = "utep-phase0-0001"
CHILD_ID = "utep-stage2-census-0001"


def main():
    repo = Path(sys.argv[1]).resolve()

    def git(*args):
        return subprocess.check_output(["git", "-C", str(repo), *args])

    def read(commit, path):
        return git("show", f"{commit}:{path}")

    def encode(value):
        return (json.dumps(value, sort_keys=True, indent=2) + "\n").encode()

    assert git("rev-parse", "HEAD").decode().strip() == ARCHIVE
    subprocess.check_call(["git", "-C", str(repo), "merge-base", "--is-ancestor",
                           HISTORICAL, ARCHIVE])
    state_path = c.STATE_PATH.as_posix()
    parent_path = c._archived_request_path(PARENT_ID)
    child_path = c._archived_request_path(CHILD_ID)
    original_state = read(HISTORICAL, state_path)
    state = json.loads(original_state)
    validate_control_state(state)
    last = state["last_operation"]
    assert state["lifecycle_state"] == "IDLE" and not state["recovery_required"]
    assert last["request_id"] == PARENT_ID
    assert last["fresh_runner_verification"] == "PASS"
    original_parent = read(HISTORICAL, parent_path)
    parent = json.loads(original_parent)
    assert json.loads(read(HISTORICAL, c.REQUEST_PATH.as_posix())) == parent
    assert "phase_continuation" not in parent
    successor_path = last["successor_manifest_path"]
    original_successor = read(HISTORICAL, successor_path)
    assert c.sha256_bytes(original_successor) == last["successor_manifest_sha256"]
    successor = json.loads(original_successor)
    assert successor["request_sha256"] == c.sha256_bytes(original_parent)
    child = json.loads(read(ARCHIVE, child_path))
    assert child["previous_control_state_commit"] == HISTORICAL
    assert child["previous_control_state_sha256"] == c.sha256_bytes(original_state)
    assert child["phase0_successor"] == {
        "path": successor_path, "sha256": last["successor_manifest_sha256"],
    }
    assert child["target_sha"] == last["target_sha"]
    assert child["expected_protected_main_sha"] == last["protected_main_sha"]

    # Synthetic scheduling opt-in only; immutable originals stay untouched.
    parent["phase_continuation"] = {
        "kind": c.PHASE0_CENSUS_CONTINUATION_KIND,
        "census_request_id": CHILD_ID,
    }
    nested = None
    if "--display-chain" in sys.argv[2:]:
        from ordinary_census_display_candidate_rehearsal import SPEC
        nested = SPEC
        parent["phase_continuation"]["display_continuation"] = nested
    validate_request(parent)
    parent_bytes = encode(parent)
    successor["request_sha256"] = c.sha256_bytes(parent_bytes)
    successor_bytes = encode(successor)
    last["successor_manifest_sha256"] = c.sha256_bytes(successor_bytes)
    state_bytes = encode(state)
    overlay = {
        parent_path: parent_bytes,
        c.REQUEST_PATH.as_posix(): parent_bytes,
        successor_path: successor_bytes,
        state_path: state_bytes,
    }

    def candidate_read(commit, path):
        assert commit == HISTORICAL
        return overlay[path] if path in overlay else read(commit, path)

    with patch.object(c, "git_show_bytes", side_effect=candidate_read), \
         patch.object(c, "git_show_json",
                      side_effect=lambda commit, path: json.loads(candidate_read(commit, path))), \
         patch.object(c, "remote_head", return_value=last["target_sha"]), \
         patch.object(c, "_queue_request") as queue:
        assert c.queue_after_phase0(
            live_main=last["protected_main_sha"], control_head=HISTORICAL,
            state=state, state_bytes=state_bytes, last=last,
        ) == 0
        queue.assert_called_once()
        generated = queue.call_args.args[0]
        validate_request(generated)
        for key, value in child.items():
            if key in {"creation_provenance", "previous_control_state_sha256",
                       "phase0_successor", "authority"}:
                continue
            assert generated[key] == value, key
        assert generated["phase0_successor"] == {
            "path": successor_path, "sha256": c.sha256_bytes(successor_bytes),
        }
        assert generated["previous_control_state_sha256"] == c.sha256_bytes(state_bytes)
        assert {k for k, v in generated["authority"].items() if v} == {"stage2_census"}
        assert {k for k, v in child["authority"].items() if v} == {"stage2_census"}
        if nested is None:
            assert "phase_continuation" not in generated
        else:
            assert generated["phase_continuation"] == nested
    assert not git("status", "--porcelain")
    print("UTEP_ARCHIVED_HANDOFF_SCHEDULING_EQUIVALENCE=PASS")
    print("SYNTHETIC_OPT_IN_ONLY=true LIVE_MUTATION=NONE LIVE_AUTHORITY=false")


if __name__ == "__main__":
    main()
