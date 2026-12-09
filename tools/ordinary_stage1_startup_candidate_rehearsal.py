#!/usr/bin/env python3
"""Read-only archived UTEP Stage 1 -> Phase 0 scheduling witness.

The later explicit UTEP scope is supplied as a synthetic upfront opt-in.
This proves scheduling equivalence, not permission to replay a live mutation.
"""
import json
import subprocess
import sys
from pathlib import Path
from unittest.mock import patch

import remote_implementation_stage2_continuation as c
from remote_implementation_control import validate_request, validate_control_state

HISTORICAL = "22e8d72421ae1d901b6b21c06daebac8ad8cc512"
ARCHIVE = "556308a30b2f3d0e8b3edf5d1833f72b5da8ae1d"
PARENT_ID = "utep-stage1-0002"
CHILD_ID = "utep-phase0-0001"
CENSUS_ID = "utep-stage2-census-0001"


def main():
    repo = Path(sys.argv[1]).resolve()

    def git(*args):
        return subprocess.check_output(["git", "-C", str(repo), *args])

    def read(commit, path):
        return git("show", f"{commit}:{path}")

    def encode(doc):
        return (json.dumps(doc, sort_keys=True, indent=2) + "\n").encode()

    assert git("rev-parse", "HEAD").decode().strip() == ARCHIVE
    subprocess.check_call(["git", "-C", str(repo), "merge-base", "--is-ancestor",
                           HISTORICAL, ARCHIVE])
    state_path = c.STATE_PATH.as_posix()
    parent_path = c._archived_request_path(PARENT_ID)
    original_state = read(HISTORICAL, state_path)
    state = json.loads(original_state)
    validate_control_state(state)
    last = state["last_operation"]
    assert last["request_id"] == PARENT_ID and last["stage1_status"] == "PASS"
    original_parent = read(HISTORICAL, parent_path)
    parent = json.loads(original_parent)
    assert json.loads(read(HISTORICAL, c.REQUEST_PATH.as_posix())) == parent
    assert "phase_continuation" not in parent
    manifest_path = last["checkpoint_manifest_path"]
    directory = str(Path(manifest_path).parent)
    original_manifest = read(HISTORICAL, manifest_path)
    assert c.sha256_bytes(original_manifest) == last["checkpoint_manifest_sha256"]
    manifest = json.loads(original_manifest)
    assert manifest["stage1_status"] == "PASS" and manifest["stage1_blocker_count"] == 0
    for name, digest in manifest["sidecars"].items():
        assert c.sha256_bytes(read(HISTORICAL, directory + "/" + name)) == digest
    assert read(HISTORICAL, directory + "/request.json") == original_parent
    child = json.loads(read(ARCHIVE, c._archived_request_path(CHILD_ID)))
    assert child["previous_control_state_commit"] == HISTORICAL
    assert child["previous_control_state_sha256"] == c.sha256_bytes(original_state)
    assert child["stage1_checkpoint"] == {"path": manifest_path,
                                          "sha256": last["checkpoint_manifest_sha256"]}
    assert child["research_checkpoint"] == parent["research_checkpoint"]

    parent["phase_continuation"] = {
        "kind": c.ORDINARY_STARTUP_CONTINUATION_KIND,
        "phase0_request_id": CHILD_ID,
        "census_request_id": CENSUS_ID,
        "history_scope": child["history_scope"],
    }
    nested = None
    if "--display-chain" in sys.argv[2:]:
        from ordinary_census_display_candidate_rehearsal import SPEC
        nested = SPEC
        parent["phase_continuation"]["display_continuation"] = nested
    validate_request(parent)
    parent_bytes = encode(parent)
    manifest["sidecars"]["request.json"] = c.sha256_bytes(parent_bytes)
    manifest_bytes = encode(manifest)
    last["checkpoint_manifest_sha256"] = c.sha256_bytes(manifest_bytes)
    state_bytes = encode(state)
    overlay = {
        parent_path: parent_bytes,
        directory + "/request.json": parent_bytes,
        c.REQUEST_PATH.as_posix(): parent_bytes,
        manifest_path: manifest_bytes,
        state_path: state_bytes,
    }

    def candidate_read(commit, path):
        assert commit == HISTORICAL
        return overlay[path] if path in overlay else read(commit, path)

    with patch.object(c, "git_show_bytes", side_effect=candidate_read), \
         patch.object(c, "git_show_json",
                      side_effect=lambda commit, path: json.loads(candidate_read(commit, path))), \
         patch.object(c, "remote_head", return_value=None), \
         patch.object(c, "_queue_request") as queue:
        assert c.queue_after_stage1(
            live_main=last["protected_main_sha"], control_head=HISTORICAL,
            state=state, state_bytes=state_bytes, last=last,
        ) == 0
        queue.assert_called_once()
        generated = queue.call_args.args[0]
        validate_request(generated)
        for key, value in child.items():
            if key in {"creation_provenance", "previous_control_state_sha256",
                       "stage1_checkpoint", "authority"}:
                continue
            assert generated[key] == value, key
        assert generated["stage1_checkpoint"] == {
            "path": manifest_path, "sha256": c.sha256_bytes(manifest_bytes)}
        assert generated["previous_control_state_sha256"] == c.sha256_bytes(state_bytes)
        assert {k for k, v in generated["authority"].items() if v} == {"phase0"}
        assert {k for k, v in child["authority"].items() if v} == {"phase0"}
        expected_spec = {"kind": c.PHASE0_CENSUS_CONTINUATION_KIND, "census_request_id": CENSUS_ID}
        if nested is not None:
            expected_spec["display_continuation"] = nested
        assert generated["phase_continuation"] == expected_spec
    assert not git("status", "--porcelain")
    print("UTEP_ARCHIVED_STAGE1_STARTUP_SCHEDULING_EQUIVALENCE=PASS")
    print("SYNTHETIC_UPFRONT_SCOPE=true LIVE_MUTATION=NONE LIVE_AUTHORITY=false")


if __name__ == "__main__":
    main()
