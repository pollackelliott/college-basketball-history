from pathlib import Path
import csv,io,json,hashlib,subprocess,sys
p=Path(__file__).resolve().parent
b=(p/'../stage3b-regional-owner-rulings-0083').resolve()
sha=lambda x:hashlib.sha256(x).hexdigest()
m=json.loads((p/'manifest-0084.json').read_text())
subprocess.run([sys.executable,str(b/'reassemble.py')],cwd=b,check=True)
raw=(b/'working-stage3b-ledger.csv').read_bytes()
d=json.loads((p/'ledger-delta-0084.json').read_text())
assert sha(raw)==d['parent_ledger_sha256']==m['parent_ledger_sha256']
lines=raw.decode().splitlines(keepends=True)
head=next(csv.reader([lines[0]]))
patch={x['research_game_id']:x for x in d['patches']}
out=[lines[0]]
changed=set()
for line in lines[1:]:
    row=dict(zip(head,next(csv.reader([line]))))
    k=row['research_game_id']
    if k not in patch:
        out.append(line)
        continue
    x=patch[k]
    assert row['game_type']!='REGULAR_SEASON' and sha(line.encode())==x['old_row_sha256']
    row.update(x['fields'])
    s=io.StringIO(newline='')
    csv.DictWriter(s,head,lineterminator='\n').writerow(row)
    new=s.getvalue()
    assert sha(new.encode())==x['new_row_sha256']
    changed.add(k)
    out.append(new)
assert changed==set(patch) and len(changed)==4
result=''.join(out).encode()
assert len(result)==d['successor_ledger_bytes'] and sha(result)==d['successor_ledger_sha256']==m['ledger_sha256']
rows=list(csv.DictReader(io.StringIO(result.decode())))
post=[r for r in rows if r['game_type']!='REGULAR_SEASON']
ncaa=[r for r in post if r['game_type']=='NCAA_TOURNAMENT']
assert len(rows)==1011 and len(post)==18 and len(ncaa)==16
assert all(r['venue_key'] and r['city'] and r['state'] for r in ncaa)
assert {r['research_game_id'] for r in post if not r['venue_key']}=={r['research_game_id'] for n in ['active-postseason-queue.json','terminal-postseason-debt.json'] for r in json.loads((p/n).read_text())}
(p/'working-stage3b-ledger.csv').write_bytes(result)
print('PASS',sha(result))
