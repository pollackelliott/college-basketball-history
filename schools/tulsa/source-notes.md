# tulsa source notes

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
  "program_inception_season": "1907-1908",
  "publication_universe": "INCEPTION_THROUGH_PRESENT",
  "research_base_sha": "48b09fb01543638f66e898663d2b114b140a4d6b",
  "schema_version": 1,
  "school_key": "tulsa",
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
      "audit_sha256": "7aa5e97ac859e639d8f504dbb0ef11e3977cc4f90d3002fc19c5071d3ae63aea",
      "blocker_ids": [
        "TULSA-S1-B01"
      ],
      "competing_assertions": [
        {
          "authority": "target institutional season heading",
          "literal_excerpt": "1916-17 Won 11, Lost 7",
          "member_sha256": "e8e3224d60502afd9cb91b99e2dc2425666d438b5590c1275f657b1797c19287",
          "record": {
            "games": 18,
            "losses": 7,
            "wins": 11
          },
          "source_citation": "Tulsa 2026\u201327 Media Guide & Record Book, PDF p. 144",
          "source_member": "stage1-working-census-0010.csv"
        }
      ],
      "evidence_members": [
        "stage1-working-census-0010.csv",
        "stage1-working-ledger-0010.csv",
        "stage1-bounded-research-0005.json"
      ],
      "identified_record": {
        "games": 18,
        "losses": 8,
        "wins": 10
      },
      "inferred_game_rows_or_result_allocations": false,
      "institutional_record": {
        "games": 18,
        "losses": 7,
        "wins": 11
      },
      "limits": "Bounded previously manifested institutional and reciprocal evidence; archival access limitations preserved. Reopen only on concrete material new evidence.",
      "mechanical_delta": {
        "games": 0,
        "losses": -1,
        "wins": 1
      },
      "owner_disposition": "https://github.com/pollackelliott/college-basketball-history/commit/360908aa2642d6a1ffa5e17867d2a796bc1a7012",
      "parent_checkpoint_sha256": "b56fd50a3bd9ad09eed5a8af43e06257092cff1d0f49e6144a0da81078413818",
      "remaining_actionable_leads": [],
      "research_base_sha": "48b09fb01543638f66e898663d2b114b140a4d6b",
      "research_disposition": "BOUNDED_SYSTEMATIC_RESEARCH_EXHAUSTED",
      "school_key": "tulsa",
      "season": "1916-17",
      "source_description": "Retain all 18 detailed games and 10\u20138; printed 11\u20137 remains unresolved.",
      "source_note": "Retain all 18 detailed games and 10\u20138; printed 11\u20137 remains unresolved.",
      "terminal_classification": "EARLY_HISTORY_SOURCE_ACCOUNTING_CONTRADICTION",
      "warning": "Competing historical accounting assertions preserved. Diagnostic difference only; not an unidentified-game count or result allocation."
    },
    {
      "accounting_schema": "COMPOSED_ACCOUNTING_V1",
      "audit_sha256": "7aa5e97ac859e639d8f504dbb0ef11e3977cc4f90d3002fc19c5071d3ae63aea",
      "blocker_ids": [
        "TULSA-S1-B02"
      ],
      "competing_assertions": [
        {
          "authority": "target institutional season heading",
          "literal_excerpt": "1917-18 Won 1, Lost 5",
          "member_sha256": "e8e3224d60502afd9cb91b99e2dc2425666d438b5590c1275f657b1797c19287",
          "record": {
            "games": 6,
            "losses": 5,
            "wins": 1
          },
          "source_citation": "Tulsa 2026\u201327 Media Guide & Record Book, PDF p. 144",
          "source_member": "stage1-working-census-0010.csv"
        }
      ],
      "evidence_members": [
        "stage1-working-census-0010.csv",
        "stage1-working-ledger-0010.csv",
        "stage1-owner-dispositions-0010.json"
      ],
      "identified_record": {
        "games": 8,
        "losses": 7,
        "wins": 1
      },
      "inferred_game_rows_or_result_allocations": false,
      "institutional_record": {
        "games": 6,
        "losses": 5,
        "wins": 1
      },
      "limits": "Bounded previously manifested institutional and reciprocal evidence; archival access limitations preserved. Reopen only on concrete material new evidence.",
      "mechanical_delta": {
        "games": -2,
        "losses": -2,
        "wins": 0
      },
      "owner_disposition": "https://github.com/pollackelliott/college-basketball-history/commit/360908aa2642d6a1ffa5e17867d2a796bc1a7012",
      "parent_checkpoint_sha256": "b56fd50a3bd9ad09eed5a8af43e06257092cff1d0f49e6144a0da81078413818",
      "remaining_actionable_leads": [],
      "research_base_sha": "48b09fb01543638f66e898663d2b114b140a4d6b",
      "research_disposition": "BOUNDED_SYSTEMATIC_RESEARCH_EXHAUSTED",
      "school_key": "tulsa",
      "season": "1917-18",
      "source_description": "Two distinct Oklahoma reciprocal losses admitted; printed 1\u20135 remains competing accounting.",
      "source_note": "Two distinct Oklahoma reciprocal losses admitted; printed 1\u20135 remains competing accounting.",
      "terminal_classification": "EARLY_HISTORY_SOURCE_ACCOUNTING_CONTRADICTION",
      "warning": "Competing historical accounting assertions preserved. Diagnostic difference only; not an unidentified-game count or result allocation."
    }
  ],
  "composed_component_audit_sha256": "e35fe4555b4578411f75e1a793a5930e3c071d25c4d4bdb5ad977da57d72fcb3",
  "coverage": [],
  "eligibility_exclusions": [
    {
      "authority": "target institutional detailed results",
      "blocker_id": "TULSA-S1-B03",
      "candidate_id": "TULSA-S1-1942-001",
      "claims_game_never_played": false,
      "competitive_eligibility_established": false,
      "disposition": "OWNER_APPROVED_NONADMISSION_UNRESOLVED_VARSITY_ELIGIBILITY",
      "historical_basis": "Administrative forfeit, competing January 9 and January 19 dates; competitive participation unestablished. Owner-approved nonadmission; no claim that game never occurred.",
      "literal_excerpt": "Jan. 9 Washington (Mo.)* 0-2 (TU lost by forfeit)",
      "member_sha256": "b1b9103292513e0a59c4b566a043ce3211cb961d5fac96f13d5cfe953ffad67e",
      "remaining_actionable_leads": [],
      "season": "1942-43",
      "source_citation": "Tulsa 2026\u201327 Media Guide & Record Book PDF p.147",
      "source_member": "stage1-candidate-ledger.csv"
    },
    {
      "authority": "reciprocal institutional results",
      "blocker_id": "TULSA-S1-B04",
      "candidate_id": "CBBG-0210311",
      "claims_game_never_played": false,
      "competitive_eligibility_established": false,
      "disposition": "OWNER_APPROVED_NONADMISSION_UNRESOLVED_VARSITY_ELIGIBILITY",
      "historical_basis": "Tulsa varsity identity unestablished; competing literal Wyoming game assertion retained. Owner-approved nonadmission; no claim that game never occurred.",
      "literal_excerpt": "M11 vs. Tulsa W 44-21",
      "member_sha256": "92602b7114b5fbc5972cf56ca99d38f0dab7e356dae573866aeeec36f8c895ce",
      "remaining_actionable_leads": [],
      "season": "1929-30",
      "source_citation": "Wyoming institutional results p.152; WYO-S1-1929-30-P152C2Y6090",
      "source_member": "stage1-reciprocal-exception-evidence-0008.json"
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
      "evidence_basis": "Tulsa 2026-27 media guide named home courts and exact season populations; https://tulsahurricane.com/news/2021/3/15/tulsa-hurricane-on-this-date; https://utulsa.as.atlas-sys.com/agents/corporate_entities/37",
      "identity": [
        "tulsa",
        "tulsa-kendall-gym",
        "PRIMARY_HOME",
        "1913-1914",
        "1919-1920",
        "SEASON"
      ]
    },
    {
      "evidence_basis": "Tulsa 2026-27 media guide named home courts and exact season populations; https://tulsahurricane.com/news/2021/3/15/tulsa-hurricane-on-this-date",
      "identity": [
        "tulsa",
        "tulsa-harwell-gym",
        "PRIMARY_HOME",
        "1921-01-14",
        "1934-03-02",
        "EXACT"
      ]
    },
    {
      "evidence_basis": "Tulsa 2026-27 media guide named home courts and exact season populations; https://tulsahurricane.com/news/2021/3/15/tulsa-hurricane-on-this-date; https://okstate.com/documents/download/2015/5/18/http_www_okstate_com_photos_schools_okst_sports_m_baskbl_auto_pdf__gnotes_Tulsa_12-08-10.pdf#page=5",
      "identity": [
        "tulsa",
        "tulsa-central-high-historic-gym",
        "SHARED_INTERIM_HOME",
        "1930-1931",
        "1937-1938",
        "SEASON"
      ]
    },
    {
      "evidence_basis": "Tulsa 2026-27 media guide named home courts and exact season populations; https://tulsahurricane.com/news/2021/3/15/tulsa-hurricane-on-this-date",
      "identity": [
        "tulsa",
        "tulsa-coliseum",
        "SHARED_INTERIM_HOME",
        "1931-1932",
        "1932-1933",
        "SEASON"
      ]
    },
    {
      "evidence_basis": "Tulsa 2026-27 media guide named home courts and exact season populations; https://tulsahurricane.com/news/2021/3/15/tulsa-hurricane-on-this-date",
      "identity": [
        "tulsa",
        "tulsa-coliseum",
        "SHARED_INTERIM_HOME",
        "1934-1935",
        "1934-1935",
        "SEASON"
      ]
    },
    {
      "evidence_basis": "Tulsa 2026-27 media guide named home courts and exact season populations; https://tulsahurricane.com/news/2021/3/15/tulsa-hurricane-on-this-date",
      "identity": [
        "tulsa",
        "tulsa-coliseum",
        "SHARED_INTERIM_HOME",
        "1937-1938",
        "1937-1938",
        "SEASON"
      ]
    },
    {
      "evidence_basis": "Tulsa 2026-27 media guide named home courts and exact season populations; https://tulsahurricane.com/news/2021/3/15/tulsa-hurricane-on-this-date",
      "identity": [
        "tulsa",
        "tulsa-cascia-hall-gym",
        "SHARED_INTERIM_HOME",
        "1936-1937",
        "1937-1938",
        "SEASON"
      ]
    },
    {
      "evidence_basis": "Tulsa 2026-27 media guide named home courts and exact season populations; https://tulsahurricane.com/news/2021/3/15/tulsa-hurricane-on-this-date; https://okstate.com/documents/download/2015/5/18/http_www_okstate_com_photos_schools_okst_sports_m_baskbl_auto_pdf__gnotes_Tulsa_12-08-10.pdf#page=5; https://texashistory.unt.edu/ark:/67531/metapth168201/m1/4/",
      "identity": [
        "tulsa",
        "tulsa-newblock-fieldhouse",
        "SHARED_INTERIM_HOME",
        "1938-1939",
        "1940-1941",
        "SEASON"
      ]
    },
    {
      "evidence_basis": "Tulsa 2026-27 media guide named home courts and exact season populations; https://tulsahurricane.com/news/2021/3/15/tulsa-hurricane-on-this-date",
      "identity": [
        "tulsa",
        "tulsa-webster-high-gym",
        "SHARED_INTERIM_HOME",
        "1938-1939",
        "1938-1939",
        "SEASON"
      ]
    },
    {
      "evidence_basis": "Tulsa 2026-27 media guide named home courts and exact season populations; https://tulsahurricane.com/news/2021/3/15/tulsa-hurricane-on-this-date",
      "identity": [
        "tulsa",
        "tulsa-rogers-high-gym",
        "INTERIM_HOME",
        "1940-1941",
        "1946-1947",
        "SEASON"
      ]
    },
    {
      "evidence_basis": "Tulsa 2026-27 media guide named home courts and exact season populations; https://tulsahurricane.com/news/2021/3/15/tulsa-hurricane-on-this-date",
      "identity": [
        "tulsa",
        "tulsa-fairgrounds-pavilion",
        "PRIMARY_HOME",
        "1950-1951",
        "1976-1977",
        "SEASON"
      ]
    },
    {
      "evidence_basis": "Tulsa 2026-27 media guide named home courts and exact season populations; https://tulsahurricane.com/news/2021/3/15/tulsa-hurricane-on-this-date",
      "identity": [
        "tulsa",
        "tulsa-fairgrounds-armory",
        "PRIMARY_HOME",
        "1948-01-27",
        "1950-03-06",
        "EXACT"
      ]
    },
    {
      "evidence_basis": "Tulsa 2026-27 media guide named home courts and exact season populations; https://tulsahurricane.com/news/2021/3/15/tulsa-hurricane-on-this-date; https://tulsahurricane.com/documents/download/2015/6/9/1TUMBBIntro_10.pdf#page=23",
      "identity": [
        "tulsa",
        "tulsa-convention-center",
        "PRIMARY_HOME",
        "1977-1978",
        "1998-12-13",
        "SEASON"
      ]
    },
    {
      "evidence_basis": "Tulsa 2026-27 media guide named home courts and exact season populations; https://tulsahurricane.com/news/2021/3/15/tulsa-hurricane-on-this-date",
      "identity": [
        "tulsa",
        "reynolds-center",
        "PRIMARY_HOME",
        "1998-12-29",
        "present",
        "SEASON"
      ]
    }
  ],
  "research_base_sha": "48b09fb01543638f66e898663d2b114b140a4d6b",
  "residuals": [
    {
      "disposition": "NONBLOCKING_RESEARCHED",
      "evidence_basis": "Tulsa and OSU both establish the 31-24 Tulsa game, but neither names its building. OSU venue-level Kendall Gym 2-3 is fully accounted for by five 1915-17 games, not the 1908 win. Tulsa archival relocation and gym evidence do not establish a venue for 1907-08. Preserve Tulsa OK; no early Kendall tenure extension. https://okstate.com/documents/download/2015/5/18/http_www_okstate_com_photos_schools_okst_sports_m_baskbl_auto_pdf__gnotes_Tulsa_12-08-10.pdf#page=5; https://utulsa.as.atlas-sys.com/agents/corporate_entities/37",
      "issue": "TULSA-S1-1907-001 exact HOME building unestablished",
      "period": "1907-08"
    },
    {
      "disposition": "NONBLOCKING_RESEARCHED",
      "evidence_basis": "Tulsa year-by-year p143 says Kendall Gym; opponent series table says Tulsa YMCA, both for Jan 29 1916 W47-28. No decisive independent evidence in accepted project state or institutional archive. Preserve prior HOME role with explicit competing venue/role claim, Tulsa OK; no building chosen.",
      "issue": "TULSA-S1-1915-008 exact HOME building unestablished",
      "period": "1915-16"
    }
  ],
  "school_key": "tulsa",
  "scope_basis": "INCEPTION+ from 1907–08; exact owner-approved checkpoint 0027 chronology and 0028 approval receipt, preserved through 0030. Early shared-interim intervals describe documented recurring seasonal usage, not exclusive tenancy. Occasional assignments remain separate.",
  "source_classes_examined": [
    "Tulsa 2026–27 institutional media guide named courts and season populations",
    "Tulsa institutional historical and facility histories, Tulsa archival collection, school and preservation histories",
    "Oklahoma State venue-by-venue series accounting and contemporary February 1941 AP fieldhouse report; source evidence in approved checkpoint 0027 and inherited 0026 evidence"
  ]
}
```

## Stage 6 NCAA round challenge

27 controlled rounds populated from the round-labelled tournament record, cross-checked against institutional postseason results and accepted reciprocal evidence; 1955 SMU regional third-place literal preserved with controlled round blank. No other game semantics changed. See Stage 6 checkpoint round audit.

## Stage 6 overtime and venue identity follow-up

1955-03-12 SMU: one overtime period supported by SMU official box score (regulation 64–64, OT 4–3), https://smumustangs.com/documents/download/2026/10/27/057-134_Results_26x-2026-27_Layout_1-Web.pdf#page=70; screenshot retrieval failed, extracted period table inspected. Accepted reciprocal SMU-S1-000757 likewise records one OT. No other game field changed.

Compaq Center (Houston) and The Reef at FSCJ matched to immutable-base VEN-000210 and VEN-001078 respectively; historical venue names and localities preserved. Base registry blobs b46295323f03302146d6c601179cb7fa7c3999cd and 7e1b2caac96bb93c5bdc46fea55db3ea1204e704. https://www.fscj.edu/news-events/news/news-results/2024/09/17/fscj-introduces-mascot-costume-and-launches-naming-nominations

## Stage 6 reciprocal date and physical venue challenge

- TULSA-S1-1907-002: Stage 6 exact reciprocal accepted OKSTRAW-00004, blob da7699bfac8a7edb4424238c83da4c67d0f35b14, same season and unique reversed score 37-22, explicit SOURCE_PROGRAM_HOME, opponent published facility assignment Oklahoma A&M Original Armory, Stillwater, OK. https://github.com/pollackelliott/college-basketball-history/blob/a05c77746e82d4bec9443a4eae5a8e18f97e395b/schools/oklahoma-state/source-games.csv. Physical assignment is reciprocal established chronology, not newly inspected game-day building evidence. No exact date recovered.
- TULSA-S1-1908-004: Stage 6 exact reciprocal accepted OKSTRAW-00008, blob da7699bfac8a7edb4424238c83da4c67d0f35b14, same season and unique reversed score 32-22, explicit SOURCE_PROGRAM_HOME, opponent published facility assignment Oklahoma A&M Original Armory, Stillwater, OK. https://github.com/pollackelliott/college-basketball-history/blob/a05c77746e82d4bec9443a4eae5a8e18f97e395b/schools/oklahoma-state/source-games.csv. Physical assignment is reciprocal established chronology, not newly inspected game-day building evidence. Exact date 1909-03-05 recovered; source literal unchanged.
- TULSA-S1-1917-SUP-OKLRAW-00122: Stage 6 exact reciprocal accepted OKLRAW-00122, blob 2babc94cfb4f6958de0f01709de71d1e1630f3e1, same season and unique reversed score 83-23, explicit SOURCE_PROGRAM_HOME, opponent published facility assignment OU Gymnasium, Norman, OK. https://github.com/pollackelliott/college-basketball-history/blob/a05c77746e82d4bec9443a4eae5a8e18f97e395b/schools/oklahoma/source-games.csv. Physical assignment is reciprocal established chronology, not newly inspected game-day building evidence. No exact date recovered.

Immutable Research-base physical identity census: 97 keys, 85 numeric bindings, one definite Nutter Center reuse pending locality representation at Implementation, 11 new candidates. No ambiguous match identified among remaining provisional keys. Existing HOME chronology unchanged.

Stage 6 terminal residual census and evidence-class dispositions are documented in notes.md and the hash-bound Stage 6 audit. Earlier inaccessible archive paths remain explicitly uninspected.
