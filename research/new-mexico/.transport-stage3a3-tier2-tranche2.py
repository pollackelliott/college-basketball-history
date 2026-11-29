#!/usr/bin/env python3
"""One bounded New Mexico 3A-3 Tier 2 edition-specific institutional venue tranche.
Temporary runner: exact evidence and validated write-through; no protected-main mutation.
"""
import csv, json, hashlib
from pathlib import Path
from collections import Counter

B=Path("research/new-mexico/checkpoints")
P=B/"0014-stage3a3-tier2-modern-events-tranche1"
O=B/"0015-stage3a3-tier2-modern-events-tranche2"
BASE="242370fc551fd749c157c74d92917ddfafbe40e0"
PARENT="e80bc8014040fc27f071f4684edfd74801763267"
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def csvread(p):
    with p.open(newline="",encoding="utf-8") as f:
        d=csv.DictReader(f)
        return d.fieldnames,list(d)
def csvwrite(p,cols,rows):
    with p.open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=cols,lineterminator="\n")
        w.writeheader();w.writerows(rows)
def dump(p,x):p.write_text(json.dumps(x,indent=2,sort_keys=True,ensure_ascii=False)+"\n",encoding="utf-8")

# Independent event-specific primary evidence, not inferences from another edition.
F={
 "WOODEN_1997": dict(event="1997 John Wooden Classic",
     source="https://uclabruins.com/news/2026/07/22/mens-basketball-to-face-gonzaga-in-anaheim-this-december",
     corroboration="https://uclabruins.com/ucla-official-athletic-site-mens-basketball-97",
     basis="UCLA exact retrospective 1997 Dec 6 game New Mexico at Honda Center physical arena; contemporary UCLA identifies The Pond in Anaheim"),
 "WOODEN_2005": dict(event="2005 John Wooden Classic",
     source="https://gohuskies.com/sports/2005/5/19/208022442",
     corroboration="https://gohuskies.com/sports/2005/12/10/Stats_4603",
     basis="Washington exact Dec 10 New Mexico game at Arrowhead Pond of Anaheim, today Honda Center"),
 "LASVEGAS_2006": dict(event="2006 Findlay Toyota Las Vegas Classic",
     source="https://golobos.com/news/2006/12/12/209055447",
     corroboration="https://www.kstatesports.com/news/2006/9/26/5583df3fe4b06b726e66466f_131478241211074677",
     basis="UNM pre-event 2006 Dec 22 Wichita State and Dec 23 finals at Orleans Arena; Kansas State participant same tournament/site"),
 "LASVEGAS_2010": dict(event="2010 IBN Las Vegas Classic",
     source="https://iuhoosiers.com/news/2010/10/26/CBS_College_Sports_Picks_Up_Indiana_Games_In_Las_Vegas",
     corroboration="https://www.broadwayworld.com/las-vegas/article/Orleans-Arena-to-Host-Las-Vegas-Classic-122223-20101129",
     basis="Indiana participant 2010 Dec 22-23 event includes New Mexico, Colorado and Northern Iowa at Orleans Arena"),
 "76CLASSIC_2011": dict(event="2011 76 Classic",
     source="https://espnpressroom.com/press-release/35415/",
     corroboration="https://santaclarabroncos.com/news/2011/11/22/11_22_2011_6231",
     basis="ESPN event organizer and Santa Clara participant identify Nov 24,25,27 entire edition at Anaheim Convention Center"),
 "LEGENDS_2019": dict(event="2019 Legends Classic",
     source="https://www.barclayscenter.com/events/detail/roman-legends-classic-presented-by-old-trapper-2019",
     corroboration="https://legendsclassic.com/all-yby/",
     basis="Barclays Center event calendar 2019 Nov 25-26 lists UNM, Auburn, Wisconsin; tournament results exact games"),
 "LASVEGAS_2021": dict(event="2021 Continental Tire Las Vegas Invitational",
     source="https://golobos.com/news/2021/09/29/las-vegas-invitational-tickets-on-sale-now",
     corroboration="https://uabsports.com/news/2021/9/10/mens-basketball-uab-mens-basketball-schedule-update-opponents-set-for-las-vegas-classic",
     basis="UNM exact Nov 25-26 2021 edition at Orleans Arena, UAB first then Towson in later game"),
 "BALLDAWGS_2023": dict(event="2023 Ball Dawgs Classic",
     source="https://golobos.com/news/2023/11/20/lobos-travel-to-las-vegas-for-ball-dawgs-classic",
     corroboration="https://riceowls.com/news/2023/7/19/mens-basketball-mens-hoops-to-participate-in-the-ball-dawgs-classic",
     basis="UNM and Rice identify Nov 21-22,24 New Mexico Toledo, Rice, Pepperdine at Dollar Loan Center in Henderson"),
 "JACKJONES_2023": dict(event="2023 Jack Jones Classic",
     source="https://golobos.com/news/2023/12/09/lobos-down-santa-clara-93-76-in-jack-jones-classic",
     corroboration="https://leesfamilyforum.com/tickets-for-jack-jones-classic-featuring-unlv-and-creighton-university-at-the-dollar-loan-center-to-go-on-sale-next-friday-aug-25/",
     basis="New Mexico Dec 9 postgame and host announcement name exact Santa Clara game at Dollar Loan Center"),
 "ACRISURE_2024": dict(event="2024 Acrisure Classic",
     source="https://golobos.com/news/2024/06/03/lobos-to-compete-in-2024-acrisure-classic",
     corroboration="https://golobos.com/news/2024/11/29/lobos-down-usc-83-73-to-conclude-acrisure-classic",
     basis="UNM official 2024 Nov 28-29 four-team venue at Acrisure Arena; postgame confirms USC Nov 29"),
 "HOF_2025": dict(event="2025 Hall of Fame Classic",
     source="https://golobos.com/news/2025/06/26/2025-hall-of-fame-classic-bracket-announced",
     corroboration="https://nabc.com/nabc_releases/2025/matchups-streaming-designation-set-for-2025-hall-of-fame-classic/",
     basis="UNM and NABC event specific Nov 20-21 Nebraska and Mississippi State at T-Mobile Center Kansas City")
}
# Exact Research game ID -> date, exact opponent, exact 2026 permanent-ledger event edition, physical venue key.
D={
"NM-1997-98-0006":("1997-12-06","UCLA","WOODEN_1997","honda-center"),
"NM-2005-06-0007":("2005-12-10","Washington","WOODEN_2005","honda-center"),
"NM-2006-07-0011":("2006-12-22","Wichita State","LASVEGAS_2006","orleans-arena"),
"NM-2006-07-0012":("2006-12-23","Kansas State","LASVEGAS_2006","orleans-arena"),
"NM-2010-11-0011":("2010-12-22","Colorado","LASVEGAS_2010","orleans-arena"),
"NM-2010-11-0012":("2010-12-23","Northern Iowa","LASVEGAS_2010","orleans-arena"),
"NM-2011-12-0004":("2011-11-24","Santa Clara","76CLASSIC_2011","anaheim-convention-center"),
"NM-2011-12-0005":("2011-11-25","Washington State","76CLASSIC_2011","anaheim-convention-center"),
"NM-2011-12-0006":("2011-11-27","Boston College","76CLASSIC_2011","anaheim-convention-center"),
"NM-2019-20-0007":("2019-11-25","Auburn","LEGENDS_2019","barclays-center"),
"NM-2019-20-0008":("2019-11-26","Wisconsin","LEGENDS_2019","barclays-center"),
"NM-2021-22-0006":("2021-11-25","UAB","LASVEGAS_2021","orleans-arena"),
"NM-2021-22-0007":("2021-11-26","Towson","LASVEGAS_2021","orleans-arena"),
"NM-2023-24-0004":("2023-11-21","Toledo","BALLDAWGS_2023","lees-family-forum"),
"NM-2023-24-0005":("2023-11-22","Rice","BALLDAWGS_2023","lees-family-forum"),
"NM-2023-24-0006":("2023-11-24","Pepperdine","BALLDAWGS_2023","lees-family-forum"),
"NM-2023-24-0010":("2023-12-09","Santa Clara","JACKJONES_2023","lees-family-forum"),
"NM-2024-25-0007":("2024-11-28","Arizona State","ACRISURE_2024","acrisure-arena"),
"NM-2024-25-0008":("2024-11-29","USC","ACRISURE_2024","acrisure-arena"),
"NM-2025-26-0005":("2025-11-20","Nebraska","HOF_2025","t-mobile-center"),
"NM-2025-26-0006":("2025-11-21","Mississippi State","HOF_2025","t-mobile-center")
}
assert len(D)==21 and len(F)==11
parent=json.loads((P/"stage3a3-tier2-status.json").read_text())
assert parent["state"]=="TRANCHE1_COMPLETE_TIER2_IN_PROGRESS"
assert parent["parent_research_commit_sha"]=="9a1930309b5f01f10ab4f1eec469ad7d377546d3"
assert parent["research_base_sha"]==BASE and parent["remaining_neutral"]==82
pm=json.loads((P/"checkpoint-content-hashes.json").read_text())
assert pm["parent_research_commit_sha"]=="9a1930309b5f01f10ab4f1eec469ad7d377546d3"
assert pm["kind"]=="NEW_MEXICO_STAGE3A3_TIER2_TRANCHE1_CHECKPOINT_V1"
for obj in pm["files"]:
    p=P/obj["path"]
    assert len(p.read_bytes())==obj["bytes"] and sha(p)==obj["sha256"],obj["path"]
old_path=P/"stage3a3-tier2-working-ledger.csv"
old_fields,original=csvread(old_path)
old_by_id={row["research_game_id"]:row for row in original}
assert len(original)==2891 and len(old_by_id)==2891
queue=json.loads((P/"remaining-neutral-queue.json").read_text())
ids={x["research_game_id"] for x in queue}
assert len(queue)==82 and len(ids)==82 and set(D)<=ids
assert sum(x["site_type"]=="UNKNOWN" and x["game_type"]=="REGULAR_SEASON" for x in original)==2
assert sum(x["site_type"]=="HOME" and x["game_type"]=="REGULAR_SEASON" for x in original)==1564
_,registry_rows=csvread(Path(".exact-main/data/reference/venues.csv"))
registry={x["venue_key"]:x for x in registry_rows}
keys={x[3] for x in D.values()}
assert len(keys)==7
for key in keys:
    assert key in registry and registry[key]["venue_id"].startswith("VEN-")
# Assert stable exact existing physical identity, not a new registry allocation.
assert {k:registry[k]["venue_id"] for k in keys}=={
    "honda-center":"VEN-000082",
    "orleans-arena":"VEN-000356",
    "anaheim-convention-center":"VEN-000386",
    "barclays-center":"VEN-000020",
    "lees-family-forum":"VEN-000399",
    "acrisure-arena":"VEN-000242",
    "t-mobile-center":"VEN-000202"
}
assert not O.exists()
O.mkdir(parents=True)
rows=[dict(x) for x in original]
for row in rows:
    row.setdefault("stage3a3_tranche2_resolution_note","")
# No accepted historical fact or source literal may be changed.
audit=[]
byid={row["research_game_id"]:row for row in rows}
for gid,(day,opponent,edition,key) in D.items():
    row=byid[gid]
    assert row["source_game_date"]==day and row["canonical_opponent_name"]==opponent
    assert row["game_type"]=="REGULAR_SEASON" and row["site_type"]=="NEUTRAL"
    assert row["source_site_token"].strip().lower()=="vs"
    for c in ("curated_venue_name","curated_venue_city","curated_venue_state","curated_venue_country","accepted_venue_key","curation_provenance","site_research_status","site_research_basis"):
        assert not row[c],(gid,c,row[c])
    item=registry[key]
    ev=F[edition]
    row.update(
        curated_venue_name=item["display_name"],
        curated_venue_city=item["city"],
        curated_venue_state=item["state"],
        curated_venue_country="USA",
        accepted_venue_key=key,
        curation_provenance=ev["source"]+" | "+ev["corroboration"],
        stage3a3_tranche2_resolution_note=ev["event"]+": "+ev["basis"]
    )
    audit.append(dict(research_game_id=gid,game_date=day,opponent=opponent,
        event=ev["event"],physical_venue_key=key,physical_venue_id=item["venue_id"],
        canonical_venue=item["display_name"],venue_name_used_at_event=
        "The Pond of Anaheim" if edition=="WOODEN_1997" else
        "Arrowhead Pond of Anaheim" if edition=="WOODEN_2005" else
        "Dollar Loan Center" if key=="lees-family-forum" else item["display_name"],
        city=item["city"],state=item["state"],primary_source=ev["source"],
        corroboration=ev["corroboration"],basis=ev["basis"]))
new_fields=old_fields+["stage3a3_tranche2_resolution_note"]
csvwrite(O/"stage3a3-tier2-working-ledger.csv",new_fields,rows)
cols,check=csvread(O/"stage3a3-tier2-working-ledger.csv")
assert cols==new_fields and len(check)==2891
changes={gid for gid in D}
allowed={"curated_venue_name","curated_venue_city","curated_venue_state",
         "curated_venue_country","accepted_venue_key","curation_provenance"}
for row in check:
    gid=row["research_game_id"]
    delta={k for k in old_fields if row[k]!=old_by_id[gid][k]}
    assert delta==(allowed if gid in changes else set()),(gid,delta)
    assert bool(row["stage3a3_tranche2_resolution_note"])==(gid in changes)
vh,vrows=csvread(P/"stage4-authoring/venues.csv")
assert len(vrows)==10
vbykey={r["venue_key"]:r for r in vrows}
assert len(vbykey)==10
newkeys=keys-set(vbykey)
assert newkeys=={"orleans-arena","anaheim-convention-center","barclays-center",
                "lees-family-forum","acrisure-arena","t-mobile-center"}
for key in sorted(keys):
    affected=[e for e in audit if e["physical_venue_key"]==key]
    evs=sorted({edition for date,op,edition,k in D.values() if k==key})
    urls=list(dict.fromkeys(url for edition in evs for url in (F[edition]["source"],F[edition]["corroboration"])))
    if key in vbykey:
        assert key=="honda-center" and vbykey[key]["games_currently_assigned"]=="1"
        v=vbykey[key]
        v["games_currently_assigned"]=str(1+len(affected))
        v["first_assigned_game"]=min(v["first_assigned_game"],*(a["game_date"] for a in affected))
        v["last_assigned_game"]=max(v["last_assigned_game"],*(a["game_date"] for a in affected))
        v["aliases"]="|".join(x for x in dict.fromkeys(filter(None,v["aliases"].split("|")+["The Pond of Anaheim","Arrowhead Pond of Anaheim"])))
        v["source_basis"] += " | "+" | ".join(urls)
        v["notes"] += " | 1997 and 2005 Wooden Classic venue physically matches Honda Center."
    else:
        registryrow=registry[key]
        aliases="Dollar Loan Center" if key=="lees-family-forum" else ""
        v=dict.fromkeys(vh,"")
        v.update(source_program_key="new-mexico",venue_key=key,
           venue_id=registryrow["venue_id"],canonical_name=registryrow["display_name"],
           aliases=aliases,city=registryrow["city"],state=registryrow["state"],
           venue_type="convention_center" if key=="anaheim-convention-center" else "arena",
           games_currently_assigned=str(len(affected)),
           first_assigned_game=min(a["game_date"] for a in affected),
           last_assigned_game=max(a["game_date"] for a in affected),
           site_rule="Event-specific exact edition/date institutional/organizer evidence, no venue chronology inference",
           source_basis=" | ".join(urls),
           notes="Existing protected research-base physical venue; neutral-only assignments")
        vrows.append(v)
cap=O/"stage4-authoring"
cap.mkdir()
for name in ("opponents.csv","institutional-scope.json"):
    data=(P/"stage4-authoring"/name).read_bytes()
    (cap/name).write_bytes(data)
csvwrite(cap/"venues.csv",vh,vrows)
vh2,vr2=csvread(cap/"venues.csv")
assert vh2==vh and len(vr2)==16 and len({r["venue_key"] for r in vr2})==16
assert sum(int(r["games_currently_assigned"]) for r in vr2[3:])==17+21
assert sum(1 for x in vr2 if x["relationship_type"]=="PRIMARY_HOME")==3
for name in ("opponents.csv","institutional-scope.json"):
    assert (cap/name).read_bytes()==(P/"stage4-authoring"/name).read_bytes()
remaining=[row for row in queue if row["research_game_id"] not in changes]
assert len(remaining)==61
modern=sum(int(row["season"][:4])>=1996 for row in remaining)
historical=len(remaining)-modern
assert (modern,historical)==(19,42)
assert sum(row["game_type"]=="REGULAR_SEASON" and row["site_type"]=="NEUTRAL" for row in check)==99
assert sum(row["game_type"]=="REGULAR_SEASON" and row["site_type"]=="UNKNOWN" for row in check)==2
dump(O/"remaining-neutral-queue.json",remaining)
dump(O/"stage3a3-tier2-tranche2-evidence.json",audit)
dump(O/"event-edition-source-audit.json",[dict(edition=k,**v) for k,v in F.items()])
status=dict(schema_version=1,kind="NEW_MEXICO_STAGE3A3_TIER2_TRANCHE2_STATUS_V1",
    school_key="new-mexico",stage="STAGE_3A3",tier="TIER_2_MODERN_RECURRING",
    state="TRANCHE2_COMPLETE_TIER2_IN_PROGRESS",
    immutable_research_base_sha=BASE,parent_research_commit_sha=PARENT,
    parent_checkpoint="0014-stage3a3-tier2-modern-events-tranche1",
    parent_ledger_sha256=sha(old_path),
    accepted_game_universe=2891,regular_season_neutral_total=99,
    tranche2_new_complete=21,tranche1_prior_complete=17,cumulative_complete=38,
    event_editions=11,physical_identity_keys_reused=7,
    newly_added_stage4_venue_keys=6,stage4_venue_keys=16,
    remaining_neutral=61,remaining_modern=modern,remaining_historical=historical,
    unchanged_unknown_han=2,unchanged_home_games=1564,
    historical_game_fields_preserved=True,external_research_used=True,
    shared_main_modified=False,stage3a4_started=False,stage3b_started=False,
    next_bounded_assignment="STAGE_3A3_TIER2_MODERN_RECURRING_RESIDUAL")
dump(O/"stage3a3-tier2-status.json",status)
(O/"README.md").write_text(
    "# New Mexico — Stage 3A-3 Tier 2 checkpoint 0015\n\n"+
    "Same ordinary Research lane and immutable research base "+BASE+".\n"+
    "Exact accepted parent Research commit "+PARENT+" (checkpoint 0014).\n\n"+
    "Tranche 2: 21 exact-game modern neutral venue rows across 11 organizer/institutional documented event editions.\n"+
    "Accepted prior tranche 17 rows preserved; 38 total modern neutral venue assignments.\n"+
    "Physical venues reuse seven already registered reference identities; six added to authoring capsule, Honda Center enriched.\n"+
    "1997/2005 Pond of Anaheim = existing Honda Center; 2023 Dollar Loan Center = existing Lee's Family Forum.\n"+
    "Venue-specific contemporaneous names and two sources per edition retained in per-game evidence.\n"+
    "Exactly 61 regular-season neutral site rows remain: 19 modern plus 42 historical.\n"+
    "All 2,891 game identities, dates, scores, opponent identities, H/A/N classifications,\n"+
    "source evidence, 1,564 HOME rows, 113 historical researched-unresolved HOME venues,\n"+
    "and two Arizona UNKNOWN H/A/N conflict cases preserved unchanged.\n"+
    "Tier 2 remains in progress; no modern one-offs, historical location-enrichment, Stage 3A-4 or Stage 3B.\n",
    encoding="utf-8")
files=[]
for path in sorted(O.rglob("*")):
    if path.is_file() and path.name!="checkpoint-content-hashes.json":
        blob=path.read_bytes()
        files.append(dict(path=path.relative_to(O).as_posix(),bytes=len(blob),sha256=hashlib.sha256(blob).hexdigest()))
dump(O/"checkpoint-content-hashes.json",dict(schema_version=1,
    kind="NEW_MEXICO_STAGE3A3_TIER2_TRANCHE2_CHECKPOINT_V1",
    parent_checkpoint="0014-stage3a3-tier2-modern-events-tranche1",
    parent_research_commit_sha=PARENT,research_base_sha=BASE,
    parent_ledger_sha256=sha(old_path),state=status["state"],files=files))
print(json.dumps(status,sort_keys=True,indent=2))
