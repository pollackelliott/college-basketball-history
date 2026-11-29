#!/usr/bin/env python3
"""New Mexico Stage 3A-3 Tier 2 recurring-event closeout (two exact-edition games)."""
import csv,hashlib,json
from pathlib import Path
B=Path("research/new-mexico/checkpoints")
P=B/"0016-stage3a3-tier2-pandemic-cancun-tranche3"
O=B/"0017-stage3a3-tier2-modern-recurring-complete"
RESEARCH="6e99f32dc152e028f0906956776b4ea03298c812"
BASE="242370fc551fd749c157c74d92917ddfafbe40e0"
F={
 "NM-2011-12-0010":dict(date="2011-12-17",opponent="Oklahoma State",season="2011-12",score=("66","56"),
  event="76th All-College Basketball Classic",venue_key="paycom-center",
  dated_name="Chesapeake Energy Arena",
  primary="https://okstate.com/sports/mens-basketball/stats/2011/new-mexico/boxscore/1121",
  secondary="https://okstate.com/news/2011/8/29/Oklahoma_State_Announces_Basketball_Schedule",
  physical_identity="https://www.okc.gov/Infrastructure-Development/Current-Infrastructure-Projects/MAPS-History/Original-MAPS/Paycom-Center",
  reason="Exact 2011 New Mexico vs Oklahoma State box plus Oklahoma State 76th All-College 2011 edition identifies Chesapeake Energy Arena, same physical building renamed Paycom Center in 2021."),
 "NM-2022-23-0010":dict(date="2022-12-12",opponent="San Francisco",season="2022-23",score=("67","64"),
  event="2022 Jack Jones Hoopfest",venue_key="michelob-ultra-arena",
  dated_name="Michelob ULTRA Arena",
  primary="https://golobos.com/news/2022/12/12/lobos-rally-for-67-64-win-over-usf-at-jack-jones-hoopfest",
  secondary="https://usfdons.com/news/2022/12/12/mens-basketball-dons-fall-to-lobos-in-las-vegas",
  physical_identity="https://www.prnewswire.com/news-releases/mandalay-bay-and-anheuser-busch-announce-multi-year-naming-rights-partnership-for-sports-and-entertainment-venue-301226924.html",
  reason="Exact New Mexico and San Francisco institutional Dec 12 2022 game accounts identify Michelob ULTRA Arena at Mandalay Bay.")
}
ONEOFFS={
 "NM-2009-10-0010":"2009-12-12 Texas A&M standalone neutral matchup; no recurring-event annotation",
 "NM-2013-14-0009":"2013-12-14 Kansas standalone neutral matchup; no recurring-event annotation",
 "NM-2013-14-0011":"2013-12-21 Marquette standalone neutral matchup; annotation is a numbered footnote only",
 "NM-2018-19-0007":"2018-12-07 Saint Mary's standalone neutral matchup; no recurring-event annotation",
 "NM-2024-25-0002":"2024-11-08 UCLA standalone neutral matchup; no recurring-event annotation"
}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
 with p.open(encoding="utf-8",newline="") as f:
  x=csv.DictReader(f)
  return x.fieldnames,list(x)
def write(p,cols,rows):
 with p.open("w",encoding="utf-8",newline="") as f:
  w=csv.DictWriter(f,fieldnames=cols,lineterminator="\n")
  w.writeheader();w.writerows(rows)
def save(p,x):p.write_text(json.dumps(x,sort_keys=True,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
previous=json.loads((P/"stage3a3-tier2-status.json").read_text())
assert previous["state"]=="TRANCHE3_COMPLETE_TIER2_IN_PROGRESS"
assert previous["remaining_total"]==49 and previous["remaining_modern"]==7 and previous["remaining_historical"]==42
assert previous["immutable_research_base_sha"]==BASE
assert previous["tier2_cumulative_site_complete"]==50 and previous["tier2_cumulative_exact_venue"]==48
pm=json.loads((P/"checkpoint-content-hashes.json").read_text())
assert pm["kind"]=="NEW_MEXICO_STAGE3A3_TIER2_TRANCHE3_CHECKPOINT_V1"
assert pm["research_base_sha"]==BASE
assert pm["parent_research_commit_sha"]=="1342504538023df81bd57b17606c5b49df6c0998"
for entry in pm["files"]:
 p=P/entry["path"]
 assert len(p.read_bytes())==entry["bytes"] and sha(p)==entry["sha256"],entry["path"]
parent_ledger=P/"stage3a3-tier2-working-ledger.csv"
cols,original=read(parent_ledger)
assert len(original)==2891 and len({r["research_game_id"] for r in original})==2891
original_byid={r["research_game_id"]:r for r in original}
queue=json.loads((P/"remaining-neutral-queue.json").read_text())
assert len(queue)==49
assert len({r["research_game_id"] for r in queue})==49
modern={r["research_game_id"] for r in queue if int(r["season"][:4])>=1996}
historical={r["research_game_id"] for r in queue if int(r["season"][:4])<1996}
assert len(modern)==7 and len(historical)==42
assert set(F)|set(ONEOFFS)==modern
_,rr=read(Path(".exact-main/data/reference/venues.csv"))
registry={x["venue_key"]:x for x in rr}
assert registry["paycom-center"]["venue_id"]=="VEN-000162"
assert registry["paycom-center"]["display_name"]=="Paycom Center"
assert registry["paycom-center"]["city"]=="Oklahoma City" and registry["paycom-center"]["state"]=="OK"
assert registry["michelob-ultra-arena"]["venue_id"]=="VEN-000135"
assert registry["michelob-ultra-arena"]["display_name"]=="Michelob ULTRA Arena"
assert registry["michelob-ultra-arena"]["city"]=="Las Vegas" and registry["michelob-ultra-arena"]["state"]=="NV"
assert not O.exists()
O.mkdir(parents=True)
rows=[dict(x) for x in original]
new_column="stage3a3_tier2_closeout_note"
assert new_column not in cols
for r in rows:r[new_column]=""
idx={x["research_game_id"]:x for x in rows}
evidence=[]
for gid,v in F.items():
 row=idx[gid]
 assert row["source_game_date"]==v["date"] and row["canonical_opponent_name"]==v["opponent"] and row["season"]==v["season"]
 assert (row["new_mexico_points"],row["opponent_points"])==v["score"]
 assert row["game_type"]=="REGULAR_SEASON" and row["site_type"]=="NEUTRAL"
 assert row["source_site_token"].strip().lower()=="vs"
 for k in ("curated_venue_name","curated_venue_city","curated_venue_state","curated_venue_country","accepted_venue_key","curation_provenance","site_research_status","site_research_basis"):
  assert not row[k],(gid,k,row[k])
 ref=registry[v["venue_key"]]
 row.update(curated_venue_name=ref["display_name"],
   curated_venue_city=ref["city"],curated_venue_state=ref["state"],curated_venue_country="USA",
   accepted_venue_key=v["venue_key"],
   curation_provenance=v["primary"]+" | "+v["secondary"]+" | "+v["physical_identity"],
   stage3a3_tier2_closeout_note=v["reason"])
 evidence.append(dict(research_game_id=gid,game_date=v["date"],opponent=v["opponent"],
   score="-".join(v["score"]),event=v["event"],venue_name_at_game=v["dated_name"],
   accepted_venue_key=v["venue_key"],venue_id=ref["venue_id"],canonical_venue_name=ref["display_name"],
   city=ref["city"],state=ref["state"],country="USA",primary_source=v["primary"],
   corroborating_source=v["secondary"],physical_identity_source=v["physical_identity"],
   site_reason=v["reason"]))
write(O/"stage3a3-tier2-working-ledger.csv",cols+[new_column],rows)
ncols,actual=read(O/"stage3a3-tier2-working-ledger.csv")
assert ncols==cols+[new_column] and len(actual)==2891
allowed={"curated_venue_name","curated_venue_city","curated_venue_state","curated_venue_country","accepted_venue_key","curation_provenance"}
diffs=[]
for row in actual:
 gid=row["research_game_id"]
 delta={k for k in cols if row[k]!=original_byid[gid][k]}
 if delta:diffs.append(gid)
 assert delta==(allowed if gid in F else set()),(gid,delta)
 assert bool(row[new_column])==(gid in F)
assert set(diffs)==set(F)
assert sum(x["site_type"]=="HOME" and x["game_type"]=="REGULAR_SEASON" for x in actual)==1564
assert sum(x["site_type"]=="UNKNOWN" and x["game_type"]=="REGULAR_SEASON" for x in actual)==2
assert sum(x["site_type"]=="NEUTRAL" and x["game_type"]=="REGULAR_SEASON" for x in actual)==99
vh,vr=read(P/"stage4-authoring/venues.csv")
assert len(vr)==20 and not ({v["venue_key"] for v in F.values()}&{x["venue_key"] for x in vr})
cap=O/"stage4-authoring"
cap.mkdir()
for n in ("institutional-scope.json","opponents.csv"):
 (cap/n).write_bytes((P/"stage4-authoring"/n).read_bytes())
for gid,v in F.items():
 g=registry[v["venue_key"]]
 item=dict.fromkeys(vh,"")
 item.update(source_program_key="new-mexico",venue_key=v["venue_key"],
  venue_id=g["venue_id"],canonical_name=g["display_name"],
  aliases=v["dated_name"] if v["dated_name"]!=g["display_name"] else "",
  city=g["city"],state=g["state"],venue_type="arena",
  games_currently_assigned="1",first_assigned_game=v["date"],last_assigned_game=v["date"],
  site_rule="Exact game and edition official institutional evidence; renamed physical identity independently documented",
  source_basis=v["primary"]+" | "+v["secondary"]+" | "+v["physical_identity"],
  notes="Exact recurring event site, no H/A/N change; physical venue reuses existing immutable registered identity")
 vr.append(item)
write(cap/"venues.csv",vh,vr)
_,newvenue=read(cap/"venues.csv")
assert len(newvenue)==22 and newvenue[:20]==read(P/"stage4-authoring/venues.csv")[1]
assert len({x["venue_key"] for x in newvenue})==22
assert sum(int(x["games_currently_assigned"]) for x in newvenue[3:])==50
residual=[x for x in queue if x["research_game_id"] not in F]
assert len(residual)==47 and {x["research_game_id"] for x in residual if int(x["season"][:4])>=1996}==set(ONEOFFS)
assert sum(int(x["season"][:4])<1996 for x in residual)==42
save(O/"remaining-neutral-queue.json",residual)
save(O/"tier2-closeout-accepted-evidence.json",evidence)
save(O/"tier2-modern-oneoff-classification.json",[
 dict(research_game_id=gid,classification="STAGE_3A3_TIER_3_MODERN_ONEOFF",
  reason=ONEOFFS[gid],venue_research_started=False)
 for gid in sorted(ONEOFFS)])
st=dict(schema_version=1,kind="NEW_MEXICO_STAGE3A3_TIER2_CLOSEOUT_V1",school_key="new-mexico",
 state="TIER2_COMPLETE_TIER3_NOT_STARTED",
 immutable_research_base_sha=BASE,parent_research_commit_sha=RESEARCH,
 parent_checkpoint=P.name,parent_ledger_sha256=sha(parent_ledger),
 total_accepted_games=2891,regular_season_neutral=99,
 tranche4_new_exact_venue=2,tier2_cumulative_site_complete=52,
 tier2_cumulative_exact_venue=50,tier2_foreign_locality_only=2,
 remaining_total=47,remaining_modern_oneoffs=5,remaining_historical=42,
 remaining_modern_recurring=0,preserved_home=1564,preserved_unknown_han=2,
 new_registered_global_venue_ids=0,stage3a3_tier3_started=False,stage3a3_tier4_started=False,
 stage3a4_started=False,stage3b_started=False,
 next_bounded_assignment="Stage 3A-3 Tier 3 — 5 modern one-off neutral-site exact venue games")
save(O/"stage3a3-tier2-status.json",st)
(O/"README.md").write_text(
 "# New Mexico — Stage 3A-3 Tier 2 COMPLETE checkpoint 0017\n\n"
 "Research parent: "+RESEARCH+"\nImmutable base: "+BASE+"\n\n"
 "Exact two recurring event games: Dec 17, 2011 All-College Classic Chesapeake Energy Arena\n"
 "(same physical building as Paycom Center) and Dec 12, 2022 Jack Jones Hoopfest Michelob ULTRA Arena.\n"
 "Each supported by exact-game official institutional evidence and independently documented name/identity chronology.\n"
 "All 2,891 row identities/date/score/opponent/HAN/source fields unchanged. Exactly two neutral venue and provenance changes.\n"
 "All prior Tier 2 findings retained; cumulative 52 modern sites completed (50 precise U.S. venues and two supported Mexican resort localities).\n"
 "Tier 2 is complete. Five classified modern standalone neutral games remain for Tier 3, plus 42 historical neutral games for Tier 4.\n"
 "HOME 1,564, Arizona UNKNOWN H/A/N two, research-unresolved 113 early HOME buildings preserved.\n"
 "No Tier 3, Tier 4, Stage 3A-4, Stage 3B or protected main mutation.\n",encoding="utf-8")
manifestfiles=[]
for path in sorted(O.rglob("*")):
 if path.is_file() and path.name!="checkpoint-content-hashes.json":
  data=path.read_bytes()
  manifestfiles.append(dict(path=path.relative_to(O).as_posix(),bytes=len(data),sha256=hashlib.sha256(data).hexdigest()))
save(O/"checkpoint-content-hashes.json",dict(schema_version=1,
 kind="NEW_MEXICO_STAGE3A3_TIER2_CLOSEOUT_CHECKPOINT_V1",
 research_base_sha=BASE,parent_research_commit_sha=RESEARCH,
 parent_checkpoint=P.name,parent_ledger_sha256=sha(parent_ledger),
 status="TIER2_COMPLETE_TIER3_NOT_STARTED",files=manifestfiles))
print(json.dumps(st,sort_keys=True,indent=2))
