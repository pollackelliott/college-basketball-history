#!/usr/bin/env python3
from pathlib import Path
import csv,io,json,hashlib,subprocess,sys
p=Path(__file__).resolve().parent
b=(p/'../../stage3a4/stage3a4-complete-0081').resolve()
sha=lambda x:hashlib.sha256(x).hexdigest()
m=json.loads((p/'manifest-0082.json').read_text())
assert sha((b/'manifest-0081.json').read_bytes())==m['parent_manifest_sha256']
subprocess.run([sys.executable,str(b/'reassemble.py')],cwd=b,check=True)
raw=(b/'working-stage3a-ledger.csv').read_bytes()
d=json.loads((p/'ledger-delta-0082.json').read_text())
assert sha(raw)==d['parent_ledger_sha256']
h=(b/'stage3b-postseason-handoff.json').read_bytes()
assert len(h)==19128 and sha(h)=='892ac0600424814339691e5d7ed5d1258cf8f59a9411ea9d709a4d68348096b2' and h.count(b'\x13')==1 and h[569]==19
fixed=h.replace(b'\x13',b'\\u0013')
assert len(fixed)==19133 and sha(fixed)=='3632fb615ed6186e84dd1b951ce03f225fe72b3419257e3021a01bdeb220a1ef'
assert json.loads(h,strict=False)==json.loads(fixed)
(p/'stage3b-postseason-handoff-original.json').write_bytes(h)
(p/'stage3b-postseason-handoff-recovered.json').write_bytes(fixed)
old=list(csv.DictReader(io.StringIO(raw.decode())))
ids={r['research_game_id'] for r in old if r['game_type']!='REGULAR_SEASON'}
assert len(ids)==18 and ids=={r['research_game_id'] for r in json.loads(fixed)}
patch={r['research_game_id']:r for r in d['patches']}
lines=raw.decode().splitlines(keepends=True)
head=next(csv.reader([lines[0]]))
out=[lines[0]]
changed=set()
for line in lines[1:]:
    row=dict(zip(head,next(csv.reader([line]))))
    k=row['research_game_id']
    if k not in patch:
        out.append(line)
        continue
    x=patch[k]
    assert k in ids and sha(line.encode())==x['old_row_sha256']
    row.update(x['fields'])
    s=io.StringIO(newline='')
    csv.DictWriter(s,head,lineterminator='\n').writerow(row)
    new=s.getvalue()
    assert sha(new.encode())==x['new_row_sha256']
    changed.add(k)
    out.append(new)
assert changed==set(patch)
result=''.join(out).encode()
assert len(result)==d['successor_ledger_bytes'] and sha(result)==d['successor_ledger_sha256']
rows=list(csv.DictReader(io.StringIO(result.decode())))
assert len(rows)==len(old)==1011
assert all(a==z for a,z in zip(old,rows) if a['research_game_id'] not in changed)
assert {r['research_game_id'] for r in rows if r['game_type']!='REGULAR_SEASON' and not r['venue_key']}=={r['research_game_id'] for r in json.loads((p/'active-postseason-queue.json').read_text())}
(p/'working-stage3b-ledger.csv').write_bytes(result)
print('PASS',sha(result))
