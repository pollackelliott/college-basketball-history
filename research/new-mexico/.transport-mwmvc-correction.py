#!/usr/bin/env python3
"""Owner-approved narrow New Mexico MW/MVC Challenge game-type correction.
Do not edit or rewrite accepted earlier checkpoints; serialize corrected full states
as one successor Research checkpoint and prove an exact eight-row delta.
"""
import csv, hashlib, json
from pathlib import Path
from collections import Counter

ROOT=Path("research/new-mexico/checkpoints")
P=ROOT/"0020-stage3a4-regular-season-closeout"
DIAG=ROOT/"0021-stage3b-intake-game-type-discrepancy"
S1=ROOT/"0004-stage1-complete-game-universe"/"accepted-source-games.csv"
S2=ROOT/"0006-stage2-complete-opponent-identities"/"structured-stage2-ledger.csv"
S3=P/"stage3a4-final-game-ledger.csv"
OUT=ROOT/"0022-owner-approved-mw-mvc-correction"
PARENT="21534e0a27b2a6ee53838132681326076ffed9d7"
MAIN="e93cb113fed2255e3cf0904fc8fbbeda92802868"
BASE="242370fc551fd749c157c74d92917ddfafbe40e0"
BASIS="OWNER_APPROVED_MW_MVC_INTERCONFERENCE_CHALLENGE_REGULAR_SEASON_2026_11_29"
SITE_NOTE=("Owner-approved 2026-11-29 MW/MVC Challenge classification correction; "
           "same-season accepted at/vs source marking supports H/A/N, "
           "and prior accepted The Pit facility chronology supports four HOME games; "
           "no opponent-home venue inferred.")
IDS=("NM-2009-10-0012","NM-2010-11-0006","NM-2011-12-0008","NM-2012-13-0008",
     "NM-2015-16-0003","NM-2016-17-0008","NM-2017-18-0007","NM-2018-19-0005")
IDSET=set(IDS)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rd(p):
 with p.open(encoding="utf-8",newline="") as f:
  c=csv.DictReader(f);return c.fieldnames,list(c)
def wr(p,keys,rows):
 with p.open("w",encoding="utf-8",newline="") as f:
  w=csv.DictWriter(f,fieldnames=keys,lineterminator="\n")
  w.writeheader();w.writerows(rows)
def dump(p,obj):p.write_text(json.dumps(obj,ensure_ascii=False,sort_keys=True,indent=2)+"\n",encoding="utf-8")
def verify_cp(folder):
 j=json.loads((folder/"checkpoint-content-hashes.json").read_text())
 for item in j["files"]:
  p=folder/item["path"]
  assert p.is_file() and len(p.read_bytes())==item["bytes"] and sha(p)==item["sha256"],str(p)
 return j

m=verify_cp(P)
assert m["kind"]=="NEW_MEXICO_STAGE3A4_COMPLETE_CHECKPOINT_V1"
assert m["parent_research_commit_sha"]=="54f5c548c2bc0e8eec4ad6281a3f9306b6a19f09"
assert m["immutable_research_base_sha"]==BASE
status=json.loads((P/"stage3a4-status.json").read_text())
assert status["state"]=="STAGE_3A4_COMPLETE_STAGE3B_NOT_STARTED"
assert (status["regular_season_rows"],status["postseason_deferred_rows"])==(2727,164)
assert (status["home_exact_venue_rows"],status["opponent_home_rows_outside_source_school_building_responsibility"])==(1451,1062)
d=json.loads((DIAG/"stage3b-intake-status.json").read_text())
manifest=json.loads((DIAG/"manifest.json").read_text())
assert d["parent_research_head"]=="b35a54c8821076c62170a36a4fe76b2e58ac69b1"
assert d["state"]=="STAGE3B_INTAKE_PAUSED_PRIOR_STAGE_HISTORICAL_CLASSIFICATION_GATE"
assert d["immutable_research_base_sha"]==BASE
assert tuple(d["exact_affected_game_ids"])==IDS
assert manifest["read_only_diagnostic"] and manifest["parent_research_head"]==d["parent_research_head"]
accepted=json.loads((DIAG/"affected-eight-source-rows.json").read_text())
assert len(accepted)==8 and {x["research_game_id"] for x in accepted}==IDSET

ledgers=[rd(x) for x in (S1,S2,S3)]
for keys,rows in ledgers:
 assert len(rows)==2891 and len({x["research_game_id"] for x in rows})==2891
baseorder=[x["research_game_id"] for x in ledgers[0][1]]
assert all([x["research_game_id"] for x in rows]==baseorder for _,rows in ledgers)
originals=[{x["research_game_id"]:dict(x) for x in rows} for _,rows in ledgers]
for i in range(3):
 assert {x["research_game_id"] for x in ledgers[i][1] if x["source_opponent_annotation"]=="MW/MVC"}==IDSET
 for row in ledgers[i][1]:
  if row["research_game_id"] in IDSET:
   assert row["game_type"]=="CONFERENCE_TOURNAMENT" and row["game_type_basis"]=="SOURCE_MW_WAC_MARCH_TAG"
   assert row["source_site_token"] in ("","at")
   assert row["source_row_literal"]==next(x["source_row_literal"] for x in accepted if x["research_game_id"]==row["research_game_id"])

rows=ledgers[2][1]
idx={x["research_game_id"]:x for x in rows}
seasons={}
for row in rows:
 if row["game_type"]=="REGULAR_SEASON":
  seasons.setdefault(row["season"],[]).append(row)
for id in IDS:
 row=idx[id]
 assert row["site_type"]=="UNKNOWN" and row["stage3a_final_population"]=="POSTSEASON_DEFERRED"
 assert row["stage3a_final_site_type"]=="" and row["stage3a_final_site_disposition"]=="STAGE3B_POSTSEASON_SITE_RESEARCH_REQUIRED"
 assert not any(row[k] for k in ("curated_venue_name","curated_venue_city","curated_venue_state","curated_venue_country","accepted_venue_key","site_research_status","site_research_basis"))
 cohort=seasons[row["season"]]
 assert {"","at","vs"}.issubset({x["source_site_token"] for x in cohort})
 home=next((x for x in cohort if x["site_type"]=="HOME" and x["accepted_venue_key"]=="the-pit"),None)
 road=next((x for x in cohort if x["site_type"]=="OPPONENT_HOME" and x["source_site_token"]=="at"),None)
 assert home and road and home["stage3a2_home_venue_status"]=="PRIMARY_HOME_CHRONOLOGY_SUPPORTED"
 assert (home["curated_venue_name"],home["curated_venue_city"],home["curated_venue_state"],home["curated_venue_country"])==("The Pit","Albuquerque","NM","USA")

audit=[]
for i,(keys,rs) in enumerate(ledgers):
 for row in rs:
  id=row["research_game_id"]
  if id not in IDSET:continue
  prior=dict(row)
  row["game_type"]="REGULAR_SEASON"
  row["game_type_basis"]=BASIS
  if i==2:
   road=(row["source_site_token"]=="at")
   row["site_type"]="OPPONENT_HOME" if road else "HOME"
   row["stage3a_final_population"]="REGULAR_SEASON"
   row["stage3a_final_site_type"]=row["site_type"]
   row["stage3a_final_site_disposition"]=(
    "OPPONENT_HOME_OUTSIDE_SOURCE_SCHOOL_BUILDING_RESPONSIBILITY" if road else "ACCEPTED_EXACT_HOME_VENUE")
   row["stage3a2_resolution_note"]=SITE_NOTE
   if not road:
    home=next(x for x in seasons[row["season"]] if x["site_type"]=="HOME" and x["accepted_venue_key"]=="the-pit")
    for k in ("curated_venue_name","curated_venue_city","curated_venue_state",
              "curated_venue_country","accepted_venue_key",
              "stage3a2_home_venue_status","stage3a2_home_venue_basis"):
     row[k]=home[k]
    row["stage3a_final_venue_name"]=home["curated_venue_name"]
    row["stage3a_final_city"]=home["curated_venue_city"]
    row["stage3a_final_state"]=home["curated_venue_state"]
    row["stage3a_final_country"]=home["curated_venue_country"]
   assert road or row["accepted_venue_key"]=="the-pit"
  if i==2:
   audit.append(dict(research_game_id=id,season=row["season"],game_date=row["source_game_date"],
      original_literal=row["source_row_literal"],opponent_key=row["canonical_opponent_key"],
      old_game_type=prior["game_type"],old_basis=prior["game_type_basis"],
      new_game_type=row["game_type"],source_site_token=row["source_site_token"],
      old_site_type=prior["site_type"],new_site_type=row["site_type"],
      venue_key=row["accepted_venue_key"],site_basis=SITE_NOTE))
assert len(audit)==8

allowed_type={"game_type","game_type_basis"}
allowed_site=allowed_type|{"site_type","stage3a_final_population","stage3a_final_site_type",
 "stage3a_final_site_disposition","stage3a2_resolution_note",
 "curated_venue_name","curated_venue_city","curated_venue_state","curated_venue_country",
 "accepted_venue_key","stage3a2_home_venue_status","stage3a2_home_venue_basis",
 "stage3a_final_venue_name","stage3a_final_city","stage3a_final_state","stage3a_final_country"}
for i,(keys,rs) in enumerate(ledgers):
 changed=set()
 for row in rs:
  id=row["research_game_id"]
  delta={k for k in keys if row[k]!=originals[i][id][k]}
  if id not in IDSET:
   assert not delta,(i,id,delta)
  else:
   assert {"game_type","game_type_basis"}<=delta and delta <=(allowed_site if i==2 else allowed_type),(i,id,delta)
   changed.add(id)
 assert changed==IDSET

counts=Counter(x["game_type"] for x in rows)
assert counts=={"REGULAR_SEASON":2735,"CONFERENCE_TOURNAMENT":85,"POSTSEASON":44,"NCAA_TOURNAMENT":27}
regular=[x for x in rows if x["game_type"]=="REGULAR_SEASON"]
postseason=[x for x in rows if x["game_type"]!="REGULAR_SEASON"]
han=Counter(x["site_type"] for x in regular)
assert han=={"HOME":1568,"OPPONENT_HOME":1066,"NEUTRAL":99,"UNKNOWN":2}
assert len(postseason)==156
assert sum(x["site_type"]=="HOME" and bool(x["accepted_venue_key"]) for x in regular)==1455
assert sum(x["site_type"]=="HOME" and not x["accepted_venue_key"] for x in regular)==113
oldhandoff=json.loads((P/"stage3a4-postseason-handoff.json").read_text())
handoff=[id for id in oldhandoff if id not in IDSET]
assert len(oldhandoff)==164 and len(handoff)==156
assert set(handoff)=={x["research_game_id"] for x in postseason}
sidecar=json.loads((P/"stage3a4-opponent-home-outside-responsibility.json").read_text())
assert len(sidecar)==1062
roadbasis=sidecar[0]["basis"]
assert "OPPONENT_HOME" in roadbasis
for item in audit:
 if item["new_site_type"]=="OPPONENT_HOME":
  sidecar.append(dict(basis=roadbasis,opponent_key=item["opponent_key"],
    research_game_id=item["research_game_id"],season=item["season"],source_venue_token=""))
assert len(sidecar)==1066 and len({x["research_game_id"] for x in sidecar})==1066
assert {x["research_game_id"] for x in sidecar}=={x["research_game_id"] for x in regular if x["site_type"]=="OPPONENT_HOME"}
vcols,venues=rd(P/"stage4-authoring/venues.csv")
assert len(venues)==26
pit=[x for x in venues if x["venue_key"]=="the-pit"]
assert len(pit)==1 and pit[0]["venue_id"]=="VEN-000208" and pit[0]["games_currently_assigned"]=="990"
pit[0]["games_currently_assigned"]="994"
pit[0]["notes"]+=" | Four owner-approved MW/MVC Challenge HOME games restored via 2026-11-29 game-type correction. No new venue registration."
assign=Counter(x["accepted_venue_key"] for x in regular if x["accepted_venue_key"])
assert len(assign)==26 and sum(assign.values())==1513
assert all(assign[x["venue_key"]]==int(x["games_currently_assigned"]) for x in venues)
assert (len([x for x in audit if x["new_site_type"]=="HOME"]),
        len([x for x in audit if x["new_site_type"]=="OPPONENT_HOME"]))==(4,4)
final=Counter(x["stage3a_final_site_disposition"] for x in rows)
assert final["STAGE3B_POSTSEASON_SITE_RESEARCH_REQUIRED"]==156
assert final["ACCEPTED_EXACT_HOME_VENUE"]==1455
assert final["OPPONENT_HOME_OUTSIDE_SOURCE_SCHOOL_BUILDING_RESPONSIBILITY"]==1066
assert final["HISTORICAL_TERMINAL_RESEARCHED_UNKNOWN_LOCALITY"]==5
assert final["HOME_RESEARCHED_UNRESOLVED_BUILDING"]==113

assert not OUT.exists()
OUT.mkdir(parents=True)
wr(OUT/"corrected-stage1-source-games.csv",*ledgers[0])
wr(OUT/"corrected-stage2-structured-ledger.csv",*ledgers[1])
wr(OUT/"corrected-stage3a4-final-game-ledger.csv",*ledgers[2])
dump(OUT/"stage3a4-postseason-handoff.json",handoff)
dump(OUT/"stage3a4-opponent-home-outside-responsibility.json",sidecar)
dump(OUT/"owner-approved-eight-row-deltas.json",audit)
q=dict(schema_version=1,kind="NEW_MEXICO_OWNER_APPROVED_GAME_TYPE_CORRECTION_FULL_POPULATION_QA_V1",
    all_prior_game_identities_scores_opponents_source_literals_preserved=True,
    exact_affected_game_ids=list(IDS),full_game_count=2891,
    game_type_counts=dict(counts),regular_site_counts=dict(han),
    exact_home_building_assignments=1455,researched_home_building_unknowns=113,
    total_venue_assignments=1513,postseason_handoff_count=156,
    all_non_target_rows_field_identical=True,conference_tournament_population=85,
    existing_neutral_research_unchanged=True,prior_1919_arizona_unknowns_unchanged=True,
    next_stage="STAGE3B_RESTART_AT_EXACT_156_GAME_POSTSEASON_INTAKE",
    main_mutated=False)
dump(OUT/"stage3a4-qa-reconciliation.json",q)
s=dict(schema_version=1,kind="NEW_MEXICO_APPROVED_MW_MVC_CORRECTION_V1",
    state="EIGHT_OWNER_APPROVED_GAME_TYPES_CORRECTED_STAGE3A_RECONCILED_STAGE3B_NOT_STARTED",
    school_key="new-mexico",owner_approval="APPROVED. PROCEED",
    owner_approval_scope="Exactly eight 2009-2018 MW/MVC Challenge games: CONFERENCE_TOURNAMENT -> REGULAR_SEASON, with narrow downstream reconciliation",
    research_base_sha=BASE,parent_research_commit_sha=PARENT,protected_policy_main_sha=MAIN,
    predecessor_diagnostic="0021-stage3b-intake-game-type-discrepancy",
    predecessor_stage3a4="0020-stage3a4-regular-season-closeout",
    source_stage1_sha256=sha(S1),source_stage2_sha256=sha(S2),source_stage3a4_sha256=sha(S3),
    owner_approved_game_ids=list(IDS),changed_game_type_rows=8,all_game_universe=2891,
    regular_season_count=2735,conference_tournament_count=85,postseason_count=44,ncaa_tournament_count=27,
    regular_season_home=1568,regular_season_opponent_home=1066,regular_season_neutral=99,
    regular_season_unknown=2,corrected_home_rows=4,corrected_away_rows=4,
    full_home_exact_building=1455,full_home_researched_building_unknown=113,
    neutral_research_population_unchanged=99,postseason_handoff_count=156,
    stage4_venue_usage_count=1513,stage4_physical_venue_rows=26,shared_venue_mutations=0,
    source_game_semantics_and_opponent_mapping_preserved=True,
    original_prior_checkpoints_immutable=True,stage3b_site_research_started=False,
    protected_main_mutated=False,
    next_bounded_assignment="Stage 3B site research on exact 156 deferred NCAA/conference/other postseason games; owner shared conference-tournament reference first")
dump(OUT/"correction-status.json",s)
dump(OUT/"stage3a4-status.json",{**s,
 "opponent_home_rows_outside_source_school_building_responsibility":1066,
 "state":"STAGE_3A4_OWNER_APPROVED_CORRECTION_COMPLETE_STAGE3B_NOT_STARTED"})
cap=OUT/"stage4-authoring"
cap.mkdir()
wr(cap/"venues.csv",vcols,venues)
for fn in ("institutional-scope.json","opponents.csv"):
 (cap/fn).write_bytes((P/"stage4-authoring"/fn).read_bytes())
(OUT/"README.md").write_text(
 "# New Mexico — owner-approved eight MW/MVC Challenge game-type corrections\n\n"
 "Parent Research SHA: "+PARENT+". Protected policy main: "+MAIN+". Immutable research base: "+BASE+".\n\n"
 "The owner approved exactly eight November/December 2009-2018 Mountain West–Missouri Valley Challenge games from CONFERENCE_TOURNAMENT to REGULAR_SEASON. This correction supersedes only those exact game types and necessary downstream site/accounting fields in new complete source, Stage 2, and Stage 3A ledgers; original checkpoints remain immutable.\n\n"
 "All 2,891 game identities, dates, opponents, scores, original literals, W/L results, and all unrelated rows remain unmodified. Source score and opponent-mapping provenance is preserved. The old automatic source basis SOURCE_MW_WAC_MARCH_TAG is retained verbatim in the correction audit alongside its owner-approved replacement.\n\n"
 "All eight affected seasons use both at and vs regular-season source tokens. Four at games are road OPPONENT_HOME, with no opponent building inferred. Four unmarked games are HOME and inherit the accepted same-season The Pit venue identity (VEN-000208, Albuquerque NM). No new global or local physical venue identity is added.\n\n"
 "Corrected game types: 2,735 REGULAR_SEASON, 85 CONFERENCE_TOURNAMENT, 44 POSTSEASON, 27 NCAA_TOURNAMENT. Corrected regular-season H/A/N: HOME 1,568; OPPONENT_HOME 1,066; NEUTRAL 99; UNKNOWN 2. Postseason deferred handoff 156. Venue capsule The Pit count +4, total accepted venue assignment usages 1,513.\n\n"
 "Authoritative 0020/0021 predecessor checkpoints remain frozen as accepted historical evidence but are superseded for the eight corrected game-type and resulting Stage 3A site/partition cells. Stage 3B postseason site research not yet begun. Protected main unchanged.\n",encoding="utf-8")
files=[]
for f in sorted(OUT.rglob("*")):
 if f.is_file() and f.name!="checkpoint-content-hashes.json":
  b=f.read_bytes()
  files.append(dict(path=f.relative_to(OUT).as_posix(),bytes=len(b),sha256=hashlib.sha256(b).hexdigest()))
dump(OUT/"checkpoint-content-hashes.json",dict(schema_version=1,
 kind="NEW_MEXICO_APPROVED_MW_MVC_EIGHT_GAME_CORRECTION_CHECKPOINT_V1",
 source_parent_sha=PARENT,immutable_research_base_sha=BASE,policy_main_sha=MAIN,
 state=s["state"],files=files))
print(json.dumps(s,indent=2,sort_keys=True))
