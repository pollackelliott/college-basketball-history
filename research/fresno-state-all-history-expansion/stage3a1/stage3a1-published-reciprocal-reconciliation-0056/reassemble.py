#!/usr/bin/env python3
"""Reassemble and verify Fresno Stage 3A-1 checkpoint 0056."""
from pathlib import Path
import hashlib,json,zipfile,io,csv
root=Path(__file__).resolve().parent
m=json.loads((root/'manifest-0056-parts.json').read_text())
assert m['status']=='IN_PROGRESS' and m['stage']=='STAGE_3A_1'
pieces=[]
for part in m['parts']:
    b=(root/part['filename']).read_bytes()
    assert len(b)==part['bytes'],part['filename']
    assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==part['git_blob_sha']
    pieces.append(b)
archive=b''.join(pieces)
assert len(archive)==m['zip_bytes']
assert hashlib.sha256(archive).hexdigest()==m['zip_sha256']
dest=root/m['zip_filename']
dest.write_bytes(archive)
with zipfile.ZipFile(io.BytesIO(archive)) as z:
    assert z.testzip() is None
    inner=json.loads(z.read('manifest-0056.json'))
    assert inner['status']=='IN_PROGRESS'
    for n,a in inner['members'].items():
        b=z.read(n)
        assert len(b)==a['bytes'] and hashlib.sha256(b).hexdigest()==a['sha256'],n
    rows=list(csv.DictReader(io.StringIO(z.read('working-stage3a1-ledger.csv').decode('utf-8-sig'))))
    assert len(rows)==1011
    assert sum(x['site_type']=='UNKNOWN' for x in rows if x['game_type']=='REGULAR_SEASON')==178
print('VERIFIED_FRESNO_STAGE3A1_0056',dest,m['zip_sha256'])
