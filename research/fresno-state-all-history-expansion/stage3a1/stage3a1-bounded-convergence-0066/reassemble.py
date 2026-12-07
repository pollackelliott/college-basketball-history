from pathlib import Path
import base64, hashlib, json, zipfile, io, csv
from collections import Counter
p=Path(__file__).resolve().parent
m=json.loads((p/'manifest-0066-parts.json').read_text())
sha=lambda b:hashlib.sha256(b).hexdigest()
parts=[]
for x in m['parts']:
    b=base64.b64decode((p/x['filename']).read_text())
    assert len(b)==x['bytes'] and sha(b)==x['sha256']
    parts.append(b)
z=b''.join(parts)
assert len(z)==m['zip_bytes'] and sha(z)==m['zip_sha256']
with zipfile.ZipFile(io.BytesIO(z)) as f:
    assert f.testzip() is None
    inner=json.loads(f.read('manifest-0066.json'))
    assert set(f.namelist())==set(inner['members'])|{'manifest-0066.json'}
    for n,x in inner['members'].items():
        b=f.read(n)
        assert len(b)==x['bytes'] and sha(b)==x['sha256']
    ledger=list(csv.DictReader(io.StringIO(f.read('working-stage3a1-ledger.csv').decode())))
    reg=[r for r in ledger if r['game_type']=='REGULAR_SEASON']
    assert len(ledger)==1011 and len(reg)==993
    assert Counter(r['site_type'] for r in reg)=={'HOME':518,'OPPONENT_HOME':425,'NEUTRAL':1,'UNKNOWN':49}
    q=list(csv.DictReader(io.StringIO(f.read('exact-han-unresolved-queue.csv').decode())))
    assert len(q)==49 and {r['research_game_id'] for r in q}=={r['research_game_id'] for r in reg if r['site_type']=='UNKNOWN'}
    assert Counter(r['stage3a1_research_state'] for r in q)=={'REVIEW_REQUIRED':31,'RESEARCHED_UNRESOLVED':15,'RESEARCHED_PARTIAL':3}
(p/m['zip_filename']).write_bytes(z)
print(m['zip_sha256'])
