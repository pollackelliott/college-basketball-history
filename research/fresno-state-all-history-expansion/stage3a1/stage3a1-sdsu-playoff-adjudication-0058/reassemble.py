#!/usr/bin/env python3
"""Reassemble hash-verified Fresno Stage 3A-1 checkpoint 0058."""
import base64, csv, hashlib, io, json, zipfile
from pathlib import Path
root=Path(__file__).resolve().parent
m=json.loads((root/'manifest-0058-parts.json').read_text())
assert m['stage']=='STAGE_3A_1' and m['status']=='IN_PROGRESS'
parts=[]
for part in m['parts']:
    assert part['encoding']=='base64'
    b=base64.b64decode((root/part['filename']).read_text().strip(),validate=True)
    assert len(b)==part['bytes'] and hashlib.sha256(b).hexdigest()==part['sha256']
    parts.append(b)
archive=b''.join(parts)
assert len(archive)==m['zip_bytes'] and hashlib.sha256(archive).hexdigest()==m['zip_sha256']
with zipfile.ZipFile(io.BytesIO(archive)) as z:
    assert z.testzip() is None
    inner=json.loads(z.read('manifest-0058.json'))
    assert inner['status']=='IN_PROGRESS' and inner['research_parent_sha']==m['research_parent_sha']
    assert set(z.namelist())==set(inner['members'])|{'manifest-0058.json'}
    for n,a in inner['members'].items():
        b=z.read(n)
        assert len(b)==a['bytes'] and hashlib.sha256(b).hexdigest()==a['sha256'],n
    rows=list(csv.DictReader(io.StringIO(z.read('working-stage3a1-ledger.csv').decode('utf-8-sig'))))
    regular=[r for r in rows if r['game_type']=='REGULAR_SEASON']
    post=[r for r in rows if r['game_type']!='REGULAR_SEASON']
    unknown=[r for r in regular if r['site_type']=='UNKNOWN']
    queue=list(csv.DictReader(io.StringIO(z.read('exact-han-unresolved-queue.csv').decode('utf-8-sig'))))
    assert len(rows)==1011 and len(regular)==993 and len(post)==18
    assert len(unknown)==len(queue)==169
    assert {r['research_game_id'] for r in unknown}=={r['research_game_id'] for r in queue}
    assert sum(r['site_type']=='HOME' for r in regular)==431
    assert sum(r['site_type']=='OPPONENT_HOME' for r in regular)==392
    assert sum(r['site_type']=='NEUTRAL' for r in regular)==1
    selected=[r for r in post if r['research_game_id']=='FRESNO-S1-1957-58-025']
    assert len(selected)==1 and selected[0]['game_type']=='POSTSEASON' and selected[0]['site_type']=='NEUTRAL'
(root/m['zip_filename']).write_bytes(archive)
print('VERIFIED_FRESNO_STAGE3A1_0058',m['zip_sha256'])
