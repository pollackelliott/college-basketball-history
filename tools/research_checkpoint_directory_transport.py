"""Lossless transport of a manifested Research checkpoint from exact Git objects."""
import argparse
import hashlib
import json
import re
import subprocess
import zipfile
from pathlib import Path, PurePosixPath

SHA = re.compile(r"[0-9a-f]{40}")
DIGEST = re.compile(r"[0-9a-f]{64}")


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
