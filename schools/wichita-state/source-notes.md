# wichita-state source notes

Generated mechanically from durable Research checkpoint evidence. Literal row-level evidence remains preserved in source-games.csv.

## Research coverage declaration

- Primary-source historical results cutoff: 2025-2026
- Required completed-season cutoff: 2025-2026
- These cutoffs come from explicit Research source inventory and target coverage. A media-guide title or filename never establishes the results cutoff.

## Complete institutional Research scope

The following structured scope authority was carried from the Research checkpoint.

```json
{
  "kind": "COMPLETE_INSTITUTIONAL_RESEARCH_SCOPE_V1",
  "preservation_rule": "PRESERVE_ACCEPTED_PARENT_WORK_EXCEPT_GENUINE_CONTRADICTION",
  "program_inception_season": "1905-06",
  "publication_universe": "INCEPTION_THROUGH_PRESENT",
  "research_base_sha": "a2949c1b258b3a3fb3f59809c926265a90f90c30",
  "schema_version": 1,
  "school_key": "wichita-state",
  "top_level_scope": "1945-46+",
  "transition_mode": "NEW_LANE"
}
```

## Research-exhausted institutional aggregate coverage gap

This is season-level historical accounting, not one or more game records.
The official season record and separately identified games are not interchangeable. Do not allocate unidentified games to invented dates, opponents, or scores. Any accounting_contradictions entries are diagnostic source conflicts only; their deltas must never be treated as missing-game counts, overlap identities, or result allocations.
Any terminal_source_accounting_uncertainties entries preserve possible source-accounting error and an additional unidentified loss as uncertainty, not an established game count.

```json
{
  "accounting_contradictions": [
    {
      "accounting_schema": "COMPOSED_ACCOUNTING_V1",
      "audit_sha256": "3cd38547e798913638b78c0b2ea84a2d1d17352b13815bd9b7ddee180b9b223b",
      "blocker_ids": [
        "WICH-0007-B01"
      ],
      "competing_assertions": [
        {
          "authority": "target institutional chronological results",
          "literal_excerpt": "/// 1906-07\nFinal Record: 3-6",
          "member_sha256": "368c5b483122c4d736d9f793b39c64502e70d8431976bd7d2861a6c4546bba44",
          "record": {
            "games": 9,
            "losses": 6,
            "wins": 3
          },
          "source_citation": "2026-27 Wichita State MBB Fact Book, p.181",
          "source_member": "evidence/factbook-page-181.txt"
        },
        {
          "authority": "target institutional annual results",
          "literal_excerpt": "1906-07\nWillis Bates\n3-6",
          "member_sha256": "38c04651a02a83f4898a4656fd2a00acb993906a2b9ee8c41e256abca978a85f",
          "record": {
            "games": 9,
            "losses": 6,
            "wins": 3
          },
          "source_citation": "2026-27 Wichita State MBB Fact Book, p.81",
          "source_member": "evidence/factbook-page-081.txt"
        },
        {
          "accounting_conflict": "Administrative W forfeit counts in institutional 3-6; participation not established, owner-approved competitive nonadmission. Identified record 2-6; difference is not a missing game.",
          "asserted_result": "W",
          "assertion_id": "WICH-1906-07-FORFEIT",
          "assertion_kind": "INDIVIDUAL_GAME",
          "authority": "target institutional individual administrative-result assertion",
          "blocker_id": "WICH-0007-B01",
          "literal_excerpt": "Feb 05 - - Lewis Academy Wichita W forfeit",
          "member_sha256": "1ff4b8419905f5a3e145d1646be50c8f7eb548ca1fea9f7132105486fb156fbf",
          "opponent_literal": "Lewis Academy",
          "reconciliation_status": "UNRESOLVED_COMPETING_ASSERTION",
          "season": "1906-07",
          "source_citation": "2026-27 Wichita State MBB Fact Book, p.181",
          "source_member": "candidate-source-rows.csv"
        }
      ],
      "evidence_members": [
        "evidence/factbook-page-181.txt",
        "evidence/factbook-page-081.txt",
        "candidate-source-rows.csv",
        "evidence/remaining-initial-residuals.json",
        "owner-eligibility-approval.json"
      ],
      "identified_record": {
        "games": 8,
        "losses": 6,
        "wins": 2
      },
      "inferred_game_rows_or_result_allocations": false,
      "institutional_record": {
        "games": 9,
        "losses": 6,
        "wins": 3
      },
      "limits": "Current institutional results and yearly table, 1983-84 guide preserved transcription; participation not established. Owner accepted nonadmission; no further broad research authorized.",
      "mechanical_delta": {
        "games": 1,
        "losses": 0,
        "wins": 1
      },
      "owner_disposition": "https://github.com/pollackelliott/college-basketball-history/blob/f2639b0d0186f6a986f68a68364f0750c9b0e98a/research/wichita-state/stage1-working-checkpoint-0004.json",
      "parent_checkpoint_sha256": "484bfe8f38aba97814a49d41432406885a57a9bb319d55f5224d755ac1ba32b0",
      "remaining_actionable_leads": [],
      "research_base_sha": "a2949c1b258b3a3fb3f59809c926265a90f90c30",
      "research_disposition": "BOUNDED_SYSTEMATIC_RESEARCH_EXHAUSTED",
      "school_key": "wichita-state",
      "season": "1906-07",
      "source_description": "Institutional 3-6 includes administrative forfeit; competitive ledger 2-6. No new game or outcome allocation.",
      "source_note": "Institutional 3-6 includes administrative forfeit; competitive ledger 2-6. No new game or outcome allocation.",
      "terminal_classification": "EARLY_HISTORY_SOURCE_ACCOUNTING_CONTRADICTION",
      "warning": "Competing historical accounting assertions preserved. Diagnostic difference only; not an unidentified-game count or result allocation."
    }
  ],
  "composed_component_audit_sha256": "92b082028daebe9cd1bc800778f75b7d795b47da4bb77c8a19241b2a7c384eb5",
  "coverage": [],
  "eligibility_exclusions": [
    {
      "authority": "target institutional chronological results",
      "blocker_id": "WICH-0007-B02",
      "candidate_id": "WICH-1906-07-005",
      "claims_game_never_played": false,
      "competitive_eligibility_established": false,
      "disposition": "OWNER_APPROVED_NONADMISSION_UNRESOLVED_VARSITY_ELIGIBILITY",
      "historical_basis": "Administrative forfeit preserved, participation unestablished; owner explicitly approved nonadmission.",
      "literal_excerpt": "Feb 05 - - Lewis Academy Wichita W forfeit",
      "member_sha256": "1ff4b8419905f5a3e145d1646be50c8f7eb548ca1fea9f7132105486fb156fbf",
      "remaining_actionable_leads": [],
      "season": "1906-07",
      "source_citation": "2026-27 Wichita State MBB Fact Book, p.181",
      "source_member": "candidate-source-rows.csv"
    }
  ],
  "schema_version": 1,
  "season_population_nonadmissions": [
    {
      "blocker_id": "WICH-0007-B03",
      "claims_no_basketball_played": false,
      "claims_zero_varsity_activity": false,
      "competitive_game_count_established": false,
      "historical_basis": "Owner-approved nonadmission of separate AAU/industrial suspension population; preserve all competing assertions and older inclusion; no fabricated individual candidate or varsity total.",
      "identified_competitive_rows": 0,
      "original_candidate_game_ids": [],
      "original_candidates_sha256": "1ff4b8419905f5a3e145d1646be50c8f7eb548ca1fea9f7132105486fb156fbf",
      "owner_approval_member": "owner-eligibility-approval.json",
      "owner_approval_sha256": "77c28c1f653fe8647f5ed7dde8e6ea60bba989f63f659b1f880d6238970dca41",
      "owner_disposition": "https://github.com/pollackelliott/college-basketball-history/blob/f2639b0d0186f6a986f68a68364f0750c9b0e98a/research/wichita-state/stage1-working-checkpoint-0004.json",
      "recognized_varsity_eligibility_established": false,
      "remaining_actionable_leads": [],
      "season": "1933-34",
      "source_assertions": [
        {
          "authority": "target institutional results",
          "literal_excerpt": "NCA Suspension; 20-13 record vs. AAU & industrial league teams",
          "member_sha256": "4e6bf16c63600b03194820f43908ccce4d3928dd679843f652eb9775ee565362",
          "source_citation": "2026-27 Wichita State MBB Fact Book, p.183",
          "source_member": "evidence/factbook-page-183.txt"
        },
        {
          "authority": "target institutional annual record",
          "literal_excerpt": "Team suspended by North Central Association; 20-13 vs. AAU/Industrial Teams",
          "member_sha256": "38c04651a02a83f4898a4656fd2a00acb993906a2b9ee8c41e256abca978a85f",
          "source_citation": "2026-27 Wichita State MBB Fact Book, p.81",
          "source_member": "evidence/factbook-page-081.txt"
        },
        {
          "authority": "target institutional history narrative",
          "literal_excerpt": "in 1934, Shocker basketball still compiled a 14-10 record.",
          "member_sha256": "c075762a73c44856c5ba0584555f71492471e0b61d20dea31c7523d0b9c71fb4",
          "source_citation": "2026-27 Wichita State MBB Fact Book, p.68",
          "source_member": "evidence/factbook-page-068.txt"
        },
        {
          "authority": "target institutional history narrative",
          "literal_excerpt": "by the student body, and the Shockers compiled a 5-3 record.",
          "member_sha256": "c075762a73c44856c5ba0584555f71492471e0b61d20dea31c7523d0b9c71fb4",
          "source_citation": "2026-27 Wichita State MBB Fact Book, p.68",
          "source_member": "evidence/factbook-page-068.txt"
        },
        {
          "authority": "preserved research evidence",
          "literal_excerpt": "1981\u201382 guide p.49 includes 20\u201313 in year-by-year totals",
          "member_sha256": "8591c79337d57690e529159a6878e3d181df08a82061cf2bbfd9c5be1b9c7f53",
          "source_citation": "1981\u201382 and 1985\u201386 Wichita State media guides; preserved residual",
          "source_member": "evidence/remaining-initial-residuals.json"
        }
      ]
    }
  ]
}
```

## Durable row-level source families


## Principal home-facility chronology accounting

```json
{
  "kind": "PRINCIPAL_HOME_CHRONOLOGY_ACCOUNTING_V1",
  "principal_relationships": [
    {
      "evidence_basis": "Wichita State checkpoint 0052 (66d0d6670decebbfe4ac6272dfdcade12ae82ef2): https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/wichita.sidearmsports.com/documents/2017/10/19/2017_18_MBB_FACT_BOOK.pdf#page=90; https://specialcollections.wichita.edu/collections/local_history/tihen/pdf/People%26Places/Gymnasium_Fairmount_College.PDF; https://the-shocker.wichita.edu/story.php?eid=26&id=813 | 1908 opening/construction and 1909 dedication distinction; overlapping Forum use; proposed documented home, not exclusive tenancy.",
      "identity": [
        "wichita-state",
        "fairmount-gymnasium",
        "DOCUMENTED_HOME",
        "1909",
        "1920",
        "YEAR"
      ]
    },
    {
      "evidence_basis": "Wichita State checkpoint 0052 (66d0d6670decebbfe4ac6272dfdcade12ae82ef2): https://the-shocker.wichita.edu/story.php?eid=60&id=1630; https://goshockers.com/news/2023/1/12/mens-basketball-mbb-preview-tulsa-jan-14.aspx; https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/wichita.sidearmsports.com/documents/2023/11/1/2023-24_MBB_FactBook.pdf#page=64 | 35-season basketball hub with documented 1955 final game; Forum overlap; no claim of exclusive principal use.",
      "identity": [
        "wichita-state",
        "henrion-gymnasium",
        "DOCUMENTED_HOME",
        "1921",
        "1955",
        "YEAR"
      ]
    },
    {
      "evidence_basis": "Wichita State checkpoint 0052 (66d0d6670decebbfe4ac6272dfdcade12ae82ef2): https://www.kansas.com/sports/college/wichita-state/article315968241.html; https://goshockers.com/news/2021/2/24/rh-athletics-played-role-in-universitys-mission-on-race.aspx?path=athletics; https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/wichita.sidearmsports.com/documents/2018/4/10/MBB_Guide_1979_80.pdf#page=7 | Supported late normal home; earlier game appearances and larger-game use preserved, earlier continuous tenure start not established.",
      "identity": [
        "wichita-state",
        "wichita-forum",
        "PRIMARY_HOME",
        "1951-1952",
        "1954-1955",
        "SEASON"
      ]
    },
    {
      "evidence_basis": "Wichita State checkpoint 0052 (66d0d6670decebbfe4ac6272dfdcade12ae82ef2): https://goshockers.com/sports/2015/4/29/Charles_Koch_Arena_Facility; https://goshockers.com/news/2026/2/10/mens-basketball-rh-wsu-climbs-into-american-conference-race-with-hot-streak | Naming sequence from working chronology; validate exact model and rendering before final card approval.",
      "identity": [
        "wichita-state",
        "charles-koch-arena",
        "PRIMARY_HOME",
        "1955-1956",
        "2001-2002",
        "SEASON"
      ]
    },
    {
      "evidence_basis": "Wichita State checkpoint 0052 (66d0d6670decebbfe4ac6272dfdcade12ae82ef2): https://www.sedgwickcounty.org/media/24308/reg07-16.pdf#page=24; https://www.wichita.edu/industry_and_defense/NIAR/Laboratories/astec/index.php; https://goshockers.com/news/2026/2/10/mens-basketball-rh-wsu-climbs-into-american-conference-race-with-hot-streak | Park City locality supported by university facility account; registry Wichita differs; exact municipal boundary not adjudicated.",
      "identity": [
        "wichita-state",
        "britt-brown-arena",
        "TEMPORARY_PRIMARY_HOME",
        "2002-2003",
        "2002-2003",
        "SEASON"
      ]
    },
    {
      "evidence_basis": "Wichita State checkpoint 0052 (66d0d6670decebbfe4ac6272dfdcade12ae82ef2): https://goshockers.com/sports/2015/4/29/Charles_Koch_Arena_Facility; https://goshockers.com/news/2026/2/10/mens-basketball-rh-wsu-climbs-into-american-conference-race-with-hot-streak | Naming sequence from working chronology; validate exact model and rendering before final card approval.",
      "identity": [
        "wichita-state",
        "charles-koch-arena",
        "PRIMARY_HOME",
        "2003-2004",
        "present",
        "SEASON"
      ]
    }
  ],
  "research_base_sha": "a2949c1b258b3a3fb3f59809c926265a90f90c30",
  "residuals": [
    {
      "disposition": "NONBLOCKING_RESEARCHED",
      "evidence_basis": "0051 owner-approved exclusion; 0055 exact assignment and source-register institutional_history.",
      "issue": "Fairmount Hall basement exact first game; no established principal tenure before approved Barn range.",
      "period": "1906–1909"
    },
    {
      "disposition": "NONBLOCKING_RESEARCHED",
      "evidence_basis": "0051 owner-approved documented-home/Forum chronology; 0055 inventory retains exact earlier games; no exclusive claim.",
      "issue": "Earlier Forum games and overlapping Henrion/Barn use; continuous principal Forum start before 1951 unestablished.",
      "period": "1915–1951"
    },
    {
      "disposition": "NONBLOCKING_RESEARCHED",
      "evidence_basis": "0055 source register county, niar_coliseum, registry; accepted physical identity, no shared-reference change.",
      "issue": "Britt Brown Arena accepted Park City locality, immutable-base registry Wichita; precise municipal boundary unadjudicated.",
      "period": "2002–2003"
    }
  ],
  "school_key": "wichita-state",
  "scope_basis": "1905–06 inception through 2025–26 completed season; accepted historical chronology and owner approval 0052; exact 0055 historical accounting, not a claim of exclusive tenancy or archive exhaustion.",
  "source_classes_examined": [
    "Institutional media guides and facility histories, named building and schedule evidence",
    "Institutional reciprocal opponent series and accepted project exact-game evidence",
    "University archives, contemporary newspapers/yearbooks, facility and county sources; uninspected holdings and service limitations retained in 0055"
  ]
}
```


## Stage 5 owner NON_D1 sanity scan

Owner approved the complete 96-identity, 769-game scan (checkpoint 0077, commit ca09ce2ada41fe51d29db51bd2cee5a1ef322742). Exact scan SHA-256: 850faa382e0dc73b013ea43582a52a617d1890350dfe34b739a4cf14cc8cdfb2. No opponent rows changed.

## Accepted top-level scope supersession

The owner-authorized 1945-46+ top-level expression supersedes the reusable reference's INCEPTION+ (Stage 1 checkpoint 0001; owner authorization 2026-12-14). Institutional publication remains all 3,005 identified competitive games from 1905-06 through 2025-26. Preserve the accepted 1944-45 and 1945-46 NAIB transitional game dispositions, as well as the separately accounted early-history source uncertainty.

## Stage 6 pre-Freeze self-challenge

PRE-FREEZE SELF-CHALLENGE: PASS

- HOME: 281 terminal historical unresolved buildings (1900s 17; 1910s 29; 1920s 76; 1930s 75; 1940s 70; 1950s 14). All retain Wichita, KS. Institutional facility/reciprocal/archival evidence and overlapping facility allocation basis retained. Exact current-main project match pass: 16, zero building recoveries. No claim of exhaustive physical archive access.
- UNKNOWN H/A/N: 9 terminal historical rows (1914-15 through 1951-52), all prior institutional/reciprocal conflicts accounted. Current-main exact-game matches: zero. No inferred H/A/N.
- Exact date blanks: zero.
- NEUTRAL: zero modern missing buildings; 78 historical building-only gaps and one historical locality gap (Cathedral (Okla) H.S.). Current-main exact-game matches 32, zero buildings recovered. 1978 San Jose State reciprocal HOME conflicts with accepted explicit target neutral notation in Tempe; retain target and preserve conflict. No building-only second research cycle.
- Postseason: 166/166 exact sites, including 35 NCAA. Earlier-round archival limitations of 13 owner-approved AAU assignments remain recorded.
- NCAA rounds: all 35 blanks reviewed; 33 standardized labels recovered; 1965 Princeton third-place and 1981 Southern Round of 48 preserve literal labels with controlled field blank (no matching allowed label). Source: https://storage.googleapis.com/ukathletics-com/2017/03/62043e8c-wsu_notes_031917.pdf#page=49 ; https://goshockers.com/news/2018/3/13/mens-basketball-no-4-shockers-open-with-no-13-marshall.aspx ; https://goshockers.com/news/2021/3/18/mens-basketball-shockers-end-season-in-first-four-of-ncaa-tournament.aspx.
- Venue identity: 89 local authoring relationship rows; 82 physical identities (75 research-base global reuses, 7 provisional local candidates); zero ambiguous local matches. Both 2019 Cancun Challenge games use one convention-center ballroom; local VEN-000352 proposal retained, competing VEN-000659 global representation retained as evidence. Prior West Virginia game source representation Hard Rock Hotel Riviera Maya, Riviera Maya/MX retained in Stage 6 audit. Global consolidation deferred to serialized Implementation. Edition sources: https://wvusports.com/news/2019/2/27/mens-basketball-matchups-dates-announced-for-2019-mens-cancun-challenge ; https://goshockers.com/sports/mens-basketball/schedule/2019-20?grid=true ; https://goshockers.com/news/2019/11/27/mens-basketball-shockers-mountaineers-meet-wednesday-in-cancun-final.aspx ; https://www.cancunchallenge.net/about-us ; https://www.cancunchallenge.net/faq.
- Opponents: 252 current-D1 and 96 NON_D1 distinct identities, checked against all 365 current-D1 registry keys; 160 NON_D1 literal/name strings and published alias evidence reviewed. No current-program splits/ambiguities. 11 modern NON_D1 identities specifically reviewed; Washington (Mo.) is Washington University in St. Louis, not University of Washington.
- No shared-reference or canonical mutation. Home Arena History model and owner approval unchanged. Early conference identities, venue registry geography/alias differences, Timmons Arena provisional identity, and exact Cancun duplicate finding are carried to guarded Implementation.

Stage 6 audit only; final immutable Research Freeze requires separate Stage 7 authorization.
