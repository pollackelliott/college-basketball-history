"""Read-only recovery of an exact protected-main prepared Freeze packet.

No ref updates. All operational metadata is obtained by the trusted workflow
using its read-only GitHub token, not from the author or caller.
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import re
import subprocess
import zipfile
from pathlib import Path

from research_repair_freeze_packet import (canonical, require, require_lane_head,
                                           verify_publication, verify_publication_tree)
from research_repair_scope import git, git_text, exact_commit, blob

WORKFLOW = ".github/workflows/research-repair-certification.yml"
MEMBERS = {"publication-packet.json", "freeze-receipt.json",
           "trusted-candidate-certificate.json",
           "author-output/author-receipt.json",
           "author-output/independent-verification.json",
           "author-output/expansion-research-freeze.zip"}
LIMIT = 150 * 1024 * 1024


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def authenticate_run(repository, run_id, attempt, run, jobs, artifact):
    require(run["id"] == run_id and run["run_attempt"] == attempt
            and run["repository"]["full_name"] == repository
            and run["path"] == WORKFLOW and run["event"] == "workflow_dispatch"
            and run["head_branch"] == "main" and run["status"] == "completed"
            and run["conclusion"] == "success",
            "not a successful trusted main certification attempt")
    require(re.fullmatch("[0-9a-f]{40}", run["head_sha"]), "invalid workflow runtime")
    require(jobs["total_count"] == 2 and len(jobs["jobs"]) == 2
            and {j["name"] for j in jobs["jobs"]} == {"author", "independent"},
            "unexpected certification job population")
    for j in jobs["jobs"]:
        require(j["run_id"] == run_id and j["run_attempt"] == attempt
                and j["head_sha"] == run["head_sha"]
                and j["status"] == "completed" and j["conclusion"] == "success",
                "certification job not independently successful")
    require(artifact["name"] == f"trusted-repair-certificate-{run_id}-{attempt}"
            and artifact["workflow_run"]["id"] == run_id
            and artifact["workflow_run"]["head_sha"] == run["head_sha"]
            and artifact["expired"] is False
            and re.fullmatch("sha256:[0-9a-f]{64}", artifact["digest"])
            and 0 < artifact["size_in_bytes"] <= LIMIT,
            "wrong, expired or unbound certification artifact")


def authenticate_archive(raw, run, artifact):
    require(len(raw) <= LIMIT and len(raw) == artifact["size_in_bytes"]
            and "sha256:" + sha(raw) == artifact["digest"],
            "downloaded artifact differs from authenticated GitHub digest")
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        files = [i for i in z.infolist() if not i.is_dir()]
        require(len(files) == len(MEMBERS) and {i.filename for i in files} == MEMBERS
                and sum(i.file_size for i in files) <= LIMIT
                and all((i.external_attr >> 16) & 0o170000 in (0, 0o100000) for i in files),
                "unexpected or unsafe artifact members")
        data = {i.filename: z.read(i) for i in files}
    packet = json.loads(data["publication-packet.json"])
    receipt = json.loads(data["freeze-receipt.json"])
    cert = json.loads(data["trusted-candidate-certificate.json"])
    require(packet["kind"] == "PREPARED_RESEARCH_FREEZE_PUBLICATION_PACKET"
            and packet["status"] == "PREPARED_NOT_PUBLISHED"
            and packet["research_frozen"] is False and packet["runtime_admitted"] is False
            and packet["implementation_authorized"] is False
            and packet["receipt"] == receipt
            and receipt["workflow_run"] == str(run["id"])
            and receipt["workflow_attempt"] == str(run["run_attempt"])
            and receipt["trusted_verifier"] == receipt["protected_main_sha"] == run["head_sha"],
            "packet identity differs from trusted workflow")
    require(cert["kind"] == "TRUSTED_EXPANSION_REPAIR_CANDIDATE_CERTIFICATE"
            and cert["status"] == "PASS" and cert["candidate_only"] is True
            and cert["research_frozen"] is False and cert["runtime_admitted"] is False
            and cert["implementation_authorized"] is False
            and cert["verifier_runtime"] == run["head_sha"]
            and cert["request_scope"]["school_key"] == receipt["school_key"]
            and cert["request_scope"]["request_sha"] == receipt["request_sha"]
            and cert["request_scope"]["scope"]["candidate"] == receipt["candidate"]
            and cert["independent_result"]["freeze"]["zip_sha256"] == receipt["freeze_sha256"],
            "independent certificate differs from publication")
    school = receipt["school_key"]
    require(re.fullmatch("[a-z0-9]+(?:-[a-z0-9]+)*", school), "invalid school")
    prefix = "research/" + school + "/stage7/repair-freeze/"
    require(packet["expected_ref"] == "refs/heads/research/" + school
            and packet["expected_parent"] == receipt["authority"]["commit"]
            and packet["archive_path"] == prefix + "expansion-research-freeze.zip"
            and packet["receipt_path"] == prefix + "freeze-receipt.json"
            and packet["certificate_path"] == prefix + "trusted-candidate-certificate.json",
            "publication destination differs from school authority")
    require(data["freeze-receipt.json"] == canonical(receipt)
            and data["trusted-candidate-certificate.json"] == canonical(cert)
            and sha(data["freeze-receipt.json"]) == packet["receipt_sha256"]
            and sha(data["trusted-candidate-certificate.json"]) ==
                packet["certificate_sha256"] == receipt["certificate_sha256"]
            and sha(data["author-output/expansion-research-freeze.zip"]) ==
                packet["archive_sha256"] == receipt["freeze_sha256"]
            and json.loads(data["author-output/independent-verification.json"]) ==
                cert["independent_result"],
            "publication artifact bytes differ")
    return packet


def recover(repo, packet):
    from research_stage7_runner import require_compatible_main
    receipt = packet["receipt"]
    req = {"protected_main_sha": receipt["protected_main_sha"],
           "school_key": receipt["school_key"]}
    start = require_compatible_main(repo, req)
    ref = packet["expected_ref"]
    records = git_text(repo, "ls-remote", "--refs", "origin", ref).splitlines()
    require(len(records) == 1 and records[0].endswith("\t" + ref),
            "school branch unavailable; no recovery classification")
    current = records[0].split("\t")[0]
    require(re.fullmatch("[0-9a-f]{40}", current), "invalid school head")
    subprocess.run(["git", "-C", str(repo), "fetch", "--no-tags", "origin", current], check=True)
    exact_commit(repo, current)
    result = {"kind": "RESEARCH_FREEZE_PUBLICATION_RECOVERY",
              "school_key": receipt["school_key"], "school_head": current,
              "expected_parent": packet["expected_parent"],
              "freeze_sha256": packet["archive_sha256"],
              "research_frozen": False, "implementation_authorized": False}
    if current == packet["expected_parent"]:
        result["classification"] = "PREPARED_NOT_PUBLISHED"
    else:
        try:
            result["readback"] = verify_publication(repo, packet, current)
        except (ValueError, subprocess.CalledProcessError) as exc:
            result["classification"] = "DIVERGED_STOP"
            result["reason"] = str(exc)
        else:
            result["classification"] = "EXACT_PUBLICATION_VERIFIED"
            result["research_frozen"] = True
    require(git_text(repo, "ls-remote", "--refs", "origin", ref) == current + "\t" + ref,
            "school head moved during recovery")
    result["observed_main_start"] = start
    result["observed_main_end"] = require_compatible_main(repo, req)
    return result


def durable_path(school):
    require(isinstance(school, str) and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", school),
            "invalid school")
    return "research/" + school + "/stage7/repair-freeze/independent-readback.json"


def prepare_durable_readback(repository, run, jobs, artifact, packet, result):
    """Prepare receipt after live artifact authentication and successful readback.

    The connector must independently authenticate the successful recovery run
    and exact output before committing this receipt. Preparation is not authority.
    """
    authenticate_run(repository, run["id"], run["run_attempt"], run, jobs, artifact)
    school = packet["receipt"]["school_key"]
    require(result["classification"] == "EXACT_PUBLICATION_VERIFIED"
            and result["research_frozen"] is True
            and result["implementation_authorized"] is False
            and result["school_key"] == school
            and result["expected_parent"] == packet["expected_parent"]
            and result["freeze_sha256"] == packet["archive_sha256"]
            and result["readback"] == {
                "kind": "EXACT_RESEARCH_FREEZE_PUBLICATION_READBACK", "status": "PASS",
                "commit": result["school_head"], "parent": packet["expected_parent"],
                "school_key": school, "freeze_sha256": packet["archive_sha256"]},
            "not exact independent publication readback")
    require(str(run["id"]) == packet["receipt"]["workflow_run"]
            and str(run["run_attempt"]) == packet["receipt"]["workflow_attempt"]
            and run["head_sha"] == packet["receipt"]["trusted_verifier"],
            "original workflow identity differs from publication")
    return {"kind": "PREPARED_DURABLE_RESEARCH_FREEZE_READBACK", "schema_version": 1,
            "school_key": school, "path": durable_path(school),
            "expected_parent": result["school_head"], "repository": repository,
            "original_run": {k: run[k] for k in ("id", "run_attempt", "path", "event",
                "head_branch", "head_sha", "status", "conclusion")}
                | {"repository": {"full_name": repository}},
            "original_jobs": {"total_count": jobs["total_count"], "jobs": [
                {k: j[k] for k in ("id", "name", "run_id", "run_attempt", "head_sha",
                                    "status", "conclusion")} for j in jobs["jobs"]]},
            "original_artifact": {k: artifact[k] for k in ("id", "name", "expired",
                "digest", "size_in_bytes")}
                | {"workflow_run": {k: artifact["workflow_run"][k] for k in ("id", "head_sha")}},
            "packet": packet, "readback": dict(result), "implementation_authorized": False}


def recover_accepted_readback(repo, school, accepted_checkpoint):
    """Structural recovery ONLY of previously independently accepted authority.

    The caller must authenticate the exact checkpoint from the established
    governance chain, not from an arbitrary request or unaccepted school receipt.
    This cannot establish a new Freeze or freshly authenticate GitHub provenance.
    """
    path = durable_path(school)
    exact_commit(repo, accepted_checkpoint)
    require_lane_head(repo, school, accepted_checkpoint)
    blob(repo, accepted_checkpoint, path)
    raw = git(repo, "show", accepted_checkpoint + ":" + path)
    record = json.loads(raw)
    require(raw == canonical(record), "noncanonical durable receipt")
    packet, result = record["packet"], record["readback"]
    require(record == prepare_durable_readback(
        record["repository"], record["original_run"], record["original_jobs"],
        record["original_artifact"], packet, result), "durable receipt differs from expected shape")
    require(record["school_key"] == school and record["path"] == path,
            "durable receipt belongs to another lane")
    parent = record["expected_parent"]
    exact_commit(repo, parent)
    require(git_text(repo, "show", "-s", "--format=%P", accepted_checkpoint) == parent,
            "durable receipt not direct child of publication")
    changed = git(repo, "diff", "--no-renames", "--name-only", "-z", parent, accepted_checkpoint)
    require({p.decode() for p in changed.split(b"\0") if p} == {path},
            "durable checkpoint changed nonreceipt paths")
    prefix = "research/" + school + "/stage7/repair-freeze/"
    require(packet["expected_ref"] == "refs/heads/research/" + school
            and packet["receipt"]["school_key"] == school
            and packet["archive_path"] == prefix + "expansion-research-freeze.zip"
            and packet["receipt_path"] == prefix + "freeze-receipt.json"
            and packet["certificate_path"] == prefix + "trusted-candidate-certificate.json"
            and packet["expected_parent"] == packet["receipt"]["authority"]["commit"],
            "durable packet destination differs from school authority")
    require(verify_publication_tree(repo, packet, parent) == result["readback"],
            "published tree differs from accepted readback")
    require_lane_head(repo, school, accepted_checkpoint)
    return {"kind": "PRIOR_ACCEPTED_RESEARCH_FREEZE_READBACK",
            "classification": "EXACT_PRIOR_ACCEPTANCE_ADOPTED", "school_key": school,
            "accepted_checkpoint": accepted_checkpoint, "publication_commit": parent,
            "freeze_sha256": packet["archive_sha256"], "research_frozen": True,
            "fresh_provenance_verified": False, "implementation_authorized": False}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--repository", required=True)
    p.add_argument("--run-id", type=int, required=True)
    p.add_argument("--attempt", type=int, required=True)
    p.add_argument("--artifact-id", type=int, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    require(all(v > 0 for v in (a.run_id, a.attempt, a.artifact_id)), "invalid numeric identities")
    require(re.fullmatch("[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", a.repository), "invalid repository")
    prefix = "repos/" + a.repository + "/actions/"
    def api(path):
        return subprocess.check_output(["gh", "api", prefix + path])
    run = json.loads(api(f"runs/{a.run_id}/attempts/{a.attempt}"))
    jobs = json.loads(api(f"runs/{a.run_id}/attempts/{a.attempt}/jobs"))
    artifact = json.loads(api(f"artifacts/{a.artifact_id}"))
    require(artifact["id"] == a.artifact_id, "artifact identity mismatch")
    authenticate_run(a.repository, a.run_id, a.attempt, run, jobs, artifact)
    packet = authenticate_archive(api(f"artifacts/{a.artifact_id}/zip"), run, artifact)
    result = recover(Path.cwd(), packet)
    if result["classification"] == "EXACT_PUBLICATION_VERIFIED":
        result["durable_readback"] = prepare_durable_readback(
            a.repository, run, jobs, artifact, packet, result)
    a.output.write_bytes(canonical(result))
    print(json.dumps(result, sort_keys=True))
    if result["classification"] == "DIVERGED_STOP":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
