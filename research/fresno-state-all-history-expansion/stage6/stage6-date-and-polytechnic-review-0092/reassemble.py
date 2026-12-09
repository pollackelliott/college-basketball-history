import csv,hashlib,io,json,sys,zipfile
from pathlib import Path
p=Path(__file__).resolve().parent
d=json.loads((p/'date-dispositions-0092.json').read_text())
sha=lambda b:hashlib.sha256(b).hexdigest()
j=lambda x:(json.dumps(x,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode()
orig=Path(sys.argv[1]);out=Path(sys.argv[2]);assert sha(orig.read_bytes())==d['parent_zip_sha256']
with zipfile.ZipFile(orig) as z:files={n:z.read(n) for n in z.namelist()}
rows=list(csv.DictReader(io.StringIO(files['stage3b-working-ledger.csv'].decode())))
dates={x[0]:x[1:] for x in d['dates']};assert len(rows)==1011 and len(dates)==75 and sum(bool(r['game_date']) for r in rows)==275
for r in rows:
    if r['research_game_id'] in dates:
        date,op,a,b=dates[r['research_game_id']];assert not r['game_date'] and r['canonical_opponent_key']==op and r['team_points']==b and r['opponent_points']==a
        r['game_date']=date;r['notes']+=' | Stage 6 exact date '+date+': unique season/opponent/played-result/score-pair match in '+d['sources'][op]+'. Date only; existing score, site, identity and contrary evidence unchanged.'
assert sum(bool(r['game_date']) for r in rows)==350
s=io.StringIO(newline='');w=csv.DictWriter(s,list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows);ledger=s.getvalue().encode()
status=json.loads(files['stage3b-status.json']);status.update({'checkpoint':'0092-stage6-repaired-parent','stage6_date_recovery_count':350,'stage6_date_round_parent_sha256':d['parent_zip_sha256'],'ledger_sha256':sha(ledger),'authoritative_working_ledger':{'path':'stage3b-working-ledger.csv','sha256':sha(ledger)}})
files['stage3b-working-ledger.csv']=ledger;files['stage3b-status.json']=j(status)
man=json.loads(files['checkpoint-manifest.json']);man['files'].update({n:{'bytes':len(files[n]),'sha256':sha(files[n])} for n in ['stage3b-working-ledger.csv','stage3b-status.json']});files['checkpoint-manifest.json']=j(man)
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
    for n,b in sorted(files.items()):
        info=zipfile.ZipInfo(n,(1980,1,1,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=0o100644<<16;z.writestr(info,b)
print('ledger',sha(ledger),'zip',sha(out.read_bytes()),'dates',len(dates))
