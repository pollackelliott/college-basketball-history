#!/usr/bin/env python3
import csv,hashlib,io,json,sys,zipfile
from pathlib import Path
p=Path(__file__).resolve().parent
d=json.loads((p/'date-round-dispositions-0091.json').read_text())
sha=lambda b:hashlib.sha256(b).hexdigest()
j=lambda x:(json.dumps(x,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode()
orig=Path(sys.argv[1]);out=Path(sys.argv[2]);assert sha(orig.read_bytes())==d['parent_zip_sha256']
with zipfile.ZipFile(orig) as z:files={n:z.read(n) for n in z.namelist()}
rows=list(csv.DictReader(io.StringIO(files['stage3b-working-ledger.csv'].decode())))
dates={x[0]:x[1:] for x in d['dates']};rounds={x[0]:x[1:] for x in d['rounds']}
assert len(rows)==1011 and sum(bool(r['game_date']) for r in rows)==163
for r in rows:
    id=r['research_game_id'];r['source_round']='';r['curated_postseason_round']=''
    if id in dates:
        date,op=dates[id];assert not r['game_date'] and r['canonical_opponent_key']==op
        r['game_date']=date;r['notes']+=' | Stage 6 exact date '+date+': unique season/opponent/played-result/score-pair match in '+d['sources'][op]+'. Date only; existing score, site, identity and contrary evidence unchanged.'
    if id in rounds:
        raw,cur=rounds[id];assert r['game_type']=='NCAA_TOURNAMENT';r['source_round']=raw;r['curated_postseason_round']=cur
        r['notes']+=' | Stage 6 NCAA historical bracket review: '+raw+'; '+(cur if cur else 'consolation, no supported standardized round label')+'. '+d['sources']['ncaa']+'.'
assert sum(bool(r['game_date']) for r in rows)==163+len(dates)
assert sum(bool(r['curated_postseason_round']) for r in rows)==15
s=io.StringIO(newline='');w=csv.DictWriter(s,list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows);ledger=s.getvalue().encode()
status=json.loads(files['stage3b-status.json']);status.update({'checkpoint':'0091-stage6-repaired-parent','stage6_date_recovery_count':163+len(dates),'stage6_round_recovery_count':15,'stage6_date_round_parent_sha256':d['parent_zip_sha256'],'ledger_sha256':sha(ledger),'authoritative_working_ledger':{'path':'stage3b-working-ledger.csv','sha256':sha(ledger)}})
files['stage3b-working-ledger.csv']=ledger;files['stage3b-status.json']=j(status)
man=json.loads(files['checkpoint-manifest.json']);man['files'].update({n:{'bytes':len(files[n]),'sha256':sha(files[n])} for n in ['stage3b-working-ledger.csv','stage3b-status.json']});files['checkpoint-manifest.json']=j(man)
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
    for n,b in sorted(files.items()):
        info=zipfile.ZipInfo(n,(1980,1,1,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=0o100644<<16;z.writestr(info,b)
print('ledger',sha(ledger),'zip',sha(out.read_bytes()),'dates',len(dates),'rounds',len(rounds))
