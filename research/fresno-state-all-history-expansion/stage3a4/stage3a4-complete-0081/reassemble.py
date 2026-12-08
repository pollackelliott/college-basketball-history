from pathlib import Path
import base64,hashlib,json,zlib,csv,io,zipfile
p=Path(__file__).resolve().parent
m=json.loads((p/'manifest-0081.json').read_text())
sha=lambda b:hashlib.sha256(b).hexdigest()
def check(b,x):
    assert len(b)==x['bytes'] and sha(b)==x['sha256']
    return b
for n,x in m['members'].items():
    if x['encoding']=='plain':
        b=check((p/x['filename']).read_bytes(),x)
    else:
        packed=b''.join(check(base64.b64decode((p/a['filename']).read_bytes()),a) for a in x['parts'])
        assert len(packed)==x['packed_bytes'] and sha(packed)==x['packed_sha256']
        b=check(zlib.decompress(packed,-15),x)
    (p/n).write_bytes(b)
ledger=list(csv.DictReader(io.StringIO((p/m['authoritative_ledger']).read_text())))
reg=[r for r in ledger if r['game_type']=='REGULAR_SEASON']
post=[r for r in ledger if r['game_type']!='REGULAR_SEASON']
ids=lambda rr:sorted(r['research_game_id'] for r in rr)
assert len(ledger)==len(set(ids(ledger)))==1011
assert ids(reg)==json.loads((p/'regular-season-ids.json').read_text()) and len(reg)==993
assert ids(post)==json.loads((p/'postseason-handoff-ids.json').read_text()) and len(post)==18
assert sha((p/m['authoritative_ledger']).read_bytes())==m['ledger_sha256']
home=[r for r in reg if r['site_type']=='HOME']
road=[r for r in reg if r['site_type']=='OPPONENT_HOME']
assert len(home)==520 and all(r['city']=='Fresno' and r['state']=='CA' for r in home)
assert ids([r for r in home if not r['venue_key']])==json.loads((p/'home-unresolved-venue-ids.json').read_text())
assert all(r['site_research_status']=='RESEARCHED_UNRESOLVED_HOME_VENUE' for r in home if not r['venue_key'])
assert len(road)==428 and sorted(x['research_game_id'] for x in json.loads((p/'stage3a4-opponent-home-outside-responsibility.json').read_text()))==ids(road)
base=(p/'../../stage3a2/stage3a2-facility-chronology-defaults-0071').resolve()
am=json.loads((base/'manifest-0071-parts.json').read_text())
archive=b''.join(check(base64.b64decode((base/a['filename']).read_bytes()),a) for a in am['parts'])
assert sha(archive)==m['inherited_archive']['sha256']
with zipfile.ZipFile(io.BytesIO(archive)) as z:
    for n,x in m['inherited_archive']['members'].items():
        b=check(z.read(n),x)
        q=p/n
        q.parent.mkdir(parents=True,exist_ok=True)
        q.write_bytes(b)
print('PASS: 1011 full ledger rows and manifested members',m['ledger_sha256'])
