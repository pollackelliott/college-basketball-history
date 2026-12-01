#!/usr/bin/env python3
"""Losslessly reconstruct and verify the Fresno Stage 3A-0 portable checkpoint."""
from pathlib import Path
import hashlib
import json
import zipfile
root = Path(__file__).resolve().parent
manifest = json.loads((root / "manifest-0051.json").read_text(encoding="utf-8"))
assert manifest["kind"] == "FRESNO_STAGE3A0_COMPLETE_PORTABLE_PARTITIONED_CHECKPOINT_V1"
chunks = []
for item in manifest["parts"]:
    b = (root / item["filename"]).read_bytes()
    assert len(b) == item["bytes"], item["filename"]
    git_sha = hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest()
    assert git_sha == item["git_blob_sha"], item["filename"]
    chunks.append(b)
all_bytes = b"".join(chunks)
assert len(all_bytes) == manifest["reassembled_zip_bytes"]
assert hashlib.sha256(all_bytes).hexdigest() == manifest["reassembled_zip_sha256"]
out = root / manifest["reassembled_zip_filename"]
out.write_bytes(all_bytes)
with zipfile.ZipFile(out) as z:
    assert z.testzip() is None
    assert "stage3a0-status.json" in z.namelist()
    assert "stage3a1-unknown-han-queue.json" in z.namelist()
    assert "stage3b-postseason-handoff.json" in z.namelist()
print("STAGE3A0_REASSEMBLY_VERIFIED", out, manifest["reassembled_zip_sha256"])
