#!/usr/bin/env python3
"""Rebuild exact locally tested 0086 candidate from immutable predecessor.
Usage: python reassemble.py /path/to/verified/stage4-tool
"""
import csv,io,json,hashlib,zipfile,subprocess,sys,pathlib,collections
p=pathlib.Path(__file__).resolve().parent
tool=pathlib.Path(sys.argv[1]).resolve()
sys.path.insert(0,str(tool/'tools'))
from home_chronology_contract import relationship_identity
from research_stage4 import VENUE_FIELDS
from home_chronology_accounting import KIND
sha=lambda b:hashlib.sha256(b).hexdigest()
gitblob=lambda b:hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
j=lambda o:(json.dumps(o,indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode()
cp=json.loads((p/'checkpoint-0086.json').read_text())
subprocess.run([sys.executable,str(tool/'tools/research_stage4_portable.py'),'verify',str(tool),'--main-sha',cp['protected_main_sha']],check=True)
prev=p.parent/'stage3b-historical-closeout-0085'
subprocess.run([sys.executable,str(prev/'reassemble.py')],cwd=prev,check=True)
a=(p/'../../stage3a4/stage3a4-complete-0081').resolve()
ledger=(prev/'working-stage3b-ledger.csv').read_bytes()
assert sha(ledger)==cp['historical_parent_ledger_sha256']
rows=list(csv.DictReader(io.StringIO(ledger.decode())))
assert len(rows)==1011
opp=(a/'stage4-authoring/opponents.csv').read_bytes()
cov=(a/'stage4-authoring/season-coverage.json').read_bytes()
conf=(p.parents[3]/'schools/fresno-state/conferences.csv').read_bytes()
assert gitblob(conf)=='dd529b3a540d4b005889a8b724da4ce0ba8b9431'
rel_raw=(a/'home-venue-relationship-candidates-0077.json').read_bytes()
assert sha(rel_raw)=='1bed4d5430dbeddf866aba8b82f17f4d1323043ecbf789deeac81bd5ebdb1b58'
rel=json.loads(rel_raw)
by=collections.defaultdict(list)
for r in rows:
    if r['venue_key']:by[r['venue_key']].append(r)
vr=[]
for v in rel:
    key=v['venue_key'];rs=by.pop(key,[]);x={k:'' for k in VENUE_FIELDS}
    x.update({k:str(v[k]) for k in x if k in v and not isinstance(v[k],list)})
    x.update(source_program_key='fresno-state',canonical_name=v['venue_name'],aliases='; '.join(v.get('aliases',[])),venue_type=v.get('venue_type','gymnasium' if key=='fresno-state-north-gym' else 'arena'),games_currently_assigned=str(len(rs)),source_basis='; '.join(v['source_basis']),notes=v['authority']+'; '+('Earliest competition '+v['earliest_competition'] if 'earliest_competition' in v else '')+'; supplemental assignments only; inherited records unchanged.')
    vr.append(x)
for key,rs in sorted(by.items()):
    r=rs[0];x={k:'' for k in VENUE_FIELDS}
    x.update(source_program_key='fresno-state',venue_key=key,venue_id=r['venue_id'],canonical_name=r['curated_venue_name'],city=r['city'],state=r['state'],venue_type='gymnasium' if key in ['cook-gymnasium-santa-ana','the-nest-sacramento-state'] else 'arena',games_currently_assigned=str(len(rs)),relationship_type='exact_game_assignment',relationship_date_precision='exact_game',site_rule='Only independently accepted exact game assignments; no inference or principal HOME tenure.',source_basis=' | '.join(dict.fromkeys(t['site_research_basis'] for t in rs)),notes='Research-local physical identity pending ordinary registration.' if not r['venue_id'] else 'Accepted registered identity; no registry mutation.')
    vr.append(x)
s=io.StringIO(newline='');w=csv.DictWriter(s,sorted(VENUE_FIELDS),lineterminator='\n');w.writeheader();w.writerows(vr);venues=s.getvalue().encode()
chron={'kind':KIND,'school_key':'fresno-state','research_base_sha':cp['research_base_sha'],'scope_basis':'Supplement 1921-22 through 1969-70; preserve inherited principal chronology through published baseline. Accepted relationship candidates 0077 and owner closeout 0078.','source_classes_examined':['Institutional record book and facility history','Campus archival and yearbook evidence','Contemporary newspapers and reciprocal institutional records','Inherited accepted home relationships; exact transition and alternate-site review'],'principal_relationships':[{'identity':list(relationship_identity(x)),'evidence_basis':x['source_basis']} for x in vr if x['relationship_type']=='primary_home'],'residuals':[{'period':'1921-22 through 1952-53 predecessor era','issue':'Exact predecessor competition building unsupported; first North Gym competition 1953-01-16.','disposition':'NONBLOCKING_RESEARCHED','evidence_basis':'Accepted 0071–0078 systematic facility, campus, archival, reciprocal and owner dispositions; HOME Fresno CA remains established; no inferred physical identity.'},{'period':'1952-53 and 1966-67 transitions','issue':'Specific transition games have supported HOME locality but uncertain physical building.','disposition':'NONBLOCKING_RESEARCHED','evidence_basis':'0078 Groups A and C owner accepted terminal venue exceptions; no unsupported identity inferred.'}]}
pairs={(x['source_opponent_label'],x['canonical_opponent_key']) for x in csv.DictReader(io.StringIO(opp.decode()))}
assert all((r['opponent_literal'],r['canonical_opponent_key']) in pairs for r in rows)
sio=io.StringIO(newline='');w=csv.DictWriter(sio,list(rows[0])+['source_opponent_label'],lineterminator='\n');w.writeheader();w.writerows([dict(r,source_opponent_label=r['opponent_literal']) for r in rows])
projection=sio.getvalue().encode()
assert [{k:v for k,v in r.items() if k!='source_opponent_label'} for r in csv.DictReader(io.StringIO(projection.decode()))]==rows
status={'stage':'STAGE_3B','status':'STAGE3B_PREFLIGHT_READY','school_key':'fresno-state','research_base_sha':cp['research_base_sha'],'research_mode':'ALL_HISTORY_EXPANSION','stage3b_historical_research_complete':True,'stage3b_complete':False,'stage4_started':False,'stage4_preflight_ready':True,'authoritative_working_ledger':{'path':'working-stage3b-ledger.csv','sha256':sha(projection)},'ledger_sha256':sha(projection),'historical_parent_ledger_sha256':sha(ledger),'primary_source_historical_cutoff':'1969-1970','required_completed_season_cutoff':'1969-1970','coverage_scope_basis':'Stage 1 startup 0001: cited early-results excerpt pp41–47 covers 1921-22–1969-70; supplement ends before inherited 1970-71+ baseline. Not an assertion of full guide cutoff. Inherited baseline coverage declarations remain unchanged.'}
files={'stage3b-status.json':j(status),'working-stage3b-ledger.csv':projection,'stage4-authoring/opponents.csv':opp,'stage4-authoring/season-coverage.json':cov,'stage4-authoring/venues.csv':venues,'stage4-authoring/conferences.csv':conf,'stage4-authoring/home-chronology-accounting.json':j(chron),'stage3a4-opponent-home-outside-responsibility.json':(a/'stage3a4-opponent-home-outside-responsibility.json').read_bytes()}
m={'schema_version':1,'school_key':'fresno-state','research_base_sha':cp['research_base_sha'],'files':{n:{'bytes':len(b),'sha256':sha(b)} for n,b in files.items()}}
assert m['files']==cp['candidate']['members']
files['manifest.json']=j(m)
assert sha(files['manifest.json'])==cp['candidate']['manifest_sha256']
for n,b in files.items():
    q=p/'candidate-members'/n;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(b)
with zipfile.ZipFile(p/'candidate.zip','w',zipfile.ZIP_DEFLATED) as z:
    for n,b in sorted(files.items()):
        info=zipfile.ZipInfo(n,(1980,1,1,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=0o100644<<16;z.writestr(info,b)
assert sha((p/'candidate.zip').read_bytes())==cp['candidate']['sha256']
assert sha((p/'stage4-authoring-preflight.json').read_bytes())==cp['candidate']['preflight_report_sha256']
print('PASS: exact candidate reconstructed; preflight remains blocked')
