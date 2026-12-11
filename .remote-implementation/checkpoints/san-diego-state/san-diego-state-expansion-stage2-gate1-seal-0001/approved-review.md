# san-diego-state onboarding review

Generated: 2026-12-11T13:37:37.657489+00:00
Input fingerprint: `2a77adcbc5f8487584a3ff11a8edbcacbe617df21f018b8fe04833d48c762573`
Approved plan: `97a133ac07c47a3d00d25a575df9570ad1bea8bea9cfef741c5048145499630a`

## Preflight summary

- Source rows: 2,795
- Publication-eligible rows: 2,795
- Top-level rows: 1,709
- Publication-excluded researched rows: 0
- Existing matches: 1,811
- New canonical games: 981
- Identity reviews: 3
- Safe enrichment fields: 236
- Discrepancies: 20
- Conditional discrepancies: 7
- Canonical-only site reviews: 0
- Affected existing public programs: air-force, alabama, arizona, arizona-state, arkansas, baylor, boise-state, byu, california, central-connecticut, chicago-state, cincinnati, colorado, colorado-state, creighton, dayton, depaul, duke, florida, florida-state, fordham, fresno-state, george-washington, georgetown, georgia, georgia-tech, gonzaga, grand-canyon, hawai-i, houston, illinois, indiana, iowa, iowa-state, kansas, kansas-state, la-salle, long-island-university, loyola-chicago, marquette, miami, michigan, michigan-state, minnesota, missouri, nc-state, nebraska, nevada, new-mexico, north-carolina, northwestern, ohio-state, oklahoma, oklahoma-state, ole-miss, oregon, oregon-state, pittsburgh, providence, purdue, rhode-island, rice, richmond, san-jose-state, smu, south-carolina, st-john-s, stanford, syracuse, tcu, tennessee, texas, texas-state, texas-tech, uc-davis, ucla, uconn, unlv, usc, utah, utah-state, utep, villanova, virginia, washington, washington-state, west-virginia, wyoming, xavier

## Blockers

- None.

## Warnings

- None.

## Non-substantive site-gap provenance

- None.

## Owner decisions

### 1. DISCREPANCY-SDSU-EXP-S1-1926-27-0005-SCORE

- Category: discrepancy
- Matchup: san-diego-state vs ucla
- Date: 1927-01-14
- Field: score
- Source value: `9-29`
- Canonical value: `9-31`
- Evidence: ucla 1927-01-14: 9-31
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Frozen SDSU p.90 exact Jan 14 loss 9-29; UCLA canonical assertion 9-31; secondary series gives 9-29 but not independently established, other published compilation gives 31-9. Bounded exact-game search found no contemporary corroboration decisive between them. Retain competing assertions and explicitly disclose canonical 9-31 remains effective if approved. Evidence: https://mcubed.net/ncaab/series/ucla/sandst.shtml; https://en.wikipedia.org/wiki/1926%E2%80%9327_Southern_Branch_Grizzlies_men%27s_basketball_team

### 2. DISCREPANCY-SDSU-EXP-S1-1934-35-0004-OVERTIME_PERIODS

- Category: discrepancy
- Matchup: san-diego-state vs ucla
- Dates: source 1935-01-04; canonical [unknown]
- Field: overtime_periods
- Source value: `1`
- Canonical value: `0`
- Evidence: ucla [unknown]: 0
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Frozen SDSU p.91 explicitly records J.4 UCLA ot-L 28-31, accepted literal ot- token; UCLA reciprocal score agrees and canonical 0 is not supported by an explicit regulation-only source in the census. Secondary series also records OT, independence unproved. Recommend one OT as literal positive evidence, not inferred from margin. Evidence: https://mcubed.net/ncaab/series/ucla/sandst.shtml

### 3. DISCREPANCY-SDSU-EXP-S1-1937-38-0007-SITE_TYPE

- Category: discrepancy
- Matchup: arizona-state vs san-diego-state
- Date: 1937-12-27
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state 1937-12-27: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Frozen SDSU p.91 Dec 27 55-46 home, Aztec Gym San Diego. Existing ASU canonical site unknown, not contrary; exact secondary series agrees ASU away. Preserve frozen established site and facility authority; exact venue/locality patch must be authenticated. Evidence: https://mcubed.net/ncaab/series/azst/sandst.shtml

### 4. DISCREPANCY-SDSU-EXP-S1-1937-38-0008-SITE_TYPE

- Category: discrepancy
- Matchup: arizona-state vs san-diego-state
- Date: 1937-12-28
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state 1937-12-28: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Frozen SDSU p.91 Dec 28 47-27 home, Aztec Gym San Diego. ASU canonical site unknown; exact secondary series agrees ASU away. No competing site evidence. Evidence: https://mcubed.net/ncaab/series/azst/sandst.shtml

### 5. IDENTITY-SDSU-EXP-S1-1938-39-0025

- Category: identity
- Matchup: san-diego-state vs san-jose-state
- Dates: source 1939-03-03; canonical 1939-01-03;1939-01-04
- Field: game_identity
- Source value: `date=1939-03-03; score=38-33`
- Canonical value: `CBBG-0220124;CBBG-0220125`
- Evidence: CBBG-0220124 1938-1939 1939-01-03 38-33 sources=san-jose-state; CBBG-0220125 1938-1939 1939-01-04 57-28 sources=san-jose-state
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0220124`
- Basis: Frozen SDSU media-guide p.91 literal M.3 San Jose State W 38-33; verified Stage 2 candidate evidence identifies two consecutive same-season reciprocal games with exact distinct scores 38-33 and 57-28 in the same order. Recommend one-to-one exact-score identity, preserving the January/March date discrepancy for separate review. No new canonical game.

### 6. CONDITIONAL-DISCREPANCY-SDSU-EXP-S1-1938-39-0025-CBBG-0220124-GAME_DATE

- Category: discrepancy
- Matchup: san-diego-state vs san-jose-state
- Dates: source 1939-03-03; canonical 1939-01-03
- Field: game_date
- Source value: `1939-03-03`
- Canonical value: `1939-01-03`
- Evidence: san-jose-state 1939-01-03: 1939-01-03
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Both frozen SDSU p.91 and current SJSU 2026-27 record book p.47 explicitly identify March 3, 1939 and reciprocal 38-33 score. Canonical January 3 is contradicted by both institutional sources. Current SJSU PDF text inspected; screenshot unavailable through provider. Preserve earlier reciprocal assertion. Evidence: https://storage.googleapis.com/san-jose-state-prod/2026/04/21/Ik0pm8DDgKB6ENzO3zHhvyS2o3rZoeInrWqjl7tD.pdf#page=47
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0220124`

### 7. CONDITIONAL-DISCREPANCY-SDSU-EXP-S1-1938-39-0025-CBBG-0220125-GAME_DATE

- Category: conditional_discrepancy
- Matchup: san-diego-state vs san-jose-state
- Dates: source 1939-03-03; canonical 1939-01-04
- Field: game_date
- Source value: `1939-03-03`
- Canonical value: `1939-01-04`
- Evidence: san-jose-state 1939-01-04: 1939-01-04
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0220124
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0220125`

### 8. CONDITIONAL-DISCREPANCY-SDSU-EXP-S1-1938-39-0025-CBBG-0220125-SCORE

- Category: conditional_discrepancy
- Matchup: san-diego-state vs san-jose-state
- Dates: source 1939-03-03; canonical 1939-01-04
- Field: score
- Source value: `38-33`
- Canonical value: `57-28`
- Evidence: san-jose-state 1939-01-04: 57-28
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0220124
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0220125`

### 9. IDENTITY-SDSU-EXP-S1-1938-39-0026

- Category: identity
- Matchup: san-diego-state vs san-jose-state
- Dates: source 1939-03-04; canonical 1939-01-03;1939-01-04
- Field: game_identity
- Source value: `date=1939-03-04; score=57-28`
- Canonical value: `CBBG-0220124;CBBG-0220125`
- Evidence: CBBG-0220124 1938-1939 1939-01-03 38-33 sources=san-jose-state; CBBG-0220125 1938-1939 1939-01-04 57-28 sources=san-jose-state
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0220125`
- Basis: Frozen SDSU media-guide p.91 literal M.4 San Jose State W 57-28; verified Stage 2 candidate evidence identifies two consecutive same-season reciprocal games with exact distinct scores 38-33 and 57-28 in the same order. Recommend one-to-one exact-score identity, preserving the January/March date discrepancy for separate review. No new canonical game.

### 10. CONDITIONAL-DISCREPANCY-SDSU-EXP-S1-1938-39-0026-CBBG-0220124-GAME_DATE

- Category: conditional_discrepancy
- Matchup: san-diego-state vs san-jose-state
- Dates: source 1939-03-04; canonical 1939-01-03
- Field: game_date
- Source value: `1939-03-04`
- Canonical value: `1939-01-03`
- Evidence: san-jose-state 1939-01-03: 1939-01-03
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0220125
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0220124`

### 11. CONDITIONAL-DISCREPANCY-SDSU-EXP-S1-1938-39-0026-CBBG-0220124-SCORE

- Category: conditional_discrepancy
- Matchup: san-diego-state vs san-jose-state
- Dates: source 1939-03-04; canonical 1939-01-03
- Field: score
- Source value: `57-28`
- Canonical value: `38-33`
- Evidence: san-jose-state 1939-01-03: 38-33
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0220125
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0220124`

### 12. CONDITIONAL-DISCREPANCY-SDSU-EXP-S1-1938-39-0026-CBBG-0220125-GAME_DATE

- Category: discrepancy
- Matchup: san-diego-state vs san-jose-state
- Dates: source 1939-03-04; canonical 1939-01-04
- Field: game_date
- Source value: `1939-03-04`
- Canonical value: `1939-01-04`
- Evidence: san-jose-state 1939-01-04: 1939-01-04
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Both frozen SDSU p.91 and current SJSU 2026-27 record book p.47 explicitly identify March 4, 1939 and reciprocal 57-28 score. Canonical January 4 is contradicted by both institutions. PDF text inspected; screenshot unavailable through provider. Preserve earlier reciprocal assertion. Evidence: https://storage.googleapis.com/san-jose-state-prod/2026/04/21/Ik0pm8DDgKB6ENzO3zHhvyS2o3rZoeInrWqjl7tD.pdf#page=47
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0220125`

### 13. DISCREPANCY-SDSU-EXP-S1-1939-40-0023-SCORE

- Category: discrepancy
- Matchup: san-diego-state vs san-jose-state
- Date: 1940-03-02
- Field: score
- Source value: `18-31`
- Canonical value: `28-39`
- Evidence: san-jose-state 1940-03-02: 28-39
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: SJSU 2026-27 record book p.47 reports March 2 1940 win 39-28; Evening Herald March 4 1940 p.6 basketball scores independently report SJSU 39, SDSU 28. Frozen SDSU p.91 gives 18-31. Recommend retain 28-39; both source assertions preserved. Evidence: https://storage.googleapis.com/san-jose-state-prod/2026/04/21/Ik0pm8DDgKB6ENzO3zHhvyS2o3rZoeInrWqjl7tD.pdf#page=47; https://oregonnews.uoregon.edu/lccn/sn99063812/1940-03-04/ed-1/seq-6/ocr/

### 14. IDENTITY-SDSU-EXP-S1-1940-41-0009

- Category: identity
- Matchup: san-diego-state vs stanford
- Dates: source 1941-01-06; canonical [unknown]
- Field: game_identity
- Source value: `date=1941-01-06; score=29-52`
- Canonical value: `CBBG-0114617`
- Evidence: CBBG-0114617 1940-1941 [unknown] 39-52 sources=stanford
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0114617`
- Basis: Frozen SDSU p.91 Jan 6 Stanford 29-52; contemporary United Press basketball scores in Bend Bulletin Jan 7 1941 p.2 report Stanford 52, SDSU 29, verified page image. Stanford official historical series records 1940-41 home win 52-39. Same opponent/season/winner/Stanford score, exact contemporary corroboration of SDSU row; no evidence of a second game. Recommend one canonical identity; score reviewed separately. Evidence: https://oregonnews.uoregon.edu/lccn/sn90051770/1941-01-07/ed-1/seq-2.pdf; https://gostanford.com/news/2014/09/26/records-vs-opponents-4

### 15. CONDITIONAL-DISCREPANCY-SDSU-EXP-S1-1940-41-0009-CBBG-0114617-SCORE

- Category: discrepancy
- Matchup: san-diego-state vs stanford
- Dates: source 1941-01-06; canonical [unknown]
- Field: score
- Source value: `29-52`
- Canonical value: `39-52`
- Evidence: stanford [unknown]: 39-52
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Contemporary United Press report in Bend Bulletin Jan 7 1941 p.2 confirms Stanford 52, SDSU 29 (page image inspected), agreeing with frozen SDSU guide. Stanford later series gives 52-39; contemporaneous corroboration favors 29-52. Same winner; preserve both literal assertions. Evidence: https://oregonnews.uoregon.edu/lccn/sn90051770/1941-01-07/ed-1/seq-2.pdf; https://gostanford.com/news/2014/09/26/records-vs-opponents-4
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0114617`

### 16. DISCREPANCY-SDSU-EXP-S1-1945-46-0005-GAME_DATE

- Category: discrepancy
- Matchup: arizona vs san-diego-state
- Dates: source 1945-12-28; canonical 1945-12-27
- Field: game_date
- Source value: `1945-12-28`
- Canonical value: `1945-12-27`
- Evidence: arizona 1945-12-27: 1945-12-27
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: SDSU p.92 Dec 28 39-36, Arizona official opponent history Dec 27 (36-39); secondary compilation agrees SDSU but independent origin unproved. Bounded newspaper search did not locate decisive contemporary report. Preserve both; canonical Dec 27 remains effective. Evidence: https://arizonawildcats.com/sports/mbball/opponent-history/san-diego-state-sweet-16/132; https://mcubed.net/ncaab/yearly/az/1946.shtml

### 17. DISCREPANCY-SDSU-EXP-S1-1945-46-0006-GAME_DATE

- Category: discrepancy
- Matchup: arizona vs san-diego-state
- Dates: source 1945-12-29; canonical 1945-12-28
- Field: game_date
- Source value: `1945-12-29`
- Canonical value: `1945-12-28`
- Evidence: arizona 1945-12-28: 1945-12-28
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: SDSU p.92 Dec 29 33-38, Arizona official opponent history Dec 28 (38-33); secondary compilation agrees SDSU but independence unproved. No decisive contemporary report located. Preserve pair order and both dates; canonical Dec 28 remains effective. Evidence: https://arizonawildcats.com/sports/mbball/opponent-history/san-diego-state-sweet-16/132; https://mcubed.net/ncaab/yearly/az/1946.shtml

### 18. DISCREPANCY-SDSU-EXP-S1-1946-47-0011-SCORE

- Category: discrepancy
- Matchup: san-diego-state vs san-jose-state
- Date: 1947-01-13
- Field: score
- Source value: `25-48`
- Canonical value: `28-48`
- Evidence: san-jose-state 1947-01-13: 28-48
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: SDSU p.92 Jan 13 25-48; SJSU 2021-22 record book printed p.44 visually verified 48-28, secondary compilation agrees SJSU. No independent contemporary result located. Retain both and effective canonical 28-48. Evidence: https://storage.googleapis.com/san-jose-state-prod/2023/06/22/fEnsfegPRIYmxRv5uZnfVojx3df8MmBKwbtxbU3x.pdf#page=23; https://mcubed.net/ncaab/series/sjst/sandst.shtml

### 19. DISCREPANCY-SDSU-EXP-S1-1946-47-0022-SCORE

- Category: discrepancy
- Matchup: san-diego-state vs san-jose-state
- Date: 1947-02-17
- Field: score
- Source value: `42-39`
- Canonical value: `44-39`
- Evidence: san-jose-state 1947-02-17: 44-39
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: SDSU p.92 Feb 17 42-39; SJSU 2021-22 printed p.44 visually verified 39-44, secondary compilation agrees SDSU 42-39 but independence unproved. No decisive contemporary report located. Canonical 44-39 remains effective. Evidence: https://storage.googleapis.com/san-jose-state-prod/2023/06/22/fEnsfegPRIYmxRv5uZnfVojx3df8MmBKwbtxbU3x.pdf#page=23; https://mcubed.net/ncaab/series/sjst/sandst.shtml

### 20. DISCREPANCY-SDSU-EXP-S1-1947-48-0005-SITE_TYPE

- Category: discrepancy
- Matchup: san-diego-state vs utep
- Date: 1947-12-22
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: utep 1947-12-22: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Owner-confirmed exact game on December 22, 1947 at Holliday Hall at UTEP (newspaper image supplied by owner, https://www.newspapers.com/image/797830522/?match=1&terms=aztecs%20last%20night&search-id=d47667a8-d6df-403b-bb1f-2eaed46ebc9c&search-rank=1). The frozen SDSU guide p.92 explicitly states at Texas-El Paso, 60-57; owner-confirmed venue corroborates SDSU away and supersedes the disputed UTEP guide location for this exact game. Newspaper page not independently accessible to assistant; owner-supplied confirmation is the explicit evidence. Existing UTEP global venue VEN-001198, provisional-holliday-hall-el-paso, El Paso TX. Preserve literal conflicting UTEP assertion. No extension of venue era/primary home chronology and no other game changes.

### 21. DISCREPANCY-SDSU-EXP-S1-1951-52-0022-SCORE

- Category: discrepancy
- Matchup: san-diego-state vs san-jose-state
- Date: 1952-02-29
- Field: score
- Source value: `53-64`
- Canonical value: `53-58`
- Evidence: san-jose-state 1952-02-29: 53-58
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: SDSU p.93 53-64; SJSU 2021-22 p.44 visually verified 58-53. Contemporary Herald and News March 1 1952 p.11 AP score OCR independently gives SJSU 58 (SDSU digits OCR 63, not relied on; both institutions agree SDSU 53). Recommend retaining 53-58 with competing literal preserved. Evidence: https://storage.googleapis.com/san-jose-state-prod/2023/06/22/fEnsfegPRIYmxRv5uZnfVojx3df8MmBKwbtxbU3x.pdf#page=23; https://oregonnews.uoregon.edu/lccn/sn99063813/1952-03-01/ed-1/seq-11/

### 22. DISCREPANCY-SDSU-EXP-S1-1954-55-0017-SCORE

- Category: discrepancy
- Matchup: san-diego-state vs san-jose-state
- Date: 1955-01-28
- Field: score
- Source value: `46-59`
- Canonical value: `48-59`
- Evidence: san-jose-state 1955-01-28: 48-59
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: SDSU p.93 Jan 28 46-59; SJSU 2021-22 p.44 visually verified 59-48. Secondary compilation agrees SJSU, independence unproved. No decisive contemporary report located; effective canonical 48-59. Evidence: https://storage.googleapis.com/san-jose-state-prod/2023/06/22/fEnsfegPRIYmxRv5uZnfVojx3df8MmBKwbtxbU3x.pdf#page=23; https://mcubed.net/ncaab/series/sjst/sandst.shtml

### 23. DISCREPANCY-SDSU-EXP-S1-1955-56-0002-SITE_TYPE

- Category: discrepancy
- Matchup: arizona-state vs san-diego-state
- Dates: source 1955-12-03; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Frozen SDSU p.93 Dec 3 literal at Arizona State 76-82 and accepted opponent-home classification; ASU canonical unknown, exact secondary series ASU home. No contrary site evidence; no facility inferred. Coordinate locality only if supported by exact project evidence. Evidence: https://mcubed.net/ncaab/series/azst/sandst.shtml

### 24. DISCREPANCY-SDSU-EXP-S1-1955-56-0009-SITE_TYPE

- Category: discrepancy
- Matchup: arizona-state vs san-diego-state
- Dates: source 1955-12-27; canonical [unknown]
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Frozen SDSU p.93 Dec 27 89-64 home at Aztec Gym, San Diego; ASU canonical unknown, exact secondary series ASU away. No contrary site evidence. Evidence: https://mcubed.net/ncaab/series/azst/sandst.shtml

### 25. DISCREPANCY-SDSU-EXP-S1-1957-58-0013-SITE_TYPE

- Category: discrepancy
- Matchup: arizona-state vs san-diego-state
- Dates: source 1958-01-24; canonical [unknown]
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Frozen SDSU p.93 Jan 24 74-72 home at Aztec Gym San Diego; ASU canonical unknown, exact secondary series ASU away. No contrary site evidence. Evidence: https://mcubed.net/ncaab/series/azst/sandst.shtml

### 26. DISCREPANCY-SDSU-EXP-S1-1958-59-0005-SITE_TYPE

- Category: discrepancy
- Matchup: san-diego-state vs san-jose-state
- Date: 1958-12-12
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: san-jose-state 1958-12-12: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Frozen SDSU research preserves HOME with explicit unresolved venue and Poinsettia Tournament San Diego; SJSU 2021-22 printed p.44 visually verified N loss 50-63. Secondary series labels SDSU home, no independently decisive host/venue evidence. Preserve both; effective canonical NEUTRAL. No Aztec Gym inference. Evidence: https://storage.googleapis.com/san-jose-state-prod/2023/06/22/fEnsfegPRIYmxRv5uZnfVojx3df8MmBKwbtxbU3x.pdf#page=23; https://mcubed.net/ncaab/series/sjst/sandst.shtml

### 27. DISCREPANCY-SDSU-EXP-S1-1961-62-0012-SCORE

- Category: discrepancy
- Matchup: colorado-state vs san-diego-state
- Date: 1961-12-30
- Field: score
- Source value: `72-57`
- Canonical value: `71-57`
- Evidence: colorado-state 1961-12-30: 71-57
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Frozen SDSU p.94 57-72; CSU official series 71-57. Contemporary Oregon Statesman Dec 31 1961 p.9 Aztec-Kiwanis championship score report 71-57 independently corroborates CSU; same winner. Retain canonical, preserve competing literal. Evidence: https://csurams.com/sports/mbball/opponent-history/san-diego-state/17; https://oregonnews.uoregon.edu/lccn/sn85042470/1961-12-31/ed-1/seq-9/
