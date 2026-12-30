# east-carolina source notes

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
  "program_inception_season": "1931-32",
  "publication_universe": "INCEPTION_THROUGH_PRESENT",
  "research_base_sha": "290f6fe11ed27ced2626730547ec455538fe2576",
  "schema_version": 1,
  "school_key": "east-carolina",
  "top_level_scope": "1965-66+",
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
      "audit_sha256": "e33275acb7b9fcdd719de431955720b17ad71a2d928012ad2ae50685aaab9e15",
      "blocker_ids": [
        "ECU-R0576",
        "ECU-R0583"
      ],
      "competing_assertions": [
        {
          "authority": "target institutional",
          "literal_excerpt": "8-9 overall",
          "member_sha256": "da4ca0851f620c7e22c300c72d696905d7def00694d87d8e64f1895544dd828d",
          "record": {
            "games": 17,
            "losses": 9,
            "wins": 8
          },
          "source_citation": "ECU 2026-27 record book, season 1931-32, detailed heading; original coordinates in evidence member",
          "source_member": "evidence/modern-guide-season-headings.json"
        },
        {
          "authority": "institutional timeline record",
          "literal_excerpt": "timeline printed page 89 describes 20 games, 10-10.",
          "member_sha256": "b62b68bb15d871038169949975ab99e0f99c7ac96675e77ad8132bbdc7de4495",
          "record": {
            "games": 20,
            "losses": 10,
            "wins": 10
          },
          "source_citation": "ECU 2026-27 record book, printed p89 timeline, preserved source-accounting residual ECU-R0583",
          "source_member": "residual-dispositions-0019.csv"
        }
      ],
      "evidence_members": [
        "evidence/modern-guide-season-headings.json",
        "residual-dispositions-0019.csv",
        "candidate-stage1-ledger.csv",
        "evidence/owner-accounting-approval.json",
        "duplicate-review-evidence-0011.json"
      ],
      "identified_record": {
        "games": 17,
        "losses": 10,
        "wins": 7
      },
      "inferred_game_rows_or_result_allocations": false,
      "institutional_record": {
        "games": 17,
        "losses": 9,
        "wins": 8
      },
      "limits": "Retain exact approved source preferences and competing assertions, including inaccessible original archival images. Bounded systematic reconciliation completed; no unresolved actionable identity supported by current evidence. Diagnostic differences not missing-game counts.",
      "mechanical_delta": {
        "games": 0,
        "losses": -1,
        "wins": 1
      },
      "owner_disposition": "https://github.com/pollackelliott/college-basketball-history/commit/09f1e41cb26c7178b71c4012ff496fb94e42ecc7",
      "parent_checkpoint_sha256": "0cdb12e5483a0a9d69e38391d10ff10e495857fb757bf916efcb803a55b9ce08",
      "remaining_actionable_leads": [],
      "research_base_sha": "290f6fe11ed27ced2626730547ec455538fe2576",
      "research_disposition": "BOUNDED_SYSTEMATIC_RESEARCH_EXHAUSTED",
      "school_key": "east-carolina",
      "season": "1931-32",
      "source_description": "printed 8-9; candidate 7-10",
      "source_note": "printed 8-9; candidate 7-10",
      "terminal_classification": "EARLY_HISTORY_SOURCE_ACCOUNTING_CONTRADICTION",
      "warning": "Competing historical accounting assertions preserved. Diagnostic difference only; not an unidentified-game count or result allocation."
    },
    {
      "accounting_schema": "COMPOSED_ACCOUNTING_V1",
      "audit_sha256": "e33275acb7b9fcdd719de431955720b17ad71a2d928012ad2ae50685aaab9e15",
      "blocker_ids": [
        "ECU-R0579"
      ],
      "competing_assertions": [
        {
          "authority": "target institutional",
          "literal_excerpt": "8-6 overall",
          "member_sha256": "da4ca0851f620c7e22c300c72d696905d7def00694d87d8e64f1895544dd828d",
          "record": {
            "games": 14,
            "losses": 6,
            "wins": 8
          },
          "source_citation": "ECU 2026-27 record book, season 1944-45, detailed heading; original coordinates in evidence member",
          "source_member": "evidence/modern-guide-season-headings.json"
        },
        {
          "authority": "target institutional earlier annual record",
          "literal_excerpt": "1944-45 11 5",
          "member_sha256": "31c92a546358bc8561c654a3560b5997f0a1e9ec6fd06d07782ec68712a381ab",
          "record": {
            "games": 16,
            "losses": 5,
            "wins": 11
          },
          "source_citation": "https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/ecupirates.com/documents/2014/11/11/fact-book-history.pdf#page=4",
          "source_member": "evidence/2014-record-book-and-coverage-source-checks.json"
        },
        {
          "accounting_conflict": "Owner approved preservation without admission or reassignment; no arithmetic allocation.",
          "asserted_result": "W",
          "assertion_id": "ECU-YB-1944-45-06",
          "assertion_kind": "INDIVIDUAL_GAME",
          "authority": "contemporary institutional yearbook extracted assertion, original image unavailable",
          "blocker_id": "ECU-R0579",
          "literal_excerpt": "1944-45,ECU-YB-1944-45-06,,Greenville Marines,W,38-32,,,,OWNER_APPROVED_RETAIN_OR_NONADMIT,OWNER_APPROVED_COMPETING_ASSERTIONS_PRESERVED",
          "member_sha256": "6f9536b37046f59a7f3fed65899ce8871c5685f28cfd676a5b554c8af9181a06",
          "opponent_literal": "Greenville Marines",
          "reconciliation_status": "UNRESOLVED_COMPETING_ASSERTION",
          "season": "1944-45",
          "source_citation": "https://upload.wikimedia.org/wikipedia/commons/f/fa/The_Tecoan_%28IA_tecoan1945east%29.pdf#page=117",
          "source_member": "contemporary-accounting-claims-0019.csv"
        },
        {
          "accounting_conflict": "Owner approved preservation without admission or reassignment; no arithmetic allocation.",
          "asserted_result": "W",
          "assertion_id": "ECU-YB-1944-45-07",
          "assertion_kind": "INDIVIDUAL_GAME",
          "authority": "contemporary institutional yearbook extracted assertion, original image unavailable",
          "blocker_id": "ECU-R0579",
          "literal_excerpt": "1944-45,ECU-YB-1944-45-07,,Jamesville All-Stars,W,48-39,ECU-1944-45-010,L,59-69,OWNER_APPROVED_RETAIN_OR_NONADMIT,OWNER_APPROVED_COMPETING_ASSERTIONS_PRESERVED",
          "member_sha256": "6f9536b37046f59a7f3fed65899ce8871c5685f28cfd676a5b554c8af9181a06",
          "opponent_literal": "Jamesville All-Stars",
          "reconciliation_status": "UNRESOLVED_COMPETING_ASSERTION",
          "season": "1944-45",
          "source_citation": "https://upload.wikimedia.org/wikipedia/commons/f/fa/The_Tecoan_%28IA_tecoan1945east%29.pdf#page=117",
          "source_member": "contemporary-accounting-claims-0019.csv"
        }
      ],
      "evidence_members": [
        "evidence/modern-guide-season-headings.json",
        "residual-dispositions-0019.csv",
        "candidate-stage1-ledger.csv",
        "evidence/owner-accounting-approval.json",
        "contemporary-accounting-claims-0019.csv",
        "accounting-owner-review-0018.json",
        "evidence/2014-record-book-and-coverage-source-checks.json"
      ],
      "identified_record": {
        "games": 13,
        "losses": 5,
        "wins": 8
      },
      "inferred_game_rows_or_result_allocations": false,
      "institutional_record": {
        "games": 14,
        "losses": 6,
        "wins": 8
      },
      "limits": "Retain exact approved source preferences and competing assertions, including inaccessible original archival images. Bounded systematic reconciliation completed; no unresolved actionable identity supported by current evidence. Diagnostic differences not missing-game counts.",
      "mechanical_delta": {
        "games": 1,
        "losses": 1,
        "wins": 0
      },
      "owner_disposition": "https://github.com/pollackelliott/college-basketball-history/commit/09f1e41cb26c7178b71c4012ff496fb94e42ecc7",
      "parent_checkpoint_sha256": "0cdb12e5483a0a9d69e38391d10ff10e495857fb757bf916efcb803a55b9ce08",
      "remaining_actionable_leads": [],
      "research_base_sha": "290f6fe11ed27ced2626730547ec455538fe2576",
      "research_disposition": "BOUNDED_SYSTEMATIC_RESEARCH_EXHAUSTED",
      "school_key": "east-carolina",
      "season": "1944-45",
      "source_description": "printed 8-6; candidate 7-6",
      "source_note": "printed 8-6; candidate 7-6",
      "terminal_classification": "EARLY_HISTORY_SOURCE_ACCOUNTING_CONTRADICTION",
      "warning": "Competing historical accounting assertions preserved. Diagnostic difference only; not an unidentified-game count or result allocation."
    },
    {
      "accounting_schema": "COMPOSED_ACCOUNTING_V1",
      "audit_sha256": "e33275acb7b9fcdd719de431955720b17ad71a2d928012ad2ae50685aaab9e15",
      "blocker_ids": [
        "ECU-R0580"
      ],
      "competing_assertions": [
        {
          "authority": "target institutional",
          "literal_excerpt": "17-10 overall",
          "member_sha256": "da4ca0851f620c7e22c300c72d696905d7def00694d87d8e64f1895544dd828d",
          "record": {
            "games": 27,
            "losses": 10,
            "wins": 17
          },
          "source_citation": "ECU 2026-27 record book, season 1946-47, detailed heading; original coordinates in evidence member",
          "source_member": "evidence/modern-guide-season-headings.json"
        }
      ],
      "evidence_members": [
        "evidence/modern-guide-season-headings.json",
        "residual-dispositions-0019.csv",
        "candidate-stage1-ledger.csv",
        "evidence/owner-accounting-approval.json",
        "duplicate-review-evidence-0011.json"
      ],
      "identified_record": {
        "games": 25,
        "losses": 11,
        "wins": 14
      },
      "inferred_game_rows_or_result_allocations": false,
      "institutional_record": {
        "games": 27,
        "losses": 10,
        "wins": 17
      },
      "limits": "Retain exact approved source preferences and competing assertions, including inaccessible original archival images. Bounded systematic reconciliation completed; no unresolved actionable identity supported by current evidence. Diagnostic differences not missing-game counts.",
      "mechanical_delta": {
        "games": 2,
        "losses": -1,
        "wins": 3
      },
      "owner_disposition": "https://github.com/pollackelliott/college-basketball-history/commit/09f1e41cb26c7178b71c4012ff496fb94e42ecc7",
      "parent_checkpoint_sha256": "0cdb12e5483a0a9d69e38391d10ff10e495857fb757bf916efcb803a55b9ce08",
      "remaining_actionable_leads": [],
      "research_base_sha": "290f6fe11ed27ced2626730547ec455538fe2576",
      "research_disposition": "BOUNDED_SYSTEMATIC_RESEARCH_EXHAUSTED",
      "school_key": "east-carolina",
      "season": "1946-47",
      "source_description": "printed 17-10; candidate 14-11",
      "source_note": "printed 17-10; candidate 14-11",
      "terminal_classification": "EARLY_HISTORY_SOURCE_ACCOUNTING_CONTRADICTION",
      "warning": "Competing historical accounting assertions preserved. Diagnostic difference only; not an unidentified-game count or result allocation."
    },
    {
      "accounting_schema": "COMPOSED_ACCOUNTING_V1",
      "audit_sha256": "e33275acb7b9fcdd719de431955720b17ad71a2d928012ad2ae50685aaab9e15",
      "blocker_ids": [
        "ECU-R0582"
      ],
      "competing_assertions": [
        {
          "authority": "target institutional",
          "literal_excerpt": "16-7 overall, 9-7 North State",
          "member_sha256": "da4ca0851f620c7e22c300c72d696905d7def00694d87d8e64f1895544dd828d",
          "record": {
            "games": 23,
            "losses": 7,
            "wins": 16
          },
          "source_citation": "ECU 2026-27 record book, season 1949-50, detailed heading; original coordinates in evidence member",
          "source_member": "evidence/modern-guide-season-headings.json"
        }
      ],
      "evidence_members": [
        "evidence/modern-guide-season-headings.json",
        "residual-dispositions-0019.csv",
        "candidate-stage1-ledger.csv",
        "evidence/owner-accounting-approval.json",
        "western-carolina-evidence-0009.json"
      ],
      "identified_record": {
        "games": 23,
        "losses": 8,
        "wins": 15
      },
      "inferred_game_rows_or_result_allocations": false,
      "institutional_record": {
        "games": 23,
        "losses": 7,
        "wins": 16
      },
      "limits": "Retain exact approved source preferences and competing assertions, including inaccessible original archival images. Bounded systematic reconciliation completed; no unresolved actionable identity supported by current evidence. Diagnostic differences not missing-game counts.",
      "mechanical_delta": {
        "games": 0,
        "losses": -1,
        "wins": 1
      },
      "owner_disposition": "https://github.com/pollackelliott/college-basketball-history/commit/09f1e41cb26c7178b71c4012ff496fb94e42ecc7",
      "parent_checkpoint_sha256": "0cdb12e5483a0a9d69e38391d10ff10e495857fb757bf916efcb803a55b9ce08",
      "remaining_actionable_leads": [],
      "research_base_sha": "290f6fe11ed27ced2626730547ec455538fe2576",
      "research_disposition": "BOUNDED_SYSTEMATIC_RESEARCH_EXHAUSTED",
      "school_key": "east-carolina",
      "season": "1949-50",
      "source_description": "Institutional 16-7 vs identified 15-8 after recovering Feb 6 1950 loss. Count equal; result conflict remains.",
      "source_note": "Institutional 16-7 vs identified 15-8 after recovering Feb 6 1950 loss. Count equal; result conflict remains.",
      "terminal_classification": "EARLY_HISTORY_SOURCE_ACCOUNTING_CONTRADICTION",
      "warning": "Competing historical accounting assertions preserved. Diagnostic difference only; not an unidentified-game count or result allocation."
    },
    {
      "accounting_schema": "COMPOSED_ACCOUNTING_V1",
      "audit_sha256": "e33275acb7b9fcdd719de431955720b17ad71a2d928012ad2ae50685aaab9e15",
      "blocker_ids": [
        "ECU-R0630"
      ],
      "competing_assertions": [
        {
          "authority": "target institutional",
          "literal_excerpt": "14-11 overall, 10-4 North State",
          "member_sha256": "da4ca0851f620c7e22c300c72d696905d7def00694d87d8e64f1895544dd828d",
          "record": {
            "games": 25,
            "losses": 11,
            "wins": 14
          },
          "source_citation": "ECU 2026-27 record book, season 1951-52, detailed heading; original coordinates in evidence member",
          "source_member": "evidence/modern-guide-season-headings.json"
        }
      ],
      "evidence_members": [
        "evidence/modern-guide-season-headings.json",
        "residual-dispositions-0019.csv",
        "candidate-stage1-ledger.csv",
        "evidence/owner-accounting-approval.json",
        "conference-accounting-evidence-0012.json"
      ],
      "identified_record": {
        "games": 25,
        "losses": 10,
        "wins": 15
      },
      "inferred_game_rows_or_result_allocations": false,
      "institutional_record": {
        "games": 25,
        "losses": 11,
        "wins": 14
      },
      "limits": "Retain exact approved source preferences and competing assertions, including inaccessible original archival images. Bounded systematic reconciliation completed; no unresolved actionable identity supported by current evidence. Diagnostic differences not missing-game counts.",
      "mechanical_delta": {
        "games": 0,
        "losses": 1,
        "wins": -1
      },
      "owner_disposition": "https://github.com/pollackelliott/college-basketball-history/commit/09f1e41cb26c7178b71c4012ff496fb94e42ecc7",
      "parent_checkpoint_sha256": "0cdb12e5483a0a9d69e38391d10ff10e495857fb757bf916efcb803a55b9ce08",
      "remaining_actionable_leads": [],
      "research_base_sha": "290f6fe11ed27ced2626730547ec455538fe2576",
      "research_disposition": "BOUNDED_SYSTEMATIC_RESEARCH_EXHAUSTED",
      "school_key": "east-carolina",
      "season": "1951-52",
      "source_description": "Identified 15-10 after conference-supported Atlantic Christian result correction vs institutional 14-11. Camp Lejeune result conflict still open; no speculative offset.",
      "source_note": "Identified 15-10 after conference-supported Atlantic Christian result correction vs institutional 14-11. Camp Lejeune result conflict still open; no speculative offset.",
      "terminal_classification": "EARLY_HISTORY_SOURCE_ACCOUNTING_CONTRADICTION",
      "warning": "Competing historical accounting assertions preserved. Diagnostic difference only; not an unidentified-game count or result allocation."
    },
    {
      "accounting_schema": "COMPOSED_ACCOUNTING_V1",
      "audit_sha256": "e33275acb7b9fcdd719de431955720b17ad71a2d928012ad2ae50685aaab9e15",
      "blocker_ids": [
        "ECU-R0593"
      ],
      "competing_assertions": [
        {
          "authority": "target institutional",
          "literal_excerpt": "15-12 overall, 11-6 North State",
          "member_sha256": "da4ca0851f620c7e22c300c72d696905d7def00694d87d8e64f1895544dd828d",
          "record": {
            "games": 27,
            "losses": 12,
            "wins": 15
          },
          "source_citation": "ECU 2026-27 record book, season 1961-62, detailed heading; original coordinates in evidence member",
          "source_member": "evidence/modern-guide-season-headings.json"
        }
      ],
      "evidence_members": [
        "evidence/modern-guide-season-headings.json",
        "residual-dispositions-0019.csv",
        "candidate-stage1-ledger.csv",
        "evidence/owner-accounting-approval.json",
        "1961-63-reciprocal-evidence.json"
      ],
      "identified_record": {
        "games": 27,
        "losses": 11,
        "wins": 16
      },
      "inferred_game_rows_or_result_allocations": false,
      "institutional_record": {
        "games": 27,
        "losses": 12,
        "wins": 15
      },
      "limits": "Retain exact approved source preferences and competing assertions, including inaccessible original archival images. Bounded systematic reconciliation completed; no unresolved actionable identity supported by current evidence. Diagnostic differences not missing-game counts.",
      "mechanical_delta": {
        "games": 0,
        "losses": 1,
        "wins": -1
      },
      "owner_disposition": "https://github.com/pollackelliott/college-basketball-history/commit/09f1e41cb26c7178b71c4012ff496fb94e42ecc7",
      "parent_checkpoint_sha256": "0cdb12e5483a0a9d69e38391d10ff10e495857fb757bf916efcb803a55b9ce08",
      "remaining_actionable_leads": [],
      "research_base_sha": "290f6fe11ed27ced2626730547ec455538fe2576",
      "research_disposition": "BOUNDED_SYSTEMATIC_RESEARCH_EXHAUSTED",
      "school_key": "east-carolina",
      "season": "1961-62",
      "source_description": "15-12 source aggregate versus 16-11 candidate after verified Elon result correction. No speculative offsetting change. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/elon.sidearmsports.com/documents/2021/7/19/2021_MBB_Record_Book.pdf#page=7 ; https://southernappalachiandigitalcollections.org/browse/search/western-carolinian-volume-27-number-11-43650",
      "source_note": "15-12 source aggregate versus 16-11 candidate after verified Elon result correction. No speculative offsetting change. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/elon.sidearmsports.com/documents/2021/7/19/2021_MBB_Record_Book.pdf#page=7 ; https://southernappalachiandigitalcollections.org/browse/search/western-carolinian-volume-27-number-11-43650",
      "terminal_classification": "EARLY_HISTORY_SOURCE_ACCOUNTING_CONTRADICTION",
      "warning": "Competing historical accounting assertions preserved. Diagnostic difference only; not an unidentified-game count or result allocation."
    }
  ],
  "composed_component_audit_sha256": "437eb85621e614d6f5ddb2b8f3584aaf1d8e7b8b940398d506859f0eb70d80f0",
  "coverage": [
    {
      "audit_sha256": "e33275acb7b9fcdd719de431955720b17ad71a2d928012ad2ae50685aaab9e15",
      "evidence_member": "founding-season-evidence-exhaustion.json",
      "identified_record": {
        "games": 16,
        "losses": 5,
        "wins": 11
      },
      "institutional_record": {
        "games": 18,
        "losses": 7,
        "wins": 11
      },
      "owner_disposition": "https://github.com/pollackelliott/college-basketball-history/commit/09f1e41cb26c7178b71c4012ff496fb94e42ecc7",
      "parent_checkpoint_sha256": "0cdb12e5483a0a9d69e38391d10ff10e495857fb757bf916efcb803a55b9ce08",
      "research_base_sha": "290f6fe11ed27ced2626730547ec455538fe2576",
      "school_key": "east-carolina",
      "season": "1939-40",
      "source_description": "Institutional year-by-year season aggregate; individual game details incomplete",
      "terminal_classification": "EARLY_HISTORY_AGGREGATE_RECONCILED_GAP",
      "unidentified_record": {
        "games": 2,
        "losses": 2,
        "wins": 0
      },
      "warning": "Missing-game count is derived from a primary institutional aggregate, not directly stated by the institution. No unidentified game rows are represented."
    },
    {
      "audit_sha256": "e33275acb7b9fcdd719de431955720b17ad71a2d928012ad2ae50685aaab9e15",
      "evidence_member": "founding-season-evidence-exhaustion.json",
      "identified_record": {
        "games": 23,
        "losses": 10,
        "wins": 13
      },
      "institutional_record": {
        "games": 24,
        "losses": 11,
        "wins": 13
      },
      "owner_disposition": "https://github.com/pollackelliott/college-basketball-history/commit/09f1e41cb26c7178b71c4012ff496fb94e42ecc7",
      "parent_checkpoint_sha256": "0cdb12e5483a0a9d69e38391d10ff10e495857fb757bf916efcb803a55b9ce08",
      "research_base_sha": "290f6fe11ed27ced2626730547ec455538fe2576",
      "school_key": "east-carolina",
      "season": "1947-48",
      "source_description": "Institutional year-by-year season aggregate; individual game details incomplete",
      "terminal_classification": "EARLY_HISTORY_AGGREGATE_RECONCILED_GAP",
      "unidentified_record": {
        "games": 1,
        "losses": 1,
        "wins": 0
      },
      "warning": "Missing-game count is derived from a primary institutional aggregate, not directly stated by the institution. No unidentified game rows are represented."
    }
  ],
  "eligibility_exclusions": [],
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
      "evidence_basis": "RESEARCH_LOCAL_RESOLVED_GLOBAL_REGISTRATION_PENDING | stage3a2-home-evidence-0036.json#WRIGHT_BOUNDARY",
      "identity": [
        "east-carolina",
        "wright-gymnasium-ecu",
        "PRIMARY_HOME",
        "unknown",
        "1951-1952",
        "SEASON"
      ]
    },
    {
      "evidence_basis": "RESEARCH_LOCAL_RESOLVED_GLOBAL_REGISTRATION_PENDING | stage3a2-home-chronology-evidence-0035.json#CHRISTENBURY_DEFAULT",
      "identity": [
        "east-carolina",
        "christenbury-memorial-gymnasium-ecu",
        "PRIMARY_HOME",
        "1952-1953",
        "1966-1967",
        "SEASON"
      ]
    },
    {
      "evidence_basis": "RESEARCH_BASE_EXISTING_IDENTITY | stage3a2-home-chronology-evidence-0035.json#MINGES_DEFAULT",
      "identity": [
        "east-carolina",
        "minges-coliseum",
        "PRIMARY_HOME",
        "1967-1968",
        "present",
        "SEASON"
      ]
    }
  ],
  "research_base_sha": "290f6fe11ed27ced2626730547ec455538fe2576",
  "residuals": [
    {
      "disposition": "NONBLOCKING_RESEARCHED",
      "evidence_basis": "stage3a2-home-evidence-0036.json#WRIGHT_BOUNDARY; original archival image limitations; home-arena-presentation-approval-0037.json",
      "issue": "Exact initial principal-home tenure not established; owner-approved Unknown–1952 display",
      "period": "1931-32 through early Wright era"
    },
    {
      "disposition": "NONBLOCKING_RESEARCHED",
      "evidence_basis": "stage3a2-home-evidence-0036.json#CITADEL_WILMINGTON; exact owner disposition 0037",
      "issue": "One off-campus Citadel home game in Wilmington, physical building unresolved; no principal tenure",
      "period": "1964-65"
    }
  ],
  "school_key": "east-carolina",
  "scope_basis": "Complete institutional history 1931-32 through 2025-26; owner-approved home-arena presentation 0037 and accepted source-facility succession in checkpoints 0035–0037. Separate D1 scope 1965-66+ unchanged.",
  "source_classes_examined": [
    "University archives building histories and facility chronology: stage3a2-home-chronology-evidence-0035.json",
    "Institutional yearbooks, student newspaper and contemporary events: stage3a2-home-evidence-0036.json (original image limitations preserved)",
    "Official first-season and dedication records, ordinary-home exceptions and owner-approved structured model: checkpoint 0037",
    "Reciprocal institutional sources and target schedule event evidence in Stage 3A-2; no unsupported interim 1994 tenure"
  ]
}
```

## Approved Home Arena History presentation

```json
{
  "approval_json": "{\n  \"owner_card_approval\": {\n    \"approval_sha256\": \"78df7926ab302b9c93d84771b34898c63dc84b99b00019eee62fa9ed60b174c0\",\n    \"approved\": true,\n    \"approved_checkpoint\": \"0037\",\n    \"exact_text\": \"Please remove “formerly memorial gymnasium” and “formerly mines coliseum”. Then I approve. Proceed\",\n    \"model_sha256\": \"89ef11df78cd52164fe860d0ea48d44488ebcf5ab88bbe2db749b7b93aa5435d\",\n    \"owner_approval_commit\": \"4d94fc08598cf679bc833a80cc962b836092db96\",\n    \"preview_sha256\": \"8c8055b2783d8fccc4ec1bfa5e8dbf026dac9a68261a086ad308d02cb2f0b483\"\n  },\n  \"representation_only\": true,\n  \"source_member\": \"home-arena-presentation-approval-0037.json\",\n  \"source_sha256\": \"78df7926ab302b9c93d84771b34898c63dc84b99b00019eee62fa9ed60b174c0\"\n}\n",
  "approval_sha256": "4f60d9951d95d37aa7b7360d7e05ea2564447abc4624adf52b2b8445c230ab9d",
  "approved_model_sha256": "89ef11df78cd52164fe860d0ea48d44488ebcf5ab88bbe2db749b7b93aa5435d",
  "kind": "APPROVED_HOME_ARENA_PRESENTATION_V1",
  "model_json": "{\n  \"note\": \"\",\n  \"rows\": [\n    {\n      \"alternate_names\": [],\n      \"current\": false,\n      \"former_names\": [\n        \"Campus Building\"\n      ],\n      \"name\": \"Wright Gymnasium\",\n      \"role\": \"primary\",\n      \"start_year\": 0,\n      \"venue_id\": \"wright-gymnasium-ecu\",\n      \"years\": \"Unknown–1952\"\n    },\n    {\n      \"alternate_names\": [],\n      \"current\": false,\n      \"former_names\": [],\n      \"name\": \"Christenbury Memorial Gymnasium\",\n      \"role\": \"primary\",\n      \"start_year\": 1952,\n      \"venue_id\": \"christenbury-memorial-gymnasium-ecu\",\n      \"years\": \"1952–1967\"\n    },\n    {\n      \"alternate_names\": [],\n      \"current\": true,\n      \"former_names\": [],\n      \"name\": \"Williams Arena at Minges Coliseum\",\n      \"role\": \"primary\",\n      \"start_year\": 1967,\n      \"venue_id\": \"minges-coliseum\",\n      \"years\": \"1967–Present\"\n    }\n  ]\n}\n",
  "preview_sha256": "8c8055b2783d8fccc4ec1bfa5e8dbf026dac9a68261a086ad308d02cb2f0b483",
  "preview_text": "Home Arena History\n\nWright Gymnasium\nUnknown–1952\nFormerly Campus Building\n\nChristenbury Memorial Gymnasium\n1952–1967\n\nWilliams Arena at Minges Coliseum\n1967–Present\n",
  "school_key": "east-carolina"
}
```

## Stage 6 bounded exact-date repair

- 1839 exact dates recovered from accepted literal month/day tokens and uniquely matched previously preserved project evidence.
- Competing date assertions and same-day collision candidates held, not resolved by assumption.
- Exact per-game provenance: stage6-date-audit-0054.json SHA-256 7a13a6fd0c81ddcc86b2109cc0878646a9b4497105aba3d7c5e14d212c20aed0.
- Original accepted source text, identities, scores, results, classifications, venue relationships and approved card evidence preserved.

## Stage 6 bounded reciprocal/date continuation

- 30 additional exact dates from official Western Carolina and William & Mary series, accepted literal token normalization, JMU exact game record, and ECU contemporary CIT recap.
- 569 date blanks remain. All competing source assertions, held collisions and accepted non-date historical fields preserved.
- Exact provenance: stage6-date-reciprocal-audit-0055.json SHA-256 2a52abf49427196fd551bd2ae7eba3c24e1f3638a8cc1e2e231218004949d460.

## Stage 6 bounded checkpoint transport recovery

- Reconstructed 22 exact dates from authenticated 0055 using institutional reciprocal histories and contemporary evidence; original 0056 registration 712e5f2a63ede11c71c634f9e3a7831ceccf0f09 retained, ZIP unavailable, no exact equivalence claim.
- 547 date blanks remain. Accepted non-date facts and card authority preserved; competing dates and scores explicitly retained.
- Per-game evidence: stage6-reconstructed-date-audit-0057.json SHA-256 f651c2c9d0d3874d8d62b20aabf006ccd4889572f36c44cc6c3f313a99b412bd.

## Stage 6 priority later-era exact-date challenge

- Recovered 10 of 11 remaining 1960-onward season dates; corrected one directly implicated established Green Bay date from November 25 to November 24, 2014 using contemporary official result and schedule. Retained all raw competing claims, scores, relationships and physical venues.
- Belmont Abbey 1961-62 remains blank; March 2, 1962 strongly supported but direct dated fixture/result not inspected. 537 date blanks remain.
- Per-game evidence: stage6-later-date-audit-0058.json SHA-256 985749e8bc7e8f79192fe67a54005ff73fefd2faeb9d068ea0086081f45d7148.

## Stage 6 district and national tournament exact-date challenge

- Recovered 9 postseason exact dates, including final later-era blank (Belmont Abbey, March 2, 1962), using official tournament brackets and contemporary reports. Belmont Abbey is supported by the two-day official bracket and March 3 newspaper article summary, not a full article; the competing February 28 secondary claim is preserved. No previously established dates or non-date game fields changed.
- 528 date blanks remain, all in seasons beginning before 1960. Longer or unusual tournament date windows remain unresolved pending stronger evidence.
- Per-game evidence: stage6-postseason-date-audit-0059.json SHA-256 1f6448c77e0051c5f5305d6466b8e245d016df01dd659b5739b860f4aae4ab80.

## Stage 6 Catawba reciprocal exact-date challenge

- Recovered 15 previously blank exact dates using explicit dates and matching reciprocal scores in the Catawba institutional record book. Conflicting score/result assertions and undated rows remain documented; no historical field other than date changed. Catawba reports a later forfeit in the December 7, 1957 game; preserved as competing evidence without changing accepted ECU administrative disposition.
- 14 Catawba exact-date blanks remain. No date inference from schedule order. Other systematic opportunities and required self-challenge classes remain pending.
- Per-game evidence: stage6-catawba-date-audit-0060.json SHA-256 2a300d20b9e693c74f6b14d1e40d2cce1b2b087c42016740d5b69e17ffde3d62.

## Stage 6 Appalachian State reciprocal exact-date challenge

- Recovered 18 previously blank exact dates using the Appalachian State institutional record book and ECU series record. Explicit competing scores, sites and date assertions retained. No historical field other than date changed. Unmatched Feb 27, 1951 reciprocal district-playoff assertion flagged for review against accepted Stage 1 dispositions; no new game added.
- 13 Appalachian State exact-date blanks remain. No date inference from schedule order. Other systematic opportunities and mandatory self-challenge classes remain pending.
- Per-game evidence: stage6-appalachian-date-audit-0061.json SHA-256 c986b68ee4b2848b1f95d4bb3d616b93824e891f399f3e71843153bb0103860e.

## Stage 6 owner-approved 1950–51 supplemental postseason games

- Official district bracket: https://s3.amazonaws.com/conferencecarolinas.com/documents/2025/7/7/Comprehensive_Record_Book2024_25.pdf#page=36; reciprocal dates: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/appstate.sidearmsports.com/documents/2017/5/24/1516_App_State_MBB_Media_Guide_Reduced.pdf#page=111 and https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/highpointpanthers.com/documents/2025/10/12/High_Point_MBB-All-Time_Results_Only.pdf#page=15.
- Owner approval: https://github.com/pollackelliott/college-basketball-history/commit/77727c326c493dcacdd47993db20e7f113b9d538. Added ECU-1950-51-S001 (1951-02-27 Appalachian State W 77–69, Hickory) and ECU-1950-51-S002 (1951-03-05 High Point L 70–83, Elon).
- Identified record 14–12; ECU institutional 13–11 preserved as competing accounting assertion. Not a missing-game allocation. Both neutral pre-top-level POSTSEASON games. Exact buildings unresolved; no venue inference.
- Complete exact repair and effective ledger reconciliation: stage6-game-universe-repair-0062.json SHA-256 665b5b9f04fc0699e5e10407a7c4664429bf6e27a0616e46accdb5c4770e4f33.

## Stage 6 bounded modern neutral and NCAA challenge

- ECU-2000-01-001: Stage 6: official host contemporary season report identifies 2000-11-18 championship of Pepsi Marist MAAC Conference Challenge at James J. McCann Center; host schedule confirms both event dates; exact reciprocal secondary schedules independently identify 2000-11-17 ECU–Arkansas State at McCann Arena, corroborated by other same-event games. Existing research-base identity VEN-000924 McCann Center. https://goredfoxes.com/news/2001/1/13/205279512.aspx | https://goredfoxes.com/sports/mens-basketball/schedule/2000-01?grid=true | https://www.sports-reference.com/cbb/schools/east-carolina/men/2001-schedule.html | https://www.sports-reference.com/cbb/schools/arkansas-state/men/2001-schedule.html | https://www.sports-reference.com/cbb/schools/dartmouth/men/2001-schedule.html | https://www.marist.edu/student-life/athletics/facilities
- Both NCAA rounds and sites reviewed, no change. 1972 East first round maps to R32, not R64; 1993 actual 64-team opening round R64.
- Two 1951 added district games: official bracket and reciprocal dates rechecked; exact buildings remain unestablished. Elon Alumni Gym dedication in 1950 is not exact game proof.

## Stage 6 HOME and unknown H/A/N challenge

- ECU-1994-95-001: ECU literal marker 38 explicitly names J.H. Rose High School, Greenville NC; Sports Reference exact game identifies the gym. ECU university archive confirms new Arlington Boulevard school opened in 1992. Angelo State 2024 record book original page 15 explicitly says at East Carolina; newer book omits at, retrospective secondary labels neutral. Preserve UNKNOWN H/A/N; no HOME tenure inferred. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/ecupirates.com/documents/2023/10/18/ECU_MBB_RECORD_BOOK_FINAL_23-24.pdf#page=21 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/ecupirates.com/documents/2014/11/11/fact-book-history.pdf#page=28 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/angelosports.com/documents/2024/2/26/MBB_Record_Book_-_through_022624.pdf#page=15 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/angelosports.com/documents/2026/2/3/MBB_Record_Book_-_through_2024-25_season.pdf#page=9 | https://www.sports-reference.com/cbb/schools/east-carolina/men/1995-schedule.html | https://digital.lib.ecu.edu/special/ead/findingaids/0902
- ECU-1969-70-008, ECU-1969-70-009: ECU literal marker 25 and official holiday-event index explicitly identify Sunshine Classic, Tampa FL, both exact scores; contemporary institutional relationship still unresolved; secondary N/A assertions not sufficient to override accepted UNKNOWN. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/ecupirates.com/documents/2023/10/18/ECU_MBB_RECORD_BOOK_FINAL_23-24.pdf#page=21 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/ecupirates.com/documents/2014/11/11/fact-book-history.pdf#page=28 | https://ecupirates.com/documents/download/2025/12/9/MBB_2025-26_Record_Book_2.pdf#page=41 | https://ecupirates.com/news/2014/12/22/east_carolina_florida_a_amp_m_postgame_notes | https://mcubed.net/ncaab/yearly/eastcaro/1970.shtml
- 1965 Citadel Wilmington HOME: direct opponent road designation and ECU series locality reaffirmed; targeted building search found no game-specific building. Preserve single accounted HOME blank.

## Stage 6 newer High Point dated series

- Official 2025 game-by-game record, pages 3–21: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/highpointpanthers.com/documents/2025/10/12/High_Point_MBB-All-Time_Results_Only.pdf
- 32 previously blank dates accepted; one date corrected using exact reciprocal scores in the 1953–54 series. Earlier HPU edition separately confirms January 27 for the 100–61 game: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/highpointpanthers.com/documents/2018/10/24/MBB_Record_Book_2018_19_web.pdf#page=27
- All date-only decisions and conflicting scores are retained in stage6-high-point-series-audit-0066.json. No site or result changes.
- ECU-1933-34-001: 1934-01-05; prior blank; Exact reciprocal opponent, season and reversed score match; visually checked HPU official game-by-game ledger. Site/score assertions unchanged. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/highpointpanthers.com/documents/2025/10/12/High_Point_MBB-All-Time_Results_Only.pdf#page=4
- ECU-1933-34-002: 1934-01-06; prior blank; Exact reciprocal opponent, season and reversed score match; visually checked HPU official game-by-game ledger. Site/score assertions unchanged. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/highpointpanthers.com/documents/2025/10/12/High_Point_MBB-All-Time_Results_Only.pdf#page=4
- ECU-1933-34-008: 1934-01-31; prior blank; Exact reciprocal opponent, season and reversed score match; visually checked HPU official game-by-game ledger. Site/score assertions unchanged. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/highpointpanthers.com/documents/2025/10/12/High_Point_MBB-All-Time_Results_Only.pdf#page=4
- ECU-1933-34-013: 1934-02-02; prior blank; Exact reciprocal opponent, season and reversed score match; visually checked HPU official game-by-game ledger. Site/score assertions unchanged. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/highpointpanthers.com/documents/2025/10/12/High_Point_MBB-All-Time_Results_Only.pdf#page=4
- ECU-1934-35-004: 1935-01-04; prior blank; Exact reciprocal opponent, season and reversed score match; visually checked HPU official game-by-game ledger. Site/score assertions unchanged. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/highpointpanthers.com/documents/2025/10/12/High_Point_MBB-All-Time_Results_Only.pdf#page=4
- ECU-1934-35-015: 1935-02-23; prior blank; Exact reciprocal opponent, season and reversed score match; visually checked HPU official game-by-game ledger. Site/score assertions unchanged. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/highpointpanthers.com/documents/2025/10/12/High_Point_MBB-All-Time_Results_Only.pdf#page=5
- ECU-1935-36-001: 1936-01-13; prior blank; Exact reciprocal opponent, season and reversed score match; visually checked HPU official game-by-game ledger. Site/score assertions unchanged. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/highpointpanthers.com/documents/2025/10/12/High_Point_MBB-All-Time_Results_Only.pdf#page=5
- ECU-1937-38-008: 1938-01-19; prior blank; Exact reciprocal opponent, season and reversed score match; visually checked HPU official game-by-game ledger. Site/score assertions unchanged. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/highpointpanthers.com/documents/2025/10/12/High_Point_MBB-All-Time_Results_Only.pdf#page=6
- ECU-1937-38-017: 1938-02-13; prior blank; Exact reciprocal opponent, season and reversed score match; visually checked HPU official game-by-game ledger. Site/score assertions unchanged. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/highpointpanthers.com/documents/2025/10/12/High_Point_MBB-All-Time_Results_Only.pdf#page=6
- ECU-1938-39-010: 1939-01-04; prior blank; Exact reciprocal opponent, season and reversed score match; visually checked HPU official game-by-game ledger. Site/score assertions unchanged. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/highpointpanthers.com/documents/2025/10/12/High_Point_MBB-All-Time_Results_Only.pdf#page=7
- ECU-1938-39-S005: 1939-01-31; prior blank; Exact reciprocal opponent, season and reversed score match; visually checked HPU official game-by-game ledger. Site/score assertions unchanged. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/highpointpanthers.com/documents/2025/10/12/High_Point_MBB-All-Time_Results_Only.pdf#page=7
- ECU-1945-46-023: 1946-02-20; prior blank; Exact reciprocal opponent, season and reversed score match; visually checked HPU official game-by-game ledger. Site/score assertions unchanged. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/highpointpanthers.com/documents/2025/10/12/High_Point_MBB-All-Time_Results_Only.pdf#page=11
- ECU-1948-49-015: 1949-02-11; prior blank; Exact reciprocal opponent, season and reversed score match; visually checked HPU official game-by-game ledger. Site/score assertions unchanged. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/highpointpanthers.com/documents/2025/10/12/High_Point_MBB-All-Time_Results_Only.pdf#page=13
- ECU-1950-51-024: 1951-02-24; prior blank; Exact reciprocal opponent, season and reversed score match; visually checked HPU official game-by-game ledger. Site/score assertions unchanged. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/highpointpanthers.com/documents/2025/10/12/High_Point_MBB-All-Time_Results_Only.pdf#page=15
- ECU-1951-52-010: 1952-01-16; prior blank; Exact reciprocal opponent, season and reversed score match; visually checked HPU official game-by-game ledger. Site/score assertions unchanged. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/highpointpanthers.com/documents/2025/10/12/High_Point_MBB-All-Time_Results_Only.pdf#page=15
- ECU-1951-52-018: 1952-01-31; prior blank; Exact reciprocal opponent, season and reversed score match; visually checked HPU official game-by-game ledger. Site/score assertions unchanged. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/highpointpanthers.com/documents/2025/10/12/High_Point_MBB-All-Time_Results_Only.pdf#page=16
- ECU-1952-53-011: 1953-01-28; prior blank; Exact reciprocal opponent, season and reversed score match; visually checked HPU official game-by-game ledger. Site/score assertions unchanged. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/highpointpanthers.com/documents/2025/10/12/High_Point_MBB-All-Time_Results_Only.pdf#page=16
- ECU-1952-53-017: 1953-02-19; prior blank; Exact reciprocal opponent, season and reversed score match; visually checked HPU official game-by-game ledger. Site/score assertions unchanged. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/highpointpanthers.com/documents/2025/10/12/High_Point_MBB-All-Time_Results_Only.pdf#page=16
- ECU-1953-54-012: 1954-01-27; prior 1954-02-18; Exact reciprocal opponent, season and reversed score match; visually checked HPU official game-by-game ledger. Site/score assertions unchanged. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/highpointpanthers.com/documents/2025/10/12/High_Point_MBB-All-Time_Results_Only.pdf#page=17
- ECU-1953-54-018: 1954-02-18; prior blank; Exact reciprocal opponent, season and reversed score match; visually checked HPU official game-by-game ledger. Site/score assertions unchanged. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/highpointpanthers.com/documents/2025/10/12/High_Point_MBB-All-Time_Results_Only.pdf#page=17
- ECU-1954-55-008: 1955-01-10; prior blank; Exact reciprocal opponent, season and reversed score match; visually checked HPU official game-by-game ledger. Site/score assertions unchanged. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/highpointpanthers.com/documents/2025/10/12/High_Point_MBB-All-Time_Results_Only.pdf#page=18
- ECU-1954-55-021: 1955-02-15; prior blank; Exact reciprocal opponent, season and reversed score match; visually checked HPU official game-by-game ledger. Site/score assertions unchanged. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/highpointpanthers.com/documents/2025/10/12/High_Point_MBB-All-Time_Results_Only.pdf#page=18
- ECU-1955-56-024: 1955-12-23; prior blank; Exact reciprocal opponent, season and reversed score match; visually checked HPU official game-by-game ledger. Site/score assertions unchanged. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/highpointpanthers.com/documents/2025/10/12/High_Point_MBB-All-Time_Results_Only.pdf#page=18
- ECU-1955-56-008: 1956-01-10; prior blank; Exact reciprocal opponent, season and reversed score match; visually checked HPU official game-by-game ledger. Site/score assertions unchanged. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/highpointpanthers.com/documents/2025/10/12/High_Point_MBB-All-Time_Results_Only.pdf#page=18
- ECU-1955-56-019: 1956-02-14; prior blank; Exact reciprocal opponent, season and reversed score match; visually checked HPU official game-by-game ledger. Site/score assertions unchanged. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/highpointpanthers.com/documents/2025/10/12/High_Point_MBB-All-Time_Results_Only.pdf#page=19
- ECU-1956-57-004: 1956-12-12; prior blank; Exact reciprocal opponent, season and reversed score match; visually checked HPU official game-by-game ledger. Site/score assertions unchanged. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/highpointpanthers.com/documents/2025/10/12/High_Point_MBB-All-Time_Results_Only.pdf#page=19
- ECU-1956-57-021: 1957-02-20; prior blank; Exact reciprocal opponent, season and reversed score match; visually checked HPU official game-by-game ledger. Site/score assertions unchanged. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/highpointpanthers.com/documents/2025/10/12/High_Point_MBB-All-Time_Results_Only.pdf#page=19
- ECU-1957-58-004: 1957-12-11; prior blank; Exact reciprocal opponent, season and reversed score match; visually checked HPU official game-by-game ledger. Site/score assertions unchanged. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/highpointpanthers.com/documents/2025/10/12/High_Point_MBB-All-Time_Results_Only.pdf#page=20
- ECU-1957-58-018: 1958-02-19; prior blank; Exact reciprocal opponent, season and reversed score match; visually checked HPU official game-by-game ledger. Site/score assertions unchanged. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/highpointpanthers.com/documents/2025/10/12/High_Point_MBB-All-Time_Results_Only.pdf#page=20
- ECU-1957-58-021: 1958-02-28; prior blank; Exact reciprocal opponent, season and reversed score match; visually checked HPU official game-by-game ledger. Site/score assertions unchanged. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/highpointpanthers.com/documents/2025/10/12/High_Point_MBB-All-Time_Results_Only.pdf#page=20
- ECU-1952-53-S001: 1953-02-27; prior blank; HPU identifies the exact conference semifinal, opponent and 65-68 score; conference bracket and accepted ledger give 65-67. Same unique semifinal identity; only date accepted. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/highpointpanthers.com/documents/2025/10/12/High_Point_MBB-All-Time_Results_Only.pdf#page=16
- ECU-1954-55-023: 1955-02-24; prior blank; HPU exact dated North State tournament matchup 70-91; ECU official postseason record 71-90. Only one such matchup; preserve ECU score. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/highpointpanthers.com/documents/2025/10/12/High_Point_MBB-All-Time_Results_Only.pdf#page=18
- ECU-1951-52-028: 1952-02-25; prior blank; Conference official district bracket explicitly identifies Feb 25 and March 3 and places ECU-HPU 69-61 in first round; ECU official postseason listing confirms the exact first-round game. March 3 was final. Accept date, not host/building. https://s3.amazonaws.com/conferencecarolinas.com/documents/2025/7/7/Comprehensive_Record_Book2024_25.pdf#page=36

## Stage 6 final bounded early-date and reciprocal challenge (0067)

- ECU-1938-39-002: 1938-12-09. Exact opponent, season and score match to dated contemporary institutional yearbook results table; existing Stage 1 evidence and game identity preserved. https://upload.wikimedia.org/wikipedia/commons/a/ab/The_Tecoan_%28IA_tecoan1939east%29.pdf#page=167
- ECU-1938-39-004: 1938-12-26. Exact opponent, season and score match to dated contemporary institutional yearbook results table; existing Stage 1 evidence and game identity preserved. https://upload.wikimedia.org/wikipedia/commons/a/ab/The_Tecoan_%28IA_tecoan1939east%29.pdf#page=167
- ECU-1938-39-005: 1938-12-27. Exact opponent, season and score match to dated contemporary institutional yearbook results table; existing Stage 1 evidence and game identity preserved. https://upload.wikimedia.org/wikipedia/commons/a/ab/The_Tecoan_%28IA_tecoan1939east%29.pdf#page=167
- ECU-1938-39-007: 1938-12-29. Exact opponent, season and score match to dated contemporary institutional yearbook results table; existing Stage 1 evidence and game identity preserved. https://upload.wikimedia.org/wikipedia/commons/a/ab/The_Tecoan_%28IA_tecoan1939east%29.pdf#page=167
- ECU-1938-39-008: 1938-12-30. Exact opponent, season and score match to dated contemporary institutional yearbook results table; existing Stage 1 evidence and game identity preserved. https://upload.wikimedia.org/wikipedia/commons/a/ab/The_Tecoan_%28IA_tecoan1939east%29.pdf#page=167
- ECU-1938-39-009: 1938-12-31. Exact opponent, season and score match to dated contemporary institutional yearbook results table; existing Stage 1 evidence and game identity preserved. https://upload.wikimedia.org/wikipedia/commons/a/ab/The_Tecoan_%28IA_tecoan1939east%29.pdf#page=167
- ECU-1938-39-011: 1939-01-09. Exact opponent, season and score match to dated contemporary institutional yearbook results table; existing Stage 1 evidence and game identity preserved. https://upload.wikimedia.org/wikipedia/commons/a/ab/The_Tecoan_%28IA_tecoan1939east%29.pdf#page=167
- ECU-1938-39-013: 1939-01-14. Exact opponent, season and score match to dated contemporary institutional yearbook results table; existing Stage 1 evidence and game identity preserved. https://upload.wikimedia.org/wikipedia/commons/a/ab/The_Tecoan_%28IA_tecoan1939east%29.pdf#page=167
- ECU-1938-39-015: 1939-01-20. Exact opponent, season and score match to dated contemporary institutional yearbook results table; existing Stage 1 evidence and game identity preserved. https://upload.wikimedia.org/wikipedia/commons/a/ab/The_Tecoan_%28IA_tecoan1939east%29.pdf#page=167
- ECU-1938-39-016: 1939-02-07. Exact opponent, season and score match to dated contemporary institutional yearbook results table; existing Stage 1 evidence and game identity preserved. Elon 2021 record book original page 47 explicitly lists Feb 7 at East Carolina W38–31; independently confirms date and HOME relationship. https://upload.wikimedia.org/wikipedia/commons/a/ab/The_Tecoan_%28IA_tecoan1939east%29.pdf#page=167 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/elon.sidearmsports.com/documents/2021/7/19/2021_MBB_Record_Book.pdf#page=5
- ECU-1938-39-017: 1939-02-13. Exact opponent, season and score match to dated contemporary institutional yearbook results table; existing Stage 1 evidence and game identity preserved. https://upload.wikimedia.org/wikipedia/commons/a/ab/The_Tecoan_%28IA_tecoan1939east%29.pdf#page=167
- ECU-1938-39-018: 1939-02-14. Exact opponent, season and score match to dated contemporary institutional yearbook results table; existing Stage 1 evidence and game identity preserved. https://upload.wikimedia.org/wikipedia/commons/a/ab/The_Tecoan_%28IA_tecoan1939east%29.pdf#page=167
- ECU-1938-39-S004: 1939-01-28. Exact owner-approved supplemental game identity (1939 Tecoan loss 38–43; accepted modern ECU series score 36–43); date field only from yearbook explicit Jan 28, no score change. https://upload.wikimedia.org/wikipedia/commons/a/ab/The_Tecoan_%28IA_tecoan1939east%29.pdf#page=167
- ECU-1938-39-S006: 1939-02-04. Exact opponent, season and score match to dated contemporary institutional yearbook results table; existing Stage 1 evidence and game identity preserved. Contemporary January advance schedule also lists Feb 4 return fixture; played result from yearbook, not inferred from advance schedule. https://upload.wikimedia.org/wikipedia/commons/a/ab/The_Tecoan_%28IA_tecoan1939east%29.pdf#page=167

- Elon Feb 7 1939 at ECU explicitly supports HOME; Wright Gymnasium applied from accepted ordinary-HOME chronology, no change to approved card.
- Withheld date assertions: ECU-1938-39-S002: Owner-approved admission and Jan 23/27 competing date claims; Jan 27 shared with WCU in yearbook. No overwrite.; ECU-1938-39-S003: Jan 27 shared with Louisburg in yearbook; no confident unique allocation.; ECU-1938-39-021: Yearbook table March 6 versus adjacent narrative concludes March 7; same game/result, date withheld.; ECU-1938-39-001: Yearbook 26–22 vs accepted 31–22; no date accepted.; ECU-1938-39-003: Yearbook 44–18 vs accepted 44–38; same-date collision in yearbook; held.; ECU-1938-39-006: Yearbook 67–26 vs accepted 63–26; held.; ECU-1938-39-012: Yearbook 34–25 vs accepted 35–24; held.; ECU-1938-39-014: Yearbook 41–33 vs accepted 41–38; held.; ECU-1938-39-019: Yearbook 33–18 vs accepted 18–33; held.; ECU-1938-39-020: Yearbook 39–40 vs accepted 43–39; held.; ECU-1934-35-017: Elon 1934–35 results table has Feb 24 W49–18 vs ECU L36–70; no unique exact score match; date held.
- All terminal residual classes documented in stage6-final-residual-audit-0067.json, preserving evidence classes and access limitations.
