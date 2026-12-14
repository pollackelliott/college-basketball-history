"""Lossless transport of a manifested Research checkpoint from exact Git objects."""
import argparse
import hashlib
import io
import json
import re
import subprocess
import zipfile
from pathlib import Path, PurePosixPath

SHA = re.compile(r"[0-9a-f]{40}")
DIGEST = re.compile(r"[0-9a-f]{64}")
ORIGINAL_ZIP_KIND = "ORIGINAL_STAGE3B_ZIP_PARTS_V1"
ORIGINAL_TRANSPORT_MANIFEST = "original-zip-transport-manifest.json"


def original_zip_identity(data, manifest_bytes, *, commit, directory, manifest_blob):
    """Authenticate exact original ZIP bytes and all manifested members.

    This narrow transport format preserves current-root and descriptive-root parent archives in
    their original byte order/compression. It does not create successor Research
    authority or replace the permanent Stage 4 acceptance checks.
    """
    from research_stage4_closeout import (
        _manifest_records, resolve_stage3b_parent_layout, validate_checkpoint_manifest,
    )

    if hashlib.sha1(b"blob " + str(len(manifest_bytes)).encode() + b"\0" + manifest_bytes).hexdigest() != manifest_blob:
        raise ValueError("original ZIP transport manifest Git blob mismatch")
    manifest = json.loads(manifest_bytes)
    if set(manifest) != {"transport_kind", "school_key", "research_base_sha",
                        "checkpoint_sha256", "checkpoint_bytes",
                        "original_manifest_sha256", "files"} or manifest["transport_kind"] != ORIGINAL_ZIP_KIND:
        raise ValueError("invalid original ZIP transport manifest")
    school, base = manifest["school_key"], manifest["research_base_sha"]
    if not isinstance(school, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", school) or not isinstance(base, str) or not SHA.fullmatch(base):
        raise ValueError("invalid original ZIP school/base authority")
    if (type(manifest["checkpoint_bytes"]) is not int or len(data) != manifest["checkpoint_bytes"]
            or sha256(data) != manifest["checkpoint_sha256"]):
        raise ValueError("original checkpoint ZIP hash/size mismatch")
    parts = manifest["files"]
    if (not isinstance(parts, dict) or not parts or
            set(parts) != {f"parts/{i:06d}.bin" for i in range(len(parts))}):
        raise ValueError("noncontiguous original ZIP parts")
    offset = 0
    for name in sorted(parts):
        record = parts[name]
        if (not isinstance(record, dict) or set(record) != {"bytes", "sha256"}
                or type(record["bytes"]) is not int or record["bytes"] <= 0
                or not isinstance(record["sha256"], str) or not DIGEST.fullmatch(record["sha256"])):
            raise ValueError("invalid original ZIP part record: " + name)
        end = offset + record["bytes"]
        if end > len(data) or sha256(data[offset:end]) != record["sha256"]:
            raise ValueError("original ZIP part hash/size mismatch: " + name)
        offset = end
    if offset != len(data):
        raise ValueError("original ZIP part population mismatch")
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        names = archive.namelist()
        if len(names) != len(set(names)) or archive.testzip():
            raise ValueError("invalid original ZIP members")
        for name in names:
            safe_path(name)
        layout = resolve_stage3b_parent_layout(archive)
        if layout["topology"] not in {"CURRENT_ROOT", "MANIFESTED_DESCRIPTIVE_ROOT"}:
            raise ValueError("original ZIP transport requires manifested root authority")
        raw = archive.read(layout["manifest_path"])
        if sha256(raw) != manifest["original_manifest_sha256"]:
            raise ValueError("original checkpoint manifest hash mismatch")
        inner = validate_checkpoint_manifest(archive, layout)
        records = _manifest_records(inner)
        record_names = [safe_path(record["name"]) for record in records]
        if (len(record_names) != len(set(record_names)) or
                set(record_names) != set(names) - {layout["manifest_path"]}):
            raise ValueError("original checkpoint manifest population mismatch")
        for record in records:
            size = record.get("bytes", record.get("size_bytes", record.get("size")))
            digest = record.get("sha256")
            if (type(size) is not int or size < 0 or not isinstance(digest, str)
                    or not DIGEST.fullmatch(digest)):
                raise ValueError("original checkpoint member lacks exact hash/size: " + record["name"])
        status = json.loads(archive.read(layout["status_path"]))
        if (inner.get("school_key") != school or inner.get("research_base_sha") != base
                or status.get("school_key") != school or status.get("research_base_sha") != base
                or status.get("stage") != "STAGE_3B" or status.get("status") != "COMPLETE"
                or status.get("stage3b_complete") is not True
                or status.get("stage4_started") is True):
            raise ValueError("original ZIP is not exact terminal Stage 3B authority")
        if "workflow_kind" in inner and inner["workflow_kind"] != status.get("workflow_kind"):
            raise ValueError("original checkpoint workflow identity mismatch")
    proof = {
        "status": "PASS", "transport_kind": ORIGINAL_ZIP_KIND,
        "checkpoint_commit": commit, "checkpoint_path": directory,
        "manifest_blob_sha": manifest_blob, "transport_manifest_sha256": sha256(manifest_bytes),
        "manifest_sha256": sha256(raw), "checkpoint_zip_sha256": sha256(data),
        "manifested_members": len(records), "zip_members": len(names),
        "school_key": school, "research_base_sha": base,
    }
    # Workflow classification comes from the authenticated terminal status, not
    # the outer transport wrapper. Do not modify either original member.
    return proof, {**inner, "workflow_kind": status.get("workflow_kind")}



def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args])


def safe_path(value):
    if not isinstance(value, str) or not value or "\\" in value:
        raise ValueError("invalid checkpoint path")
    p = PurePosixPath(value)
    if p.is_absolute() or any(x in ("", ".", "..") for x in value.split("/")):
        raise ValueError("invalid checkpoint path")
    return value


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def materialize(repo, commit, directory, manifest_blob, output):
    if not SHA.fullmatch(commit) or not SHA.fullmatch(manifest_blob):
        raise ValueError("exact commit and manifest blob SHAs required")
    directory = safe_path(directory)
    if not directory.startswith("research/"):
        raise ValueError("checkpoint must be under research/")
    if git(repo, "rev-parse", commit + "^{commit}").decode().strip() != commit:
        raise ValueError("checkpoint commit mismatch")
    tree = git(repo, "ls-tree", "-r", "-z", commit, "--", directory + "/")
    members = {}
    for entry in tree.split(b"\0"):
        if not entry:
            continue
        meta, raw_path = entry.split(b"\t", 1)
        mode, typ, oid = meta.decode().split()
        full = raw_path.decode("utf-8")
        if not full.startswith(directory + "/") or mode != "100644" or typ != "blob":
            raise ValueError("non-regular checkpoint member")
        name = safe_path(full[len(directory) + 1:])
        if name in members:
            raise ValueError("duplicate checkpoint member")
        members[name] = oid
    if members.get("checkpoint-manifest.json") != manifest_blob:
        raise ValueError("manifest blob mismatch")
    manifest_bytes = git(repo, "cat-file", "blob", manifest_blob)
    manifest = json.loads(manifest_bytes)
    expected = manifest["files"]
    if not isinstance(expected, dict) or not expected or "checkpoint-manifest.json" in expected:
        raise ValueError("invalid manifest file map")
    if set(members) != set(expected) | {"checkpoint-manifest.json"}:
        raise ValueError("manifest/tree member mismatch")
    payload = {"checkpoint-manifest.json": manifest_bytes}
    for name, entry in expected.items():
        safe_path(name)
        data = git(repo, "cat-file", "blob", members[name])
        if (not isinstance(entry, dict) or type(entry.get("bytes")) is not int
                or not isinstance(entry.get("sha256"), str)
                or not DIGEST.fullmatch(entry["sha256"])
                or len(data) != entry["bytes"] or sha256(data) != entry["sha256"]):
            raise ValueError("manifest member integrity mismatch: " + name)
        payload[name] = data
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    archive = output / "stage3b-checkpoint.zip"
    if "transport_kind" in manifest:
        if manifest["transport_kind"] != ORIGINAL_ZIP_KIND:
            raise ValueError("unsupported checkpoint transport kind")
        data = b"".join(payload[name] for name in sorted(expected))
        result, _ = original_zip_identity(data, manifest_bytes, commit=commit,
                                         directory=directory, manifest_blob=manifest_blob)
        with archive.open("xb") as handle:
            handle.write(data)
        with (output / ORIGINAL_TRANSPORT_MANIFEST).open("xb") as handle:
            handle.write(manifest_bytes)
        (output / "checkpoint-transport.json").write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
        return result
    with zipfile.ZipFile(archive, "x", compression=zipfile.ZIP_DEFLATED) as z:
        for name in sorted(payload):
            info = zipfile.ZipInfo(name, (1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            z.writestr(info, payload[name])
    with zipfile.ZipFile(archive) as z:
        if set(z.namelist()) != set(payload) or any(z.read(k) != v for k, v in payload.items()):
            raise ValueError("ZIP round-trip mismatch")
    result = {
        "status": "PASS", "checkpoint_commit": commit, "checkpoint_path": directory,
        "manifest_blob_sha": manifest_blob, "manifest_sha256": sha256(manifest_bytes),
        "checkpoint_zip_sha256": sha256(archive.read_bytes()),
        "manifested_members": len(expected), "zip_members": len(payload),
        "school_key": manifest.get("school_key"), "research_base_sha": manifest.get("research_base_sha"),
    }
    (output / "checkpoint-transport.json").write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, required=True)
    parser.add_argument("--checkpoint-commit", required=True)
    parser.add_argument("--checkpoint-path", required=True)
    parser.add_argument("--manifest-blob", required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    print(json.dumps(materialize(args.repo_root, args.checkpoint_commit,
                                args.checkpoint_path, args.manifest_blob, args.output_dir), sort_keys=True))
