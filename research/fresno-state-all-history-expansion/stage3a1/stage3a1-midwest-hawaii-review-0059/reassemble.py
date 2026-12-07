#!/usr/bin/env python3
import base64,csv,hashlib,io,json,zipfile
from pathlib import Path
root=Path(__file__).resolve().parent
m=json.loads((root/'manifest-0059-parts.json').read_text())
assert m['status']=='IN_PROGRESS' and m['stage']=='STAGE_3A_1'
H=lambda b:hashlib.sha256(b).hexdigest()
parts=[]
for p in m['parts']:
 b=base64.b64decode((root/p['filename']).read_text().strip(),validate=True)
 assert len(b)==p['bytes'] and H(b)==p['sha256']
 parts.append(b)
a=b''.join(parts)
assert len(a)==m['zip_bytes'] and H(a)==m['zip_sha256']
with zipfile.ZipFile(io.BytesIO(a)) as z:
 assert z.testzip() is None
 inner=json.loads(z.read('manifest-0059.json'))
 assert inner['research_parent_sha']==m['research_parent_sha']
 assert set(z.namelist())==set(inner['members'])|{'manifest-0059.json'}
 for n,v in inner['members'].items():
  b=z.read(n)
  assert len(b)==v['bytes'] and H(b)==v['sha256'],n
 rows=list(csv.DictReader(io.StringIO(z.read('working-stage3a1-ledger.csv').decode('utf-8-sig'))))
 reg=[r for r in rows if r['game_type']=='REGULAR_SEASON']
 q=list(csv.DictReader(io.StringIO(z.read('exact-han-unresolved-queue.csv').decode('utf-8-sig'))))
 assert len(rows)==1011 and len(reg)==993 and len(q)==167
 assert {r['research_game_id'] for r in reg if r['site_type']=='UNKNOWN'}=={r['research_game_id'] for r in q}
 for k,v in [('HOME',431),('OPPONENT_HOME',394),('NEUTRAL',1),('UNKNOWN',167)]:
  assert sum(r['site_type']==k for r in reg)==v
 assert any(r['research_game_id']=='FRESNO-S1-1957-58-025' and r['game_type']=='POSTSEASON' and r['site_type']=='NEUTRAL' for r in rows)
(root/m['zip_filename']).write_bytes(a)
print('VERIFIED_FRESNO_STAGE3A1_0059',H(a))
