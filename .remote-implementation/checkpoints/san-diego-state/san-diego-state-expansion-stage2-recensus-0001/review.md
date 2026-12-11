# san-diego-state onboarding review

Generated: 2026-12-11T05:11:57.999342+00:00
Input fingerprint: `0c239b147860f9ca864e5b9c5fbbddc8455868f580b8f5c475ec740cf5d2a818`

## Preflight summary

- Source rows: 2,795
- Publication-eligible rows: 2,795
- Top-level rows: 1,709
- Publication-excluded researched rows: 0
- Existing matches: 1,811
- New canonical games: 981
- Identity reviews: 3
- Safe enrichment fields: 236
- Discrepancies: 17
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
- Decision: `PENDING`
- Basis: [required before approval]

### 2. DISCREPANCY-SDSU-EXP-S1-1934-35-0004-OVERTIME_PERIODS

- Category: discrepancy
- Matchup: san-diego-state vs ucla
- Dates: source 1935-01-04; canonical [unknown]
- Field: overtime_periods
- Source value: `1`
- Canonical value: `0`
- Evidence: ucla [unknown]: 0
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 3. DISCREPANCY-SDSU-EXP-S1-1937-38-0007-SITE_TYPE

- Category: discrepancy
- Matchup: arizona-state vs san-diego-state
- Date: 1937-12-27
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state 1937-12-27: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 4. DISCREPANCY-SDSU-EXP-S1-1937-38-0008-SITE_TYPE

- Category: discrepancy
- Matchup: arizona-state vs san-diego-state
- Date: 1937-12-28
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state 1937-12-28: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 5. IDENTITY-SDSU-EXP-S1-1938-39-0025

- Category: identity
- Matchup: san-diego-state vs san-jose-state
- Dates: source 1939-03-03; canonical 1939-01-03;1939-01-04
- Field: game_identity
- Source value: `date=1939-03-03; score=38-33`
- Canonical value: `CBBG-0220124;CBBG-0220125`
- Evidence: CBBG-0220124 1938-1939 1939-01-03 38-33 sources=san-jose-state; CBBG-0220125 1938-1939 1939-01-04 57-28 sources=san-jose-state
- Recommended: `REVIEW_REQUIRED`
- Decision: `PENDING`
- Basis: [required before approval]

### 6. CONDITIONAL-DISCREPANCY-SDSU-EXP-S1-1938-39-0025-CBBG-0220124-GAME_DATE

- Category: conditional_discrepancy
- Matchup: san-diego-state vs san-jose-state
- Dates: source 1939-03-03; canonical 1939-01-03
- Field: game_date
- Source value: `1939-03-03`
- Canonical value: `1939-01-03`
- Evidence: san-jose-state 1939-01-03: 1939-01-03
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 10. CONDITIONAL-DISCREPANCY-SDSU-EXP-S1-1938-39-0026-CBBG-0220124-GAME_DATE

- Category: conditional_discrepancy
- Matchup: san-diego-state vs san-jose-state
- Dates: source 1939-03-04; canonical 1939-01-03
- Field: game_date
- Source value: `1939-03-04`
- Canonical value: `1939-01-03`
- Evidence: san-jose-state 1939-01-03: 1939-01-03
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0220124`

### 12. CONDITIONAL-DISCREPANCY-SDSU-EXP-S1-1938-39-0026-CBBG-0220125-GAME_DATE

- Category: conditional_discrepancy
- Matchup: san-diego-state vs san-jose-state
- Dates: source 1939-03-04; canonical 1939-01-04
- Field: game_date
- Source value: `1939-03-04`
- Canonical value: `1939-01-04`
- Evidence: san-jose-state 1939-01-04: 1939-01-04
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 14. IDENTITY-SDSU-EXP-S1-1940-41-0009

- Category: identity
- Matchup: san-diego-state vs stanford
- Dates: source 1941-01-06; canonical [unknown]
- Field: game_identity
- Source value: `date=1941-01-06; score=29-52`
- Canonical value: `CBBG-0114617`
- Evidence: CBBG-0114617 1940-1941 [unknown] 39-52 sources=stanford
- Recommended: `REVIEW_REQUIRED`
- Decision: `PENDING`
- Basis: [required before approval]

### 15. CONDITIONAL-DISCREPANCY-SDSU-EXP-S1-1940-41-0009-CBBG-0114617-SCORE

- Category: conditional_discrepancy
- Matchup: san-diego-state vs stanford
- Dates: source 1941-01-06; canonical [unknown]
- Field: score
- Source value: `29-52`
- Canonical value: `39-52`
- Evidence: stanford [unknown]: 39-52
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 17. DISCREPANCY-SDSU-EXP-S1-1945-46-0006-GAME_DATE

- Category: discrepancy
- Matchup: arizona vs san-diego-state
- Dates: source 1945-12-29; canonical 1945-12-28
- Field: game_date
- Source value: `1945-12-29`
- Canonical value: `1945-12-28`
- Evidence: arizona 1945-12-28: 1945-12-28
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 18. DISCREPANCY-SDSU-EXP-S1-1946-47-0011-SCORE

- Category: discrepancy
- Matchup: san-diego-state vs san-jose-state
- Date: 1947-01-13
- Field: score
- Source value: `25-48`
- Canonical value: `28-48`
- Evidence: san-jose-state 1947-01-13: 28-48
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 19. DISCREPANCY-SDSU-EXP-S1-1946-47-0022-SCORE

- Category: discrepancy
- Matchup: san-diego-state vs san-jose-state
- Date: 1947-02-17
- Field: score
- Source value: `42-39`
- Canonical value: `44-39`
- Evidence: san-jose-state 1947-02-17: 44-39
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 20. DISCREPANCY-SDSU-EXP-S1-1947-48-0005-SITE_TYPE

- Category: discrepancy
- Matchup: san-diego-state vs utep
- Date: 1947-12-22
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: utep 1947-12-22: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 21. DISCREPANCY-SDSU-EXP-S1-1951-52-0022-SCORE

- Category: discrepancy
- Matchup: san-diego-state vs san-jose-state
- Date: 1952-02-29
- Field: score
- Source value: `53-64`
- Canonical value: `53-58`
- Evidence: san-jose-state 1952-02-29: 53-58
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 22. DISCREPANCY-SDSU-EXP-S1-1954-55-0017-SCORE

- Category: discrepancy
- Matchup: san-diego-state vs san-jose-state
- Date: 1955-01-28
- Field: score
- Source value: `46-59`
- Canonical value: `48-59`
- Evidence: san-jose-state 1955-01-28: 48-59
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 23. DISCREPANCY-SDSU-EXP-S1-1955-56-0002-SITE_TYPE

- Category: discrepancy
- Matchup: arizona-state vs san-diego-state
- Dates: source 1955-12-03; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 24. DISCREPANCY-SDSU-EXP-S1-1955-56-0009-SITE_TYPE

- Category: discrepancy
- Matchup: arizona-state vs san-diego-state
- Dates: source 1955-12-27; canonical [unknown]
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 25. DISCREPANCY-SDSU-EXP-S1-1957-58-0013-SITE_TYPE

- Category: discrepancy
- Matchup: arizona-state vs san-diego-state
- Dates: source 1958-01-24; canonical [unknown]
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 26. DISCREPANCY-SDSU-EXP-S1-1958-59-0005-SITE_TYPE

- Category: discrepancy
- Matchup: san-diego-state vs san-jose-state
- Date: 1958-12-12
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: san-jose-state 1958-12-12: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 27. DISCREPANCY-SDSU-EXP-S1-1961-62-0012-SCORE

- Category: discrepancy
- Matchup: colorado-state vs san-diego-state
- Date: 1961-12-30
- Field: score
- Source value: `72-57`
- Canonical value: `71-57`
- Evidence: colorado-state 1961-12-30: 71-57
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
