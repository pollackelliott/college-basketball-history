#!/usr/bin/env python3
"""Exact 0090 date-only repair replay. Usage: python reassemble.py original-0088.zip output.zip"""
import base64,csv,hashlib,io,json,pathlib,sys,zipfile,zlib
p=pathlib.Path(__file__).resolve().parent
cp=json.loads((p/'checkpoint-0090.json').read_text())
sha=lambda b:hashlib.sha256(b).hexdigest()
j=lambda x:(json.dumps(x,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode()
enc=(p/cp['date_delta']['file']).read_bytes()
assert sha(enc)==cp['date_delta']['encoded_sha256']
raw=zlib.decompress(base64.b64decode(enc))
assert len(raw)==22418 and sha(raw)==cp['date_delta']['decoded_sha256']
d=json.loads(raw)
orig=pathlib.Path(sys.argv[1]);out=pathlib.Path(sys.argv[2]);assert sha(orig.read_bytes())==d['parent_sha256']
with zipfile.ZipFile(orig) as z:files={n:z.read(n) for n in z.namelist()}
rows=list(csv.DictReader(io.StringIO(files['stage3b-working-ledger.csv'].decode())))
assert len(rows)==1011
rec={x[0]:x for x in d['reciprocal']};direct={x[0]:x for x in d['direct']}
assert len(rec)==106 and len(direct)==57 and not set(rec)&set(direct)
for r in rows:
    id=r['research_game_id'];r['game_date']=''
    if id in rec:
        _,date,op,source,canonical=rec[id];r['game_date']=date
        r['notes']+=' | Stage 6 exact date only: same season, opponent and score uniquely match accepted reciprocal '+source+' and '+canonical+'; '+date+'; https://github.com/pollackelliott/college-basketball-history/blob/'+cp['protected_main_sha']+'/schools/'+op+'/source-games.csv. Existing site, score, identity and contrary assertions unchanged.'
    if id in direct:
        _,date,b=direct[id];r['game_date']=date
        r['notes']+=' | Stage 6 exact date only: '+date+'; '+(d['direct_source']+' (printed p40, exact season/result/score match, screenshot reviewed).' if b=='FRESNO_2023_24_SDSU_SERIES_P40' else 'Prior accepted exact site/date evidence in original site_research_basis.')+' Existing site, score, identity and contrary assertions unchanged.'
assert sum(bool(r['game_date']) for r in rows)==163
s=io.StringIO(newline='');w=csv.DictWriter(s,list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
ledger=s.getvalue().encode();assert sha(ledger)==d['repaired_ledger_sha256']
status=json.loads(files['stage3b-status.json'])
status.update({'checkpoint':'0090-stage6-repaired-parent','stage6_date_recovery_count':163,'stage6_date_recovery_parent_sha256':d['parent_sha256'],'ledger_sha256':sha(ledger),'authoritative_working_ledger':{'path':'stage3b-working-ledger.csv','sha256':sha(ledger)}})
files['stage3b-working-ledger.csv']=ledger;files['stage3b-status.json']=j(status)
man=json.loads(files['checkpoint-manifest.json'])
man['files'].update({n:{'bytes':len(files[n]),'sha256':sha(files[n])} for n in ['stage3b-working-ledger.csv','stage3b-status.json']})
files['checkpoint-manifest.json']=j(man)
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
    for n,b in sorted(files.items()):
        info=zipfile.ZipInfo(n,(1980,1,1,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=0o100644<<16;z.writestr(info,b)
assert sha(out.read_bytes())==d['repaired_parent_sha256']
print('PASS',sha(out.read_bytes()))
