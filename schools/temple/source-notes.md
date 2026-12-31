# temple source notes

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
  "program_inception_season": "1894-95",
  "publication_universe": "INCEPTION_THROUGH_PRESENT",
  "research_base_sha": "5f3d4d67422c2f37112a9a857e2ab0218b31f444",
  "schema_version": 1,
  "school_key": "temple",
  "top_level_scope": "INCEPTION+",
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
      "audit_sha256": "32ff28fa922234a729e47cf15b22bc6fe9e9c800d517e9c43a8df5e5313d5a87",
      "blocker_ids": [
        "TEMPLE-ACCOUNTING-1894-95"
      ],
      "competing_assertions": [
        {
          "authority": "target institutional",
          "literal_excerpt": "1894-95\t\n8\t\n3\t",
          "member_sha256": "272f6f4f0aa2a0223ca80d5b3128ca465e74328cf457bd8e4c5c9f8748c44005",
          "record": {
            "games": 11,
            "losses": 3,
            "wins": 8
          },
          "source_citation": "Temple 2026-27 record book p.3",
          "source_member": "source-extracts/page-03.txt"
        },
        {
          "accounting_conflict": "Drexel corroborates admitted L1\u201326, contrary to Temple annual loss total. Game inclusion settled; source accounting remains unresolved.",
          "asserted_result": "L",
          "assertion_id": "TEMPLE-CLAIM-1894-DREXEL-01",
          "assertion_kind": "INDIVIDUAL_GAME",
          "authority": "reciprocal institutional result (preserved evidence summary, not verbatim)",
          "blocker_id": "TEMPLE-ACCOUNTING-1894-95",
          "literal_excerpt": "Newly found omitted 1894\u201395 Drexel 1\u201326",
          "member_sha256": "73e395d187d012e776197ebf989309f30a03fb084c98d5022a341226dd719b74",
          "opponent_literal": "Drexel",
          "reconciliation_status": "UNRESOLVED_COMPETING_ASSERTION",
          "season": "1894-95",
          "source_citation": "https://drexeldragons.com/documents/download/2022/11/26/at_temple_notes.pdf#page=4",
          "source_member": "checkpoint-0004-evidence.md"
        }
      ],
      "evidence_members": [
        "source-extracts/page-03.txt",
        "checkpoint-0004-evidence.md",
        "owner-approval-0005.json",
        "stage1-residuals.csv"
      ],
      "identified_record": {
        "games": 12,
        "losses": 4,
        "wins": 8
      },
      "inferred_game_rows_or_result_allocations": false,
      "institutional_record": {
        "games": 11,
        "losses": 3,
        "wins": 8
      },
      "limits": "Bounded accessible institutional, reciprocal, indexed archival searches in checkpoints 0003\u20130004; original newspaper images inaccessible. Owner accepts accounting contradiction, not a finding of completeness or an inferred missing-game count. Reopen only on materially new evidence.",
      "mechanical_delta": {
        "games": -1,
        "losses": -1,
        "wins": 0
      },
      "owner_disposition": "https://github.com/pollackelliott/college-basketball-history/commit/81659306ef620a644ce4060fa47c2f54fc684c38",
      "parent_checkpoint_sha256": "d64c2d02d7ab36aaa4bd3c8b70bad3affb531e01a7e64bec29f0836b7c742c31",
      "remaining_actionable_leads": [],
      "research_base_sha": "5f3d4d67422c2f37112a9a857e2ab0218b31f444",
      "research_disposition": "BOUNDED_SYSTEMATIC_RESEARCH_EXHAUSTED",
      "school_key": "temple",
      "season": "1894-95",
      "source_description": "Official 8\u20133 versus documented 8\u20134; separate second Drexel claim not admitted.",
      "source_note": "Official 8\u20133 versus documented 8\u20134; separate second Drexel claim not admitted.",
      "terminal_classification": "EARLY_HISTORY_SOURCE_ACCOUNTING_CONTRADICTION",
      "warning": "Competing historical accounting assertions preserved. Diagnostic difference only; not an unidentified-game count or result allocation."
    },
    {
      "accounting_schema": "COMPOSED_ACCOUNTING_V1",
      "audit_sha256": "32ff28fa922234a729e47cf15b22bc6fe9e9c800d517e9c43a8df5e5313d5a87",
      "blocker_ids": [
        "TEMPLE-ACCOUNTING-1897-98"
      ],
      "competing_assertions": [
        {
          "authority": "target institutional",
          "literal_excerpt": "1897-98\t\n22\t\n5\t",
          "member_sha256": "272f6f4f0aa2a0223ca80d5b3128ca465e74328cf457bd8e4c5c9f8748c44005",
          "record": {
            "games": 27,
            "losses": 5,
            "wins": 22
          },
          "source_citation": "Temple 2026-27 record book p.3",
          "source_member": "source-extracts/page-03.txt"
        },
        {
          "authority": "derivative published results compilation; not independent",
          "literal_excerpt": "OVERALL RECORD:  20 -   5",
          "member_sha256": "751c5e781fd52f3f8df96e9b49f118da6c3a8107e522e0a3444c58190c81d0f7",
          "record": {
            "games": 25,
            "losses": 5,
            "wins": 20
          },
          "source_citation": "https://mcubed.net/ncaab/yearly/temple/1898.shtml",
          "source_member": "evidence/1897-98-competing-record.txt"
        }
      ],
      "evidence_members": [
        "source-extracts/page-03.txt",
        "evidence/1897-98-competing-record.txt",
        "checkpoint-0004-evidence.md",
        "owner-approval-0005.json",
        "stage1-residuals.csv"
      ],
      "identified_record": {
        "games": 25,
        "losses": 5,
        "wins": 20
      },
      "inferred_game_rows_or_result_allocations": false,
      "institutional_record": {
        "games": 27,
        "losses": 5,
        "wins": 22
      },
      "limits": "Bounded accessible institutional, reciprocal, indexed archival searches in checkpoints 0003\u20130004; original newspaper images inaccessible. Owner accepts accounting contradiction, not a finding of completeness or an inferred missing-game count. Reopen only on materially new evidence.",
      "mechanical_delta": {
        "games": 2,
        "losses": 0,
        "wins": 2
      },
      "owner_disposition": "https://github.com/pollackelliott/college-basketball-history/commit/81659306ef620a644ce4060fa47c2f54fc684c38",
      "parent_checkpoint_sha256": "d64c2d02d7ab36aaa4bd3c8b70bad3affb531e01a7e64bec29f0836b7c742c31",
      "remaining_actionable_leads": [],
      "research_base_sha": "5f3d4d67422c2f37112a9a857e2ab0218b31f444",
      "research_disposition": "BOUNDED_SYSTEMATIC_RESEARCH_EXHAUSTED",
      "school_key": "temple",
      "season": "1897-98",
      "source_description": "Official 22\u20135 versus 20\u20135 documented and competing derivative record; earlier official 401\u2013167 point totals match listed games.",
      "source_note": "Official 22\u20135 versus 20\u20135 documented and competing derivative record; earlier official 401\u2013167 point totals match listed games.",
      "terminal_classification": "EARLY_HISTORY_SOURCE_ACCOUNTING_CONTRADICTION",
      "warning": "Competing historical accounting assertions preserved. Diagnostic difference only; not an unidentified-game count or result allocation."
    }
  ],
  "composed_component_audit_sha256": "d425ee5fea7743262d09143705871b48d814c114a46bf37c4c7060a5ce45e1e6",
  "coverage": [],
  "eligibility_exclusions": [
    {
      "authority": "derivative candidate assertion, original inaccessible",
      "blocker_id": "TEMPLE-NONADMISSION-1894-95-DREXEL",
      "candidate_id": "TEMPLE-CLAIM-1894-DREXEL-02",
      "claims_game_never_played": false,
      "competitive_eligibility_established": false,
      "disposition": "OWNER_APPROVED_NONADMISSION_UNRESOLVED_VARSITY_ELIGIBILITY",
      "historical_basis": "No independent corroboration of second claimed game or varsity eligibility. Exact owner approval recorded in owner-approval-0005.json and GitHub checkpoint 0005.",
      "literal_excerpt": "Second possible 1894\u201395 Drexel 0\u201313 Dec 1",
      "member_sha256": "73e395d187d012e776197ebf989309f30a03fb084c98d5022a341226dd719b74",
      "remaining_actionable_leads": [],
      "season": "1894-95",
      "source_citation": "https://en.wikipedia.org/wiki/1894%E2%80%9395_Drexel_Blue_and_Gold_men%27s_basketball_team; cited original https://www.newspapers.com/newspage/168054404/ inaccessible",
      "source_member": "checkpoint-0004-evidence.md"
    }
  ],
  "schema_version": 1
}
```

## Durable row-level source families


## Principal home-facility chronology accounting

```json
{
  "kind": "PRINCIPAL_HOME_CHRONOLOGY_ACCOUNTING_V1",
  "principal_relationships": [
    {
      "evidence_basis": "Institutional 2016–17 guide printed p52 identifies founding home court in basement; inception 1894. https://owlsports.com/documents/download/2016/10/28/6_History2.pdf#page=2 ; exact end unestablished; local provisional physical key, no row assignment.",
      "identity": [
        "temple",
        "college-hall-temple-philadelphia-pa",
        "PRIMARY_HOME",
        "1894",
        "unknown",
        "YEAR"
      ]
    },
    {
      "evidence_basis": "0032 supported 1926–27 to Dec 1930 normal-home era, 0035 Georgetown challenge; accepted 55 HOME games; endpoint displayed through transition season 1930–31. Prior 1925–26 lead not used. Dedicated 1924 per https://temple-news.com/buildings-show-universitys-early-history/ ; pre-1926 varsity use unestablished.",
      "identity": [
        "temple",
        "conwell-hall-philadelphia-pa",
        "PRIMARY_HOME",
        "1926",
        "1931",
        "YEAR"
      ]
    },
    {
      "evidence_basis": "Official Temple and facility history: opened Dec 9 1997 as Apollo of Temple; ongoing men’s home. https://owlsports.com/news/2016/10/27/mens-basketball-temple-celebrates-20th-anniversary-season-at-the-liacouras-center ; https://www.liacourascenter.com/arena-info/history ; 391 accepted HOME games.",
      "identity": [
        "temple",
        "liacouras-center",
        "PRIMARY_HOME",
        "1997",
        "present",
        "YEAR"
      ]
    },
    {
      "evidence_basis": "0030 institutional 2009 game notes p4 describe primary tenure 1969–70 through 1996–97; accepted 198 HOME games including 2009 occasional return. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/owlsports.com/documents/2009/12/30/game_notes_niu_123009.pdf#page=4 ; 1955–84 Palestra evidence preserved; no exclusive claim.",
      "identity": [
        "temple",
        "mcgonigle-hall",
        "PRIMARY_HOME",
        "1969",
        "1997",
        "YEAR"
      ]
    },
    {
      "evidence_basis": "Opening game Jan 1931 accepted 0029, 0032 normal-home defaults, 0033 yearbook mixed 1934–35 evidence; repeated regular varsity use through 1937–38; 85 HOME games overall. Proposed principal/mixed tenure through transition into Convention Hall era; 1938–43 isolated exceptions stay in ledger, not added principal years. Campus general basketball use through 1951 does not establish varsity tenure. https://temple-news.com/the-glory-days-of-mitten-hall/",
      "identity": [
        "temple",
        "mitten-hall-philadelphia-pa",
        "PRIMARY_HOME",
        "1931",
        "1938",
        "YEAR"
      ]
    },
    {
      "evidence_basis": "Primary 1955–1984 explicitly documented by https://www.inquirer.com/college-sports/temple/palestra-anniversary-home-court-owls-john-chaney-20261211.html ; accepted 208 HOME games including later occasional returns. Overlap with South Hall/McGonigle retained.",
      "identity": [
        "temple",
        "palestra",
        "PRIMARY_HOME",
        "1955",
        "1984",
        "YEAR"
      ]
    },
    {
      "evidence_basis": "Official 2016–17 guide printed p98 expressly establishes 1938–39 through 1954–55 normal home unless noted; earlier exact games 1933–34/1934–35/1937–38 and 1979–80 remain game-level exceptions, not assumed principal tenure. https://owlsports.com/documents/download/2016/10/28/6_History2.pdf#page=48",
      "identity": [
        "temple",
        "philadelphia-convention-hall",
        "PRIMARY_HOME",
        "1938",
        "1955",
        "YEAR"
      ]
    }
  ],
  "research_base_sha": "5f3d4d67422c2f37112a9a857e2ab0218b31f444",
  "residuals": [
    {
      "disposition": "NONBLOCKING_RESEARCHED",
      "evidence_basis": "Institutional 2016–17 guide printed p52 identifies founding home court in basement; inception 1894. https://owlsports.com/documents/download/2016/10/28/6_History2.pdf#page=2 ; exact end unestablished; local provisional physical key, no row assignment.; 0027, 0041.",
      "issue": "College Hall end and intervening principal tenure not established; Carnell Hall varsity use attested without adequate dates/role.",
      "period": "1894–1926"
    },
    {
      "disposition": "NONBLOCKING_RESEARCHED",
      "evidence_basis": "Primary 1955–1984 explicitly documented by https://www.inquirer.com/college-sports/temple/palestra-anniversary-home-court-owls-john-chaney-20261211.html ; accepted 208 HOME games including later occasional returns. Overlap with South Hall/McGonigle retained.; 0030 institutional 2009 game notes p4 describe primary tenure 1969–70 through 1996–97; accepted 198 HOME games including 2009 occasional return. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/owlsports.com/documents/2009/12/30/game_notes_niu_123009.pdf#page=4 ; 1955–84 Palestra evidence preserved; no exclusive claim.; exact owner-approved model 0041/0042.",
      "issue": "Approved independently supported Palestra and McGonigle Hall tenures overlap during 1969–1984; preserve both literal bounds.",
      "period": "1955–1997"
    }
  ],
  "school_key": "temple",
  "scope_basis": "Accepted institutional inception through 2025-26, exact owner-approved model 0041/0042 and row-level Stage 3A/3B evidence; do not infer tenures from game rows.",
  "source_classes_examined": [
    "Temple historical media guides and campus facility histories, checkpoints 0019–0041",
    "Contemporary institutional yearbooks and newspaper evidence, checkpoints 0025–0040",
    "Owner exact card approval 0042 and isolated postseason assignments 0059/0060"
  ]
}
```

## Approved Home Arena History presentation

```json
{
  "approval_json": "{\n  \"owner_card_approval\": {\n    \"approved\": true,\n    \"approved_checkpoint\": \"0041\",\n    \"approved_checkpoint_sha256\": \"55eeb3b4b7c576de63aa9b0e253d105cc91b41dcdc9c3b5afb30c8f34a9ccd85\",\n    \"approved_registration_commit\": \"b61012db88ceb765f928a4400a73da89b35ad327\",\n    \"approved_scope\": \"Exact nine-row card including both concurrent-home display entries; authorize Stage 3A-3.\",\n    \"exact_text\": \"Approved. Proceed\",\n    \"model_sha256\": \"5200d24fd261b940e05606a710beedbd6c3bce5a267c870190af50d97fd65e6a\",\n    \"preview_sha256\": \"25ad67abb9b8dff8d721386d98e4b42790af96409c331ac1cb5ffef32ab06248\",\n    \"school_key\": \"temple\"\n  }\n}\n",
  "approval_sha256": "6c6c071bb1abb2e3f6f0930319ba788f95c076b6cf3b6e3f86f8618aad28e952",
  "approved_model_sha256": "5200d24fd261b940e05606a710beedbd6c3bce5a267c870190af50d97fd65e6a",
  "kind": "APPROVED_HOME_ARENA_PRESENTATION_V1",
  "model_json": "{\n  \"note\": \"\",\n  \"rows\": [\n    {\n      \"alternate_names\": [],\n      \"current\": false,\n      \"former_names\": [],\n      \"name\": \"College Hall\",\n      \"role\": \"primary\",\n      \"start_year\": 1894,\n      \"venue_id\": \"college-hall-temple-philadelphia-pa\",\n      \"years\": \"1894–Unknown\"\n    },\n    {\n      \"alternate_names\": [],\n      \"current\": false,\n      \"former_names\": [],\n      \"name\": \"Conwell Hall\",\n      \"role\": \"primary\",\n      \"start_year\": 1926,\n      \"venue_id\": \"conwell-hall-philadelphia-pa\",\n      \"years\": \"1926–1931\"\n    },\n    {\n      \"alternate_names\": [],\n      \"current\": false,\n      \"former_names\": [],\n      \"name\": \"Mitten Hall\",\n      \"role\": \"primary\",\n      \"start_year\": 1931,\n      \"venue_id\": \"mitten-hall-philadelphia-pa\",\n      \"years\": \"1931–1938\"\n    },\n    {\n      \"alternate_names\": [],\n      \"current\": false,\n      \"former_names\": [],\n      \"name\": \"Philadelphia Arena\",\n      \"role\": \"concurrent\",\n      \"start_year\": 1935,\n      \"venue_id\": \"philadelphia-arena-philadelphia-pa\",\n      \"years\": \"1935–1938\"\n    },\n    {\n      \"alternate_names\": [],\n      \"current\": false,\n      \"former_names\": [],\n      \"name\": \"Convention Hall\",\n      \"role\": \"primary\",\n      \"start_year\": 1938,\n      \"venue_id\": \"convention-hall-philadelphia-pa\",\n      \"years\": \"1938–1955\"\n    },\n    {\n      \"alternate_names\": [],\n      \"current\": false,\n      \"former_names\": [],\n      \"name\": \"South Hall\",\n      \"role\": \"concurrent\",\n      \"start_year\": 1951,\n      \"venue_id\": \"south-hall-temple-philadelphia-pa\",\n      \"years\": \"1951–1969\"\n    },\n    {\n      \"alternate_names\": [],\n      \"current\": false,\n      \"former_names\": [],\n      \"name\": \"The Palestra\",\n      \"role\": \"primary\",\n      \"start_year\": 1955,\n      \"venue_id\": \"palestra-philadelphia-pa\",\n      \"years\": \"1955–1984\"\n    },\n    {\n      \"alternate_names\": [],\n      \"current\": false,\n      \"former_names\": [],\n      \"name\": \"McGonigle Hall\",\n      \"role\": \"primary\",\n      \"start_year\": 1969,\n      \"venue_id\": \"mcgonigle-hall-philadelphia-pa\",\n      \"years\": \"1969–1997\"\n    },\n    {\n      \"alternate_names\": [],\n      \"current\": true,\n      \"former_names\": [\n        \"Apollo of Temple\"\n      ],\n      \"name\": \"Liacouras Center\",\n      \"role\": \"primary\",\n      \"start_year\": 1997,\n      \"venue_id\": \"liacouras-center-philadelphia-pa\",\n      \"years\": \"1997–Present\"\n    }\n  ]\n}\n",
  "preview_sha256": "25ad67abb9b8dff8d721386d98e4b42790af96409c331ac1cb5ffef32ab06248",
  "preview_text": "Home Arena History\n\nCollege Hall\n1894–Unknown\n\nConwell Hall\n1926–1931\n\nMitten Hall\n1931–1938\n\nPhiladelphia Arena\n1935–1938\nAdditional home venue\n\nConvention Hall\n1938–1955\n\nSouth Hall\n1951–1969\nAdditional home venue\n\nThe Palestra\n1955–1984\n\nMcGonigle Hall\n1969–1997\n\nLiacouras Center\n1997–Present\nFormerly Apollo of Temple\n",
  "school_key": "temple"
}
```

## Stage 6 — exact reciprocal date recovery, first tranche

Eleven previously blank dates recovered from unique season/opponent/reversed-score matches in the authenticated protected-main published source and canonical records. Both agree on the exact date; no other historical field changed. Full source evidence and game-ID deltas in stage6-reciprocal-date-deltas.json, checkpoint 0067. Source snapshot workflow 52659850470, SHA-256 57a0dceacca7d2827d095a006027bfe7d03c7ec67e48ba38538cdedbcc907d4e. Stage 6 remains in progress.

## Stage 6 institutional date challenge (0068)

Nine field-specific dates recovered from the visually verified Delaware 2026 record book annual tables pp. 32-33 and series p. 71, and Penn all-time results p. 3. Two slight score variants preserved; 1925 Delaware location dispute retained. 1905-06 Delaware vs 1906-07 reciprocal season conflict left unresolved. Exact row-level evidence in checkpoint 0068. No score, H/A/N, venue identity, card or opponent mapping change.

## Stage 6 Delaware site challenge (0069)

Three H/A/N recoveries (one HOME with unresolved early building, two opponent HOME); five exact Taylor Gymnasium opponent-home assignments including three previously known away games. Delaware annual record book pp32-33 visually verified; series and institutional facility history corroborate. Existing scores and season conflict preserved; no additional date inferred from Ursinus newspaper publication date. One research-local venue row added; all prior 103 retained.

## Stage 6 final supplemental discrepancy audit (0071)

Gonzaga game date corrected to 1999-12-08 from 1999-12-09 (both institutional box scores); 1988 A10 final Rhode Island date corrected to 1988-03-09 from 1988-03-10 (contemporary UPI and league history); 1981 Hofstra OT supported by institutional annual and exact-game records, date retained because competing assertions conflict with the next round. All original 13 regular-season and 55 postseason review records retained, with explicit dispositions and exact citations in 0071. Historical score/date/site variants preserved where not safely reconciled. Miami host 1964 tournament guide visually confirms 1961 Miami Beach Auditorium; Minnesota official 1971-72 schedule confirms Honolulu. Visually inspected 1962 newspaper confirms March 15 Providence date. Venue assignment summaries refreshed only for the two corrected dates. Prior owner rulings remain exact. See stage6-self-challenge-summary.json for complete class-level residual accounting and limitations.
