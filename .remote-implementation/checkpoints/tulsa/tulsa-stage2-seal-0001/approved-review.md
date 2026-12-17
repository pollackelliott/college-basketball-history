# tulsa onboarding review

Generated: 2026-12-17T20:21:41.326399+00:00
Input fingerprint: `6f9c0b2317a7f832c98cf38706bf4ac4e413bc3626fe9129b04042f2a07e6f14`
Approved plan: `75aca0fb790c8dcc5c78125a6da457b273904d5da862dd0c8310c5127978f146`

## Preflight summary

- Source rows: 2,832
- Publication-eligible rows: 2,832
- Top-level rows: 2,832
- Publication-excluded researched rows: 0
- Existing matches: 1,145
- New canonical games: 1,673
- Identity reviews: 14
- Safe enrichment fields: 2,493
- Discrepancies: 97
- Conditional discrepancies: 59
- Canonical-only site reviews: 1
- Affected existing public programs: air-force, alabama, arizona, arizona-state, arkansas, auburn, baylor, boise-state, boston-college, byu, chicago-state, cincinnati, clemson, colorado, colorado-state, creighton, dayton, duke, duquesne, florida, florida-state, fresno-state, george-washington, georgia, gonzaga, grand-canyon, hawai-i, houston, illinois, iowa, iowa-state, kansas, kansas-state, kentucky, la-salle, long-island-university, louisville, loyola-chicago, lsu, marquette, maryland, miami, michigan, michigan-state, minnesota, mississippi-state, missouri, nebraska, nevada, new-mexico, north-carolina, north-texas, northwestern, notre-dame, oklahoma, oklahoma-state, ole-miss, oregon, oregon-state, providence, purdue, rhode-island, rice, richmond, saint-joseph-s, saint-louis, san-diego-state, san-jose-state, smu, south-carolina, st-bonaventure, st-john-s, stanford, syracuse, tcu, tennessee, texas, texas-a-m, texas-state, texas-tech, ucf, ucla, uconn, unlv, usc, utah, utah-state, utep, utsa, vanderbilt, vcu, villanova, washington, west-virginia, wisconsin, wyoming, xavier

## Blockers

- None.

## Warnings

- None.

## Non-substantive site-gap provenance

- None.

## Owner decisions

### 1. IDENTITY-TULSA-S1-1908-003

- Category: identity
- Matchup: tulsa vs oklahoma-state
- Dates: source [unknown]; canonical 1909-02-20;1909-03-05
- Field: game_identity
- Source value: `date=[unknown]; score=31-24`
- Canonical value: `CBBG-0080485;CBBG-0080486`
- Evidence: CBBG-0080485 1908-1909 1909-02-20 19-25 sources=oklahoma-state; CBBG-0080486 1908-1909 1909-03-05 32-22 sources=oklahoma-state
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0080485`
- Basis: Both institutions list two 1908-09 games. TULSA-S1-1908-004 is already matched to the March 5 32-22 OSU win; remaining Tulsa win and OSU win/loss chronology align in outcome, but score and locality conflict: Tulsa 31-24 at Stillwater versus OSU 25-19 Tulsa win at Tulsa on Feb 20. Official OSU series confirms Feb 20 and Mar 5 (https://okstate.com/sports/mens-basketball/opponent-history/tulsa/18?path=mbball); Tulsa's older institutional guide also preserves the two-game season record. Recommend same game, not a third invented encounter; preserve both assertions. Identity not proven by exact score. Verified Oklahoma State online history explicitly lists Feb 20 1909 Tulsa 25-19 in Tulsa. This confirms competing assertion, not the proposed match or venue.

### 2. CONDITIONAL-DISCREPANCY-TULSA-S1-1908-003-CBBG-0080485-SCORE

- Category: discrepancy
- Matchup: oklahoma-state vs tulsa
- Dates: source [unknown]; canonical 1909-02-20
- Field: score
- Source value: `24-31`
- Canonical value: `19-25`
- Evidence: oklahoma-state 1909-02-20: 19-25
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: OSU official series records Tulsa 25-19 on Feb 20, 1909 at Tulsa; frozen Tulsa says 31-24 at Stillwater, unknown date. Same-game recommendation rests on two-game series accounting, not score agreement. Do not replace either score as historical truth. https://okstate.com/sports/mens-basketball/opponent-history/tulsa/18 Frozen row TULSA-S1-1908-003: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv. Competing census values 24-31 versus 19-25.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0080485`

### 3. CONDITIONAL-DISCREPANCY-TULSA-S1-1908-003-CBBG-0080485-SITE_TYPE

- Category: discrepancy
- Matchup: oklahoma-state vs tulsa
- Dates: source [unknown]; canonical 1909-02-20
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: oklahoma-state 1909-02-20: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Both institutions enumerate two meetings in 1908-09; proposed identity is low-confidence, not independently established. OSU official series explicitly Feb 20 1909 at Tulsa, 25-19 Tulsa win https://okstate.com/sports/mens-basketball/opponent-history/tulsa/18 ; Tulsa 2010-11 historical results and frozen row say undated 31-24 Tulsa win at Stillwater https://tulsahurricane.com/documents/download/2015/6/5/2010_bball.pdf#page=106 ; Mcubed compiles both Tulsa games as away https://mcubed.net/ncaab/yearly/tulsa/1909.shtml . OSU's preceding-season 31-24 Tulsa HOME win also raises possible copied score in Tulsa history. Bounded newspaper search did not establish location. Do not choose either host or infer a building merely to pass strict HOME gate. Propose explicit canonical UNKNOWN site, blank designated host/location/venue while preserving both literal source assertions. Subject to owner Gate 1 and permanent rehearsal; no historical mutation authorized.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0080485`

### 4. CONDITIONAL-DISCREPANCY-TULSA-S1-1908-003-CBBG-0080486-SCORE

- Category: conditional_discrepancy
- Matchup: oklahoma-state vs tulsa
- Dates: source [unknown]; canonical 1909-03-05
- Field: score
- Source value: `24-31`
- Canonical value: `32-22`
- Evidence: oklahoma-state 1909-03-05: 32-22
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0080485
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0080486`

### 5. CONDITIONAL-DISCREPANCY-TULSA-S1-1908-003-CBBG-0080486-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: oklahoma-state vs tulsa
- Dates: source [unknown]; canonical 1909-03-05
- Field: result_winner_team_key
- Source value: `tulsa`
- Canonical value: `oklahoma-state`
- Evidence: oklahoma-state 1909-03-05: oklahoma-state
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0080485
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0080486`

### 6. DISCREPANCY-TULSA-S1-1914-005-SCORE

- Category: discrepancy
- Matchup: oklahoma-state vs tulsa
- Date: 1915-02-06
- Field: score
- Source value: `29-41`
- Canonical value: `26-41`
- Evidence: oklahoma-state 1915-02-06: 26-41
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: OKSTRAW-00043 26-41 vs Tulsa 29-41 opponent-first; Feb 6, 1915 same game and winner. OSU official series supports existing side but not independently contemporary; retain competing score assertions. https://okstate.com/sports/mens-basketball/opponent-history/tulsa/18 Frozen row TULSA-S1-1914-005: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv. Competing census values 29-41 versus 26-41.

### 7. IDENTITY-TULSA-S1-1914-008

- Category: identity
- Matchup: tulsa vs oklahoma
- Dates: source 1915-02-19; canonical [unknown];[unknown];[unknown];[unknown]
- Field: game_identity
- Source value: `date=1915-02-19; score=23-47`
- Canonical value: `CBBG-0061393;CBBG-0061394;CBBG-0061398;CBBG-0061399`
- Evidence: CBBG-0061393 1914-1915 [unknown] 46-26 sources=oklahoma; CBBG-0061394 1914-1915 [unknown] 52-19 sources=oklahoma; CBBG-0061398 1914-1915 [unknown] 19-21 sources=oklahoma; CBBG-0061399 1914-1915 [unknown] 40-30 sources=oklahoma
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0061394`
- Basis: Remaining unclaimed OU 52-19 home record OKLRAW-00059; Tulsa 23-47 away Feb 19. Three other candidates already assigned to distinct games with matching reversed scores. Four-game season population agrees; score conflict remains.

### 8. CONDITIONAL-DISCREPANCY-TULSA-S1-1914-008-CBBG-0061393-SCORE

- Category: conditional_discrepancy
- Matchup: oklahoma vs tulsa
- Dates: source 1915-02-19; canonical [unknown]
- Field: score
- Source value: `47-23`
- Canonical value: `46-26`
- Evidence: oklahoma [unknown]: 46-26
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0061394
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0061393`

### 9. CONDITIONAL-DISCREPANCY-TULSA-S1-1914-008-CBBG-0061394-SCORE

- Category: discrepancy
- Matchup: oklahoma vs tulsa
- Dates: source 1915-02-19; canonical [unknown]
- Field: score
- Source value: `47-23`
- Canonical value: `52-19`
- Evidence: oklahoma [unknown]: 52-19
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Newly inspected Oklahoma 2008-09 official series p.91 explicitly records Norman W 47-23, same season and exact Tulsa frozen Feb 19 score. Three other canonical candidates already occupied; undated OKLRAW-00059 52-19 conflicts with Oklahoma's own separate series. https://soonersports.com/documents/download/2013/7/24/2008_09_mbb_guide_section5.pdf#page=15 . Recommend 47-23, preserve conflicting chronological evidence.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0061394`

### 10. CONDITIONAL-DISCREPANCY-TULSA-S1-1914-008-CBBG-0061398-SCORE

- Category: conditional_discrepancy
- Matchup: oklahoma vs tulsa
- Dates: source 1915-02-19; canonical [unknown]
- Field: score
- Source value: `47-23`
- Canonical value: `19-21`
- Evidence: oklahoma [unknown]: 19-21
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0061394
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0061398`

### 11. CONDITIONAL-DISCREPANCY-TULSA-S1-1914-008-CBBG-0061398-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: oklahoma vs tulsa
- Dates: source 1915-02-19; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: oklahoma [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0061394
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0061398`

### 12. CONDITIONAL-DISCREPANCY-TULSA-S1-1914-008-CBBG-0061398-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: oklahoma vs tulsa
- Dates: source 1915-02-19; canonical [unknown]
- Field: result_winner_team_key
- Source value: `oklahoma`
- Canonical value: `tulsa`
- Evidence: oklahoma [unknown]: tulsa
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0061394
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0061398`

### 13. CONDITIONAL-DISCREPANCY-TULSA-S1-1914-008-CBBG-0061399-SCORE

- Category: conditional_discrepancy
- Matchup: oklahoma vs tulsa
- Dates: source 1915-02-19; canonical [unknown]
- Field: score
- Source value: `47-23`
- Canonical value: `40-30`
- Evidence: oklahoma [unknown]: 40-30
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0061394
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0061399`

### 14. CONDITIONAL-DISCREPANCY-TULSA-S1-1914-008-CBBG-0061399-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: oklahoma vs tulsa
- Dates: source 1915-02-19; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: oklahoma [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0061394
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0061399`

### 15. DISCREPANCY-TULSA-S1-1915-006-SITE_TYPE

- Category: discrepancy
- Matchup: oklahoma vs tulsa
- Dates: source 1916-01-21; canonical [unknown]
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: oklahoma [unknown]: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Tulsa explicitly Kendall Gym Jan 21, 1916; Oklahoma undated OKLRAW-00069 says OU home. Compiled series agrees Tulsa HOME on Jan 21, 20-40: https://mcubed.net/ncaab/yearly/tulsa/1916.shtml . Source site is more specific; preserve competing OU assertion. Frozen row TULSA-S1-1915-006: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv. Competing census values TEAM_B_HOME versus TEAM_A_HOME.

### 16. IDENTITY-TULSA-S1-1915-007

- Category: identity
- Matchup: tulsa vs oklahoma
- Dates: source 1916-01-22; canonical [unknown];[unknown];[unknown];[unknown]
- Field: game_identity
- Source value: `date=1916-01-22; score=29-55`
- Canonical value: `CBBG-0061404;CBBG-0061405;CBBG-0061419;CBBG-0061420`
- Evidence: CBBG-0061404 1915-1916 [unknown] 40-20 sources=oklahoma; CBBG-0061405 1915-1916 [unknown] 57-29 sources=oklahoma; CBBG-0061419 1915-1916 [unknown] 46-33 sources=oklahoma; CBBG-0061420 1915-1916 [unknown] 43-33 sources=oklahoma
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0061405`
- Basis: Remaining unclaimed OU 57-29 record OKLRAW-00070, explicit at Henry Kendall; Tulsa Jan 22 at Kendall Gym loss 29-55. Three other candidates occupied by distinct exact-score matches.

### 17. CONDITIONAL-DISCREPANCY-TULSA-S1-1915-007-CBBG-0061404-SCORE

- Category: conditional_discrepancy
- Matchup: oklahoma vs tulsa
- Dates: source 1916-01-22; canonical [unknown]
- Field: score
- Source value: `55-29`
- Canonical value: `40-20`
- Evidence: oklahoma [unknown]: 40-20
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0061405
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0061404`

### 18. CONDITIONAL-DISCREPANCY-TULSA-S1-1915-007-CBBG-0061404-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: oklahoma vs tulsa
- Dates: source 1916-01-22; canonical [unknown]
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: oklahoma [unknown]: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0061405
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0061404`

### 19. CONDITIONAL-DISCREPANCY-TULSA-S1-1915-007-CBBG-0061405-SCORE

- Category: discrepancy
- Matchup: oklahoma vs tulsa
- Dates: source 1916-01-22; canonical [unknown]
- Field: score
- Source value: `55-29`
- Canonical value: `57-29`
- Evidence: oklahoma [unknown]: 57-29
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Newly inspected Oklahoma 2008-09 official series p.91 records Tulsa W 55-29, exact frozen Jan 22 score and HOME location. Other candidates occupied. Undated OKLRAW-00070 57-29 conflicts with Oklahoma's separate series. https://soonersports.com/documents/download/2013/7/24/2008_09_mbb_guide_section5.pdf#page=15 . Recommend 55-29, preserve competing literal.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0061405`

### 20. CONDITIONAL-DISCREPANCY-TULSA-S1-1915-007-CBBG-0061419-SCORE

- Category: conditional_discrepancy
- Matchup: oklahoma vs tulsa
- Dates: source 1916-01-22; canonical [unknown]
- Field: score
- Source value: `55-29`
- Canonical value: `46-33`
- Evidence: oklahoma [unknown]: 46-33
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0061405
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0061419`

### 21. CONDITIONAL-DISCREPANCY-TULSA-S1-1915-007-CBBG-0061419-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: oklahoma vs tulsa
- Dates: source 1916-01-22; canonical [unknown]
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: oklahoma [unknown]: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0061405
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0061419`

### 22. CONDITIONAL-DISCREPANCY-TULSA-S1-1915-007-CBBG-0061420-SCORE

- Category: conditional_discrepancy
- Matchup: oklahoma vs tulsa
- Dates: source 1916-01-22; canonical [unknown]
- Field: score
- Source value: `55-29`
- Canonical value: `43-33`
- Evidence: oklahoma [unknown]: 43-33
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0061405
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0061420`

### 23. DISCREPANCY-TULSA-S1-1915-014-SITE_TYPE

- Category: discrepancy
- Matchup: oklahoma vs tulsa
- Dates: source 1916-02-26; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: oklahoma [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Tulsa frozen Feb 26 1916 explicitly at Oklahoma, Norman, 33-43. Oklahoma 2008-09 official series history p.91 (PDF p.15) explicitly gives Norman, W 43-33, matching Tulsa, contrary to undated OKLRAW-00087 chronology at Henry Kendall. Page visually inspected. https://soonersports.com/documents/download/2013/7/24/2008_09_mbb_guide_section5.pdf#page=15 . Recommend OU HOME, preserve both literal assertions.

### 24. IDENTITY-TULSA-S1-1916-016

- Category: identity
- Matchup: tulsa vs oklahoma
- Dates: source 1917-02-24; canonical [unknown];[unknown];[unknown];[unknown]
- Field: game_identity
- Source value: `date=1917-02-24; score=31-23`
- Canonical value: `CBBG-0061428;CBBG-0061429;CBBG-0061441;CBBG-0061442`
- Evidence: CBBG-0061428 1916-1917 [unknown] 45-46 sources=oklahoma; CBBG-0061429 1916-1917 [unknown] 41-29 sources=oklahoma; CBBG-0061441 1916-1917 [unknown] 27-37 sources=oklahoma; CBBG-0061442 1916-1917 [unknown] 22-31 sources=oklahoma
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0061442`
- Basis: Remaining unclaimed OU 22-31 loss OKLRAW-00109, at Henry Kendall, vs Tulsa Feb 24 Kendall Gym win 31-23. Three other candidates occupied. Preserve one-point discrepancy.

### 25. CONDITIONAL-DISCREPANCY-TULSA-S1-1916-016-CBBG-0061428-SCORE

- Category: conditional_discrepancy
- Matchup: oklahoma vs tulsa
- Dates: source 1917-02-24; canonical [unknown]
- Field: score
- Source value: `23-31`
- Canonical value: `45-46`
- Evidence: oklahoma [unknown]: 45-46
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0061442
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0061428`

### 26. CONDITIONAL-DISCREPANCY-TULSA-S1-1916-016-CBBG-0061428-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: oklahoma vs tulsa
- Dates: source 1917-02-24; canonical [unknown]
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: oklahoma [unknown]: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0061442
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0061428`

### 27. CONDITIONAL-DISCREPANCY-TULSA-S1-1916-016-CBBG-0061429-SCORE

- Category: conditional_discrepancy
- Matchup: oklahoma vs tulsa
- Dates: source 1917-02-24; canonical [unknown]
- Field: score
- Source value: `23-31`
- Canonical value: `41-29`
- Evidence: oklahoma [unknown]: 41-29
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0061442
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0061429`

### 28. CONDITIONAL-DISCREPANCY-TULSA-S1-1916-016-CBBG-0061429-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: oklahoma vs tulsa
- Dates: source 1917-02-24; canonical [unknown]
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: oklahoma [unknown]: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0061442
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0061429`

### 29. CONDITIONAL-DISCREPANCY-TULSA-S1-1916-016-CBBG-0061429-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: oklahoma vs tulsa
- Dates: source 1917-02-24; canonical [unknown]
- Field: result_winner_team_key
- Source value: `tulsa`
- Canonical value: `oklahoma`
- Evidence: oklahoma [unknown]: oklahoma
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0061442
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0061429`

### 30. CONDITIONAL-DISCREPANCY-TULSA-S1-1916-016-CBBG-0061441-SCORE

- Category: conditional_discrepancy
- Matchup: oklahoma vs tulsa
- Dates: source 1917-02-24; canonical [unknown]
- Field: score
- Source value: `23-31`
- Canonical value: `27-37`
- Evidence: oklahoma [unknown]: 27-37
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0061442
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0061441`

### 31. CONDITIONAL-DISCREPANCY-TULSA-S1-1916-016-CBBG-0061442-SCORE

- Category: discrepancy
- Matchup: oklahoma vs tulsa
- Dates: source 1917-02-24; canonical [unknown]
- Field: score
- Source value: `23-31`
- Canonical value: `22-31`
- Evidence: oklahoma [unknown]: 22-31
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Newly inspected Oklahoma 2008-09 official series p.91 records Tulsa L 23-31, exact frozen Feb 24 1917 result and location; undated OKLRAW-00109 22-31 is conflicting chronological evidence. https://soonersports.com/documents/download/2013/7/24/2008_09_mbb_guide_section5.pdf#page=15 . Recommend 23-31, preserve literal.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0061442`

### 32. IDENTITY-TULSA-S1-1917-002

- Category: identity
- Matchup: tulsa vs missouri
- Dates: source 1917-12-19; canonical 1917-12-20
- Field: game_identity
- Source value: `date=1917-12-19; score=20-50`
- Canonical value: `CBBG-0000175`
- Evidence: CBBG-0000175 1917-1918 1917-12-20 52-12 sources=missouri
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0000175`
- Basis: One reciprocal Missouri game in season: MIZ-HIST-00175 Dec 20 Columbia 52-12 Missouri win vs Tulsa Dec 19 Columbia 50-20 loss. Same teams, same site and adjacent day, same winner; neither score nor day independently established. Recommend merge rather than fabricate separate encounter; retain conflicts.

### 33. CONDITIONAL-DISCREPANCY-TULSA-S1-1917-002-CBBG-0000175-GAME_DATE

- Category: discrepancy
- Matchup: missouri vs tulsa
- Dates: source 1917-12-19; canonical 1917-12-20
- Field: game_date
- Source value: `1917-12-19`
- Canonical value: `1917-12-20`
- Evidence: missouri 1917-12-20: 1917-12-20
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: MIZ-HIST-00175 dates Columbia game Dec 20, Tulsa Dec 19. Unique same-season opponent and adjacent dates support matching but do not prove exact date. https://github.com/pollackelliott/college-basketball-history/blob/4384d903c94c620e18f2a98a1b312d232eb57444/schools/missouri/source-games.csv Frozen row TULSA-S1-1917-002: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv. Competing census values 1917-12-19 versus 1917-12-20.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0000175`

### 34. CONDITIONAL-DISCREPANCY-TULSA-S1-1917-002-CBBG-0000175-SCORE

- Category: discrepancy
- Matchup: missouri vs tulsa
- Dates: source 1917-12-19; canonical 1917-12-20
- Field: score
- Source value: `50-20`
- Canonical value: `52-12`
- Evidence: missouri 1917-12-20: 52-12
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Tulsa 20-50 loss vs Missouri 52-12 win, same Columbia encounter and winner; no third authoritative box established. Preserve both. https://github.com/pollackelliott/college-basketball-history/blob/4384d903c94c620e18f2a98a1b312d232eb57444/schools/missouri/source-games.csv Frozen row TULSA-S1-1917-002: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv. Competing census values 50-20 versus 52-12.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0000175`

### 35. DISCREPANCY-TULSA-S1-1919-006-SCORE

- Category: discrepancy
- Matchup: oklahoma-state vs tulsa
- Date: 1920-02-06
- Field: score
- Source value: `26-36`
- Canonical value: `25-35`
- Evidence: oklahoma-state 1920-02-06: 25-35
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: OKSTRAW-00107 25-35 vs Tulsa 26-36 on Feb 6, 1920, same margin/winner, both one point different. Retain as unresolved. https://okstate.com/sports/mens-basketball/opponent-history/tulsa/18 Frozen row TULSA-S1-1919-006: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv. Competing census values 26-36 versus 25-35.

### 36. DISCREPANCY-TULSA-S1-1920-009-SCORE

- Category: discrepancy
- Matchup: smu vs tulsa
- Date: 1921-02-02
- Field: score
- Source value: `23-31`
- Canonical value: `23-30`
- Evidence: smu 1921-02-02: 23-30
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: SMU-S1-000058 23-30 vs Tulsa 31-23 win at Dallas Feb 2, 1921. No contemporary box established; preserve competing one-point difference. https://github.com/pollackelliott/college-basketball-history/blob/4384d903c94c620e18f2a98a1b312d232eb57444/schools/smu/source-games.csv Frozen row TULSA-S1-1920-009: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv. Competing census values 23-31 versus 23-30.

### 37. DISCREPANCY-TULSA-S1-1921-003-SCORE

- Category: discrepancy
- Matchup: oklahoma-state vs tulsa
- Date: 1922-01-26
- Field: score
- Source value: `18-34`
- Canonical value: `9-33`
- Evidence: oklahoma-state 1922-01-26: 9-33
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: OSU official history Jan 26, 1922 explicitly 9-33; compiled series likewise 33-9 Tulsa, versus frozen 34-18. Jan 27 separate game preserved. https://okstate.com/sports/mens-basketball/opponent-history/tulsa/18 ; https://www.mcubed.net/ncaab/series/tulsa/okst.shtml . Compiled source not necessarily independent of OSU; preserve literal Tulsa disagreement. Frozen row TULSA-S1-1921-003: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv. Competing census values 18-34 versus 9-33.

### 38. DISCREPANCY-TULSA-S1-1921-004-SCORE

- Category: discrepancy
- Matchup: oklahoma-state vs tulsa
- Date: 1922-01-27
- Field: score
- Source value: `9-31`
- Canonical value: `19-33`
- Evidence: oklahoma-state 1922-01-27: 19-33
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: OSU accepted Jan 27 record 19-33 and compiled series agrees 33-19 Tulsa; frozen Tulsa 31-9 differs, but separate Jan 26 33-9 corroborated by same series. https://okstate.com/sports/mens-basketball/opponent-history/tulsa/18 ; https://www.mcubed.net/ncaab/series/tulsa/okst.shtml . Retain competing literal. Frozen row TULSA-S1-1921-004: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv. Competing census values 9-31 versus 19-33.

### 39. DISCREPANCY-TULSA-S1-1921-011-SITE_TYPE

- Category: discrepancy
- Matchup: north-texas vs tulsa
- Dates: source 1922-02-09; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: north-texas [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Frozen Tulsa 1921-011 explicit home/road marker or locality establishes Denton, TX, North Texas home; https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv. Reciprocal UNT-1921-22-009 https://github.com/pollackelliott/college-basketball-history/blob/4384d903c94c620e18f2a98a1b312d232eb57444/schools/north-texas/source-games.csv has UNKNOWN site type, not a competing affirmative site assertion. Preserve reciprocal literal evidence and avoid inferring building where Tulsa has no accepted building.

### 40. IDENTITY-TULSA-S1-1921-012

- Category: identity
- Matchup: tulsa vs north-texas
- Dates: source 1922-02-10; canonical [unknown];[unknown]
- Field: game_identity
- Source value: `date=1922-02-10; score=28-42`
- Canonical value: `CBBG-0228589;CBBG-0228590`
- Evidence: CBBG-0228589 1921-1922 [unknown] 28-32 sources=north-texas; CBBG-0228590 1921-1922 [unknown] 42-29 sources=north-texas
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0228590`
- Basis: UNT-1921-22-010 undated 42-29 North Texas win; Tulsa Feb 10 loss 28-42 at Denton. Other game UNT-1921-22-009 already matched to Feb 9 exact 32-28 Tulsa win. Same two-game series.

### 41. CONDITIONAL-DISCREPANCY-TULSA-S1-1921-012-CBBG-0228589-SCORE

- Category: conditional_discrepancy
- Matchup: north-texas vs tulsa
- Dates: source 1922-02-10; canonical [unknown]
- Field: score
- Source value: `42-28`
- Canonical value: `28-32`
- Evidence: north-texas [unknown]: 28-32
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0228590
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0228589`

### 42. CONDITIONAL-DISCREPANCY-TULSA-S1-1921-012-CBBG-0228589-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: north-texas vs tulsa
- Dates: source 1922-02-10; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: north-texas [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0228590
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0228589`

### 43. CONDITIONAL-DISCREPANCY-TULSA-S1-1921-012-CBBG-0228589-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: north-texas vs tulsa
- Dates: source 1922-02-10; canonical [unknown]
- Field: result_winner_team_key
- Source value: `north-texas`
- Canonical value: `tulsa`
- Evidence: north-texas [unknown]: tulsa
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0228590
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0228589`

### 44. CONDITIONAL-DISCREPANCY-TULSA-S1-1921-012-CBBG-0228590-SCORE

- Category: discrepancy
- Matchup: north-texas vs tulsa
- Dates: source 1922-02-10; canonical [unknown]
- Field: score
- Source value: `42-28`
- Canonical value: `42-29`
- Evidence: north-texas [unknown]: 42-29
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Tulsa Feb 10, 1922 loss 28-42 at Denton; compiled series explicitly 28-42 same date, reciprocal undated UNT-1921-22-010 42-29. Recommend dated Tulsa 42-28 opponent-first, with competing UNT literal and caveat compiled source may derive from Tulsa. https://www.mcubed.net/ncaab/series/tulsa/nt.shtml Frozen row TULSA-S1-1921-012: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv. Competing census values 42-28 versus 42-29.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0228590`

### 45. CONDITIONAL-DISCREPANCY-TULSA-S1-1921-012-CBBG-0228590-SITE_TYPE

- Category: discrepancy
- Matchup: north-texas vs tulsa
- Dates: source 1922-02-10; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: north-texas [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Tulsa Feb 10 at North Texas Denton; reciprocal UNT-1921-22-010 site UNKNOWN. Recommend North Texas HOME, no building inference. https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0228590`

### 46. DISCREPANCY-TULSA-S1-1921-016-SCORE

- Category: discrepancy
- Matchup: oklahoma-state vs tulsa
- Date: 1922-02-25
- Field: score
- Source value: `35-36`
- Canonical value: `34-36`
- Evidence: oklahoma-state 1922-02-25: 34-36
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: OKSTRAW-00143 34-36 vs Tulsa 36-35 on Feb 25, 1922. One-point disagreement, no contemporary box established. https://okstate.com/sports/mens-basketball/opponent-history/tulsa/18 Frozen row TULSA-S1-1921-016: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv. Competing census values 35-36 versus 34-36.

### 47. IDENTITY-TULSA-S1-1922-002

- Category: identity
- Matchup: tulsa vs north-texas
- Dates: source 1923-01-16; canonical [unknown];[unknown]
- Field: game_identity
- Source value: `date=1923-01-16; score=20-31`
- Canonical value: `CBBG-0228601;CBBG-0228602`
- Evidence: CBBG-0228601 1922-1923 [unknown] 25-20 sources=north-texas; CBBG-0228602 1922-1923 [unknown] 19-14 sources=north-texas
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0228601`
- Basis: Two UNT undated consecutive records UNT-1922-23-013 and -014 vs Tulsa Jan 16 and Jan 17 at Denton. Jan 16 31-20 UNT win best aligns with first UNT win 25-20 by sequence, winner and shared Tulsa score; second matched separately. Compiled series confirms dates and Tulsa scores https://www.mcubed.net/ncaab/series/nt/tulsa.shtml (not independent contemporary proof).

### 48. CONDITIONAL-DISCREPANCY-TULSA-S1-1922-002-CBBG-0228601-SCORE

- Category: discrepancy
- Matchup: north-texas vs tulsa
- Dates: source 1923-01-16; canonical [unknown]
- Field: score
- Source value: `31-20`
- Canonical value: `25-20`
- Evidence: north-texas [unknown]: 25-20
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Tulsa Jan 16 20-31 loss, undated UNT-1922-23-013 25-20 win. Compiled series lists both dated 31-20 UNT win and extra undated 25-20 UNT win marked **, so it does not independently resolve overlap. Recommend unresolved score conditional on provisional two-game identity; do not admit an additional game without evidence. https://www.mcubed.net/ncaab/series/tulsa/nt.shtml Frozen row TULSA-S1-1922-002: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv. Competing census values 31-20 versus 25-20.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0228601`

### 49. CONDITIONAL-DISCREPANCY-TULSA-S1-1922-002-CBBG-0228601-SITE_TYPE

- Category: discrepancy
- Matchup: north-texas vs tulsa
- Dates: source 1923-01-16; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: north-texas [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Tulsa explicitly at North Texas Denton; paired North Texas reciprocal records have UNKNOWN site. Conditional on owner approving proposed identities, recommend North Texas HOME, building unresolved. https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0228601`

### 50. CONDITIONAL-DISCREPANCY-TULSA-S1-1922-002-CBBG-0228602-SCORE

- Category: conditional_discrepancy
- Matchup: north-texas vs tulsa
- Dates: source 1923-01-16; canonical [unknown]
- Field: score
- Source value: `31-20`
- Canonical value: `19-14`
- Evidence: north-texas [unknown]: 19-14
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0228601
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0228602`

### 51. CONDITIONAL-DISCREPANCY-TULSA-S1-1922-002-CBBG-0228602-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: north-texas vs tulsa
- Dates: source 1923-01-16; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: north-texas [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0228601
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0228602`

### 52. IDENTITY-TULSA-S1-1922-003

- Category: identity
- Matchup: tulsa vs north-texas
- Dates: source 1923-01-17; canonical [unknown];[unknown]
- Field: game_identity
- Source value: `date=1923-01-17; score=28-26`
- Canonical value: `CBBG-0228601;CBBG-0228602`
- Evidence: CBBG-0228601 1922-1923 [unknown] 25-20 sources=north-texas; CBBG-0228602 1922-1923 [unknown] 19-14 sources=north-texas
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0228602`
- Basis: Remaining UNT-1922-23-014 (19-14 UNT win) versus Tulsa Jan 17 28-26 Tulsa win, opposite result. Both institutional records enumerate two games; consecutive sequence and other pairing favor this identity rather than manufacturing additional games, but identity and outcome are not independently proven. Compiled series agrees with Tulsa Jan 17 win https://www.mcubed.net/ncaab/series/nt/tulsa.shtml. Explicit owner adjudication needed at Gate 1. Verified compiled series explicitly marks 1923 Jan 17 28-26 Tulsa win with **, not independent confirmation of the undated UNT loss identity. Low-confidence owner review, not established identity.

### 53. CONDITIONAL-DISCREPANCY-TULSA-S1-1922-003-CBBG-0228601-SCORE

- Category: conditional_discrepancy
- Matchup: north-texas vs tulsa
- Dates: source 1923-01-17; canonical [unknown]
- Field: score
- Source value: `26-28`
- Canonical value: `25-20`
- Evidence: north-texas [unknown]: 25-20
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0228602
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0228601`

### 54. CONDITIONAL-DISCREPANCY-TULSA-S1-1922-003-CBBG-0228601-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: north-texas vs tulsa
- Dates: source 1923-01-17; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: north-texas [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0228602
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0228601`

### 55. CONDITIONAL-DISCREPANCY-TULSA-S1-1922-003-CBBG-0228601-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: north-texas vs tulsa
- Dates: source 1923-01-17; canonical [unknown]
- Field: result_winner_team_key
- Source value: `tulsa`
- Canonical value: `north-texas`
- Evidence: north-texas [unknown]: north-texas
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0228602
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0228601`

### 56. CONDITIONAL-DISCREPANCY-TULSA-S1-1922-003-CBBG-0228602-SCORE

- Category: discrepancy
- Matchup: north-texas vs tulsa
- Dates: source 1923-01-17; canonical [unknown]
- Field: score
- Source value: `26-28`
- Canonical value: `19-14`
- Evidence: north-texas [unknown]: 19-14
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Tulsa Jan 17 28-26 win vs undated UNT-1922-23-014 19-14 UNT win; compiled series confirms dated Tulsa win but separately lists undated 25-20 entry; source independence/identity unresolved. Keep competing assertions, no fabricated game. https://www.mcubed.net/ncaab/series/tulsa/nt.shtml Frozen row TULSA-S1-1922-003: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv. Competing census values 26-28 versus 19-14.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0228602`

### 57. CONDITIONAL-DISCREPANCY-TULSA-S1-1922-003-CBBG-0228602-SITE_TYPE

- Category: discrepancy
- Matchup: north-texas vs tulsa
- Dates: source 1923-01-17; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: north-texas [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Tulsa explicitly at North Texas Denton; paired North Texas reciprocal records have UNKNOWN site. Conditional on owner approving proposed identities, recommend North Texas HOME, building unresolved. https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0228602`

### 58. CONDITIONAL-DISCREPANCY-TULSA-S1-1922-003-CBBG-0228602-RESULT_WINNER_TEAM_KEY

- Category: discrepancy
- Matchup: north-texas vs tulsa
- Dates: source 1923-01-17; canonical [unknown]
- Field: result_winner_team_key
- Source value: `tulsa`
- Canonical value: `north-texas`
- Evidence: north-texas [unknown]: north-texas
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Coupled to unresolved score; Tulsa and UNT report opposite winners. Compiled source agrees dated Tulsa victory but does not settle reciprocal identity. Explicit owner decision remains required. https://www.mcubed.net/ncaab/series/tulsa/nt.shtml Frozen row TULSA-S1-1922-003: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv. Competing census values tulsa versus north-texas.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0228602`

### 59. DISCREPANCY-TULSA-S1-1933-009-SCORE

- Category: discrepancy
- Matchup: oklahoma-state vs tulsa
- Date: 1934-02-02
- Field: score
- Source value: `24-22`
- Canonical value: `26-24`
- Evidence: oklahoma-state 1934-02-02: 26-24
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: OSU official opponent history Feb 2, 1934 records 26-24; frozen Tulsa 22-24 loss. Same winner and margin but both scores differ. Existing canonical retained as nonconclusive preference; literal Tulsa preserved. https://okstate.com/sports/mens-basketball/opponent-history/tulsa/18 Frozen row TULSA-S1-1933-009: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv. Competing census values 24-22 versus 26-24.

### 60. DISCREPANCY-TULSA-S1-1933-013-SCORE

- Category: discrepancy
- Matchup: oklahoma-state vs tulsa
- Date: 1934-02-23
- Field: score
- Source value: `31-17`
- Canonical value: `31-19`
- Evidence: oklahoma-state 1934-02-23: 31-19
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: OSU official history Feb 23, 1934 records 31-19; Tulsa 17-31. Existing canonical corroborated by official reciprocal series, not independent primary box. Preserve disagreement. https://okstate.com/sports/mens-basketball/opponent-history/tulsa/18 Frozen row TULSA-S1-1933-013: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv. Competing census values 31-17 versus 31-19.

### 61. DISCREPANCY-TULSA-S1-1934-003-SCORE

- Category: discrepancy
- Matchup: arkansas vs tulsa
- Date: 1935-01-05
- Field: score
- Source value: `34-13`
- Canonical value: `33-14`
- Evidence: arkansas 1935-01-05: 33-14
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: ARKRAW-00256 33-14 win vs Tulsa 13-34 loss, Jan 5, 1935 at Fayetteville. Both one-point variants; no primary tie-breaker established. https://github.com/pollackelliott/college-basketball-history/blob/4384d903c94c620e18f2a98a1b312d232eb57444/schools/arkansas/source-games.csv Frozen row TULSA-S1-1934-003: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv. Competing census values 34-13 versus 33-14.

### 62. DISCREPANCY-TULSA-S1-1934-004-SCORE

- Category: discrepancy
- Matchup: creighton vs tulsa
- Date: 1935-01-08
- Field: score
- Source value: `38-11`
- Canonical value: `38-22`
- Evidence: creighton 1935-01-08: 38-22
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: CREIGHTON-STG1-00325 38-22 win at Tulsa vs Tulsa 11-38 loss, Jan 8, 1935 Coliseum. Large opponent-score discrepancy; no primary tie-breaker established. https://github.com/pollackelliott/college-basketball-history/blob/4384d903c94c620e18f2a98a1b312d232eb57444/schools/creighton/source-games.csv Frozen row TULSA-S1-1934-004: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv. Competing census values 38-11 versus 38-22.

### 63. DISCREPANCY-TULSA-S1-1935-003-SCORE

- Category: discrepancy
- Matchup: arkansas vs tulsa
- Date: 1935-12-20
- Field: score
- Source value: `47-29`
- Canonical value: `47-30`
- Evidence: arkansas 1935-12-20: 47-30
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: ARKRAW-00274 47-30 Arkansas win vs Tulsa 29-47 loss Dec 20, 1935 Central High. One-point conflict, no primary tie-breaker established. https://github.com/pollackelliott/college-basketball-history/blob/4384d903c94c620e18f2a98a1b312d232eb57444/schools/arkansas/source-games.csv Frozen row TULSA-S1-1935-003: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv. Competing census values 47-29 versus 47-30.

### 64. DISCREPANCY-TULSA-S1-1935-011-SCORE

- Category: discrepancy
- Matchup: arkansas vs tulsa
- Date: 1936-01-25
- Field: score
- Source value: `28-42`
- Canonical value: `42-28`
- Evidence: arkansas 1936-01-25: 42-28
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Arkansas accepted ARKRAW-00283 says 42-28 Arkansas win in Fayetteville. Tulsa frozen chronology reverses winner, but Tulsa's own older series table also lists L 42-28 (opponent-first). Arkansas historical series confirms 42-28: https://www.hogstats.com/seriesresults.php?opponent=Tulsa . Retain competing frozen literal and canonical Arkansas win.

### 65. DISCREPANCY-TULSA-S1-1935-011-RESULT_WINNER_TEAM_KEY

- Category: discrepancy
- Matchup: arkansas vs tulsa
- Date: 1936-01-25
- Field: result_winner_team_key
- Source value: `tulsa`
- Canonical value: `arkansas`
- Evidence: arkansas 1936-01-25: arkansas
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Coupled to score decision: Arkansas ARKRAW-00283 explicitly W 42-28; Tulsa historical opponent-series table lists loss. https://www.hogstats.com/seriesresults.php?opponent=Tulsa . Preserve conflicting frozen source result; recommend Arkansas winner.

### 66. DISCREPANCY-TULSA-S1-1936-004-SCORE

- Category: discrepancy
- Matchup: baylor vs tulsa
- Date: 1937-01-01
- Field: score
- Source value: `23-25`
- Canonical value: `23-26`
- Evidence: baylor 1937-01-01: 23-26
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: BAYRAW-00499 neutral 23-26 Baylor loss vs Tulsa 25-23 win Jan 1, 1937; frozen Research already accepted reciprocal site evidence but not score adjudication. Preserve competing scores. https://github.com/pollackelliott/college-basketball-history/blob/4384d903c94c620e18f2a98a1b312d232eb57444/schools/baylor/source-games.csv Frozen row TULSA-S1-1936-004: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv. Competing census values 23-25 versus 23-26.

### 67. DISCREPANCY-TULSA-S1-1939-010-SITE_TYPE

- Category: discrepancy
- Matchup: north-texas vs tulsa
- Dates: source 1939-12-29; canonical [unknown]
- Field: site_type
- Source value: `NEUTRAL`
- Canonical value: `UNKNOWN`
- Evidence: north-texas [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Frozen Tulsa 1939-010 explicit home/road marker or locality establishes neutral Oklahoma City, OK, All-College Tournament; https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv. Reciprocal UNT-1939-40-011 https://github.com/pollackelliott/college-basketball-history/blob/4384d903c94c620e18f2a98a1b312d232eb57444/schools/north-texas/source-games.csv has UNKNOWN site type, not a competing affirmative site assertion. Preserve reciprocal literal evidence and avoid inferring building where Tulsa has no accepted building.

### 68. IDENTITY-TULSA-S1-1939-019

- Category: identity
- Matchup: tulsa vs la-salle
- Dates: source 1940-01-30; canonical 1940-01-29
- Field: game_identity
- Source value: `date=1940-01-30; score=45-36`
- Canonical value: `CBBG-0196655`
- Evidence: CBBG-0196655 1939-1940 1940-01-29 36-46 sources=la-salle
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0196655`
- Basis: LAS-1939-40-014 Jan 29 neutral 36-46 loss; Tulsa Jan 30 Baltimore 45-36 win. One same-season meeting, adjacent dates, one-point margin discrepancy; both neutral. Preserve date/score conflict.

### 69. CONDITIONAL-DISCREPANCY-TULSA-S1-1939-019-CBBG-0196655-GAME_DATE

- Category: discrepancy
- Matchup: la-salle vs tulsa
- Dates: source 1940-01-30; canonical 1940-01-29
- Field: game_date
- Source value: `1940-01-30`
- Canonical value: `1940-01-29`
- Evidence: la-salle 1940-01-29: 1940-01-29
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Frozen Tulsa Jan 30 vs La Salle Jan 29 Baltimore (LAS-1939-40-014); compiled La Salle series instead Feb 3, which does not support either institutional date. https://www.mcubed.net/ncaab/series/tulsa/lasalle.shtml . Retain competing dates. Frozen Tulsa row TULSA-S1-1939-019: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv; reciprocal evidence https://github.com/pollackelliott/college-basketball-history/blob/4384d903c94c620e18f2a98a1b312d232eb57444/schools/la-salle/source-games.csv. Census competing values: 1940-01-30 versus 1940-01-29.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0196655`

### 70. CONDITIONAL-DISCREPANCY-TULSA-S1-1939-019-CBBG-0196655-SCORE

- Category: discrepancy
- Matchup: la-salle vs tulsa
- Dates: source 1940-01-30; canonical 1940-01-29
- Field: score
- Source value: `36-45`
- Canonical value: `36-46`
- Evidence: la-salle 1940-01-29: 36-46
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: La Salle accepted 36-46 loss corroborated by compiled series 46-36 Tulsa (same opponent/season, though compiled date and site differ); frozen Tulsa 45-36. Prefer 46-36 provisionally, not a contemporary proof. https://www.mcubed.net/ncaab/series/tulsa/lasalle.shtml Frozen Tulsa row TULSA-S1-1939-019: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv; reciprocal evidence https://github.com/pollackelliott/college-basketball-history/blob/4384d903c94c620e18f2a98a1b312d232eb57444/schools/la-salle/source-games.csv. Census competing values: 36-45 versus 36-46.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0196655`

### 71. DISCREPANCY-TULSA-S1-1940-014-SCORE

- Category: discrepancy
- Matchup: creighton vs tulsa
- Date: 1941-02-05
- Field: score
- Source value: `31-39`
- Canonical value: `31-38`
- Evidence: creighton 1941-02-05: 31-38
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Creighton official schedule Feb 5, 1941 31-38 loss https://gocreighton.com/sports/mens-basketball/schedule/text/1940-41 vs frozen Tulsa 39-31 win. Competing same-game one-point conflict; no independent game-day tie-breaker. Frozen Tulsa row TULSA-S1-1940-014: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv; reciprocal evidence https://github.com/pollackelliott/college-basketball-history/blob/4384d903c94c620e18f2a98a1b312d232eb57444/schools/creighton/source-games.csv. Census competing values: 31-39 versus 31-38.

### 72. DISCREPANCY-TULSA-S1-1941-008-SITE_TYPE

- Category: discrepancy
- Matchup: saint-louis vs tulsa
- Date: 1942-02-02
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `UNKNOWN`
- Evidence: saint-louis 1942-02-02: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Frozen Tulsa 1941-008 explicit home/road marker or locality establishes Will Rogers High School Gymnasium, Tulsa home; https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv. Reciprocal saint-louis-1941-42-010 https://github.com/pollackelliott/college-basketball-history/blob/4384d903c94c620e18f2a98a1b312d232eb57444/schools/saint-louis/source-games.csv has UNKNOWN site type, not a competing affirmative site assertion. Preserve reciprocal literal evidence and avoid inferring building where Tulsa has no accepted building.

### 73. DISCREPANCY-TULSA-S1-1941-009-SITE_TYPE

- Category: discrepancy
- Matchup: saint-louis vs tulsa
- Date: 1942-02-07
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: saint-louis 1942-02-07: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Frozen Tulsa 1941-009 explicit home/road marker or locality establishes St Louis, MO, Saint Louis home; https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv. Reciprocal saint-louis-1941-42-011 https://github.com/pollackelliott/college-basketball-history/blob/4384d903c94c620e18f2a98a1b312d232eb57444/schools/saint-louis/source-games.csv has UNKNOWN site type, not a competing affirmative site assertion. Preserve reciprocal literal evidence and avoid inferring building where Tulsa has no accepted building.

### 74. DISCREPANCY-TULSA-S1-1941-012-SITE_TYPE

- Category: discrepancy
- Matchup: oklahoma-state vs tulsa
- Date: 1942-02-18
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: oklahoma-state 1942-02-18: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: OSU official opponent history explicitly Away Tulsa Feb 18 1942, 38-25: https://okstate.com/sports/mens-basketball/opponent-history/tulsa/18?path=mbball ; frozen Tulsa explicitly at Oklahoma A&M, Stillwater. Recommend retaining existing canonical Tulsa home pending better contemporary evidence, not claiming definitive site. Do not fabricate a building.

### 75. DISCREPANCY-TULSA-S1-1941-014-SITE_TYPE

- Category: discrepancy
- Matchup: arkansas vs tulsa
- Date: 1942-02-24
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: arkansas 1942-02-24: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Frozen Tulsa names Rogers High on Feb 24, 1942; Arkansas compiled historical series explicitly @ Tulsa, Tulsa OK, 69-27 (https://www.hogstats.com/seriesresults.php?opponent=Tulsa), conflicting with Arkansas accepted ARKRAW-00425 home designation. Recommend Tulsa HOME at frozen building; retain raw reciprocal. Frozen row TULSA-S1-1941-014: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv. Competing census values TEAM_B_HOME versus TEAM_A_HOME.

### 76. DISCREPANCY-TULSA-S1-1942-008-GAME_DATE

- Category: discrepancy
- Matchup: saint-louis vs tulsa
- Dates: source 1943-02-20; canonical 1943-02-21
- Field: game_date
- Source value: `1943-02-20`
- Canonical value: `1943-02-21`
- Evidence: saint-louis 1943-02-21: 1943-02-21
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Frozen Tulsa Feb 20 1943 Rogers High; compiled series agrees Feb 20, 52-55 Tulsa loss; reciprocal Saint Louis Feb 21. Recommend Feb 20 with caveat compiled source provenance unknown. https://www.mcubed.net/ncaab/series/tulsa/stlouis.shtml Frozen Tulsa row TULSA-S1-1942-008: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv; reciprocal evidence https://github.com/pollackelliott/college-basketball-history/blob/4384d903c94c620e18f2a98a1b312d232eb57444/schools/saint-louis/source-games.csv. Census competing values: 1943-02-20 versus 1943-02-21.

### 77. DISCREPANCY-TULSA-S1-1945-007-SITE_TYPE

- Category: discrepancy
- Matchup: saint-louis vs tulsa
- Date: 1946-02-02
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: saint-louis 1946-02-02: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Frozen Tulsa 1945-007 explicit home/road marker or locality establishes St Louis, MO, Saint Louis home; https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv. Reciprocal saint-louis-1945-46-014 https://github.com/pollackelliott/college-basketball-history/blob/4384d903c94c620e18f2a98a1b312d232eb57444/schools/saint-louis/source-games.csv has UNKNOWN site type, not a competing affirmative site assertion. Preserve reciprocal literal evidence and avoid inferring building where Tulsa has no accepted building.

### 78. DISCREPANCY-TULSA-S1-1945-014-SCORE

- Category: discrepancy
- Matchup: creighton vs tulsa
- Date: 1946-02-27
- Field: score
- Source value: `42-59`
- Canonical value: `43-59`
- Evidence: creighton 1946-02-27: 43-59
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: CREIGHTON-STG1-00526 43-59 vs Tulsa 42-59 opponent-first at Rogers High; Tulsa older guide search excerpt has conflicting historical result labeling, not reliable independent adjudication. No game-day source established. Frozen Tulsa row TULSA-S1-1945-014: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv; reciprocal evidence https://github.com/pollackelliott/college-basketball-history/blob/4384d903c94c620e18f2a98a1b312d232eb57444/schools/creighton/source-games.csv. Census competing values: 42-59 versus 43-59.

### 79. DISCREPANCY-TULSA-S1-1947-011-SITE_TYPE

- Category: discrepancy
- Matchup: loyola-chicago vs tulsa
- Date: 1948-01-21
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: loyola-chicago 1948-01-21: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Frozen Tulsa 1947-011 explicit home/road marker or locality establishes Chicago, IL, Loyola home; https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv. Reciprocal LOY-STG1-00504 https://github.com/pollackelliott/college-basketball-history/blob/4384d903c94c620e18f2a98a1b312d232eb57444/schools/loyola-chicago/source-games.csv has UNKNOWN site type, not a competing affirmative site assertion. Preserve reciprocal literal evidence and avoid inferring building where Tulsa has no accepted building.

### 80. DISCREPANCY-TULSA-S1-1947-014-GAME_DATE

- Category: discrepancy
- Matchup: oklahoma-state vs tulsa
- Dates: source 1948-02-03; canonical 1948-02-02
- Field: game_date
- Source value: `1948-02-03`
- Canonical value: `1948-02-02`
- Evidence: oklahoma-state 1948-02-02: 1948-02-02
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: OSU accepted OKSTRAW-00732 and compiled season Feb 2; current official OSU opponent history itself says Feb 3, matching Tulsa frozen date. https://okstate.com/sports/mens-basketball/opponent-history/tulsa/18?path=mbball ; https://mcubed.net/ncaab/yearly/tulsa/1948.shtml . Retain conflict rather than treating online institutional history as conclusive. Frozen Tulsa row TULSA-S1-1947-014: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv; reciprocal evidence https://github.com/pollackelliott/college-basketball-history/blob/4384d903c94c620e18f2a98a1b312d232eb57444/schools/oklahoma-state/source-games.csv. Census competing values: 1948-02-03 versus 1948-02-02.

### 81. DISCREPANCY-TULSA-S1-1947-018-SCORE

- Category: discrepancy
- Matchup: saint-louis vs tulsa
- Date: 1948-02-13
- Field: score
- Source value: `48-39`
- Canonical value: `49-39`
- Evidence: saint-louis 1948-02-13: 49-39
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Tulsa 39-48 loss Feb 13, 1948 agrees compiled series 39-48; SLU reciprocal 49-39. Recommend 48-39 opponent-first, caveat compilation may derive from Tulsa. https://www.mcubed.net/ncaab/series/tulsa/stlouis.shtml Frozen Tulsa row TULSA-S1-1947-018: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv; reciprocal evidence https://github.com/pollackelliott/college-basketball-history/blob/4384d903c94c620e18f2a98a1b312d232eb57444/schools/saint-louis/source-games.csv. Census competing values: 48-39 versus 49-39.

### 82. DISCREPANCY-TULSA-S1-1950-007-SCORE

- Category: discrepancy
- Matchup: arkansas vs tulsa
- Date: 1950-12-27
- Field: score
- Source value: `59-48`
- Canonical value: `53-44`
- Evidence: arkansas 1950-12-27: 53-44
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Arkansas accepted ARKRAW-00633 and historical series https://www.hogstats.com/seriesresults.php?opponent=Tulsa say 53-44 Arkansas at All-College Tournament. Tulsa frozen 48-59; Tulsa older in-season tournament results table likewise reports Arkansas 53 Tulsa 44. Keep canonical; preserve discrepancy.

### 83. DISCREPANCY-TULSA-S1-1952-002-SCORE

- Category: discrepancy
- Matchup: arkansas vs tulsa
- Date: 1952-12-10
- Field: score
- Source value: `54-69`
- Canonical value: `50-69`
- Evidence: arkansas 1952-12-10: 50-69
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Tulsa 69-54 win Dec 10, 1952; compiled season schedule corroborates 69-54 at Expo Square Pavilion versus ARKRAW-00673 50-69 Arkansas loss. https://www.sports-reference.com/cbb/schools/tulsa/men/1953-schedule.html ; retain Arkansas discrepancy. Frozen row TULSA-S1-1952-002: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv. Competing census values 54-69 versus 50-69.

### 84. IDENTITY-TULSA-S1-1952-016

- Category: identity
- Matchup: tulsa vs lsu
- Dates: source 1953-01-22; canonical 1952-12-22;1953-01-26
- Field: game_identity
- Source value: `date=1953-01-22; score=51-55`
- Canonical value: `CBBG-0040518;CBBG-0040523`
- Evidence: CBBG-0040518 1952-1953 1952-12-22 58-84 sources=lsu; CBBG-0040523 1952-1953 1953-01-26 55-51 sources=lsu
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0040523`
- Basis: LSURAW-00803 Jan 26 LSU home 55-51 exact reversed score, other candidate already matched Dec 22. LSU institutional series and independent schedule corroborate Jan 26: https://www.sports-reference.com/cbb/schools/tulsa/men/1953-schedule.html ; https://static.lsusports.net/assets/docs/mb/pdf/13guide.pdf#page=163 .

### 85. CONDITIONAL-DISCREPANCY-TULSA-S1-1952-016-CBBG-0040518-GAME_DATE

- Category: conditional_discrepancy
- Matchup: lsu vs tulsa
- Dates: source 1953-01-22; canonical 1952-12-22
- Field: game_date
- Source value: `1953-01-22`
- Canonical value: `1952-12-22`
- Evidence: lsu 1952-12-22: 1952-12-22
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0040523
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0040518`

### 86. CONDITIONAL-DISCREPANCY-TULSA-S1-1952-016-CBBG-0040518-SCORE

- Category: conditional_discrepancy
- Matchup: lsu vs tulsa
- Dates: source 1953-01-22; canonical 1952-12-22
- Field: score
- Source value: `55-51`
- Canonical value: `58-84`
- Evidence: lsu 1952-12-22: 58-84
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0040523
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0040518`

### 87. CONDITIONAL-DISCREPANCY-TULSA-S1-1952-016-CBBG-0040518-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: lsu vs tulsa
- Dates: source 1953-01-22; canonical 1952-12-22
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: lsu 1952-12-22: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0040523
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0040518`

### 88. CONDITIONAL-DISCREPANCY-TULSA-S1-1952-016-CBBG-0040518-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: lsu vs tulsa
- Dates: source 1953-01-22; canonical 1952-12-22
- Field: result_winner_team_key
- Source value: `lsu`
- Canonical value: `tulsa`
- Evidence: lsu 1952-12-22: tulsa
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0040523
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0040518`

### 89. CONDITIONAL-DISCREPANCY-TULSA-S1-1952-016-CBBG-0040523-GAME_DATE

- Category: discrepancy
- Matchup: lsu vs tulsa
- Dates: source 1953-01-22; canonical 1953-01-26
- Field: game_date
- Source value: `1953-01-22`
- Canonical value: `1953-01-26`
- Evidence: lsu 1953-01-26: 1953-01-26
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: LSU institutional series and compiled schedule corroborate Jan 26 1953 55-51: https://static.lsusports.net/assets/docs/mb/pdf/13guide.pdf#page=163 ; https://www.sports-reference.com/cbb/schools/tulsa/men/1953-schedule.html . Preserve literal Tulsa Jan 22.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0040523`

### 90. DISCREPANCY-TULSA-S1-1953-011-GAME_DATE

- Category: discrepancy
- Matchup: cincinnati vs tulsa
- Dates: source 1953-12-29; canonical 1953-12-30
- Field: game_date
- Source value: `1953-12-29`
- Canonical value: `1953-12-30`
- Evidence: cincinnati 1953-12-30: 1953-12-30
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Cincinnati accepted CIN-STG1-00845 neutral 70-76 loss Dec 30; compiled Tulsa schedule corroborates Wed Dec 30 (https://www.sports-reference.com/cbb/schools/tulsa/men/1954-schedule.html). Frozen Dec 29 remains literal. Frozen row TULSA-S1-1953-011: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv. Competing census values 1953-12-29 versus 1953-12-30.

### 91. DISCREPANCY-TULSA-S1-1953-012-GAME_DATE

- Category: discrepancy
- Matchup: ole-miss vs tulsa
- Dates: source 1953-12-30; canonical 1953-12-31
- Field: game_date
- Source value: `1953-12-30`
- Canonical value: `1953-12-31`
- Evidence: ole-miss 1953-12-31: 1953-12-31
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Ole Miss official opponent history Dec 31, 1953 Oklahoma City and compiled Tulsa schedule 64-60 win Dec 31 agree: https://olemisssports.com/sports/mbball/opponent-history/tulsa/257 ; https://www.sports-reference.com/cbb/schools/tulsa/men/1954-schedule.html . Preserve Dec 30 literal. Frozen Tulsa row TULSA-S1-1953-012: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv; reciprocal evidence https://github.com/pollackelliott/college-basketball-history/blob/4384d903c94c620e18f2a98a1b312d232eb57444/schools/ole-miss/source-games.csv. Census competing values: 1953-12-30 versus 1953-12-31.

### 92. DISCREPANCY-TULSA-S1-1953-013-SCORE

- Category: discrepancy
- Matchup: arkansas vs tulsa
- Date: 1954-01-02
- Field: score
- Source value: `66-49`
- Canonical value: `55-49`
- Evidence: arkansas 1954-01-02: 55-49
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: ARKRAW-00702 records 55-49 Arkansas at Fayetteville, corroborated by compiled Tulsa season schedule https://www.sports-reference.com/cbb/schools/tulsa/men/1954-schedule.html . Frozen Tulsa 49-66; no contemporary box verified. Keep canonical with uncertainty.

### 93. DISCREPANCY-TULSA-S1-1953-018-SCORE

- Category: discrepancy
- Matchup: saint-louis vs tulsa
- Date: 1954-01-30
- Field: score
- Source value: `72-75`
- Canonical value: `71-75`
- Evidence: saint-louis 1954-01-30: 71-75
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Compiled season Jan 30 75-71 agrees SLU, compiled series 75-72 agrees Tulsa. Compilations disagree, no independent contemporary tie-breaker. https://www.sports-reference.com/cbb/schools/tulsa/men/1954-schedule.html ; https://www.mcubed.net/ncaab/series/tulsa/stlouis.shtml Frozen Tulsa row TULSA-S1-1953-018: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv; reciprocal evidence https://github.com/pollackelliott/college-basketball-history/blob/4384d903c94c620e18f2a98a1b312d232eb57444/schools/saint-louis/source-games.csv. Census competing values: 72-75 versus 71-75.

### 94. DISCREPANCY-TULSA-S1-1953-028-SCORE

- Category: discrepancy
- Matchup: creighton vs tulsa
- Date: 1954-03-08
- Field: score
- Source value: `69-78`
- Canonical value: `69-87`
- Evidence: creighton 1954-03-08: 69-87
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Tulsa Mar 8, 1954 78-69 win at Omaha, compiled season schedule confirms 78-69 (https://www.sports-reference.com/cbb/schools/tulsa/men/1954-schedule.html); Creighton accepted row 69-87, plausible transposition but not assumed. Preserve competing record. Frozen row TULSA-S1-1953-028: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv. Competing census values 69-78 versus 69-87.

### 95. DISCREPANCY-TULSA-S1-1954-010-GAME_DATE

- Category: discrepancy
- Matchup: arizona vs tulsa
- Dates: source 1954-12-27; canonical 1954-12-28
- Field: game_date
- Source value: `1954-12-27`
- Canonical value: `1954-12-28`
- Evidence: arizona 1954-12-28: 1954-12-28
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Tulsa Dec 27 and compiled series Dec 27 (https://www.mcubed.net/ncaab/series/tulsa/az.shtml); Arizona official history Dec 28 (https://arizonawildcats.com/sports/mbball/opponent-history/tulsa/175). Contemporary Dec 28 Artesia Advocate search excerpt already reports score 71-49, suggests earlier date, but exact game-day report not fully inspected. Do not certify date. Frozen row TULSA-S1-1954-010: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv. Competing census values 1954-12-27 versus 1954-12-28.

### 96. DISCREPANCY-TULSA-S1-1954-010-SITE_TYPE

- Category: discrepancy
- Matchup: arizona vs tulsa
- Dates: source 1954-12-27; canonical 1954-12-28
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `NEUTRAL`
- Evidence: arizona 1954-12-28: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Tulsa names Fairground Pavilion; Arizona official series Dec 28 lists Wichita, Kansas (https://arizonawildcats.com/sports/mbball/opponent-history/tulsa/175); compiled series says Tulsa HOME. Opposing specific locations, no independently verified game-day venue. Preserve both. Frozen row TULSA-S1-1954-010: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv. Competing census values TEAM_B_HOME versus NEUTRAL.

### 97. DISCREPANCY-TULSA-S1-1957-004-SCORE

- Category: discrepancy
- Matchup: tulsa vs utah
- Date: 1957-12-14
- Field: score
- Source value: `55-94`
- Canonical value: `54-94`
- Evidence: utah 1957-12-14: 54-94
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Tulsa 55-94 at Utah Dec 14 1957 and compiled series agree; reciprocal Utah 94-54. Recommend 55-94 provisionally, retain Utah literal. https://www.mcubed.net/ncaab/series/tulsa/ut.shtml Frozen Tulsa row TULSA-S1-1957-004: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv; reciprocal evidence https://github.com/pollackelliott/college-basketball-history/blob/4384d903c94c620e18f2a98a1b312d232eb57444/schools/utah/source-games.csv. Census competing values: 55-94 versus 54-94.

### 98. DISCREPANCY-TULSA-S1-1958-007-SITE_TYPE

- Category: discrepancy
- Matchup: duquesne vs tulsa
- Date: 1958-12-26
- Field: site_type
- Source value: `NEUTRAL`
- Canonical value: `TEAM_B_HOME`
- Evidence: duquesne 1958-12-26: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Frozen Tulsa neutral Oklahoma City, All-College Tournament. Contemporary Dec 26 newspaper tournament coverage names Tulsa and Duquesne among field: https://oregonnews.uoregon.edu/lccn/sn85042470/1958-12-26/ed-1/seq-13/ ; compiled Tulsa tournament record and frozen source agree. Reciprocal DUQ-S1-1958-59-007 says at Tulsa. Recommend neutral Oklahoma City, building unresolved.

### 99. IDENTITY-TULSA-S1-1958-013

- Category: identity
- Matchup: tulsa vs saint-louis
- Dates: source 1959-01-12; canonical 1959-01-21;1959-03-02
- Field: game_identity
- Source value: `date=1959-01-12; score=61-76`
- Canonical value: `CBBG-0183264;CBBG-0183272`
- Evidence: CBBG-0183264 1958-1959 1959-01-21 76-61 sources=saint-louis; CBBG-0183272 1958-1959 1959-03-02 83-55 sources=saint-louis
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0183264`
- Basis: Saint Louis reciprocal saint-louis-1958-59-011 Jan 21 76-61 exact reversed score; March 2 game already matched to separate source row. Site and date conflict; Tulsa says Jan 12 at St Louis, reciprocal says away Jan 21.

### 100. CONDITIONAL-DISCREPANCY-TULSA-S1-1958-013-CBBG-0183264-GAME_DATE

- Category: discrepancy
- Matchup: saint-louis vs tulsa
- Dates: source 1959-01-12; canonical 1959-01-21
- Field: game_date
- Source value: `1959-01-12`
- Canonical value: `1959-01-21`
- Evidence: saint-louis 1959-01-21: 1959-01-21
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Tulsa Jan 12 matches Sports Reference MVC schedule and Saint Louis season schedule Jan 12 76-61; SLU official online schedule instead Jan 17 while reciprocal media guide says Jan 21, demonstrating inconsistent institutional dates. Recommend Jan 12 with uncertainty, retain other dates. https://www.sports-reference.com/cbb/schools/saint-louis/men/1959-schedule.html ; https://slubillikens.com/sports/mens-basketball/schedule/1958-59 Frozen row TULSA-S1-1958-013: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv. Competing census values 1959-01-12 versus 1959-01-21.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0183264`

### 101. CONDITIONAL-DISCREPANCY-TULSA-S1-1958-013-CBBG-0183264-SITE_TYPE

- Category: discrepancy
- Matchup: saint-louis vs tulsa
- Dates: source 1959-01-12; canonical 1959-01-21
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: saint-louis 1959-01-21: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Tulsa at Saint Louis agrees compiled Saint Louis schedule home at Kiel Auditorium (https://www.sports-reference.com/cbb/schools/saint-louis/men/1959-schedule.html); SLU accepted reciprocal says AWAY and official schedule internally inconsistent (vs Tulsa, Tulsa OK). Recommend Saint Louis HOME; retain literal source disagreement, no newly inferred building. Frozen row TULSA-S1-1958-013: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv. Competing census values TEAM_A_HOME versus TEAM_B_HOME.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0183264`

### 102. CONDITIONAL-DISCREPANCY-TULSA-S1-1958-013-CBBG-0183272-GAME_DATE

- Category: conditional_discrepancy
- Matchup: saint-louis vs tulsa
- Dates: source 1959-01-12; canonical 1959-03-02
- Field: game_date
- Source value: `1959-01-12`
- Canonical value: `1959-03-02`
- Evidence: saint-louis 1959-03-02: 1959-03-02
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0183264
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0183272`

### 103. CONDITIONAL-DISCREPANCY-TULSA-S1-1958-013-CBBG-0183272-SCORE

- Category: conditional_discrepancy
- Matchup: saint-louis vs tulsa
- Dates: source 1959-01-12; canonical 1959-03-02
- Field: score
- Source value: `76-61`
- Canonical value: `83-55`
- Evidence: saint-louis 1959-03-02: 83-55
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0183264
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0183272`

### 104. DISCREPANCY-TULSA-S1-1959-021-SITE_TYPE

- Category: discrepancy
- Matchup: houston vs tulsa
- Date: 1960-02-13
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: houston 1960-02-13: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Frozen Tulsa says Houston, TX Feb 13 1960, 59-58; Tulsa 2014-15 series table separately says Houston https://tulsahurricane.com/documents/download/2014/10/22/201415MBBGuide.pdf#page=67 ; both Sports Reference schedules support Houston HOME and Jeppesen Field House https://www.sports-reference.com/cbb/schools/tulsa/men/1960-schedule.html ; https://www.sports-reference.com/cbb/schools/houston/men/1960-schedule.html . Tulsa was at North Texas Feb 11 and at Houston Feb 13 per chronological schedule. Houston 2007-08 guide p.100 (PDF p.12, visually inspected) says Tulsa, OK https://uhcougars.com/documents/download/2008/2/19/_hou_m_baskbl__08-mg-pg-89-102.pdf#page=12 ; Mcubed agrees with Houston's reciprocal assertion. Recommend Houston HOME on balance; preserve explicit competing evidence and no newly inferred building.

### 105. DISCREPANCY-TULSA-S1-1961-001-SCORE

- Category: discrepancy
- Matchup: colorado-state vs tulsa
- Date: 1961-12-02
- Field: score
- Source value: `85-78`
- Canonical value: `85-72`
- Evidence: colorado-state 1961-12-02: 85-72
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Colorado State official opponent history confirms 85-78 Dec 2 1961, contradicts its staged 85-72; both compiled team schedules agree 85-78. https://csurams.com/sports/mbball/opponent-history/tulsa/67 ; https://www.sports-reference.com/cbb/schools/tulsa/men/1962-schedule.html Frozen Tulsa row TULSA-S1-1961-001: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv; reciprocal evidence https://github.com/pollackelliott/college-basketball-history/blob/4384d903c94c620e18f2a98a1b312d232eb57444/schools/colorado-state/source-games.csv. Census competing values: 85-78 versus 85-72.

### 106. DISCREPANCY-TULSA-S1-1963-003-SITE_TYPE

- Category: discrepancy
- Matchup: st-bonaventure vs tulsa
- Dates: source 1963-12-07; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: st-bonaventure [unknown]: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Tulsa says at St Bonaventure; Sports Reference lists away Butler Memorial Gym and mcubed home Bonnies (https://www.sports-reference.com/cbb/schools/tulsa/men/1964-schedule.html ; https://www.mcubed.net/ncaab/series/stbon/tulsa.shtml). Accepted Bonnies reciprocal explicitly neutral Buffalo Memorial Auditorium. Neither source family is dispositive; retain competing site assertions, do not overwrite established Buffalo venue without stronger evidence. Frozen row TULSA-S1-1963-003: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv. Competing census values TEAM_A_HOME versus NEUTRAL.

### 107. DISCREPANCY-TULSA-S1-1964-021-SCORE

- Category: discrepancy
- Matchup: tulsa vs xavier
- Date: 1965-02-16
- Field: score
- Source value: `81-65`
- Canonical value: `80-65`
- Evidence: xavier 1965-02-16: 80-65
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Both compiled team schedules agree Tulsa 81-65 Xavier, Feb 16 1965; compiled series and Xavier reciprocal 80-65. Recommend 81-65 supported by both schedules, not contemporary proof. https://www.sports-reference.com/cbb/schools/tulsa/men/1965-schedule.html ; https://www.sports-reference.com/cbb/schools/xavier/men/1965-schedule.html ; https://www.mcubed.net/ncaab/series/tulsa/xav.shtml Frozen Tulsa row TULSA-S1-1964-021: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv; reciprocal evidence https://github.com/pollackelliott/college-basketball-history/blob/4384d903c94c620e18f2a98a1b312d232eb57444/schools/xavier/source-games.csv. Census competing values: 81-65 versus 80-65.

### 108. IDENTITY-TULSA-S1-1965-010

- Category: identity
- Matchup: tulsa vs washington
- Dates: source 1965-12-27; canonical 1965-12-28
- Field: game_identity
- Source value: `date=1965-12-27; score=92-67`
- Canonical value: `CBBG-0079135`
- Evidence: CBBG-0079135 1965-1966 1965-12-28 92-76 sources=washington
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0079135`
- Basis: washington-1402 Dec 28 neutral 76-92 loss, Tulsa Dec 27 Honolulu 92-67 win. One same-season meeting, adjacent dates, identical Tulsa score, both neutral, probable opponent-score digit transposition. Retain competing values.

### 109. CONDITIONAL-DISCREPANCY-TULSA-S1-1965-010-CBBG-0079135-GAME_DATE

- Category: discrepancy
- Matchup: tulsa vs washington
- Dates: source 1965-12-27; canonical 1965-12-28
- Field: game_date
- Source value: `1965-12-27`
- Canonical value: `1965-12-28`
- Evidence: washington 1965-12-28: 1965-12-28
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Frozen Tulsa Dec 27 agrees compiled season schedule Mon Dec 27, Honolulu neutral (https://www.sports-reference.com/cbb/schools/tulsa/men/1966-schedule.html); Washington accepted Dec 28 and mcubed Dec 28. Recommend Dec 27 provisionally; preserve conflict. Frozen row TULSA-S1-1965-010: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv. Competing census values 1965-12-27 versus 1965-12-28.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0079135`

### 110. CONDITIONAL-DISCREPANCY-TULSA-S1-1965-010-CBBG-0079135-SCORE

- Category: discrepancy
- Matchup: tulsa vs washington
- Dates: source 1965-12-27; canonical 1965-12-28
- Field: score
- Source value: `92-67`
- Canonical value: `92-76`
- Evidence: washington 1965-12-28: 92-76
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Washington accepted 76-92 loss, both compiled season and series agree Tulsa 92-76 (https://www.sports-reference.com/cbb/schools/tulsa/men/1966-schedule.html ; https://www.mcubed.net/ncaab/series/tulsa/wa.shtml). Frozen 92-67 remains literal. Frozen row TULSA-S1-1965-010: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv. Competing census values 92-67 versus 92-76.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0079135`

### 111. DISCREPANCY-TULSA-S1-1965-024-SCORE

- Category: discrepancy
- Matchup: louisville vs tulsa
- Date: 1966-02-17
- Field: score
- Source value: `84-50`
- Canonical value: `64-50`
- Evidence: louisville 1966-02-17: 64-50
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Louisville accepted 64-50 and compiled series confirms Feb 17 1966 64-50; frozen 84-50. https://www.mcubed.net/ncaab/series/tulsa/louisvil.shtml ; retain competing literal. Frozen Tulsa row TULSA-S1-1965-024: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv; reciprocal evidence https://github.com/pollackelliott/college-basketball-history/blob/4384d903c94c620e18f2a98a1b312d232eb57444/schools/louisville/source-games.csv. Census competing values: 84-50 versus 64-50.

### 112. DISCREPANCY-TULSA-S1-1966-004-SCORE

- Category: discrepancy
- Matchup: colorado-state vs tulsa
- Date: 1966-12-10
- Field: score
- Source value: `65-77`
- Canonical value: `64-77`
- Evidence: colorado-state 1966-12-10: 64-77
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Colorado State official schedule and opponent history say 64-77, supported by compiled season; alternate compiled series says 65-77. Prefer official reciprocal corroborated by compiled season; keep frozen 65-77 assertion. https://csurams.com/sports/mens-basketball/schedule/1966-67 ; https://www.sports-reference.com/cbb/schools/tulsa/men/1967-schedule.html ; https://www.mcubed.net/ncaab/series/tulsa/cost.shtml Frozen Tulsa row TULSA-S1-1966-004: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv; reciprocal evidence https://github.com/pollackelliott/college-basketball-history/blob/4384d903c94c620e18f2a98a1b312d232eb57444/schools/colorado-state/source-games.csv. Census competing values: 65-77 versus 64-77.

### 113. DISCREPANCY-TULSA-S1-1967-006-GAME_DATE

- Category: discrepancy
- Matchup: tennessee vs tulsa
- Dates: source 1967-12-15; canonical 1967-12-16
- Field: game_date
- Source value: `1967-12-15`
- Canonical value: `1967-12-16`
- Evidence: tennessee 1967-12-16: 1967-12-16
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Both compiled Tulsa schedule and compiled series date Tennessee game Dec 16, 1967, 56-48 Tennessee, agreeing with TENRAW-01121; frozen Dec 15. https://www.sports-reference.com/cbb/schools/tulsa/men/1968-schedule.html ; https://mcubed.net/ncaab/yearly/tulsa/1968.shtml Frozen Tulsa row TULSA-S1-1967-006: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv; reciprocal evidence https://github.com/pollackelliott/college-basketball-history/blob/4384d903c94c620e18f2a98a1b312d232eb57444/schools/tennessee/source-games.csv. Census competing values: 1967-12-15 versus 1967-12-16.

### 114. DISCREPANCY-TULSA-S1-1967-019-SCORE

- Category: discrepancy
- Matchup: cincinnati vs tulsa
- Date: 1968-02-17
- Field: score
- Source value: `75-58`
- Canonical value: `75-68`
- Evidence: cincinnati 1968-02-17: 75-68
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Compiled season supports frozen 58-75; compiled series supports Cincinnati 75-68. No independent game-day result established. https://www.sports-reference.com/cbb/schools/tulsa/men/1968-schedule.html ; https://mcubed.net/ncaab/yearly/tulsa/1968.shtml Frozen Tulsa row TULSA-S1-1967-019: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv; reciprocal evidence https://github.com/pollackelliott/college-basketball-history/blob/4384d903c94c620e18f2a98a1b312d232eb57444/schools/cincinnati/source-games.csv. Census competing values: 75-58 versus 75-68.

### 115. DISCREPANCY-TULSA-S1-1968-019-SCORE

- Category: discrepancy
- Matchup: saint-louis vs tulsa
- Date: 1969-02-05
- Field: score
- Source value: `66-80`
- Canonical value: `66-89`
- Evidence: saint-louis 1969-02-05: 66-89
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Distinct Jan 13 1969 89-66 Tulsa win away and Feb 5 80-66 home win are independently differentiated by Tulsa 2025-26 opponent series search excerpt and compiled schedule https://www.sports-reference.com/cbb/schools/tulsa/men/1969-schedule.html . SLU duplicate 89-66 values for both meetings are contradicted; recommend 80-66 Feb 5. Frozen row TULSA-S1-1968-019: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv. Competing census values 66-80 versus 66-89.

### 116. DISCREPANCY-TULSA-S1-1968-019-SITE_TYPE

- Category: discrepancy
- Matchup: saint-louis vs tulsa
- Date: 1969-02-05
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: saint-louis 1969-02-05: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Tulsa frozen Feb 5 Fairground Pavilion agrees compiled schedule explicitly Tulsa home Expo Square Pavilion; Jan 13 was separately at Saint Louis. https://www.sports-reference.com/cbb/schools/tulsa/men/1969-schedule.html ; https://www.mcubed.net/ncaab/series/tulsa/stlouis.shtml . Preserve SLU competing home assertion. Frozen row TULSA-S1-1968-019: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv. Competing census values TEAM_B_HOME versus TEAM_A_HOME.

### 117. DISCREPANCY-TULSA-S1-1969-003-SITE_TYPE

- Category: discrepancy
- Matchup: san-jose-state vs tulsa
- Date: 1969-12-06
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: san-jose-state 1969-12-06: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Frozen Tulsa at San Jose State and compiled Spartans schedule lists home Spartan Gym Dec 6, 1969 76-81 loss. https://www.sports-reference.com/cbb/schools/san-jose-state/men/1970-schedule.html . SJSU accepted row erroneously labels away according to corroborating compilation; retain literal. Frozen row TULSA-S1-1969-003: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv. Competing census values TEAM_A_HOME versus TEAM_B_HOME.

### 118. DISCREPANCY-TULSA-S1-1969-019-GAME_DATE

- Category: discrepancy
- Matchup: saint-louis vs tulsa
- Dates: source 1970-02-04; canonical 1970-02-05
- Field: game_date
- Source value: `1970-02-04`
- Canonical value: `1970-02-05`
- Evidence: saint-louis 1970-02-05: 1970-02-05
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Compiled season lists Feb 5, 1970, 63-79 Tulsa at Saint Louis, matching accepted reciprocal; frozen Feb 4. https://mcubed.net/ncaab/yearly/tulsa/1970.shtml Frozen Tulsa row TULSA-S1-1969-019: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv; reciprocal evidence https://github.com/pollackelliott/college-basketball-history/blob/4384d903c94c620e18f2a98a1b312d232eb57444/schools/saint-louis/source-games.csv. Census competing values: 1970-02-04 versus 1970-02-05.

### 119. DISCREPANCY-TULSA-S1-1969-021-GAME_DATE

- Category: discrepancy
- Matchup: louisville vs tulsa
- Dates: source 1970-02-11; canonical 1970-02-12
- Field: game_date
- Source value: `1970-02-11`
- Canonical value: `1970-02-12`
- Evidence: louisville 1970-02-12: 1970-02-12
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Compiled season lists Feb 12, 1970, 67-77 Tulsa home vs Louisville, matching accepted reciprocal; frozen Feb 11. https://mcubed.net/ncaab/yearly/tulsa/1970.shtml Frozen Tulsa row TULSA-S1-1969-021: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv; reciprocal evidence https://github.com/pollackelliott/college-basketball-history/blob/4384d903c94c620e18f2a98a1b312d232eb57444/schools/louisville/source-games.csv. Census competing values: 1970-02-11 versus 1970-02-12.

### 120. DISCREPANCY-TULSA-S1-1969-022-GAME_DATE

- Category: discrepancy
- Matchup: cincinnati vs tulsa
- Dates: source 1970-02-13; canonical 1970-02-14
- Field: game_date
- Source value: `1970-02-13`
- Canonical value: `1970-02-14`
- Evidence: cincinnati 1970-02-14: 1970-02-14
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Compiled season lists Feb 14, 1970, 68-72 Tulsa home vs Cincinnati, matching accepted reciprocal; frozen Feb 13. https://mcubed.net/ncaab/yearly/tulsa/1970.shtml Frozen Tulsa row TULSA-S1-1969-022: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv; reciprocal evidence https://github.com/pollackelliott/college-basketball-history/blob/4384d903c94c620e18f2a98a1b312d232eb57444/schools/cincinnati/source-games.csv. Census competing values: 1970-02-13 versus 1970-02-14.

### 121. DISCREPANCY-TULSA-S1-1972-018-SCORE

- Category: discrepancy
- Matchup: saint-louis vs tulsa
- Date: 1973-02-01
- Field: score
- Source value: `68-64`
- Canonical value: `69-64`
- Evidence: saint-louis 1973-02-01: 69-64
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Compiled Tulsa schedule 64-69 Feb 1 1973 agrees SLU reciprocal; compiled series supports 64-68. Prefer existing reciprocal supported by schedule; preserve frozen variant. https://www.sports-reference.com/cbb/schools/tulsa/men/1973-schedule.html ; https://www.mcubed.net/ncaab/series/tulsa/stlouis.shtml Frozen Tulsa row TULSA-S1-1972-018: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv; reciprocal evidence https://github.com/pollackelliott/college-basketball-history/blob/4384d903c94c620e18f2a98a1b312d232eb57444/schools/saint-louis/source-games.csv. Census competing values: 68-64 versus 69-64.

### 122. DISCREPANCY-TULSA-S1-1973-018-SCORE

- Category: discrepancy
- Matchup: saint-louis vs tulsa
- Date: 1974-01-31
- Field: score
- Source value: `63-74`
- Canonical value: `64-73`
- Evidence: saint-louis 1974-01-31: 64-73
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Compiled season supports Tulsa 74-63; compiled series supports SLU reciprocal 64-73. Both score components differ by one, same Tulsa victory; no independent game-day tie-breaker. https://www.sports-reference.com/cbb/schools/tulsa/men/1974-schedule.html ; https://www.mcubed.net/ncaab/series/tulsa/stlouis.shtml Frozen Tulsa row TULSA-S1-1973-018: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv; reciprocal evidence https://github.com/pollackelliott/college-basketball-history/blob/4384d903c94c620e18f2a98a1b312d232eb57444/schools/saint-louis/source-games.csv. Census competing values: 63-74 versus 64-73.

### 123. DISCREPANCY-TULSA-S1-1974-009-GAME_DATE

- Category: discrepancy
- Matchup: san-jose-state vs tulsa
- Dates: source 1974-12-27; canonical 1974-12-28
- Field: game_date
- Source value: `1974-12-27`
- Canonical value: `1974-12-28`
- Evidence: san-jose-state 1974-12-28: 1974-12-28
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: San Jose State accepted Dec 28 neutral 74-82 and compiled SJSU schedule agree Dec 28. Frozen Dec 27. https://www.sports-reference.com/cbb/schools/san-jose-state/men/1975-schedule.html Frozen Tulsa row TULSA-S1-1974-009: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv; reciprocal evidence https://github.com/pollackelliott/college-basketball-history/blob/4384d903c94c620e18f2a98a1b312d232eb57444/schools/san-jose-state/source-games.csv. Census competing values: 1974-12-27 versus 1974-12-28.

### 124. DISCREPANCY-TULSA-S1-1974-022-SCORE

- Category: discrepancy
- Matchup: louisville vs tulsa
- Date: 1975-02-08
- Field: score
- Source value: `77-84`
- Canonical value: `77-82`
- Evidence: louisville 1975-02-08: 77-82
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Tulsa official retrospective independently repeats 84-77 over #3 Louisville Feb 8 1975 at Fairgrounds Pavilion, supporting frozen score vs Louisville accepted 77-82. https://tulsahurricane.com/news/2021/3/15/tulsa-hurricane-on-this-date . Preserve reciprocal. Frozen Tulsa row TULSA-S1-1974-022: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv; reciprocal evidence https://github.com/pollackelliott/college-basketball-history/blob/4384d903c94c620e18f2a98a1b312d232eb57444/schools/louisville/source-games.csv. Census competing values: 77-84 versus 77-82. Verified Tulsa Hall of Fame cites 84-77 https://tulsahurricane.com/sports/hall-of-fame/roster/ken-hayes/7641 and near-contemporary Oklahoma Eagle Feb 10 1977 recalls 84-77 https://gateway.okhistory.org/ark:/67531/metadc1805871/m1/22/ocr/ ; Louisville schedule 77-82 and mcubed 82-77 conflict, Sports Reference corroborates 84-77. Recommend Tulsa score.

### 125. DISCREPANCY-TULSA-S1-1975-008-SCORE

- Category: discrepancy
- Matchup: auburn vs tulsa
- Date: 1975-12-20
- Field: score
- Source value: `92-75`
- Canonical value: `92-74`
- Evidence: auburn 1975-12-20: 92-74
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Compiled season 74-92 agrees Auburn; alternate series supports frozen 75-92. Prefer existing reciprocal supported by compiled season, retain source discrepancy. https://www.sports-reference.com/cbb/schools/tulsa/men/1976-schedule.html ; https://mcubed.net/ncaab/yearly/tulsa/1976.shtml Frozen Tulsa row TULSA-S1-1975-008: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv; reciprocal evidence https://github.com/pollackelliott/college-basketball-history/blob/4384d903c94c620e18f2a98a1b312d232eb57444/schools/auburn/source-games.csv. Census competing values: 92-75 versus 92-74.

### 126. IDENTITY-TULSA-S1-1975-023

- Category: identity
- Matchup: tulsa vs louisville
- Dates: source 1976-02-19; canonical 1976-01-15;1976-02-17
- Field: game_identity
- Source value: `date=1976-02-19; score=90-98`
- Canonical value: `CBBG-0144534;CBBG-0144543`
- Evidence: CBBG-0144534 1975-1976 1976-01-15 78-68 sources=louisville; CBBG-0144543 1975-1976 1976-02-17 98-90 sources=louisville
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0144543`
- Basis: LOU-STG1-001317 Feb 17 at Louisville 98-90 OT exact reverse score and overtime; Tulsa Feb 19 at Louisville 90-98 OT. January candidate already matched separately.

### 127. CONDITIONAL-DISCREPANCY-TULSA-S1-1975-023-CBBG-0144534-GAME_DATE

- Category: conditional_discrepancy
- Matchup: louisville vs tulsa
- Dates: source 1976-02-19; canonical 1976-01-15
- Field: game_date
- Source value: `1976-02-19`
- Canonical value: `1976-01-15`
- Evidence: louisville 1976-01-15: 1976-01-15
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0144543
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0144534`

### 128. CONDITIONAL-DISCREPANCY-TULSA-S1-1975-023-CBBG-0144534-SCORE

- Category: conditional_discrepancy
- Matchup: louisville vs tulsa
- Dates: source 1976-02-19; canonical 1976-01-15
- Field: score
- Source value: `98-90`
- Canonical value: `78-68`
- Evidence: louisville 1976-01-15: 78-68
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0144543
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0144534`

### 129. CONDITIONAL-DISCREPANCY-TULSA-S1-1975-023-CBBG-0144534-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: louisville vs tulsa
- Dates: source 1976-02-19; canonical 1976-01-15
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: louisville 1976-01-15: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0144543
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0144534`

### 130. CONDITIONAL-DISCREPANCY-TULSA-S1-1975-023-CBBG-0144543-GAME_DATE

- Category: discrepancy
- Matchup: louisville vs tulsa
- Dates: source 1976-02-19; canonical 1976-02-17
- Field: game_date
- Source value: `1976-02-19`
- Canonical value: `1976-02-17`
- Evidence: louisville 1976-02-17: 1976-02-17
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Tulsa Feb 19 agrees compiled Tulsa schedule Thu Feb 19, 1976 loss 90-98 at Freedom Hall (https://www.sports-reference.com/cbb/schools/tulsa/men/1976-schedule.html). Louisville accepted Feb 17; exact score/overtime same event; preserve competing date. Frozen row TULSA-S1-1975-023: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv. Competing census values 1976-02-19 versus 1976-02-17.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0144543`

### 131. DISCREPANCY-TULSA-S1-1976-010-SCORE

- Category: discrepancy
- Matchup: creighton vs tulsa
- Date: 1977-01-04
- Field: score
- Source value: `86-75`
- Canonical value: `88-75`
- Evidence: creighton 1977-01-04: 88-75
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Compiled Creighton series 75-86 matches Tulsa, reciprocal Creighton 88-75. No independent game-day tie-breaker. https://www.mcubed.net/ncaab/series/tulsa/creighto.shtml Frozen Tulsa row TULSA-S1-1976-010: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv; reciprocal evidence https://github.com/pollackelliott/college-basketball-history/blob/4384d903c94c620e18f2a98a1b312d232eb57444/schools/creighton/source-games.csv. Census competing values: 86-75 versus 88-75.

### 132. DISCREPANCY-TULSA-S1-1976-016-SCORE

- Category: discrepancy
- Matchup: tulsa vs vcu
- Date: 1977-01-27
- Field: score
- Source value: `66-61`
- Canonical value: `66-60`
- Evidence: vcu 1977-01-27: 66-60
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Compiled Tulsa season 66-61 agrees frozen, VCU accepted 60-66. One point difference, no independent game-day tie-breaker. https://mcubed.net/ncaab/yearly/tulsa/1977.shtml Frozen Tulsa row TULSA-S1-1976-016: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv; reciprocal evidence https://github.com/pollackelliott/college-basketball-history/blob/4384d903c94c620e18f2a98a1b312d232eb57444/schools/vcu/source-games.csv. Census competing values: 66-61 versus 66-60.

### 133. DISCREPANCY-TULSA-S1-1977-003-SITE_TYPE

- Category: discrepancy
- Matchup: tulsa vs unlv
- Date: 1977-12-10
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: unlv 1977-12-10: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Tulsa says at UNLV Las Vegas, 103-104 2OT. Compiled Tulsa schedule lists away Las Vegas Convention Center and UNLV compiled series HOME, 104-103 (https://www.sports-reference.com/cbb/schools/tulsa/men/1978-schedule.html ; https://www.mcubed.net/ncaab/series/unlv/tulsa.shtml). Recommend UNLV HOME, no new building assignment from compiled evidence alone. Frozen row TULSA-S1-1977-003: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv. Competing census values TEAM_B_HOME versus TEAM_A_HOME.

### 134. DISCREPANCY-TULSA-S1-1979-008-SCORE

- Category: discrepancy
- Matchup: purdue vs tulsa
- Date: 1979-12-29
- Field: score
- Source value: `92-58`
- Canonical value: `82-58`
- Evidence: purdue 1979-12-29: 82-58
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Purdue accepted 82-58 win and compiled Tulsa season schedule confirms 58-82 at Mackey Arena Dec 29, 1979 (https://www.sports-reference.com/cbb/schools/tulsa/men/1980-schedule.html). Frozen Tulsa 58-92 remains literal. Frozen row TULSA-S1-1979-008: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv. Competing census values 92-58 versus 82-58.

### 135. DISCREPANCY-TULSA-S1-1982-031-SCORE

- Category: discrepancy
- Matchup: tcu vs tulsa
- Date: 1983-03-16
- Field: score
- Source value: `64-62`
- Canonical value: `78-62`
- Evidence: tcu 1983-03-16: 78-62
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Tulsa accepted NIT game 62-64, independently corroborated by TCU official NIT history (TCU 64 Tulsa 62, Mabee Center): https://gofrogs.com/documents/download/2019/3/25/35_NIT_vs_Creighton.pdf#page=40 ; TCU chronological reciprocal TCU-R-01509 says 78-62. Recommend 64-62, preserve raw conflicting assertion. Verified TCU 2019-20 guide p.145 indexed NIT history: TCU 64, Tulsa 62, Mabee Center, Tulsa OK. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/gofrogs.com/documents/2019/11/13/Media_Guide_5_online.pdf#page=145

### 136. DISCREPANCY-TULSA-S1-1982-031-SITE_TYPE

- Category: discrepancy
- Matchup: tcu vs tulsa
- Date: 1983-03-16
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: tcu 1983-03-16: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: TCU official NIT history explicitly Mabee Center, Tulsa: https://gofrogs.com/documents/download/2019/3/25/35_NIT_vs_Creighton.pdf#page=40 . Tulsa frozen home classification and building corroborated; TCU reciprocal chronological entry is inconsistent. Recommend Tulsa HOME, existing Mabee Center. Verified TCU 2019-20 guide p.145 indexed NIT history: TCU 64, Tulsa 62, Mabee Center, Tulsa OK. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/gofrogs.com/documents/2019/11/13/Media_Guide_5_online.pdf#page=145

### 137. DISCREPANCY-TULSA-S1-1993-002-SCORE

- Category: discrepancy
- Matchup: north-texas vs tulsa
- Date: 1993-12-01
- Field: score
- Source value: `62-72`
- Canonical value: `62-76`
- Evidence: north-texas 1993-12-01: 62-76
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: UNT accepted 62-76 loss and compiled Tulsa schedule Dec 1, 1993 confirms 76-62 at Super Pit (https://www.sports-reference.com/cbb/schools/tulsa/men/1994-schedule.html). Preserve frozen 72-62. Frozen row TULSA-S1-1993-002: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv. Competing census values 62-72 versus 62-76.

### 138. DISCREPANCY-TULSA-S1-1993-013-SCORE

- Category: discrepancy
- Matchup: creighton vs tulsa
- Date: 1994-01-15
- Field: score
- Source value: `59-75`
- Canonical value: `69-75`
- Evidence: creighton 1994-01-15: 69-75
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Tulsa 75-59 Jan 15, 1994 at Creighton; compiled Tulsa schedule confirms 75-59 at Omaha Civic Auditorium, Creighton accepted 69-75. https://www.sports-reference.com/cbb/schools/tulsa/men/1994-schedule.html . Retain competing Creighton literal. Frozen row TULSA-S1-1993-013: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv. Competing census values 59-75 versus 69-75.

### 139. DISCREPANCY-TULSA-S1-1996-021-GAME_DATE

- Category: discrepancy
- Matchup: smu vs tulsa
- Dates: source 1997-01-31; canonical 1997-01-30
- Field: game_date
- Source value: `1997-01-31`
- Canonical value: `1997-01-30`
- Evidence: smu 1997-01-30: 1997-01-30
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Both compiled team schedules match SMU Jan 30 1997 49-69 road loss, Tulsa Convention Center; frozen Jan 31. https://www.sports-reference.com/cbb/schools/tulsa/men/1997-schedule.html ; https://www.sports-reference.com/cbb/schools/southern-methodist/men/1997-schedule.html Frozen Tulsa row TULSA-S1-1996-021: https://github.com/pollackelliott/college-basketball-history/blob/a3a0bd082d564c31bfa95e5f2ace39fa160ee176/schools/tulsa/source-games.csv; reciprocal evidence https://github.com/pollackelliott/college-basketball-history/blob/4384d903c94c620e18f2a98a1b312d232eb57444/schools/smu/source-games.csv. Census competing values: 1997-01-31 versus 1997-01-30.

### 140. DISCREPANCY-TULSA-S1-2002-009-SCORE

- Category: discrepancy
- Matchup: iowa vs tulsa
- Date: 2002-12-28
- Field: score
- Source value: `67-63`
- Canonical value: `73-67`
- Evidence: iowa 2002-12-28: 73-67
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Iowa official retrospective explicitly road win 67-63 at Tulsa Dec 28 2002 https://hawkeyesports.com/news/2004/02/2/the-first-of-two-biggies ; compiled schedule agrees https://www.sports-reference.com/cbb/schools/tulsa/men/2003-schedule.html . Recommend 67-63 Iowa, preserve IOWARAW-02260 literal. Verified Iowa official 2004 and 2006 notes both explicitly report 67-63 road win; https://hawkeyesports.com/news/2006/02/12/iowa-hosts-michigan-state-tuesday ; Iowa media guide instead records 73-67, but agrees Tulsa locality. Preserve conflicting Iowa guide score.

### 141. DISCREPANCY-TULSA-S1-2002-009-SITE_TYPE

- Category: discrepancy
- Matchup: iowa vs tulsa
- Date: 2002-12-28
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: iowa 2002-12-28: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Iowa official retrospective explicitly road win at Tulsa https://hawkeyesports.com/news/2004/02/2/the-first-of-two-biggies ; Tulsa frozen and compiled schedule identify Reynolds Center https://www.sports-reference.com/cbb/schools/tulsa/men/2003-schedule.html . Recommend Tulsa HOME. Verified Iowa official 2004 and 2006 notes both explicitly report 67-63 road win; https://hawkeyesports.com/news/2006/02/12/iowa-hosts-michigan-state-tuesday ; Iowa media guide instead records 73-67, but agrees Tulsa locality. Preserve conflicting Iowa guide score.

### 142. IDENTITY-TULSA-S1-2008-002

- Category: identity
- Matchup: tulsa vs oklahoma-state
- Dates: source 2008-11-18; canonical 2008-11-20
- Field: game_identity
- Source value: `date=2008-11-18; score=73-91`
- Canonical value: `CBBG-0082126`
- Evidence: CBBG-0082126 2008-2009 2008-11-20 91-73 sources=oklahoma-state
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0082126`
- Basis: Exact score and site, Oklahoma State official box https://okstate.com/news/2008/11/21/Oklahoma_State_91_Tulsa_73 and contemporary Tulsa recap https://tulsahurricane.com/news/2008/11/20/Tulsa_Men_s_Basketball_Falls_to_Oklahoma_State establish Nov 20 2008 rather than guide Nov 18.

### 143. CONDITIONAL-DISCREPANCY-TULSA-S1-2008-002-CBBG-0082126-GAME_DATE

- Category: discrepancy
- Matchup: oklahoma-state vs tulsa
- Dates: source 2008-11-18; canonical 2008-11-20
- Field: game_date
- Source value: `2008-11-18`
- Canonical value: `2008-11-20`
- Evidence: oklahoma-state 2008-11-20: 2008-11-20
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Contemporary OSU box explicitly 11-20-08 in Stillwater and Tulsa contemporaneous recap dated 11/20/2008; https://okstate.com/news/2008/11/21/Oklahoma_State_91_Tulsa_73 ; https://tulsahurricane.com/news/2008/11/20/Tulsa_Men_s_Basketball_Falls_to_Oklahoma_State . Preserve literal source date.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0082126`

### 144. DISCREPANCY-TULSA-S1-2008-020-GAME_DATE

- Category: discrepancy
- Matchup: tulsa vs utep
- Dates: source 2009-01-23; canonical 2009-01-24
- Field: game_date
- Source value: `2009-01-23`
- Canonical value: `2009-01-24`
- Evidence: utep 2009-01-24: 2009-01-24
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Tulsa official schedule and C-USA schedule agree Jan 24 2009, 78-70 at UTEP: https://tulsahurricane.com/sports/mens-basketball/schedule/2008-09 ; https://conferenceusa.com/schedule.aspx?schedule=116 . Preserve frozen Jan 23 literal.

### 145. DISCREPANCY-TULSA-S1-2008-022-GAME_DATE

- Category: discrepancy
- Matchup: smu vs tulsa
- Dates: source 2009-01-30; canonical 2009-01-31
- Field: game_date
- Source value: `2009-01-30`
- Canonical value: `2009-01-31`
- Evidence: smu 2009-01-31: 2009-01-31
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Contemporary Tulsa recap Jan 31 2009 64-55 SMU https://tulsahurricane.com/news/2009/1/31/Tulsa_Tops_SMU_64_55 ; C-USA schedule concurs https://conferenceusa.com/schedule.aspx?schedule=116 .

### 146. DISCREPANCY-TULSA-S1-2022-006-GAME_DATE

- Category: discrepancy
- Matchup: oklahoma-state vs tulsa
- Dates: source 2022-11-26; canonical 2022-11-25
- Field: game_date
- Source value: `2022-11-26`
- Canonical value: `2022-11-25`
- Evidence: oklahoma-state 2022-11-25: 2022-11-25
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: OSU actual box https://okstate.com/sports/mens-basketball/stats/2022-23/tulsa/boxscore/15106 and Tulsa official opponent history https://tulsahurricane.com/sports/mbball/opponent-history/oklahoma-state/40 both Nov 25 2022. Preserve frozen Nov 26 literal.

### 147. DISCREPANCY-TULSA-S1-2022-012-SCORE

- Category: discrepancy
- Matchup: houston vs tulsa
- Date: 2022-12-28
- Field: score
- Source value: `89-50`
- Canonical value: `89-60`
- Evidence: houston 2022-12-28: 89-60
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Both institutions' actual boxes confirm Houston 89 Tulsa 50: https://tulsahurricane.com/sports/mens-basketball/stats/2022/houston/boxscore/14923 ; https://uhcougars.com/sports/mens-basketball/stats/2022/tulsa/boxscore/11957 . Recommend 89-50, retain reciprocal 89-60 evidence.

### 148. CANONICAL-SITE-PATCH-CBBG-0080485

- Category: canonical_site_patch
- Matchup: oklahoma-state vs tulsa
- Dates: source [unknown]; canonical 1909-02-20
- Field: site_metadata
- Source value: `[no target source row]`
- Canonical value: `{"site_city":"","site_state":"","site_type":"TEAM_B_HOME","venue_id":"","venue_key":""}`
- Evidence: Canonical target-HOME game is preserved only by reciprocal assertion(s) from oklahoma-state; documented target HOME chronology yields 0 candidate physical venue(s): no uniquely covering HOME venue relationship. An explicit owner-reviewed site patch is required rather than a chronology guess. This review applies only if no pending target identity is approved as a match to this canonical game.
- Recommended: `REVIEW_REQUIRED`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because target identity was matched to this canonical game: TULSA-S1-1908-003

### 149. ACCOMPLISHMENTS-TULSA

- Category: accomplishments
- Matchup: tulsa
- Date: [unknown]
- Field: program_accomplishments
- Source value: `{"best_finish_key":"ELITE_EIGHT","best_finish_year":"2000","conference_regular_season_championships":"11","conference_tournament_championships":"6","final_four_appearances":"0","national_championships":"0","ncaa_tournament_appearances":"16"}`
- Canonical value: `{"best_finish_key":"ELITE_EIGHT","best_finish_year":2000,"final_four_appearances":0,"national_championships":0,"ncaa_tournament_appearances":16}`
- Evidence: Canonical NCAA fields match; conference titles still require authoritative source verification.
- Recommended: `VERIFY_REFERENCE_VALUES`
- Decision: `VERIFY_REFERENCE_VALUES`
- Basis: Verified Tulsa official media guide quick facts: 11 regular-season titles (1955, 1984, 1985, 1987, 1994, 1995, 1999, 2000, 2002, 2014, 2020), 6 tournament titles (1982, 1984, 1986, 1996, 2003, 2014), 16 NCAA appearances, 2000 Elite Eight, zero Final Fours and championships. https://tulsahurricane.com/documents/download/2025/11/3/TU_MBB25_MG_Final.pdf#page=2 ; https://www.sports-reference.com/cbb/schools/tulsa/men/ . Verify existing values 11,6,16,0,0,ELITE_EIGHT,2000.

### 150. PUBLICATION-TULSA

- Category: publication
- Matchup: tulsa
- Date: [unknown]
- Field: public_page_enabled
- Source value: `No`
- Canonical value: `Yes`
- Evidence: 2,832 publication-eligible source rows; 2,832 top-level source rows; 14 identity reviews; 74 definite and 59 conditional discrepancies.
- Recommended: `ENABLE_PUBLIC_PAGE`
- Decision: `ENABLE_PUBLIC_PAGE`
- Basis: Only after consolidated owner approval, guarded seal/apply, Preview approval and independent Production proof; all 2832 INCEPTION+ rows preserved.
