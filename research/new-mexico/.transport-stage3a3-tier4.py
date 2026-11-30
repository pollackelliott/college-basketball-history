#!/usr/bin/env python3
"""New Mexico Stage 3A-3 Tier 4: one historical location-enrichment pass.
Source-authority priority: UNM exact-game year-by-year guide, then official host,
no inferred physical building from city/event/neighboring edition. Disposable runner.
"""
import csv,hashlib,json
from pathlib import Path
ROOT=Path("research/new-mexico/checkpoints")
P=ROOT/"0018-stage3a3-tier3-modern-oneoffs-complete"
O=ROOT/"0019-stage3a3-tier4-historical-location-complete"
BASE="242370fc551fd749c157c74d92917ddfafbe40e0"
PARENT="e85224a6bc74ae15d49eb1c278e191356c527adc"
GUIDE="https://storage.googleapis.com/golobos-com/2020/06/713b969b-2019_20_lobo_men_s_basketball_media_guide_compressed.pdf"
MAUI="https://goswords.com/news/2007/5/24/052407aaa_70.aspx?path=gen"
CSU="https://storage.googleapis.com/golobos-prod/2022/01/29281ead-2021-22csumbbgamenotes-15-newmexico.pdf"
# Each city/state comes from the same named row of UNM's official year-by-year guide.
# The numerical range is the extracted source's line span, not a claimed PDF page number.
SITE=[
("NM-1938-39-0010","Santa Fe","NM",75404,75406),
("NM-1942-43-0006","Santa Fe","NM",75487,75489),
("NM-1948-49-0002","Tucumcari","NM",75869,75871),
("NM-1948-49-0006","Portales","NM",75884,75886),
("NM-1948-49-0007","Portales","NM",75887,75889),
("NM-1948-49-0008","Portales","NM",75890,75893),
("NM-1949-50-0004","Cleveland","OH",76161,76164),
("NM-1949-50-0007","El Paso","TX",76171,76174),
("NM-1949-50-0008","El Paso","TX",76174,76176),
("NM-1950-51-0002","Gallup","NM",76412,76415),
("NM-1950-51-0008","Denver","CO",76435,76438),
("NM-1950-51-0009","Denver","CO",76439,76442),
("NM-1952-53-0007","Canyon","TX",75975,75977),
("NM-1952-53-0021","Gallup","NM",76030,76033),
("NM-1955-56-0003","Santa Fe","NM",76757,76759),
("NM-1955-56-0006","Canyon","TX",76766,76768),
("NM-1956-57-0004","Durango","CO",76957,76959),
("NM-1956-57-0010","Canyon","TX",76978,76980),
("NM-1958-59-0001","Santa Fe","NM",77444,77447),
("NM-1959-60-0008","Detroit","MI",77082,77088),
("NM-1959-60-0014","Denver","CO",77108,77111),
("NM-1961-62-0010","El Paso","TX",77548,77550),
("NM-1964-65-0009","El Paso","TX",77274,77276),
("NM-1969-70-0009","New Orleans","LA",77780,77782),
("NM-1969-70-0010","New Orleans","LA",77783,77785),
("NM-1971-72-0008","Portland","OR",78351,78353),
("NM-1971-72-0009","Portland","OR",78354,78356),
("NM-1971-72-0010","Portland","OR",78357,78359),
("NM-1974-75-0007","Los Angeles","CA",78253,78255),
("NM-1978-79-0003","Tempe","AZ",79523,79526),
("NM-1983-84-0001","Anchorage","AK",79071,79075),
("NM-1983-84-0003","Anchorage","AK",79080,79083),
("NM-1986-87-0001","Wailuku","HI",80049,80052),
("NM-1986-87-0002","Wailuku","HI",80052,80054),
("NM-1986-87-0003","Wailuku","HI",80055,80058),
("NM-1987-88-0003","New York","NY",80418,80427),
("NM-1987-88-0004","New York","NY",80428,80430)]
VENUE1986={"NM-1986-87-0001","NM-1986-87-0002","NM-1986-87-0003"}
UNRESOLVED={
"NM-1940-41-0005":"Colorado State Dec 20 1940: UNM 2019-20 systematic year-by-year guide omits the 1940-41 season; CSU 2021-22 official game notes identify neutral site without city; other CSU historical description conflicts with neutral classification; no corroborated city under historical bounded institutional pass.",
"NM-1940-41-0006":"Colorado College Dec 21 1940: UNM year-by-year chronology does not preserve this 1940-41 season; systematic obvious Colorado College/Colorado State institutional-event opportunity did not establish a city; no inference from the adjacent game.",
"NM-1941-42-0002":"Pittsburg State Dec 26 1941: UNM 2019-20 official year-by-year season chronology omits the 1941-42 games; obvious historical institutional/event records did not establish a specific host city; no event-custom inference.",
"NM-1941-42-0003":"Colorado Mines Dec 27 1941: UNM 2019-20 official year-by-year season chronology omits the 1941-42 games; obvious historical institutional/event records did not establish a specific host city; no event-custom inference.",
"NM-1941-42-0004":"Central Missouri Dec 29 1941: UNM 2019-20 official year-by-year season chronology omits the 1941-42 games; obvious historical institutional/event records did not establish a specific host city; no event-custom inference."
}
assert len(SITE)==37 and len({x[0] for x in SITE})==37
assert len(UNRESOLVED)==5 and len(set(UNRESOLVED)|{x[0] for x in SITE})==42
assert len(VENUE1986)==3 and VENUE1986<={x[0] for x in SITE}
def sh(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def readcsv(p):
 with p.open(encoding="utf-8",newline="") as f:
  a=csv.DictReader(f)
  return a.fieldnames,list(a)
def writecsv(p,cols,rows):
 with p.open("w",encoding="utf-8",newline="") as f:
  x=csv.DictWriter(f,fieldnames=cols,lineterminator="\n")
  x.writeheader();x.writerows(rows)
def save(p,obj):p.write_text(json.dumps(obj,indent=2,sort_keys=True,ensure_ascii=False)+"\n",encoding="utf-8")
prior=json.loads((P/"stage3a3-tier3-status.json").read_text())
assert prior["state"]=="TIER3_COMPLETE_TIER4_NOT_STARTED"
assert prior["immutable_research_base_sha"]==BASE and prior["total_accepted_games"]==2891
assert prior["remaining_total"]==42 and prior["remaining_modern"]==0 and prior["remaining_historical"]==42
pm=json.loads((P/"checkpoint-content-hashes.json").read_text())
assert pm["kind"]=="NEW_MEXICO_STAGE3A3_TIER3_CLOSEOUT_CHECKPOINT_V1"
assert pm["parent_research_commit_sha"]=="7b14a6885078f7cda67b6da39c6b97a136543739"
assert pm["research_base_sha"]==BASE
for item in pm["files"]:
 p=P/item["path"];data=p.read_bytes()
 assert len(data)==item["bytes"] and sh(p)==item["sha256"],item["path"]
q=json.loads((P/"remaining-neutral-queue.json").read_text())
assert len(q)==42 and {x["research_game_id"] for x in q}==set(UNRESOLVED)|{x[0] for x in SITE}
assert all(int(x["season"][:4])<1996 for x in q)
oldpath=P/"stage3a3-tier3-working-ledger.csv"
cols,old=readcsv(oldpath)
assert len(old)==2891 and len({x["research_game_id"] for x in old})==2891
oldidx={x["research_game_id"]:x for x in old}
refcols,refrows=readcsv(Path(".exact-main/data/reference/venues.csv"))
ref={x["venue_key"]:x for x in refrows}
key="war-memorial-gymnasium-wailuku"
assert ref[key]["venue_id"]=="VEN-001125" and ref[key]["display_name"]=="War Memorial Gymnasium"
assert ref[key]["city"]=="Wailuku" and ref[key]["state"]=="HI"
assert not O.exists()
O.mkdir(parents=True)
rows=[dict(x) for x in old]
newcol="stage3a3_tier4_historical_research_note"
assert newcol not in cols
for x in rows:x[newcol]=""
idx={x["research_game_id"]:x for x in rows}
audit=[]
for gid,city,state,line_a,line_b in SITE:
 row=idx[gid]
 assert row["site_type"]=="NEUTRAL" and row["game_type"]=="REGULAR_SEASON"
 assert row["source_site_token"].strip().lower()=="vs"
 assert int(row["season"][:4])<1996
 assert row["curated_venue_city"]==row["curated_venue_state"]==row["curated_venue_country"]==""
 assert row["curated_venue_name"]==row["accepted_venue_key"]==""
 prior_provenance=row["curation_provenance"]
 assert (not prior_provenance or
         (gid=="NM-1956-57-0010" and
          prior_provenance.startswith("UNM 2026-27 official record book PDF p124;"))),gid
 exact=gid in VENUE1986
 source=GUIDE+(" | "+MAUI if exact else "")
 row.update(curated_venue_city=city,curated_venue_state=state,curated_venue_country="USA",
            curation_provenance=(prior_provenance+" | " if prior_provenance else "")+source)
 if exact:
  row["curated_venue_name"]=ref[key]["display_name"]
  row["accepted_venue_key"]=key
  note=("Official New Mexico 2019-20 year-by-year exact 1986 Maui Invitational result; "
        "official Chaminade host fact sheet explicitly places 1986 edition at "
        "Maui War Memorial Gym in Wailuku before 1987 move to Lahaina Civic Center. "
        "UNM chronology's 'Kahalui' shorthand/typo is not used as physical municipality.")
 else:
  note=("UNM official 2019-20 institutional year-by-year exact-game schedule provides "
        "city/state; no exact building given. Location-first historical stop; "
        "no venue inferred from locality or event convention.")
 if gid=="NM-1948-49-0006":
  note+=(" Source guide prints 44-55 but immutable accepted game ledger uses 44-45; "
         "only date/opponent/locality reuse, score discrepancy preserved and not adjudicated here.")
 row[newcol]=note
 audit.append(dict(research_game_id=gid,source_game_date=row["source_game_date"],
   opponent=row["canonical_opponent_name"],city=city,state=state,country="USA",
   venue_name=ref[key]["display_name"] if exact else "",venue_key=key if exact else "",
   venue_id=ref[key]["venue_id"] if exact else "",venue_status="EXACT_PHYSICAL_VENUE" if exact else "HISTORICAL_LOCALITY_SUFFICIENT",
   official_game_source=GUIDE,source_line_span=[line_a,line_b],
   official_host_edition_venue_source=MAUI if exact else "",
   source_mode="systematic institution year-by-year exact-game; tournament host fact sheet for 1986 only",
   research_note=note))
for gid,why in UNRESOLVED.items():
 row=idx[gid]
 assert row["site_type"]=="NEUTRAL" and row["game_type"]=="REGULAR_SEASON"
 assert row["curated_venue_name"]==row["curated_venue_city"]==row["curated_venue_state"]==row["curated_venue_country"]==""
 assert row["accepted_venue_key"]==row["curation_provenance"]==""
 row[newcol]="TIER4_TERMINAL_RESEARCHED_UNKNOWN: "+why
 audit.append(dict(research_game_id=gid,source_game_date=row["source_game_date"],
  opponent=row["canonical_opponent_name"],city="",state="",country="",venue_name="",venue_key="",venue_id="",
  venue_status="RESEARCHED_UNKNOWN_LOCALITY",official_game_source=GUIDE,source_line_span=[],
  official_host_edition_venue_source=CSU if gid=="NM-1940-41-0005" else "",
  source_mode="systematic primary official year-by-year plus bounded obvious host/participant institutional opportunity",
  research_note=row[newcol]))
assert len(audit)==42
writecsv(O/"stage3a3-tier4-working-ledger.csv",cols+[newcol],rows)
newcols,actual=readcsv(O/"stage3a3-tier4-working-ledger.csv")
assert len(actual)==len(old)==2891 and newcols==cols+[newcol]
expected_local={"curated_venue_city","curated_venue_state","curated_venue_country","curation_provenance"}
expected_exact=expected_local|{"curated_venue_name","accepted_venue_key"}
for new in actual:
 gid=new["research_game_id"];before=oldidx[gid]
 change={k for k in cols if before[k]!=new[k]}
 assert change==(expected_exact if gid in VENUE1986 else expected_local if gid in {x[0] for x in SITE} else set()),(gid,change)
 assert bool(new[newcol])==(gid in set(UNRESOLVED)|{x[0] for x in SITE})
assert sum(x["game_type"]=="REGULAR_SEASON" and x["site_type"]=="NEUTRAL" for x in actual)==99
assert sum(x["game_type"]=="REGULAR_SEASON" and x["site_type"]=="HOME" for x in actual)==1564
assert sum(x["game_type"]=="REGULAR_SEASON" and x["site_type"]=="UNKNOWN" for x in actual)==2
assert sum(x["game_type"]!="REGULAR_SEASON" for x in actual)==164
vh,vr=readcsv(P/"stage4-authoring/venues.csv")
assert len(vr)==25 and len({x["venue_key"] for x in vr})==25
assert key not in {x["venue_key"] for x in vr}
cap=O/"stage4-authoring"
cap.mkdir()
for name in ("institutional-scope.json","opponents.csv"):
 (cap/name).write_bytes((P/"stage4-authoring"/name).read_bytes())
newvenue=dict.fromkeys(vh,"")
newvenue.update(source_program_key="new-mexico",venue_key=key,venue_id=ref[key]["venue_id"],
 canonical_name=ref[key]["display_name"],aliases="Maui War Memorial Gym|War Memorial Gym",
 city=ref[key]["city"],state=ref[key]["state"],venue_type="gymnasium",
 games_currently_assigned="3",first_assigned_game="1986-11-28",last_assigned_game="1986-11-30",
 site_rule="Exact 1986 Maui Invitational host documented year/edition only; not other editions",
 source_basis=GUIDE+" | "+MAUI,
 notes="Reuses protected research-base VEN-001125; host Chaminade says 1986 Wailuku War Memorial, 1987 relocated to Lahaina. New Mexico printed Kahalui but exact physical building resolves Wailuku.")
vr.append(newvenue)
writecsv(cap/"venues.csv",vh,vr)
_,nv=readcsv(cap/"venues.csv")
assert len(nv)==26 and nv[:25]==readcsv(P/"stage4-authoring/venues.csv")[1]
assert sum(int(x["games_currently_assigned"]) for x in nv[3:])==55+3
remaining=[x for x in q if x["research_game_id"] in UNRESOLVED]
assert len(remaining)==5 and {x["research_game_id"] for x in remaining}==set(UNRESOLVED)
save(O/"remaining-neutral-queue.json",remaining)
save(O/"historical-neutral-tier4-dispositions.json",audit)
save(O/"historical-location-enrichment-debt.json",{
 "historical_locality_sufficient_building_blank":[x for x in audit if x["venue_status"]=="HISTORICAL_LOCALITY_SUFFICIENT"],
 "historical_locality_researched_unknown":[x for x in audit if x["venue_status"]=="RESEARCHED_UNKNOWN_LOCALITY"]})
save(O/"source-family-audit.json",dict(source_program_institutional_year_by_year=dict(url=GUIDE,
 coverage="1938-39 through 1987-88 relevant 37 exact rows with 5 unlocated holes across omitted 1940-41/1941-42",
 mode="one systematic historical location source, no building hunt after city found"),
  host_maui_1986=dict(url=MAUI,applies_to=sorted(VENUE1986),exact_venue_key=key),
  colorado_state_game_notes_1940=dict(url=CSU,applies_to=["NM-1940-41-0005"],
    finding="NEUTRAL game status but no supported municipality; inconsistent secondary descriptions cannot decide venue"),
  unresolved_obvious_source_opportunity="No institutional exact-city evidence for 1940-41 two games and 1941-42 three games; no newspaper/individual city speculation pursued"))
status=dict(schema_version=1,kind="NEW_MEXICO_STAGE3A3_TIER4_HISTORICAL_CLOSEOUT_V1",
 school_key="new-mexico",state="TIER4_COMPLETE_STAGE3A3_SCOPE_CLOSED_WITH_RESEARCHED_UNKNOWNS",
 immutable_research_base_sha=BASE,parent_research_commit_sha=PARENT,parent_checkpoint=P.name,
 parent_ledger_sha256=sh(oldpath),accepted_games=2891,regular_season_neutral=99,
 modern_site_complete=57,modern_exact_physical_venue=55,modern_outside_us_locality_only=2,
 historical_population=42,historical_locality_supported=37,
 historical_exact_physical_venue=3,historical_locality_only_building_blank=34,
 historical_terminal_researched_unknown_locality=5,
 remaining_undisposed_historical=0,remaining_site_unknown_historical=5,
 remaining_modern=0,recorded_historical_dispositions=42,
 total_neutral_site_complete=94,total_neutral_researched_unknown=5,
 preserved_home=1564,preserved_postseason=164,preserved_regular_season_unknown_han=2,
 new_global_venue_keys=0,new_source_program_venue_capsule_rows=1,
 stage4_venues_total=26,stage3a4_started=False,stage3b_started=False,
 protected_main_modified=False,
 next_bounded_assignment="Stage 3A-3 exact-parent closeout and Stage 3A-4 safety census; no residual historical building hunt")
save(O/"stage3a3-tier4-status.json",status)
(O/"README.md").write_text(
 "# New Mexico — Stage 3A-3 Tier 4 historical location-first closeout 0019\n\n"+
 "Research parent "+PARENT+"; immutable base "+BASE+".\n"+
 "All 42 residual 1995-96-and-earlier regular-season NEUTRAL games received one systematic location-first pass.\n"+
 "Exactly 37 have exact-game official city/state; 34 remain building-blank as terminal historical enrichment debt.\n"+
 "The 1986 Maui Invitational trio has exact War Memorial Gymnasium, Wailuku HI, evidenced by official event host Chaminade 1986/1987 facility chronology; VEN-001125 reused.\n"+
 "Five remain researched-unknown locality: two Dec 1940 and three Dec 1941 where obvious official source evidence has no supported city. No invented municipality or venue.\n"+
 "Dec 30 1948 Central Oklahoma official retrospective guide has contradictory 44-55 vs accepted 44-45: game score is UNCHANGED, only official game date/opponent/location was reused.\n"+
 "All 2,891 games and 1,564 HOME, 164 postseason, two Arizona UNKNOWN H/A/N cases, accepted game/opponent/score/source literals remain exactly unchanged.\n"+
 "No bespoke historical building searches after locality success; no change to protected main, Stage 3A-4, or Stage 3B.\n"+
 "Modern regular-season neutral site completeness 57/57. Across 99 neutrals 94 meet Tier site policy and five unknowns are explicitly research-accounted under historical policy.\n",encoding="utf-8")
files=[]
for f in sorted(O.rglob("*")):
 if f.is_file() and f.name!="checkpoint-content-hashes.json":
  d=f.read_bytes();files.append(dict(path=f.relative_to(O).as_posix(),bytes=len(d),sha256=hashlib.sha256(d).hexdigest()))
save(O/"checkpoint-content-hashes.json",dict(schema_version=1,
 kind="NEW_MEXICO_STAGE3A3_TIER4_CLOSEOUT_CHECKPOINT_V1",
 research_base_sha=BASE,parent_research_commit_sha=PARENT,parent_checkpoint=P.name,
 parent_ledger_sha256=sh(oldpath),state=status["state"],files=files))
print(json.dumps(status,sort_keys=True,indent=2))
