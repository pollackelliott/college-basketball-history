from pathlib import Path
import base64, hashlib, json, zlib, csv, io
p=Path(__file__).resolve().parent
m=json.loads((p/'manifest-0078.json').read_text())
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
assert len(ledger)==1011 and len(home)==520 and len(q)==309
assert sum(bool(x['venue_key']) for x in home)==211
assert sum(bool(x['venue_id']) for x in home)==210
assert all(x['home_venue_research_state']=='RESEARCHED_UNRESOLVED_HOME_VENUE' for x in q)
assert {x['research_game_id'] for x in q}=={x['research_game_id'] for x in home if not x['venue_key'] and x['site_research_status']=='RESEARCHED_UNRESOLVED_HOME_VENUE'}
assert all(x['city']=='Fresno' and x['state']=='CA' for x in home)
assert len([x for x in ledger if x['game_type']=='REGULAR_SEASON' and x['site_type']=='OPPONENT_HOME'])==428
d=json.loads(data['owner-approved-dispositions-0078.json'])
assert sha(data['owner-approved-dispositions-0078.json'])==m['owner_approval_record_sha256']
assert d['parent_commit']==m['research_parent_sha']
assert d['parent_manifest_sha256']==m['parent_manifest_sha256']
assert d['ledger_sha256']==m['ledger_sha256'] and d['queue_sha256']==m['home_residual_queue_sha256']
assert sha((p/'owner-decision-packet-0077.json').read_bytes())==m['owner_decision_packet_sha256']
assert len(d['dispositions'])==5 and {x['group'] for x in d['dispositions']}=={'A','B','C'}
b=next(x for x in ledger if x['research_game_id']=='FRESNO-EXP-CAND-1952-53-023')
assert (b['site_type'],b['venue_key'],b['venue_id'],b['city'],b['state'])==('OPPONENT_HOME','kezar-pavilion','VEN-000398','San Francisco','CA')
assert m['stage3a2_complete'] and not m['stage3a3_started']
for n,b in data.items(): (p/n).write_bytes(b)
print(m['ledger_sha256'])
