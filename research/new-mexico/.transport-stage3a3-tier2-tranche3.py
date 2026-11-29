#!/usr/bin/env python3
"""New Mexico Stage 3A-3 Tier 2: exact-edition Cancun and 2020-21 relocation venue checkpoint."""
import csv,hashlib,json
from pathlib import Path
B=Path("research/new-mexico/checkpoints")
P=B/"0015-stage3a3-tier2-modern-events-tranche2"
O=B/"0016-stage3a3-tier2-pandemic-cancun-tranche3"
BASE="242370fc551fd749c157c74d92917ddfafbe40e0"
PARENT="1342504538023df81bd57b17606c5b49df6c0998"
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def csvread(p):
 with p.open(encoding="utf-8",newline="") as f:
  dr=csv.DictReader(f)
  return dr.fieldnames,list(dr)
def csvwrite(p,fields,rows):
 with p.open("w",encoding="utf-8",newline="") as f:
  dr=csv.DictWriter(f,fieldnames=fields,lineterminator="\n")
  dr.writeheader();dr.writerows(rows)
def jd(p,x):p.write_text(json.dumps(x,indent=2,sort_keys=True,ensure_ascii=False)+"\n",encoding="utf-8")
SOURCES={
 "CANCUN_2008":dict(event="2008 Cancun Challenge",primary="https://golobos.com/news/2008/09/25/209056311",
 secondary="https://godrakebulldogs.com/news/2008/11/25/3623078.aspx",
 basis="New Mexico exact 2008 edition plus Drake participant: 29/30 November games at Moon Palace Resort in Cancun; venue room unestablished; outside-USA location-first rule"),
 "HOUSTON_2020":dict(event="2020-21 UNM displaced neutral games at Rice",primary="https://storage.googleapis.com/golobos-prod/2021/11/3bc8f8ba-2022mbb_recordbook.pdf",
 secondary="https://golobos.com/news/2020/12/15/lobos-add-letourneau-to-schedule-for-thursday",
 basis="New Mexico 2021-22 official 2020-21 review explicitly identifies Dec 15,17 Tudor Fieldhouse Houston; UNM contemporaneous LeTourneau announcement corroborates"),
 "LUBBOCK_2020":dict(event="2020-21 UNM displaced neutral home series in Lubbock",primary="https://storage.googleapis.com/golobos-prod/2021/11/3bc8f8ba-2022mbb_recordbook.pdf",
 secondary="https://golobos.com/news/2020/12/30/lobos-to-host-nevada-in-lubbock-on-nye",
 basis="New Mexico institutional 2020-21 game-level review: Dec 31 and Jan 2,6,8 Rip Griffin Center Lubbock; New Mexico event announcement corroborates"),
 "STGEORGE_2021":dict(event="2020-21 UNM displaced neutral San Jose State series",primary="https://storage.googleapis.com/golobos-prod/2021/11/3bc8f8ba-2022mbb_recordbook.pdf",
 secondary="https://golobos.com/news/2021/01/20/lobos-to-take-on-sjsu-in-utah-thursday",
 basis="New Mexico institutional game #13/14 identifies Jan 21/23 Burns Arena St George; advance announcement names same site"),
 "AIRFORCE_2021":dict(event="2020-21 UNM displaced neutral Wyoming series",primary="https://storage.googleapis.com/golobos-prod/2021/11/3bc8f8ba-2022mbb_recordbook.pdf",
 secondary="https://gowyo.com/news/2021/2/15/mens-basketball-cowboys-open-series-with-lobos-on-wednesday.aspx",
 basis="New Mexico institutional game #17/18 cites Feb 17/19 Clune Arena, USAFA; Wyoming official advance confirms Feb 17 moved to Air Force")
}
# Five exact event-class researched physical-site assignments; Cancun outside-USA room remains unknown.
SITES={
 "CANCUN_2008":("Moon Palace Resort","Cancun","Quintana Roo","Mexico",""),
 "HOUSTON_2020":("Tudor Fieldhouse","Houston","TX","USA","autry-court"),
 "LUBBOCK_2020":("Rip Griffin Center","Lubbock","TX","USA","rip-griffin-center"),
 "STGEORGE_2021":("Burns Arena","St. George","UT","USA","burns-arena-st-george"),
 "AIRFORCE_2021":("Clune Arena","Colorado Springs","CO","USA","clune-arena")
}
DECISIONS={
 "NM-2008-09-0006":("2008-11-29","VCU","CANCUN_2008"),
 "NM-2008-09-0007":("2008-11-30","Drake","CANCUN_2008"),
 "NM-2020-21-0002":("2020-12-15","Our Lady of the Lake","HOUSTON_2020"),
 "NM-2020-21-0003":("2020-12-17","LeTourneau","HOUSTON_2020"),
 "NM-2020-21-0006":("2020-12-31","Nevada","LUBBOCK_2020"),
 "NM-2020-21-0007":("2021-01-02","Nevada","LUBBOCK_2020"),
 "NM-2020-21-0008":("2021-01-06","Utah State","LUBBOCK_2020"),
 "NM-2020-21-0009":("2021-01-08","Utah State","LUBBOCK_2020"),
 "NM-2020-21-0013":("2021-01-21","San Jose State","STGEORGE_2021"),
 "NM-2020-21-0014":("2021-01-23","San Jose State","STGEORGE_2021"),
 "NM-2020-21-0017":("2021-02-17","Wyoming","AIRFORCE_2021"),
 "NM-2020-21-0018":("2021-02-19","Wyoming","AIRFORCE_2021")
}
assert len(DECISIONS)==12 and len(SOURCES)==5 and len(SITES)==5
status=json.loads((P/"stage3a3-tier2-status.json").read_text())
assert status["state"]=="TRANCHE2_COMPLETE_TIER2_IN_PROGRESS"
assert status["remaining_neutral"]==61 and status["remaining_modern"]==19 and status["remaining_historical"]==42
assert status["immutable_research_base_sha"]==BASE
manifest=json.loads((P/"checkpoint-content-hashes.json").read_text())
assert manifest["kind"]=="NEW_MEXICO_STAGE3A3_TIER2_TRANCHE2_CHECKPOINT_V1"
assert manifest["parent_research_commit_sha"]=="e80bc8014040fc27f071f4684edfd74801763267"
for f in manifest["files"]:
 p=P/f["path"]
 assert len(p.read_bytes())==f["bytes"] and sha(p)==f["sha256"],f["path"]
parent_ledger=P/"stage3a3-tier2-working-ledger.csv"
cols,parents=csvread(parent_ledger)
assert len(parents)==2891
old={r["research_game_id"]:r for r in parents}
assert len(old)==2891
q=json.loads((P/"remaining-neutral-queue.json").read_text())
assert len(q)==61 and set(DECISIONS)<={r["research_game_id"] for r in q}
_,registry_rows=csvread(Path(".exact-main/data/reference/venues.csv"))
registry={r["venue_key"]:r for r in registry_rows}
assert {k:registry[k]["venue_id"] for k in ("autry-court","rip-griffin-center","burns-arena-st-george","clune-arena")}=={
"autry-court":"VEN-000554","rip-griffin-center":"VEN-000989","burns-arena-st-george":"VEN-001147","clune-arena":"VEN-000497"}
assert registry["autry-court"]["display_name"]=="Autry Court"
assert registry["autry-court"]["city"]=="Houston" and registry["autry-court"]["state"]=="TX"
assert registry["rip-griffin-center"]["city"]=="Lubbock"
assert registry["burns-arena-st-george"]["city"]=="St. George"
assert registry["clune-arena"]["city"]=="Colorado Springs"
assert not O.exists()
O.mkdir(parents=True)
rows=[dict(r) for r in parents]
for r in rows:r["stage3a3_tranche3_resolution_note"]=""
idx={r["research_game_id"]:r for r in rows}
evidence=[]
for game_id,(day,opponent,family) in DECISIONS.items():
 r=idx[game_id]
 assert r["source_game_date"]==day and r["canonical_opponent_name"]==opponent
 assert r["site_type"]=="NEUTRAL" and r["game_type"]=="REGULAR_SEASON"
 assert r["source_site_token"].strip().lower()=="vs"
 for fld in ("curated_venue_name","curated_venue_city","curated_venue_state","curated_venue_country","accepted_venue_key","curation_provenance","site_research_status","site_research_basis"):
  assert not r[fld],(game_id,fld,r[fld])
 name,city,state,country,venue_key=SITES[family]
 src=SOURCES[family]
 r.update(curated_venue_name=name,curated_venue_city=city,curated_venue_state=state,
  curated_venue_country=country,accepted_venue_key=venue_key,
  curation_provenance=src["primary"]+" | "+src["secondary"],
  stage3a3_tranche3_resolution_note=src["basis"])
 evidence.append(dict(research_game_id=game_id,game_date=day,opponent=opponent,
 event=src["event"],venue_name=name,city=city,state=state,country=country,
 accepted_venue_key=venue_key,venue_id=registry[venue_key]["venue_id"] if venue_key else "",
 primary_source=src["primary"],corroboration=src["secondary"],site_basis=src["basis"],
 complete_for_stage3a3=True,exact_internal_room_known=False if not venue_key else True))
newcols=cols+["stage3a3_tranche3_resolution_note"]
csvwrite(O/"stage3a3-tier2-working-ledger.csv",newcols,rows)
_,check=csvread(O/"stage3a3-tier2-working-ledger.csv")
assert len(check)==2891
allowed_regular={"curated_venue_name","curated_venue_city","curated_venue_state","curated_venue_country","accepted_venue_key","curation_provenance"}
for r in check:
 gid=r["research_game_id"]
 delta={f for f in cols if old[gid][f]!=r[f]}
 if gid not in DECISIONS:
  assert not delta and not r["stage3a3_tranche3_resolution_note"],gid
 elif gid.startswith("NM-2008"):
  assert delta==allowed_regular-{"accepted_venue_key"},(gid,delta)
 else:
  assert delta==allowed_regular,(gid,delta)
assert sum(r["game_type"]=="REGULAR_SEASON" and r["site_type"]=="NEUTRAL" for r in check)==99
assert sum(r["game_type"]=="REGULAR_SEASON" and r["site_type"]=="HOME" for r in check)==1564
assert sum(r["game_type"]=="REGULAR_SEASON" and r["site_type"]=="UNKNOWN" for r in check)==2
vh,vr=csvread(P/"stage4-authoring/venues.csv")
assert len(vr)==16 and not ({x[4] for x in SITES.values() if x[4]} & {v["venue_key"] for v in vr})
cap=O/"stage4-authoring"
cap.mkdir()
for n in ("opponents.csv","institutional-scope.json"):
 (cap/n).write_bytes((P/"stage4-authoring"/n).read_bytes())
for family,(name,city,state,country,key) in SITES.items():
 if not key:
  continue # Source establishes Moon Palace resort, NOT the registered ballroom.
 games=[x for x in evidence if x["accepted_venue_key"]==key]
 assert games
 globalvenue=registry[key]
 vu=dict.fromkeys(vh,"")
 vu.update(source_program_key="new-mexico",venue_key=key,venue_id=globalvenue["venue_id"],
 canonical_name=globalvenue["display_name"],
 aliases="Tudor Fieldhouse" if key=="autry-court" else "",
 city=city,state=state,venue_type="arena",
 games_currently_assigned=str(len(games)),
 first_assigned_game=min(x["game_date"] for x in games),
 last_assigned_game=max(x["game_date"] for x in games),
 site_rule="Exact game-specific 2020-21 institutional review; no inferred HOME affiliation",
 source_basis=SOURCES[family]["primary"]+" | "+SOURCES[family]["secondary"]+(" | https://riceowls.com/sports/2018/7/17/facilities-autry-court-html" if key=="autry-court" else ""),
 notes="Reused existing protected-main physical venue key; 2020-21 neutral-site games. Tudor Fieldhouse is renovated Autry Court same building." if key=="autry-court" else "Reused existing protected-main physical venue key; 2020-21 neutral-site games.")
 vr.append(vu)
csvwrite(cap/"venues.csv",vh,vr)
vh2,vr2=csvread(cap/"venues.csv")
assert vh==vh2 and vr2[:16]==csvread(P/"stage4-authoring/venues.csv")[1]
assert len(vr2)==20 and len({x["venue_key"] for x in vr2})==20
assert sum(int(x["games_currently_assigned"]) for x in vr2[3:])==38+10
residual=[x for x in q if x["research_game_id"] not in DECISIONS]
assert len(residual)==49 and sum(int(x["season"][:4])>=1996 for x in residual)==7
assert sum(int(x["season"][:4])<1996 for x in residual)==42
jd(O/"remaining-neutral-queue.json",residual)
jd(O/"stage3a3-tier2-tranche3-evidence.json",evidence)
jd(O/"source-family-audit.json",[dict(family=k,**v) for k,v in SOURCES.items()])
st=dict(schema_version=1,school_key="new-mexico",kind="NEW_MEXICO_STAGE3A3_TIER2_TRANCHE3_STATUS_V1",
 state="TRANCHE3_COMPLETE_TIER2_IN_PROGRESS",immutable_research_base_sha=BASE,
 parent_research_commit_sha=PARENT,parent_checkpoint=P.name,parent_ledger_sha256=sha(parent_ledger),
 total_accepted_games=2891,regular_season_neutral=99,
 prior_tier2_complete=38,tranche3_new_exact_venue=10,tranche3_new_overseas_resort_locality=2,
 tier2_cumulative_site_complete=50,tier2_cumulative_exact_venue=48,
 new_venue_identities=0,reused_registered_venue_keys=4,
 remaining_total=49,remaining_modern=7,remaining_historical=42,
 remaining_han_unknown=2,preserved_home=1564,
 retained_room_unknown_cancun=2,venue_key_unassigned_cancun=2,
 next_bounded_assignment="Stage 3A-3 Tier 2 residual recurring event-family disposition",
 protected_main_mutated=False,stage3a4_started=False,stage3b_started=False)
jd(O/"stage3a3-tier2-status.json",st)
(O/"README.md").write_text(
 "# New Mexico — Stage 3A-3 Tier 2 checkpoint 0016\n\n"+
 "Parent Research commit: "+PARENT+". Immutable research base: "+BASE+".\n\n"+
 "Same Research lane: a coherent institutional exact-venue/site evidence tranche.\n"+
 "2020-21 relocated neutral games: 10 exact game venues at Tudor Fieldhouse (Rice's Autry Court), Rip Griffin Center, Burns Arena and Clune Arena.\n"+
 "2008 Cancun Challenge: two games at Moon Palace Resort in Cancun, Quintana Roo, Mexico; the precise room is not evidenced, and the protected venue key 'Galactic Ballroom at Moon Palace Resort' was NOT inferred.\n"+
 "All existing physical venue identities reused, zero new/shared venue keys; no owner gate needed.\n"+
 "Full 2,891-game ledger, score/opponent/date/source, H/A/N and 1,564 HOME dispositions preserved exactly.\n"+
 "Two Arizona UNKNOWN H/A/N and 113 historical researched-unresolved HOME buildings remain unchanged.\n"+
 "Fifty modern neutral sites completed cumulatively; 7 modern + 42 historical regular-season neutral sites remain.\n"+
 "Tier 2 still open. Do not enter modern one-offs, historical venue enrichment or Stage 3B without separate proper boundary.\n",encoding="utf-8")
files=[]
for f in sorted(O.rglob("*")):
 if f.is_file() and f.name!="checkpoint-content-hashes.json":
  b=f.read_bytes();files.append(dict(path=f.relative_to(O).as_posix(),bytes=len(b),sha256=hashlib.sha256(b).hexdigest()))
jd(O/"checkpoint-content-hashes.json",dict(schema_version=1,kind="NEW_MEXICO_STAGE3A3_TIER2_TRANCHE3_CHECKPOINT_V1",
 parent_checkpoint=P.name,parent_research_commit_sha=PARENT,research_base_sha=BASE,
 parent_ledger_sha256=sha(parent_ledger),state=st["state"],files=files))
print(json.dumps(st,indent=2,sort_keys=True))
