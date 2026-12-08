from pathlib import Path
import base64, hashlib, json, zlib, csv, io
p=Path(__file__).resolve().parent
m=json.loads((p/'manifest-0077.json').read_text())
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
assert len(ledger)==1011 and len(home)==521 and len(q)==310
assert sum(bool(x['venue_key']) for x in home)==211
assert sum(bool(x['venue_id']) for x in home)==210
assert {x['research_game_id'] for x in q}=={x['research_game_id'] for x in home if not x['venue_key']}
t={x['research_game_id'] for x in q if x['home_venue_research_state']=='RESEARCHED_UNRESOLVED_HOME_VENUE'}
assert len(t)==305
assert t=={x['research_game_id'] for x in home if x['site_research_status']=='RESEARCHED_UNRESOLVED_HOME_VENUE'}
assert all(x['city']=='Fresno' and x['state']=='CA' for x in home)
packet=(p/'owner-decision-packet-0077.json').read_bytes()
assert sha(packet)==m['owner_decision_packet_sha256']
pd=json.loads(packet)
assert pd['binding']['successor_ledger_sha256']==m['ledger_sha256']
assert pd['binding']['successor_queue_sha256']==m['home_residual_queue_sha256']
assert {x['id'] for g in pd['groups'].values() for x in g['rows']}=={x['research_game_id'] for x in q}-t
for n,b in data.items(): (p/n).write_bytes(b)
print(m['ledger_sha256'])
