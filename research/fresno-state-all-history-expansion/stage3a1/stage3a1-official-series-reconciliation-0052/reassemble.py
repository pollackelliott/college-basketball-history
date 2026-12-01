#!/usr/bin/env python3
"""Reconstruct and verify authentic Fresno Stage 3A-1 checkpoint 0052."""
from pathlib import Path
import hashlib, json, zipfile, io
root = Path(__file__).resolve().parent
manifest = json.loads((root / 'manifest-0052-parts.json').read_text(encoding='utf-8'))
assert manifest['status'] == 'IN_PROGRESS'
assert manifest['stage'] == 'STAGE_3A_1'
pieces = []
for part in manifest['parts']:
    b = (root / part['filename']).read_bytes()
    assert len(b) == part['bytes'], part['filename']
    git_sha = hashlib.sha1(b'blob ' + str(len(b)).encode() + b'\0' + b).hexdigest()
    assert git_sha == part['git_blob_sha'], part['filename']
    pieces.append(b)
archive = b''.join(pieces)
assert len(archive) == manifest['full_zip_bytes']
assert hashlib.sha256(archive).hexdigest() == manifest['full_zip_sha256']
destination = root / manifest['full_zip_filename']
destination.write_bytes(archive)
with zipfile.ZipFile(io.BytesIO(archive)) as z:
    assert z.testzip() is None
    inner = json.loads(z.read('manifest-0052.json'))
    assert inner['status'] == 'IN_PROGRESS'
    for filename, expected in inner['members'].items():
        data = z.read(filename)
        assert len(data) == expected['bytes'], filename
        assert hashlib.sha256(data).hexdigest() == expected['sha256'], filename
    assert 'working-stage3a1-ledger.csv' in z.namelist()
    assert 'exact-han-unresolved-queue.csv' in z.namelist()
    assert 'stage3b-postseason-handoff.json' in z.namelist()
print('VERIFIED_FRESNO_STAGE3A1_0052', destination, manifest['full_zip_sha256'])
