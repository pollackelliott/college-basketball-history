from pathlib import Path
import csv,io,json,hashlib,subprocess,sys
p=Path(__file__).resolve().parent
b=(p/'../stage3b-ncaa-sites-complete-0084').resolve()
sha=lambda x:hashlib.sha256(x).hexdigest()
m=json.loads((p/'manifest-0085.json').read_text())
subprocess.run([sys.executable,str(b/'reassemble.py')],cwd=b,check=True)
raw=(b/'working-stage3b-ledger.csv').read_bytes()
d=json.loads((p/'ledger-delta-0085.json').read_text())
assert sha(raw)==d['parent_ledger_sha256']==m['parent_ledger_sha256']
lines=raw.decode().splitlines(keepends=True)
head=next(csv.reader([lines[0]]))
patch=d['patches'][0]
changed=0
for i,line in enumerate(lines[1:],1):
    row=dict(zip(head,next(csv.reader([line]))))
    if row['research_game_id']!=patch['research_game_id']:
        continue
    assert row['game_type']=='POSTSEASON' and sha(line.encode())==patch['old_row_sha256']
    row.update(patch['fields'])
    s=io.StringIO(newline='')
    csv.DictWriter(s,head,lineterminator='\n').writerow(row)
    lines[i]=s.getvalue()
    assert sha(lines[i].encode())==patch['new_row_sha256']
    changed+=1
assert changed==1
result=''.join(lines).encode()
assert len(result)==d['successor_ledger_bytes'] and sha(result)==d['successor_ledger_sha256']==m['ledger_sha256']
rows=list(csv.DictReader(io.StringIO(result.decode())))
post=[r for r in rows if r['game_type']!='REGULAR_SEASON']
ncaa=[r for r in post if r['game_type']=='NCAA_TOURNAMENT']
assert len(rows)==1011 and len(post)==18 and len(ncaa)==16
assert all(r['venue_key'] and r['city'] and r['state'] for r in ncaa)
assert all(r['city'] and r['state'] for r in post)
assert {r['research_game_id'] for r in post if not r['venue_key']}=={r['research_game_id'] for r in json.loads((p/'terminal-postseason-debt.json').read_text())}
assert json.loads((p/'active-postseason-queue.json').read_text())==[]
(p/'working-stage3b-ledger.csv').write_bytes(result)
print('PASS',sha(result))
