# utsa source notes

Generated mechanically from durable Research checkpoint evidence. Literal row-level evidence remains preserved in source-games.csv.

## Research coverage declaration

- Primary-source historical results cutoff: 2022-2023
- Required completed-season cutoff: 2025-2026
- These cutoffs come from explicit Research source inventory and target coverage. A media-guide title or filename never establishes the results cutoff.

## Complete institutional Research scope

The following structured scope authority was carried from the Research checkpoint.

```json
{
  "kind": "COMPLETE_INSTITUTIONAL_RESEARCH_SCOPE_V1",
  "preservation_rule": "PRESERVE_ACCEPTED_PARENT_WORK_EXCEPT_GENUINE_CONTRADICTION",
  "program_inception_season": "1981-82",
  "publication_universe": "INCEPTION_THROUGH_PRESENT",
  "research_base_sha": "d8a9511cfb7b466a849f58f997a77b1b35fd1244",
  "schema_version": 1,
  "school_key": "utsa",
  "top_level_scope": "1981-82+",
  "transition_mode": "NEW_LANE"
}
```

## Durable row-level source families


## Principal home-facility chronology accounting

```json
{
  "kind": "PRINCIPAL_HOME_CHRONOLOGY_ACCOUNTING_V1",
  "principal_relationships": [
    {
      "evidence_basis": "https://goutsa.com/news/2025/08/04/utsa-athletics-to-celebrate-50-seasons-of-the-convocation-center | https://goutsa.com/convocation-center | https://goutsa.com/news/2008/09/07/convocation-center-floor-renovation-nearly-complete | UTSA 2023-24 media guide PDF pp. 47, 69: first game at Convocation Center 1981-12-11; institutional home since 1981.; owner-approved public card, stage3a2-owner-rulings.json, checkpoint 0011 f43c9d4dda0bae6936a8193719b145f1b0718024d03dab43ec00fef97ed2dc3e",
      "identity": [
        "utsa",
        "utsa-convocation-center",
        "PRIMARY_HOME",
        "1981-12-11",
        "present",
        "DAY"
      ]
    }
  ],
  "research_base_sha": "d8a9511cfb7b466a849f58f997a77b1b35fd1244",
  "residuals": [],
  "school_key": "utsa",
  "scope_basis": "Accepted INCEPTION+ scope (1981-82 onward), Stage 3A-2 owner ruling checkpoint 0011: principal Convocation Center from 1981-12-11 to PRESENT; HemisFair Arena and Alamodome explicitly excluded from public principal chronology while exact occasional HOME relationships retained.",
  "source_classes_examined": [
    "UTSA 2023-24 institutional media guide pp. 47, 51-69: home facility and game-level special-site evidence.",
    "UTSA official Convocation Center facility history and 50-season retrospective; accepted Stage 3A-2 source basis: https://goutsa.com/convocation-center ; https://goutsa.com/news/2025/08/04/utsa-athletics-to-celebrate-50-seasons-of-the-convocation-center .",
    "UTSA official 2008 floor renovation history and 2007 Alamodome exact-game report; Stage 3A-2 accepted facility chronology and owner review.",
    "Exact regular-season HOME population and special-site exceptions in Stage 3A-2 home assignments, reconciled at Stage 3A-4; owner ruling explicitly excluded both occasional facilities from principal card."
  ]
}
```

## Stage 6 source-preservation and physical venue repair

Literal raw source text, source site notation and accepted postseason event labels restored from the exact Stage 3B parent ledger; notes retain the original source, footnotes and accepted evidence.

Jacksonville Classic 2025: both UTSA final box scores identify Adams-Jenkins Complex. The UTSA recap name is erroneous, not an alias. https://storage.googleapis.com/goutsa-prod/2025/12/17/jw2xkHgmLoQIBYWhbUe3XUQlkL66mpQC1ci4q1oQ.pdf pp. 26–27 (official final box scores; visually verified); https://gseagles.com/sports/mens-basketball/stats/2025/utsa/boxscore/17207 ; https://goutsa.com/news/2025/09/18/mbb2025-jaxclassicmatchups ; https://ewutigerpride.com/facilities/adams-jenkins-community-sports-music-complex/2 ; https://auyellowjackets.com/news/2025/5/12/general-allen-celebrates-60-graduating-student-athletes-in-class-of-2025.aspx

Both deferred score contradictions were resolved by explicit owner approval, recorded in the Stage 6 checkpoint. Original literal score text and both evidence paths remain preserved.

## Stage 6 approved score corrections and final audit evidence

```json
{
  "exact_dates": {
    "final_blank": 0
  },
  "game_count": 1337,
  "home": {
    "all_home_rows": 622,
    "exact_game_venue_counts": {
      "Alamodome": 3,
      "HemisFair Arena": 7,
      "UTSA Convocation Center": 612
    },
    "home_venue_or_locality_gaps": 0,
    "owner_rulings_sha256": "e392eccc755179eac0122efea09139c2415e91abfa1ea25596e2c8c113cbe499",
    "principal_card": {
      "alternate": [],
      "principal": {
        "end": "PRESENT",
        "name": "UTSA Convocation Center",
        "regular_season_home_games": 602,
        "start": "1981-12-11"
      }
    }
  },
  "ncaa_rounds": {
    "basis": "Durable UTSA guide exact-game first rounds 1988, 1999, 2004 (64-team brackets); 2011 First Four and subsequent 64-team round, then called second round. Exact published game evidence in Stage 3B.",
    "blank_reviewed": 0,
    "changes": 0,
    "populated_reviewed": 5,
    "rows": [
      {
        "city": "Cincinnati",
        "curated_postseason_round": "R64",
        "curated_venue_name": "Riverfront Coliseum",
        "game_date": "1988-03-18",
        "normalized_opponent_key": "illinois",
        "source_game_id": "utsa-1987-88-031",
        "state": "OH"
      },
      {
        "city": "Denver",
        "curated_postseason_round": "R64",
        "curated_venue_name": "McNichols Sports Arena",
        "game_date": "1999-03-11",
        "normalized_opponent_key": "uconn",
        "source_game_id": "utsa-1998-99-029",
        "state": "CO"
      },
      {
        "city": "Seattle",
        "curated_postseason_round": "R64",
        "curated_venue_name": "KeyArena",
        "game_date": "2004-03-18",
        "normalized_opponent_key": "stanford",
        "source_game_id": "utsa-2003-04-033",
        "state": "WA"
      },
      {
        "city": "Dayton",
        "curated_postseason_round": "Play-in",
        "curated_venue_name": "University of Dayton Arena",
        "game_date": "2011-03-16",
        "normalized_opponent_key": "alabama-state",
        "source_game_id": "utsa-2010-11-033",
        "state": "OH"
      },
      {
        "city": "Cleveland",
        "curated_postseason_round": "R64",
        "curated_venue_name": "Rocket Arena",
        "game_date": "2011-03-18",
        "normalized_opponent_key": "ohio-state",
        "source_game_id": "utsa-2010-11-034",
        "state": "OH"
      }
    ]
  },
  "neutral": {
    "basis": "Verified Tier 1 exact-game project evidence scan and completed recurring/event/host/participant challenge evidence; all 60 regular-season neutral localities known. Historical building-only research not reopened. Modern three have documented host and opponent institutional attempts, not city-only inference.",
    "historical_building_debt": 15,
    "international_locality_sufficient": 3,
    "modern_rows": [
      {
        "city": "Springfield",
        "game_date": "1997-12-06",
        "site_research_basis": "1997 Pizza Hut Classic; UTSA guide edition marker; Missouri State 2025-26 guide p82 confirms exact edition Dec 5-6, UTSA opener. Host historical facility coverage and other-edition Pizza Hut Classic at Hammons do not alone establish exact edition building. Obvious Maine institutional search returned no results. https://missouristatebears.com/documents/download/2025/11/14/2025-26_MSU_MBB_Media_Guide_ver1.pdf#page=82 ; https://missouristatebears.com/news/2023/12/7/mens-basketball-bears-return-home-to-host-sam-houston-on-art-hains-day ; PDF screenshot inaccessible; aggregator Hammons indication discovery only.",
        "source_game_id": "utsa-1997-98-006",
        "state": "MO"
      },
      {
        "city": "Miami",
        "game_date": "2001-11-16",
        "site_research_basis": "2001 Florida International tournament; UTSA guide tournament marker establishes locality; FIU official schedule confirms host edition but exact building not available, other-edition Golden Panther Arena evidence does not cover exact edition. Maine institutional search returned no results. https://fiusports.com/sports/mens-basketball/schedule/2001-02 ; https://fiusports.com/news/2003/11/28/WBB_9470.aspx",
        "source_game_id": "utsa-2001-02-001",
        "state": "FL"
      },
      {
        "city": "Springfield",
        "game_date": "2001-12-07",
        "site_research_basis": "2001 Missouri State tournament; UTSA guide edition marker; Missouri State 2025-26 yearly results identify host tournament; exact building not established by other edition or facility chronology. Idaho State official search and university archive exact-edition query yielded no results; aggregator score 81 rather than 86 is discovery only, no correction. https://missouristatebears.com/documents/download/2025/11/14/2025-26_MSU_MBB_Media_Guide_ver1.pdf#page=83 ; https://missouristatebears.com/news/2007/11/19/Bears_host_Billikens_in_Hammons_Wednesday",
        "source_game_id": "utsa-2001-02-005",
        "state": "MO"
      }
    ],
    "modern_us_debt": 3,
    "postseason_exact_venue_gaps": 0
  },
  "new_external_research_this_turn": false,
  "opponents": {
    "ambiguous_current_program_matches": 0,
    "basis": "Stage 2 accepted mapping/alias evidence, complete owner scan and current registry comparison at same authenticated SHA. No new classification or key change.",
    "current_d1_keys": 156,
    "current_program_registry_blob": "fb6922278e866b6722680f8fff6323e28e6c238c",
    "current_venue_registry_blob": "40f77b1c13ae968e484fd043ac2f75cf47505769",
    "known_current_program_key_splits": 0,
    "missing_or_non_d1_keys": 0,
    "modern_non_d1_distinct_reviewed": 32,
    "non_d1_keys": 49,
    "non_d1_keys_now_d1": 0
  },
  "owner_non_d1_scan": {
    "approved": true,
    "approved_distinct_non_d1": 49,
    "approved_games": 145,
    "approved_scan_sha256": "811c1b3f403c05be26557143a6637174d3648b53043a12b0b4241a44e5fd8783",
    "owner_text": "Approved. Proceed",
    "scan_population_unchanged_in_candidate": true,
    "school_key": "utsa",
    "stage": "STAGE_5",
    "stage4_checkpoint_sha256": "4be95e46f4ad77b85d1cf038c818bf657f5d2f3762818458ba9b2159f47c462c"
  },
  "owner_score_corrections": [
    {
      "after": "58–85",
      "before": "58–95",
      "date": "1986-12-12",
      "evidence": [
        "https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/astateredwolves.com/documents/2025/11/7/2025-2026_MBB_MediaGuide.pdf#page=118",
        "https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/astateredwolves.com/documents/2023/11/3/2023-24-ArkansasState-MBK-ReferenceGuide.pdf#page=54"
      ],
      "field": "opponent_score",
      "literal_source_text": "12/12_ __at  Arkansas St.$_______________ L, 58-95",
      "new": "85",
      "old": "95",
      "opponent": "Arkansas State",
      "result": "L",
      "source_game_id": "utsa-1986-87-005"
    },
    {
      "after": "84–98",
      "before": "84–94",
      "date": "2015-11-23",
      "evidence": [
        "https://goutsa.com/news/2015/11/24/utsa-to-face-texas-southern-in-men-who-speak-up-main-event-finale",
        "https://static.ucasports.com/custompages/MBRecords/Men%27s%20Basketball%20Results.pdf#page=30"
      ],
      "field": "opponent_score",
      "literal_source_text": "11/23_ __vs. Central Arkansas^____________ L, 84-94",
      "new": "98",
      "old": "94",
      "opponent": "Central Arkansas",
      "result": "L",
      "source_game_id": "utsa-2015-16-005"
    }
  ],
  "postseason": 66,
  "prior_candidate_sha256": "7f44be5af22aa636d03432abbc67ad4617565bd5fb657945ffe932222abfd80c",
  "prior_stage6_projection_repair": {
    "event_or_tournament": 66,
    "raw_text": 1337,
    "row_provenance": 1337,
    "source_site_candidate": 748
  },
  "protected_main_sha": "740e4957eac4c91e2df95fe5d58ede639453ccc6",
  "record": {
    "L": 698,
    "W": 639
  },
  "regular_season": 1271,
  "remaining_site_gaps": 27,
  "research_base_sha": "d8a9511cfb7b466a849f58f997a77b1b35fd1244",
  "school_key": "utsa",
  "scope": {
    "accepted_top_level_scope": "1981-82+",
    "current_reference_baseline": "ABSENT; accepted explicit scope to register in serialized Implementation",
    "institutional_inception": "1981-82",
    "publication_universe": "INCEPTION_THROUGH_PRESENT"
  },
  "stage1_checkpoint_sha256": "f4cc1468845c89a915e072921682a30a6fbbba4745cf21ef2b4387ab03aa75e7",
  "stage1_stage3a_stage3b_final_stable_id_partition": "PASS",
  "stage3a_ledger_sha256": "4c8360e4689feff3838bf9f5d5e69081a16147031089f30175e4bced774c780d",
  "stage3b_ledger_sha256": "9972f686e0c455d69297ed49dc657968ee44fca50b83f5099fa0984b5b83b660",
  "stage6_parent_sha256": "333e2bfb87f53d9b9ddaa73571f359314f9057216842ad704317f4f0dfad5411",
  "status": "PASS",
  "unknown_han": {
    "basis": "Reviewed accepted row-level source/series contradictions and bounded reciprocal attempts from Stage 3A-1; no concrete additional systematic source class identified. Current-main key comparison and previously checked published reciprocal evidence preserved. Do not infer from geography.",
    "count": 6,
    "decade_counts": {
      "1980s": 3,
      "1990s": 1,
      "2000s": 2
    },
    "rows": [
      {
        "game_date": "1986-01-27",
        "normalized_opponent_key": "new-orleans",
        "site_research_basis": "New Orleans official covering record not located in prior bounded search. Sports Reference / mcubed / IN CC Stats discovery points to HOME, but no decisive institutional or contemporaneous evidence located; cannot override contradictory target schedule and series. Original exact source schedule and series evidence preserved in contradiction ledger.",
        "site_research_status": "RESEARCHED_UNRESOLVED",
        "source_game_id": "utsa-1985-86-019"
      },
      {
        "game_date": "1987-02-21",
        "normalized_opponent_key": "hardin-simmons",
        "site_research_basis": "Hardin-Simmons official covering schedule not located. IN CC Stats discovery suggests UTSA HOME, but no decisive institutional or contemporaneous evidence; preserve conflicting HOME/AWAY literals. Original exact source schedule and series evidence preserved in contradiction ledger.",
        "site_research_status": "RESEARCHED_UNRESOLVED",
        "source_game_id": "utsa-1986-87-025"
      },
      {
        "game_date": "1989-12-12",
        "normalized_opponent_key": "st-mary-s-texas",
        "site_research_basis": "St. Mary’s official archive holdings identified in parent but no accessible game-level schedule; targeted exact-score/date newspaper discovery yielded no decisive historical source. Original exact source schedule and series evidence preserved in contradiction ledger.",
        "site_research_status": "RESEARCHED_UNRESOLVED",
        "source_game_id": "utsa-1989-90-007"
      },
      {
        "game_date": "1991-12-07",
        "normalized_opponent_key": "st-mary-s-texas",
        "site_research_basis": "Same St. Mary’s institutional/archive evidence class; no decisive exact-game source found. Original exact source schedule and series evidence preserved in contradiction ledger.",
        "site_research_status": "RESEARCHED_UNRESOLVED",
        "source_game_id": "utsa-1991-92-005"
      },
      {
        "game_date": "2002-01-03",
        "normalized_opponent_key": "se-louisiana",
        "site_research_basis": "Southeastern institutional covering schedule not located; Sports Reference discovery suggests UTSA HOME, but is not decisive under controlling source hierarchy. Preserve conflicting AWAY/HOME literals. Original exact source schedule and series evidence preserved in contradiction ledger.",
        "site_research_status": "RESEARCHED_UNRESOLVED",
        "source_game_id": "utsa-2001-02-011"
      },
      {
        "game_date": "2002-12-04",
        "normalized_opponent_key": "st-mary-s-texas",
        "site_research_basis": "Same St. Mary’s institutional/archive evidence class; exact-score/date newspaper discovery yielded no decisive historical source. Original exact source schedule and series evidence preserved in contradiction ledger. | UTSA 2023-24 media guide PDF p. 69 Milestone Games: 600th game vs St. Mary’s, 81-67, 12/4/02, Convocation Center. Explicit physical building does not adjudicate conflicting H/A/N.",
        "site_research_status": "RESEARCHED_UNRESOLVED",
        "source_game_id": "utsa-2002-03-005"
      }
    ],
    "stage6_recoveries": 0
  },
  "venues": {
    "ambiguous_local_identities": 0,
    "authoring_rows": 89,
    "current_main_alias_issue": "ULM officially renamed Fant-Ewing Coliseum b1Bank Fant Coliseum; both registry IDs exist. UTSA package uses one physical key only; existing global alias/rebase obligation, no shared mutation. https://ulmwarhawks.com/story.aspx?file_date=8%2F4%2F2026&filename=general-ulm-athletics-and-b1bank-announce-partnership-focused-on-athletics-education-and-community-investment",
    "current_main_reuses": 79,
    "distinct_physical_keys": 81,
    "new_candidates": [
      "provisional-trojan-arena-troy",
      "provisional-silver-spurs-arena-kissimmee"
    ],
    "stage6_venue_recovery": [
      "utsa-2025-26-006",
      "utsa-2025-26-007"
    ]
  }
}
```
