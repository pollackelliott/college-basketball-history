from pathlib import Path
import base64, hashlib, json, zipfile, io, csv
from collections import Counter
p=Path(__file__).resolve().parent
m=json.loads((p/'manifest-0071-parts.json').read_text())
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
    inner=json.loads(f.read('manifest-0071.json'))
    assert set(f.namelist())==set(inner['members'])|{'manifest-0071.json'}
    for n,x in inner['members'].items():
        b=f.read(n)
        assert len(b)==x['bytes'] and sha(b)==x['sha256']
    assert sha(f.read('working-stage3a1-ledger.csv'))=='b6373a70e2d15ad5119b353e60bbeaaa53291a6590c4a65c9c002a48803d87e4'
    assert sha(f.read('working-stage3a-ledger.csv'))==m['ledger_sha256']
    base=list(csv.DictReader(io.StringIO(f.read('working-stage3a1-ledger.csv').decode())))
    ledger=list(csv.DictReader(io.StringIO(f.read('working-stage3a-ledger.csv').decode())))
    assert len(base)==len(ledger)==1011
    assert all(all(b[k]==a[k] for k in a) for a,b in zip(base,ledger))
    reg=[r for r in ledger if r['game_type']=='REGULAR_SEASON']
    home=[r for r in reg if r['site_type']=='HOME']
    assert len(reg)==993 and len(home)==521
    assert all(r['city']=='Fresno' and r['state']=='CA' for r in home)
    assert Counter(r['venue_id'] for r in home)=={'VEN-001171':157,'VEN-000374':36,'':328}
    q=list(csv.DictReader(io.StringIO(f.read('exact-home-venue-residual-queue.csv').decode())))
    assert len(q)==328 and {r['research_game_id'] for r in q}=={r['research_game_id'] for r in home if not r['venue_id']}
    assert sha(f.read('exact-home-venue-residual-queue.csv'))==m['home_residual_queue_sha256']
(p/m['zip_filename']).write_bytes(z)
print(m['zip_sha256'])
