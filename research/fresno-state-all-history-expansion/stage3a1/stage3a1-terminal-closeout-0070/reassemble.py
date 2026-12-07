from pathlib import Path
import base64, hashlib, json, zipfile, io, csv
from collections import Counter
p=Path(__file__).resolve().parent
m=json.loads((p/'manifest-0070-parts.json').read_text())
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
    inner=json.loads(f.read('manifest-0070.json'))
    assert set(f.namelist())==set(inner['members'])|{'manifest-0070.json'}
    for n,x in inner['members'].items():
        b=f.read(n)
        assert len(b)==x['bytes'] and sha(b)==x['sha256']
    assert sha(f.read('working-stage3a1-ledger.csv'))=='b6373a70e2d15ad5119b353e60bbeaaa53291a6590c4a65c9c002a48803d87e4'
    ledger=list(csv.DictReader(io.StringIO(f.read('working-stage3a1-ledger.csv').decode())))
    reg=[r for r in ledger if r['game_type']=='REGULAR_SEASON']
    assert len(ledger)==1011 and len(reg)==993
    assert Counter(r['site_type'] for r in reg)=={'HOME':521,'OPPONENT_HOME':427,'NEUTRAL':1,'UNKNOWN':44}
    q=list(csv.DictReader(io.StringIO(f.read('exact-han-unresolved-queue.csv').decode())))
    assert len(q)==44 and {r['research_game_id'] for r in q}=={r['research_game_id'] for r in reg if r['site_type']=='UNKNOWN'}
    assert all(r['stage3a1_research_state']=='RESEARCHED_UNRESOLVED' for r in q)
    d=json.loads(f.read('stage3a-downstream-populations-0070.json'))
    assert len(set(sum(d.values(),[])))==1011
(p/m['zip_filename']).write_bytes(z)
print(m['zip_sha256'])
