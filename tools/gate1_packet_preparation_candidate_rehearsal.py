#!/usr/bin/env python3
"""Read-only UTEP census and exact archived recommendation-map packet witness."""
import json
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import gate1_packet_preparation as prep

CONTROL = "556308a30b2f3d0e8b3edf5d1833f72b5da8ae1d"
CENSUS = "cc2c00930ee87db04e3401cbe9cc080c3a5f6a20"
PROPOSAL = ".remote-implementation/checkpoints/utep/utep-stage2-proposal-0003"
FILL = ".remote-implementation/checkpoints/utep/utep-stage2-gate1-fill-0001"


def main():
    repo = Path(sys.argv[1]).resolve()
    def git(*args):
        return subprocess.check_output(["git", "-C", str(repo), *args])
    assert git("rev-parse", "HEAD").decode().strip() == CONTROL
    subprocess.run(["git", "-C", str(repo), "merge-base", "--is-ancestor",
                    CENSUS, CONTROL], check=True)
    def read(path):
        return git("show", f"{CONTROL}:{path}")

    manifest, artifacts, provenance = prep.read_verified_census(repo, CENSUS, archive_only=True)
    worklist = prep.prepare_packet(manifest, artifacts, provenance)
    original = prep.unique_json(artifacts["plan.json"])
    rows = [item for group in worklist["groups"] for item in group["decisions"]]
    assert worklist["decision_count"] == len(rows) == 244
    assert {r["decision_id"]: r["original_plan_decision"] for r in rows} == {
        row["decision_id"]: row for row in original["decisions"]}
    assert worklist["status"] == "RESEARCH_WORKLIST" and worklist["owner_approval"] is False
    assert worklist["identity_cardinality_constraints"] == original["identity_cardinality_constraints"]
    assert worklist["identity_collision_groups"] == original["identity_collision_groups"]
    proposal_bytes = read(PROPOSAL + "/checkpoint-manifest.json")
    proposal = json.loads(proposal_bytes)
    fill = json.loads(read(FILL + "/checkpoint-manifest.json"))
    assert proposal["stage2_status"] == "OWNER_GATE_1_READY"
    assert proposal["stage2_authority_sha256"] == provenance["checkpoint_manifest_sha256"]
    assert fill["stage2_proposal_checkpoint_sha256"] == prep.sha256_bytes(proposal_bytes)
    assert fill["source_review_sha256"] == prep.sha256_bytes(artifacts["review.csv"])
    mapping = read(PROPOSAL + "/recommendation-map.json")
    digest = prep.sha256_bytes(mapping)
    assert digest == proposal["recommendation_map_sha256"] == fill["recommendation_map_sha256"]
    assert fill["decision_universe_sha256"] == worklist["decision_universe_sha256"]
    draft = prep.prepare_packet(manifest, artifacts, provenance, map_bytes=mapping, map_sha=digest)
    proof = draft["recommendation_draft"]
    assert proof["action_counts"] == proposal["action_counts"] == fill["action_counts"]
    actual = read(fill["filled_review_checkpoint_path"])
    assert prep.sha256_bytes(actual) == fill["filled_review_sha256"] == proof["filled_review_sha256"]
    filled = prep.index_rows(prep.review_rows(actual))
    for group in draft["groups"]:
        for row in group["decisions"]:
            assert row["research_map_draft"] == {k: filled[row["decision_id"]].get(k, "")
                                                  for k in prep.DRAFT_FIELDS}
    # Simulate only the live ref identities, never a real live census.
    refs = {prep.CONTROL_BRANCH: CENSUS, "main": manifest["protected_main_sha"],
            manifest["target_branch"]: manifest["target_sha"]}
    with patch.object(prep, "remote_head", side_effect=lambda repo, branch: refs[branch]):
        automatic = prep.automatic_worklist(repo, CENSUS)
    expected = dict(worklist, provenance=dict(worklist["provenance"], archive_only=False))
    assert automatic == expected
    print("UTEP_AUTOMATIC_WORKLIST_SIMULATED_LIVE_REF_EQUIVALENCE=PASS")
    assert draft["owner_approval"] is False and draft["live_mutation"] == "NONE"
    assert not git("status", "--porcelain")
    print("UTEP_GATE1_PACKET_ARCHIVED_EQUIVALENCE=PASS")
    print("DECISION_COUNT=244 GROUP_COUNT=" + str(worklist["group_count"]))
    print("EXACT_FILLED_REVIEW_SHA256=" + proof["filled_review_sha256"])
    print("LIVE_MUTATION=NONE NEW_HISTORICAL_AUTHORITY=false OWNER_APPROVAL=false")


if __name__ == "__main__":
    main()
