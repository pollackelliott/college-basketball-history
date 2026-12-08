from pathlib import Path
import base64, hashlib, json, zlib, csv, io, sys
p=Path(__file__).resolve().parent
m=json.loads((p/'manifest-0073.json').read_text())
sha=lambda b:hashlib.sha256(b).hexdigest()
data={}
for n,x in m['members'].items():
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
assert len(ledger)==1011 and len(home)==521 and len(q)==311
assert sum(bool(x['venue_key']) for x in home)==210
assert sum(bool(x['venue_id']) for x in home)==209
assert {x['research_game_id'] for x in q}=={x['research_game_id'] for x in home if not x['venue_key']}
assert all(x['city']=='Fresno' and x['state']=='CA' for x in home)
assert [x['research_game_id'] for x in home if x['venue_key'] and not x['venue_id']]==['FRESNO-EXP-CAND-1952-53-012']
for n,b in data.items(): (p/n).write_bytes(b)
# Parent evidence remains in exact 0072 and 0071 checkpoints. Reconstruct those
# with their provided scripts, then replace the named members with this overlay.
print(m['ledger_sha256'])
