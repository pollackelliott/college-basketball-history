# wichita-state onboarding review

Generated: 2026-12-18T13:38:31.256224+00:00
Input fingerprint: `70c69eb8720db5b3e6cd47a92dd2f375409041284006a735e98a4a10d1c85a06`
Approved plan: `abfe68272368d0697bad584c328c0f474c7794ecbb24ebb302558f350ae2ce7b`

## Preflight summary

- Source rows: 3,005
- Publication-eligible rows: 3,005
- Top-level rows: 2,375
- Publication-excluded researched rows: 0
- Existing matches: 1,017
- New canonical games: 1,980
- Identity reviews: 8
- Safe enrichment fields: 2,252
- Discrepancies: 73
- Conditional discrepancies: 21
- Canonical-only site reviews: 2
- Affected existing public programs: air-force, alabama, arizona, arizona-state, arkansas, baylor, boise-state, boston-college, byu, california, chicago-state, cincinnati, clemson, colorado, colorado-state, creighton, davidson, dayton, depaul, duquesne, fairleigh-dickinson, florida, florida-state, fordham, fresno-state, george-mason, george-washington, georgetown, georgia, gonzaga, grand-canyon, hawai-i, houston, illinois, indiana, iowa, iowa-state, kansas, kansas-state, kentucky, la-salle, louisville, loyola-chicago, lsu, marquette, maryland, miami, michigan, michigan-state, minnesota, mississippi-state, missouri, nc-state, nebraska, nevada, new-mexico, north-carolina, north-texas, northwestern, notre-dame, ohio-state, oklahoma, oklahoma-state, ole-miss, oregon, oregon-state, pittsburgh, providence, purdue, rhode-island, rice, richmond, rutgers, saint-joseph-s, saint-louis, san-diego-state, san-jose-state, seton-hall, smu, south-carolina, st-bonaventure, st-john-s, stanford, syracuse, tcu, tennessee, texas, texas-a-m, texas-tech, tulsa, ucf, ucla, uconn, unlv, usc, utah, utah-state, utep, utsa, vanderbilt, vcu, villanova, virginia, virginia-tech, washington, washington-state, west-virginia, wyoming, xavier

## Blockers

- None.

## Warnings

- None.

## Non-substantive site-gap provenance

- None.

## Owner decisions

### 1. IDENTITY-WICH-1930-31-003

- Category: identity
- Matchup: wichita-state vs tulsa
- Dates: source 1931-01-06; canonical 1930-12-20;1931-01-15
- Field: game_identity
- Source value: `date=1931-01-06; score=30-32`
- Canonical value: `CBBG-0233415;CBBG-0233416`
- Evidence: CBBG-0233415 1930-1931 1930-12-20 32-30 sources=tulsa; CBBG-0233416 1930-1931 1931-01-15 26-28 sources=tulsa
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0233415`
- Basis: Same opponent, season, winner and exact reciprocal score; distinct other season games and fixed-match cardinality preserved. Date discrepancy adjudicated separately. CBBG-0233415 1930-1931 1930-12-20 32-30 sources=tulsa; CBBG-0233416 1930-1931 1931-01-15 26-28 sources=tulsa

### 2. CONDITIONAL-DISCREPANCY-WICH-1930-31-003-CBBG-0233415-GAME_DATE

- Category: discrepancy
- Matchup: tulsa vs wichita-state
- Dates: source 1931-01-06; canonical 1930-12-20
- Field: game_date
- Source value: `1931-01-06`
- Canonical value: `1930-12-20`
- Evidence: tulsa 1930-12-20: 1930-12-20
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Target series date; Tulsa conflicting date retained, no independent contemporary confirmation. https://goshockers.com/sports/mens-basketball/opponent-history/tulsa/20 Preserve unresolved reciprocal disagreement and retain canonical value provisionally; do not treat source preference as historical certainty.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0233415`

### 3. CONDITIONAL-DISCREPANCY-WICH-1930-31-003-CBBG-0233416-GAME_DATE

- Category: conditional_discrepancy
- Matchup: tulsa vs wichita-state
- Dates: source 1931-01-06; canonical 1931-01-15
- Field: game_date
- Source value: `1931-01-06`
- Canonical value: `1931-01-15`
- Evidence: tulsa 1931-01-15: 1931-01-15
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0233415
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0233416`

### 4. CONDITIONAL-DISCREPANCY-WICH-1930-31-003-CBBG-0233416-SCORE

- Category: conditional_discrepancy
- Matchup: tulsa vs wichita-state
- Dates: source 1931-01-06; canonical 1931-01-15
- Field: score
- Source value: `32-30`
- Canonical value: `26-28`
- Evidence: tulsa 1931-01-15: 26-28
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0233415
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0233416`

### 5. CONDITIONAL-DISCREPANCY-WICH-1930-31-003-CBBG-0233416-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: tulsa vs wichita-state
- Dates: source 1931-01-06; canonical 1931-01-15
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: tulsa 1931-01-15: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0233415
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0233416`

### 6. CONDITIONAL-DISCREPANCY-WICH-1930-31-003-CBBG-0233416-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: tulsa vs wichita-state
- Dates: source 1931-01-06; canonical 1931-01-15
- Field: result_winner_team_key
- Source value: `tulsa`
- Canonical value: `wichita-state`
- Evidence: tulsa 1931-01-15: wichita-state
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0233415
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0233416`

### 7. DISCREPANCY-WICH-1938-39-006-SCORE

- Category: discrepancy
- Matchup: arizona-state vs wichita-state
- Date: 1938-12-28
- Field: score
- Source value: `52-24`
- Canonical value: `54-24`
- Evidence: arizona-state 1938-12-28: 54-24
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Wichita schedule and secondary series 52-24. https://goshockers.com/sports/mens-basketball/schedule/1938-39 ; https://mcubed.net/ncaab/series/wichita/azst.shtml

### 8. DISCREPANCY-WICH-1941-42-005-SITE_TYPE

- Category: discrepancy
- Matchup: dayton vs wichita-state
- Dates: source 1941-12-17; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: dayton [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Dayton reciprocal unknown (DAYTON-1941-42-004); Wichita literal at Dayton with date and score; resolves H/A/N without guessing building.

### 9. IDENTITY-WICH-1945-46-018

- Category: identity
- Matchup: wichita-state vs tulsa
- Dates: source 1946-02-09; canonical 1946-02-05;1946-02-25
- Field: game_identity
- Source value: `date=1946-02-09; score=33-29`
- Canonical value: `CBBG-0233594;CBBG-0233597`
- Evidence: CBBG-0233594 1945-1946 1946-02-05 35-42 sources=tulsa; CBBG-0233597 1945-1946 1946-02-25 29-33 sources=tulsa
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0233597`
- Basis: Same opponent, season, winner and exact reciprocal score; distinct other season games and fixed-match cardinality preserved. Date discrepancy adjudicated separately. CBBG-0233594 1945-1946 1946-02-05 35-42 sources=tulsa; CBBG-0233597 1945-1946 1946-02-25 29-33 sources=tulsa

### 10. CONDITIONAL-DISCREPANCY-WICH-1945-46-018-CBBG-0233594-GAME_DATE

- Category: conditional_discrepancy
- Matchup: tulsa vs wichita-state
- Dates: source 1946-02-09; canonical 1946-02-05
- Field: game_date
- Source value: `1946-02-09`
- Canonical value: `1946-02-05`
- Evidence: tulsa 1946-02-05: 1946-02-05
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0233597
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0233594`

### 11. CONDITIONAL-DISCREPANCY-WICH-1945-46-018-CBBG-0233594-SCORE

- Category: conditional_discrepancy
- Matchup: tulsa vs wichita-state
- Dates: source 1946-02-09; canonical 1946-02-05
- Field: score
- Source value: `29-33`
- Canonical value: `35-42`
- Evidence: tulsa 1946-02-05: 35-42
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0233597
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0233594`

### 12. CONDITIONAL-DISCREPANCY-WICH-1945-46-018-CBBG-0233594-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: tulsa vs wichita-state
- Dates: source 1946-02-09; canonical 1946-02-05
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: tulsa 1946-02-05: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0233597
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0233594`

### 13. CONDITIONAL-DISCREPANCY-WICH-1945-46-018-CBBG-0233597-GAME_DATE

- Category: discrepancy
- Matchup: tulsa vs wichita-state
- Dates: source 1946-02-09; canonical 1946-02-25
- Field: game_date
- Source value: `1946-02-09`
- Canonical value: `1946-02-25`
- Evidence: tulsa 1946-02-25: 1946-02-25
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Target exact Henrion series date; Tulsa February 25 remains conflicting; recommendation rather than definitive adjudication. https://goshockers.com/sports/mens-basketball/opponent-history/tulsa/20 Preserve unresolved reciprocal disagreement and retain canonical value provisionally; do not treat source preference as historical certainty.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0233597`

### 14. DISCREPANCY-WICH-1947-48-003-GAME_DATE

- Category: discrepancy
- Matchup: baylor vs wichita-state
- Dates: source 1947-12-13; canonical 1947-12-12
- Field: game_date
- Source value: `1947-12-13`
- Canonical value: `1947-12-12`
- Evidence: baylor 1947-12-12: 1947-12-12
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Baylor and secondary series support Dec 12; Wichita Dec 13; retain conflict. https://baylorbears.com/news/2018/11/30/mens-basketball-mbb ; https://www.mcubed.net/ncaab/series/wichita/baylor.shtml Preserve unresolved reciprocal disagreement and retain canonical value provisionally; do not treat source preference as historical certainty.

### 15. DISCREPANCY-WICH-1947-48-024-GAME_DATE

- Category: discrepancy
- Matchup: saint-louis vs wichita-state
- Dates: source 1948-03-04; canonical 1948-03-05
- Field: game_date
- Source value: `1948-03-04`
- Canonical value: `1948-03-05`
- Evidence: saint-louis 1948-03-05: 1948-03-05
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: SLU schedule and secondary series March 5 vs Wichita March 4. https://slubillikens.com/sports/mens-basketball/schedule/1947-48?grid=true ; https://mcubed.net/ncaab/series/wichita/stlouis.shtml Preserve unresolved reciprocal disagreement and retain canonical value provisionally; do not treat source preference as historical certainty.

### 16. DISCREPANCY-WICH-1948-49-008-SITE_TYPE

- Category: discrepancy
- Matchup: utah-state vs wichita-state
- Date: 1948-12-30
- Field: site_type
- Source value: `NEUTRAL`
- Canonical value: `UNKNOWN`
- Evidence: utah-state 1948-12-30: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Utah State UST-S1-00648 unknown; Wichita explicit vs. tournament marker and Emporia KS. No inferred building.

### 17. DISCREPANCY-WICH-1949-50-007-SCORE

- Category: discrepancy
- Matchup: tcu vs wichita-state
- Date: 1949-12-27
- Field: score
- Source value: `54-22`
- Canonical value: `54-42`
- Evidence: tcu 1949-12-27: 54-42
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: TCU and secondary series 54-42. https://gofrogs.com/sports/mens-basketball/opponent-history/wichita-state-university/85 ; https://mcubed.net/ncaab/yearly/wichita/1950.shtml

### 18. DISCREPANCY-WICH-1949-50-014-SCORE

- Category: discrepancy
- Matchup: missouri vs wichita-state
- Date: 1950-01-18
- Field: score
- Source value: `70-45`
- Canonical value: `72-45`
- Evidence: missouri 1950-01-18: 72-45
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Wichita and secondary series Missouri 70-45. https://goshockers.com/sports/mens-basketball/opponent-history/missouri/114 ; https://mcubed.net/ncaab/series/wichita/mo.shtml

### 19. DISCREPANCY-WICH-1949-50-015-GAME_DATE

- Category: discrepancy
- Matchup: creighton vs wichita-state
- Dates: source 1950-01-20; canonical 1950-01-21
- Field: game_date
- Source value: `1950-01-20`
- Canonical value: `1950-01-21`
- Evidence: creighton 1950-01-21: 1950-01-21
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Creighton and mcubed Jan 21 vs Wichita and Sports Reference Jan 20; no decisive confirmation. https://gocreighton.com/sports/mbb/opponent-history/wichita-state/56 ; https://www.sports-reference.com/cbb/schools/wichita-state/men/1950-schedule.html Preserve unresolved reciprocal disagreement and retain canonical value provisionally; do not treat source preference as historical certainty.

### 20. DISCREPANCY-WICH-1949-50-023-SCORE

- Category: discrepancy
- Matchup: oklahoma-state vs wichita-state
- Date: 1950-02-21
- Field: score
- Source value: `59-40`
- Canonical value: `49-40`
- Evidence: oklahoma-state 1950-02-21: 49-40
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Sports Reference agrees canonical 49-40 vs target 59-40. https://www.sports-reference.com/cbb/schools/wichita-state/men/1950-schedule.html

### 21. DISCREPANCY-WICH-1950-51-002-SITE_TYPE

- Category: discrepancy
- Matchup: utah-state vs wichita-state
- Date: 1950-12-07
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `UNKNOWN`
- Evidence: utah-state 1950-12-07: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Utah State UST-S1-00709 unknown; Wichita literal home Wichita KS; accepted unresolved building.

### 22. DISCREPANCY-WICH-1950-51-009-SCORE

- Category: discrepancy
- Matchup: tulsa vs wichita-state
- Date: 1951-01-06
- Field: score
- Source value: `44-51`
- Canonical value: `48-51`
- Evidence: tulsa 1951-01-06: 48-51
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Tulsa and secondary series 51-48 vs Wichita 51-44; retain unresolved conflict. https://mcubed.net/ncaab/series/wichita/tulsa.shtml Preserve unresolved reciprocal disagreement and retain canonical value provisionally; do not treat source preference as historical certainty.

### 23. DISCREPANCY-WICH-1951-52-002-SCORE

- Category: discrepancy
- Matchup: baylor vs wichita-state
- Date: 1951-12-04
- Field: score
- Source value: `59-93`
- Canonical value: `59-92`
- Evidence: baylor 1951-12-04: 59-92
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Prior detailed Wichita retrospective 93-59. https://goshockers.com/news/2018/11/30/mens-basketball-shockers-host-baylor-saturday-night.aspx

### 24. DISCREPANCY-WICH-1951-52-002-SITE_TYPE

- Category: discrepancy
- Matchup: baylor vs wichita-state
- Date: 1951-12-04
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: baylor 1951-12-04: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Target home Wichita independently corroborated by detailed institutional retrospective identifying Henrion Gymnasium; target frozen Forum assignment incorrect. Recommend coordinated source and canonical site/venue correction to Henrion, and source score 93-59. Preserve Baylor literal Waco/92 discrepancy. https://goshockers.com/news/2018/11/30/mens-basketball-shockers-host-baylor-saturday-night.aspx ; https://goshockers.com/sports/mens-basketball/opponent-history/baylor/24 ; https://www.sports-reference.com/cbb/schools/baylor/men/1952-schedule.html Exact institutional retrospective: https://goshockers.com/news/2018/11/30/mens-basketball-shockers-host-baylor-saturday-night.aspx . Existing target Henrion relationship spans exact game date.

### 25. DISCREPANCY-WICH-1952-53-025-SCORE

- Category: discrepancy
- Matchup: houston vs wichita-state
- Date: 1953-02-25
- Field: score
- Source value: `75-68`
- Canonical value: `75-62`
- Evidence: houston 1953-02-25: 75-62
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Wichita and secondary series Houston 75-68. https://goshockers.com/sports/mens-basketball/opponent-history/houston/269 ; https://mcubed.net/ncaab/series/wichita/houston.shtml

### 26. DISCREPANCY-WICH-1953-54-027-SCORE

- Category: discrepancy
- Matchup: houston vs wichita-state
- Date: 1954-02-22
- Field: score
- Source value: `80-86`
- Canonical value: `81-86`
- Evidence: houston 1954-02-22: 81-86
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Houston and secondary 86-81 vs Wichita 86-80; retain conflict. https://mcubed.net/ncaab/series/wichita/houston.shtml Preserve unresolved reciprocal disagreement and retain canonical value provisionally; do not treat source preference as historical certainty.

### 27. DISCREPANCY-WICH-1954-55-010-OVERTIME_PERIODS

- Category: discrepancy
- Matchup: houston vs wichita-state
- Date: 1955-01-08
- Field: overtime_periods
- Source value: `0`
- Canonical value: `1`
- Evidence: houston 1955-01-08: 1
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Houston HOU-R-00109 explicitly OT; Houston historical overtime list corroborates; Wichita lacks marker. https://uhcougars.com/documents/download/2019/10/2/MBB_141_184.pdf#page=41

### 28. DISCREPANCY-WICH-1956-57-005-OVERTIME_PERIODS

- Category: discrepancy
- Matchup: wichita-state vs xavier
- Date: 1956-12-13
- Field: overtime_periods
- Source value: `0`
- Canonical value: `2`
- Evidence: xavier 1956-12-13: 2
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Xavier XAV-STG1-00653 literal 2OT vs Wichita no marker.

### 29. DISCREPANCY-WICH-1956-57-025-OVERTIME_PERIODS

- Category: discrepancy
- Matchup: oklahoma-state vs wichita-state
- Date: 1957-03-02
- Field: overtime_periods
- Source value: `1`
- Canonical value: `0`
- Evidence: oklahoma-state 1957-03-02: 0
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Wichita literal OT, secondary series confirms; reciprocal omits. https://mcubed.net/ncaab/series/wichita/okst.shtml

### 30. DISCREPANCY-WICH-1957-58-003-SITE_TYPE

- Category: discrepancy
- Matchup: st-bonaventure vs wichita-state
- Dates: source 1957-12-07; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: st-bonaventure [unknown]: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Target institutional history and Sports Reference both support St. Bonaventure home, not Buffalo neutral. Secondary source identifies Butler Memorial Gym; retain building as disputed until exact registered identity and adequate source support are confirmed. Do not carry Buffalo Memorial Auditorium into a different locality. https://goshockers.com/sports/mens-basketball/opponent-history/st-bonaventure-university/2376 ; https://www.sports-reference.com/cbb/schools/st-bonaventure/men/1958-schedule.html Both target series and secondary schedule support road locality. Butler Memorial Gym is secondary-only and contradicted by reciprocal building, so no building asserted.

### 31. DISCREPANCY-WICH-1957-58-005-SITE_TYPE

- Category: discrepancy
- Matchup: iowa vs wichita-state
- Date: 1957-12-16
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: iowa 1957-12-16: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Iowa IOWARAW-00990 literal 'atWichita State' contradicts its curated HOME and Iowa Field House; Wichita home Charles Koch Arena. Propose exact site and venue change, not just H/A/N.

### 32. DISCREPANCY-WICH-1957-58-016-SCORE

- Category: discrepancy
- Matchup: saint-louis vs wichita-state
- Date: 1958-01-30
- Field: score
- Source value: `81-73`
- Canonical value: `80-73`
- Evidence: saint-louis 1958-01-30: 80-73
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Wichita season and series 81-73; reciprocal conflict remains. https://goshockers.com/sports/mens-basketball/schedule/1957-58?grid=true Preserve unresolved reciprocal disagreement and retain canonical value provisionally; do not treat source preference as historical certainty.

### 33. DISCREPANCY-WICH-1957-58-023-SCORE

- Category: discrepancy
- Matchup: houston vs wichita-state
- Date: 1958-02-24
- Field: score
- Source value: `65-82`
- Canonical value: `65-70`
- Evidence: houston 1958-02-24: 65-70
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Wichita series and schedule 82-65; Houston and secondary 70-65. Preference only, unresolved. https://goshockers.com/sports/mens-basketball/schedule/1957-58 ; https://mcubed.net/ncaab/series/wichita/houston.shtml Preserve unresolved reciprocal disagreement and retain canonical value provisionally; do not treat source preference as historical certainty.

### 34. DISCREPANCY-WICH-1960-61-019-SCORE

- Category: discrepancy
- Matchup: north-texas vs wichita-state
- Date: 1961-02-02
- Field: score
- Source value: `58-105`
- Canonical value: `58-104`
- Evidence: north-texas 1961-02-02: 58-104
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Detailed retrospective of Gene Wiley 20-20 game explicitly 105-58. https://goshockers.com/news/2021/12/17/mens-basketball-shockers-welcome-new-and-old-rival-north-texas.aspx

### 35. DISCREPANCY-WICH-1961-62-010-OVERTIME_PERIODS

- Category: discrepancy
- Matchup: texas-a-m vs wichita-state
- Date: 1961-12-27
- Field: overtime_periods
- Source value: `1`
- Canonical value: `0`
- Evidence: texas-a-m 1961-12-27: 0
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Wichita literal OT; TAMRAW-01005 no OT notation.

### 36. DISCREPANCY-WICH-1962-63-002-OVERTIME_PERIODS

- Category: discrepancy
- Matchup: colorado vs wichita-state
- Date: 1962-12-03
- Field: overtime_periods
- Source value: `1`
- Canonical value: `0`
- Evidence: colorado 1962-12-03: 0
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Wichita literal OT; COL-S1-000874 no OT notation.

### 37. DISCREPANCY-WICH-1962-63-006-OVERTIME_PERIODS

- Category: discrepancy
- Matchup: byu vs wichita-state
- Date: 1962-12-15
- Field: overtime_periods
- Source value: `2`
- Canonical value: `1`
- Evidence: byu 1962-12-15: 1
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Wichita explicit 2OT, BYURAW-01197 generic OT; prefer specific positive evidence, retain count conflict.

### 38. DISCREPANCY-WICH-1963-64-029-SITE_TYPE

- Category: discrepancy
- Matchup: kansas-state vs wichita-state
- Date: 1964-03-14
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `NEUTRAL`
- Evidence: kansas-state 1964-03-14: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Recommend frozen actual home-floor classification, not automatic neutral merely because NCAA regional. Institutional facility history specifically identifies 1964 and 1981 as years Wichita State played NCAA games on its home floor. Physical venue agrees; retain reciprocal nominal neutral evidence. Verify project convention and permanent patch behavior before map. https://goshockers.com/sports/2015/4/29/Charles_Koch_Arena_Facility.aspx?path=athletics ; https://www.wichita.edu/about/wsunews/news/2025/03-march/ncaa_7.php

### 39. DISCREPANCY-WICH-1964-65-008-SITE_TYPE

- Category: discrepancy
- Matchup: villanova vs wichita-state
- Date: 1964-12-28
- Field: site_type
- Source value: `NEUTRAL`
- Canonical value: `UNKNOWN`
- Evidence: villanova 1964-12-28: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Villanova VIL-S1-00971 unknown; Wichita explicit vs tournament notation, Philadelphia PA; building remains unresolved.

### 40. DISCREPANCY-WICH-1964-65-015-OVERTIME_PERIODS

- Category: discrepancy
- Matchup: loyola-chicago vs wichita-state
- Date: 1965-01-29
- Field: overtime_periods
- Source value: `1`
- Canonical value: `0`
- Evidence: loyola-chicago 1965-01-29: 0
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Wichita literal OT; LOY-STG1-00944 raw score asterisk, normalized zero.

### 41. DISCREPANCY-WICH-1964-65-015-SITE_TYPE

- Category: discrepancy
- Matchup: loyola-chicago vs wichita-state
- Date: 1965-01-29
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: loyola-chicago 1965-01-29: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Loyola LOY-STG1-00944 unknown; Wichita literal at Chicago, exact opponent venue not established.

### 42. DISCREPANCY-WICH-1964-65-017-SCORE

- Category: discrepancy
- Matchup: saint-louis vs wichita-state
- Date: 1965-02-06
- Field: score
- Source value: `64-70`
- Canonical value: `64-72`
- Evidence: saint-louis 1965-02-06: 64-72
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Secondary series supports 70-64. https://mcubed.net/ncaab/series/wichita/stlouis.shtml

### 43. DISCREPANCY-WICH-1965-66-006-SCORE

- Category: discrepancy
- Matchup: marquette vs wichita-state
- Date: 1965-12-22
- Field: score
- Source value: `95-75`
- Canonical value: `95-76`
- Evidence: marquette 1965-12-22: 95-76
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Marquette 95-76 vs Wichita 95-75; no decisive confirmation. https://goshockers.com/sports/mens-basketball/opponent-history/marquette/170 Preserve unresolved reciprocal disagreement and retain canonical value provisionally; do not treat source preference as historical certainty.

### 44. DISCREPANCY-WICH-1965-66-009-GAME_DATE

- Category: discrepancy
- Matchup: rhode-island vs wichita-state
- Dates: source 1965-12-30; canonical 1965-12-29
- Field: game_date
- Source value: `1965-12-30`
- Canonical value: `1965-12-29`
- Evidence: rhode-island 1965-12-29: 1965-12-29
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Dec 30 supported by tournament sequence; Wichita played Virginia Tech Dec 29. https://www.sports-reference.com/cbb/schools/wichita-state/men/1966-schedule.html ; https://mcubed.net/ncaab/series/wichita/ri.shtml

### 45. DISCREPANCY-WICH-1965-66-013-SCORE

- Category: discrepancy
- Matchup: tulsa vs wichita-state
- Date: 1966-01-29
- Field: score
- Source value: `79-87`
- Canonical value: `72-87`
- Evidence: tulsa 1966-01-29: 72-87
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Wichita series 87-79 vs Tulsa 87-72. Preference only. https://goshockers.com/sports/mens-basketball/opponent-history/tulsa/20 Preserve unresolved reciprocal disagreement and retain canonical value provisionally; do not treat source preference as historical certainty.

### 46. DISCREPANCY-WICH-1965-66-021-SCORE

- Category: discrepancy
- Matchup: loyola-chicago vs wichita-state
- Date: 1966-02-19
- Field: score
- Source value: `94-77`
- Canonical value: `94-76`
- Evidence: loyola-chicago 1966-02-19: 94-76
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Sports Reference and secondary series 94-77. https://www.sports-reference.com/cbb/schools/wichita-state/men/1966-schedule.html ; https://mcubed.net/ncaab/series/wichita/loyolail.shtml

### 47. DISCREPANCY-WICH-1966-67-020-SCORE

- Category: discrepancy
- Matchup: louisville vs wichita-state
- Date: 1967-02-11
- Field: score
- Source value: `90-69`
- Canonical value: `90-68`
- Evidence: louisville 1967-02-11: 90-68
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Wichita and secondary series 90-69. https://goshockers.com/sports/mens-basketball/opponent-history/louisville/109 ; https://mcubed.net/ncaab/series/wichita/louisvil.shtml

### 48. DISCREPANCY-WICH-1966-67-022-SITE_TYPE

- Category: discrepancy
- Matchup: loyola-chicago vs wichita-state
- Date: 1967-02-18
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: loyola-chicago 1967-02-18: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Loyola LOY-STG1-01000 unknown; Wichita literal at Chicago.

### 49. IDENTITY-WICH-1967-68-014

- Category: identity
- Matchup: wichita-state vs tulsa
- Dates: source 1968-01-27; canonical 1968-01-20;1968-03-09
- Field: game_identity
- Source value: `date=1968-01-27; score=86-78`
- Canonical value: `CBBG-0233863;CBBG-0233869`
- Evidence: CBBG-0233863 1967-1968 1968-01-20 78-86 sources=tulsa; CBBG-0233869 1967-1968 1968-03-09 81-85 sources=tulsa
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0233863`
- Basis: Same opponent, season, winner and exact reciprocal score; distinct other season games and fixed-match cardinality preserved. Date discrepancy adjudicated separately. CBBG-0233863 1967-1968 1968-01-20 78-86 sources=tulsa; CBBG-0233869 1967-1968 1968-03-09 81-85 sources=tulsa

### 50. CONDITIONAL-DISCREPANCY-WICH-1967-68-014-CBBG-0233863-GAME_DATE

- Category: discrepancy
- Matchup: tulsa vs wichita-state
- Dates: source 1968-01-27; canonical 1968-01-20
- Field: game_date
- Source value: `1968-01-27`
- Canonical value: `1968-01-20`
- Evidence: tulsa 1968-01-20: 1968-01-20
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Target schedule and independent series confirm. https://goshockers.com/sports/mens-basketball/schedule/1967-68?grid=true ; https://mcubed.net/ncaab/series/wichita/tulsa.shtml
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0233863`

### 51. CONDITIONAL-DISCREPANCY-WICH-1967-68-014-CBBG-0233869-GAME_DATE

- Category: conditional_discrepancy
- Matchup: tulsa vs wichita-state
- Dates: source 1968-01-27; canonical 1968-03-09
- Field: game_date
- Source value: `1968-01-27`
- Canonical value: `1968-03-09`
- Evidence: tulsa 1968-03-09: 1968-03-09
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0233863
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0233869`

### 52. CONDITIONAL-DISCREPANCY-WICH-1967-68-014-CBBG-0233869-SCORE

- Category: conditional_discrepancy
- Matchup: tulsa vs wichita-state
- Dates: source 1968-01-27; canonical 1968-03-09
- Field: score
- Source value: `78-86`
- Canonical value: `81-85`
- Evidence: tulsa 1968-03-09: 81-85
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0233863
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0233869`

### 53. CONDITIONAL-DISCREPANCY-WICH-1967-68-014-CBBG-0233869-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: tulsa vs wichita-state
- Dates: source 1968-01-27; canonical 1968-03-09
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: tulsa 1968-03-09: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0233863
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0233869`

### 54. DISCREPANCY-WICH-1967-68-024-SCORE

- Category: discrepancy
- Matchup: loyola-chicago vs wichita-state
- Date: 1968-02-26
- Field: score
- Source value: `88-95`
- Canonical value: `92-95`
- Evidence: loyola-chicago 1968-02-26: 92-95
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Loyola and secondary series 95-92 vs Wichita 95-88; preserve conflict. https://goshockers.com/sports/mens-basketball/schedule/1967-68?grid=true ; https://mcubed.net/ncaab/series/wichita/loyolail.shtml Preserve unresolved reciprocal disagreement and retain canonical value provisionally; do not treat source preference as historical certainty.

### 55. DISCREPANCY-WICH-1968-69-004-SITE_TYPE

- Category: discrepancy
- Matchup: iowa vs wichita-state
- Date: 1968-12-12
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: iowa 1968-12-12: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Iowa IOWARAW-01250 literal at Wichita State contradicts its curated Iowa HOME; Wichita home Charles Koch Arena. Exact venue/location patch needed.

### 56. DISCREPANCY-WICH-1969-70-007-SITE_TYPE

- Category: discrepancy
- Matchup: saint-louis vs wichita-state
- Date: 1969-12-16
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: saint-louis 1969-12-16: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Prefer Wichita home classification and Charles Koch (Henry Levitt) Arena: target series and independent schedule both identify Wichita, while SLU lists both meetings home. Target 2024 game notes name exact arena. Preserve reciprocal disagreement; not absolute certainty. https://goshockers.com/sports/mens-basketball/opponent-history/saint-louis/16 ; https://www.sports-reference.com/cbb/schools/wichita-state/men/1970-schedule.html ; https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/wichita.sidearmsports.com/documents/2024/11/20/5_Saint_Louis.pdf#page=5 ; https://slubillikens.com/sports/mens-basketball/opponent-history/wichita-state-university/513

### 57. DISCREPANCY-WICH-1971-72-003-SCORE

- Category: discrepancy
- Matchup: smu vs wichita-state
- Date: 1971-12-10
- Field: score
- Source value: `69-91`
- Canonical value: `79-91`
- Evidence: smu 1971-12-10: 79-91
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Wichita series and schedule 91-69 vs SMU 91-79; preference only. https://goshockers.com/sports/mens-basketball/schedule/1971-72?grid=true Preserve unresolved reciprocal disagreement and retain canonical value provisionally; do not treat source preference as historical certainty.

### 58. IDENTITY-WICH-1971-72-020

- Category: identity
- Matchup: wichita-state vs loyola-chicago
- Dates: source 1972-02-12; canonical 1972-01-10;1972-02-15
- Field: game_identity
- Source value: `date=1972-02-12; score=88-64`
- Canonical value: `CBBG-0185420;CBBG-0185424`
- Evidence: CBBG-0185420 1971-1972 1972-01-10 57-71 sources=loyola-chicago; CBBG-0185424 1971-1972 1972-02-15 64-88 sources=loyola-chicago
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0185424`
- Basis: Same opponent, season, winner and exact reciprocal score; distinct other season games and fixed-match cardinality preserved. Date discrepancy adjudicated separately. CBBG-0185420 1971-1972 1972-01-10 57-71 sources=loyola-chicago; CBBG-0185424 1971-1972 1972-02-15 64-88 sources=loyola-chicago

### 59. CONDITIONAL-DISCREPANCY-WICH-1971-72-020-CBBG-0185420-GAME_DATE

- Category: conditional_discrepancy
- Matchup: loyola-chicago vs wichita-state
- Dates: source 1972-02-12; canonical 1972-01-10
- Field: game_date
- Source value: `1972-02-12`
- Canonical value: `1972-01-10`
- Evidence: loyola-chicago 1972-01-10: 1972-01-10
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0185424
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0185420`

### 60. CONDITIONAL-DISCREPANCY-WICH-1971-72-020-CBBG-0185420-SCORE

- Category: conditional_discrepancy
- Matchup: loyola-chicago vs wichita-state
- Dates: source 1972-02-12; canonical 1972-01-10
- Field: score
- Source value: `64-88`
- Canonical value: `57-71`
- Evidence: loyola-chicago 1972-01-10: 57-71
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0185424
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0185420`

### 61. CONDITIONAL-DISCREPANCY-WICH-1971-72-020-CBBG-0185420-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: loyola-chicago vs wichita-state
- Dates: source 1972-02-12; canonical 1972-01-10
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: loyola-chicago 1972-01-10: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0185424
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0185420`

### 62. CONDITIONAL-DISCREPANCY-WICH-1971-72-020-CBBG-0185424-GAME_DATE

- Category: discrepancy
- Matchup: loyola-chicago vs wichita-state
- Dates: source 1972-02-12; canonical 1972-02-15
- Field: game_date
- Source value: `1972-02-12`
- Canonical value: `1972-02-15`
- Evidence: loyola-chicago 1972-02-15: 1972-02-15
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Target schedule and independent season results confirm. https://goshockers.com/sports/mens-basketball/schedule/1971-72?grid=true ; https://www.sports-reference.com/cbb/schools/wichita-state/men/1972-schedule.html
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0185424`

### 63. DISCREPANCY-WICH-1972-73-010-SCORE

- Category: discrepancy
- Matchup: north-texas vs wichita-state
- Date: 1973-01-11
- Field: score
- Source value: `69-72`
- Canonical value: `69-73`
- Evidence: north-texas 1973-01-11: 69-73
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Wichita and secondary series 72-69. https://goshockers.com/sports/mens-basketball/opponent-history/north-texas/125 ; https://www.mcubed.net/ncaab/series/wichita/nt.shtml

### 64. DISCREPANCY-WICH-1972-73-011-OVERTIME_PERIODS

- Category: discrepancy
- Matchup: louisville vs wichita-state
- Date: 1973-01-13
- Field: overtime_periods
- Source value: `2`
- Canonical value: `0`
- Evidence: louisville 1973-01-13: 0
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Both Wichita and Louisville LOU-STG1-001219 literal 2 OT, reciprocal normalized zero.

### 65. DISCREPANCY-WICH-1972-73-023-OVERTIME_PERIODS

- Category: discrepancy
- Matchup: loyola-chicago vs wichita-state
- Date: 1973-02-24
- Field: overtime_periods
- Source value: `1`
- Canonical value: `0`
- Evidence: loyola-chicago 1973-02-24: 0
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Wichita explicit OT; LOY-STG1-01142 omits.

### 66. DISCREPANCY-WICH-1972-73-023-SITE_TYPE

- Category: discrepancy
- Matchup: loyola-chicago vs wichita-state
- Date: 1973-02-24
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: loyola-chicago 1973-02-24: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Loyola LOY-STG1-01142 unknown; Wichita literal at Chicago.

### 67. DISCREPANCY-WICH-1975-76-015-SCORE

- Category: discrepancy
- Matchup: louisville vs wichita-state
- Date: 1976-01-19
- Field: score
- Source value: `62-52`
- Canonical value: `56-52`
- Evidence: louisville 1976-01-19: 56-52
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Louisville 56-52 corroborated by Sports Reference vs Wichita 62-52; retain conflict. https://www.sports-reference.com/cbb/schools/wichita-state/men/1976-schedule.html Preserve unresolved reciprocal disagreement and retain canonical value provisionally; do not treat source preference as historical certainty.

### 68. DISCREPANCY-WICH-1975-76-016-OVERTIME_PERIODS

- Category: discrepancy
- Matchup: cincinnati vs wichita-state
- Date: 1976-01-26
- Field: overtime_periods
- Source value: `1`
- Canonical value: `0`
- Evidence: cincinnati 1976-01-26: 0
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Wichita explicit OT; CIN-STG1-01448 omits.

### 69. DISCREPANCY-WICH-1975-76-025-OVERTIME_PERIODS

- Category: discrepancy
- Matchup: louisville vs wichita-state
- Date: 1976-02-28
- Field: overtime_periods
- Source value: `0`
- Canonical value: `1`
- Evidence: louisville 1976-02-28: 1
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Louisville LOU-STG1-001320 explicit OT; Wichita omits.

### 70. DISCREPANCY-WICH-1978-79-003-SITE_TYPE

- Category: discrepancy
- Matchup: san-jose-state vs wichita-state
- Date: 1978-12-02
- Field: site_type
- Source value: `NEUTRAL`
- Canonical value: `TEAM_B_HOME`
- Evidence: san-jose-state 1978-12-02: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Freeze Stage 6 expressly retains Wichita neutral Tempe AZ against San Jose State SJSU-1978-79-004 reciprocal away. Preserve genuine building uncertainty, do not reopen accepted conclusion.

### 71. IDENTITY-WICH-1978-79-004

- Category: identity
- Matchup: wichita-state vs depaul
- Dates: source 1978-12-09; canonical 1978-12-13
- Field: game_identity
- Source value: `date=1978-12-09; score=95-92`
- Canonical value: `CBBG-0090627`
- Evidence: CBBG-0090627 1978-1979 1978-12-13 92-95 sources=depaul
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0090627`
- Basis: Same opponent, season, winner and exact reciprocal score; distinct other season games and fixed-match cardinality preserved. Date discrepancy adjudicated separately. CBBG-0090627 1978-1979 1978-12-13 92-95 sources=depaul

### 72. CONDITIONAL-DISCREPANCY-WICH-1978-79-004-CBBG-0090627-GAME_DATE

- Category: discrepancy
- Matchup: depaul vs wichita-state
- Dates: source 1978-12-09; canonical 1978-12-13
- Field: game_date
- Source value: `1978-12-09`
- Canonical value: `1978-12-13`
- Evidence: depaul 1978-12-13: 1978-12-13
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Target series and reciprocal independent series agree. https://goshockers.com/sports/mens-basketball/opponent-history/depaul/47 ; https://mcubed.net/ncaab/series/depaul/wichita.shtml
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0090627`

### 73. DISCREPANCY-WICH-1978-79-011-OVERTIME_PERIODS

- Category: discrepancy
- Matchup: creighton vs wichita-state
- Date: 1979-01-04
- Field: overtime_periods
- Source value: `1`
- Canonical value: `0`
- Evidence: creighton 1979-01-04: 0
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Wichita and independent series explicit OT; CREIGHTON-STG1-01345 omits. https://mcubed.net/ncaab/yearly/wichita/1979.shtml

### 74. DISCREPANCY-WICH-1978-79-013-GAME_DATE

- Category: discrepancy
- Matchup: unlv vs wichita-state
- Dates: source 1979-01-09; canonical 1979-01-10
- Field: game_date
- Source value: `1979-01-09`
- Canonical value: `1979-01-10`
- Evidence: unlv 1979-01-10: 1979-01-10
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Wichita Jan 9 vs UNLV and secondary Jan 10; retain canonical provisionally. https://goshockers.com/sports/mens-basketball/opponent-history/unlv/83 ; https://mcubed.net/ncaab/yearly/unlv/1979.shtml Preserve unresolved reciprocal disagreement and retain canonical value provisionally; do not treat source preference as historical certainty.

### 75. DISCREPANCY-WICH-1979-80-005-SITE_TYPE

- Category: discrepancy
- Matchup: iowa vs wichita-state
- Date: 1979-12-11
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: iowa 1979-12-11: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Iowa IOWARAW-01533 literal at Wichita State contradicts Iowa curated HOME; Wichita home Charles Koch Arena. Exact venue/location patch needed.

### 76. DISCREPANCY-WICH-1980-81-024-GAME_DATE

- Category: discrepancy
- Matchup: creighton vs wichita-state
- Dates: source 1981-02-22; canonical 1981-02-21
- Field: game_date
- Source value: `1981-02-22`
- Canonical value: `1981-02-21`
- Evidence: creighton 1981-02-21: 1981-02-21
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Wichita schedule and near-contemporary 1981-82 guide game totals support Feb 22; Creighton Feb 21. PDF indexed excerpt only. https://goshockers.com/sports/mens-basketball/schedule/1980-81?grid=true ; https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/wichita.sidearmsports.com/documents/2018/4/11/MBB_Guide_1981_82.pdf#page=38

### 77. DISCREPANCY-WICH-1980-81-031-SITE_TYPE

- Category: discrepancy
- Matchup: iowa vs wichita-state
- Date: 1981-03-15
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `NEUTRAL`
- Evidence: iowa 1981-03-15: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Recommend frozen actual home floor classification, as with 1964 regional. Official university/arena history explicitly describes Wichita State playing in its home arena in 1981. Same physical venue, reciprocal nominal neutral retained; verify project convention before map. https://goshockers.com/sports/2015/4/29/Charles_Koch_Arena_Facility.aspx?path=athletics ; https://www.wichita.edu/about/wsunews/news/2025/03-march/ncaa_7.php

### 78. DISCREPANCY-WICH-1984-85-012-SITE_TYPE

- Category: discrepancy
- Matchup: kansas vs wichita-state
- Date: 1985-01-05
- Field: site_type
- Source value: `NEUTRAL`
- Canonical value: `TEAM_A_HOME`
- Evidence: kansas 1985-01-05: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Wichita official schedule explicitly neutral Kansas City MO; reciprocal Kansas home representation conflicts. Check KU exact series before final map. https://goshockers.com/sports/mens-basketball/schedule/1984-85?grid=true

### 79. DISCREPANCY-WICH-1984-85-017-SCORE

- Category: discrepancy
- Matchup: creighton vs wichita-state
- Date: 1985-01-23
- Field: score
- Source value: `81-82`
- Canonical value: `82-91`
- Evidence: creighton 1985-01-23: 82-91
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Wichita 82-81 corroborated by near-contemporary individual scoring table indexed excerpt and secondary series; check winner orientation in map. https://goshockers.com/sports/mens-basketball/schedule/1984-85?grid=true ; https://mcubed.net/ncaab/series/wichita/creighto.shtml

### 80. IDENTITY-WICH-1985-86-002

- Category: identity
- Matchup: wichita-state vs fresno-state
- Dates: source 1985-12-01; canonical 1985-12-03
- Field: game_identity
- Source value: `date=1985-12-01; score=51-61`
- Canonical value: `CBBG-0179504`
- Evidence: CBBG-0179504 1985-1986 1985-12-03 61-51 sources=fresno-state
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0179504`
- Basis: Same opponent, season, winner and exact reciprocal score; distinct other season games and fixed-match cardinality preserved. Date discrepancy adjudicated separately. CBBG-0179504 1985-1986 1985-12-03 61-51 sources=fresno-state

### 81. CONDITIONAL-DISCREPANCY-WICH-1985-86-002-CBBG-0179504-GAME_DATE

- Category: discrepancy
- Matchup: fresno-state vs wichita-state
- Dates: source 1985-12-01; canonical 1985-12-03
- Field: game_date
- Source value: `1985-12-01`
- Canonical value: `1985-12-03`
- Evidence: fresno-state 1985-12-03: 1985-12-03
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Fresno game center and Wichita contemporaneous preseason schedule agree December 3. Secondary score 81-71 conflicts with both frozen 61-51 assertions; score not changed, note residual for review. PDF search excerpt available, page render inaccessible. https://gobulldogs.com/game-center/16692 ; https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/wichita.sidearmsports.com/documents/2018/5/2/MBB_Guide_1985_86.pdf#page=2 ; https://www.sports-reference.com/cbb/schools/wichita-state/men/1986-schedule.html
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0179504`

### 82. DISCREPANCY-WICH-1985-86-027-OVERTIME_PERIODS

- Category: discrepancy
- Matchup: creighton vs wichita-state
- Date: 1986-03-01
- Field: overtime_periods
- Source value: `2`
- Canonical value: `0`
- Evidence: creighton 1986-03-01: 0
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Wichita 2OT; CREIGHTON-STG1-01564 literal (2) consistent with multiple OT, normalized zero.

### 83. DISCREPANCY-WICH-1993-94-024-SCORE

- Category: discrepancy
- Matchup: tulsa vs wichita-state
- Date: 1994-02-23
- Field: score
- Source value: `89-52`
- Canonical value: `89-51`
- Evidence: tulsa 1994-02-23: 89-51
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Wichita series 89-52 vs Tulsa 89-51; preference only. https://goshockers.com/sports/mens-basketball/opponent-history/tulsa/20 Preserve unresolved reciprocal disagreement and retain canonical value provisionally; do not treat source preference as historical certainty.

### 84. IDENTITY-WICH-1999-00-006

- Category: identity
- Matchup: wichita-state vs washington
- Dates: source 1999-12-12; canonical 1999-12-17
- Field: game_identity
- Source value: `date=1999-12-12; score=47-61`
- Canonical value: `CBBG-0079836`
- Evidence: CBBG-0079836 1999-2000 1999-12-17 61-47 sources=washington
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0079836`
- Basis: Same opponent, season, winner and exact reciprocal score; distinct other season games and fixed-match cardinality preserved. Date discrepancy adjudicated separately. CBBG-0079836 1999-2000 1999-12-17 61-47 sources=washington

### 85. CONDITIONAL-DISCREPANCY-WICH-1999-00-006-CBBG-0079836-GAME_DATE

- Category: discrepancy
- Matchup: washington vs wichita-state
- Dates: source 1999-12-12; canonical 1999-12-17
- Field: game_date
- Source value: `1999-12-12`
- Canonical value: `1999-12-17`
- Evidence: washington 1999-12-17: 1999-12-17
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Washington contemporary game/season record establishes December 17. https://gohuskies.com/game-center/115 ; https://gohuskies.com/sports/2000/6/2/208006653
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0079836`

### 86. DISCREPANCY-WICH-2003-04-003-GAME_DATE

- Category: discrepancy
- Matchup: boston-college vs wichita-state
- Dates: source 2003-11-23; canonical 2003-11-24
- Field: game_date
- Source value: `2003-11-23`
- Canonical value: `2003-11-24`
- Evidence: boston-college 2003-11-24: 2003-11-24
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: BC Nov 23 semifinal recap announces next game; Nov 24 championship recap; Wichita season stats Nov 24 and prior Wichita box says Monday championship. https://bceagles.com/news/2003/11/23/Men_s_Basketball_Wins_Advances_to_Paradise_Jam_Title_Game ; https://bceagles.com/news/2003/11/24/Men_s_Basketball_Wins_Paradise_Jam_Title ; https://goshockers.com/sports/mens-basketball/stats/2003-04/hampton/boxscore/8476 ; https://goshockers.com/sports/mens-basketball/stats/2003-04

### 87. DISCREPANCY-WICH-2004-05-023-SCORE

- Category: discrepancy
- Matchup: creighton vs wichita-state
- Date: 2005-02-16
- Field: score
- Source value: `68-62`
- Canonical value: `82-68`
- Evidence: creighton 2005-02-16: 82-68
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Wichita official box confirms Creighton 82-68. https://goshockers.com/sports/mens-basketball/stats/2004-05/creighton/boxscore/8529 ; https://goshockers.com/sports/mens-basketball/opponent-history/creighton/42

### 88. DISCREPANCY-WICH-2005-06-009-SITE_TYPE

- Category: discrepancy
- Matchup: michigan-state vs wichita-state
- Date: 2005-12-10
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: michigan-state 2005-12-10: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: CORRECTION to working draft: MSU contemporaneous game preview explicitly classifies this as neutral, despite promotional hosting language; exact physical site The Palace of Auburn Hills. https://msuspartans.com/news/2005/12/9/men_s_basketball_heads_to_the_palace_of_auburn_hills ; https://msuspartans.com/news/2005/12/10/Michigan_State_83_Wichita_State_64 . Preserve literal target at marker.

### 89. DISCREPANCY-WICH-2006-07-007-SITE_TYPE

- Category: discrepancy
- Matchup: wichita-state vs wyoming
- Date: 2006-12-09
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `NEUTRAL`
- Evidence: wyoming 2006-12-09: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Recommend Wyoming designated home off campus; Wichita series lists away Casper, Wyoming contemporary box explicitly labels Wyoming HOME, Wyoming Shoot-Out doubleheader. Retain Casper Events Center venue and Wyoming neutral record as competing evidence. https://goshockers.com/sports/mens-basketball/opponent-history/wyoming/208 ; https://gowyo.com/story.aspx?file_date=6-29-2016&filename=5773fce6e4b0bdd131ac45a4_131478124891671958 ; https://goshockers.com/sports/mens-basketball/stats/2006-07/wyoming/boxscore/779

### 90. IDENTITY-WICH-2009-10-011

- Category: identity
- Matchup: wichita-state vs texas-tech
- Dates: source 2009-12-19; canonical 2009-12-10
- Field: game_identity
- Source value: `date=2009-12-19; score=85-83`
- Canonical value: `CBBG-0098669`
- Evidence: CBBG-0098669 2009-2010 2009-12-10 83-85 sources=texas-tech
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0098669`
- Basis: Same opponent, season, winner and exact reciprocal score; distinct other season games and fixed-match cardinality preserved. Date discrepancy adjudicated separately. CBBG-0098669 2009-2010 2009-12-10 83-85 sources=texas-tech

### 91. CONDITIONAL-DISCREPANCY-WICH-2009-10-011-CBBG-0098669-GAME_DATE

- Category: discrepancy
- Matchup: texas-tech vs wichita-state
- Dates: source 2009-12-19; canonical 2009-12-10
- Field: game_date
- Source value: `2009-12-19`
- Canonical value: `2009-12-10`
- Evidence: texas-tech 2009-12-10: 2009-12-10
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Both contemporary game reports agree December 19. https://goshockers.com/news/2009/12/19/204860188.aspx ; https://texastech.com/news/2009/12/19/Red_Raiders_Edged_by_Shockers_85_83
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0098669`

### 92. DISCREPANCY-WICH-2011-12-003-SITE_TYPE

- Category: discrepancy
- Matchup: alabama vs wichita-state
- Date: 2011-11-18
- Field: site_type
- Source value: `NEUTRAL`
- Canonical value: `UNKNOWN`
- Evidence: alabama 2011-11-18: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Alabama ALARAW-02457 raw Neutral but curated UNKNOWN; Wichita explicit Puerto Rico Tip-Off San Juan, Coliseo de Puerto Rico.

### 93. DISCREPANCY-WICH-2020-21-013-OVERTIME_PERIODS

- Category: discrepancy
- Matchup: ucf vs wichita-state
- Date: 2021-01-30
- Field: overtime_periods
- Source value: `1`
- Canonical value: `0`
- Evidence: ucf 2021-01-30: 0
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Both contemporary institutional recaps explicitly OT; official box confirms one period. https://goshockers.com/news/2021/1/30/mens-basketball-shockers-outlast-knights.aspx ; https://ucfknights.com/news/2021/01/30/knights-unable-to-hold-on-in-overtime

### 94. DISCREPANCY-WICH-2023-24-013-SITE_TYPE

- Category: discrepancy
- Matchup: kansas vs wichita-state
- Date: 2023-12-30
- Field: site_type
- Source value: `NEUTRAL`
- Canonical value: `TEAM_A_HOME`
- Evidence: kansas 2023-12-30: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Both institutional schedules explicitly neutral at T-Mobile Center; Kansas frozen HOME classification is contradicted by its own current institutional schedule. https://kuathletics.com/sports/mens-basketball/schedule/text/2023-24 ; https://goshockers.com/sports/mens-basketball/schedule/2023-24?grid=true

### 95. CANONICAL-SITE-PATCH-CBBG-0090627

- Category: canonical_site_patch
- Matchup: depaul vs wichita-state
- Dates: source [unknown]; canonical 1978-12-13
- Field: site_metadata
- Source value: `[no target source row]`
- Canonical value: `{"site_city":"","site_state":"","site_type":"TEAM_B_HOME","venue_id":"","venue_key":""}`
- Evidence: Canonical target-HOME game is preserved only by reciprocal assertion(s) from depaul; documented target HOME chronology yields 2 candidate physical venue(s): Charles Koch Arena, Robertson Memorial Field House. An explicit owner-reviewed site patch is required rather than a chronology guess. This review applies only if no pending target identity is approved as a match to this canonical game.
- Recommended: `REVIEW_REQUIRED`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because target identity was matched to this canonical game: WICH-1978-79-004

### 96. CANONICAL-SITE-PATCH-CBBG-0233597

- Category: canonical_site_patch
- Matchup: tulsa vs wichita-state
- Dates: source [unknown]; canonical 1946-02-25
- Field: site_metadata
- Source value: `[no target source row]`
- Canonical value: `{"site_city":"","site_state":"","site_type":"TEAM_B_HOME","venue_id":"","venue_key":""}`
- Evidence: Canonical target-HOME game is preserved only by reciprocal assertion(s) from tulsa; documented target HOME chronology yields 2 candidate physical venue(s): Henrion Gymnasium, The Forum. An explicit owner-reviewed site patch is required rather than a chronology guess. This review applies only if no pending target identity is approved as a match to this canonical game.
- Recommended: `REVIEW_REQUIRED`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because target identity was matched to this canonical game: WICH-1945-46-018

### 97. ACCOMPLISHMENTS-WICHITA-STATE

- Category: accomplishments
- Matchup: wichita-state
- Date: [unknown]
- Field: program_accomplishments
- Source value: `{"best_finish_key":"FINAL_FOUR","best_finish_year":"2013","conference_regular_season_championships":"16","conference_tournament_championships":"4","final_four_appearances":"2","national_championships":"0","ncaa_tournament_appearances":"16"}`
- Canonical value: `{"best_finish_key":"FINAL_FOUR","best_finish_year":2013,"final_four_appearances":2,"national_championships":0,"ncaa_tournament_appearances":16}`
- Evidence: Canonical NCAA fields match; conference titles still require authoritative source verification.
- Recommended: `VERIFY_REFERENCE_VALUES`
- Decision: `APPLY_ACCOMPLISHMENT_PATCH`
- Basis: Complete-institutional policy retains top-level accomplishment semantics. Wichita official 12 D-I regular titles (11 MVC, one American), four MVC tournament titles, 2025-26 runner-up and no new regular title. https://goshockers.com/news/2021/11/5/the-roundhouse-rh-shockers-rise-to-top-of-mvc.aspx ; https://goshockers.com/news/2023/3/8/mens-basketball-aac-first-round-preview-tulsa-mar-9.aspx ; https://goshockers.com/news/2026/7/31/mens-basketball-wichita-state-signs-mills-to-contract-extension.aspx . NCAA fields match canonical.

### 98. PUBLICATION-WICHITA-STATE

- Category: publication
- Matchup: wichita-state
- Date: [unknown]
- Field: public_page_enabled
- Source value: `No`
- Canonical value: `Yes`
- Evidence: 3,005 publication-eligible source rows; 2,375 top-level source rows; 8 identity reviews; 65 definite and 21 conditional discrepancies.
- Recommended: `ENABLE_PUBLIC_PAGE`
- Decision: `ENABLE_PUBLIC_PAGE`
- Basis: Ordinary complete institutional publication of 3005 recognized games, 2375 top-level source rows, subject to Gate 1, all permanent validation, Preview, Gate 2 and Production proof. No early release.
