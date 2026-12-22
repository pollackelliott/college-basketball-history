# south-florida onboarding review

Generated: 2026-12-22T15:11:10.688045+00:00
Input fingerprint: `c0cd91a129ef0d830f2509a359180ba04828411940d77efb05ce14582502def2`
Approved plan: `c4bd8dbc542d28b77d923605204dd52bf86b3e599ee8adcda2b328e1afe69e1d`

## Preflight summary

- Source rows: 1,628
- Publication-eligible rows: 1,628
- Top-level rows: 1,578
- Publication-excluded researched rows: 0
- Existing matches: 915
- New canonical games: 705
- Identity reviews: 8
- Safe enrichment fields: 2,025
- Discrepancies: 44
- Conditional discrepancies: 22
- Canonical-only site reviews: 0
- Affected existing public programs: alabama, arizona, auburn, baylor, boston-college, butler, byu, california, central-connecticut, cincinnati, clemson, colorado, colorado-state, creighton, davidson, dayton, depaul, duke, duquesne, fairleigh-dickinson, florida, florida-atlantic, florida-state, fordham, george-mason, george-washington, georgetown, georgia, grand-canyon, hawai-i, houston, indiana, iowa, iowa-state, kansas, kentucky, la-salle, long-island-university, louisville, loyola-chicago, marquette, maryland, memphis, miami, michigan, michigan-state, minnesota, mississippi-state, nc-state, nebraska, new-mexico, north-carolina, north-texas, notre-dame, ohio-state, oklahoma, oklahoma-state, ole-miss, oregon-state, penn-state, pittsburgh, providence, rhode-island, rice, richmond, rutgers, saint-joseph-s, saint-louis, san-jose-state, seton-hall, smu, south-carolina, st-bonaventure, st-john-s, syracuse, tcu, tennessee, texas, texas-a-m, texas-tech, tulane, tulsa, uab, ucf, ucla, uconn, unlv, usc, utah-state, utsa, vanderbilt, vcu, villanova, virginia, virginia-tech, wake-forest, washington-state, west-virginia, wichita-state, wisconsin, wyoming, xavier

## Blockers

- None.

## Warnings

- None.

## Non-substantive site-gap provenance

- None.

## Owner decisions

### 1. DISCREPANCY-USF-0063-SCORE

- Category: discrepancy
- Matchup: mississippi-state vs south-florida
- Date: 1974-01-10
- Field: score
- Source value: `86-82`
- Canonical value: `86-81`
- Evidence: mississippi-state 1974-01-10: 86-81
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Unresolved. MSU archive collection search result mentions 86-82 and the game but may conflate adjacent article; inspect exact article before citing as decisive. Secondary references conflict. ; https://scholarsjunction.msstate.edu/ua-reflectors-1965-1975/index.6.html ; https://www.sports-reference.com/cbb/schools/south-florida/men/1974-schedule.html

### 2. IDENTITY-USF-0101

- Category: identity
- Matchup: south-florida vs ucf
- Dates: source 1975-11-19; canonical 1975-11-29
- Field: game_identity
- Source value: `date=1975-11-19; score=94-76`
- Canonical value: `CBBG-0209879`
- Evidence: CBBG-0209879 1975-1976 1975-11-29 94-76 sources=ucf
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0209879`
- Basis: same season and exact score; date conflict; evidence checkpoint 380d10117149c57e3679ee325faaeb32ddb1ac8e.

### 3. CONDITIONAL-DISCREPANCY-USF-0101-CBBG-0209879-GAME_DATE

- Category: discrepancy
- Matchup: south-florida vs ucf
- Dates: source 1975-11-19; canonical 1975-11-29
- Field: game_date
- Source value: `1975-11-19`
- Canonical value: `1975-11-29`
- Evidence: ucf 1975-11-29: 1975-11-29
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Same game; USF official history confirms Nov 19, UCF source Nov 29; retain documented contradiction, prefer canonical pending contemporary evidence. ; https://gousfbulls.com/sports/mbball/opponent-history/ucf/34
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0209879`

### 4. DISCREPANCY-USF-0160-SITE_TYPE

- Category: discrepancy
- Matchup: south-florida vs west-virginia
- Date: 1977-12-10
- Field: site_type
- Source value: `NEUTRAL`
- Canonical value: `TEAM_A_HOME`
- Evidence: west-virginia 1977-12-10: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Both official schedules classify USF home / WVU away; St Petersburg supported by both; secondary results identify Bayfront Center. Frozen neutral event designation remains contrary evidence. https://gousfbulls.com/sports/mens-basketball/schedule/text/1977-78 ; https://wvusports.com/game-center/14750 ; https://www.sports-reference.com/cbb/schools/south-florida/men/1978-schedule.html

### 5. DISCREPANCY-USF-0211-SITE_TYPE

- Category: discrepancy
- Matchup: north-carolina vs south-florida
- Date: 1979-12-03
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `NEUTRAL`
- Evidence: north-carolina 1979-12-03: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: USF explicit Bayfront Center HOME and secondary results versus UNC Springfield neutral. https://gousfbulls.com/sports/mens-basketball/schedule/1979-80 ; https://www.sports-reference.com/cbb/schools/south-florida/men/1980-schedule.html

### 6. DISCREPANCY-USF-0241-SITE_TYPE

- Category: discrepancy
- Matchup: north-carolina vs south-florida
- Date: 1980-12-13
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: north-carolina 1980-12-13: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: UNC explicit Greensboro Coliseum neutral; USF away. Preserve exact reciprocal site and event classification. https://www.tarheeltimes.com/schedulebasketball-1980.aspx ; https://gousfbulls.com/news/2009/10/5/204807899

### 7. DISCREPANCY-USF-0267-SITE_TYPE

- Category: discrepancy
- Matchup: florida vs south-florida
- Date: 1981-12-04
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `NEUTRAL`
- Evidence: florida 1981-12-04: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: USF official HOME at Sun Dome, Florida explicit neutral Florida Four; recommend home, preserve competing classification. https://gousfbulls.com/sports/mens-basketball/schedule/text/1981-82

### 8. DISCREPANCY-USF-0268-SITE_TYPE

- Category: discrepancy
- Matchup: florida-state vs south-florida
- Date: 1981-12-05
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `NEUTRAL`
- Evidence: florida-state 1981-12-05: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: USF official HOME at Sun Dome, FSU neutral Florida Four; preserve conflicting FSU classification. https://gousfbulls.com/sports/mens-basketball/schedule/text/1981-82

### 9. DISCREPANCY-USF-0289-SITE_TYPE

- Category: discrepancy
- Matchup: long-island-university vs south-florida
- Dates: source 1982-02-17; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: long-island-university [unknown]: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: LIU prior owner-approved neutral against USF away Brooklyn; preserve both, no building inference.

### 10. IDENTITY-USF-0328

- Category: identity
- Matchup: south-florida vs long-island-university
- Dates: source 1983-12-03; canonical [unknown]
- Field: game_identity
- Source value: `date=1983-12-03; score=88-64`
- Canonical value: `CBBG-0170948`
- Evidence: CBBG-0170948 1983-1984 [unknown] 64-89 sources=long-island-university
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0170948`
- Basis: unique pair/season; LIU source undated and one-point discrepancy, corroborate; evidence checkpoint 380d10117149c57e3679ee325faaeb32ddb1ac8e.

### 11. CONDITIONAL-DISCREPANCY-USF-0328-CBBG-0170948-SCORE

- Category: discrepancy
- Matchup: long-island-university vs south-florida
- Dates: source 1983-12-03; canonical [unknown]
- Field: score
- Source value: `64-88`
- Canonical value: `64-89`
- Evidence: long-island-university [unknown]: 64-89
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Recommend USE_SOURCE, 88-64, official USF series and LIU secondary schedule agree; original LIU guide still contradictory. ; https://gousfbulls.com/sports/mbball/opponent-history/long-island/1360 ; https://www.sports-reference.com/cbb/schools/long-island-university/men/1984-schedule.html
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0170948`

### 12. DISCREPANCY-USF-0355-OVERTIME_PERIODS

- Category: discrepancy
- Matchup: long-island-university vs south-florida
- Dates: source 1984-11-30; canonical [unknown]
- Field: overtime_periods
- Source value: `0`
- Canonical value: `1`
- Evidence: long-island-university [unknown]: 1
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Recommend retain LIU explicit OT, USF series omits OT; no decisive contrary explicit evidence. ; https://gousfbulls.com/sports/mbball/opponent-history/long-island/1360

### 13. DISCREPANCY-USF-0358-OVERTIME_PERIODS

- Category: discrepancy
- Matchup: south-florida vs xavier
- Date: 1984-12-15
- Field: overtime_periods
- Source value: `0`
- Canonical value: `1`
- Evidence: xavier 1984-12-15: 1
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: 11-point margin unusual but not impossible. USF historical OT register needs exact comparison; hold uncertainty pending comparison of Xavier source and USF OT register. ; https://gousfbulls.com/news/2009/10/5/204807830

### 14. DISCREPANCY-USF-0360-SITE_TYPE

- Category: discrepancy
- Matchup: dayton vs south-florida
- Date: 1984-12-22
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: dayton 1984-12-22: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: USF official HOME Sun Dome; Dayton guide conflicts; both secondary schedules corroborate Tampa. https://gousfbulls.com/sports/mens-basketball/schedule/text/1984-85 ; https://www.sports-reference.com/cbb/schools/dayton/men/1985-schedule.html

### 15. IDENTITY-USF-0384

- Category: identity
- Matchup: south-florida vs cincinnati
- Dates: source 1985-11-23; canonical 1985-11-02
- Field: game_identity
- Source value: `date=1985-11-23; score=47-51`
- Canonical value: `CBBG-0122634`
- Evidence: CBBG-0122634 1985-1986 1985-11-02 51-47 sources=cincinnati
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0122634`
- Basis: same season and exact score; date conflict; evidence checkpoint 380d10117149c57e3679ee325faaeb32ddb1ac8e.

### 16. CONDITIONAL-DISCREPANCY-USF-0384-CBBG-0122634-GAME_DATE

- Category: discrepancy
- Matchup: cincinnati vs south-florida
- Dates: source 1985-11-23; canonical 1985-11-02
- Field: game_date
- Source value: `1985-11-23`
- Canonical value: `1985-11-02`
- Evidence: cincinnati 1985-11-02: 1985-11-02
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Recommend USE_SOURCE Nov 23; USF official schedule and both secondary team schedules corroborate. ; https://gousfbulls.com/sports/mens-basketball/schedule/text/1985-86 ; https://www.sports-reference.com/cbb/schools/cincinnati/men/1986-schedule.html
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0122634`

### 17. DISCREPANCY-USF-0401-SCORE

- Category: discrepancy
- Matchup: south-florida vs vcu
- Date: 1986-02-01
- Field: score
- Source value: `77-54`
- Canonical value: `77-67`
- Evidence: vcu 1986-02-01: 77-67
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Unresolved contradictory institutional scores; preserve both; no new corroboration verified.

### 18. DISCREPANCY-USF-0429-OVERTIME_PERIODS

- Category: discrepancy
- Matchup: south-florida vs vcu
- Date: 1987-01-31
- Field: overtime_periods
- Source value: `0`
- Canonical value: `1`
- Evidence: vcu 1987-01-31: 1
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Recommend keep explicit VCU OT unless direct competing evidence; original VCU source marks OT.

### 19. IDENTITY-USF-0474

- Category: identity
- Matchup: south-florida vs florida
- Dates: source 1989-01-07; canonical 1989-01-09
- Field: game_identity
- Source value: `date=1989-01-07; score=82-87`
- Canonical value: `CBBG-0019074`
- Evidence: CBBG-0019074 1988-1989 1989-01-09 87-82 sources=florida
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0019074`
- Basis: same season and exact score; date and overtime conflict; evidence checkpoint 380d10117149c57e3679ee325faaeb32ddb1ac8e.

### 20. CONDITIONAL-DISCREPANCY-USF-0474-CBBG-0019074-GAME_DATE

- Category: discrepancy
- Matchup: florida vs south-florida
- Dates: source 1989-01-07; canonical 1989-01-09
- Field: game_date
- Source value: `1989-01-07`
- Canonical value: `1989-01-09`
- Evidence: florida 1989-01-09: 1989-01-09
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Date unresolved; USF official historical OT register explicitly lists 1988-89 Florida loss 82-87 1OT; recommend USE_SOURCE OT. ; https://gousfbulls.com/news/2009/10/5/204807830
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0019074`

### 21. CONDITIONAL-DISCREPANCY-USF-0474-CBBG-0019074-OVERTIME_PERIODS

- Category: discrepancy
- Matchup: florida vs south-florida
- Dates: source 1989-01-07; canonical 1989-01-09
- Field: overtime_periods
- Source value: `1`
- Canonical value: `0`
- Evidence: florida 1989-01-09: 0
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Date unresolved; USF official historical OT register explicitly lists 1988-89 Florida loss 82-87 1OT; recommend USE_SOURCE OT. ; https://gousfbulls.com/news/2009/10/5/204807830
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0019074`

### 22. IDENTITY-USF-0475

- Category: identity
- Matchup: south-florida vs vcu
- Dates: source 1989-01-09; canonical 1989-01-11;1989-02-25
- Field: game_identity
- Source value: `date=1989-01-09; score=73-87`
- Canonical value: `CBBG-0203482;CBBG-0203498`
- Evidence: CBBG-0203482 1988-1989 1989-01-11 73-87 sources=vcu; CBBG-0203498 1988-1989 1989-02-25 70-78 sources=vcu
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0203482`
- Basis: exact score, both sources USF HOME; exclude CBBG-0203498 already matched by USF-0493; evidence checkpoint 380d10117149c57e3679ee325faaeb32ddb1ac8e.

### 23. CONDITIONAL-DISCREPANCY-USF-0475-CBBG-0203482-GAME_DATE

- Category: discrepancy
- Matchup: south-florida vs vcu
- Dates: source 1989-01-09; canonical 1989-01-11
- Field: game_date
- Source value: `1989-01-09`
- Canonical value: `1989-01-11`
- Evidence: vcu 1989-01-11: 1989-01-11
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Match CBBG-0203482 exact score; competing USF/VCU dates, coordinated Florida/VCU sequence suggests shifted dates but not proof. Preserve both; recommend canonical date pending independent evidence.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0203482`

### 24. CONDITIONAL-DISCREPANCY-USF-0475-CBBG-0203498-GAME_DATE

- Category: conditional_discrepancy
- Matchup: south-florida vs vcu
- Dates: source 1989-01-09; canonical 1989-02-25
- Field: game_date
- Source value: `1989-01-09`
- Canonical value: `1989-02-25`
- Evidence: vcu 1989-02-25: 1989-02-25
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0203482
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0203498`

### 25. CONDITIONAL-DISCREPANCY-USF-0475-CBBG-0203498-SCORE

- Category: conditional_discrepancy
- Matchup: south-florida vs vcu
- Dates: source 1989-01-09; canonical 1989-02-25
- Field: score
- Source value: `73-87`
- Canonical value: `70-78`
- Evidence: vcu 1989-02-25: 70-78
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0203482
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0203498`

### 26. CONDITIONAL-DISCREPANCY-USF-0475-CBBG-0203498-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: south-florida vs vcu
- Dates: source 1989-01-09; canonical 1989-02-25
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: vcu 1989-02-25: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0203482
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0203498`

### 27. DISCREPANCY-USF-0509-SCORE

- Category: discrepancy
- Matchup: central-connecticut vs south-florida
- Date: 1990-01-15
- Field: score
- Source value: `58-89`
- Canonical value: `59-89`
- Evidence: central-connecticut 1990-01-15: 59-89
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: USF official schedule confirms 89-58, CCSU source and secondary schedules 89-59; recommend retain canonical with explicit unresolved competing evidence. ; https://gousfbulls.com/sports/mens-basketball/schedule/text/1989-90 ; https://www.sports-reference.com/cbb/schools/central-connecticut-state/men/1990-schedule.html

### 28. DISCREPANCY-USF-0540-GAME_DATE

- Category: discrepancy
- Matchup: maryland vs south-florida
- Dates: source 1991-01-20; canonical 1991-01-19
- Field: game_date
- Source value: `1991-01-20`
- Canonical value: `1991-01-19`
- Evidence: maryland 1991-01-19: 1991-01-19
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Maryland source and secondary schedule support Jan 19; recommend retain canonical, conflict documented. ; https://www.sports-reference.com/cbb/schools/south-florida/men/1991-schedule.html

### 29. DISCREPANCY-USF-0565-SITE_TYPE

- Category: discrepancy
- Matchup: iowa vs south-florida
- Date: 1991-12-28
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `NEUTRAL`
- Evidence: iowa 1991-12-28: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: USF retrospective expressly calls Iowa victory home, Iowa source neutral; preserve tournament and exact arena. https://gousfbulls.com/news/2023/1/19/mens-basketball-alumni-day-remembering-the-1991-92-ncaa-tournament-team

### 30. DISCREPANCY-USF-0567-SCORE

- Category: discrepancy
- Matchup: south-florida vs tcu
- Date: 1992-01-04
- Field: score
- Source value: `78-67`
- Canonical value: `76-67`
- Evidence: tcu 1992-01-04: 76-67
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: USF coach year-by-year supports 78-67; TCU 2002 advance notes explicitly say 76-67 for 1992 matchup. Recommend retain canonical, explicit unresolved historical conflict. ; https://gousfbulls.com/sports/2009/10/5/204807734 ; https://gofrogs.com/news/2002/1/4/tcu_prepares_for_c_usa_opener_at_south_florida

### 31. IDENTITY-USF-0574

- Category: identity
- Matchup: south-florida vs virginia-tech
- Dates: source 1992-02-01; canonical 1992-01-29;1992-02-19
- Field: game_identity
- Source value: `date=1992-02-01; score=64-52`
- Canonical value: `CBBG-0136733;CBBG-0136738`
- Evidence: CBBG-0136733 1991-1992 1992-01-29 64-52 sources=virginia-tech; CBBG-0136738 1991-1992 1992-02-19 75-62 sources=virginia-tech
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0136733`
- Basis: exact score and USF HOME; evidence checkpoint 380d10117149c57e3679ee325faaeb32ddb1ac8e.

### 32. CONDITIONAL-DISCREPANCY-USF-0574-CBBG-0136733-GAME_DATE

- Category: discrepancy
- Matchup: south-florida vs virginia-tech
- Dates: source 1992-02-01; canonical 1992-01-29
- Field: game_date
- Source value: `1992-02-01`
- Canonical value: `1992-01-29`
- Evidence: virginia-tech 1992-01-29: 1992-01-29
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Identities exact score/site, dates conflicting official records; use canonical dates provisionally and preserve USF explicit dates; seek contemporary confirmation only if bounded obvious path. ; https://gousfbulls.com/sports/mens-basketball/opponent-history/virginia-tech/208 ; https://stats.hokiesports.com/mbasketball/records/schedule.html
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0136733`

### 33. CONDITIONAL-DISCREPANCY-USF-0574-CBBG-0136738-GAME_DATE

- Category: conditional_discrepancy
- Matchup: south-florida vs virginia-tech
- Dates: source 1992-02-01; canonical 1992-02-19
- Field: game_date
- Source value: `1992-02-01`
- Canonical value: `1992-02-19`
- Evidence: virginia-tech 1992-02-19: 1992-02-19
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0136733
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0136738`

### 34. CONDITIONAL-DISCREPANCY-USF-0574-CBBG-0136738-SCORE

- Category: conditional_discrepancy
- Matchup: south-florida vs virginia-tech
- Dates: source 1992-02-01; canonical 1992-02-19
- Field: score
- Source value: `64-52`
- Canonical value: `75-62`
- Evidence: virginia-tech 1992-02-19: 75-62
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0136733
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0136738`

### 35. CONDITIONAL-DISCREPANCY-USF-0574-CBBG-0136738-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: south-florida vs virginia-tech
- Dates: source 1992-02-01; canonical 1992-02-19
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: virginia-tech 1992-02-19: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0136733
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0136738`

### 36. IDENTITY-USF-0580

- Category: identity
- Matchup: south-florida vs virginia-tech
- Dates: source 1992-02-22; canonical 1992-01-29;1992-02-19
- Field: game_identity
- Source value: `date=1992-02-22; score=75-62`
- Canonical value: `CBBG-0136733;CBBG-0136738`
- Evidence: CBBG-0136733 1991-1992 1992-01-29 64-52 sources=virginia-tech; CBBG-0136738 1991-1992 1992-02-19 75-62 sources=virginia-tech
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0136738`
- Basis: exact score and Virginia Tech HOME; evidence checkpoint 380d10117149c57e3679ee325faaeb32ddb1ac8e.

### 37. CONDITIONAL-DISCREPANCY-USF-0580-CBBG-0136733-GAME_DATE

- Category: conditional_discrepancy
- Matchup: south-florida vs virginia-tech
- Dates: source 1992-02-22; canonical 1992-01-29
- Field: game_date
- Source value: `1992-02-22`
- Canonical value: `1992-01-29`
- Evidence: virginia-tech 1992-01-29: 1992-01-29
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0136738
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0136733`

### 38. CONDITIONAL-DISCREPANCY-USF-0580-CBBG-0136733-SCORE

- Category: conditional_discrepancy
- Matchup: south-florida vs virginia-tech
- Dates: source 1992-02-22; canonical 1992-01-29
- Field: score
- Source value: `75-62`
- Canonical value: `64-52`
- Evidence: virginia-tech 1992-01-29: 64-52
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0136738
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0136733`

### 39. CONDITIONAL-DISCREPANCY-USF-0580-CBBG-0136733-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: south-florida vs virginia-tech
- Dates: source 1992-02-22; canonical 1992-01-29
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: virginia-tech 1992-01-29: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0136738
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0136733`

### 40. CONDITIONAL-DISCREPANCY-USF-0580-CBBG-0136738-GAME_DATE

- Category: discrepancy
- Matchup: south-florida vs virginia-tech
- Dates: source 1992-02-22; canonical 1992-02-19
- Field: game_date
- Source value: `1992-02-22`
- Canonical value: `1992-02-19`
- Evidence: virginia-tech 1992-02-19: 1992-02-19
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Identities exact score/site, dates conflicting official records; use canonical dates provisionally and preserve USF explicit dates; seek contemporary confirmation only if bounded obvious path. ; https://gousfbulls.com/sports/mens-basketball/opponent-history/virginia-tech/208 ; https://stats.hokiesports.com/mbasketball/records/schedule.html
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0136738`

### 41. IDENTITY-USF-0596

- Category: identity
- Matchup: south-florida vs virginia-tech
- Dates: source 1993-01-16; canonical 1993-01-05;1993-02-13
- Field: game_identity
- Source value: `date=1993-01-16; score=62-74`
- Canonical value: `CBBG-0136751;CBBG-0136761`
- Evidence: CBBG-0136751 1992-1993 1993-01-05 62-74 sources=virginia-tech; CBBG-0136761 1992-1993 1993-02-13 77-50 sources=virginia-tech
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0136751`
- Basis: exact score and Virginia Tech HOME; exclude CBBG-0136761 already matched by USF-0604; evidence checkpoint 380d10117149c57e3679ee325faaeb32ddb1ac8e.

### 42. CONDITIONAL-DISCREPANCY-USF-0596-CBBG-0136751-GAME_DATE

- Category: discrepancy
- Matchup: south-florida vs virginia-tech
- Dates: source 1993-01-16; canonical 1993-01-05
- Field: game_date
- Source value: `1993-01-16`
- Canonical value: `1993-01-05`
- Evidence: virginia-tech 1993-01-05: 1993-01-05
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Identities exact score/site, dates conflicting official records; use canonical dates provisionally and preserve USF explicit dates; seek contemporary confirmation only if bounded obvious path. ; https://gousfbulls.com/sports/mens-basketball/opponent-history/virginia-tech/208 ; https://stats.hokiesports.com/mbasketball/records/schedule.html
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0136751`

### 43. CONDITIONAL-DISCREPANCY-USF-0596-CBBG-0136761-GAME_DATE

- Category: conditional_discrepancy
- Matchup: south-florida vs virginia-tech
- Dates: source 1993-01-16; canonical 1993-02-13
- Field: game_date
- Source value: `1993-01-16`
- Canonical value: `1993-02-13`
- Evidence: virginia-tech 1993-02-13: 1993-02-13
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0136751
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0136761`

### 44. CONDITIONAL-DISCREPANCY-USF-0596-CBBG-0136761-SCORE

- Category: conditional_discrepancy
- Matchup: south-florida vs virginia-tech
- Dates: source 1993-01-16; canonical 1993-02-13
- Field: score
- Source value: `62-74`
- Canonical value: `77-50`
- Evidence: virginia-tech 1993-02-13: 77-50
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0136751
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0136761`

### 45. CONDITIONAL-DISCREPANCY-USF-0596-CBBG-0136761-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: south-florida vs virginia-tech
- Dates: source 1993-01-16; canonical 1993-02-13
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: virginia-tech 1993-02-13: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0136751
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0136761`

### 46. CONDITIONAL-DISCREPANCY-USF-0596-CBBG-0136761-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: south-florida vs virginia-tech
- Dates: source 1993-01-16; canonical 1993-02-13
- Field: result_winner_team_key
- Source value: `virginia-tech`
- Canonical value: `south-florida`
- Evidence: virginia-tech 1993-02-13: south-florida
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0136751
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0136761`

### 47. DISCREPANCY-USF-0625-SITE_TYPE

- Category: discrepancy
- Matchup: florida vs south-florida
- Date: 1994-01-11
- Field: site_type
- Source value: `NEUTRAL`
- Canonical value: `TEAM_B_HOME`
- Evidence: florida 1994-01-11: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Frozen exact neutral GAME_SITE at ThunderDome, St Petersburg. Florida away classification conflicts.

### 48. DISCREPANCY-USF-0653-SITE_TYPE

- Category: discrepancy
- Matchup: florida-atlantic vs south-florida
- Date: 1995-01-21
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: florida-atlantic 1995-01-21: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Both institutions say away, USF explicit Boca Raton, secondary results support FAU home but name Palm Beach Community College Gym. Do not infer normal home building. https://gousfbulls.com/sports/mens-basketball/opponent-history/florida-atlantic-university/62 ; https://fausports.com/sports/mbball/opponent-history/university-of-south-florida/193 ; https://www.sports-reference.com/cbb/schools/florida-atlantic/men/1995-schedule.html

### 49. DISCREPANCY-USF-0813-GAME_TYPE

- Category: discrepancy
- Matchup: new-mexico vs south-florida
- Date: 2000-03-15
- Field: game_type
- Source value: `NIT`
- Canonical value: `POSTSEASON`
- Evidence: new-mexico 2000-03-15: POSTSEASON
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Recommend USE_SOURCE NIT; official Arizona State NIT schedule confirms USF at New Mexico. ; https://thesundevils.com/2000-nit-schedule

### 50. DISCREPANCY-USF-0818-SITE_TYPE

- Category: discrepancy
- Matchup: fordham vs south-florida
- Date: 2000-12-02
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: fordham 2000-12-02: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Fordham MSG2 literal identifies 1968 Garden neutral, USF away Bronx conflicts. Reuse registered exact building.

### 51. DISCREPANCY-USF-0845-SCORE

- Category: discrepancy
- Matchup: fordham vs south-florida
- Date: 2001-11-19
- Field: score
- Source value: `84-104`
- Canonical value: `84-101`
- Evidence: fordham 2001-11-19: 84-101
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Recommend USE_SOURCE 104-84. Both institutions agree, Fordham original season stats list exact score. ; https://gousfbulls.com/sports/mbball/opponent-history/fordham/67 ; https://static.fordhamsports.com/custompages/stats/mbb/2001-02/TEAMSTAT.HTM

### 52. DISCREPANCY-USF-0868-GAME_DATE

- Category: discrepancy
- Matchup: houston vs south-florida
- Dates: source 2002-02-13; canonical 2002-02-12
- Field: game_date
- Source value: `2002-02-13`
- Canonical value: `2002-02-12`
- Evidence: houston 2002-02-12: 2002-02-12
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Recommend KEEP_CANONICAL Feb 12. Houston contemporary report and TCU advance corroborate Tuesday. ; https://uhcougars.com/news/2002/2/12/houston_beats_south_florida_91_75 ; https://gofrogs.com/news/2002/2/15/men_s_basketball_set_to_host_south_florida

### 53. DISCREPANCY-USF-0906-GAME_DATE

- Category: discrepancy
- Matchup: florida-atlantic vs south-florida
- Dates: source 2003-11-20; canonical 2003-11-21
- Field: game_date
- Source value: `2003-11-20`
- Canonical value: `2003-11-21`
- Evidence: florida-atlantic 2003-11-21: 2003-11-21
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Recommend KEEP_CANONICAL Nov 21; FAU official contemporary box. ; https://fausports.com/news/2003/11/21/USF_79_FAU_66

### 54. DISCREPANCY-USF-1004-SITE_TYPE

- Category: discrepancy
- Matchup: south-florida vs wake-forest
- Date: 2006-12-29
- Field: site_type
- Source value: `NEUTRAL`
- Canonical value: `TEAM_A_HOME`
- Evidence: wake-forest 2006-12-29: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Frozen exact neutral GAME_SITE and USF attendance records, opponent doubleheader preview; preserve neutral. https://gousfbulls.com/news/2010/4/1/204920468 ; https://godeacs.com/news/2006/12/26/Deacons_Back_In_Action_Friday_vs_South_Florida_On_ESPN2

### 55. DISCREPANCY-USF-1040-SITE_TYPE

- Category: discrepancy
- Matchup: south-florida vs west-virginia
- Date: 2008-01-20
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: west-virginia 2008-01-20: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Frozen exact HOME assignment Tampa Forum; WVU neutral, same physical building. https://gousfbulls.com/news/2008/1/18/1371454

### 56. DISCREPANCY-USF-1223-SITE_TYPE

- Category: discrepancy
- Matchup: george-mason vs south-florida
- Date: 2013-12-04
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: george-mason 2013-12-04: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Both institutional series GMU home Fairfax; contemporary preview Patriot Center and accepted Mason home chronology. https://gomason.com/sports/mens-basketball/opponent-history/south-florida/215 ; https://gousfbulls.com/sports/mens-basketball/opponent-history/george-mason-university/70 ; https://www.connect2mason.com/node/5166

### 57. DISCREPANCY-USF-1304-GAME_DATE

- Category: discrepancy
- Matchup: cincinnati vs south-florida
- Dates: source 2016-02-05; canonical 2016-02-04
- Field: game_date
- Source value: `2016-02-05`
- Canonical value: `2016-02-04`
- Evidence: cincinnati 2016-02-04: 2016-02-04
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Recommend KEEP_CANONICAL Feb 4, both official sources. ; https://gousfbulls.com/sports/mens-basketball/opponent-history/cincinnati/37 ; https://gobearcats.com/news/2016/02/4/caupain-clark-tally-double-doubles-in-88-57-win

### 58. DISCREPANCY-USF-1311-GAME_DATE

- Category: discrepancy
- Matchup: south-florida vs tulsa
- Dates: source 2016-03-05; canonical 2016-03-04
- Field: game_date
- Source value: `2016-03-05`
- Canonical value: `2016-03-04`
- Evidence: tulsa 2016-03-04: 2016-03-04
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Recommend USE_SOURCE Mar 5; both official box scores. ; https://gousfbulls.com/sports/mens-basketball/stats/2015-16/tulsa/boxscore/7921 ; https://tulsahurricane.com/sports/mens-basketball/stats/2015-16/usf/boxscore/7685

### 59. DISCREPANCY-USF-1451-SCORE

- Category: discrepancy
- Matchup: cincinnati vs south-florida
- Date: 2020-12-16
- Field: score
- Source value: `71-74`
- Canonical value: `68-83`
- Evidence: cincinnati 2020-12-16: 68-83
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Recommend USE_SOURCE 74-71. USF contemporary box confirms. ; https://gousfbulls.com/sports/mens-basketball/stats/2020/cincinnati/boxscore/11735

### 60. DISCREPANCY-USF-1464-GAME_DATE

- Category: discrepancy
- Matchup: south-florida vs wichita-state
- Dates: source 2021-03-06; canonical 2021-03-07
- Field: game_date
- Source value: `2021-03-06`
- Canonical value: `2021-03-07`
- Evidence: wichita-state 2021-03-07: 2021-03-07
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Recommend USE_SOURCE Mar 6, both official contemporaneous accounts. ; https://gousfbulls.com/news/2021/3/6/mens-basketball-bulls-fall-short-at-wichita-state-in-regular-season-finale ; https://goshockers.com/sports/mens-basketball/stats/2020-21/south-florida/boxscore/12421

### 61. DISCREPANCY-USF-1470-SITE_TYPE

- Category: discrepancy
- Matchup: auburn vs south-florida
- Date: 2021-11-19
- Field: site_type
- Source value: `NEUTRAL`
- Canonical value: `TEAM_B_HOME`
- Evidence: auburn 2021-11-19: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: USF explicit neutral and frozen exact GAME_SITE Amalie, Auburn calls true road game; preserve competing designation. https://gousfbulls.com/sports/mens-basketball/schedule/2021-22

### 62. DISCREPANCY-USF-1477-GAME_DATE

- Category: discrepancy
- Matchup: hawai-i vs south-florida
- Dates: source 2021-12-24; canonical 2021-12-23
- Field: game_date
- Source value: `2021-12-24`
- Canonical value: `2021-12-23`
- Evidence: hawai-i 2021-12-23: 2021-12-23
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Recommend KEEP_CANONICAL Dec 23 local Honolulu; USF recap posted Dec 24 describes Thursday night, Hawaii official box Dec 23. ; https://hawaiiathletics.com/sports/mens-basketball/stats/2021-2022/south-florida/boxscore/26589 ; https://gousfbulls.com/news/2021/12/24/mens-basketball-usf-downs-tournament-host-rainbow-warriors

### 63. DISCREPANCY-USF-1478-SITE_TYPE

- Category: discrepancy
- Matchup: south-florida vs wyoming
- Date: 2021-12-25
- Field: site_type
- Source value: `NEUTRAL`
- Canonical value: `TEAM_B_HOME`
- Evidence: wyoming 2021-12-25: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Exact box and report confirm neutral Diamond Head Classic Honolulu, correct both frozen venue and canonical fields, reuse already registered USF venue. https://gousfbulls.com/sports/mens-basketball/stats/2021/wyoming/boxscore/12189 ; https://gousfbulls.com/news/2021/12/25/mens-basketball-cowboys-pull-away-from-bulls-in-second-half

### 64. DISCREPANCY-USF-1596-SITE_TYPE

- Category: discrepancy
- Matchup: george-washington vs south-florida
- Date: 2025-11-08
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: george-washington 2025-11-08: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: USF exact box and announcement confirm neutral Mohegan Sun Arena, Uncasville CT. https://gousfbulls.com/news/2025/11/7/mens-basketball-usf-mens-basketball-set-for-road-test-against-george-washington-at-mohegan-sun-arena ; https://gousfbulls.com/sports/mens-basketball/stats/2025-26/george-washington/boxscore/13873

### 65. DISCREPANCY-USF-1600-SITE_TYPE

- Category: discrepancy
- Matchup: south-florida vs vcu
- Date: 2025-11-26
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `NEUTRAL`
- Evidence: vcu 2025-11-26: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: VCU reciprocal Battle 4 Atlantis neutral Imperial Arena Nassau, USF event recap agrees. https://gousfbulls.com/news/2025/11/26/mens-basketball-usf-falls-to-vcu-in-battle-4-atlantis-78-66

### 66. ACCOMPLISHMENTS-SOUTH-FLORIDA

- Category: accomplishments
- Matchup: south-florida
- Date: [unknown]
- Field: program_accomplishments
- Source value: `{"best_finish_key":"ROUND_OF_32","best_finish_year":"2012","conference_regular_season_championships":"2","conference_tournament_championships":"2","final_four_appearances":"0","national_championships":"0","ncaa_tournament_appearances":"4"}`
- Canonical value: `{"best_finish_key":"ROUND_OF_32","best_finish_year":2012,"final_four_appearances":0,"national_championships":0,"ncaa_tournament_appearances":4}`
- Evidence: Canonical NCAA fields match; conference titles still require authoritative source verification.
- Recommended: `VERIFY_REFERENCE_VALUES`
- Decision: `VERIFY_REFERENCE_VALUES`
- Basis: Verify reference values: 1990/1992/2012/2026 NCAA, regular season 2024/2026, tournament 1990/2026; 2012 R32 confirmed by retrospective. ; https://gousfbulls.com/news/2026/3/16/36-years-in-the-making-usf-mens-basketball-claims-american-conference-tournament-title-ncaa-tournament-bid ; https://gousfbulls.com/news/2026/9/30/mens-basketball-south-florida-mens-basketball-announces-2026-27-conference-slate ; https://gousfbulls.com/news/2026/3/16/before-the-fourth-a-look-back-at-usf-basketballs-three-ncaa-tournament-trips

### 67. PUBLICATION-SOUTH-FLORIDA

- Category: publication
- Matchup: south-florida
- Date: [unknown]
- Field: public_page_enabled
- Source value: `No`
- Canonical value: `Yes`
- Evidence: 1,628 publication-eligible source rows; 1,578 top-level source rows; 8 identity reviews; 35 definite and 22 conditional discrepancies.
- Recommended: `ENABLE_PUBLIC_PAGE`
- Decision: `ENABLE_PUBLIC_PAGE`
- Basis: Preserve all 1,628 institutional games, 1,578 top-level source rows, 1973-74+ classification and 35 approved NON_D1 identities. Publication only after both owner gates and independent Production proof.
