#!/usr/bin/env python3
"""Reconstruct/check Stage 3A-1 checkpoint 0053 from Git-verified binary parts."""
from pathlib import Path
import hashlib,io,json,zipfile,csv
root=Path(__file__).resolve().parent
m=json.loads((root/'manifest-0053-parts.json').read_text(encoding='utf-8'))
assert m['kind']=='FRESNO_STAGE3A1_0053_SECOND_OFFICIAL_SERIES_PORTABLE_PARTITION_V1'
assert m['status']=='IN_PROGRESS' and m['stage']=='STAGE_3A_1'
chunks=[]
for part in m['parts']:
    b=(root/part['filename']).read_bytes()
    assert len(b)==part['bytes'],part['filename']
    g=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
    assert g==part['git_blob_sha'],part['filename']
    chunks.append(b)
whole=b''.join(chunks)
assert len(whole)==m['zip_size_bytes']
assert hashlib.sha256(whole).hexdigest()==m['zip_sha256']
out=root/m['zip_filename']
out.write_bytes(whole)
with zipfile.ZipFile(io.BytesIO(whole)) as z:
    assert z.testzip() is None
    inner=json.loads(z.read('manifest-0053.json'))
    assert inner['status']=='IN_PROGRESS'
    for filename,item in inner['members'].items():
        content=z.read(filename)
        assert len(content)==item['bytes'],filename
        assert hashlib.sha256(content).hexdigest()==item['sha256'],filename
    rows=list(csv.DictReader(io.StringIO(z.read('working-stage3a1-ledger.csv').decode('utf-8-sig'))))
    assert len(rows)==1011
    assert sum(x['site_type']!='UNKNOWN' for x in rows if x['game_type']=='REGULAR_SEASON')==539
    assert sum(x['site_type']=='UNKNOWN' for x in rows if x['game_type']=='REGULAR_SEASON')==455
print('FRESNO_STAGE3A1_0053_VERIFIED',out,m['zip_sha256'])
