import csv,hashlib,io,json,sys,zipfile,collections
from pathlib import Path
p=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
j=lambda x:(json.dumps(x,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode()
orig,packet,out=map(Path,sys.argv[1:]);assert sha(orig.read_bytes())=='9fad8a826c7d3366d0545029d65ec9a246f80793acca8b620e9e5eeb706640a4';assert sha(packet.read_bytes())=='f85f8170052f953789a67a441d3ea2bc43e1403bcfa73c5a161b9485f49dc66e'
d=json.loads(packet.read_bytes());approved={x[0]:x[1:] for x in d['exact_matches']};assert len(approved)==24
with zipfile.ZipFile(orig) as z:files={n:z.read(n) for n in z.namelist()}
def read(n):return list(csv.DictReader(io.StringIO(files[n].decode())))
def write(n,rows):
 s=io.StringIO(newline='');w=csv.DictWriter(s,list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows);files[n]=s.getvalue().encode()
ledger='stage3b-working-ledger.csv';oppfile='stage4-authoring/opponents.csv';sidefile='stage3a4-opponent-home-outside-responsibility.json'
rows=read(ledger);opps=read(oppfile);side=json.loads(files[sidefile]);old=[dict(r) for r in rows];assert len(rows)==1011 and sum(bool(r['game_date']) for r in rows)==350
basis='Owner approved exact 24-game Cal Poly SLO identity correction in Stage 6 (checkpoint 0092 packet SHA-256 f85f8170052f953789a67a441d3ea2bc43e1403bcfa73c5a161b9485f49dc66e); '+d['authority']['cal_poly_series']
for r in rows:
 id=r['research_game_id']
 if id not in approved:continue
 date,raw,accepted,reciprocal=approved[id];assert r['raw_text']==raw and r['canonical_opponent_key']=='cal-poly-pomona' and r['current_d1_at_research_base']=='No' and not r['game_date'];assert {'HOME':'SOURCE_PROGRAM_HOME','OPPONENT_HOME':'OPPONENT_HOME'}[r['site_type']]==accepted
 r.update(canonical_opponent_key='cal-poly',canonical_opponent_name='Cal Poly',current_d1_at_research_base='Yes',opponent_identity_method='OWNER_APPROVED_EXACT_RECIPROCAL_IDENTITY',game_date=date)
 r['notes']+=' | Stage 6 checkpoint 0093: '+basis+'; exact date '+date+'. Literal Fresno label, score/result, inclusion, site and venue preserved. Accepted Fresno site '+accepted+'; reciprocal Cal Poly site '+reciprocal+'.'+(' Site conflict retained for separate adjudication.' if accepted!=reciprocal else '')
assert sum(bool(r['game_date']) for r in rows)==374
assert sum(x!=y for x,y in zip(old,rows))==24
# Regenerate only the affected label/key support mappings, keeping literals intact.
by=collections.defaultdict(list)
for r in rows:by[(r['source_opponent_label'],r['canonical_opponent_key'])].append(r)
labels={r['source_opponent_label'] for r in rows if r['research_game_id'] in approved};assert labels=={'Cal Poly Pomona','at Cal Poly Pomona'}
new=[]
for o in opps:
 label=o['source_opponent_label'];key=o['canonical_opponent_key']
 if label not in labels or key!='cal-poly-pomona':new.append(o);continue
 for k in ('cal-poly-pomona','cal-poly'):
  group=by[label,k];assert group
  seasons=sorted({r['season'] for r in group});x=dict(o);x.update(games_with_source_label=str(len(group)),first_season=seasons[0],last_season=seasons[-1])
  if k=='cal-poly':x.update(canonical_opponent_key=k,canonical_opponent_name='Cal Poly',current_d1='Yes',resolution_method='OWNER_APPROVED_EXACT_RECIPROCAL_IDENTITY',user_choice='APPROVED',audit_note=basis+'; explicit row-specific mapping, not a global label alias.')
  else:x['audit_note']+=' | 0093: remaining literal/key population only; exact owner-approved SLO matches separated, unresolved identity review retained.'
  new.append(x)
assert len(new)==224
assert sum(int(x['games_with_source_label']) for x in new if x['canonical_opponent_key']=='cal-poly-pomona')==22
hits=0
for s in side:
 if s['research_game_id'] in approved:
  assert s['opponent_key']=='cal-poly-pomona';s['opponent_key']='cal-poly';s['game_date']=approved[s['research_game_id']][0];hits+=1
assert hits==12 and len(side)==428
write(ledger,rows);write(oppfile,new);files[sidefile]=(json.dumps(side,ensure_ascii=False,separators=(',',':'))+'\n').encode()
status=json.loads(files['stage3b-status.json']);status.update(checkpoint='0093-stage6-repaired-parent',stage6_date_recovery_count=374,stage6_owner_approved_polytechnic_identity_recovery_count=24,stage6_identity_owner_packet_sha256=sha(packet.read_bytes()),ledger_sha256=sha(files[ledger]),authoritative_working_ledger={'path':ledger,'sha256':sha(files[ledger])});files['stage3b-status.json']=j(status)
manifest=json.loads(files['checkpoint-manifest.json']);manifest['files'].update({n:{'bytes':len(files[n]),'sha256':sha(files[n])} for n in [ledger,oppfile,sidefile,'stage3b-status.json']});files['checkpoint-manifest.json']=j(manifest)
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
 for n,b in sorted(files.items()):
  info=zipfile.ZipInfo(n,(1980,1,1,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=0o100644<<16;z.writestr(info,b)
print(json.dumps({'parent_zip':sha(orig.read_bytes()),'successor_zip':sha(out.read_bytes()),'ledger':sha(files[ledger]),'opponents':sha(files[oppfile]),'sidecar':sha(files[sidefile]),'sidecar_rows_updated':hits,'changed_rows':24,'known_dates':374,'opponent_mappings':len(new)}))
