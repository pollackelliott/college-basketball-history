"""Temporary exact-scope maintenance transport; never merge."""
import csv, hashlib, io, json, subprocess, sys
from pathlib import Path
MAIN="be16960c916c19df5bbd5550c6fc684cddaac6b6"
CONTROL="a7261807e9e93888e5ab86346cd0661e8ab1d15a"
TARGET="b340a2746cbbdc40d42319cec9823225410cc33c"
PHASE0="61e936b103a5b9894277d642520f269076807a42"
BRANCH="maintenance/utsa-canonical-0001704"
GID="CBBG-0001704"
CANON="data/canonical/games.csv"
TEAM="site/data/teams/missouri.json"
def gb(*a): return subprocess.check_output(["git",*a])
def git(*a): return gb(*a).decode().strip()
def guard():
    refs=["main","control/remote-implementation","data/utsa-onboarding",BRANCH]
    subprocess.run(["git","fetch","--no-tags","origin",*["+refs/heads/"+r+":refs/remotes/origin/"+r for r in refs]],check=True)
    for ref,sha in zip(refs,(MAIN,CONTROL,TARGET)):
        assert git("rev-parse","origin/"+ref)==sha,ref+" drift"
    s=json.loads(gb("show",CONTROL+":.remote-implementation/control-state.json"))
    assert s["current_sequence"]==1074 and s["lifecycle_state"]=="IDLE" and s["transaction_state"]=="COMPLETE" and not s["recovery_required"]
    assert not any(s.get(k) for k in ("active_request_id","active_lock_owner","active_lock_commit"))
    assert s["last_operation"]["request_id"]=="utsa-stage2-census-0002" and s["last_operation"]["fresh_runner_verification"]=="PASS"
def patch():
    guard()
    assert git("rev-parse","HEAD^")==MAIN and not git("status","--porcelain")
    assert git("rev-parse",MAIN+":"+CANON)=="7719e8421ab87315b5cd65d7a3f0577a19a10d75"
    source=gb("show",PHASE0+":schools/utsa/source-games.csv")
    assert hashlib.sha256(source).hexdigest()=="d31bd9a62a5baa03725677fe363bf276fb1b302f8b9269d33d76a7b0b4e5c39c"
    rows=list(csv.DictReader(io.StringIO(source.decode("utf-8-sig"),newline="")))
    assert len(rows)==1337 and len({r["source_game_id"] for r in rows})==1337
    match=[r for r in rows if r["source_game_id"]=="utsa-1985-86-004"]
    assert len(match)==1
    row=match[0]
    for k,v in {"game_date":"1985-12-02","normalized_opponent_key":"missouri","team_score":"47","opponent_score":"80","curated_site_type":"NEUTRAL","city":"Anchorage","state":"AK","curated_venue_name":""}.items(): assert row[k]==v,(k,row[k],v)
    assert "Great Alaska Shootout (Anchorage, Alaska)" in row["site_research_basis"]
    path=Path(CANON)
    raw=path.read_bytes()
    before=b"CBBG-0001704,1985-1986,1985-12-01,EXACT,missouri,utsa,80,47,missouri,0,NEUTRAL,,,,Anchorage,,REGULAR_SEASON,,,,PROVISIONAL,"
    after=before.replace(b",Anchorage,,REGULAR_SEASON",b",Anchorage,AK,REGULAR_SEASON")
    assert raw.count(before)==1 and raw.count(after)==0
    assert len([line for line in raw.splitlines() if line.startswith(b"CBBG-0001704,")])==1 and before in raw.splitlines()
    changed=raw.replace(before,after,1)
    assert len(changed)==len(raw)+2 and changed.replace(after,before,1)==raw
    path.write_bytes(changed)
    subprocess.run([sys.executable,"tools/build_site_data.py",".","--apply"],check=True)
    old=json.loads(gb("show",MAIN+":"+TEAM))
    new=json.loads(Path(TEAM).read_bytes())
    aa=[x for x in old["games"] if x["canonical_game_id"]==GID]
    bb=[x for x in new["games"] if x["canonical_game_id"]==GID]
    assert len(aa)==len(bb)==1
    a,b=aa[0],bb[0]
    assert a["site_city"] in (None,"Anchorage","") and a["site_state"] in (None,"")
    assert b["site_city"]=="Anchorage" and b["site_state"]=="AK"
    assert b["site"]=="NEUTRAL" and b["venue_id"] is None and b["venue_key"] is None
    assert b["team_score"]==80 and b["opponent_score"]==47
    for k in ("site_city","site_state"): b[k]=a[k]
    assert old==new,"Unrelated generated JSON semantic change"
    assert set(git("diff","--name-only").splitlines())=={CANON,TEAM}
    assert not git("ls-files","--others","--exclude-standard")
    print("PASS: exact one-field canonical delta, exact one-game public locality delta, all 1337 frozen IDs")
if __name__=="__main__":
    if len(sys.argv)>1 and sys.argv[1]=="guard": guard()
    else: patch()
