from pathlib import Path
import base64, hashlib, json, zlib, csv, io, zipfile, sys
p=Path(__file__).resolve().parent
m=json.loads((p/'manifest-0072.json').read_text())
sha=lambda b:hashlib.sha256(b).hexdigest()
data={}
for n, x in m['members'].items():
    parts=[]
    for part in x['parts']:
        b=base64.b64decode((p/part['filename']).read_text())
        assert len(b)==part['bytes'] and sha(b)==part['sha256']
        parts.append(b)
    packed=b''.join(parts)
    assert len(packed)==x['packed_bytes'] and sha(packed)==x['packed_sha256']
    raw=zlib.decompress(packed,-15)
    assert len(raw)==x['bytes'] and sha(raw)==x['sha256']
    data[n]=raw
ledger=list(csv.DictReader(io.StringIO(data['working-stage3a-ledger.csv'].decode())))
q=list(csv.DictReader(io.StringIO(data['exact-home-venue-residual-queue.csv'].decode())))
home=[x for x in ledger if x['game_type']=='REGULAR_SEASON' and x['site_type']=='HOME']
assert len(ledger)==1011 and len(home)==521 and len(q)==313
assert sum(bool(x['venue_id']) for x in home)==208
assert {x['research_game_id'] for x in q}=={x['research_game_id'] for x in home if not x['venue_id']}
assert all(x['city']=='Fresno' and x['state']=='CA' for x in home)
for n,b in data.items(): (p/n).write_bytes(b)
if len(sys.argv)>1:
    parent=Path(sys.argv[1]).read_bytes()
    assert sha(parent)==m['parent_archive_sha256']
    with zipfile.ZipFile(io.BytesIO(parent)) as f:
        assert f.testzip() is None
        old={n:f.read(n) for n in f.namelist()}
    assert sha(old['working-stage3a-ledger.csv'])==m['parent_ledger_sha256']
    assert sha(old['exact-home-venue-residual-queue.csv'])==m['parent_queue_sha256']
    old.update(data)
    old.pop('manifest-0071.json')
    old['manifest-0072-effective.json']=json.dumps({'members':{n:{'bytes':len(b),'sha256':sha(b)} for n,b in old.items()},'authority':m},indent=2).encode()
    with zipfile.ZipFile(p/'fresno-stage3a2-effective-0072.zip','w',zipfile.ZIP_DEFLATED) as f:
        for n,b in old.items(): f.writestr(n,b)
print(m['ledger_sha256'])
