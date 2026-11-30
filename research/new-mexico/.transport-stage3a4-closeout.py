#!/usr/bin/env python3
"""New Mexico Stage 3A-4: mechanical final row-state, exact population QA and authoring handoff."""
import csv
import hashlib
import io
import json
import zipfile
from collections import Counter
from pathlib import Path
from sys import path as python_path

B=Path("research/new-mexico/checkpoints")
P=B/"0019-stage3a3-tier4-historical-location-complete"
O=B/"0020-stage3a4-regular-season-closeout"
S1=B/"0004-stage1-complete-game-universe"
BASE="242370fc551fd749c157c74d92917ddfafbe40e0"
MAIN="e93cb113fed2255e3cf0904fc8fbbeda92802868"
PARENT="54f5c548c2bc0e8eec4ad6281a3f9306b6a19f09"
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def readcsv(p):
 with p.open(encoding="utf-8",newline="") as f:
  rd=csv.DictReader(f)
  return rd.fieldnames,list(rd)
def savecsv(p,cols,rows):
 with p.open("w",encoding="utf-8",newline="") as f:
  writer=csv.DictWriter(f,fieldnames=cols,lineterminator="\n")
  writer.writeheader();writer.writerows(rows)
def save(p,d):p.write_text(json.dumps(d,indent=2,sort_keys=True,ensure_ascii=False)+"\n",encoding="utf-8")
def verify_digests(folder,manifest_name="checkpoint-content-hashes.json"):
 payload=json.loads((folder/manifest_name).read_text())
 for item in payload["files"]:
  p=folder/item["path"]
  assert p.is_file() and len(p.read_bytes())==item["bytes"] and sha(p)==item["sha256"],str(p)
 return payload

parent=verify_digests(P)
assert parent["kind"]=="NEW_MEXICO_STAGE3A3_TIER4_CLOSEOUT_CHECKPOINT_V1"
assert parent["research_base_sha"]==BASE and parent["parent_research_commit_sha"]=="e85224a6bc74ae15d49eb1c278e191356c527adc"
parent_state=json.loads((P/"stage3a3-tier4-status.json").read_text())
assert parent_state["state"]=="TIER4_COMPLETE_STAGE3A3_SCOPE_CLOSED_WITH_RESEARCHED_UNKNOWNS"
assert parent_state["accepted_games"]==2891
assert parent_state["recorded_historical_dispositions"]==42
assert (parent_state["total_neutral_site_complete"],parent_state["total_neutral_researched_unknown"])==(94,5)
assert parent_state["immutable_research_base_sha"]==BASE
stage1=json.loads((S1/"stage1-status.json").read_text())
assert stage1["completion_state"]=="COMPLETE" and stage1["accepted_competitive_games"]==2891
assert stage1["accepted_top_level_scope"]=="INCEPTION+" and stage1["research_base_sha"]==BASE
assert stage1["game_types"]=={"REGULAR_SEASON":2727,"CONFERENCE_TOURNAMENT":93,"POSTSEASON":44,"NCAA_TOURNAMENT":27}
cols,old=readcsv(P/"stage3a3-tier4-working-ledger.csv")
s1cols,source=readcsv(S1/"accepted-source-games.csv")
assert len(old)==len(source)==2891
assert len({r["research_game_id"] for r in old})==2891
srcidx={r["research_game_id"]:r for r in source}
assert {r["research_game_id"] for r in old}==set(srcidx)
source_facts=["research_game_id","season","source_season_literal","source_date_token","source_game_date",
              "source_opponent_literal","source_site_token","source_result_literal",
              "source_score_literal","new_mexico_points","opponent_points","game_type"]
for r in old:
 s=srcidx[r["research_game_id"]]
 for field in source_facts:
  assert r[field]==s[field],(r["research_game_id"],field,r[field],s[field])

regular=[r for r in old if r["game_type"]=="REGULAR_SEASON"]
deferred=[r for r in old if r["game_type"]!="REGULAR_SEASON"]
assert len(regular)==2727 and len(deferred)==164
census=Counter(r["site_type"] for r in regular)
assert census=={"HOME":1564,"OPPONENT_HOME":1062,"NEUTRAL":99,"UNKNOWN":2}
assert {r["site_type"] for r in deferred}=={"UNKNOWN"}
assert all(r["curated_venue_city"] and r["curated_venue_state"] and r["curated_venue_country"]=="USA" for r in regular if r["site_type"]=="HOME")

n_mod=[r for r in regular if r["site_type"]=="NEUTRAL" and int(r["season"][:4])>=1996]
n_hist=[r for r in regular if r["site_type"]=="NEUTRAL" and int(r["season"][:4])<=1995]
assert len(n_mod)==57 and len(n_hist)==42
exact_mod=[r for r in n_mod if r["accepted_venue_key"] and r["curated_venue_name"] and r["curated_venue_city"] and r["curated_venue_state"]]
foreign=[r for r in n_mod if not r["accepted_venue_key"] and r["curated_venue_country"]=="Mexico"
        and r["curated_venue_city"]=="Cancun" and r["curated_venue_state"]=="Quintana Roo"
        and r["curated_venue_name"]=="Moon Palace Resort"]
assert len(exact_mod)==55 and len(foreign)==2 and set(map(id,exact_mod)).isdisjoint(set(map(id,foreign)))
exact_hist=[r for r in n_hist if r["accepted_venue_key"]=="war-memorial-gymnasium-wailuku"
            and r["curated_venue_name"]=="War Memorial Gymnasium" and
            r["curated_venue_city"]=="Wailuku" and r["curated_venue_state"]=="HI"]
local_hist=[r for r in n_hist if r["curated_venue_city"] and r["curated_venue_state"]
            and r["curated_venue_country"]=="USA" and not r["curated_venue_name"] and not r["accepted_venue_key"]]
unknown_hist=[r for r in n_hist if not any(r[f] for f in
              ("curated_venue_name","curated_venue_city","curated_venue_state","curated_venue_country","accepted_venue_key"))]
assert (len(exact_hist),len(local_hist),len(unknown_hist))==(3,34,5)
unknown_ids={"NM-1940-41-0005","NM-1940-41-0006","NM-1941-42-0002","NM-1941-42-0003","NM-1941-42-0004"}
assert {r["research_game_id"] for r in unknown_hist}==unknown_ids
assert all(r["stage3a3_tier4_historical_research_note"].startswith("TIER4_TERMINAL_RESEARCHED_UNKNOWN:") for r in unknown_hist)
assert {r["research_game_id"] for r in regular if r["site_type"]=="UNKNOWN"}=={"NM-1919-20-0002","NM-1919-20-0003"}
assert all(r["site_research_status"]=="RESEARCHED_UNRESOLVED" and r["site_research_basis"] for r in regular if r["site_type"]=="UNKNOWN")

home_exact=[r for r in regular if r["site_type"]=="HOME" and r["accepted_venue_key"] and r["curated_venue_name"]]
home_building_debt=[r for r in regular if r["site_type"]=="HOME" and not r["accepted_venue_key"]
                    and not r["curated_venue_name"]]
assert (len(home_exact),len(home_building_debt))==(1451,113)
assert all(r["site_research_status"]=="RESEARCHED_UNRESOLVED_HOME_VENUE" and r["site_research_basis"] for r in home_building_debt)
opphome=[r for r in regular if r["site_type"]=="OPPONENT_HOME"]
assert len(opphome)==1062 and all(not r["accepted_venue_key"] for r in opphome)

vcols,venues=readcsv(P/"stage4-authoring/venues.csv")
vidx={v["venue_key"]:v for v in venues}
assert len(vidx)==len(venues)==26
assignments=Counter(r["accepted_venue_key"] for r in regular if r["accepted_venue_key"])
assert set(assignments)==set(vidx)
assert all(assignments[k]==int(v["games_currently_assigned"]) for k,v in vidx.items())
assert sum(assignments.values())==1509
assert len({x["venue_id"] for x in venues if x["venue_id"]})==25
provisional=[x for x in venues if not x["venue_id"]]
assert len(provisional)==1 and provisional[0]["venue_key"]=="provisional-johnson-gymnasium-new-mexico"
# This is one known physical gym under a research-local provisional key, NOT an ambiguous venue pairing.
assert set(r["accepted_venue_key"] for r in home_exact)=={
 "carlisle-gymnasium-new-mexico","provisional-johnson-gymnasium-new-mexico","the-pit"}

assert not O.exists()
O.mkdir(parents=True)
extra=["stage3a_final_population","stage3a_final_site_type","stage3a_final_venue_name",
       "stage3a_final_city","stage3a_final_state","stage3a_final_country",
       "stage3a_final_site_disposition","stage3a_site_research_status","stage3a_site_research_basis"]
assert not set(extra)&set(cols)
rows=[]
opponent_sidecar=[]
home_exceptions=[]
neutral_debt=[]
unresolved_han=[]
postseason_ids=[]
dispositions=Counter()
basis_opponent=("Accepted regular-season OPPONENT_HOME site classification from Stage 3A-1; "
 "the target school is not responsible for opponent-home physical-building archaeology. "
 "Preserve exact accepted road designation without inferring any building or locality.")
for oldrow in old:
 row=dict(oldrow)
 row.update({k:"" for k in extra})
 pop="REGULAR_SEASON" if row["game_type"]=="REGULAR_SEASON" else "POSTSEASON_DEFERRED"
 row["stage3a_final_population"]=pop
 if pop=="POSTSEASON_DEFERRED":
  row["stage3a_final_site_type"]=""
  row["stage3a_final_site_disposition"]="STAGE3B_POSTSEASON_SITE_RESEARCH_REQUIRED"
  postseason_ids.append(row["research_game_id"])
 else:
  site=row["site_type"]
  row["stage3a_final_site_type"]=site
  for dest,src in [("stage3a_final_venue_name","curated_venue_name"),
    ("stage3a_final_city","curated_venue_city"),
    ("stage3a_final_state","curated_venue_state"),
    ("stage3a_final_country","curated_venue_country")]:
   row[dest]=row[src]
  if site=="HOME":
   if row["accepted_venue_key"]:
    row["stage3a_final_site_disposition"]="ACCEPTED_EXACT_HOME_VENUE"
   else:
    row["stage3a_final_site_disposition"]="HOME_RESEARCHED_UNRESOLVED_BUILDING"
    row["stage3a_site_research_status"]="RESEARCHED_UNRESOLVED"
    row["stage3a_site_research_basis"]=row["site_research_basis"]
    home_exceptions.append(dict(research_game_id=row["research_game_id"],
      city=row["curated_venue_city"],state=row["curated_venue_state"],
      parent_status=row["site_research_status"],basis=row["site_research_basis"]))
  elif site=="OPPONENT_HOME":
   row["stage3a_final_site_disposition"]="OPPONENT_HOME_OUTSIDE_SOURCE_SCHOOL_BUILDING_RESPONSIBILITY"
   opponent_sidecar.append(dict(research_game_id=row["research_game_id"],
    season=row["season"],opponent_key=row["canonical_opponent_key"],
    source_venue_token="",basis=basis_opponent))
  elif site=="UNKNOWN":
   row["stage3a_final_site_disposition"]="HAN_RESEARCHED_UNRESOLVED_PRIOR_STAGE3A1"
   row["stage3a_site_research_status"]="RESEARCHED_UNRESOLVED"
   row["stage3a_site_research_basis"]=row["site_research_basis"]
   unresolved_han.append(dict(research_game_id=row["research_game_id"],
     existing_status=row["site_research_status"],basis=row["site_research_basis"]))
  else:
   assert site=="NEUTRAL"
   if row["research_game_id"] in {x["research_game_id"] for x in foreign}:
    row["stage3a_final_site_disposition"]="MODERN_OUTSIDE_US_RESEARCH_SUFFICIENT_LOCALITY"
   elif int(row["season"][:4])>=1996:
    assert row["accepted_venue_key"]
    row["stage3a_final_site_disposition"]="MODERN_EXACT_VENUE_COMPLETE"
   elif row["research_game_id"] in {x["research_game_id"] for x in exact_hist}:
    row["stage3a_final_site_disposition"]="HISTORICAL_EXACT_VENUE_COMPLETE"
   elif row["research_game_id"] in {x["research_game_id"] for x in local_hist}:
    row["stage3a_final_site_disposition"]="HISTORICAL_LOCALITY_SUFFICIENT_BUILDING_DEBT"
    row["stage3a_site_research_status"]="RESEARCHED_PARTIAL"
    row["stage3a_site_research_basis"]=row["stage3a3_tier4_historical_research_note"]
    neutral_debt.append(dict(research_game_id=row["research_game_id"],
      disposition="HISTORICAL_LOCALITY_ACCEPTED_EXACT_BUILDING_ENRICHMENT_UNRESOLVED",
      city=row["curated_venue_city"],state=row["curated_venue_state"],
      source=row["curation_provenance"],basis=row["stage3a3_tier4_historical_research_note"]))
   else:
    assert row["research_game_id"] in unknown_ids
    row["stage3a_final_site_disposition"]="HISTORICAL_TERMINAL_RESEARCHED_UNKNOWN_LOCALITY"
    row["stage3a_site_research_status"]="RESEARCHED_UNRESOLVED"
    row["stage3a_site_research_basis"]=row["stage3a3_tier4_historical_research_note"]
    neutral_debt.append(dict(research_game_id=row["research_game_id"],
      disposition="HISTORICAL_TERMINAL_RESEARCHED_UNKNOWN_LOCALITY",
      city="",state="",source="",basis=row["stage3a3_tier4_historical_research_note"]))
 dispositions[row["stage3a_final_site_disposition"]]+=1
 rows.append(row)
assert sum(dispositions.values())==2891
assert len(opponent_sidecar)==1062 and len(home_exceptions)==113
assert len(neutral_debt)==39 and len(unresolved_han)==2 and len(postseason_ids)==164
assert dispositions=={
 "ACCEPTED_EXACT_HOME_VENUE":1451,
 "HOME_RESEARCHED_UNRESOLVED_BUILDING":113,
 "OPPONENT_HOME_OUTSIDE_SOURCE_SCHOOL_BUILDING_RESPONSIBILITY":1062,
 "HAN_RESEARCHED_UNRESOLVED_PRIOR_STAGE3A1":2,
 "MODERN_OUTSIDE_US_RESEARCH_SUFFICIENT_LOCALITY":2,
 "MODERN_EXACT_VENUE_COMPLETE":55,
 "HISTORICAL_EXACT_VENUE_COMPLETE":3,
 "HISTORICAL_LOCALITY_SUFFICIENT_BUILDING_DEBT":34,
 "HISTORICAL_TERMINAL_RESEARCHED_UNKNOWN_LOCALITY":5,
 "STAGE3B_POSTSEASON_SITE_RESEARCH_REQUIRED":164
}
savecsv(O/"stage3a4-final-game-ledger.csv",cols+extra,rows)
newcols,actual=readcsv(O/"stage3a4-final-game-ledger.csv")
assert newcols==cols+extra and len(actual)==2891
for a,b in zip(old,actual):
 assert a["research_game_id"]==b["research_game_id"]
 assert all(a[k]==b[k] for k in cols),a["research_game_id"]
assert all(r["stage3a_final_population"] and r["stage3a_final_site_disposition"] for r in actual)
assert all(r["stage3a_site_research_status"] in {"","RESEARCHED_PARTIAL","RESEARCHED_UNRESOLVED"} for r in actual)
assert sum(bool(r["stage3a_site_research_status"]) for r in actual)==154

save(O/"stage3a4-opponent-home-outside-responsibility.json",opponent_sidecar)
save(O/"stage3a4-home-venue-exceptions.json",home_exceptions)
save(O/"stage3a4-neutral-research-debt.json",neutral_debt)
save(O/"stage3a4-han-researched-unresolved.json",unresolved_han)
save(O/"stage3a4-postseason-handoff.json",postseason_ids)
for name in ("opponents.csv","venues.csv","institutional-scope.json"):
 target=O/"stage4-authoring"/name
 target.parent.mkdir(exist_ok=True)
 target.write_bytes((P/"stage4-authoring"/name).read_bytes())

# Exercise exact current-main permanent opponent-home accounting reconciler, not a replica.
python_path.insert(0,str(Path(".current-main/tools").resolve()))
from research_stage3a4_accounting import reconcile_opponent_home_outside_responsibility
tmp=Path("/tmp/new-mexico-stage3a4-current-archive.zip")
with zipfile.ZipFile(tmp,"w",compression=zipfile.ZIP_DEFLATED) as z:
 for name in ("stage3a4-opponent-home-outside-responsibility.json",):
  z.write(O/name,name)
# This contract also validates manifested status below.
status=dict(schema_version=1,kind="NEW_MEXICO_STAGE3A4_MECHANICAL_CLOSEOUT_V1",
 school_key="new-mexico",state="STAGE_3A4_COMPLETE_STAGE3B_NOT_STARTED",
 immutable_research_base_sha=BASE,verified_policy_main_sha=MAIN,
 parent_checkpoint=P.name,parent_research_commit_sha=PARENT,parent_ledger_sha256=sha(P/"stage3a3-tier4-working-ledger.csv"),
 stage1_accepted_game_count=2891,stage1_stable_id_exact_set_match=True,stage1_source_fact_parity=True,
 full_ledger_rows=2891,regular_season_rows=2727,postseason_deferred_rows=164,
 site_census=dict(census),site_dispositions=dict(sorted(dispositions.items())),
 home_exact_venue_rows=1451,home_building_researched_unresolved_rows=113,home_unknown_city_state_rows=0,
 opponent_home_rows_outside_source_school_building_responsibility=1062,
 neutral_total=99,neutral_modern_total=57,neutral_modern_complete=57,
 neutral_modern_exact_physical_venue=55,neutral_modern_overseas_locality_sufficient=2,
 neutral_historical_total=42,neutral_historical_exact_venue=3,
 neutral_historical_locality_sufficient_building_blank=34,neutral_historical_researched_unknown_locality=5,
 neutral_unscreened_historical_rows=0,han_researched_unresolved_rows=2,
 stage4_physical_venue_keys=26,stage4_physically_ambiguous_venue_keys=0,
 provisional_local_venue_keys=1,stage4_venue_assignments=1509,
 preserved_all_prior_ledger_fields=True,stage4_authoring_capsule_byte_preserved=True,
 current_main_mutated=False,stage3b_started=False,
 stop_boundary="STOP_STAGE3A_COMPLETE_STAGE3B_REQUIRES_OWNER_PROCEED",
 next_bounded_assignment="Stage 3B postseason H/A/N and exact venue research on 164 deferred games")
save(O/"stage3a4-status.json",status)
tmp.unlink(missing_ok=True)
with zipfile.ZipFile(tmp,"w",compression=zipfile.ZIP_DEFLATED) as z:
 for name in ("stage3a4-opponent-home-outside-responsibility.json","stage3a4-status.json"):
  z.write(O/name,name)
with zipfile.ZipFile(tmp) as z:
 recon,defects,summary=reconcile_opponent_home_outside_responsibility(z,"",
  {"files":[{"name":"stage3a4-opponent-home-outside-responsibility.json"},{"name":"stage3a4-status.json"}]},
  actual,normalize_game_type=lambda x:x,normalize_site=lambda x:x,
  project_game_id=lambda x:x.get("research_game_id",""))
assert not defects and summary["reconciled"] and summary["sidecar_rows"]==1062,(defects[:5],summary)
assert summary["material_literal_source_gap_rows"]==0
tmp.unlink(missing_ok=True)

save(O/"stage3a4-qa-report.json",dict(
 full_ledger_source_parent_sha256=sha(P/"stage3a3-tier4-working-ledger.csv"),
 stage1_game_id_set_reconciled=True,stage1_literal_source_fields_reconciled=True,
 game_type_census=dict(Counter(r["game_type"] for r in actual)),
 regular_season_site_census=dict(census),postseason_deferred_stable_ids=164,
 final_dispositions=dict(sorted(dispositions.items())),
 stage4_venue_assignments_reconciled=True,
 opponent_home_sidecar_reconciler=summary,
 material_unknown_hist_ids=sorted(unknown_ids),
 material_unknown_han_ids=sorted(x["research_game_id"] for x in unresolved_han),
 ambiguity_count=0,
 original_parent_fields_byte_semantically_unchanged=True,
 artifact_stage3a4_authoring_source="research/new-mexico/checkpoints/0019-stage3a3-tier4-historical-location-complete",
 stage3b_started=False))
(O/"README.md").write_text(
 "# New Mexico — Stage 3A-4 mechanical regular-season closeout, checkpoint 0020\n\n"+
 "Parent Research HEAD: "+PARENT+". Immutable research base: "+BASE+".\n"+
 "Authenticated policy main: "+MAIN+".\n\n"+
 "Complete 2,891 game final Stage 3A row-level ledger mechanically reconciled with Stage 1 exact stable game IDs and source score/opponent/date/game-type facts. Existing Stage 3A-3 ledger columns and all accepted values preserved.\n"+
 "Regular season: HOME 1,564; OPPONENT_HOME 1,062; NEUTRAL 99; UNKNOWN H/A/N 2. Postseason 164 games deferred without any Stage 3B adjudication.\n"+
 "HOME: 1,451 exact known buildings, 113 historically researched unresolved building identifiers with Albuquerque city/state complete. Opponent-home physical-building research remains outside target-school responsibility, reconciled in a 1,062-ID manifested sidecar using the repository permanent accountant.\n"+
 "NEUTRAL: all 57 modern completed (55 exact physical venues, two Mexico resort/city locality under foreign-site policy); 42 historical reviewed (3 exact, 34 supported city/state with nonblocking blank building, 5 bounded researched unknown localities). No residual row research reopened.\n"+
 "Two 1920 New Mexico–Arizona games remain accepted RESEARCHED_UNRESOLVED H/A/N and are not guessed.\n"+
 "The 26 venue capsule keys match all 1,509 actual assignments; one supported provisional Johnson Gymnasium key is not an ambiguous physical identity. Existing venues.csv, opponents.csv and scope.json preserved byte-for-byte.\n"+
 "The 3A-4 final ledger adds controlled terminal status/basis and a complete downstream disposition, not revised source or game facts. Does not launch Stage 3B, mutate main, or reopen earlier research.\n",encoding="utf-8")
payload=[]
for file in sorted(O.rglob("*")):
 if file.is_file() and file.name not in ("checkpoint-content-hashes.json","manifest.json"):
  data=file.read_bytes()
  payload.append(dict(name=file.relative_to(O).as_posix(),path=file.relative_to(O).as_posix(),bytes=len(data),sha256=hashlib.sha256(data).hexdigest()))
save(O/"manifest.json",dict(schema_version=1,kind="NEW_MEXICO_STAGE3A4_COMPLETE_MANIFEST_V1",
 school_key="new-mexico",research_base_sha=BASE,main_sha=MAIN,source_parent_sha=PARENT,
 files=payload))
allhash=list(payload)
b=(O/"manifest.json").read_bytes()
allhash.append(dict(path="manifest.json",bytes=len(b),sha256=hashlib.sha256(b).hexdigest()))
save(O/"checkpoint-content-hashes.json",dict(schema_version=1,kind="NEW_MEXICO_STAGE3A4_COMPLETE_CHECKPOINT_V1",
 parent_research_commit_sha=PARENT,parent_checkpoint=P.name,immutable_research_base_sha=BASE,
 verified_main_sha=MAIN,state=status["state"],files=allhash))
print(json.dumps(status,indent=2,sort_keys=True))
