#!/usr/bin/env python3
"""New Mexico Stage 3A-3 Tier 3: five exact modern neutral one-offs. Disposable runner."""
import csv,hashlib,json
from pathlib import Path

ROOT=Path("research/new-mexico/checkpoints")
PRE=ROOT/"0017-stage3a3-tier2-modern-recurring-complete"
OUT=ROOT/"0018-stage3a3-tier3-modern-oneoffs-complete"
BASE="242370fc551fd749c157c74d92917ddfafbe40e0"
PARENT="7b14a6885078f7cda67b6da39c6b97a136543739"
GAMES={
 "NM-2009-10-0010":dict(date="2009-12-12",season="2009-10",opponent="Texas A&M",score=("84","81"),
  key="toyota-center",venue_dated="Toyota Center",event="Neutral nonconference game in Houston",
  official_game_url="https://12thman.com/news/2009/12/12/texas-am-nipped-by-new-mexico-84-81",
  official_other_url="https://12thman.com/news/2009/07/22/2009-10-mens-basketball-schedule-features-16-home-games-76-classic",
  physical_identity_url="",reason="Texas A&M official Dec 12 2009 recap explicitly confirms Toyota Center in Houston; A&M pre-season schedule independently identifies venue"),
 "NM-2013-14-0009":dict(date="2013-12-14",season="2013-14",opponent="Kansas",score=("63","80"),
  key="t-mobile-center",venue_dated="Sprint Center",event="Kansas City Shootout",
  official_game_url="https://kuathletics.com/news/2013/12/14/jayhawk-big-mens-second-half-surge-powers-ku-past-lobos-80-63",
  official_other_url="https://golobos.com/news/2013/12/14/209342212",
  physical_identity_url="https://www.t-mobile.com/news/un-carrier/t-mobile-center",
  reason="KU 2013 exact-game recap explicitly names Sprint Center in Kansas City; T-Mobile official 2020 notice proves Sprint Center is same physical facility as T-Mobile Center"),
 "NM-2013-14-0011":dict(date="2013-12-21",season="2013-14",opponent="Marquette",score=("75","68"),
  key="mgm-grand-garden-arena",venue_dated="MGM Grand Garden Arena",event="2013 MGM Grand Showcase",
  official_game_url="https://gomarquette.com/news/2013/7/24/MGM_Grand_Showcase_To_Benefit_Coaches_vs_Cancer",
  official_other_url="https://www.bdglobalsports.com/mgm-grand-showcase-doubleheader-announced/",
  physical_identity_url="",
  reason="2013 organizer/Marquette official event announcement explicitly identifies MGM Grand Garden Arena for exact New Mexico–Marquette matchup; conflicting third-party South Point listing discarded"),
 "NM-2018-19-0007":dict(date="2018-12-07",season="2018-19",opponent="Saint Mary's",score=("60","85"),
  key="crypto-com-arena",venue_dated="STAPLES Center",event="2018 Basketball Hall of Fame Classic",
  official_game_url="https://smcgaels.com/news/2018/12/7/mens-basketball-mbb-ford-strong-defense-help-gaels-run-past-lobos",
  official_other_url="https://smcgaels.com/sports/mens-basketball/stats/2018/new-mexico/boxscore/5640",
  physical_identity_url="https://www.nhl.com/news/crypto-com-arena-new-name-for-kings-home-arena-328054224",
  reason="Saint Mary's official Dec 7 2018 recap and box score identify 85–60 final at STAPLES Center; NHL 2021 announcement verifies renamed Crypto.com Arena is same physical venue; UNM prose recap has a score typo and is not used to revise score"),
 "NM-2024-25-0002":dict(date="2024-11-08",season="2024-25",opponent="UCLA",score=("72","64"),
  key="lees-family-forum",venue_dated="Lee's Family Forum",event="2024 Las Vegas Hoopfest",
  official_game_url="https://uclabruins.com/news/2024/11/08/no-22-ucla-falls-to-new-mexico-72-64",
  official_other_url="https://uclabruins.com/news/2024/08/26/mens-basketball-to-face-new-mexico-in-henderson-nevada",
  physical_identity_url="",reason="UCLA official exact-game recap and edition preview explicitly assign Nov 8 2024 neutral matchup to Lee's Family Forum in Henderson")
}
assert len(GAMES)==5
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
 with p.open(encoding="utf-8",newline="") as f:
  d=csv.DictReader(f);return d.fieldnames,list(d)
def write(p,fields,rows):
 with p.open("w",encoding="utf-8",newline="") as f:
  d=csv.DictWriter(f,fieldnames=fields,lineterminator="\n");d.writeheader();d.writerows(rows)
def save(p,obj):p.write_text(json.dumps(obj,indent=2,sort_keys=True,ensure_ascii=False)+"\n",encoding="utf-8")

parent_status=json.loads((PRE/"stage3a3-tier2-status.json").read_text())
assert parent_status["state"]=="TIER2_COMPLETE_TIER3_NOT_STARTED"
assert parent_status["immutable_research_base_sha"]==BASE
assert parent_status["remaining_total"]==47 and parent_status["remaining_modern_oneoffs"]==5
assert parent_status["remaining_historical"]==42 and parent_status["remaining_modern_recurring"]==0
assert parent_status["tier2_cumulative_site_complete"]==52
pm=json.loads((PRE/"checkpoint-content-hashes.json").read_text())
assert pm["kind"]=="NEW_MEXICO_STAGE3A3_TIER2_CLOSEOUT_CHECKPOINT_V1"
assert pm["research_base_sha"]==BASE and pm["parent_research_commit_sha"]=="6e99f32dc152e028f0906956776b4ea03298c812"
for f in pm["files"]:
 p=PRE/f["path"]
 assert len(p.read_bytes())==f["bytes"] and sha(p)==f["sha256"],f["path"]
p_ledger=PRE/"stage3a3-tier2-working-ledger.csv"
cols,oldrows=read(p_ledger)
assert len(oldrows)==2891 and len({r["research_game_id"] for r in oldrows})==2891
oldidx={r["research_game_id"]:r for r in oldrows}
queue=json.loads((PRE/"remaining-neutral-queue.json").read_text())
oneoffs=json.loads((PRE/"tier2-modern-oneoff-classification.json").read_text())
assert len(queue)==47 and len({x["research_game_id"] for x in queue})==47
assert len(oneoffs)==5 and {x["research_game_id"] for x in oneoffs}==set(GAMES)
assert all(x["classification"]=="STAGE_3A3_TIER_3_MODERN_ONEOFF" and not x["venue_research_started"] for x in oneoffs)
assert {r["research_game_id"] for r in queue if int(r["season"][:4])>=1996}==set(GAMES)
_,basereg=read(Path(".exact-main/data/reference/venues.csv"))
registry={x["venue_key"]:x for x in basereg}
assert {key:registry[key]["venue_id"] for key in {g["key"] for g in GAMES.values()}}=={
 "toyota-center":"VEN-000213",
 "t-mobile-center":"VEN-000202",
 "mgm-grand-garden-arena":"VEN-000133",
 "crypto-com-arena":"VEN-000051",
 "lees-family-forum":"VEN-000399"
}
assert all(registry[k]["city"] and registry[k]["state"] for k in {g["key"] for g in GAMES.values()})
assert not OUT.exists()
OUT.mkdir(parents=True)
rows=[dict(x) for x in oldrows]
newcol="stage3a3_tier3_research_note"
assert newcol not in cols
for row in rows:row[newcol]=""
idx={x["research_game_id"]:x for x in rows}
audit=[]
for gid,d in GAMES.items():
 row=idx[gid];ref=registry[d["key"]]
 assert row["source_game_date"]==d["date"] and row["season"]==d["season"]
 assert row["canonical_opponent_name"]==d["opponent"]
 assert row["new_mexico_points"]==d["score"][0] and row["opponent_points"]==d["score"][1]
 assert row["game_type"]=="REGULAR_SEASON" and row["site_type"]=="NEUTRAL"
 assert row["source_site_token"].strip().lower()=="vs"
 for f in ("curated_venue_name","curated_venue_city","curated_venue_state","curated_venue_country","accepted_venue_key","curation_provenance","site_research_status","site_research_basis"):
  assert not row[f],(gid,f,row[f])
 provenance=" | ".join(filter(None,[d["official_game_url"],d["official_other_url"],d["physical_identity_url"]]))
 row.update(curated_venue_name=ref["display_name"],curated_venue_city=ref["city"],
  curated_venue_state=ref["state"],curated_venue_country="USA",
  accepted_venue_key=d["key"],curation_provenance=provenance,
  stage3a3_tier3_research_note=d["reason"])
 audit.append(dict(research_game_id=gid,season=d["season"],date=d["date"],opponent=d["opponent"],
  score="-".join(d["score"]),event=d["event"],source_era_venue_name=d["venue_dated"],
  physical_venue_key=d["key"],venue_id=ref["venue_id"],canonical_venue_name=ref["display_name"],
  venue_city=ref["city"],venue_state=ref["state"],venue_country="USA",
  official_game_or_event_url=d["official_game_url"],official_confirmation_url=d["official_other_url"],
  physical_rename_proof=d["physical_identity_url"],evidence_reason=d["reason"]))
write(OUT/"stage3a3-tier3-working-ledger.csv",cols+[newcol],rows)
newcols,actual=read(OUT/"stage3a3-tier3-working-ledger.csv")
assert newcols==cols+[newcol] and len(actual)==2891
allowed={"curated_venue_name","curated_venue_city","curated_venue_state","curated_venue_country","accepted_venue_key","curation_provenance"}
for row in actual:
 gid=row["research_game_id"]
 delta={f for f in cols if row[f]!=oldidx[gid][f]}
 assert delta==(allowed if gid in GAMES else set()),(gid,delta)
 assert bool(row[newcol])==(gid in GAMES)
assert sum(r["game_type"]=="REGULAR_SEASON" and r["site_type"]=="NEUTRAL" for r in actual)==99
assert sum(r["game_type"]=="REGULAR_SEASON" and r["site_type"]=="HOME" for r in actual)==1564
assert sum(r["game_type"]=="REGULAR_SEASON" and r["site_type"]=="UNKNOWN" for r in actual)==2
assert sum(r["game_type"]!="REGULAR_SEASON" for r in actual)==164
vh,vr=read(PRE/"stage4-authoring/venues.csv")
assert len(vr)==22
vmap={x["venue_key"]:x for x in vr}
assert len(vmap)==22 and set(vmap).intersection({x["key"] for x in GAMES.values()})=={"t-mobile-center","lees-family-forum"}
cap=OUT/"stage4-authoring"
cap.mkdir()
for f in ("opponents.csv","institutional-scope.json"):
 (cap/f).write_bytes((PRE/"stage4-authoring"/f).read_bytes())
for gid,d in GAMES.items():
 k=d["key"];g=registry[k]
 if k in vmap:
  prior=vmap[k]
  assert prior["games_currently_assigned"]==("2" if k=="t-mobile-center" else "4")
  prior["games_currently_assigned"]=str(int(prior["games_currently_assigned"])+1)
  prior["first_assigned_game"]=min(prior["first_assigned_game"],d["date"])
  prior["last_assigned_game"]=max(prior["last_assigned_game"],d["date"])
  if d["venue_dated"]!=g["display_name"]:
   al=[x for x in prior["aliases"].split("|") if x]
   if d["venue_dated"] not in al:al.append(d["venue_dated"])
   prior["aliases"]="|".join(al)
  prior["source_basis"]+=" | "+d["official_game_url"]+" | "+d["official_other_url"]
  if d["physical_identity_url"]:prior["source_basis"]+=" | "+d["physical_identity_url"]
  prior["notes"]+=" | Tier 3 exact-game additional assignment "+gid
 else:
  row=dict.fromkeys(vh,"")
  row.update(source_program_key="new-mexico",venue_key=k,
   venue_id=g["venue_id"],canonical_name=g["display_name"],
   aliases=d["venue_dated"] if d["venue_dated"]!=g["display_name"] else "",
   city=g["city"],state=g["state"],venue_type="arena",
   games_currently_assigned="1",first_assigned_game=d["date"],last_assigned_game=d["date"],
   site_rule="Modern exact-game institutional/event evidence; not inferred from geography or dates",
   source_basis=" | ".join(filter(None,[d["official_game_url"],d["official_other_url"],d["physical_identity_url"]])),
   notes="Existing research-base physical venue identity reused for exact neutral game "+gid)
  vr.append(row)
write(cap/"venues.csv",vh,vr)
_,newvr=read(cap/"venues.csv")
assert len(newvr)==25 and len({r["venue_key"] for r in newvr})==25
oldvr=read(PRE/"stage4-authoring/venues.csv")[1]
for before,after in zip(oldvr,newvr):
 if before["venue_key"] not in {"lees-family-forum","t-mobile-center"}:
  assert before==after,before["venue_key"]
 else:
  assert after["games_currently_assigned"]==str(int(before["games_currently_assigned"])+1)
assert sum(int(x["games_currently_assigned"]) for x in newvr[3:])==55
qout=[r for r in queue if r["research_game_id"] not in GAMES]
assert len(qout)==42 and all(int(r["season"][:4])<1996 for r in qout)
save(OUT/"remaining-neutral-queue.json",qout)
save(OUT/"tier3-five-oneoff-venue-evidence.json",audit)
save(OUT/"tier3-completed-dispositions.json",[
 dict(research_game_id=x["research_game_id"],disposition="ACCEPTED_EXACT_NEUTRAL_VENUE",
 event=x["event"],venue_key=x["physical_venue_key"],venue_id=x["venue_id"])
 for x in audit])
status=dict(schema_version=1,kind="NEW_MEXICO_STAGE3A3_TIER3_CLOSEOUT_V1",school_key="new-mexico",
 state="TIER3_COMPLETE_TIER4_NOT_STARTED",
 immutable_research_base_sha=BASE,parent_research_commit_sha=PARENT,parent_checkpoint=PRE.name,
 parent_ledger_sha256=sha(p_ledger),total_accepted_games=2891,
 regular_season_neutral=99,modern_neutral_site_complete=57,
 modern_with_exact_physical_venue=55,modern_with_location_only_outside_us=2,
 tier3_new_exact_venue=5,tier3_research_unknown=0,
 remaining_modern=0,remaining_historical=42,remaining_total=42,
 preserved_home=1564,preserved_unknown_han=2,preserved_postseason=164,
 stage4_venue_rows=25,registered_global_venue_id_changes=0,
 stage3a3_tier4_started=False,stage3a4_started=False,stage3b_started=False,
 protected_main_mutated=False,next_bounded_assignment="Stage 3A-3 Tier 4 — one historical neutral location-enrichment pass (42 games)")
save(OUT/"stage3a3-tier3-status.json",status)
(OUT/"README.md").write_text(
 "# New Mexico — Stage 3A-3 Tier 3 COMPLETE checkpoint 0018\n\n"
 "Research parent: "+PARENT+". Immutable research base: "+BASE+".\n\n"
 "Five modern one-off neutral games independently researched to exact physical venue: 2009 Texas A&M/Toyota Center Houston; 2013 Kansas/Sprint Center now T-Mobile Center; 2013 Marquette/MGM Grand Garden Arena; 2018 Saint Mary's/STAPLES Center now Crypto.com Arena; 2024 UCLA/Lee's Family Forum.\n"
 "Each site follows exact-game/edition institutional evidence. Renamed physical sites reuse protected-base keys. Conflicting scraped Marquette South Point listing rejected by direct event promoter announcement. 2018 Saint Mary's accepted 85-60 source score retained despite a prose typo in New Mexico game recap.\n"
 "Full game ledger 2,891 rows; exactly five site/provenance rows changed. Accepted scores/dates/opponent/game type/HAN/source literals unchanged.\n"
 "Stage 4 opponent and scope capsule files byte-identical; 25 venue rows including three new source-school venue usages of already registered physical identities and two updated prior usages.\n"
 "All 57 modern neutral rows are complete for Stage 3A-3 (55 exact physical venues, two Mexican resort locality-only under overseas policy). The remaining 42 historical neutral rows are reserved for one location-enrichment pass in Tier 4.\n"
 "1,564 HOME assignments; two 1919-20 Arizona UNKNOWN H/A/N classifications and 113 historical researched-unresolved HOME buildings preserved. No owner gate, protected main change, Stage 3A-4, Stage 3B or historical neutral research.\n",encoding="utf-8")
files=[]
for p in sorted(OUT.rglob("*")):
 if p.is_file() and p.name!="checkpoint-content-hashes.json":
  data=p.read_bytes()
  files.append(dict(path=p.relative_to(OUT).as_posix(),bytes=len(data),sha256=hashlib.sha256(data).hexdigest()))
save(OUT/"checkpoint-content-hashes.json",dict(schema_version=1,
 kind="NEW_MEXICO_STAGE3A3_TIER3_CLOSEOUT_CHECKPOINT_V1",
 research_base_sha=BASE,parent_research_commit_sha=PARENT,parent_checkpoint=PRE.name,
 parent_ledger_sha256=sha(p_ledger),status=status["state"],files=files))
print(json.dumps(status,sort_keys=True,indent=2))
