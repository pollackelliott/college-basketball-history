# rice onboarding review

Generated: 2026-12-10T13:49:10.447201+00:00
Input fingerprint: `7b34421c28b259764386ec835de9599a96468bfa650ede578e7c9ab85d50db29`
Approved plan: `c5ee7ac286eb7dab8e9264aaa85bfc35348c1fa76021748b2290a30b0238addd`

## Preflight summary

- Source rows: 2,778
- Publication-eligible rows: 2,778
- Top-level rows: 2,778
- Publication-excluded researched rows: 0
- Existing matches: 1,693
- New canonical games: 1,034
- Identity reviews: 51
- Safe enrichment fields: 3,530
- Discrepancies: 262
- Conditional discrepancies: 242
- Canonical-only site reviews: 13
- Affected existing public programs: air-force, alabama, arizona, arizona-state, arkansas, auburn, baylor, boise-state, boston-college, byu, california, chicago-state, cincinnati, clemson, colorado, colorado-state, creighton, davidson, dayton, depaul, duke, duquesne, florida, florida-state, fordham, fresno-state, george-washington, georgetown, georgia-tech, gonzaga, hawai-i, houston, illinois, iowa, iowa-state, kansas, la-salle, long-island-university, loyola-chicago, lsu, marquette, miami, michigan, michigan-state, minnesota, mississippi-state, missouri, nc-state, nevada, new-mexico, north-carolina, northwestern, notre-dame, oklahoma, oklahoma-state, ole-miss, oregon, oregon-state, pittsburgh, purdue, richmond, rutgers, saint-louis, san-diego-state, san-jose-state, seton-hall, smu, st-bonaventure, st-john-s, stanford, syracuse, tcu, tennessee, texas, texas-a-m, texas-state, texas-tech, ucf, ucla, uconn, unlv, usc, utah, utep, vanderbilt, virginia, virginia-tech, wagner, wake-forest, washington, washington-state, west-virginia, wisconsin, wyoming, xavier

## Blockers

- None.

## Warnings

- None.

## Non-substantive site-gap provenance

These field-specific records do not add substantive Gate 1 decisions or change canonical basketball facts. They are sealed only with the publication review and materialize as reconciliation provenance during apply.

- CBBG-0061762: location, venue; reciprocal oklahoma/OKLRAW-00595; Non-substantive publication provenance: the established canonical regular-season H/A/N is NEUTRAL; the target has no source assertion or substantive decision for this game; accepted reciprocal evidence agrees with NEUTRAL but supplies no supported location and venue. Preserve the surviving blank field(s) rather than infer from event text or geography.

## Owner decisions

### 1. DISCREPANCY-RICE-1914-15-004-SITE_TYPE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1915-01-29
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: baylor 1915-01-29: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice 2007 records printed p146 (PDF p34) explicitly marks Rice-h for this exact opponent and score; 2026–27 chronological season header independently reports 8–1 HOME. No reliance on absence of notation. 2026–27 named series lists exact game at Houston, corroborating the explicit home marker. Prefer the explicit additional institutional host/locale evidence over conflicting reciprocal schedule notation; competing literal assertions and venue records retained.

### 2. DISCREPANCY-RICE-1914-15-005-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1915-02-03
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas 1915-02-03: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice 2007 records printed p146 (PDF p34) explicitly marks Rice-h for this exact opponent and score; 2026–27 chronological season header independently reports 8–1 HOME. No reliance on absence of notation. 2026–27 named series lists exact game at Houston, corroborating the explicit home marker. Prefer the explicit additional institutional host/locale evidence over conflicting reciprocal schedule notation; competing literal assertions and venue records retained.

### 3. IDENTITY-RICE-1914-15-008

- Category: identity
- Matchup: rice vs texas-a-m
- Dates: source 1915-02-06; canonical [unknown]
- Field: game_identity
- Source value: `date=1915-02-06; score=27-15`
- Canonical value: `CBBG-0065464`
- Evidence: CBBG-0065464 1914-1915 [unknown] 27-16 sources=texas-a-m
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0065464`
- Basis: One game in each institutional pair-season ledger, 27-15 versus 27-16 Rice-oriented, no competing candidate. Site and score are distinct historical disputes.

### 4. CONDITIONAL-DISCREPANCY-RICE-1914-15-008-CBBG-0065464-SCORE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1915-02-06; canonical [unknown]
- Field: score
- Source value: `27-15`
- Canonical value: `27-16`
- Evidence: texas-a-m [unknown]: 27-16
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice 2006–07 p156 gives dated Feb 6 home 27–15; A&M 2010–11 p139 lists undated 16–27, matching canonical. Secondary dated series agrees with Rice; prefer explicitly dated Rice score provisionally; secondary dependence unknown.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=34 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/tamu.sidearmsports.com/documents/2011/8/4/2010-11MBKBsupplement.pdf?timestamp=20150430065324#page=140 | https://mcubed.net/ncaab/series/txam/rice.shtml
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065464`

### 5. CONDITIONAL-DISCREPANCY-RICE-1914-15-008-CBBG-0065464-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1915-02-06; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice 2007 records p146 explicitly mark Rice-h for exact opponent/score, and 2018-19 fact book p124 supplies Houston; A&M's undated unmarked reciprocal row is weaker site evidence.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065464`

### 6. IDENTITY-RICE-1915-16-005

- Category: identity
- Matchup: rice vs baylor
- Dates: source 1916-01-31; canonical 1915-12-31;1916-01-01
- Field: game_identity
- Source value: `date=1916-01-31; score=35-19`
- Canonical value: `CBBG-0099052;CBBG-0099053`
- Evidence: CBBG-0099052 1915-1916 1915-12-31 19-35 sources=baylor; CBBG-0099053 1915-1916 1916-01-01 15-34 sources=baylor
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0099052`
- Basis: Unique unoccupied candidate with identical oriented score, corroborated by one literal reciprocal source row and one Rice assertion in the pair-season. Date/site disagreements remain separate Gate 1 dispositions.

### 7. CONDITIONAL-DISCREPANCY-RICE-1915-16-005-CBBG-0099052-GAME_DATE

- Category: discrepancy
- Matchup: baylor vs rice
- Dates: source 1916-01-31; canonical 1915-12-31
- Field: game_date
- Source value: `1916-01-31`
- Canonical value: `1915-12-31`
- Evidence: baylor 1915-12-31: 1915-12-31
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice 2006–07 p156 and Baylor 2011–12 p95 screenshots independently agree Jan31 1916 Rice 35–19 in Houston. Secondary Dec31 1915 matches canonical but is displaced exactly one month. Prefer institutional agreement; paired with Feb1.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=34 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/baylorbears.com/documents/2011/10/28/_bay_m_baskbl_2011_12_misc_non_event__1112-ma-section05.pdf?timestamp=20180516122512#page=33 | https://www.mcubed.net/ncaab/series/rice/baylor.shtml
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099052`

### 8. CONDITIONAL-DISCREPANCY-RICE-1915-16-005-CBBG-0099053-GAME_DATE

- Category: conditional_discrepancy
- Matchup: baylor vs rice
- Dates: source 1916-01-31; canonical 1916-01-01
- Field: game_date
- Source value: `1916-01-31`
- Canonical value: `1916-01-01`
- Evidence: baylor 1916-01-01: 1916-01-01
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0099052
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099053`

### 9. CONDITIONAL-DISCREPANCY-RICE-1915-16-005-CBBG-0099053-SCORE

- Category: conditional_discrepancy
- Matchup: baylor vs rice
- Dates: source 1916-01-31; canonical 1916-01-01
- Field: score
- Source value: `19-35`
- Canonical value: `15-34`
- Evidence: baylor 1916-01-01: 15-34
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0099052
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099053`

### 10. IDENTITY-RICE-1915-16-006

- Category: identity
- Matchup: rice vs baylor
- Dates: source 1916-02-01; canonical 1915-12-31;1916-01-01
- Field: game_identity
- Source value: `date=1916-02-01; score=34-15`
- Canonical value: `CBBG-0099052;CBBG-0099053`
- Evidence: CBBG-0099052 1915-1916 1915-12-31 19-35 sources=baylor; CBBG-0099053 1915-1916 1916-01-01 15-34 sources=baylor
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0099053`
- Basis: Unique unoccupied candidate with identical oriented score, corroborated by one literal reciprocal source row and one Rice assertion in the pair-season. Date/site disagreements remain separate Gate 1 dispositions.

### 11. CONDITIONAL-DISCREPANCY-RICE-1915-16-006-CBBG-0099052-GAME_DATE

- Category: conditional_discrepancy
- Matchup: baylor vs rice
- Dates: source 1916-02-01; canonical 1915-12-31
- Field: game_date
- Source value: `1916-02-01`
- Canonical value: `1915-12-31`
- Evidence: baylor 1915-12-31: 1915-12-31
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0099053
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099052`

### 12. CONDITIONAL-DISCREPANCY-RICE-1915-16-006-CBBG-0099052-SCORE

- Category: conditional_discrepancy
- Matchup: baylor vs rice
- Dates: source 1916-02-01; canonical 1915-12-31
- Field: score
- Source value: `15-34`
- Canonical value: `19-35`
- Evidence: baylor 1915-12-31: 19-35
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0099053
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099052`

### 13. CONDITIONAL-DISCREPANCY-RICE-1915-16-006-CBBG-0099053-GAME_DATE

- Category: discrepancy
- Matchup: baylor vs rice
- Dates: source 1916-02-01; canonical 1916-01-01
- Field: game_date
- Source value: `1916-02-01`
- Canonical value: `1916-01-01`
- Evidence: baylor 1916-01-01: 1916-01-01
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice 2006–07 p156 and Baylor 2011–12 p95 screenshots independently agree Feb1 1916 Rice 34–15 in Houston. Secondary Jan1 1916 matches canonical but is displaced one month. Prefer institutional agreement, paired with Jan31.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=34 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/baylorbears.com/documents/2011/10/28/_bay_m_baskbl_2011_12_misc_non_event__1112-ma-section05.pdf?timestamp=20180516122512#page=33 | https://www.mcubed.net/ncaab/series/rice/baylor.shtml
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099053`

### 14. DISCREPANCY-RICE-1915-16-009-SCORE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1916-02-11
- Field: score
- Source value: `27-37`
- Canonical value: `27-32`
- Evidence: texas 1916-02-11: 27-32
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice 2006–07 guide p156 gives Texas 37–27; Texas 2011–12 series p66 gives 32–27, secondary dated series agrees with Texas. No contemporary tie-break.

0020 convergence (controls over earlier transcription where explicitly corrected): Rice 2007 p146 and 2023–24 p83 images confirm Texas 37–27 Feb11; Texas 2020–21 p78 image confirms 32–27 in the first 1916 meeting. Same winner and Rice score, conflicting Texas total; historical consistency within each institution is not independent proof. Recommend unresolved.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=34 | https://texaslonghorns.com/documents/download/2011/11/17/2011-12-mbb-factbook.pdf#page=67 | https://mcubed.net/ncaab/series/rice/tx.shtml | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__records-07mbb.pdf?timestamp=20180717013649#page=34 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2023/11/3/2023-24_MBB_Fact_Book.pdf?timestamp=20231103073006#page=84 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/texassports_com/documents/2020/11/23/2020_21_Texas_Basketball_fact_book.pdf?timestamp=20201123112108#page=79

### 15. DISCREPANCY-RICE-1916-17-004-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1917-01-16; canonical [unknown]
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: texas-a-m [unknown]: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Both institutions explicitly say at the other institution; neither raw notation is an omission. Need stronger independent game-site evidence.

0024 convergence: Rice literal at Texas A&M and A&M literal at Rice both assert AWAY for the same 21–13 A&M win. No independently established exact locality or event-host evidence. Recommend explicit unresolved H/A/N, preserving both original site assertions; no inferred city or facility.
Owner expressly agreed to proposed canonical UNKNOWN on 2026-12-10 (Rice Implementation succession, 'Agreed. Continue'), preserving both competing institutional assertions and unresolved discrepancy. This supersedes only the earlier proposed canonical HOME retention, not source H/A/N or any score, date, winner or identity recommendation. Final sealed application remains subject to consolidated Owner Gate 1.

### 16. DISCREPANCY-RICE-1916-17-008-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1917-01-30
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas 1917-01-30: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice 2007 exact score explicitly marks Rice-h (PDF p34); 2026–27 chronological unmarked in demonstrated notation season and exact named series Houston corroborate. Supersede prior reciprocal classification; retain prior venue and site assertion in evidence and exact parent. Prefer the explicit additional institutional host/locale evidence over conflicting reciprocal schedule notation; competing literal assertions and venue records retained.

### 17. IDENTITY-RICE-1916-17-014

- Category: identity
- Matchup: rice vs texas-a-m
- Dates: source 1917-02-26; canonical [unknown];[unknown];[unknown];[unknown]
- Field: game_identity
- Source value: `date=1917-02-26; score=23-24`
- Canonical value: `CBBG-0065491;CBBG-0065492;CBBG-0065500;CBBG-0065501`
- Evidence: CBBG-0065491 1916-1917 [unknown] 19-16 sources=texas-a-m; CBBG-0065492 1916-1917 [unknown] 13-21 sources=texas-a-m; CBBG-0065500 1916-1917 [unknown] 25-24 sources=texas-a-m; CBBG-0065501 1916-1917 [unknown] 20-27 sources=texas-a-m
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0065500`
- Basis: Four games in both ledgers, three other matches occupy the other candidates, same chronological slot before the 20-27 game; remaining 23-24 versus 25-24 result/score conflict must be adjudicated separately.

### 18. CONDITIONAL-DISCREPANCY-RICE-1916-17-014-CBBG-0065491-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1917-02-26; canonical [unknown]
- Field: score
- Source value: `23-24`
- Canonical value: `19-16`
- Evidence: texas-a-m [unknown]: 19-16
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0065500
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065491`

### 19. CONDITIONAL-DISCREPANCY-RICE-1916-17-014-CBBG-0065491-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1917-02-26; canonical [unknown]
- Field: result_winner_team_key
- Source value: `texas-a-m`
- Canonical value: `rice`
- Evidence: texas-a-m [unknown]: rice
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0065500
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065491`

### 20. CONDITIONAL-DISCREPANCY-RICE-1916-17-014-CBBG-0065492-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1917-02-26; canonical [unknown]
- Field: score
- Source value: `23-24`
- Canonical value: `13-21`
- Evidence: texas-a-m [unknown]: 13-21
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0065500
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065492`

### 21. CONDITIONAL-DISCREPANCY-RICE-1916-17-014-CBBG-0065500-SCORE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1917-02-26; canonical [unknown]
- Field: score
- Source value: `23-24`
- Canonical value: `25-24`
- Evidence: texas-a-m [unknown]: 25-24
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice 2006–07 p156 gives A&M 24–23 at Rice Feb26, followed by A&M 27–20 Feb27. A&M 2010–11 p139 gives 24–25 and 27–20, both marked H. Secondary dataset duplicates both Feb26 scores and winners. Targeted contemporary newspaper search did not produce a pertinent report. Preserve winner, score and H/A/N contradiction.

0018 convergence: Renewed exact date/score search returned only secondary and prior institutional claims; mcubed Rice and A&M yearly pages agree A&M 24–23 at Rice, but shared dataset cannot settle competing institutional A&M 24–25. Retain coupled winner and site conflict.

0020 convergence (controls over earlier transcription where explicitly corrected): Rice 2007 p146 and 2023–24 p83 images agree A&M 24–23 Feb26; next game 27–20 matches both. A&M 24–25 in reciprocal series, and secondary database explicitly marks duplicate opposite results. Same game identity provisionally retained, no reliable winner tie-break. Recommend coupled unresolved score/winner and preserve existing H/A/N contradiction.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=34 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/tamu.sidearmsports.com/documents/2011/8/4/2010-11MBKBsupplement.pdf?timestamp=20150430065324#page=140 | https://mcubed.net/ncaab/series/txam/rice.shtml | https://mcubed.net/ncaab/yearly/rice/1917.shtml | https://mcubed.net/ncaab/yearly/txam/1917.shtml | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__records-07mbb.pdf?timestamp=20180717013649#page=34 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2023/11/3/2023-24_MBB_Fact_Book.pdf?timestamp=20231103073006#page=84 | https://mcubed.net/ncaab/series/rice/txam.shtml
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065500`

### 22. CONDITIONAL-DISCREPANCY-RICE-1916-17-014-CBBG-0065500-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1917-02-26; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice's accepted demonstrated season notation classifies this exact row HOME; the frozen 2018-19 Rice fact book explicit Houston entry corroborates locality (https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2018/11/12/2018_19_MBB_Fact_Book.pdf#page=126). Texas A&M reciprocal raw row(s) have no affirmative away/home marker for this game and no exact site locality; the undated inferred HOME classification is weaker. Retain all competing literal evidence, and do not infer a building from geography.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065500`

### 23. CONDITIONAL-DISCREPANCY-RICE-1916-17-014-CBBG-0065500-RESULT_WINNER_TEAM_KEY

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1917-02-26; canonical [unknown]
- Field: result_winner_team_key
- Source value: `texas-a-m`
- Canonical value: `rice`
- Evidence: texas-a-m [unknown]: rice
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice 2006–07 p156 gives A&M 24–23 at Rice Feb26, followed by A&M 27–20 Feb27. A&M 2010–11 p139 gives 24–25 and 27–20, both marked H. Secondary dataset duplicates both Feb26 scores and winners. Targeted contemporary newspaper search did not produce a pertinent report. Preserve winner, score and H/A/N contradiction.

0018 convergence: Renewed exact date/score search returned only secondary and prior institutional claims; mcubed Rice and A&M yearly pages agree A&M 24–23 at Rice, but shared dataset cannot settle competing institutional A&M 24–25. Retain coupled winner and site conflict.

0020 convergence (controls over earlier transcription where explicitly corrected): Rice 2007 p146 and 2023–24 p83 images agree A&M 24–23 Feb26; next game 27–20 matches both. A&M 24–25 in reciprocal series, and secondary database explicitly marks duplicate opposite results. Same game identity provisionally retained, no reliable winner tie-break. Recommend coupled unresolved score/winner and preserve existing H/A/N contradiction.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=34 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/tamu.sidearmsports.com/documents/2011/8/4/2010-11MBKBsupplement.pdf?timestamp=20150430065324#page=140 | https://mcubed.net/ncaab/series/txam/rice.shtml | https://mcubed.net/ncaab/yearly/rice/1917.shtml | https://mcubed.net/ncaab/yearly/txam/1917.shtml | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__records-07mbb.pdf?timestamp=20180717013649#page=34 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2023/11/3/2023-24_MBB_Fact_Book.pdf?timestamp=20231103073006#page=84 | https://mcubed.net/ncaab/series/rice/txam.shtml
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065500`

### 24. CONDITIONAL-DISCREPANCY-RICE-1916-17-014-CBBG-0065501-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1917-02-26; canonical [unknown]
- Field: score
- Source value: `23-24`
- Canonical value: `20-27`
- Evidence: texas-a-m [unknown]: 20-27
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0065500
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065501`

### 25. CONDITIONAL-DISCREPANCY-RICE-1916-17-014-CBBG-0065501-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1917-02-26; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0065500
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065501`

### 26. DISCREPANCY-RICE-1917-18-007-SITE_TYPE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1918-02-13
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: baylor 1918-02-13: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Owner-approved Rice source notation ruling, 2026-12-07; SEASON_NOTATION_HOME_DEFAULT; Rice 2026–27 Men’s Basketball Fact Book, All-Time Results, printed pp. 82–96; SHA-256 1bae349dd1fc86bd1eb7e06be3cc9927899a4a9e5f729fec3ece5803dceaa92b, printed p. 82; literal row preserved.; https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2018/11/12/2018_19_MBB_Fact_Book.pdf#page=126; 2018–19 Rice fact book printed p124, explicit Houston entry; locality only, no inference of building or H/A/N.. Rice has explicit institutional locality in addition to demonstrated home-default notation; reciprocal classification and Waco venue/location are based on unmarked schedule/home chronology. Recommend Rice's evidence with historical conflict retained, not building inference.

### 27. DISCREPANCY-RICE-1917-18-008-SITE_TYPE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1918-02-14
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: baylor 1918-02-14: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Owner-approved Rice source notation ruling, 2026-12-07; SEASON_NOTATION_HOME_DEFAULT; Rice 2026–27 Men’s Basketball Fact Book, All-Time Results, printed pp. 82–96; SHA-256 1bae349dd1fc86bd1eb7e06be3cc9927899a4a9e5f729fec3ece5803dceaa92b, printed p. 82; literal row preserved.; https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2018/11/12/2018_19_MBB_Fact_Book.pdf#page=126; 2018–19 Rice fact book printed p124, explicit Houston entry; locality only, no inference of building or H/A/N.. Rice has explicit institutional locality in addition to demonstrated home-default notation; reciprocal classification and Waco venue/location are based on unmarked schedule/home chronology. Recommend Rice's evidence with historical conflict retained, not building inference.

### 28. DISCREPANCY-RICE-1917-18-013-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1918-03-01; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice's accepted demonstrated season notation classifies this exact row HOME; the frozen 2018-19 Rice fact book explicit Houston entry corroborates locality (https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2018/11/12/2018_19_MBB_Fact_Book.pdf#page=126). Texas A&M reciprocal raw row(s) have no affirmative away/home marker for this game and no exact site locality; the undated inferred HOME classification is weaker. Retain all competing literal evidence, and do not infer a building from geography.

### 29. DISCREPANCY-RICE-1917-18-014-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1918-03-02; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice's accepted demonstrated season notation classifies this exact row HOME; the frozen 2018-19 Rice fact book explicit Houston entry corroborates locality (https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2018/11/12/2018_19_MBB_Fact_Book.pdf#page=126). Texas A&M reciprocal raw row(s) have no affirmative away/home marker for this game and no exact site locality; the undated inferred HOME classification is weaker. Retain all competing literal evidence, and do not infer a building from geography.

### 30. DISCREPANCY-RICE-1918-19-005-GAME_DATE

- Category: discrepancy
- Matchup: rice vs texas
- Dates: source 1919-02-01; canonical 1919-01-31
- Field: game_date
- Source value: `1919-02-01`
- Canonical value: `1919-01-31`
- Evidence: texas 1919-01-31: 1919-01-31
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Rice 2006–07 p156 and Texas 2022–23 p80 screenshots agree Jan31 1919 Texas 23–22 at Rice, with Feb1 38–22 as next game; secondary concurs. Frozen dates one day later; correct pair together.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=34 | https://texaslonghorns.com/documents/download/2022/10/23/UPDATED_2022-23_Texas_Basketball_fact_book.pdf#page=81 | https://mcubed.net/ncaab/series/rice/tx.shtml

### 31. DISCREPANCY-RICE-1918-19-006-GAME_DATE

- Category: discrepancy
- Matchup: rice vs texas
- Dates: source 1919-02-02; canonical 1919-02-01
- Field: game_date
- Source value: `1919-02-02`
- Canonical value: `1919-02-01`
- Evidence: texas 1919-02-01: 1919-02-01
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Rice 2006–07 p156 and Texas 2022–23 p80 screenshots agree Feb1 1919 Texas 38–22 at Rice, following Jan31 23–22; secondary concurs. Frozen date Feb2; paired correction.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=34 | https://texaslonghorns.com/documents/download/2022/10/23/UPDATED_2022-23_Texas_Basketball_fact_book.pdf#page=81 | https://mcubed.net/ncaab/series/rice/tx.shtml

### 32. DISCREPANCY-RICE-1918-19-007-SCORE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1919-02-05
- Field: score
- Source value: `25-37`
- Canonical value: `20-28`
- Evidence: baylor 1919-02-05: 20-28
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice 2006–07 p156 dates Rice 37–25 Feb5 at home; Baylor 2016–17 p97 lists undated Houston 20–28 then 24–32 losses. Secondary dates first 28–20. Competing early paired institutional records; no contemporary tie-break.

0020 convergence (controls over earlier transcription where explicitly corrected): Rice 2007 p146 and 2023–24 p83 images both give Rice 37–25 Feb5, while Baylor reciprocal and secondary give 28–20. Paired game Feb6 has its own score conflict; cannot decide first score from paired identity. Recommend unresolved.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=34 | https://baylorbears.com/documents/download/2016/11/8/_bay_m_baskbl_2016_17_misc_non_event__1617-ma-section05.pdf#page=39 | https://www.mcubed.net/ncaab/series/rice/baylor.shtml | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__records-07mbb.pdf?timestamp=20180717013649#page=34 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2023/11/3/2023-24_MBB_Fact_Book.pdf?timestamp=20231103073006#page=84 | https://mcubed.net/ncaab/yearly/rice/1919.shtml

### 33. DISCREPANCY-RICE-1918-19-008-SCORE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1919-02-06
- Field: score
- Source value: `22-34`
- Canonical value: `24-32`
- Evidence: baylor 1919-02-06: 24-32
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice 2006–07 p156 dates Rice 34–22 Feb6 at home; Baylor 2016–17 p97 second undated Houston loss 24–32. Secondary dates 32–24 Feb6. Preserve paired contradiction with Feb5.

0020 convergence (controls over earlier transcription where explicitly corrected): Rice 2007 and 2023–24 images both give Rice 34–22 Feb6, Baylor reciprocal and secondary 32–24. Both teams' totals conflict; preserve alongside Feb5. Recommend unresolved.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=34 | https://baylorbears.com/documents/download/2016/11/8/_bay_m_baskbl_2016_17_misc_non_event__1617-ma-section05.pdf#page=39 | https://www.mcubed.net/ncaab/series/rice/baylor.shtml | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__records-07mbb.pdf?timestamp=20180717013649#page=34 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2023/11/3/2023-24_MBB_Fact_Book.pdf?timestamp=20231103073006#page=84

### 34. DISCREPANCY-RICE-1919-20-009-GAME_DATE

- Category: discrepancy
- Matchup: rice vs texas
- Dates: source 1920-02-11; canonical 1920-02-12
- Field: game_date
- Source value: `1920-02-11`
- Canonical value: `1920-02-12`
- Evidence: texas 1920-02-12: 1920-02-12
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice 2006–07 p156 gives Feb11 Texas 20–12 at Rice; Texas 2022–23 p80 gives Feb12 same score, secondary agrees with Texas. Texas guide has contradictory L label despite higher Texas score, so not decisive. No contemporary tie-break.

0022 convergence: Texas Feb12 same score as Rice Feb11, but Texas result label internally conflicts with the score. This diminishes confidence without proving Rice date. Recommend unresolved date.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=34 | https://texaslonghorns.com/documents/download/2022/10/23/UPDATED_2022-23_Texas_Basketball_fact_book.pdf#page=81 | https://mcubed.net/ncaab/series/rice/tx.shtml

### 35. IDENTITY-RICE-1920-21-004

- Category: identity
- Matchup: rice vs texas-a-m
- Dates: source 1921-01-21; canonical [unknown];[unknown];[unknown];[unknown]
- Field: game_identity
- Source value: `date=1921-01-21; score=17-19`
- Canonical value: `CBBG-0065549;CBBG-0065550;CBBG-0065555;CBBG-0065556`
- Evidence: CBBG-0065549 1920-1921 [unknown] 19-20 sources=texas-a-m; CBBG-0065550 1920-1921 [unknown] 17-35 sources=texas-a-m; CBBG-0065555 1920-1921 [unknown] 16-26 sources=texas-a-m; CBBG-0065556 1920-1921 [unknown] 18-28 sources=texas-a-m
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0065549`
- Basis: Four-game series in both ledgers; other three oriented scores agree exactly in sequence; remaining first game 17-19 versus 19-20, same loss.

### 36. CONDITIONAL-DISCREPANCY-RICE-1920-21-004-CBBG-0065549-SCORE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1921-01-21; canonical [unknown]
- Field: score
- Source value: `17-19`
- Canonical value: `19-20`
- Evidence: texas-a-m [unknown]: 19-20
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Three variants: Freeze A&M 19–17; Rice 2006–07 p156 A&M 19–18; A&M 2010–11 p139 A&M 20–19 marked away. Secondary series supports Freeze; no independent contemporary confirmation. Preserve all three.

0020 convergence (controls over earlier transcription where explicitly corrected): Rice 2007 p146 image verifies 19–18, whereas 2023–24 p83 verifies 19–17; A&M 20–19 gives third variant. All favor A&M but exact score differs in both totals across editions. Recommend unresolved.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=34 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/tamu.sidearmsports.com/documents/2011/8/4/2010-11MBKBsupplement.pdf?timestamp=20150430065324#page=140 | https://mcubed.net/ncaab/series/txam/rice.shtml | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__records-07mbb.pdf?timestamp=20180717013649#page=34 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2023/11/3/2023-24_MBB_Fact_Book.pdf?timestamp=20231103073006#page=84
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065549`

### 37. CONDITIONAL-DISCREPANCY-RICE-1920-21-004-CBBG-0065550-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1921-01-21; canonical [unknown]
- Field: score
- Source value: `17-19`
- Canonical value: `17-35`
- Evidence: texas-a-m [unknown]: 17-35
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0065549
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065550`

### 38. CONDITIONAL-DISCREPANCY-RICE-1920-21-004-CBBG-0065555-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1921-01-21; canonical [unknown]
- Field: score
- Source value: `17-19`
- Canonical value: `16-26`
- Evidence: texas-a-m [unknown]: 16-26
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0065549
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065555`

### 39. CONDITIONAL-DISCREPANCY-RICE-1920-21-004-CBBG-0065555-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1921-01-21; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0065549
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065555`

### 40. CONDITIONAL-DISCREPANCY-RICE-1920-21-004-CBBG-0065556-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1921-01-21; canonical [unknown]
- Field: score
- Source value: `17-19`
- Canonical value: `18-28`
- Evidence: texas-a-m [unknown]: 18-28
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0065549
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065556`

### 41. CONDITIONAL-DISCREPANCY-RICE-1920-21-004-CBBG-0065556-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1921-01-21; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0065549
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065556`

### 42. DISCREPANCY-RICE-1920-21-013-SCORE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1921-02-23
- Field: score
- Source value: `31-35`
- Canonical value: `31-36`
- Evidence: texas 1921-02-23: 31-36
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice 2006–07 p156 and secondary dated series agree Texas 35–31; Texas 2011–12 p66 gives 36–31. Preserve competing institutional values; no independent contemporary resolution.

0020 convergence (controls over earlier transcription where explicitly corrected): Rice 2007 p146 and 2023–24 p83 images give Texas 35–31 Feb23; Texas 2020–21 p78 gives 36–31, with the other three 1921 scores matching the corresponding Rice entries. Paired matching establishes game identity, not the one-point difference. Recommend unresolved.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=34 | https://texaslonghorns.com/documents/download/2011/11/17/2011-12-mbb-factbook.pdf#page=67 | https://mcubed.net/ncaab/series/rice/tx.shtml | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__records-07mbb.pdf?timestamp=20180717013649#page=34 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2023/11/3/2023-24_MBB_Fact_Book.pdf?timestamp=20231103073006#page=84 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/texassports_com/documents/2020/11/23/2020_21_Texas_Basketball_fact_book.pdf?timestamp=20201123112108#page=79

### 43. DISCREPANCY-RICE-1921-22-008-SCORE

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1922-02-04
- Field: score
- Source value: `16-20`
- Canonical value: `20-26`
- Evidence: smu 1922-02-04: 20-26
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice 2006–07 p156 and secondary series give SMU 20–16; SMU almanac lists 26–20 on Feb4. No independent contemporary resolution.

0020 convergence (controls over earlier transcription where explicitly corrected): Rice 2007 p146 and 2023–24 p83 images agree SMU 20–16 Feb4; SMU almanac gives 26–20. Both points differ, neither institutional record independently corroborated. Recommend unresolved.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=34 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/smumustangs.com/documents/2019/3/18/2016_17SMU_MBB_Almanac.pdf?timestamp=20190318015757#page=98 | https://www.mcubed.net/ncaab/series/rice/smu.shtml | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__records-07mbb.pdf?timestamp=20180717013649#page=34 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2023/11/3/2023-24_MBB_Fact_Book.pdf?timestamp=20231103073006#page=84

### 44. IDENTITY-RICE-1921-22-014

- Category: identity
- Matchup: rice vs baylor
- Dates: source 1922-03-03; canonical 1922-02-03;1922-03-04
- Field: game_identity
- Source value: `date=1922-03-03; score=11-26`
- Canonical value: `CBBG-0099125;CBBG-0099130`
- Evidence: CBBG-0099125 1921-1922 1922-02-03 22-25 sources=baylor; CBBG-0099130 1921-1922 1922-03-04 26-13 sources=baylor
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0099130`
- Basis: Two-game series, first game exact date/score, second both home Rice, one-day discrepancy and 11-26 versus 13-26.

### 45. CONDITIONAL-DISCREPANCY-RICE-1921-22-014-CBBG-0099125-GAME_DATE

- Category: conditional_discrepancy
- Matchup: baylor vs rice
- Dates: source 1922-03-03; canonical 1922-02-03
- Field: game_date
- Source value: `1922-03-03`
- Canonical value: `1922-02-03`
- Evidence: baylor 1922-02-03: 1922-02-03
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0099130
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099125`

### 46. CONDITIONAL-DISCREPANCY-RICE-1921-22-014-CBBG-0099125-SCORE

- Category: conditional_discrepancy
- Matchup: baylor vs rice
- Dates: source 1922-03-03; canonical 1922-02-03
- Field: score
- Source value: `26-11`
- Canonical value: `22-25`
- Evidence: baylor 1922-02-03: 22-25
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0099130
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099125`

### 47. CONDITIONAL-DISCREPANCY-RICE-1921-22-014-CBBG-0099125-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: baylor vs rice
- Dates: source 1922-03-03; canonical 1922-02-03
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: baylor 1922-02-03: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0099130
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099125`

### 48. CONDITIONAL-DISCREPANCY-RICE-1921-22-014-CBBG-0099125-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: baylor vs rice
- Dates: source 1922-03-03; canonical 1922-02-03
- Field: result_winner_team_key
- Source value: `baylor`
- Canonical value: `rice`
- Evidence: baylor 1922-02-03: rice
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0099130
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099125`

### 49. CONDITIONAL-DISCREPANCY-RICE-1921-22-014-CBBG-0099130-GAME_DATE

- Category: discrepancy
- Matchup: baylor vs rice
- Dates: source 1922-03-03; canonical 1922-03-04
- Field: game_date
- Source value: `1922-03-03`
- Canonical value: `1922-03-04`
- Evidence: baylor 1922-03-04: 1922-03-04
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice 2006–07 p156 gives Baylor 26–11 March3 in Houston; Baylor 2016–17 p97 gives March4 Baylor 26–13 Houston (and March3 Waco 22–25 loss, matching Rice Feb3 score but conflicting date). Secondary gives March4 26–13. No independently dated primary account; retain linked score and date conflict.

0022 convergence: The March3/4 difference is tied to a conflicting February/March Waco date and distinct Houston scores. No new evidence selects a date within the retained pair. Recommend unresolved date consistent with checkpoint 0020 score disposition; require pair-level exact-map chronology review.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=34 | https://baylorbears.com/documents/download/2016/11/8/_bay_m_baskbl_2016_17_misc_non_event__1617-ma-section05.pdf#page=39 | https://www.mcubed.net/ncaab/series/rice/baylor.shtml
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099130`

### 50. CONDITIONAL-DISCREPANCY-RICE-1921-22-014-CBBG-0099130-SCORE

- Category: discrepancy
- Matchup: baylor vs rice
- Dates: source 1922-03-03; canonical 1922-03-04
- Field: score
- Source value: `26-11`
- Canonical value: `26-13`
- Evidence: baylor 1922-03-04: 26-13
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice 2006–07 p156 gives Baylor 26–11 March3 in Houston; Baylor 2016–17 p97 gives March4 Baylor 26–13 Houston (and March3 Waco 22–25 loss, matching Rice Feb3 score but conflicting date). Secondary gives March4 26–13. No independently dated primary account; retain linked score and date conflict.

0020 convergence (controls over earlier transcription where explicitly corrected): Rice 2007 and 2023–24 images give Baylor 26–11 March3 at Rice, while Baylor reciprocal dates 26–13 March4. Other meeting score 25–22 matches despite date conflict. Recommend unresolved score contingent on coupled date/identity map; do not independently normalize March date.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=34 | https://baylorbears.com/documents/download/2016/11/8/_bay_m_baskbl_2016_17_misc_non_event__1617-ma-section05.pdf#page=39 | https://www.mcubed.net/ncaab/series/rice/baylor.shtml | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__records-07mbb.pdf?timestamp=20180717013649#page=34 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2023/11/3/2023-24_MBB_Fact_Book.pdf?timestamp=20231103073006#page=84
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099130`

### 51. IDENTITY-RICE-1922-23-007

- Category: identity
- Matchup: rice vs texas-a-m
- Dates: source 1923-01-26; canonical [unknown];[unknown];[unknown];[unknown]
- Field: game_identity
- Source value: `date=1923-01-26; score=24-33`
- Canonical value: `CBBG-0065584;CBBG-0065585;CBBG-0065588;CBBG-0065589`
- Evidence: CBBG-0065584 1922-1923 [unknown] 24-32 sources=texas-a-m; CBBG-0065585 1922-1923 [unknown] 26-15 sources=texas-a-m; CBBG-0065588 1922-1923 [unknown] 24-29 sources=texas-a-m; CBBG-0065589 1922-1923 [unknown] 23-25 sources=texas-a-m
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0065584`
- Basis: Four-game sequence, exact second and fourth games already matched; remaining first game 24-33 versus 24-32 and third 25-29 versus 24-29. Pair jointly by sequence and near score, not site inference.

### 52. CONDITIONAL-DISCREPANCY-RICE-1922-23-007-CBBG-0065584-SCORE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1923-01-26; canonical [unknown]
- Field: score
- Source value: `24-33`
- Canonical value: `24-32`
- Evidence: texas-a-m [unknown]: 24-32
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice 2006–07 p156 explicitly dates A&M 33–24 at College Station Jan26, followed by Rice 26–15. A&M 2010–11 p139 gives 32–24 then 15–26 without dates or sites. Secondary dated series agrees with Rice. Provisional preference for dated Rice sequence, not independent proof.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=34 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/tamu.sidearmsports.com/documents/2011/8/4/2010-11MBKBsupplement.pdf?timestamp=20150430065324#page=140 | https://mcubed.net/ncaab/series/txam/rice.shtml
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065584`

### 53. CONDITIONAL-DISCREPANCY-RICE-1922-23-007-CBBG-0065585-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1923-01-26; canonical [unknown]
- Field: score
- Source value: `24-33`
- Canonical value: `26-15`
- Evidence: texas-a-m [unknown]: 26-15
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0065584
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065585`

### 54. CONDITIONAL-DISCREPANCY-RICE-1922-23-007-CBBG-0065585-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1923-01-26; canonical [unknown]
- Field: result_winner_team_key
- Source value: `texas-a-m`
- Canonical value: `rice`
- Evidence: texas-a-m [unknown]: rice
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0065584
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065585`

### 55. CONDITIONAL-DISCREPANCY-RICE-1922-23-007-CBBG-0065588-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1923-01-26; canonical [unknown]
- Field: score
- Source value: `24-33`
- Canonical value: `24-29`
- Evidence: texas-a-m [unknown]: 24-29
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0065584
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065588`

### 56. CONDITIONAL-DISCREPANCY-RICE-1922-23-007-CBBG-0065589-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1923-01-26; canonical [unknown]
- Field: score
- Source value: `24-33`
- Canonical value: `23-25`
- Evidence: texas-a-m [unknown]: 23-25
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0065584
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065589`

### 57. DISCREPANCY-RICE-1922-23-009-SITE_TYPE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1923-02-02
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: baylor 1923-02-02: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Owner-approved Rice source notation ruling, 2026-12-07; SEASON_NOTATION_HOME_DEFAULT; Rice 2026–27 Men’s Basketball Fact Book, All-Time Results, printed pp. 82–96; SHA-256 1bae349dd1fc86bd1eb7e06be3cc9927899a4a9e5f729fec3ece5803dceaa92b, printed p. 82; literal row preserved.; https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2018/11/12/2018_19_MBB_Fact_Book.pdf#page=127; 2018–19 Rice fact book printed p125, explicit Houston entry; locality only, no inference of building or H/A/N.. Rice has explicit institutional locality in addition to demonstrated home-default notation; reciprocal classification and Waco venue/location are based on unmarked schedule/home chronology. Recommend Rice's evidence with historical conflict retained, not building inference.

### 58. DISCREPANCY-RICE-1922-23-010-SITE_TYPE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1923-02-03
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: baylor 1923-02-03: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Owner-approved Rice source notation ruling, 2026-12-07; SEASON_NOTATION_HOME_DEFAULT; Rice 2026–27 Men’s Basketball Fact Book, All-Time Results, printed pp. 82–96; SHA-256 1bae349dd1fc86bd1eb7e06be3cc9927899a4a9e5f729fec3ece5803dceaa92b, printed p. 82; literal row preserved.; https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2018/11/12/2018_19_MBB_Fact_Book.pdf#page=127; 2018–19 Rice fact book printed p125, explicit Houston entry; locality only, no inference of building or H/A/N.. Rice has explicit institutional locality in addition to demonstrated home-default notation; reciprocal classification and Waco venue/location are based on unmarked schedule/home chronology. Recommend Rice's evidence with historical conflict retained, not building inference.

### 59. IDENTITY-RICE-1922-23-011

- Category: identity
- Matchup: rice vs texas
- Dates: source 1923-02-09; canonical 1923-02-07;1923-02-08;1923-02-23;1923-02-24
- Field: game_identity
- Source value: `date=1923-02-09; score=17-36`
- Canonical value: `CBBG-0058887;CBBG-0058888;CBBG-0058892;CBBG-0058893`
- Evidence: CBBG-0058887 1922-1923 1923-02-07 17-36 sources=texas; CBBG-0058888 1922-1923 1923-02-08 17-24 sources=texas; CBBG-0058892 1922-1923 1923-02-23 29-21 sources=texas; CBBG-0058893 1922-1923 1923-02-24 33-26 sources=texas
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0058887`
- Basis: Unique unoccupied candidate with identical oriented score, corroborated by one literal reciprocal source row and one Rice assertion in the pair-season. Date/site disagreements remain separate Gate 1 dispositions.

### 60. CONDITIONAL-DISCREPANCY-RICE-1922-23-011-CBBG-0058887-GAME_DATE

- Category: discrepancy
- Matchup: rice vs texas
- Dates: source 1923-02-09; canonical 1923-02-07
- Field: game_date
- Source value: `1923-02-09`
- Canonical value: `1923-02-07`
- Evidence: texas 1923-02-07: 1923-02-07
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice 2006–07 p156 gives Feb9 Texas 36–17 at Austin; Texas 2022–23 p80 gives Feb7 same score and secondary agrees. Both dated records, paired with Feb10/8. No independent contemporary tie-break.

0022 convergence: Feb9 versus Feb7 for Texas 36–17, paired with Feb10/8 24–17. Both dated institutions agree scores/order but not days. Recommend unresolved first date, preserve entire pair.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=34 | https://texaslonghorns.com/documents/download/2022/10/23/UPDATED_2022-23_Texas_Basketball_fact_book.pdf#page=81 | https://mcubed.net/ncaab/series/rice/tx.shtml
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0058887`

### 61. CONDITIONAL-DISCREPANCY-RICE-1922-23-011-CBBG-0058888-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs texas
- Dates: source 1923-02-09; canonical 1923-02-08
- Field: game_date
- Source value: `1923-02-09`
- Canonical value: `1923-02-08`
- Evidence: texas 1923-02-08: 1923-02-08
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0058887
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0058888`

### 62. CONDITIONAL-DISCREPANCY-RICE-1922-23-011-CBBG-0058888-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas
- Dates: source 1923-02-09; canonical 1923-02-08
- Field: score
- Source value: `17-36`
- Canonical value: `17-24`
- Evidence: texas 1923-02-08: 17-24
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0058887
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0058888`

### 63. CONDITIONAL-DISCREPANCY-RICE-1922-23-011-CBBG-0058892-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs texas
- Dates: source 1923-02-09; canonical 1923-02-23
- Field: game_date
- Source value: `1923-02-09`
- Canonical value: `1923-02-23`
- Evidence: texas 1923-02-23: 1923-02-23
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0058887
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0058892`

### 64. CONDITIONAL-DISCREPANCY-RICE-1922-23-011-CBBG-0058892-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas
- Dates: source 1923-02-09; canonical 1923-02-23
- Field: score
- Source value: `17-36`
- Canonical value: `29-21`
- Evidence: texas 1923-02-23: 29-21
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0058887
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0058892`

### 65. CONDITIONAL-DISCREPANCY-RICE-1922-23-011-CBBG-0058892-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: rice vs texas
- Dates: source 1923-02-09; canonical 1923-02-23
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: texas 1923-02-23: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0058887
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0058892`

### 66. CONDITIONAL-DISCREPANCY-RICE-1922-23-011-CBBG-0058892-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: rice vs texas
- Dates: source 1923-02-09; canonical 1923-02-23
- Field: result_winner_team_key
- Source value: `texas`
- Canonical value: `rice`
- Evidence: texas 1923-02-23: rice
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0058887
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0058892`

### 67. CONDITIONAL-DISCREPANCY-RICE-1922-23-011-CBBG-0058893-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs texas
- Dates: source 1923-02-09; canonical 1923-02-24
- Field: game_date
- Source value: `1923-02-09`
- Canonical value: `1923-02-24`
- Evidence: texas 1923-02-24: 1923-02-24
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0058887
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0058893`

### 68. CONDITIONAL-DISCREPANCY-RICE-1922-23-011-CBBG-0058893-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas
- Dates: source 1923-02-09; canonical 1923-02-24
- Field: score
- Source value: `17-36`
- Canonical value: `33-26`
- Evidence: texas 1923-02-24: 33-26
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0058887
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0058893`

### 69. CONDITIONAL-DISCREPANCY-RICE-1922-23-011-CBBG-0058893-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: rice vs texas
- Dates: source 1923-02-09; canonical 1923-02-24
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: texas 1923-02-24: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0058887
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0058893`

### 70. CONDITIONAL-DISCREPANCY-RICE-1922-23-011-CBBG-0058893-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: rice vs texas
- Dates: source 1923-02-09; canonical 1923-02-24
- Field: result_winner_team_key
- Source value: `texas`
- Canonical value: `rice`
- Evidence: texas 1923-02-24: rice
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0058887
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0058893`

### 71. IDENTITY-RICE-1922-23-012

- Category: identity
- Matchup: rice vs texas
- Dates: source 1923-02-10; canonical 1923-02-07;1923-02-08;1923-02-23;1923-02-24
- Field: game_identity
- Source value: `date=1923-02-10; score=17-24`
- Canonical value: `CBBG-0058887;CBBG-0058888;CBBG-0058892;CBBG-0058893`
- Evidence: CBBG-0058887 1922-1923 1923-02-07 17-36 sources=texas; CBBG-0058888 1922-1923 1923-02-08 17-24 sources=texas; CBBG-0058892 1922-1923 1923-02-23 29-21 sources=texas; CBBG-0058893 1922-1923 1923-02-24 33-26 sources=texas
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0058888`
- Basis: Unique unoccupied candidate with identical oriented score, corroborated by one literal reciprocal source row and one Rice assertion in the pair-season. Date/site disagreements remain separate Gate 1 dispositions.

### 72. CONDITIONAL-DISCREPANCY-RICE-1922-23-012-CBBG-0058887-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs texas
- Dates: source 1923-02-10; canonical 1923-02-07
- Field: game_date
- Source value: `1923-02-10`
- Canonical value: `1923-02-07`
- Evidence: texas 1923-02-07: 1923-02-07
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0058888
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0058887`

### 73. CONDITIONAL-DISCREPANCY-RICE-1922-23-012-CBBG-0058887-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas
- Dates: source 1923-02-10; canonical 1923-02-07
- Field: score
- Source value: `17-24`
- Canonical value: `17-36`
- Evidence: texas 1923-02-07: 17-36
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0058888
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0058887`

### 74. CONDITIONAL-DISCREPANCY-RICE-1922-23-012-CBBG-0058888-GAME_DATE

- Category: discrepancy
- Matchup: rice vs texas
- Dates: source 1923-02-10; canonical 1923-02-08
- Field: game_date
- Source value: `1923-02-10`
- Canonical value: `1923-02-08`
- Evidence: texas 1923-02-08: 1923-02-08
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice 2006–07 p156 gives Feb10 Texas 24–17 at Austin; Texas 2022–23 p80 gives Feb8 same score and secondary agrees. Preserve paired conflict.

0022 convergence: Same two-day paired displacement for the second Texas game. No distinguishing date evidence. Recommend unresolved second date.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=34 | https://texaslonghorns.com/documents/download/2022/10/23/UPDATED_2022-23_Texas_Basketball_fact_book.pdf#page=81 | https://mcubed.net/ncaab/series/rice/tx.shtml
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0058888`

### 75. CONDITIONAL-DISCREPANCY-RICE-1922-23-012-CBBG-0058892-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs texas
- Dates: source 1923-02-10; canonical 1923-02-23
- Field: game_date
- Source value: `1923-02-10`
- Canonical value: `1923-02-23`
- Evidence: texas 1923-02-23: 1923-02-23
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0058888
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0058892`

### 76. CONDITIONAL-DISCREPANCY-RICE-1922-23-012-CBBG-0058892-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas
- Dates: source 1923-02-10; canonical 1923-02-23
- Field: score
- Source value: `17-24`
- Canonical value: `29-21`
- Evidence: texas 1923-02-23: 29-21
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0058888
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0058892`

### 77. CONDITIONAL-DISCREPANCY-RICE-1922-23-012-CBBG-0058892-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: rice vs texas
- Dates: source 1923-02-10; canonical 1923-02-23
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: texas 1923-02-23: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0058888
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0058892`

### 78. CONDITIONAL-DISCREPANCY-RICE-1922-23-012-CBBG-0058892-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: rice vs texas
- Dates: source 1923-02-10; canonical 1923-02-23
- Field: result_winner_team_key
- Source value: `texas`
- Canonical value: `rice`
- Evidence: texas 1923-02-23: rice
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0058888
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0058892`

### 79. CONDITIONAL-DISCREPANCY-RICE-1922-23-012-CBBG-0058893-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs texas
- Dates: source 1923-02-10; canonical 1923-02-24
- Field: game_date
- Source value: `1923-02-10`
- Canonical value: `1923-02-24`
- Evidence: texas 1923-02-24: 1923-02-24
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0058888
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0058893`

### 80. CONDITIONAL-DISCREPANCY-RICE-1922-23-012-CBBG-0058893-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas
- Dates: source 1923-02-10; canonical 1923-02-24
- Field: score
- Source value: `17-24`
- Canonical value: `33-26`
- Evidence: texas 1923-02-24: 33-26
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0058888
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0058893`

### 81. CONDITIONAL-DISCREPANCY-RICE-1922-23-012-CBBG-0058893-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: rice vs texas
- Dates: source 1923-02-10; canonical 1923-02-24
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: texas 1923-02-24: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0058888
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0058893`

### 82. CONDITIONAL-DISCREPANCY-RICE-1922-23-012-CBBG-0058893-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: rice vs texas
- Dates: source 1923-02-10; canonical 1923-02-24
- Field: result_winner_team_key
- Source value: `texas`
- Canonical value: `rice`
- Evidence: texas 1923-02-24: rice
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0058888
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0058893`

### 83. IDENTITY-RICE-1922-23-013

- Category: identity
- Matchup: rice vs texas-a-m
- Dates: source 1923-02-16; canonical [unknown];[unknown];[unknown];[unknown]
- Field: game_identity
- Source value: `date=1923-02-16; score=25-29`
- Canonical value: `CBBG-0065584;CBBG-0065585;CBBG-0065588;CBBG-0065589`
- Evidence: CBBG-0065584 1922-1923 [unknown] 24-32 sources=texas-a-m; CBBG-0065585 1922-1923 [unknown] 26-15 sources=texas-a-m; CBBG-0065588 1922-1923 [unknown] 24-29 sources=texas-a-m; CBBG-0065589 1922-1923 [unknown] 23-25 sources=texas-a-m
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0065588`
- Basis: Same four-game sequence and exact second/fourth anchors; third game 25-29 versus 24-29, first 24-33 versus 24-32.

### 84. CONDITIONAL-DISCREPANCY-RICE-1922-23-013-CBBG-0065584-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1923-02-16; canonical [unknown]
- Field: score
- Source value: `25-29`
- Canonical value: `24-32`
- Evidence: texas-a-m [unknown]: 24-32
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0065588
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065584`

### 85. CONDITIONAL-DISCREPANCY-RICE-1922-23-013-CBBG-0065584-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1923-02-16; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0065588
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065584`

### 86. CONDITIONAL-DISCREPANCY-RICE-1922-23-013-CBBG-0065585-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1923-02-16; canonical [unknown]
- Field: score
- Source value: `25-29`
- Canonical value: `26-15`
- Evidence: texas-a-m [unknown]: 26-15
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0065588
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065585`

### 87. CONDITIONAL-DISCREPANCY-RICE-1922-23-013-CBBG-0065585-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1923-02-16; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0065588
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065585`

### 88. CONDITIONAL-DISCREPANCY-RICE-1922-23-013-CBBG-0065585-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1923-02-16; canonical [unknown]
- Field: result_winner_team_key
- Source value: `texas-a-m`
- Canonical value: `rice`
- Evidence: texas-a-m [unknown]: rice
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0065588
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065585`

### 89. CONDITIONAL-DISCREPANCY-RICE-1922-23-013-CBBG-0065588-SCORE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1923-02-16; canonical [unknown]
- Field: score
- Source value: `25-29`
- Canonical value: `24-29`
- Evidence: texas-a-m [unknown]: 24-29
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice 2006–07 p156 dates A&M 29–25 Feb16 and A&M 25–23 Feb17. A&M 2010–11 p139 gives 29–24 then 25–23. Secondary dated series agrees with Rice. Prefer Rice's dated sequence provisionally; retain reciprocal.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=34 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/tamu.sidearmsports.com/documents/2011/8/4/2010-11MBKBsupplement.pdf?timestamp=20150430065324#page=140 | https://mcubed.net/ncaab/series/txam/rice.shtml
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065588`

### 90. CONDITIONAL-DISCREPANCY-RICE-1922-23-013-CBBG-0065588-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1923-02-16; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: 1923-02-16 Rice Thresher sports narrative explicitly locates both Aggie games at Auditorium Court, Houston; conflicting YMCA calendar preserved. A&M undated unmarked row does not supply comparable venue specificity.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065588`

### 91. CONDITIONAL-DISCREPANCY-RICE-1922-23-013-CBBG-0065589-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1923-02-16; canonical [unknown]
- Field: score
- Source value: `25-29`
- Canonical value: `23-25`
- Evidence: texas-a-m [unknown]: 23-25
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0065588
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065589`

### 92. CONDITIONAL-DISCREPANCY-RICE-1922-23-013-CBBG-0065589-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1923-02-16; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0065588
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065589`

### 93. DISCREPANCY-RICE-1922-23-014-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1923-02-17; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: 1923-02-16 Rice Thresher sports narrative explicitly locates both Aggie games at Auditorium Court, Houston; conflicting YMCA calendar preserved. A&M undated unmarked row does not supply comparable venue specificity.

### 94. DISCREPANCY-RICE-1922-23-016-SCORE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1923-02-24
- Field: score
- Source value: `32-26`
- Canonical value: `33-26`
- Evidence: texas 1923-02-24: 33-26
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice 2006–07 p156 gives Rice 32–26 on Feb24; secondary dated series agrees. Texas 2011–12 lists a 26–33 loss. Prefer explicitly dated frozen score provisionally over year-only series; no independent contemporary proof.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=34 | https://texaslonghorns.com/documents/download/2011/11/17/2011-12-mbb-factbook.pdf#page=67 | https://mcubed.net/ncaab/series/rice/tx.shtml

### 95. DISCREPANCY-RICE-1922-23-019-GAME_DATE

- Category: discrepancy
- Matchup: oklahoma-state vs rice
- Dates: source 1923-03-05; canonical 1923-03-06
- Field: game_date
- Source value: `1923-03-05`
- Canonical value: `1923-03-06`
- Evidence: oklahoma-state 1923-03-06: 1923-03-06
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice 2006–07 p156 dates Rice 28–21 March5; secondary series dates March6. No new independent institutional or contemporary date tie-break retrieved. Retain both dates.

0022 convergence: Rice March5 versus canonical March6 for the 28–21 Oklahoma State result. Secondary evidence favors March6 but not independently decisive. Recommend unresolved date.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=34 | https://www.mcubed.net/ncaab/series/rice/okst.shtml

### 96. DISCREPANCY-RICE-1922-23-019-SITE_TYPE

- Category: discrepancy
- Matchup: oklahoma-state vs rice
- Dates: source 1923-03-05; canonical 1923-03-06
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: oklahoma-state 1923-03-06: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice 2017-18 guide explicitly gives Houston March 5; Oklahoma State 2025-26 guide explicitly gives Stillwater March 6 for identical score; competing dated institutional site claims remain.

0024 convergence: Rice explicit Houston March5 and Oklahoma State explicit Stillwater March6 for the same score remain contradictory. Date disposition in 0022 is also unresolved. Recommend unresolved host and preserve locality alternatives together; no venue or city fabricated.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2018/7/23/Fact_Book.pdf#page=135 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/okstate.com/documents/2025/10/21/2025-26_OSU_MBB_Guide_web-.pdf#page=175

### 97. DISCREPANCY-RICE-1923-24-003-SCORE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1924-01-14
- Field: score
- Source value: `17-14`
- Canonical value: `18-15`
- Evidence: baylor 1924-01-14: 18-15
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice 2006–07 p156 gives Baylor 17–14 Jan14 at Waco; Baylor 2016–17 p97 gives 18–15 explicitly Jan14 Waco, secondary agrees. No contemporary tie-break; both institutional records dated.

0020 convergence (controls over earlier transcription where explicitly corrected): Rice 2007 and 2023–24 images give Baylor 17–14 Jan14 Waco; Baylor dated reciprocal 18–15. Exact date and site agree, both totals differ. Recommend unresolved.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=34 | https://baylorbears.com/documents/download/2016/11/8/_bay_m_baskbl_2016_17_misc_non_event__1617-ma-section05.pdf#page=39 | https://www.mcubed.net/ncaab/series/rice/baylor.shtml | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__records-07mbb.pdf?timestamp=20180717013649#page=34 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2023/11/3/2023-24_MBB_Fact_Book.pdf?timestamp=20231103073006#page=84

### 98. DISCREPANCY-RICE-1923-24-004-SCORE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1924-01-15
- Field: score
- Source value: `12-8`
- Canonical value: `11-5`
- Evidence: baylor 1924-01-15: 11-5
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice 2006–07 p156 gives Baylor 12–8 Jan15 at Waco, secondary agrees; Baylor 2016–17 p97 gives 11–5 explicitly Jan15 Waco. No contemporary tie-break; both institutional records dated.

0020 convergence (controls over earlier transcription where explicitly corrected): Rice 2007 and 2023–24 images give Baylor 12–8 Jan15 Waco; Baylor dated reciprocal 11–5. Identity clear but no decisive score evidence. Recommend unresolved.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=34 | https://baylorbears.com/documents/download/2016/11/8/_bay_m_baskbl_2016_17_misc_non_event__1617-ma-section05.pdf#page=39 | https://www.mcubed.net/ncaab/series/rice/baylor.shtml | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__records-07mbb.pdf?timestamp=20180717013649#page=34 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2023/11/3/2023-24_MBB_Fact_Book.pdf?timestamp=20231103073006#page=84

### 99. DISCREPANCY-RICE-1923-24-005-SCORE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1924-01-18
- Field: score
- Source value: `14-33`
- Canonical value: `14-32`
- Evidence: texas 1924-01-18: 14-32
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice 2006–07 p156 gives Texas 33–14; Texas 2011–12 p66 gives 32–14; dated secondary series agrees with Texas. Genuine competing institutional scores.

0020 convergence (controls over earlier transcription where explicitly corrected): Rice 2007 and 2023–24 images give Texas 33–14 Jan18; Texas 2020–21 p78 gives 32–14, and the Jan19 companion score 40–22 agrees. No deciding evidence for Texas's one-point difference. Recommend unresolved.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=34 | https://texaslonghorns.com/documents/download/2011/11/17/2011-12-mbb-factbook.pdf#page=67 | https://mcubed.net/ncaab/series/rice/tx.shtml | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__records-07mbb.pdf?timestamp=20180717013649#page=34 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2023/11/3/2023-24_MBB_Fact_Book.pdf?timestamp=20231103073006#page=84 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/texassports_com/documents/2020/11/23/2020_21_Texas_Basketball_fact_book.pdf?timestamp=20201123112108#page=79

### 100. DISCREPANCY-RICE-1923-24-009-GAME_DATE

- Category: discrepancy
- Matchup: baylor vs rice
- Dates: source 1924-02-01; canonical 1924-02-02
- Field: game_date
- Source value: `1924-02-01`
- Canonical value: `1924-02-02`
- Evidence: baylor 1924-02-02: 1924-02-02
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice p156 gives Feb1 Rice 33–17, Feb2 Baylor 26–22; Baylor 2011–12 p95 reverses dates (Feb1 Baylor 26–22, Feb2 Rice 33–17) and gives Waco rather than Rice home; secondary agrees with Rice dates. Preserve coupled score-to-date/site conflict; no automatic transposition.

0022 convergence: Rice 33–17 win Feb1 versus Baylor's Feb2, with reciprocal site disagreement and the other result reversed. Recommend unresolved date for the retained win identity, coupled to the companion loss and site review; do not infer order from score.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=34 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/baylorbears.com/documents/2011/10/28/_bay_m_baskbl_2011_12_misc_non_event__1112-ma-section05.pdf?timestamp=20180516122512#page=33 | https://www.mcubed.net/ncaab/series/rice/baylor.shtml

### 101. DISCREPANCY-RICE-1923-24-009-SITE_TYPE

- Category: discrepancy
- Matchup: baylor vs rice
- Dates: source 1924-02-01; canonical 1924-02-02
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: baylor 1924-02-02: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Owner-approved Rice source notation ruling, 2026-12-07; SEASON_NOTATION_HOME_DEFAULT; Rice 2026–27 Men’s Basketball Fact Book, All-Time Results, printed pp. 82–96; SHA-256 1bae349dd1fc86bd1eb7e06be3cc9927899a4a9e5f729fec3ece5803dceaa92b, printed p. 82; literal row preserved.; https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2018/11/12/2018_19_MBB_Fact_Book.pdf#page=127; 2018–19 Rice fact book printed p125, explicit Houston entry; locality only, no inference of building or H/A/N.. Rice has explicit institutional locality in addition to demonstrated home-default notation; reciprocal classification and Waco venue/location are based on unmarked schedule/home chronology. Recommend Rice's evidence with historical conflict retained, not building inference.

### 102. DISCREPANCY-RICE-1923-24-010-GAME_DATE

- Category: discrepancy
- Matchup: baylor vs rice
- Dates: source 1924-02-02; canonical 1924-02-01
- Field: game_date
- Source value: `1924-02-02`
- Canonical value: `1924-02-01`
- Evidence: baylor 1924-02-01: 1924-02-01
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice p156 gives Feb2 Baylor 26–22; Baylor p95 gives Feb1, with other meeting reversed and competing site. Secondary dates Feb2. Resolve pair jointly; no independent contemporary tie-break.

0022 convergence: Rice records Baylor 26–22 win Feb2 versus Baylor Feb1. Pair is transposed across institutional histories and site differs. Recommend unresolved date jointly with companion; preserve coherent identity assignments.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=34 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/baylorbears.com/documents/2011/10/28/_bay_m_baskbl_2011_12_misc_non_event__1112-ma-section05.pdf?timestamp=20180516122512#page=33 | https://www.mcubed.net/ncaab/series/rice/baylor.shtml

### 103. DISCREPANCY-RICE-1923-24-010-SITE_TYPE

- Category: discrepancy
- Matchup: baylor vs rice
- Dates: source 1924-02-02; canonical 1924-02-01
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: baylor 1924-02-01: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Owner-approved Rice source notation ruling, 2026-12-07; SEASON_NOTATION_HOME_DEFAULT; Rice 2026–27 Men’s Basketball Fact Book, All-Time Results, printed pp. 82–96; SHA-256 1bae349dd1fc86bd1eb7e06be3cc9927899a4a9e5f729fec3ece5803dceaa92b, printed p. 82; literal row preserved.; https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2018/11/12/2018_19_MBB_Fact_Book.pdf#page=127; 2018–19 Rice fact book printed p125, explicit Houston entry; locality only, no inference of building or H/A/N.. Rice has explicit institutional locality in addition to demonstrated home-default notation; reciprocal classification and Waco venue/location are based on unmarked schedule/home chronology. Recommend Rice's evidence with historical conflict retained, not building inference.

### 104. DISCREPANCY-RICE-1923-24-011-SCORE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1924-02-08
- Field: score
- Source value: `10-39`
- Canonical value: `10-38`
- Evidence: texas 1924-02-08: 10-38
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice 2006–07 p156 gives Texas 39–10; Texas 2011–12 p66 gives 38–10; secondary dated series agrees with Texas. No contemporary tie-break.

0020 convergence (controls over earlier transcription where explicitly corrected): Rice 2007 and 2023–24 images give Texas 39–10 Feb8; Texas 2020–21 gives 38–10, with the Feb9 companion 32–9 matching. Both institutional versions persistent. Recommend unresolved.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=34 | https://texaslonghorns.com/documents/download/2011/11/17/2011-12-mbb-factbook.pdf#page=67 | https://mcubed.net/ncaab/series/rice/tx.shtml | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__records-07mbb.pdf?timestamp=20180717013649#page=34 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2023/11/3/2023-24_MBB_Fact_Book.pdf?timestamp=20231103073006#page=84 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/texassports_com/documents/2020/11/23/2020_21_Texas_Basketball_fact_book.pdf?timestamp=20201123112108#page=79

### 105. CONDITIONAL-DISCREPANCY-RICE-1923-24-015-CBBG-0003054-GAME_DATE

- Category: discrepancy
- Matchup: arkansas vs rice
- Dates: source 1924-02-22; canonical 1924-02-23
- Field: game_date
- Source value: `1924-02-22`
- Canonical value: `1924-02-23`
- Evidence: arkansas 1924-02-23: 1924-02-23
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice p156 gives Feb22 Arkansas 29–22; Arkansas 2024–25 p174 screenshot gives Feb23 Arkansas 29–22 and Feb22 loss with literal 22–19. Secondary adopts Arkansas dates. Preserve paired identity/date/score challenge with 1923-24-016 documented in 0015.

0023 convergence: Identity 0003 recovered contemporary Rice 1924 Campanile transcription lists loss 22–29 then win 30–19, matching Rice frozen order; Arkansas dates reverse the outcomes. Transcription is contemporaneous source evidence of order, not explicit exact dates or independently visually checked scan. Recommend Rice Feb22 provisionally as the first of two dated games, paired with Feb23 win and existing unique loss binding CBBG-0003054; exact patch must check pair, no third game.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=34 | https://arkansasrazorbacks.com/stats/mbb/2024-25/Section_6_-_Records_Thru_2023-24_Web.pdf#page=46 | https://www.mcubed.net/ncaab/series/ar/rice.shtml | https://www.scribd.com/document/955381823/Campanile-1924-Rice | https://github.com/pollackelliott/college-basketball-history/blob/7b0f43ddf7743626e0df10c7f2fe6c598c41f004/transport/rice-stage2-recommendations/identity-working-0003.json
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0003054`

### 106. CONDITIONAL-DISCREPANCY-RICE-1923-24-016-CBBG-0003054-SCORE

- Category: conditional_discrepancy
- Matchup: arkansas vs rice
- Date: 1924-02-23
- Field: score
- Source value: `19-30`
- Canonical value: `29-22`
- Evidence: arkansas 1924-02-23: 29-22
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0003053
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0003054`

### 107. CONDITIONAL-DISCREPANCY-RICE-1923-24-016-CBBG-0003054-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: arkansas vs rice
- Date: 1924-02-23
- Field: result_winner_team_key
- Source value: `rice`
- Canonical value: `arkansas`
- Evidence: arkansas 1924-02-23: arkansas
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0003053
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0003054`

### 108. DISCREPANCY-RICE-1923-24-019-SCORE

- Category: discrepancy
- Matchup: oklahoma-state vs rice
- Date: 1924-03-03
- Field: score
- Source value: `32-19`
- Canonical value: `32-16`
- Evidence: oklahoma-state 1924-03-03: 32-16
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice 2006–07 p156 explicitly gives Oklahoma State 32–19 March3 and 33–25 March4, both away. Oklahoma State 1975–76 p34 gives 32–16 and 32–25 without dates. Competing paired scores, no contemporary tie-break; preserve both claims.

0021 convergence: Both Rice and Oklahoma State older series contain two same-winner games, but first Rice total differs 19 vs 16 and companion score also differs. Pair does not corroborate either exact score. Propose unresolved on the retained identity, subject to pair check in exact map.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=34 | https://okstate.com/documents/download/2024/9/27/1975-76_OSU_MBB_Guide.pdf#page=19

### 109. DISCREPANCY-RICE-1925-26-004-SCORE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1926-01-18
- Field: score
- Source value: `23-21`
- Canonical value: `14-13`
- Evidence: baylor 1926-01-18: 14-13
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice 2006–07 p157 gives Baylor 23–21 Jan18 at Rice; Baylor 2016–17 p97 lists 14–13 at Waco, conflicting score and site. Secondary gives 23–21 at Rice. No independent contemporary confirmation; preserve linked site conflict.

0021 convergence: The dated Rice 23–21 claim and undated Baylor 14–13 claim conflict in both points and site. Targeted new searches returned mcubed Rice and Baylor schedules, both 23–21 but the same dataset. No contemporary tie-break retrieved. Propose unresolved score; retain coupled site and identity challenge before exact map.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=35 | https://baylorbears.com/documents/download/2016/11/8/_bay_m_baskbl_2016_17_misc_non_event__1617-ma-section05.pdf#page=39 | https://www.mcubed.net/ncaab/series/rice/baylor.shtml | https://mcubed.net/ncaab/yearly/rice/1926.shtml | https://mcubed.net/ncaab/yearly/baylor/1926.shtml

### 110. DISCREPANCY-RICE-1925-26-004-SITE_TYPE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1926-01-18
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: baylor 1926-01-18: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Owner-approved Rice source notation ruling, 2026-12-07; SEASON_NOTATION_HOME_DEFAULT; Rice 2026–27 Men’s Basketball Fact Book, All-Time Results, printed pp. 82–96; SHA-256 1bae349dd1fc86bd1eb7e06be3cc9927899a4a9e5f729fec3ece5803dceaa92b, printed p. 82; literal row preserved.; https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2018/11/12/2018_19_MBB_Fact_Book.pdf#page=127; 2018–19 Rice fact book printed p125, explicit Houston entry; locality only, no inference of building or H/A/N.. Rice has explicit institutional locality in addition to demonstrated home-default notation; reciprocal classification and Waco venue/location are based on unmarked schedule/home chronology. Recommend Rice's evidence with historical conflict retained, not building inference.

### 111. IDENTITY-RICE-1925-26-006

- Category: identity
- Matchup: rice vs texas-a-m
- Dates: source 1926-01-22; canonical [unknown];[unknown]
- Field: game_identity
- Source value: `date=1926-01-22; score=29-31`
- Canonical value: `CBBG-0065629;CBBG-0065630`
- Evidence: CBBG-0065629 1925-1926 [unknown] 30-32 sources=texas-a-m; CBBG-0065630 1925-1926 [unknown] 28-32 sources=texas-a-m
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0065629`
- Basis: Two-game pair-season, second exact score already matched; first 29-31 versus 30-32, same margin and corresponding home/away evidence.

### 112. CONDITIONAL-DISCREPANCY-RICE-1925-26-006-CBBG-0065629-SCORE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1926-01-22; canonical [unknown]
- Field: score
- Source value: `29-31`
- Canonical value: `30-32`
- Evidence: texas-a-m [unknown]: 30-32
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice 2006–07 p157 dates A&M 31–29 Jan22 and 32–28 Jan26. A&M 2010–11 p139 gives 32–30 away and 32–28 home. Secondary dated series agrees with Rice. First score differs by one point for each team, second anchors order; provisional dated-source preference.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=35 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/tamu.sidearmsports.com/documents/2011/8/4/2010-11MBKBsupplement.pdf?timestamp=20150430065324#page=140 | https://mcubed.net/ncaab/series/txam/rice.shtml
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065629`

### 113. CONDITIONAL-DISCREPANCY-RICE-1925-26-006-CBBG-0065630-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1926-01-22; canonical [unknown]
- Field: score
- Source value: `29-31`
- Canonical value: `28-32`
- Evidence: texas-a-m [unknown]: 28-32
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0065629
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065630`

### 114. CONDITIONAL-DISCREPANCY-RICE-1925-26-006-CBBG-0065630-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1926-01-22; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0065629
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065630`

### 115. DISCREPANCY-RICE-1925-26-012-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1926-02-20
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: smu 1926-02-20: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice 2007 printed p146 explicitly marks SMU-h for exact score/date; 2026–27 chronological at and series Dallas agree. Preserve conflicting SMU reciprocal site. Prefer the explicit additional institutional host/locale evidence over conflicting reciprocal schedule notation; competing literal assertions and venue records retained.

### 116. DISCREPANCY-RICE-1925-26-014-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1926-02-26
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: smu 1926-02-26: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice 2007 exact host/score entry and 2024–25 series list Feb 26, 1926, L9–23 at Houston; SMU reciprocal also Feb 26 but explicitly SMU HOME/Dallas. Correct date only and retain Rice explicit host/locale; genuine contradictory SMU host/venue preserved. No building assignment. Prefer the explicit additional institutional host/locale evidence over conflicting reciprocal schedule notation; competing literal assertions and venue records retained.

### 117. DISCREPANCY-RICE-1926-27-002-SCORE

- Category: discrepancy
- Matchup: arkansas vs rice
- Date: 1927-01-08
- Field: score
- Source value: `33-18`
- Canonical value: `34-18`
- Evidence: arkansas 1927-01-08: 34-18
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice p157 gives Arkansas 36–18 Jan7 and 33–18 Jan8; Arkansas 2024–25 series gives 36–18 and 34–18 both Jan7. HogStats dates 34–18 Jan8 while mcubed gives 33–18 Jan8. Conflicting second scores; date duplication in Arkansas weakens exact dating but does not establish score.

0021 convergence: Paired Jan7/8 games share first score 36–18; second Arkansas total differs 33 vs 34. Arkansas date duplication does not establish that either total is correct. Secondary sources divide. Propose unresolved second score.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=35 | https://arkansasrazorbacks.com/stats/mbb/2024-25/2024-25_Arkansas_MBB_Media_Guide_Full.pdf#page=176 | https://www.hogstats.com/seriesresults.php?opponent=Rice | https://www.mcubed.net/ncaab/series/ar/rice.shtml

### 118. DISCREPANCY-RICE-1926-27-005-SCORE

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1927-01-22
- Field: score
- Source value: `15-44`
- Canonical value: `14-45`
- Evidence: smu 1927-01-22: 14-45
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice 2006–07 p157 and secondary series give SMU 44–15; SMU almanac lists 45–14 Jan22. Competing institutional claims.

0020 convergence (controls over earlier transcription where explicitly corrected): Rice 2007 p146 and 2023–24 p84 images agree SMU 44–15 Jan22; SMU almanac gives 45–14. Both points differ and no source establishes correction. Recommend unresolved.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=35 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/smumustangs.com/documents/2019/3/18/2016_17SMU_MBB_Almanac.pdf?timestamp=20190318015757#page=98 | https://www.mcubed.net/ncaab/series/rice/smu.shtml | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__records-07mbb.pdf?timestamp=20180717013649#page=34 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2023/11/3/2023-24_MBB_Fact_Book.pdf?timestamp=20231103073006#page=85

### 119. IDENTITY-RICE-1926-27-008

- Category: identity
- Matchup: rice vs texas-a-m
- Dates: source 1927-02-23; canonical [unknown];[unknown]
- Field: game_identity
- Source value: `date=1927-02-23; score=20-40`
- Canonical value: `CBBG-0065641;CBBG-0065647`
- Evidence: CBBG-0065641 1926-1927 [unknown] 28-29 sources=texas-a-m; CBBG-0065647 1926-1927 [unknown] 20-44 sources=texas-a-m
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0065647`
- Basis: Two-game pair-season, first exact score already matched; second 20-40 versus 20-44, both at Texas A&M.

### 120. CONDITIONAL-DISCREPANCY-RICE-1926-27-008-CBBG-0065641-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1927-02-23; canonical [unknown]
- Field: score
- Source value: `20-40`
- Canonical value: `28-29`
- Evidence: texas-a-m [unknown]: 28-29
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0065647
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065641`

### 121. CONDITIONAL-DISCREPANCY-RICE-1926-27-008-CBBG-0065641-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1927-02-23; canonical [unknown]
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: texas-a-m [unknown]: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0065647
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065641`

### 122. CONDITIONAL-DISCREPANCY-RICE-1926-27-008-CBBG-0065647-SCORE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1927-02-23; canonical [unknown]
- Field: score
- Source value: `20-40`
- Canonical value: `20-44`
- Evidence: texas-a-m [unknown]: 20-44
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice 2006–07 p157 gives A&M 40–20 Feb23, secondary agrees; A&M 2010–11 p139 gives 44–20 without date. Competing institutional scores; no contemporary tie-break.

0020 convergence (controls over earlier transcription where explicitly corrected): Rice 2007 p147 and 2023–24 p84 images agree A&M 40–20 Feb23; reciprocal 44–20 undated. No source establishes which A&M total is right. Recommend unresolved.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=35 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/tamu.sidearmsports.com/documents/2011/8/4/2010-11MBKBsupplement.pdf?timestamp=20150430065324#page=140 | https://mcubed.net/ncaab/series/txam/rice.shtml | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__records-07mbb.pdf?timestamp=20180717013649#page=35 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2023/11/3/2023-24_MBB_Fact_Book.pdf?timestamp=20231103073006#page=85
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065647`

### 123. DISCREPANCY-RICE-1927-28-005-SITE_TYPE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1928-01-28
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: baylor 1928-01-28: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Owner-approved Rice source notation ruling, 2026-12-07; SEASON_NOTATION_HOME_DEFAULT; Rice 2026–27 Men’s Basketball Fact Book, All-Time Results, printed pp. 82–96; SHA-256 1bae349dd1fc86bd1eb7e06be3cc9927899a4a9e5f729fec3ece5803dceaa92b, printed p. 83; literal row preserved.; https://texashistory.unt.edu/ark:/67531/metapth1854206/m1/14/; Jan 27 1928 preview identifies Saturday Jan 28 Baylor at City Auditorium. Exact-game preview/photo or documented tournament/home-facility chronology supports Rice's accepted HOME claim. Baylor venue assignment is based on opposing schedule classification, not a separately documented exact event.

### 124. DISCREPANCY-RICE-1927-28-008-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs tcu
- Date: 1928-02-13
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: tcu 1928-02-13: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Both official fact-book rows explicitly say at the opponent; TCU historical schedule and secondary bilateral results favor Rice HOME, but no contemporary exact-site record established. Preserve conflicting frozen claim pending combined site review.

0024 convergence: Both literal rows explicitly assert at the other school. TCU retrospective schedule and secondary chronology favor Rice home but do not independently settle competing affirmative notation. Recommend unresolved, no location inferred.
Evidence locators: https://gofrogs.com/sports/mens-basketball/schedule/1927-28 | https://mcubed.net/ncaab/yearly/tcu/1928.shtml
Owner expressly agreed to proposed canonical UNKNOWN on 2026-12-10 (Rice Implementation succession, 'Agreed. Continue'), preserving both competing institutional assertions and unresolved discrepancy. This supersedes only the earlier proposed canonical HOME retention, not source H/A/N or any score, date, winner or identity recommendation. Final sealed application remains subject to consolidated Owner Gate 1.

### 125. DISCREPANCY-RICE-1927-28-009-SCORE

- Category: discrepancy
- Matchup: arkansas vs rice
- Date: 1928-02-17
- Field: score
- Source value: `21-11`
- Canonical value: `20-11`
- Evidence: arkansas 1928-02-17: 20-11
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice p157 gives Arkansas 21–11 Feb17 and 27–23 Feb18. Arkansas modern guide gives 20–11 and 28–23 both Feb18; older guide gives same scores without dates. HogStats dates 20–11 Feb17. No contemporary score tie-break.

0021 convergence: Paired Feb17/18 Arkansas wins retain distinct 21–11 vs 20–11 first scores. Repeated Arkansas editions and secondary HogStats are not independent tie-breaks. Duplicate dates in Arkansas guide warrant caution, not reversal. Propose unresolved.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=35 | https://arkansasrazorbacks.com/stats/mbb/2024-25/2024-25_Arkansas_MBB_Media_Guide_Full.pdf#page=176 | https://arkansasrazorbacks.com/pdf/mbasketball/Media%20Guides/2012-13%20Media%20Guide.pdf#page=165 | https://www.hogstats.com/seriesresults.php?opponent=Rice

### 126. DISCREPANCY-RICE-1927-28-010-SCORE

- Category: discrepancy
- Matchup: arkansas vs rice
- Date: 1928-02-18
- Field: score
- Source value: `27-23`
- Canonical value: `28-23`
- Evidence: arkansas 1928-02-18: 28-23
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice p157 and mcubed give Arkansas 27–23 Feb18; Arkansas 2012–13 and 2024–25 guides and HogStats give 28–23. No contemporary tie-break; preserve the paired Feb17 conflict.

0021 convergence: Paired second Arkansas win has conflicting 27–23 vs 28–23. No deciding evidence beyond institutional consistency. Propose unresolved, separately from the first game.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=35 | https://arkansasrazorbacks.com/stats/mbb/2024-25/2024-25_Arkansas_MBB_Media_Guide_Full.pdf#page=176 | https://arkansasrazorbacks.com/pdf/mbasketball/Media%20Guides/2012-13%20Media%20Guide.pdf#page=165 | https://www.hogstats.com/seriesresults.php?opponent=Rice | https://www.mcubed.net/ncaab/series/ar/rice.shtml

### 127. CONDITIONAL-DISCREPANCY-RICE-1927-28-012-CBBG-0102514-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1928-02-25; canonical 1928-02-24
- Field: game_date
- Source value: `1928-02-25`
- Canonical value: `1928-02-24`
- Evidence: tcu 1928-02-24: 1928-02-24
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was FORCE_NEW
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102514`

### 128. DISCREPANCY-RICE-1928-29-005-SCORE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1929-01-28
- Field: score
- Source value: `25-55`
- Canonical value: `25-56`
- Evidence: texas 1929-01-28: 25-56
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice 2006–07 p157 explicitly dates Texas 55–25 Jan28; secondary series agrees. Texas year-only series gives 56–25. Prefer dated Rice assertion provisionally.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=35 | https://texaslonghorns.com/documents/download/2011/11/17/2011-12-mbb-factbook.pdf#page=67 | https://mcubed.net/ncaab/series/rice/tx.shtml

### 129. DISCREPANCY-RICE-1928-29-006-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1929-02-09
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: smu 1929-02-09: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice 2007 exact score explicitly marks Rice-h (PDF p35); 2026–27 chronological unmarked in demonstrated notation season and exact named series Houston corroborate. Supersede prior reciprocal classification; retain prior venue and site assertion in evidence and exact parent. Prefer the explicit additional institutional host/locale evidence over conflicting reciprocal schedule notation; competing literal assertions and venue records retained.

### 130. DISCREPANCY-RICE-1928-29-009-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1929-02-18
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: smu 1929-02-18: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice 2007 printed p147 explicitly marks SMU-h for exact score/date; 2026–27 chronological at and series Dallas agree. Preserve conflicting SMU reciprocal site. Prefer the explicit additional institutional host/locale evidence over conflicting reciprocal schedule notation; competing literal assertions and venue records retained.

### 131. IDENTITY-RICE-1928-29-012

- Category: identity
- Matchup: rice vs baylor
- Dates: source 1929-03-02; canonical 1929-01-26;[unknown];[unknown]
- Field: game_identity
- Source value: `date=1929-03-02; score=43-28`
- Canonical value: `CBBG-0099210;CBBG-0099215;CBBG-0099216`
- Evidence: CBBG-0099210 1928-1929 1929-01-26 41-38 sources=baylor; CBBG-0099215 1928-1929 [unknown] 40-20 sources=baylor; CBBG-0099216 1928-1929 [unknown] 36-28 sources=baylor
- Recommended: `REVIEW_REQUIRED`
- Decision: `FORCE_NEW`
- Basis: Rice dated 43-28 home win appears in its older series record and in secondary bilateral results. Neither remaining Baylor candidate (20-40 or 28-36 Rice-oriented, undated losses) has a defensible match. Preserve both existing reciprocal-only canonical candidates separately; no silent reassignment or deletion. Uncertainty: Baylor's two extra undated losses require retained reciprocal-only provenance; no independent exclusion authority.

### 132. CONDITIONAL-DISCREPANCY-RICE-1928-29-012-CBBG-0099210-GAME_DATE

- Category: conditional_discrepancy
- Matchup: baylor vs rice
- Dates: source 1929-03-02; canonical 1929-01-26
- Field: game_date
- Source value: `1929-03-02`
- Canonical value: `1929-01-26`
- Evidence: baylor 1929-01-26: 1929-01-26
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was FORCE_NEW
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099210`

### 133. CONDITIONAL-DISCREPANCY-RICE-1928-29-012-CBBG-0099210-SCORE

- Category: conditional_discrepancy
- Matchup: baylor vs rice
- Dates: source 1929-03-02; canonical 1929-01-26
- Field: score
- Source value: `28-43`
- Canonical value: `41-38`
- Evidence: baylor 1929-01-26: 41-38
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was FORCE_NEW
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099210`

### 134. CONDITIONAL-DISCREPANCY-RICE-1928-29-012-CBBG-0099210-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: baylor vs rice
- Dates: source 1929-03-02; canonical 1929-01-26
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: baylor 1929-01-26: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was FORCE_NEW
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099210`

### 135. CONDITIONAL-DISCREPANCY-RICE-1928-29-012-CBBG-0099210-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: baylor vs rice
- Dates: source 1929-03-02; canonical 1929-01-26
- Field: result_winner_team_key
- Source value: `rice`
- Canonical value: `baylor`
- Evidence: baylor 1929-01-26: baylor
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was FORCE_NEW
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099210`

### 136. CONDITIONAL-DISCREPANCY-RICE-1928-29-012-CBBG-0099215-SCORE

- Category: conditional_discrepancy
- Matchup: baylor vs rice
- Dates: source 1929-03-02; canonical [unknown]
- Field: score
- Source value: `28-43`
- Canonical value: `40-20`
- Evidence: baylor [unknown]: 40-20
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was FORCE_NEW
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099215`

### 137. CONDITIONAL-DISCREPANCY-RICE-1928-29-012-CBBG-0099215-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: baylor vs rice
- Dates: source 1929-03-02; canonical [unknown]
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: baylor [unknown]: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was FORCE_NEW
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099215`

### 138. CONDITIONAL-DISCREPANCY-RICE-1928-29-012-CBBG-0099215-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: baylor vs rice
- Dates: source 1929-03-02; canonical [unknown]
- Field: result_winner_team_key
- Source value: `rice`
- Canonical value: `baylor`
- Evidence: baylor [unknown]: baylor
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was FORCE_NEW
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099215`

### 139. CONDITIONAL-DISCREPANCY-RICE-1928-29-012-CBBG-0099216-SCORE

- Category: conditional_discrepancy
- Matchup: baylor vs rice
- Dates: source 1929-03-02; canonical [unknown]
- Field: score
- Source value: `28-43`
- Canonical value: `36-28`
- Evidence: baylor [unknown]: 36-28
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was FORCE_NEW
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099216`

### 140. CONDITIONAL-DISCREPANCY-RICE-1928-29-012-CBBG-0099216-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: baylor vs rice
- Dates: source 1929-03-02; canonical [unknown]
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: baylor [unknown]: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was FORCE_NEW
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099216`

### 141. CONDITIONAL-DISCREPANCY-RICE-1928-29-012-CBBG-0099216-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: baylor vs rice
- Dates: source 1929-03-02; canonical [unknown]
- Field: result_winner_team_key
- Source value: `rice`
- Canonical value: `baylor`
- Evidence: baylor [unknown]: baylor
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was FORCE_NEW
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099216`

### 142. DISCREPANCY-RICE-1929-30-006-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1930-01-11
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: smu 1930-01-11: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice 2007 exact score explicitly marks Rice-h (PDF p35); 2026–27 chronological unmarked in demonstrated notation season and exact named series Houston corroborate. Supersede prior reciprocal classification; retain prior venue and site assertion in evidence and exact parent. Prefer the explicit additional institutional host/locale evidence over conflicting reciprocal schedule notation; competing literal assertions and venue records retained.

### 143. DISCREPANCY-RICE-1929-30-007-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1930-01-17
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: smu 1930-01-17: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice 2007 printed p147 explicitly marks SMU-h for exact score/date; 2026–27 chronological at and series Dallas agree. Preserve conflicting SMU reciprocal site. Prefer the explicit additional institutional host/locale evidence over conflicting reciprocal schedule notation; competing literal assertions and venue records retained.

### 144. IDENTITY-RICE-1929-30-010

- Category: identity
- Matchup: rice vs tcu
- Dates: source 1930-02-03; canonical 1930-01-18;1930-01-27
- Field: game_identity
- Source value: `date=1930-02-03; score=24-23`
- Canonical value: `CBBG-0102529;CBBG-0102530`
- Evidence: CBBG-0102529 1929-1930 1930-01-18 24-33 sources=tcu; CBBG-0102530 1929-1930 1930-01-27 24-23 sources=tcu
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0102530`
- Basis: Unique unoccupied candidate with identical oriented score, corroborated by one literal reciprocal source row and one Rice assertion in the pair-season. Date/site disagreements remain separate Gate 1 dispositions.

### 145. CONDITIONAL-DISCREPANCY-RICE-1929-30-010-CBBG-0102529-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1930-02-03; canonical 1930-01-18
- Field: game_date
- Source value: `1930-02-03`
- Canonical value: `1930-01-18`
- Evidence: tcu 1930-01-18: 1930-01-18
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102530
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102529`

### 146. CONDITIONAL-DISCREPANCY-RICE-1929-30-010-CBBG-0102529-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1930-02-03; canonical 1930-01-18
- Field: score
- Source value: `24-23`
- Canonical value: `24-33`
- Evidence: tcu 1930-01-18: 24-33
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102530
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102529`

### 147. CONDITIONAL-DISCREPANCY-RICE-1929-30-010-CBBG-0102529-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1930-02-03; canonical 1930-01-18
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: tcu 1930-01-18: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102530
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102529`

### 148. CONDITIONAL-DISCREPANCY-RICE-1929-30-010-CBBG-0102529-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1930-02-03; canonical 1930-01-18
- Field: result_winner_team_key
- Source value: `rice`
- Canonical value: `tcu`
- Evidence: tcu 1930-01-18: tcu
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102530
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102529`

### 149. CONDITIONAL-DISCREPANCY-RICE-1929-30-010-CBBG-0102530-GAME_DATE

- Category: discrepancy
- Matchup: rice vs tcu
- Dates: source 1930-02-03; canonical 1930-01-27
- Field: game_date
- Source value: `1930-02-03`
- Canonical value: `1930-01-27`
- Evidence: tcu 1930-01-27: 1930-01-27
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice p157 dates Rice 24–23 Feb3; TCU official series dates same score Jan27, both Houston. No contemporary tie-break.

0022 convergence: Rice Feb3 versus TCU Jan27 for same 24–23 result in Houston. No independent evidence favors either specific day. Recommend unresolved date.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=35 | https://gofrogs.com/sports/mbball/opponent-history/rice/54
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102530`

### 150. DISCREPANCY-RICE-1929-30-011-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1930-02-08; canonical [unknown]
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: texas-a-m [unknown]: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Both institutions explicitly mark the game as away, with identical score. No reliable inference from the two contradictory markers.

0024 convergence: Both institutions' explicit away notation conflicts for the exact 26–17 Rice win. Neither unmarked/default convention nor alternating schedule assumptions resolve it. Recommend unresolved site, preserving the opposed claims.
Owner expressly agreed to proposed canonical UNKNOWN on 2026-12-10 (Rice Implementation succession, 'Agreed. Continue'), preserving both competing institutional assertions and unresolved discrepancy. This supersedes only the earlier proposed canonical HOME retention, not source H/A/N or any score, date, winner or identity recommendation. Final sealed application remains subject to consolidated Owner Gate 1.

### 151. DISCREPANCY-RICE-1929-30-016-SITE_TYPE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1930-03-01
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: baylor 1930-03-01: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Owner-approved Rice source notation ruling, 2026-12-07; SEASON_NOTATION_HOME_DEFAULT; Rice 2026–27 Men’s Basketball Fact Book, All-Time Results, printed pp. 82–96; SHA-256 1bae349dd1fc86bd1eb7e06be3cc9927899a4a9e5f729fec3ece5803dceaa92b, printed p. 83; literal row preserved.; https://ricehistorycorner.com/page/149/; https://texashistory.unt.edu/ark:/67531/metapth230156/m1/1/; Rice archives historian identifies City Auditorium as home-games site during 1929-30, including exact March 1 Baylor photo; Jan 10 Thresher confirms Jan 11 SMU there. Bounded season default, no alternate marker in accepted row. Exact-game preview/photo or documented tournament/home-facility chronology supports Rice's accepted HOME claim. Baylor venue assignment is based on opposing schedule classification, not a separately documented exact event.

### 152. DISCREPANCY-RICE-1930-31-009-SCORE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1931-01-17
- Field: score
- Source value: `34-37`
- Canonical value: `33-37`
- Evidence: baylor 1931-01-17: 33-37
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice 2006–07 p157 gives Rice 37–34 Jan17 home, explicitly OT, matching secondary dated series including OT. Baylor 2016–17 p97 lists undated Waco 33–37 loss, no OT notation. Prefer dated and more specific Rice assertion provisionally, preserve competing site/score.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=35 | https://baylorbears.com/documents/download/2016/11/8/_bay_m_baskbl_2016_17_misc_non_event__1617-ma-section05.pdf#page=39 | https://www.mcubed.net/ncaab/series/rice/baylor.shtml

### 153. DISCREPANCY-RICE-1930-31-010-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1931-01-24; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice's accepted demonstrated season notation classifies this exact row HOME; the frozen 2018-19 Rice fact book explicit Houston entry corroborates locality (https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2018/11/12/2018_19_MBB_Fact_Book.pdf#page=128). Texas A&M reciprocal raw row(s) have no affirmative away/home marker for this game and no exact site locality; the undated inferred HOME classification is weaker. Retain all competing literal evidence, and do not infer a building from geography.

### 154. DISCREPANCY-RICE-1930-31-016-GAME_DATE

- Category: discrepancy
- Matchup: rice vs texas
- Dates: source 1931-02-25; canonical 1931-02-26
- Field: game_date
- Source value: `1931-02-25`
- Canonical value: `1931-02-26`
- Evidence: texas 1931-02-26: 1931-02-26
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice p157 gives Feb25 Rice 23–16 at Austin; Texas 2022–23 p81 gives Feb26 same score and secondary concurs. No contemporary tie-break.

0022 convergence: Rice Feb25 versus Texas Feb26 for same 23–16 Austin win; secondary agrees Texas but no independently dated primary tie-break. Recommend unresolved.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=35 | https://texaslonghorns.com/documents/download/2022/10/23/UPDATED_2022-23_Texas_Basketball_fact_book.pdf#page=82 | https://mcubed.net/ncaab/series/rice/tx.shtml

### 155. IDENTITY-RICE-1931-32-003

- Category: identity
- Matchup: rice vs texas-a-m
- Dates: source 1932-01-09; canonical [unknown];[unknown]
- Field: game_identity
- Source value: `date=1932-01-09; score=40-26`
- Canonical value: `CBBG-0065710;CBBG-0065718`
- Evidence: CBBG-0065710 1931-1932 [unknown] 40-29 sources=texas-a-m; CBBG-0065718 1931-1932 [unknown] 6-27 sources=texas-a-m
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0065710`
- Basis: Two-game pair-season, second exact score already matched; first 40-26 versus 40-29. Site conflict separately preserved.

### 156. CONDITIONAL-DISCREPANCY-RICE-1931-32-003-CBBG-0065710-SCORE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1932-01-09; canonical [unknown]
- Field: score
- Source value: `40-26`
- Canonical value: `40-29`
- Evidence: texas-a-m [unknown]: 40-29
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice 2006–07 p157 gives Rice 40–26 at home Jan9; A&M 2010–11 p140 gives Rice 40–29 undated; secondary gives 40–26. No contemporary tie-break; preserve H/A/N review linkage.

0020 convergence (controls over earlier transcription where explicitly corrected): Rice 2007 and 2023–24 images agree 40–26 Jan9; reciprocal 40–29 undated. Second meeting Feb16 is a distinct loss. Identity sequence supports comparison but does not decide the total. Recommend unresolved, preserve linked site.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=35 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/tamu.sidearmsports.com/documents/2011/8/4/2010-11MBKBsupplement.pdf?timestamp=20150430065324#page=141 | https://mcubed.net/ncaab/series/txam/rice.shtml | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__records-07mbb.pdf?timestamp=20180717013649#page=35 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2023/11/3/2023-24_MBB_Fact_Book.pdf?timestamp=20231103073006#page=85
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065710`

### 157. CONDITIONAL-DISCREPANCY-RICE-1931-32-003-CBBG-0065710-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1932-01-09; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice's accepted demonstrated season notation classifies this exact row HOME; the frozen 2018-19 Rice fact book explicit Houston entry corroborates locality (https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2018/11/12/2018_19_MBB_Fact_Book.pdf#page=128). Texas A&M reciprocal raw row(s) have no affirmative away/home marker for this game and no exact site locality; the undated inferred HOME classification is weaker. Retain all competing literal evidence, and do not infer a building from geography.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065710`

### 158. CONDITIONAL-DISCREPANCY-RICE-1931-32-003-CBBG-0065718-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1932-01-09; canonical [unknown]
- Field: score
- Source value: `40-26`
- Canonical value: `6-27`
- Evidence: texas-a-m [unknown]: 6-27
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0065710
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065718`

### 159. CONDITIONAL-DISCREPANCY-RICE-1931-32-003-CBBG-0065718-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1932-01-09; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0065710
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065718`

### 160. CONDITIONAL-DISCREPANCY-RICE-1931-32-003-CBBG-0065718-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1932-01-09; canonical [unknown]
- Field: result_winner_team_key
- Source value: `rice`
- Canonical value: `texas-a-m`
- Evidence: texas-a-m [unknown]: texas-a-m
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0065710
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065718`

### 161. DISCREPANCY-RICE-1931-32-006-SCORE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1932-01-23
- Field: score
- Source value: `19-26`
- Canonical value: `25-22`
- Evidence: texas 1932-01-23: 25-22
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Rice older guide reproduces same transposition of Jan23 and Feb24 outcomes; Texas institutional series gives Rice 25–22 at Houston and Texas 26–19 at Austin. Secondary dated series agrees. Contemporary Texas 1932 Cactus p149 expressly confirms Feb24 Texas 26–19 at Gregory Gym, supporting assignment of the other score to Jan23. Treat as coupled pair, not two independent outcomes; Jan23 preference provisional.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=35 | https://texaslonghorns.com/documents/download/2011/11/17/2011-12-mbb-factbook.pdf#page=67 | https://mcubed.net/ncaab/series/rice/tx.shtml | https://www.e-yearbook.com/yearbooks/University_Texas_Cactus_Yearbook/1932/Page_149.html

### 162. DISCREPANCY-RICE-1931-32-006-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1932-01-23
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: texas 1932-01-23: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Texas records place the exact Rice-oriented score 19-26 on Feb 24 at Austin and 25-22 on Jan 23 at Houston; Rice assigns these scores in opposite order and marks both away. This is a coupled chronology/result/site conflict; do not independently select H/A/N.

0024 convergence: Checkpoint 0013 proposed correcting the transposed January 23 and February 24 scores/winners. Texas reciprocal literal 1/23 at Rice L 22-25 and February 24 at home W 26-19, secondary chronology, and contemporary 1932 Cactus p149 explicitly identifying February 24 Texas 26–19 at Gregory Gym jointly support the ordered pair. Recommend Rice HOME Jan23, as a coupled correction, not an inference from Houston alone. Exact early Rice building not established; preserve original AWAY notation and separately resolve venue/locality obligations.
Evidence locators: https://mcubed.net/ncaab/series/tx/rice.shtml | https://www.e-yearbook.com/yearbooks/University_Texas_Cactus_Yearbook/1932/Page_149.html | https://mcubed.net/ncaab/yearly/rice/1932.shtml

### 163. DISCREPANCY-RICE-1931-32-006-RESULT_WINNER_TEAM_KEY

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1932-01-23
- Field: result_winner_team_key
- Source value: `texas`
- Canonical value: `rice`
- Evidence: texas 1932-01-23: rice
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Rice older guide reproduces same transposition of Jan23 and Feb24 outcomes; Texas institutional series gives Rice 25–22 at Houston and Texas 26–19 at Austin. Secondary dated series agrees. Contemporary Texas 1932 Cactus p149 expressly confirms Feb24 Texas 26–19 at Gregory Gym, supporting assignment of the other score to Jan23. Treat as coupled pair, not two independent outcomes; Jan23 preference provisional.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=35 | https://texaslonghorns.com/documents/download/2011/11/17/2011-12-mbb-factbook.pdf#page=67 | https://mcubed.net/ncaab/series/rice/tx.shtml | https://www.e-yearbook.com/yearbooks/University_Texas_Cactus_Yearbook/1932/Page_149.html

### 164. DISCREPANCY-RICE-1931-32-011-SCORE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1932-02-23
- Field: score
- Source value: `36-21`
- Canonical value: `36-23`
- Evidence: baylor 1932-02-23: 36-23
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice 2006–07 p157 gives Baylor 36–21 Feb23 Waco; Baylor 2016–17 p97 gives undated Waco 36–23 win, secondary agrees. No contemporary tie-break.

0021 convergence: Accumulated Rice dated 36–21 and Baylor undated 36–23 claims agree winner and Baylor total. Secondary series repeats reciprocal. No material differentiator beyond competing institutional evidence. Propose unresolved Rice point total, not a preferred score.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=35 | https://baylorbears.com/documents/download/2016/11/8/_bay_m_baskbl_2016_17_misc_non_event__1617-ma-section05.pdf#page=39 | https://www.mcubed.net/ncaab/series/rice/baylor.shtml

### 165. DISCREPANCY-RICE-1931-32-012-SCORE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1932-02-24
- Field: score
- Source value: `25-22`
- Canonical value: `19-26`
- Evidence: texas 1932-02-24: 19-26
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Contemporary Texas 1932 Cactus p149 explicitly reports Texas 26–19 over Rice at Gregory Gym Feb24. Texas institutional series and dated secondary series agree; frozen score appears transposed with Jan23. Preserve linked site obligations and correct winner coherently.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=35 | https://texaslonghorns.com/documents/download/2011/11/17/2011-12-mbb-factbook.pdf#page=67 | https://mcubed.net/ncaab/series/rice/tx.shtml | https://www.e-yearbook.com/yearbooks/University_Texas_Cactus_Yearbook/1932/Page_149.html

### 166. DISCREPANCY-RICE-1931-32-012-RESULT_WINNER_TEAM_KEY

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1932-02-24
- Field: result_winner_team_key
- Source value: `rice`
- Canonical value: `texas`
- Evidence: texas 1932-02-24: texas
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Contemporary Texas 1932 Cactus p149 explicitly reports Texas 26–19 over Rice at Gregory Gym Feb24. Texas institutional series and dated secondary series agree; frozen score appears transposed with Jan23. Preserve linked site obligations and correct winner coherently.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=35 | https://texaslonghorns.com/documents/download/2011/11/17/2011-12-mbb-factbook.pdf#page=67 | https://mcubed.net/ncaab/series/rice/tx.shtml | https://www.e-yearbook.com/yearbooks/University_Texas_Cactus_Yearbook/1932/Page_149.html

### 167. CONDITIONAL-DISCREPANCY-RICE-1931-32-013-CBBG-0003231-GAME_DATE

- Category: discrepancy
- Matchup: arkansas vs rice
- Dates: source 1932-02-26; canonical 1932-02-27
- Field: game_date
- Source value: `1932-02-26`
- Canonical value: `1932-02-27`
- Evidence: arkansas 1932-02-27: 1932-02-27
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice p157 dates Arkansas 25–23 Feb26 at Rice; Arkansas 2024–25 p174 screenshot gives Feb27 same score; secondary agrees Rice date. Preserve paired sequence and identity obligation. Extracted Arkansas PDF text differs from page image; image controls actual transcription.

0023 convergence: Rice and Arkansas exact first score agrees but dates Feb26/27 differ; second dates Feb27/29 differ. Prior Arkansas screenshot governs over inconsistent extraction. No more probative day evidence in accumulated sources. Propose unresolved date jointly with second match.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=35 | https://arkansasrazorbacks.com/stats/mbb/2024-25/Section_6_-_Records_Thru_2023-24_Web.pdf#page=46 | https://www.mcubed.net/ncaab/series/ar/rice.shtml
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0003231`

### 168. CONDITIONAL-DISCREPANCY-RICE-1931-32-014-CBBG-0003231-SCORE

- Category: conditional_discrepancy
- Matchup: arkansas vs rice
- Date: 1932-02-27
- Field: score
- Source value: `34-19`
- Canonical value: `25-23`
- Evidence: arkansas 1932-02-27: 25-23
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0003232
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0003231`

### 169. IDENTITY-RICE-1932-33-001

- Category: identity
- Matchup: rice vs texas-a-m
- Dates: source 1932-12-13; canonical [unknown];[unknown]
- Field: game_identity
- Source value: `date=1932-12-13; score=50-35`
- Canonical value: `CBBG-0065728;CBBG-0065733`
- Evidence: CBBG-0065728 1932-1933 [unknown] 18-35 sources=texas-a-m; CBBG-0065733 1932-1933 [unknown] 18-26 sources=texas-a-m
- Recommended: `REVIEW_REQUIRED`
- Decision: `FORCE_NEW`
- Basis: Rice's distinct Dec 13 50-35 win does not match either A&M oriented loss in existing candidates; Feb 11 candidate already occupied. Jan 7 35-18 assertion more closely corresponds to the remaining 18-35 reversed-score candidate. Secondary compilation contains both Dec 13 scores (not independent corroboration of separate games). Preserve accepted Dec 13 assertion rather than collapse it. Uncertainty: A&M contemporary yearbook reports season-opening 35-18 victory over Rice; exact date not given. Dec 13 win remains Rice-only.

### 170. CONDITIONAL-DISCREPANCY-RICE-1932-33-001-CBBG-0065728-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1932-12-13; canonical [unknown]
- Field: score
- Source value: `50-35`
- Canonical value: `18-35`
- Evidence: texas-a-m [unknown]: 18-35
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was FORCE_NEW
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065728`

### 171. CONDITIONAL-DISCREPANCY-RICE-1932-33-001-CBBG-0065728-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1932-12-13; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was FORCE_NEW
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065728`

### 172. CONDITIONAL-DISCREPANCY-RICE-1932-33-001-CBBG-0065728-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1932-12-13; canonical [unknown]
- Field: result_winner_team_key
- Source value: `rice`
- Canonical value: `texas-a-m`
- Evidence: texas-a-m [unknown]: texas-a-m
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was FORCE_NEW
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065728`

### 173. CONDITIONAL-DISCREPANCY-RICE-1932-33-001-CBBG-0065733-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1932-12-13; canonical [unknown]
- Field: score
- Source value: `50-35`
- Canonical value: `18-26`
- Evidence: texas-a-m [unknown]: 18-26
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was FORCE_NEW
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065733`

### 174. CONDITIONAL-DISCREPANCY-RICE-1932-33-001-CBBG-0065733-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1932-12-13; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was FORCE_NEW
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065733`

### 175. CONDITIONAL-DISCREPANCY-RICE-1932-33-001-CBBG-0065733-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1932-12-13; canonical [unknown]
- Field: result_winner_team_key
- Source value: `rice`
- Canonical value: `texas-a-m`
- Evidence: texas-a-m [unknown]: texas-a-m
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was FORCE_NEW
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065733`

### 176. IDENTITY-RICE-1932-33-005

- Category: identity
- Matchup: rice vs texas-a-m
- Dates: source 1933-01-07; canonical [unknown];[unknown]
- Field: game_identity
- Source value: `date=1933-01-07; score=35-18`
- Canonical value: `CBBG-0065728;CBBG-0065733`
- Evidence: CBBG-0065728 1932-1933 [unknown] 18-35 sources=texas-a-m; CBBG-0065733 1932-1933 [unknown] 18-26 sources=texas-a-m
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0065728`
- Basis: Only remaining unoccupied reciprocal candidate has exact reversed score 18-35 versus Rice 35-18; A&M contemporaneous 1933 Aggieland yearbook confirms 35-18 A&M victory. Secondary bilateral series lists Jan 7 Rice 35-18 win but also has an inconsistent undated/Dec 13 A&M win entry. Pair provisionally by unique score pair, series order, and unoccupied identity; do not treat conflicting outcomes as settled. Uncertainty: Outcome and date unresolved; possible different games. Gate 1 must consider force-new alternative and preserve both literal accounts.

### 177. CONDITIONAL-DISCREPANCY-RICE-1932-33-005-CBBG-0065728-SCORE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1933-01-07; canonical [unknown]
- Field: score
- Source value: `35-18`
- Canonical value: `18-35`
- Evidence: texas-a-m [unknown]: 18-35
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice 2006–07 p157 lists Dec13 Rice 50–35 and Jan7 Rice 35–18. A&M 2010–11 p140 lists A&M 35–18 and later A&M 26–18, omitting Rice's Dec13 assertion. Contemporary 1933 Aggieland p260 explicitly reports A&M 35–18 but describes it as season opener without date. Secondary dataset contains contradictory Dec13 entries and Jan7 Rice 35–18. Material evidence of A&M win, but uncertain binding to Jan7 rather than Dec13; preserve winner/identity/date obligations. No automatic reversal.

0018 convergence: Contemporary 1933 Aggieland p260 confirms Aggie 35–18 season opener without exact date, while secondary A&M year schedule dates Rice 35–18 Jan7. Existing identity challenge remains: source cannot be bound unambiguously to Jan7 rather than Dec13. No new contemporary date evidence retrieved; preserve both winner and score.

0020 convergence (controls over earlier transcription where explicitly corrected): Rice 2007 and 2023–24 images confirm Dec13 Rice 50–35, Jan7 Rice 35–18 and Feb11 A&M 26–18. Contemporary Aggieland describes A&M 35–18 as season opener without date. This is not safely attributable to Jan7 rather than Dec13. Score and winner cannot be independently finalized until coupled identity/accounting challenge is addressed. Retain pending disposition, not a routine unresolved-score action.

0023 convergence: Identity 0003 explicitly considered Dec13 FORCE_NEW, Jan7 MATCH_CANONICAL:CBBG-0065728, and already occupied Feb11 candidate. The retained three-game Rice count and unique reversed score pair favor retaining that provisional match over creating an additional game without independently dated evidence. Contemporary Aggieland account remains unbound to exact date. Recommend unresolved score conditional on owner choosing existing match; if owner chooses FORCE_NEW, conditional score comparison becomes NOT_APPLICABLE. This is a proposed coupled choice, not resolution of identity uncertainty.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=35 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/tamu.sidearmsports.com/documents/2011/8/4/2010-11MBKBsupplement.pdf?timestamp=20150430065324#page=141 | https://mcubed.net/ncaab/series/txam/rice.shtml | https://www.e-yearbook.com/yearbooks/Texas_A_M_University_Longhorn_Yearbook/1933/Page_260.html | https://mcubed.net/ncaab/yearly/txam/1933.shtml | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__records-07mbb.pdf?timestamp=20180717013649#page=35 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2023/11/3/2023-24_MBB_Fact_Book.pdf?timestamp=20231103073006#page=85 | https://github.com/pollackelliott/college-basketball-history/blob/7b0f43ddf7743626e0df10c7f2fe6c598c41f004/transport/rice-stage2-recommendations/identity-working-0003.json
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065728`

### 178. CONDITIONAL-DISCREPANCY-RICE-1932-33-005-CBBG-0065728-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1933-01-07; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Provisional identity involves reversed outcome and undated A&M row; Houston geography is a supported home default, not independent proof of this exact game. Preserve unresolved site conflict pending combined identity/score adjudication.

0024 convergence: Retain conditional identity CBBG-0065728 as proposed in 0003 and 0023, with unresolved score/winner. Rice marks HOME and records Houston; A&M reciprocal is HOME with College Station/DeWare Field House. Undated reciprocal and the yearbook season-opener account cannot securely distinguish the game. Recommend unresolved site on the match alternative; FORCE_NEW would deactivate the comparison. No facility assumed.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065728`

### 179. CONDITIONAL-DISCREPANCY-RICE-1932-33-005-CBBG-0065728-RESULT_WINNER_TEAM_KEY

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1933-01-07; canonical [unknown]
- Field: result_winner_team_key
- Source value: `rice`
- Canonical value: `texas-a-m`
- Evidence: texas-a-m [unknown]: texas-a-m
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice 2006–07 p157 lists Dec13 Rice 50–35 and Jan7 Rice 35–18. A&M 2010–11 p140 lists A&M 35–18 and later A&M 26–18, omitting Rice's Dec13 assertion. Contemporary 1933 Aggieland p260 explicitly reports A&M 35–18 but describes it as season opener without date. Secondary dataset contains contradictory Dec13 entries and Jan7 Rice 35–18. Material evidence of A&M win, but uncertain binding to Jan7 rather than Dec13; preserve winner/identity/date obligations. No automatic reversal.

0018 convergence: Contemporary 1933 Aggieland p260 confirms Aggie 35–18 season opener without exact date, while secondary A&M year schedule dates Rice 35–18 Jan7. Existing identity challenge remains: source cannot be bound unambiguously to Jan7 rather than Dec13. No new contemporary date evidence retrieved; preserve both winner and score.

0020 convergence (controls over earlier transcription where explicitly corrected): Rice 2007 and 2023–24 images confirm Dec13 Rice 50–35, Jan7 Rice 35–18 and Feb11 A&M 26–18. Contemporary Aggieland describes A&M 35–18 as season opener without date. This is not safely attributable to Jan7 rather than Dec13. Score and winner cannot be independently finalized until coupled identity/accounting challenge is addressed. Retain pending disposition, not a routine unresolved-score action.

0023 convergence: Same conditional paired recommendation as score; no winner adjudicated. Retain current provisional match and present explicit alternative at Gate 1, preserving accepted Dec13 Rice assertion and both literal accounts. If force-new is selected, conditional comparison ceases to apply. Rehearse unresolved winner/score semantics jointly.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=35 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/tamu.sidearmsports.com/documents/2011/8/4/2010-11MBKBsupplement.pdf?timestamp=20150430065324#page=141 | https://mcubed.net/ncaab/series/txam/rice.shtml | https://www.e-yearbook.com/yearbooks/Texas_A_M_University_Longhorn_Yearbook/1933/Page_260.html | https://mcubed.net/ncaab/yearly/txam/1933.shtml | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__records-07mbb.pdf?timestamp=20180717013649#page=35 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2023/11/3/2023-24_MBB_Fact_Book.pdf?timestamp=20231103073006#page=85 | https://github.com/pollackelliott/college-basketball-history/blob/7b0f43ddf7743626e0df10c7f2fe6c598c41f004/transport/rice-stage2-recommendations/identity-working-0003.json
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065728`

### 180. CONDITIONAL-DISCREPANCY-RICE-1932-33-005-CBBG-0065733-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1933-01-07; canonical [unknown]
- Field: score
- Source value: `35-18`
- Canonical value: `18-26`
- Evidence: texas-a-m [unknown]: 18-26
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0065728
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065733`

### 181. CONDITIONAL-DISCREPANCY-RICE-1932-33-005-CBBG-0065733-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1933-01-07; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0065728
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065733`

### 182. CONDITIONAL-DISCREPANCY-RICE-1932-33-005-CBBG-0065733-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1933-01-07; canonical [unknown]
- Field: result_winner_team_key
- Source value: `rice`
- Canonical value: `texas-a-m`
- Evidence: texas-a-m [unknown]: texas-a-m
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0065728
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065733`

### 183. DISCREPANCY-RICE-1932-33-012-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1933-02-11; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice's accepted demonstrated season notation classifies this exact row HOME; the frozen 2018-19 Rice fact book explicit Houston entry corroborates locality (https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2018/11/12/2018_19_MBB_Fact_Book.pdf#page=128). Texas A&M reciprocal raw row(s) have no affirmative away/home marker for this game and no exact site locality; the undated inferred HOME classification is weaker. Retain all competing literal evidence, and do not infer a building from geography.

### 184. DISCREPANCY-RICE-1932-33-017-SCORE

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1933-02-28
- Field: score
- Source value: `24-26`
- Canonical value: `22-26`
- Evidence: smu 1933-02-28: 22-26
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice 2006–07 p157 and secondary series give SMU 26–24; SMU almanac lists 26–22 Feb28. No contemporary tie-break.

0020 convergence (controls over earlier transcription where explicitly corrected): Rice 2007 p147 and 2023–24 p84 images give SMU 26–24 Feb28; reciprocal SMU 26–22 remains disputed. No deciding evidence for Rice points. Recommend unresolved.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=35 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/smumustangs.com/documents/2019/3/18/2016_17SMU_MBB_Almanac.pdf?timestamp=20190318015757#page=98 | https://www.mcubed.net/ncaab/series/rice/smu.shtml | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__records-07mbb.pdf?timestamp=20180717013649#page=35 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2023/11/3/2023-24_MBB_Fact_Book.pdf?timestamp=20231103073006#page=85

### 185. IDENTITY-RICE-1933-34-001

- Category: identity
- Matchup: rice vs texas-a-m
- Dates: source 1934-01-10; canonical [unknown];[unknown]
- Field: game_identity
- Source value: `date=1934-01-10; score=31-29`
- Canonical value: `CBBG-0065744;CBBG-0065751`
- Evidence: CBBG-0065744 1933-1934 [unknown] 31-28 sources=texas-a-m; CBBG-0065751 1933-1934 [unknown] 36-40 sources=texas-a-m
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0065744`
- Basis: Two-game pair-season, second exact score already matched; first 31-29 versus 31-28. Site conflict separately preserved.

### 186. CONDITIONAL-DISCREPANCY-RICE-1933-34-001-CBBG-0065744-SCORE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1934-01-10; canonical [unknown]
- Field: score
- Source value: `31-29`
- Canonical value: `31-28`
- Evidence: texas-a-m [unknown]: 31-28
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice 2006–07 p157 gives Rice 31–29 Jan10, secondary agrees; A&M 2010–11 p140 gives Rice 31–28 undated. No contemporary tie-break; preserve linked site review.

0020 convergence (controls over earlier transcription where explicitly corrected): Rice 2007 and 2023–24 images confirm 31–29 Jan10; A&M 31–28 undated. Same winner and Rice total, one-point A&M discrepancy. No deciding evidence. Recommend unresolved.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=35 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/tamu.sidearmsports.com/documents/2011/8/4/2010-11MBKBsupplement.pdf?timestamp=20150430065324#page=141 | https://mcubed.net/ncaab/series/txam/rice.shtml | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__records-07mbb.pdf?timestamp=20180717013649#page=35 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2023/11/3/2023-24_MBB_Fact_Book.pdf?timestamp=20231103073006#page=85
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065744`

### 187. CONDITIONAL-DISCREPANCY-RICE-1933-34-001-CBBG-0065744-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1934-01-10; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice's accepted demonstrated season notation classifies this exact row HOME; the frozen 2018-19 Rice fact book explicit Houston entry corroborates locality (https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2018/11/12/2018_19_MBB_Fact_Book.pdf#page=128). Texas A&M reciprocal raw row(s) have no affirmative away/home marker for this game and no exact site locality; the undated inferred HOME classification is weaker. Retain all competing literal evidence, and do not infer a building from geography.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065744`

### 188. CONDITIONAL-DISCREPANCY-RICE-1933-34-001-CBBG-0065751-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1934-01-10; canonical [unknown]
- Field: score
- Source value: `31-29`
- Canonical value: `36-40`
- Evidence: texas-a-m [unknown]: 36-40
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0065744
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065751`

### 189. CONDITIONAL-DISCREPANCY-RICE-1933-34-001-CBBG-0065751-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1934-01-10; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0065744
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065751`

### 190. CONDITIONAL-DISCREPANCY-RICE-1933-34-001-CBBG-0065751-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1934-01-10; canonical [unknown]
- Field: result_winner_team_key
- Source value: `rice`
- Canonical value: `texas-a-m`
- Evidence: texas-a-m [unknown]: texas-a-m
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0065744
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065751`

### 191. DISCREPANCY-RICE-1933-34-006-SCORE

- Category: discrepancy
- Matchup: arkansas vs rice
- Date: 1934-02-16
- Field: score
- Source value: `32-20`
- Canonical value: `31-20`
- Evidence: arkansas 1934-02-16: 31-20
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice p157 gives Arkansas 32–20 Feb16, then Rice 25–22 Feb17. Arkansas 2012–13 lists wins 31–29 and 22–20, and 2024–25 lists 31–29 Feb19 and a 25–22 loss Feb17. Canonical 31–20 is another variant. No exact tie-break; preserve potential paired identity/date challenge, do not invent third value resolution.

0021 convergence: Rice frozen and historical 32–20, canonical 31–20 and Arkansas later guide's 31–29 with discrepant date cannot establish one exact score. The companion Rice 25–22 win is a distinct match. Propose unresolved score on existing matched identity; specifically retain identity/date verification obligation before map rehearsal.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=35 | https://arkansasrazorbacks.com/stats/mbb/2024-25/2024-25_Arkansas_MBB_Media_Guide_Full.pdf#page=176 | https://arkansasrazorbacks.com/pdf/mbasketball/Media%20Guides/2012-13%20Media%20Guide.pdf#page=165

### 192. DISCREPANCY-RICE-1933-34-012-SCORE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1934-03-03
- Field: score
- Source value: `32-39`
- Canonical value: `28-39`
- Evidence: baylor 1934-03-03: 28-39
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice 2006–07 p157 dates Rice 39–32 March3 at home, secondary agrees; Baylor 2016–17 p97 gives undated Houston 28–39 loss. Other meeting Rice 45–30 is consistent across records. Prefer dated Rice score provisionally; reciprocal preserved.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=35 | https://baylorbears.com/documents/download/2016/11/8/_bay_m_baskbl_2016_17_misc_non_event__1617-ma-section05.pdf#page=39 | https://www.mcubed.net/ncaab/series/rice/baylor.shtml

### 193. DISCREPANCY-RICE-1934-35-009-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1935-01-05; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice's accepted demonstrated season notation classifies this exact row HOME; the frozen 2018-19 Rice fact book explicit Houston entry corroborates locality (https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2018/11/12/2018_19_MBB_Fact_Book.pdf#page=129). Texas A&M reciprocal raw row(s) have no affirmative away/home marker for this game and no exact site locality; the undated inferred HOME classification is weaker. Retain all competing literal evidence, and do not infer a building from geography.

### 194. DISCREPANCY-RICE-1934-35-013-SCORE

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1935-01-15
- Field: score
- Source value: `19-24`
- Canonical value: `19-32`
- Evidence: smu 1935-01-15: 19-32
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Rice 2006–07 p157 explicitly gives SMU 32–19 Jan15, agreeing with SMU dated almanac and secondary series. Frozen 24–19 contradicted by older cross-institution agreement.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=35 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/smumustangs.com/documents/2019/3/18/2016_17SMU_MBB_Almanac.pdf?timestamp=20190318015757#page=98 | https://www.mcubed.net/ncaab/series/rice/smu.shtml

### 195. DISCREPANCY-RICE-1934-35-018-SCORE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1935-02-09
- Field: score
- Source value: `43-35`
- Canonical value: `49-35`
- Evidence: texas 1935-02-09: 49-35
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice 2006–07 p157 gives Rice 43–35 on Feb9; secondary dated series agrees, Texas year-only series gives 49–35. Prefer dated Rice value provisionally.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=35 | https://texaslonghorns.com/documents/download/2011/11/17/2011-12-mbb-factbook.pdf#page=67 | https://mcubed.net/ncaab/series/rice/tx.shtml

### 196. IDENTITY-RICE-1934-35-022

- Category: identity
- Matchup: rice vs texas
- Dates: source 1935-03-03; canonical 1935-02-09;1935-03-01
- Field: game_identity
- Source value: `date=1935-03-03; score=34-28`
- Canonical value: `CBBG-0059131;CBBG-0059134`
- Evidence: CBBG-0059131 1934-1935 1935-02-09 49-35 sources=texas; CBBG-0059134 1934-1935 1935-03-01 34-28 sources=texas
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0059134`
- Basis: Unique unoccupied candidate with identical oriented score, corroborated by one literal reciprocal source row and one Rice assertion in the pair-season. Date/site disagreements remain separate Gate 1 dispositions.

### 197. CONDITIONAL-DISCREPANCY-RICE-1934-35-022-CBBG-0059131-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs texas
- Dates: source 1935-03-03; canonical 1935-02-09
- Field: game_date
- Source value: `1935-03-03`
- Canonical value: `1935-02-09`
- Evidence: texas 1935-02-09: 1935-02-09
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0059134
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0059131`

### 198. CONDITIONAL-DISCREPANCY-RICE-1934-35-022-CBBG-0059131-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas
- Dates: source 1935-03-03; canonical 1935-02-09
- Field: score
- Source value: `34-28`
- Canonical value: `49-35`
- Evidence: texas 1935-02-09: 49-35
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0059134
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0059131`

### 199. CONDITIONAL-DISCREPANCY-RICE-1934-35-022-CBBG-0059131-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: rice vs texas
- Dates: source 1935-03-03; canonical 1935-02-09
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: texas 1935-02-09: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0059134
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0059131`

### 200. CONDITIONAL-DISCREPANCY-RICE-1934-35-022-CBBG-0059134-GAME_DATE

- Category: discrepancy
- Matchup: rice vs texas
- Dates: source 1935-03-03; canonical 1935-03-01
- Field: game_date
- Source value: `1935-03-03`
- Canonical value: `1935-03-01`
- Evidence: texas 1935-03-01: 1935-03-01
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice p157 gives March3 Rice 34–28 at Austin; Texas p81 gives March1 same score and secondary concurs. No contemporary tie-break.

0022 convergence: Rice March3 versus Texas March1 for 34–28 Austin win. Both explicit institutional days; secondary repeats Texas. Recommend unresolved.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=35 | https://texaslonghorns.com/documents/download/2022/10/23/UPDATED_2022-23_Texas_Basketball_fact_book.pdf#page=82 | https://mcubed.net/ncaab/series/rice/tx.shtml
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0059134`

### 201. DISCREPANCY-RICE-1934-35-023-SCORE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1935-03-04
- Field: score
- Source value: `26-36`
- Canonical value: `34-35`
- Evidence: baylor 1935-03-04: 34-35
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Explicit evidence correction to checkpoint 0014: Rice 2007 p147 page image actually says M4 Rice 36, Baylor-h 26, W; Rice 2023–24 p84 image gives the same. The alleged Baylor 24–6 third result is a transcription error and must not be used as evidence or to raise a new winner challenge. Baylor 35–34 Rice win remains genuine conflicting score (secondary same). Both verified institutional versions agree Rice won; recommend unresolved score only.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=35 | https://baylorbears.com/documents/download/2016/11/8/_bay_m_baskbl_2016_17_misc_non_event__1617-ma-section05.pdf#page=39 | https://www.mcubed.net/ncaab/series/rice/baylor.shtml | https://riceowls.com/documents/download/2007/10/3/_rice_m_baskbl__records-07mbb.pdf#page=35 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__records-07mbb.pdf?timestamp=20180717013649#page=35 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2023/11/3/2023-24_MBB_Fact_Book.pdf?timestamp=20231103073006#page=85 | https://mcubed.net/ncaab/yearly/rice/1935.shtml

### 202. IDENTITY-RICE-1935-36-013

- Category: identity
- Matchup: rice vs lsu
- Dates: source 1936-01-22; canonical 1936-01-23;1936-01-24
- Field: game_identity
- Source value: `date=1936-01-22; score=42-37`
- Canonical value: `CBBG-0040310;CBBG-0040311`
- Evidence: CBBG-0040310 1935-1936 1936-01-23 38-42 sources=lsu; CBBG-0040311 1935-1936 1936-01-24 30-38 sources=lsu
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0040310`
- Basis: Two-game consecutive road series in both ledgers, second exact score matched, first 42-37 versus 42-38 and one-day date disagreement.

### 203. CONDITIONAL-DISCREPANCY-RICE-1935-36-013-CBBG-0040310-GAME_DATE

- Category: discrepancy
- Matchup: lsu vs rice
- Dates: source 1936-01-22; canonical 1936-01-23
- Field: game_date
- Source value: `1936-01-22`
- Canonical value: `1936-01-23`
- Evidence: lsu 1936-01-23: 1936-01-23
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice p157 gives Rice 42–37 Jan22 at LSU, and 38–30 Jan23. LSU 2012–13 lists Rice 42–38 Jan23 and 38–30 Jan24, both at LSU. Distinct paired score and one-day shift; no contemporary tie-break.

0022 convergence: LSU's Jan23/24 sequence and Rice Jan22/23 sequence describe the same ordered two results with a one-point first-game score discrepancy. No exact-date discriminator. Recommend unresolved first date together with companion game, retaining the unresolved score.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=35 | https://static.lsusports.net/assets/docs/mb/pdf/13guide.pdf#page=160
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0040310`

### 204. CONDITIONAL-DISCREPANCY-RICE-1935-36-013-CBBG-0040310-SCORE

- Category: discrepancy
- Matchup: lsu vs rice
- Dates: source 1936-01-22; canonical 1936-01-23
- Field: score
- Source value: `37-42`
- Canonical value: `38-42`
- Evidence: lsu 1936-01-23: 38-42
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice p157 gives Rice 42–37 Jan22 at LSU, and 38–30 Jan23. LSU 2012–13 lists Rice 42–38 Jan23 and 38–30 Jan24, both at LSU. Distinct paired score and one-day shift; no contemporary tie-break.

0021 convergence: Rice 42–37 Jan22 versus LSU reciprocal 42–38 Jan23, followed by both institutions' 38–30 result on different days. Score difference cannot adjudicate the date pair. Propose unresolved score contingent on coherent paired date/identity map.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=35 | https://static.lsusports.net/assets/docs/mb/pdf/13guide.pdf#page=160
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0040310`

### 205. CONDITIONAL-DISCREPANCY-RICE-1935-36-013-CBBG-0040311-GAME_DATE

- Category: conditional_discrepancy
- Matchup: lsu vs rice
- Dates: source 1936-01-22; canonical 1936-01-24
- Field: game_date
- Source value: `1936-01-22`
- Canonical value: `1936-01-24`
- Evidence: lsu 1936-01-24: 1936-01-24
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0040310
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0040311`

### 206. CONDITIONAL-DISCREPANCY-RICE-1935-36-013-CBBG-0040311-SCORE

- Category: conditional_discrepancy
- Matchup: lsu vs rice
- Dates: source 1936-01-22; canonical 1936-01-24
- Field: score
- Source value: `37-42`
- Canonical value: `30-38`
- Evidence: lsu 1936-01-24: 30-38
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0040310
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0040311`

### 207. DISCREPANCY-RICE-1935-36-014-GAME_DATE

- Category: discrepancy
- Matchup: lsu vs rice
- Dates: source 1936-01-23; canonical 1936-01-24
- Field: game_date
- Source value: `1936-01-23`
- Canonical value: `1936-01-24`
- Evidence: lsu 1936-01-24: 1936-01-24
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice p157 dates Rice 38–30 Jan23 at LSU, while reciprocal canonical Jan24; earlier checkpoint 0015 recorded paired LSU dated sequence Jan23/24, with first score disputed. No new contemporary tie-break; preserve both paired date and score conflicts.

0022 convergence: Both schools report Rice 38–30 in the second LSU game, but Jan23 versus Jan24 cannot be decided without deciding the first date. Propose paired unresolved dates rather than a mixed sequence.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=35 | https://static.lsusports.net/assets/docs/mb/pdf/13guide.pdf#page=160

### 208. DISCREPANCY-RICE-1936-37-006-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1937-01-06; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice's accepted demonstrated season notation classifies this exact row HOME; the frozen 2018-19 Rice fact book explicit Houston entry corroborates locality (https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2018/11/12/2018_19_MBB_Fact_Book.pdf#page=129). Texas A&M reciprocal raw row(s) have no affirmative away/home marker for this game and no exact site locality; the undated inferred HOME classification is weaker. Retain all competing literal evidence, and do not infer a building from geography.

### 209. DISCREPANCY-RICE-1936-37-017-SCORE

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1937-02-27
- Field: score
- Source value: `32-35`
- Canonical value: `35-32`
- Evidence: smu 1937-02-27: 35-32
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice 2006–07 p157 agrees with Freeze SMU 35–32; SMU almanac explicitly reports Rice 35–32. Secondary series lists both as duplicate conflict, not corroboration. No contemporary resolution. Preserve coupled winner discrepancy.

0018 convergence: New SMU 2026–27 results extracted table explicitly lists F27 at Rice L 32–35, corroborating older SMU institutional assertion; Rice historical result and secondary duplicate entries continue to conflict. No pertinent contemporary game report found in bounded newspaper search. Retain winner and score together; no unilateral historical preference.

0020 convergence (controls over earlier transcription where explicitly corrected): Rice 2007 p147 and 2023–24 p84 images explicitly give SMU 35–32 Feb27. SMU 2026–27 and older almanac reverse winner, secondary series contains both. No exact contemporary report retrieved. Recommend coupled unresolved score and winner; neither result may be promoted as verified. Exact unresolved publication semantics must be rehearsed.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=35 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/smumustangs.com/documents/2019/3/18/2016_17SMU_MBB_Almanac.pdf?timestamp=20190318015757#page=98 | https://www.mcubed.net/ncaab/series/rice/smu.shtml | https://smumustangs.com/documents/download/2026/10/27/057-134_Results_26x-2026-27_Layout_1-Web.pdf | https://mcubed.net/ncaab/yearly/smu/1937.shtml | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__records-07mbb.pdf?timestamp=20180717013649#page=35 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2023/11/3/2023-24_MBB_Fact_Book.pdf?timestamp=20231103073006#page=85

### 210. DISCREPANCY-RICE-1936-37-017-RESULT_WINNER_TEAM_KEY

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1937-02-27
- Field: result_winner_team_key
- Source value: `smu`
- Canonical value: `rice`
- Evidence: smu 1937-02-27: rice
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice 2006–07 p157 agrees with Freeze SMU 35–32; SMU almanac explicitly reports Rice 35–32. Secondary series lists both as duplicate conflict, not corroboration. No contemporary resolution. Preserve coupled winner discrepancy.

0018 convergence: New SMU 2026–27 results extracted table explicitly lists F27 at Rice L 32–35, corroborating older SMU institutional assertion; Rice historical result and secondary duplicate entries continue to conflict. No pertinent contemporary game report found in bounded newspaper search. Retain winner and score together; no unilateral historical preference.

0020 convergence (controls over earlier transcription where explicitly corrected): Rice 2007 p147 and 2023–24 p84 images explicitly give SMU 35–32 Feb27. SMU 2026–27 and older almanac reverse winner, secondary series contains both. No exact contemporary report retrieved. Recommend coupled unresolved score and winner; neither result may be promoted as verified. Exact unresolved publication semantics must be rehearsed.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=35 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/smumustangs.com/documents/2019/3/18/2016_17SMU_MBB_Almanac.pdf?timestamp=20190318015757#page=98 | https://www.mcubed.net/ncaab/series/rice/smu.shtml | https://smumustangs.com/documents/download/2026/10/27/057-134_Results_26x-2026-27_Layout_1-Web.pdf | https://mcubed.net/ncaab/yearly/smu/1937.shtml | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__records-07mbb.pdf?timestamp=20180717013649#page=35 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2023/11/3/2023-24_MBB_Fact_Book.pdf?timestamp=20231103073006#page=85

### 211. DISCREPANCY-RICE-1937-38-010-SCORE

- Category: discrepancy
- Matchup: lsu vs rice
- Date: 1938-01-08
- Field: score
- Source value: `53-38`
- Canonical value: `58-38`
- Evidence: lsu 1938-01-08: 58-38
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice p158 gives LSU 53–38 Jan8 after Rice 45–38 Jan7; LSU 2012–13 gives LSU 58–38 Jan8 after Rice 45–38 Jan7. First game anchors order, not second score; no independent contemporary resolution.

0021 convergence: Rice 45–38 win Jan7 is mutually supported; next-day LSU win differs 53–38 vs 58–38. Rice current fact book page image confirms 53–38 but is same institutional source family. No independent tie-break. Propose unresolved exact score.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=36 | https://static.lsusports.net/assets/docs/mb/pdf/13guide.pdf#page=160 | https://riceowls.com/documents/download/2025/11/11/2025-26_MBB_Fact_Book.pdf#page=90

### 212. IDENTITY-RICE-1937-38-012

- Category: identity
- Matchup: rice vs arkansas
- Dates: source 1938-01-11; canonical 1938-01-20;1938-01-21
- Field: game_identity
- Source value: `date=1938-01-11; score=31-38`
- Canonical value: `CBBG-0003354;CBBG-0003355`
- Evidence: CBBG-0003354 1937-1938 1938-01-20 38-31 sources=arkansas; CBBG-0003355 1937-1938 1938-01-21 59-37 sources=arkansas
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0003354`
- Basis: Unique unoccupied candidate with identical oriented score, corroborated by one literal reciprocal source row and one Rice assertion in the pair-season. Date/site disagreements remain separate Gate 1 dispositions.

### 213. CONDITIONAL-DISCREPANCY-RICE-1937-38-012-CBBG-0003354-GAME_DATE

- Category: discrepancy
- Matchup: arkansas vs rice
- Dates: source 1938-01-11; canonical 1938-01-20
- Field: game_date
- Source value: `1938-01-11`
- Canonical value: `1938-01-20`
- Evidence: arkansas 1938-01-20: 1938-01-20
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice 2019 Arkansas game-notes series explicitly Jan 11 1938, Rice loss 31–38, and Jan 12 loss 37–59; canonical paired dates Jan 20/21. Rice historical consistency alone cannot decide reciprocal contradiction. Review both as a pair; no automatic date shift.

0022 convergence: The two Arkansas results agree in score and order but are assigned Jan11/12 versus Jan20/21. No supported basis to choose one calendar pair; propose explicit unresolved first date with companion.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2019/11/4/Game_Notes01_Arkansas.pdf?timestamp=20191104093149#page=7
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0003354`

### 214. CONDITIONAL-DISCREPANCY-RICE-1937-38-012-CBBG-0003354-SITE_TYPE

- Category: discrepancy
- Matchup: arkansas vs rice
- Dates: source 1938-01-11; canonical 1938-01-20
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: arkansas 1938-01-20: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice official series explicitly lists Jan 11 Houston 31-38; Arkansas records Jan 20 Fayetteville and exact score; secondary Arkansas history corroborates Jan 20 Fayetteville. Genuine series-wide date/site contradiction; hold jointly with second game.

0024 convergence: Rice explicitly records Jan11 Houston and reciprocal Jan20 Fayetteville; checkpoint 0022 proposed unresolved dates for both games. New secondary check lists both January 20/21 results with unknown H/A/N, not independent Fayetteville corroboration. No reliable tie-break on host. Recommend unresolved first site jointly with companion; do not assign Arkansas gym or Houston venue.
Evidence locators: https://riceowls.com/documents/download/2025/11/11/2025-26_MBB_Fact_Book.pdf#page=105 | https://www.hogstats.com/seriesresults.php?opponent=Rice | https://mcubed.net/ncaab/yearly/rice/1938.shtml
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0003354`

### 215. CONDITIONAL-DISCREPANCY-RICE-1937-38-012-CBBG-0003355-GAME_DATE

- Category: conditional_discrepancy
- Matchup: arkansas vs rice
- Dates: source 1938-01-11; canonical 1938-01-21
- Field: game_date
- Source value: `1938-01-11`
- Canonical value: `1938-01-21`
- Evidence: arkansas 1938-01-21: 1938-01-21
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0003354
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0003355`

### 216. CONDITIONAL-DISCREPANCY-RICE-1937-38-012-CBBG-0003355-SCORE

- Category: conditional_discrepancy
- Matchup: arkansas vs rice
- Dates: source 1938-01-11; canonical 1938-01-21
- Field: score
- Source value: `38-31`
- Canonical value: `59-37`
- Evidence: arkansas 1938-01-21: 59-37
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0003354
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0003355`

### 217. CONDITIONAL-DISCREPANCY-RICE-1937-38-012-CBBG-0003355-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: arkansas vs rice
- Dates: source 1938-01-11; canonical 1938-01-21
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: arkansas 1938-01-21: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0003354
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0003355`

### 218. IDENTITY-RICE-1937-38-013

- Category: identity
- Matchup: rice vs arkansas
- Dates: source 1938-01-12; canonical 1938-01-20;1938-01-21
- Field: game_identity
- Source value: `date=1938-01-12; score=37-59`
- Canonical value: `CBBG-0003354;CBBG-0003355`
- Evidence: CBBG-0003354 1937-1938 1938-01-20 38-31 sources=arkansas; CBBG-0003355 1937-1938 1938-01-21 59-37 sources=arkansas
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0003355`
- Basis: Unique unoccupied candidate with identical oriented score, corroborated by one literal reciprocal source row and one Rice assertion in the pair-season. Date/site disagreements remain separate Gate 1 dispositions.

### 219. CONDITIONAL-DISCREPANCY-RICE-1937-38-013-CBBG-0003354-GAME_DATE

- Category: conditional_discrepancy
- Matchup: arkansas vs rice
- Dates: source 1938-01-12; canonical 1938-01-20
- Field: game_date
- Source value: `1938-01-12`
- Canonical value: `1938-01-20`
- Evidence: arkansas 1938-01-20: 1938-01-20
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0003355
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0003354`

### 220. CONDITIONAL-DISCREPANCY-RICE-1937-38-013-CBBG-0003354-SCORE

- Category: conditional_discrepancy
- Matchup: arkansas vs rice
- Dates: source 1938-01-12; canonical 1938-01-20
- Field: score
- Source value: `59-37`
- Canonical value: `38-31`
- Evidence: arkansas 1938-01-20: 38-31
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0003355
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0003354`

### 221. CONDITIONAL-DISCREPANCY-RICE-1937-38-013-CBBG-0003354-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: arkansas vs rice
- Dates: source 1938-01-12; canonical 1938-01-20
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: arkansas 1938-01-20: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0003355
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0003354`

### 222. CONDITIONAL-DISCREPANCY-RICE-1937-38-013-CBBG-0003355-GAME_DATE

- Category: discrepancy
- Matchup: arkansas vs rice
- Dates: source 1938-01-12; canonical 1938-01-21
- Field: game_date
- Source value: `1938-01-12`
- Canonical value: `1938-01-21`
- Evidence: arkansas 1938-01-21: 1938-01-21
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice 2019 game-notes series explicitly Jan 12 1938, loss 37–59, following Jan 11 loss 31–38. Canonical dates Jan 20/21 conflict; preserve paired sequence and pending site obligations.

0022 convergence: The second Arkansas game score matches, but the date difference belongs to the same nine-day paired displacement as the first. Preserve both institutional sequences; propose unresolved second date.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2019/11/4/Game_Notes01_Arkansas.pdf?timestamp=20191104093149#page=7
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0003355`

### 223. CONDITIONAL-DISCREPANCY-RICE-1937-38-013-CBBG-0003355-SITE_TYPE

- Category: discrepancy
- Matchup: arkansas vs rice
- Dates: source 1938-01-12; canonical 1938-01-21
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: arkansas 1938-01-21: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice official series explicitly lists Jan 12 Houston 37-59; Arkansas records Jan 21 Fayetteville and exact score; secondary Arkansas history corroborates Jan 21 Fayetteville. Genuine series-wide date/site contradiction; hold jointly with first game.

0024 convergence: Same paired date/site contradiction as first game; Rice Jan12 Houston versus Arkansas Jan21 Fayetteville for identical result. Secondary site is unknown. Recommend unresolved site and retain the full pair.
Evidence locators: https://riceowls.com/documents/download/2025/11/11/2025-26_MBB_Fact_Book.pdf#page=105 | https://www.hogstats.com/seriesresults.php?opponent=Rice | https://mcubed.net/ncaab/series/ar/rice.shtml
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0003355`

### 224. DISCREPANCY-RICE-1937-38-023-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1938-03-01; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice's accepted demonstrated season notation classifies this exact row HOME; the frozen 2018-19 Rice fact book explicit Houston entry corroborates locality (https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2018/11/12/2018_19_MBB_Fact_Book.pdf#page=129). Texas A&M reciprocal raw row(s) have no affirmative away/home marker for this game and no exact site locality; the undated inferred HOME classification is weaker. Retain all competing literal evidence, and do not infer a building from geography.

### 225. IDENTITY-RICE-1938-39-009

- Category: identity
- Matchup: rice vs texas-a-m
- Dates: source 1939-01-05; canonical [unknown];[unknown]
- Field: game_identity
- Source value: `date=1939-01-05; score=51-49`
- Canonical value: `CBBG-0065826;CBBG-0065828`
- Evidence: CBBG-0065826 1938-1939 [unknown] 51-39 sources=texas-a-m; CBBG-0065828 1938-1939 [unknown] 37-29 sources=texas-a-m
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0065826`
- Basis: Two-game pair-season, second exact score matched; first 51-49 versus 51-39. Both institutions identify first game as Texas A&M home.

### 226. CONDITIONAL-DISCREPANCY-RICE-1938-39-009-CBBG-0065826-SCORE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1939-01-05; canonical [unknown]
- Field: score
- Source value: `51-49`
- Canonical value: `51-39`
- Evidence: texas-a-m [unknown]: 51-39
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Rice 2006–07 p158 explicitly gives Rice 51–39 Jan5, matching A&M 2010–11 p140 51–39. Current Freeze and secondary give 51–49; older cross-institution agreement supports canonical 51–39.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=36 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/tamu.sidearmsports.com/documents/2011/8/4/2010-11MBKBsupplement.pdf?timestamp=20150430065324#page=141 | https://mcubed.net/ncaab/series/txam/rice.shtml
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065826`

### 227. CONDITIONAL-DISCREPANCY-RICE-1938-39-009-CBBG-0065828-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1939-01-05; canonical [unknown]
- Field: score
- Source value: `51-49`
- Canonical value: `37-29`
- Evidence: texas-a-m [unknown]: 37-29
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0065826
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065828`

### 228. DISCREPANCY-RICE-1938-39-011-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1939-01-16; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice 2007 guide p148 documents City Auditorium for HOME games and separates the Conroe exception. Rice's unmarked row under demonstrated H/A/N convention is HOME; A&M undated unmarked row supplies no comparable exact-site evidence.

### 229. DISCREPANCY-RICE-1939-40-011-SITE_TYPE

- Category: discrepancy
- Matchup: loyola-chicago vs rice
- Date: [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: loyola-chicago [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice literal at Loyola is affirmative AWAY evidence; reciprocal row has no site marker and UNKNOWN, not an affirmative contradiction.

### 230. DISCREPANCY-RICE-1939-40-015-SCORE

- Category: discrepancy
- Matchup: rice vs tcu
- Date: 1940-01-12
- Field: score
- Source value: `48-24`
- Canonical value: `57-24`
- Evidence: tcu 1940-01-12: 57-24
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice p158 gives Rice 57–41 Jan5 and 48–24 Jan12, with different home/away sites. TCU 2024–25 series gives Rice 57–41 Jan5 and 57–24 Jan12, repeating the earlier Rice total; mcubed agrees with Rice 48–24 on Jan12. Prefer Rice's differentiated dated sequence provisionally; duplication is a possible explanation, not proof.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=36 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/gofrogs.com/documents/2024/10/31/MBB_Fact_Book_24-25.pdf?timestamp=20241106061610#page=117 | https://mcubed.net/ncaab/series/tcu/rice.shtml

### 231. DISCREPANCY-RICE-1939-40-018-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1940-01-22
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: smu 1940-01-22: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice 2007 printed p148 explicitly marks SMU-h for exact score/date; 2026–27 chronological at and series Dallas agree. Preserve conflicting SMU reciprocal site. Prefer the explicit additional institutional host/locale evidence over conflicting reciprocal schedule notation; competing literal assertions and venue records retained.

### 232. DISCREPANCY-RICE-1939-40-020-SITE_TYPE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1940-01-26
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: baylor 1940-01-26: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Owner-approved Rice source notation ruling, 2026-12-07; SEASON_NOTATION_HOME_DEFAULT; Rice 2026–27 Men’s Basketball Fact Book, All-Time Results, printed pp. 82–96; SHA-256 1bae349dd1fc86bd1eb7e06be3cc9927899a4a9e5f729fec3ece5803dceaa92b, printed p. 84; literal row preserved.; https://riceowls.com/documents/download/2007/10/3/_rice_m_baskbl__records-07mbb.pdf#page=36; Rice 2007 guide p148 explicitly identifies SWC games at Sam Houston Coliseum. This assignment is limited to accepted HOME conference rows; opener and nonconference games not generalized. Exact-game preview/photo or documented tournament/home-facility chronology supports Rice's accepted HOME claim. Baylor venue assignment is based on opposing schedule classification, not a separately documented exact event.

### 233. DISCREPANCY-RICE-1940-41-007-GAME_DATE

- Category: discrepancy
- Matchup: la-salle vs rice
- Dates: source 1940-12-23; canonical 1940-12-24
- Field: game_date
- Source value: `1940-12-23`
- Canonical value: `1940-12-24`
- Evidence: la-salle 1940-12-24: 1940-12-24
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Rice p158 gives Dec23 Rice 51–45 at La Salle; secondary series Dec24. La Salle guide search yielded annual series summary rather than exact date. No independent institutional date tie-break newly verified.

0022 convergence: Newly retrieved La Salle University 1995–96 media guide year-by-year results, printed p59 (PDF page 62), extracted table explicitly lists Dec24 Rice, LSC 45 and opponent 51. This is independently dated reciprocal institutional evidence supporting canonical Dec24 and mcubed, against Rice Dec23. Recommend Dec24 provisionally. Page image retrieval failed; extract was checked for date and matching score, no visual verification claimed.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=36 | https://mcubed.net/ncaab/series/lasalle/rice.shtml | https://fileserver-az.core.ac.uk/download/pdf/232011561.pdf#page=62 | https://mcubed.net/ncaab/yearly/rice/1941.shtml

### 234. IDENTITY-RICE-1940-41-011

- Category: identity
- Matchup: rice vs texas-a-m
- Dates: source 1941-01-11; canonical [unknown];[unknown]
- Field: game_identity
- Source value: `date=1941-01-11; score=68-43`
- Canonical value: `CBBG-0065859;CBBG-0065866`
- Evidence: CBBG-0065859 1940-1941 [unknown] 68-34 sources=texas-a-m; CBBG-0065866 1940-1941 [unknown] 50-46 sources=texas-a-m
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0065859`
- Basis: Two-game pair-season, second exact score matched; first 68-43 versus 68-34 (digit transposition), matching Rice home designation.

### 235. CONDITIONAL-DISCREPANCY-RICE-1940-41-011-CBBG-0065859-SCORE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1941-01-11; canonical [unknown]
- Field: score
- Source value: `68-43`
- Canonical value: `68-34`
- Evidence: texas-a-m [unknown]: 68-34
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Rice 2006–07 p158 dates Rice 68–34 Jan11 home; A&M 2010–11 p140 lists 34–68, also secondary gives 68–34. Frozen 68–43 contradicted; recommend canonical score, site relationship tracked separately.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=36 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/tamu.sidearmsports.com/documents/2011/8/4/2010-11MBKBsupplement.pdf?timestamp=20150430065324#page=141 | https://mcubed.net/ncaab/series/txam/rice.shtml
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065859`

### 236. CONDITIONAL-DISCREPANCY-RICE-1940-41-011-CBBG-0065866-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1941-01-11; canonical [unknown]
- Field: score
- Source value: `68-43`
- Canonical value: `50-46`
- Evidence: texas-a-m [unknown]: 50-46
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0065859
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065866`

### 237. CONDITIONAL-DISCREPANCY-RICE-1940-41-011-CBBG-0065866-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1941-01-11; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0065859
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065866`

### 238. IDENTITY-RICE-1940-41-020

- Category: identity
- Matchup: rice vs tcu
- Dates: source 1941-02-17; canonical 1941-01-20
- Field: game_identity
- Source value: `date=1941-02-17; score=59-46`
- Canonical value: `CBBG-0102649`
- Evidence: CBBG-0102649 1940-1941 1941-01-20 61-43 sources=tcu
- Recommended: `REVIEW_REQUIRED`
- Decision: `FORCE_NEW`
- Basis: Only reciprocal canonical candidate is already occupied by exact 1941-01-20 Rice road win 61-43. The accepted distinct Rice home win 59-46 on 1941-02-17 has no unused candidate; preserve as separate rather than violate exact cardinality.

### 239. CONDITIONAL-DISCREPANCY-RICE-1940-41-020-CBBG-0102649-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1941-02-17; canonical 1941-01-20
- Field: game_date
- Source value: `1941-02-17`
- Canonical value: `1941-01-20`
- Evidence: tcu 1941-01-20: 1941-01-20
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was FORCE_NEW
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102649`

### 240. CONDITIONAL-DISCREPANCY-RICE-1940-41-020-CBBG-0102649-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1941-02-17; canonical 1941-01-20
- Field: score
- Source value: `59-46`
- Canonical value: `61-43`
- Evidence: tcu 1941-01-20: 61-43
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was FORCE_NEW
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102649`

### 241. CONDITIONAL-DISCREPANCY-RICE-1940-41-020-CBBG-0102649-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1941-02-17; canonical 1941-01-20
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: tcu 1941-01-20: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was FORCE_NEW
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102649`

### 242. DISCREPANCY-RICE-1940-41-023-SITE_TYPE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1941-02-24
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: baylor 1941-02-24: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Owner-approved Rice source notation ruling, 2026-12-07; SEASON_NOTATION_HOME_DEFAULT; Rice 2026–27 Men’s Basketball Fact Book, All-Time Results, printed pp. 82–96; SHA-256 1bae349dd1fc86bd1eb7e06be3cc9927899a4a9e5f729fec3ece5803dceaa92b, printed p. 84; literal row preserved.; https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2018/11/12/2018_19_MBB_Fact_Book.pdf#page=130; 2018–19 Rice fact book printed p128, explicit Houston entry; locality only, no inference of building or H/A/N.. Rice has explicit institutional locality in addition to demonstrated home-default notation; reciprocal classification and Waco venue/location are based on unmarked schedule/home chronology. Recommend Rice's evidence with historical conflict retained, not building inference.

### 243. DISCREPANCY-RICE-1941-42-009-GAME_DATE

- Category: discrepancy
- Matchup: la-salle vs rice
- Dates: source 1941-12-28; canonical 1941-12-29
- Field: game_date
- Source value: `1941-12-28`
- Canonical value: `1941-12-29`
- Evidence: la-salle 1941-12-29: 1941-12-29
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Rice p158 gives Dec28 Rice 51–41; secondary series Dec29. No independently dated reciprocal record or contemporary report obtained; preserve both.

0022 convergence: La Salle 1995–96 guide printed p59 (PDF page 62) extracted table lists Dec29 Rice (CH), LSC 41 and opponent 51. Contemporary Eugene Register-Guard Dec30 1941 p6 college results reports the exact score, consistent with Dec29, although newspaper publication date alone does not establish game date. Prefer reciprocal Dec29 provisionally over Rice Dec28. CH notation is retained as separate venue evidence, not a site ruling. Page-image retrieval failed.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=36 | https://mcubed.net/ncaab/series/lasalle/rice.shtml | https://fileserver-az.core.ac.uk/download/pdf/232011561.pdf#page=62 | https://oregonnews.uoregon.edu/lccn/sn85042472/1941-12-30/ed-1/seq-6/ | https://mcubed.net/ncaab/yearly/rice/1942.shtml

### 244. IDENTITY-RICE-1941-42-019

- Category: identity
- Matchup: rice vs tcu
- Dates: source 1942-02-12; canonical 1942-02-14;1942-02-20
- Field: game_identity
- Source value: `date=1942-02-12; score=44-37`
- Canonical value: `CBBG-0102664;CBBG-0102665`
- Evidence: CBBG-0102664 1941-1942 1942-02-14 44-37 sources=tcu; CBBG-0102665 1941-1942 1942-02-20 52-32 sources=tcu
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0102664`
- Basis: Unique unoccupied candidate with identical oriented score, corroborated by one literal reciprocal source row and one Rice assertion in the pair-season. Date/site disagreements remain separate Gate 1 dispositions.

### 245. CONDITIONAL-DISCREPANCY-RICE-1941-42-019-CBBG-0102664-GAME_DATE

- Category: discrepancy
- Matchup: rice vs tcu
- Dates: source 1942-02-12; canonical 1942-02-14
- Field: game_date
- Source value: `1942-02-12`
- Canonical value: `1942-02-14`
- Evidence: tcu 1942-02-14: 1942-02-14
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice p158 gives Feb12 Rice 44–37 at TCU; TCU official series Feb14 same score and venue. No independent contemporary tie-break.

0023 convergence: Two institutional records date same 44–37 Fort Worth result Feb12 versus Feb14. No supported independent discriminator. Recommend unresolved date.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=36 | https://gofrogs.com/sports/mbball/opponent-history/rice/54
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102664`

### 246. CONDITIONAL-DISCREPANCY-RICE-1941-42-019-CBBG-0102665-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1942-02-12; canonical 1942-02-20
- Field: game_date
- Source value: `1942-02-12`
- Canonical value: `1942-02-20`
- Evidence: tcu 1942-02-20: 1942-02-20
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102664
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102665`

### 247. CONDITIONAL-DISCREPANCY-RICE-1941-42-019-CBBG-0102665-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1942-02-12; canonical 1942-02-20
- Field: score
- Source value: `44-37`
- Canonical value: `52-32`
- Evidence: tcu 1942-02-20: 52-32
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102664
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102665`

### 248. CONDITIONAL-DISCREPANCY-RICE-1941-42-019-CBBG-0102665-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1942-02-12; canonical 1942-02-20
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: tcu 1942-02-20: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102664
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102665`

### 249. DISCREPANCY-RICE-1941-42-020-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1942-02-14
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: smu 1942-02-14: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice 2007 printed p148 explicitly marks SMU-h for exact score/date; 2026–27 chronological at and series Dallas agree. Preserve conflicting SMU reciprocal site. Prefer the explicit additional institutional host/locale evidence over conflicting reciprocal schedule notation; competing literal assertions and venue records retained.

### 250. DISCREPANCY-RICE-1942-43-014-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1943-01-20; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice's accepted demonstrated season notation classifies this exact row HOME; the frozen 2018-19 Rice fact book explicit Houston entry corroborates locality (https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2018/11/12/2018_19_MBB_Fact_Book.pdf#page=131). Texas A&M reciprocal raw row(s) have no affirmative away/home marker for this game and no exact site locality; the undated inferred HOME classification is weaker. Retain all competing literal evidence, and do not infer a building from geography.

### 251. IDENTITY-RICE-1942-43-022

- Category: identity
- Matchup: rice vs tcu
- Dates: source 1943-02-22; canonical 1943-01-11;1943-02-27
- Field: game_identity
- Source value: `date=1943-02-22; score=36-28`
- Canonical value: `CBBG-0102678;CBBG-0102683`
- Evidence: CBBG-0102678 1942-1943 1943-01-11 23-27 sources=tcu; CBBG-0102683 1942-1943 1943-02-27 36-28 sources=tcu
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0102683`
- Basis: Unique unoccupied candidate with identical oriented score, corroborated by one literal reciprocal source row and one Rice assertion in the pair-season. Date/site disagreements remain separate Gate 1 dispositions.

### 252. CONDITIONAL-DISCREPANCY-RICE-1942-43-022-CBBG-0102678-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1943-02-22; canonical 1943-01-11
- Field: game_date
- Source value: `1943-02-22`
- Canonical value: `1943-01-11`
- Evidence: tcu 1943-01-11: 1943-01-11
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102683
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102678`

### 253. CONDITIONAL-DISCREPANCY-RICE-1942-43-022-CBBG-0102678-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1943-02-22; canonical 1943-01-11
- Field: score
- Source value: `36-28`
- Canonical value: `23-27`
- Evidence: tcu 1943-01-11: 23-27
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102683
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102678`

### 254. CONDITIONAL-DISCREPANCY-RICE-1942-43-022-CBBG-0102678-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1943-02-22; canonical 1943-01-11
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: tcu 1943-01-11: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102683
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102678`

### 255. CONDITIONAL-DISCREPANCY-RICE-1942-43-022-CBBG-0102678-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1943-02-22; canonical 1943-01-11
- Field: result_winner_team_key
- Source value: `rice`
- Canonical value: `tcu`
- Evidence: tcu 1943-01-11: tcu
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102683
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102678`

### 256. CONDITIONAL-DISCREPANCY-RICE-1942-43-022-CBBG-0102683-GAME_DATE

- Category: discrepancy
- Matchup: rice vs tcu
- Dates: source 1943-02-22; canonical 1943-02-27
- Field: game_date
- Source value: `1943-02-22`
- Canonical value: `1943-02-27`
- Evidence: tcu 1943-02-27: 1943-02-27
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice p158 and secondary series give Feb22 Rice 36–28 at TCU; TCU official series Feb27 same score. No contemporary tie-break.

0023 convergence: Rice Feb22 and TCU Feb27 for same 36–28 at TCU; mcubed concurs with Rice but not independently decisive. Recommend unresolved date.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=36 | https://gofrogs.com/sports/mbball/opponent-history/rice/54 | https://mcubed.net/ncaab/series/rice/tcu.shtml
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102683`

### 257. IDENTITY-RICE-1943-44-007

- Category: identity
- Matchup: rice vs texas-tech
- Dates: source 1943-12-28; canonical 1943-12-29
- Field: game_identity
- Source value: `date=1943-12-28; score=60-37`
- Canonical value: `CBBG-0097456`
- Evidence: CBBG-0097456 1943-1944 1943-12-29 60-36 sources=texas-tech
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0097456`
- Basis: Only pair-season game in both ledgers, both neutral, 60-37 versus 60-36 and one-day discrepancy.

### 258. CONDITIONAL-DISCREPANCY-RICE-1943-44-007-CBBG-0097456-GAME_DATE

- Category: discrepancy
- Matchup: rice vs texas-tech
- Dates: source 1943-12-28; canonical 1943-12-29
- Field: game_date
- Source value: `1943-12-28`
- Canonical value: `1943-12-29`
- Evidence: texas-tech 1943-12-29: 1943-12-29
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Rice p158 and 2018–19 tournament table give Rice 60–37 Dec28; Texas Tech 2023 record book gives 60–36 Dec29, and 2025–26 year-by-year table also Dec29/60–36. mcubed gives hybrid Dec29/60–37. Tournament evidence confirms neutral Oklahoma City, not exact date or score; no contemporary tie-break.

0021 convergence: Texas Tech 2025–26 p94 image lists Oklahoma State Dec27, TCU Dec28 and Rice Dec29; distinct TCU game makes Dec28 Rice assertion incompatible with that documented sequence. mcubed dates Rice game Dec29. Rice p89 gives Dec28. Prefer Dec29 provisionally based on explicit opponent tournament sequence; score still unresolved and neutral Oklahoma City remains unchanged.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=36 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2018/11/12/2018_19_MBB_Fact_Book.pdf#page=157 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/texastech.com/documents/2023/6/27/Record_Book_-_2023__6-27-2023_.pdf?timestamp=20230627031535#page=91 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/texastech.com/documents/2025/5/12/Tech_Record_Book_-_2025-26.pdf?timestamp=20250512081611#page=63 | https://mcubed.net/ncaab/yearly/rice/1944.shtml | https://texastech.com/documents/download/2025/5/12/Tech_Record_Book_-_2025-26.pdf#page=94 | https://riceowls.com/documents/download/2025/11/11/2025-26_MBB_Fact_Book.pdf#page=90
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0097456`

### 259. CONDITIONAL-DISCREPANCY-RICE-1943-44-007-CBBG-0097456-SCORE

- Category: discrepancy
- Matchup: rice vs texas-tech
- Dates: source 1943-12-28; canonical 1943-12-29
- Field: score
- Source value: `60-37`
- Canonical value: `60-36`
- Evidence: texas-tech 1943-12-29: 60-36
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice p158 and 2018–19 tournament table give Rice 60–37 Dec28; Texas Tech 2023 record book gives 60–36 Dec29, and 2025–26 year-by-year table also Dec29/60–36. mcubed gives hybrid Dec29/60–37. Tournament evidence confirms neutral Oklahoma City, not exact date or score; no contemporary tie-break.

0021 convergence: Texas Tech 2025–26 regular-season tournament page 94 image confirms 60–36; Rice 2025–26 p89 image confirms 60–37. Secondary mcubed gives 60–37 on Dec29. The dated tournament sequence is useful for date but does not independently decide the single-point score conflict. Propose unresolved score with neutral Oklahoma City retained.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=36 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2018/11/12/2018_19_MBB_Fact_Book.pdf#page=157 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/texastech.com/documents/2023/6/27/Record_Book_-_2023__6-27-2023_.pdf?timestamp=20230627031535#page=91 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/texastech.com/documents/2025/5/12/Tech_Record_Book_-_2025-26.pdf?timestamp=20250512081611#page=63 | https://mcubed.net/ncaab/yearly/rice/1944.shtml | https://texastech.com/documents/download/2025/5/12/Tech_Record_Book_-_2025-26.pdf#page=94 | https://riceowls.com/documents/download/2025/11/11/2025-26_MBB_Fact_Book.pdf#page=90
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0097456`

### 260. DISCREPANCY-RICE-1943-44-008-SCORE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1944-01-05
- Field: score
- Source value: `27-45`
- Canonical value: `27-49`
- Evidence: baylor 1944-01-05: 27-49
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice 2006–07 p158 dates Rice 45–27 Jan5 Waco, secondary agrees; Baylor 2016–17 p97 lists undated Waco 27–49 loss. Other meeting 65–38 matches both. Prefer dated Rice score provisionally; reciprocal preserved.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=36 | https://baylorbears.com/documents/download/2016/11/8/_bay_m_baskbl_2016_17_misc_non_event__1617-ma-section05.pdf#page=39 | https://www.mcubed.net/ncaab/series/rice/baylor.shtml

### 261. DISCREPANCY-RICE-1943-44-017-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1944-02-08; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice's accepted demonstrated season notation classifies this exact row HOME; the frozen 2018-19 Rice fact book explicit Houston entry corroborates locality (https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2018/11/12/2018_19_MBB_Fact_Book.pdf#page=131). Texas A&M reciprocal raw row(s) have no affirmative away/home marker for this game and no exact site locality; the undated inferred HOME classification is weaker. Retain all competing literal evidence, and do not infer a building from geography.

### 262. DISCREPANCY-RICE-1944-45-010-SCORE

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1945-01-12
- Field: score
- Source value: `70-62`
- Canonical value: `70-52`
- Evidence: smu 1945-01-12: 70-52
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice 2006–07 p158 agrees with Freeze Rice 70–62; SMU dated almanac reports Rice 70–52. Secondary series agrees with Rice. No contemporary tie-break.

0020 convergence (controls over earlier transcription where explicitly corrected): Rice 2007 p148 and 2023–24 p85 images give Rice 70–62 Jan12; SMU almanac 70–52. Same winner, ten-point difference unresolved. Recommend preserving dispute.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=36 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/smumustangs.com/documents/2019/3/18/2016_17SMU_MBB_Almanac.pdf?timestamp=20190318015757#page=98 | https://www.mcubed.net/ncaab/series/rice/smu.shtml | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__records-07mbb.pdf?timestamp=20180717013649#page=36 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2023/11/3/2023-24_MBB_Fact_Book.pdf?timestamp=20231103073006#page=86

### 263. IDENTITY-RICE-1944-45-013

- Category: identity
- Matchup: rice vs texas-a-m
- Dates: source 1945-01-20; canonical [unknown];[unknown]
- Field: game_identity
- Source value: `date=1945-01-20; score=66-25`
- Canonical value: `CBBG-0065925;CBBG-0065929`
- Evidence: CBBG-0065925 1944-1945 [unknown] 53-22 sources=texas-a-m; CBBG-0065929 1944-1945 [unknown] 68-25 sources=texas-a-m
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0065929`
- Basis: Two-game pair-season, first exact score already matched; second 66-25 versus 68-25; site disagreement separately reviewed.

### 264. CONDITIONAL-DISCREPANCY-RICE-1944-45-013-CBBG-0065925-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1945-01-20; canonical [unknown]
- Field: score
- Source value: `66-25`
- Canonical value: `53-22`
- Evidence: texas-a-m [unknown]: 53-22
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0065929
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065925`

### 265. CONDITIONAL-DISCREPANCY-RICE-1944-45-013-CBBG-0065925-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1945-01-20; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0065929
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065925`

### 266. CONDITIONAL-DISCREPANCY-RICE-1944-45-013-CBBG-0065929-SCORE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1945-01-20; canonical [unknown]
- Field: score
- Source value: `66-25`
- Canonical value: `68-25`
- Evidence: texas-a-m [unknown]: 68-25
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice 2006–07 p158 gives Rice 66–25 Jan20 at home, secondary agrees; A&M 2010–11 p141 lists 25–68 away. No independent contemporary confirmation. Preserve both and linked site obligation.

0020 convergence (controls over earlier transcription where explicitly corrected): Rice 2007 p148 and 2023–24 p85 images confirm Rice 66–25 Jan20; reciprocal 68–25. Both agree winner, but institutional consistency does not establish two-point Rice difference. Recommend unresolved.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=36 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/tamu.sidearmsports.com/documents/2011/8/4/2010-11MBKBsupplement.pdf?timestamp=20150430065324#page=142 | https://mcubed.net/ncaab/series/txam/rice.shtml | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__records-07mbb.pdf?timestamp=20180717013649#page=36 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2023/11/3/2023-24_MBB_Fact_Book.pdf?timestamp=20231103073006#page=86
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065929`

### 267. CONDITIONAL-DISCREPANCY-RICE-1944-45-013-CBBG-0065929-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1945-01-20; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice's accepted demonstrated season notation classifies this exact row HOME; the frozen 2018-19 Rice fact book explicit Houston entry corroborates locality (https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2018/11/12/2018_19_MBB_Fact_Book.pdf#page=131). Texas A&M reciprocal raw row(s) have no affirmative away/home marker for this game and no exact site locality; the undated inferred HOME classification is weaker. Retain all competing literal evidence, and do not infer a building from geography.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065929`

### 268. DISCREPANCY-RICE-1944-45-017-SCORE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1945-02-03
- Field: score
- Source value: `22-95`
- Canonical value: `24-95`
- Evidence: baylor 1945-02-03: 24-95
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Rice p158 gives Rice 95–22 Feb3 at home; Baylor 2016–17 p97 lists 24–95 Houston without date. No independent contemporary tie-break.

0021 convergence: New contemporary-season newspaper archive OCR text, p6, dated by Feb28 1945 dispatches, describes the SWC record margin as 71 points in Rice's 95–24 win over Baylor, corroborating Baylor 2016–17 and Baylor institutional historical article. Rice 2025–26 page 89 image gives 95–22, which would be 73 points. Prefer canonical 95–24 based on contemporary explicit score and margin plus Baylor records; screenshot attempted for newspaper PDF but inaccessible; no page-image inspection claimed.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=36 | https://baylorbears.com/documents/download/2016/11/8/_bay_m_baskbl_2016_17_misc_non_event__1617-ma-section05.pdf#page=39 | https://newspapers.swco.ttu.edu/server/api/core/bitstreams/ee65b213-d87e-4150-9b62-dce82c276568/content#page=6 | https://blogs.baylor.edu/artsandsciences/2013/02/18/this-week-in-baylor-history-a-winless-basketball-season-will-fuel-an-amazing-turnaround/ | https://riceowls.com/documents/download/2025/11/11/2025-26_MBB_Fact_Book.pdf#page=90 | https://mcubed.net/ncaab/yearly/rice/1945.shtml

### 269. DISCREPANCY-RICE-1944-45-020-SCORE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1945-02-14
- Field: score
- Source value: `74-65`
- Canonical value: `74-45`
- Evidence: texas 1945-02-14: 74-45
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Rice 2006–07 p158 and Texas 2011–12 p66 both give Rice 74–45. Current Freeze and secondary series give 74–65. Prefer older cross-institution agreement; contemporary report not verified.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=36 | https://texaslonghorns.com/documents/download/2011/11/17/2011-12-mbb-factbook.pdf#page=67 | https://mcubed.net/ncaab/series/rice/tx.shtml

### 270. DISCREPANCY-RICE-1945-46-006-GAME_DATE

- Category: discrepancy
- Matchup: kansas vs rice
- Dates: source 1945-12-27; canonical 1945-12-26
- Field: game_date
- Source value: `1945-12-27`
- Canonical value: `1945-12-26`
- Evidence: kansas 1945-12-26: 1945-12-26
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Kansas official series dates Kansas 42–34 in Oklahoma City Dec26, consistent with secondary All-College Tournament sequence; Rice p159 Dec27. Prefer canonical provisionally; Kansas site label home is not adopted, neutral Oklahoma City tournament preserved. Dec27/28 Texas conflict remains separately unresolved.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=37 | https://kuathletics.com/sports/mbball/opponent-history/rice/3133 | https://mcubed.net/ncaab/yearly/rice/1946.shtml

### 271. IDENTITY-RICE-1945-46-007

- Category: identity
- Matchup: rice vs texas
- Dates: source 1945-12-28; canonical 1945-12-27;1946-02-02;1946-02-13
- Field: game_identity
- Source value: `date=1945-12-28; score=55-35`
- Canonical value: `CBBG-0059353;CBBG-0059361;CBBG-0059364`
- Evidence: CBBG-0059353 1945-1946 1945-12-27 55-52 sources=texas; CBBG-0059361 1945-1946 1946-02-02 46-71 sources=texas; CBBG-0059364 1945-1946 1946-02-13 48-50 sources=texas
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0059353`
- Basis: Three-game pair-season, other two dates and scores agree exactly and occupy candidates. Remaining neutral game dates one day apart, identical Rice score 55 but opponent score 35 versus 52; preserve score conflict.

### 272. CONDITIONAL-DISCREPANCY-RICE-1945-46-007-CBBG-0059353-GAME_DATE

- Category: discrepancy
- Matchup: rice vs texas
- Dates: source 1945-12-28; canonical 1945-12-27
- Field: game_date
- Source value: `1945-12-28`
- Canonical value: `1945-12-27`
- Evidence: texas 1945-12-27: 1945-12-27
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice older and frozen guides both date game Dec28; secondary series dates Dec27, matching canonical. Texas opponent series confirms neutral score but no day. No independently verified dated tournament bracket or contemporary report. Preserve linked 55–52 recommendation and unresolved date; no site inference.

0022 convergence: Kansas Dec26 and Pepperdine Dec29 in secondary tournament sequence allow either Dec27 or Dec28 for Texas. The new mcubed check confirms Dec27 but is the same source family as previous evidence, not a tie-break. Recommend explicit unresolved date; earlier score recommendation and neutral Oklahoma City remain distinct.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=37 | https://texaslonghorns.com/documents/download/2011/11/17/2011-12-mbb-factbook.pdf#page=67 | https://mcubed.net/ncaab/series/rice/tx.shtml | https://mcubed.net/ncaab/yearly/rice/1946.shtml
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0059353`

### 273. CONDITIONAL-DISCREPANCY-RICE-1945-46-007-CBBG-0059353-SCORE

- Category: discrepancy
- Matchup: rice vs texas
- Dates: source 1945-12-28; canonical 1945-12-27
- Field: score
- Source value: `55-35`
- Canonical value: `55-52`
- Evidence: texas 1945-12-27: 55-52
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Texas series lists neutral 52–55 loss; secondary dated series concurs. Rice 2006–07 p159 gives 55–42, current freeze 55–35; two divergent Rice versions weaken exact opponent score. Prefer reciprocal 55–52 provisionally; preserve all three claims and date/site obligations (All-College Tournament Oklahoma City).
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=37 | https://texaslonghorns.com/documents/download/2011/11/17/2011-12-mbb-factbook.pdf#page=67 | https://mcubed.net/ncaab/series/rice/tx.shtml
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0059353`

### 274. CONDITIONAL-DISCREPANCY-RICE-1945-46-007-CBBG-0059361-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs texas
- Dates: source 1945-12-28; canonical 1946-02-02
- Field: game_date
- Source value: `1945-12-28`
- Canonical value: `1946-02-02`
- Evidence: texas 1946-02-02: 1946-02-02
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0059353
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0059361`

### 275. CONDITIONAL-DISCREPANCY-RICE-1945-46-007-CBBG-0059361-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas
- Dates: source 1945-12-28; canonical 1946-02-02
- Field: score
- Source value: `55-35`
- Canonical value: `46-71`
- Evidence: texas 1946-02-02: 46-71
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0059353
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0059361`

### 276. CONDITIONAL-DISCREPANCY-RICE-1945-46-007-CBBG-0059361-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: rice vs texas
- Dates: source 1945-12-28; canonical 1946-02-02
- Field: site_type
- Source value: `NEUTRAL`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas 1946-02-02: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0059353
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0059361`

### 277. CONDITIONAL-DISCREPANCY-RICE-1945-46-007-CBBG-0059361-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: rice vs texas
- Dates: source 1945-12-28; canonical 1946-02-02
- Field: result_winner_team_key
- Source value: `rice`
- Canonical value: `texas`
- Evidence: texas 1946-02-02: texas
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0059353
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0059361`

### 278. CONDITIONAL-DISCREPANCY-RICE-1945-46-007-CBBG-0059364-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs texas
- Dates: source 1945-12-28; canonical 1946-02-13
- Field: game_date
- Source value: `1945-12-28`
- Canonical value: `1946-02-13`
- Evidence: texas 1946-02-13: 1946-02-13
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0059353
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0059364`

### 279. CONDITIONAL-DISCREPANCY-RICE-1945-46-007-CBBG-0059364-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas
- Dates: source 1945-12-28; canonical 1946-02-13
- Field: score
- Source value: `55-35`
- Canonical value: `48-50`
- Evidence: texas 1946-02-13: 48-50
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0059353
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0059364`

### 280. CONDITIONAL-DISCREPANCY-RICE-1945-46-007-CBBG-0059364-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: rice vs texas
- Dates: source 1945-12-28; canonical 1946-02-13
- Field: site_type
- Source value: `NEUTRAL`
- Canonical value: `TEAM_A_HOME`
- Evidence: texas 1946-02-13: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0059353
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0059364`

### 281. CONDITIONAL-DISCREPANCY-RICE-1945-46-007-CBBG-0059364-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: rice vs texas
- Dates: source 1945-12-28; canonical 1946-02-13
- Field: result_winner_team_key
- Source value: `rice`
- Canonical value: `texas`
- Evidence: texas 1946-02-13: texas
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0059353
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0059364`

### 282. DISCREPANCY-RICE-1945-46-012-SCORE

- Category: discrepancy
- Matchup: rice vs tcu
- Date: 1946-01-12
- Field: score
- Source value: `49-55`
- Canonical value: `49-53`
- Evidence: tcu 1946-01-12: 49-53
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice p159 gives TCU 55–49 Jan12 in Fort Worth; TCU official dated opponent page gives 53–49, corroborated by mcubed. Both institutional claims dated; no contemporary tie-break.

0021 convergence: Rice and TCU date same Fort Worth game but differ TCU 55 vs 53 points. Secondary reproduces TCU result. No superior evidence in accumulated comparison. Propose unresolved exact score.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=37 | https://gofrogs.com/sports/mbball/opponent-history/rice/54 | https://mcubed.net/ncaab/series/tcu/rice.shtml

### 283. DISCREPANCY-RICE-1945-46-014-SCORE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1946-01-19
- Field: score
- Source value: `43-36`
- Canonical value: `43-35`
- Evidence: baylor 1946-01-19: 43-35
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice p159 gives Baylor 43–36 Jan19 at Rice per notation; Baylor p97 lists 43–35 Waco undated. Score and locality claims conflict; no independent resolution.

0021 convergence: Baylor 43–36 vs 43–35 with opposing locality assertions. No deciding score evidence. Propose unresolved with site obligation explicitly retained; no inference of site from score.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=37 | https://baylorbears.com/documents/download/2016/11/8/_bay_m_baskbl_2016_17_misc_non_event__1617-ma-section05.pdf#page=39

### 284. DISCREPANCY-RICE-1945-46-016-SCORE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1946-01-26
- Field: score
- Source value: `41-32`
- Canonical value: `40-32`
- Evidence: baylor 1946-01-26: 40-32
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice p159 gives Baylor 41–32 Jan26 at Baylor; Baylor p97 lists 40–32 Houston undated. Score and locality claims conflict; preserve coupled H/A/N evidence.

0021 convergence: Baylor 41–32 vs 40–32, paired with Jan19 and inconsistent home/away claims. Neither score resolves locality; propose unresolved and retain site obligation.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=37 | https://baylorbears.com/documents/download/2016/11/8/_bay_m_baskbl_2016_17_misc_non_event__1617-ma-section05.pdf#page=39

### 285. IDENTITY-RICE-1945-46-020

- Category: identity
- Matchup: rice vs arkansas
- Dates: source 1946-02-22; canonical 1946-02-04;1946-02-05
- Field: game_identity
- Source value: `date=1946-02-22; score=45-62`
- Canonical value: `CBBG-0003546;CBBG-0003547`
- Evidence: CBBG-0003546 1945-1946 1946-02-04 62-45 sources=arkansas; CBBG-0003547 1945-1946 1946-02-05 68-25 sources=arkansas
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0003546`
- Basis: Unique unoccupied candidate with identical oriented score, corroborated by one literal reciprocal source row and one Rice assertion in the pair-season. Date/site disagreements remain separate Gate 1 dispositions.

### 286. CONDITIONAL-DISCREPANCY-RICE-1945-46-020-CBBG-0003546-GAME_DATE

- Category: discrepancy
- Matchup: arkansas vs rice
- Dates: source 1946-02-22; canonical 1946-02-04
- Field: game_date
- Source value: `1946-02-22`
- Canonical value: `1946-02-04`
- Evidence: arkansas 1946-02-04: 1946-02-04
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice 2019 series notes explicitly Feb 22 Arkansas 62–45 at Arkansas, followed by Feb 23 Arkansas 68–25. Canonical Feb 4/5 dates conflict. No additional dated reciprocal or contemporaneous proof in this tranche; preserve pair.

0022 convergence: Rice institutional series dates Feb22 and canonical/secondary sequence dates Feb4. Companion 68–25 game is displaced by the same 18 days. Secondary repetition is not independently dated evidence. Propose unresolved first date, with paired dates and venue obligations preserved.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2019/11/4/Game_Notes01_Arkansas.pdf?timestamp=20191104093149#page=7 | https://mcubed.net/ncaab/yearly/rice/1946.shtml
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0003546`

### 287. CONDITIONAL-DISCREPANCY-RICE-1945-46-020-CBBG-0003547-GAME_DATE

- Category: conditional_discrepancy
- Matchup: arkansas vs rice
- Dates: source 1946-02-22; canonical 1946-02-05
- Field: game_date
- Source value: `1946-02-22`
- Canonical value: `1946-02-05`
- Evidence: arkansas 1946-02-05: 1946-02-05
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0003546
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0003547`

### 288. CONDITIONAL-DISCREPANCY-RICE-1945-46-020-CBBG-0003547-SCORE

- Category: conditional_discrepancy
- Matchup: arkansas vs rice
- Dates: source 1946-02-22; canonical 1946-02-05
- Field: score
- Source value: `62-45`
- Canonical value: `68-25`
- Evidence: arkansas 1946-02-05: 68-25
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0003546
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0003547`

### 289. IDENTITY-RICE-1945-46-021

- Category: identity
- Matchup: rice vs arkansas
- Dates: source 1946-02-23; canonical 1946-02-04;1946-02-05
- Field: game_identity
- Source value: `date=1946-02-23; score=25-68`
- Canonical value: `CBBG-0003546;CBBG-0003547`
- Evidence: CBBG-0003546 1945-1946 1946-02-04 62-45 sources=arkansas; CBBG-0003547 1945-1946 1946-02-05 68-25 sources=arkansas
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0003547`
- Basis: Unique unoccupied candidate with identical oriented score, corroborated by one literal reciprocal source row and one Rice assertion in the pair-season. Date/site disagreements remain separate Gate 1 dispositions.

### 290. CONDITIONAL-DISCREPANCY-RICE-1945-46-021-CBBG-0003546-GAME_DATE

- Category: conditional_discrepancy
- Matchup: arkansas vs rice
- Dates: source 1946-02-23; canonical 1946-02-04
- Field: game_date
- Source value: `1946-02-23`
- Canonical value: `1946-02-04`
- Evidence: arkansas 1946-02-04: 1946-02-04
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0003547
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0003546`

### 291. CONDITIONAL-DISCREPANCY-RICE-1945-46-021-CBBG-0003546-SCORE

- Category: conditional_discrepancy
- Matchup: arkansas vs rice
- Dates: source 1946-02-23; canonical 1946-02-04
- Field: score
- Source value: `68-25`
- Canonical value: `62-45`
- Evidence: arkansas 1946-02-04: 62-45
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0003547
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0003546`

### 292. CONDITIONAL-DISCREPANCY-RICE-1945-46-021-CBBG-0003547-GAME_DATE

- Category: discrepancy
- Matchup: arkansas vs rice
- Dates: source 1946-02-23; canonical 1946-02-05
- Field: game_date
- Source value: `1946-02-23`
- Canonical value: `1946-02-05`
- Evidence: arkansas 1946-02-05: 1946-02-05
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice 2019 series notes explicitly Feb 23 Arkansas 68–25, following Feb 22 62–45. Canonical Feb 5 differs; preserve paired date contradiction.

0022 convergence: Same paired 18-day displacement for second Arkansas game, Feb23 versus Feb5. No deciding evidence. Propose unresolved second date, not independent normalization.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2019/11/4/Game_Notes01_Arkansas.pdf?timestamp=20191104093149#page=7 | https://mcubed.net/ncaab/yearly/rice/1946.shtml
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0003547`

### 293. DISCREPANCY-RICE-1946-47-003-SITE_TYPE

- Category: discrepancy
- Matchup: depaul vs rice
- Date: 1946-12-14
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: depaul 1946-12-14: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice official opponent history HOME Houston and tournament schedule agree; DePaul 2026 record-book series also places game in Houston (NEUTRAL), refuting Chicago HOME. Recommend Rice HOME while preserving DePaul neutral labeling; no exact building inferred.
Evidence locators: https://riceowls.com/sports/mbball/opponent-history/depaul-university/468 | https://riceowls.com/sports/mens-basketball/schedule/1946-47 | https://depaulbluedemons.com/documents/download/2026/3/16/2026_Record_Book_March.pdf#page=71

### 294. DISCREPANCY-RICE-1946-47-004-SITE_TYPE

- Category: discrepancy
- Matchup: marquette vs rice
- Date: 1946-12-16
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: marquette 1946-12-16: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice exact opponent history HOME Houston and institutional Houston Tournament schedule corroborate; secondary Marquette series likewise reports away Houston Post Intercollegiate. Reciprocal unmarked Marquette HOME/Milwaukee assignment lacks comparable exact event evidence.
Evidence locators: https://riceowls.com/sports/mens-basketball/schedule/1946-47 | https://mcubed.net/ncaab/series/marquett/rice.shtml

### 295. DISCREPANCY-RICE-1946-47-013-SCORE

- Category: discrepancy
- Matchup: arkansas vs rice
- Date: 1947-01-11
- Field: score
- Source value: `65-53`
- Canonical value: `66-53`
- Evidence: arkansas 1947-01-11: 66-53
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice p159 gives Arkansas 65–53 Jan11 at Arkansas after 52–51 Jan10; Arkansas 2024–25 guide gives 66–53 Jan11 and same 52–51 Jan10. First meeting anchors identity; no second-score tie-break.

0021 convergence: First game 52–51 agrees; second Arkansas total 65 vs 66 remains disputed in both institutional series. Pair supports match identity, not exact score. Propose unresolved.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=37 | https://arkansasrazorbacks.com/stats/mbb/2024-25/2024-25_Arkansas_MBB_Media_Guide_Full.pdf#page=176

### 296. DISCREPANCY-RICE-1946-47-017-SCORE

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1947-02-07
- Field: score
- Source value: `66-46`
- Canonical value: `46-66`
- Evidence: smu 1947-02-07: 46-66
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice current opponent history gives Rice 66–46 at Dallas; SMU almanac gives SMU 66–46 at Houston. Rice 2006–07 p159 gives third score SMU 88–48 at Dallas. Secondary series duplicates opposing winners. No contemporary resolution; preserve coupled winner and conflicting site.

0018 convergence: New SMU 2026–27 indexed season table confirms F7 RICE W 66–46 at home; this actually conflicts with 2016–17 SMU opponent series away label and Rice's opposite winner claim. Rice older guide third variant persists. No contemporary report retrieved. Preserve result, score and site contradiction; do not treat same institution revisions as independent.

0020 convergence (controls over earlier transcription where explicitly corrected): Rice 2007 p149 page image genuinely records SMU 88–48 at SMU Feb7, while Rice 2023–24 p86 page image gives Rice 66–46 at SMU. SMU 2026–27 gives SMU 66–46 at home. Earlier 2016–17 reciprocal site label also conflicts. Three score/winner variants across institutional editions. Recommend coupled unresolved score and winner; venue/HAN must be separately reconciled and exact publication semantics rehearsed.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=37 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/smumustangs.com/documents/2019/3/18/2016_17SMU_MBB_Almanac.pdf?timestamp=20190318015757#page=98 | https://www.mcubed.net/ncaab/series/rice/smu.shtml | https://riceowls.com/sports/mens-basketball/opponent-history/southern-methodist-university/312 | https://smumustangs.com/documents/download/2026/10/27/057-134_Results_26x-2026-27_Layout_1-Web.pdf#page=15 | https://mcubed.net/ncaab/yearly/rice/1947.shtml | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__records-07mbb.pdf?timestamp=20180717013649#page=37 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2023/11/3/2023-24_MBB_Fact_Book.pdf?timestamp=20231103073006#page=87

### 297. DISCREPANCY-RICE-1946-47-017-RESULT_WINNER_TEAM_KEY

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1947-02-07
- Field: result_winner_team_key
- Source value: `rice`
- Canonical value: `smu`
- Evidence: smu 1947-02-07: smu
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice current opponent history gives Rice 66–46 at Dallas; SMU almanac gives SMU 66–46 at Houston. Rice 2006–07 p159 gives third score SMU 88–48 at Dallas. Secondary series duplicates opposing winners. No contemporary resolution; preserve coupled winner and conflicting site.

0018 convergence: New SMU 2026–27 indexed season table confirms F7 RICE W 66–46 at home; this actually conflicts with 2016–17 SMU opponent series away label and Rice's opposite winner claim. Rice older guide third variant persists. No contemporary report retrieved. Preserve result, score and site contradiction; do not treat same institution revisions as independent.

0020 convergence (controls over earlier transcription where explicitly corrected): Rice 2007 p149 page image genuinely records SMU 88–48 at SMU Feb7, while Rice 2023–24 p86 page image gives Rice 66–46 at SMU. SMU 2026–27 gives SMU 66–46 at home. Earlier 2016–17 reciprocal site label also conflicts. Three score/winner variants across institutional editions. Recommend coupled unresolved score and winner; venue/HAN must be separately reconciled and exact publication semantics rehearsed.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=37 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/smumustangs.com/documents/2019/3/18/2016_17SMU_MBB_Almanac.pdf?timestamp=20190318015757#page=98 | https://www.mcubed.net/ncaab/series/rice/smu.shtml | https://riceowls.com/sports/mens-basketball/opponent-history/southern-methodist-university/312 | https://smumustangs.com/documents/download/2026/10/27/057-134_Results_26x-2026-27_Layout_1-Web.pdf#page=15 | https://mcubed.net/ncaab/yearly/rice/1947.shtml | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__records-07mbb.pdf?timestamp=20180717013649#page=37 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2023/11/3/2023-24_MBB_Fact_Book.pdf?timestamp=20231103073006#page=87

### 298. DISCREPANCY-RICE-1947-48-003-SCORE

- Category: discrepancy
- Matchup: rice vs texas-tech
- Date: 1947-12-09
- Field: score
- Source value: `50-45`
- Canonical value: `50-43`
- Evidence: texas-tech 1947-12-09: 50-43
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice p159 and Rice current opponent-history first-matchup summary both give Rice 50–45 Dec9; Texas Tech 2023 p91 gives Rice 50–43 at Houston, matching mcubed. Institutional conflict persists; no contemporary tie-break.

0021 convergence: Rice first-meeting summary and older guide give 50–45, Texas Tech dated opponent history 50–43, secondary repeats Texas Tech. No independently decisive evidence. Propose unresolved.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=37 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/texastech.com/documents/2023/6/27/Record_Book_-_2023__6-27-2023_.pdf?timestamp=20230627031535#page=91 | https://riceowls.com/sports/mbball/opponent-history/texas-tech/325 | https://www.mcubed.net/ncaab/series/txtech/rice.shtml

### 299. DISCREPANCY-RICE-1947-48-006-SITE_TYPE

- Category: discrepancy
- Matchup: creighton vs rice
- Date: 1947-12-18
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: creighton 1947-12-18: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice literal at Creighton and exact institutional schedule specify AWAY Omaha; competing Creighton at Rice retained. Rice's explicit city and separate schedule reinforce its claim, not a geography inference.
Evidence locators: https://riceowls.com/sports/mens-basketball/schedule/text/1947-48

### 300. DISCREPANCY-RICE-1947-48-007-GAME_DATE

- Category: discrepancy
- Matchup: rice vs saint-louis
- Dates: source 1947-12-19; canonical 1947-12-20
- Field: game_date
- Source value: `1947-12-19`
- Canonical value: `1947-12-20`
- Evidence: saint-louis 1947-12-20: 1947-12-20
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice p159 and Rice official schedule give Dec19 Saint Louis 67–47; Saint Louis official schedule gives Dec20 same score, St Louis. No independent contemporary tie-break.

0023 convergence: Rechecked Saint Louis official schedule gives Dec20 and Rice official schedule Dec19; mcubed repeats Dec20. Targeted contemporary searches did not retrieve a decisive report. Recommend unresolved date, both agree score and road site.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=37 | https://riceowls.com/sports/mens-basketball/schedule/text/1947-48 | https://slubillikens.com/sports/mens-basketball/schedule/1947-48?grid=true | https://slubillikens.com/sports/mens-basketball/schedule/1947-48

### 301. DISCREPANCY-RICE-1947-48-011-SCORE

- Category: discrepancy
- Matchup: rice vs wyoming
- Date: 1947-12-31
- Field: score
- Source value: `43-56`
- Canonical value: `43-58`
- Evidence: wyoming 1947-12-31: 43-58
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice p159, 2018–19 tournament-specific table and Rice dated official schedule all give Wyoming 56–43 Dec31 in neutral Oklahoma City; mcubed agrees. Prefer Rice's tournament-specific evidence provisionally over canonical 58–43. No independently inspected Wyoming record or contemporary report for this exact game.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=37 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2018/11/12/2018_19_MBB_Fact_Book.pdf#page=157 | https://riceowls.com/sports/mens-basketball/schedule/text/1947-48 | https://mcubed.net/ncaab/series/wy/rice.shtml

### 302. DISCREPANCY-RICE-1948-49-002-GAME_DATE

- Category: discrepancy
- Matchup: lsu vs rice
- Dates: source 1948-12-03; canonical 1948-12-04
- Field: game_date
- Source value: `1948-12-03`
- Canonical value: `1948-12-04`
- Evidence: lsu 1948-12-04: 1948-12-04
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice p159 gives Dec3 Rice 51–39, followed by Dec4 Tulane. Secondary dates LSU Dec4 and labels neutral; no new independent dated primary record. Preserve date and locality challenge, no geography inference.

0023 convergence: Rice Dec3 and canonical Dec4 disagree, with Tulane also dated Dec4 in Rice chronology. No new independently dated reciprocal or tournament evidence. Recommend unresolved date and preserve chronology/locality review; do not move Tulane by assumption.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=37 | https://mcubed.net/ncaab/yearly/lsu/1949.shtml

### 303. DISCREPANCY-RICE-1948-49-008-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs saint-louis
- Date: 1948-12-21
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: saint-louis 1948-12-21: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Saint Louis literal H and Kiel Auditorium conflict with Rice home-default notation and frozen Houston locality; targeted independent site confirmation not found.

0024 convergence: Contemporary United Press dispatch datelined St Louis Dec22 reports the previous night's 74–47 Billikens victory and attendance 7,106. Saint Louis official 1948–49 schedule explicitly locates Dec21 game in St Louis and reciprocal literal H gives Kiel Auditorium. Together these favor Saint Louis HOME over Rice's unmarked home default. Recommend Rice AWAY; exact Kiel venue must be authenticated against the existing registry, no new venue inferred. Newspaper retrieved as extracted text; screenshot failed.
Evidence locators: https://www.mcubed.net/ncaab/series/rice/stlouis.shtml | https://newspapers.swco.ttu.edu/server/api/core/bitstreams/6a28b88f-f928-42ad-b0fb-dd45f2e699e3/content#page=3 | https://slubillikens.com/sports/mens-basketball/schedule/1948-49

### 304. DISCREPANCY-RICE-1948-49-009-SITE_TYPE

- Category: discrepancy
- Matchup: long-island-university vs rice
- Dates: source 1948-12-27; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: long-island-university [unknown]: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice explicit at LIU and secondary bilateral AWAY conflict with LIU accepted neutral Madison Square Garden assignment. Exact event/host evidence needed; venue alone does not settle H/A/N.

0024 convergence: Rice at Long Island and LIU's accepted neutral Madison Square Garden classification remain opposed. Contemporary Dec27 Big Spring Herald AP preview describes Eastern tour in New York but has internally awkward day wording and does not establish host or event organizer. Neither local geography nor an arena proves H/A/N. Recommend unresolved H/A/N; retain MSG locality evidence and no new date change.
Evidence locators: https://www.mcubed.net/ncaab/series/rice/longisla.shtml | https://newspapers.swco.ttu.edu/server/api/core/bitstreams/0e6bf045-c3a9-45aa-a1fe-59a3f1d23b1d/content#page=7

### 305. IDENTITY-RICE-1948-49-017

- Category: identity
- Matchup: rice vs tcu
- Dates: source 1949-02-09; canonical 1949-02-11;1949-02-18
- Field: game_identity
- Source value: `date=1949-02-09; score=66-59`
- Canonical value: `CBBG-0102758;CBBG-0102759`
- Evidence: CBBG-0102758 1948-1949 1949-02-11 66-59 sources=tcu; CBBG-0102759 1948-1949 1949-02-18 62-44 sources=tcu
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0102758`
- Basis: Unique unoccupied candidate with identical oriented score, corroborated by one literal reciprocal source row and one Rice assertion in the pair-season. Date/site disagreements remain separate Gate 1 dispositions.

### 306. CONDITIONAL-DISCREPANCY-RICE-1948-49-017-CBBG-0102758-GAME_DATE

- Category: discrepancy
- Matchup: rice vs tcu
- Dates: source 1949-02-09; canonical 1949-02-11
- Field: game_date
- Source value: `1949-02-09`
- Canonical value: `1949-02-11`
- Evidence: tcu 1949-02-11: 1949-02-11
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice and TCU dated institutional series agree Rice 66–59 in Houston but give Feb 9 and Feb 11 respectively. Other meeting Feb 18 62–44 agrees. No independent tie-break.

0022 convergence: Exact score and Houston site agree but Rice dates Feb9 and TCU Feb11. Feb18 companion result anchors identity, not disputed date. Recommend unresolved date.
Evidence locators: https://riceowls.com/sports/mbball/opponent-history/tcu/317 | https://gofrogs.com/sports/mbball/opponent-history/rice/54
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102758`

### 307. CONDITIONAL-DISCREPANCY-RICE-1948-49-017-CBBG-0102759-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1949-02-09; canonical 1949-02-18
- Field: game_date
- Source value: `1949-02-09`
- Canonical value: `1949-02-18`
- Evidence: tcu 1949-02-18: 1949-02-18
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102758
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102759`

### 308. CONDITIONAL-DISCREPANCY-RICE-1948-49-017-CBBG-0102759-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1949-02-09; canonical 1949-02-18
- Field: score
- Source value: `66-59`
- Canonical value: `62-44`
- Evidence: tcu 1949-02-18: 62-44
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102758
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102759`

### 309. CONDITIONAL-DISCREPANCY-RICE-1948-49-017-CBBG-0102759-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1949-02-09; canonical 1949-02-18
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: tcu 1949-02-18: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102758
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102759`

### 310. DISCREPANCY-RICE-1948-49-024-GAME_TYPE

- Category: discrepancy
- Matchup: arkansas vs rice
- Date: 1949-03-09
- Field: game_type
- Source value: `NCAA_TOURNAMENT`
- Canonical value: `REGULAR_SEASON`
- Evidence: arkansas 1949-03-09: REGULAR_SEASON
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice literal NCAA District Six Playoffs annotation and Arkansas record-book district-playoff heading establish NCAA-administered qualifier; retain non-appearance qualifier distinction and Fair Park Recreation Building. Reciprocal REGULAR_SEASON label is less specific.

### 311. IDENTITY-RICE-1949-50-012

- Category: identity
- Matchup: rice vs tcu
- Dates: source 1950-01-06; canonical 1950-01-04;1950-02-11
- Field: game_identity
- Source value: `date=1950-01-06; score=80-61`
- Canonical value: `CBBG-0102769;CBBG-0102773`
- Evidence: CBBG-0102769 1949-1950 1950-01-04 80-61 sources=tcu; CBBG-0102773 1949-1950 1950-02-11 36-64 sources=tcu
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0102769`
- Basis: Unique unoccupied candidate with identical oriented score, corroborated by one literal reciprocal source row and one Rice assertion in the pair-season. Date/site disagreements remain separate Gate 1 dispositions.

### 312. CONDITIONAL-DISCREPANCY-RICE-1949-50-012-CBBG-0102769-GAME_DATE

- Category: discrepancy
- Matchup: rice vs tcu
- Dates: source 1950-01-06; canonical 1950-01-04
- Field: game_date
- Source value: `1950-01-06`
- Canonical value: `1950-01-04`
- Evidence: tcu 1950-01-04: 1950-01-04
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice series dates Rice 80–61 in Houston Jan 6; TCU series dates same score/site Jan 4. Both agree other meeting Feb 11. Preserve date conflict.

0022 convergence: Rice Jan6 and TCU Jan4 are distinct dated institutional assertions for the same 80–61 result. Both agree the February rematch. No more probative discriminator. Recommend unresolved.
Evidence locators: https://riceowls.com/sports/mbball/opponent-history/tcu/317 | https://gofrogs.com/sports/mbball/opponent-history/rice/54
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102769`

### 313. CONDITIONAL-DISCREPANCY-RICE-1949-50-012-CBBG-0102773-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1950-01-06; canonical 1950-02-11
- Field: game_date
- Source value: `1950-01-06`
- Canonical value: `1950-02-11`
- Evidence: tcu 1950-02-11: 1950-02-11
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102769
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102773`

### 314. CONDITIONAL-DISCREPANCY-RICE-1949-50-012-CBBG-0102773-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1950-01-06; canonical 1950-02-11
- Field: score
- Source value: `80-61`
- Canonical value: `36-64`
- Evidence: tcu 1950-02-11: 36-64
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102769
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102773`

### 315. CONDITIONAL-DISCREPANCY-RICE-1949-50-012-CBBG-0102773-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1950-01-06; canonical 1950-02-11
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: tcu 1950-02-11: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102769
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102773`

### 316. CONDITIONAL-DISCREPANCY-RICE-1949-50-012-CBBG-0102773-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1950-01-06; canonical 1950-02-11
- Field: result_winner_team_key
- Source value: `rice`
- Canonical value: `tcu`
- Evidence: tcu 1950-02-11: tcu
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102769
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102773`

### 317. DISCREPANCY-RICE-1949-50-013-SCORE

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1950-01-07
- Field: score
- Source value: `61-63`
- Canonical value: `31-63`
- Evidence: smu 1950-01-07: 31-63
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice 2006–07 p159 and current opponent history both give SMU 63–61, agreeing with SMU dated 2016–17 almanac and secondary series. Frozen score supported by both institutions, canonical 31 is inconsistent with later SMU almanac.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=37 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/smumustangs.com/documents/2019/3/18/2016_17SMU_MBB_Almanac.pdf?timestamp=20190318015757#page=98 | https://www.mcubed.net/ncaab/series/rice/smu.shtml | https://riceowls.com/sports/mens-basketball/opponent-history/southern-methodist-university/312

### 318. DISCREPANCY-RICE-1949-50-020-SCORE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1950-02-15
- Field: score
- Source value: `60-59`
- Canonical value: `60-49`
- Evidence: baylor 1950-02-15: 60-49
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice p159 gives Baylor 60–59 Feb15; Baylor p97 dates 60–49 Feb15 Houston. Both dated, no contemporary tie-break.

0021 convergence: Both institutions date Feb15 Baylor win but disagree Rice 59 vs 49. A contemporaneous preseason Bellaire Citizen schedule (Nov3 1949) places Baylor at Rice Feb15, not final score; it is scheduled locality/date evidence only. Propose unresolved score.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=37 | https://baylorbears.com/documents/download/2016/11/8/_bay_m_baskbl_2016_17_misc_non_event__1617-ma-section05.pdf#page=39 | https://texashistory.unt.edu/ark:/67531/metapth521262/m1/20/

### 319. IDENTITY-RICE-1950-51-014

- Category: identity
- Matchup: rice vs baylor
- Dates: source 1951-01-13; canonical 1951-01-16;1951-02-12
- Field: game_identity
- Source value: `date=1951-01-13; score=55-69`
- Canonical value: `CBBG-0099513;CBBG-0099517`
- Evidence: CBBG-0099513 1950-1951 1951-01-16 69-55 sources=baylor; CBBG-0099517 1950-1951 1951-02-12 61-58 sources=baylor
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0099513`
- Basis: Unique unoccupied candidate with identical oriented score, corroborated by one literal reciprocal source row and one Rice assertion in the pair-season. Date/site disagreements remain separate Gate 1 dispositions.

### 320. CONDITIONAL-DISCREPANCY-RICE-1950-51-014-CBBG-0099513-GAME_DATE

- Category: discrepancy
- Matchup: baylor vs rice
- Dates: source 1951-01-13; canonical 1951-01-16
- Field: game_date
- Source value: `1951-01-13`
- Canonical value: `1951-01-16`
- Evidence: baylor 1951-01-16: 1951-01-16
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice series gives Jan 13 Houston loss 55–69; canonical Jan 16. Baylor historical almanac indexed date Jan 16 available, but exact row not independently verified in this tranche; no recommendation.

0023 convergence: Rice's Jan13 date agrees with both separately compiled secondary schedules, including Baylor's Sports Reference schedule and mcubed. Recovered Baylor literal BAYRAW-00818 in identity 0003 gives Jan16, but Rice Jan16 SMU result would collide if both retained. Recommend Jan13 provisionally; date is not proven by contemporary report. Preserve Baylor assertion and check Jan16 SMU obligation in complete chronology.
Evidence locators: https://riceowls.com/sports/mbball/opponent-history/baylor/271 | https://baylorbears.com/documents/download/2016/11/8/_bay_m_baskbl_2016_17_misc_non_event__1617-ma-section05.pdf#page=52 | https://riceowls.com/sports/mens-basketball/schedule/1950-51 | https://www.sports-reference.com/cbb/schools/rice/men/1951-schedule.html | https://www.sports-reference.com/cbb/schools/baylor/men/1951-schedule.html | https://mcubed.net/ncaab/yearly/rice/1951.shtml | https://github.com/pollackelliott/college-basketball-history/blob/7b0f43ddf7743626e0df10c7f2fe6c598c41f004/transport/rice-stage2-recommendations/identity-working-0003.json
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099513`

### 321. CONDITIONAL-DISCREPANCY-RICE-1950-51-014-CBBG-0099517-GAME_DATE

- Category: conditional_discrepancy
- Matchup: baylor vs rice
- Dates: source 1951-01-13; canonical 1951-02-12
- Field: game_date
- Source value: `1951-01-13`
- Canonical value: `1951-02-12`
- Evidence: baylor 1951-02-12: 1951-02-12
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0099513
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099517`

### 322. CONDITIONAL-DISCREPANCY-RICE-1950-51-014-CBBG-0099517-SCORE

- Category: conditional_discrepancy
- Matchup: baylor vs rice
- Dates: source 1951-01-13; canonical 1951-02-12
- Field: score
- Source value: `69-55`
- Canonical value: `61-58`
- Evidence: baylor 1951-02-12: 61-58
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0099513
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099517`

### 323. CONDITIONAL-DISCREPANCY-RICE-1950-51-014-CBBG-0099517-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: baylor vs rice
- Dates: source 1951-01-13; canonical 1951-02-12
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: baylor 1951-02-12: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0099513
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099517`

### 324. IDENTITY-RICE-1950-51-017

- Category: identity
- Matchup: rice vs arkansas
- Dates: source 1951-02-01; canonical 1951-02-05;1951-02-27
- Field: game_identity
- Source value: `date=1951-02-01; score=42-50`
- Canonical value: `CBBG-0003668;CBBG-0003675`
- Evidence: CBBG-0003668 1950-1951 1951-02-05 50-42 sources=arkansas; CBBG-0003675 1950-1951 1951-02-27 57-43 sources=arkansas
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0003668`
- Basis: Unique unoccupied candidate with identical oriented score, corroborated by one literal reciprocal source row and one Rice assertion in the pair-season. Date/site disagreements remain separate Gate 1 dispositions.

### 325. CONDITIONAL-DISCREPANCY-RICE-1950-51-017-CBBG-0003668-GAME_DATE

- Category: discrepancy
- Matchup: arkansas vs rice
- Dates: source 1951-02-01; canonical 1951-02-05
- Field: game_date
- Source value: `1951-02-01`
- Canonical value: `1951-02-05`
- Evidence: arkansas 1951-02-05: 1951-02-05
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Rice 2019 series gives Feb 1 Arkansas 50–42 in Houston, conflicting with Feb 5 canonical. Rice institutional repetition is not independent tie-break.

0023 convergence: Recovered reciprocal ARKRAW-00641 explicitly gives Feb5, as do HogStats and mcubed. February 6 1951 Brenham Banner-Press p2 carries Arkansas 50–Rice 42 in the current college results alongside Oklahoma–Texas, Arizona–Hardin-Simmons etc.; Feb6 morning Abilene Reporter-News p8 carries same matchup in current scores with OCR Rice 43, alongside explicitly Monday-night Arizona–Hardin-Simmons. Publication context favors Feb5 over Feb1, not a standalone explicit date statement. Feb1 Battalion AP item reports snowstorm postponement of Arkansas–Tulane, not this Rice game; no direct postponement proof. Recommend Feb5 provisionally; Feb1 in Rice and Sports Reference preserved. Requires coherent Texas Feb9 successor and review of whole schedule.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2019/11/4/Game_Notes01_Arkansas.pdf?timestamp=20191104093149#page=7 | https://texashistory.unt.edu/ark:/67531/metapth1334745/m1/2/ | https://texashistory.unt.edu/ark:/67531/metapth1765474/m1/8/ | https://www.hogstats.com/seriesresults.php?opponent=Rice | https://mcubed.net/ncaab/yearly/rice/1951.shtml | https://www.sports-reference.com/cbb/schools/rice/men/1951-schedule.html | https://github.com/pollackelliott/college-basketball-history/blob/7b0f43ddf7743626e0df10c7f2fe6c598c41f004/transport/rice-stage2-recommendations/identity-working-0003.json
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0003668`

### 326. CONDITIONAL-DISCREPANCY-RICE-1950-51-017-CBBG-0003675-GAME_DATE

- Category: conditional_discrepancy
- Matchup: arkansas vs rice
- Dates: source 1951-02-01; canonical 1951-02-27
- Field: game_date
- Source value: `1951-02-01`
- Canonical value: `1951-02-27`
- Evidence: arkansas 1951-02-27: 1951-02-27
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0003668
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0003675`

### 327. CONDITIONAL-DISCREPANCY-RICE-1950-51-017-CBBG-0003675-SCORE

- Category: conditional_discrepancy
- Matchup: arkansas vs rice
- Dates: source 1951-02-01; canonical 1951-02-27
- Field: score
- Source value: `50-42`
- Canonical value: `57-43`
- Evidence: arkansas 1951-02-27: 57-43
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0003668
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0003675`

### 328. CONDITIONAL-DISCREPANCY-RICE-1950-51-017-CBBG-0003675-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: arkansas vs rice
- Dates: source 1951-02-01; canonical 1951-02-27
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: arkansas 1951-02-27: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0003668
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0003675`

### 329. IDENTITY-RICE-1950-51-018

- Category: identity
- Matchup: rice vs texas
- Dates: source 1951-02-05; canonical 1951-01-06;1951-02-09
- Field: game_identity
- Source value: `date=1951-02-05; score=51-77`
- Canonical value: `CBBG-0059462;CBBG-0059467`
- Evidence: CBBG-0059462 1950-1951 1951-01-06 54-56 sources=texas; CBBG-0059467 1950-1951 1951-02-09 51-77 sources=texas
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0059467`
- Basis: Unique unoccupied candidate with identical oriented score, corroborated by one literal reciprocal source row and one Rice assertion in the pair-season. Date/site disagreements remain separate Gate 1 dispositions.

### 330. CONDITIONAL-DISCREPANCY-RICE-1950-51-018-CBBG-0059462-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs texas
- Dates: source 1951-02-05; canonical 1951-01-06
- Field: game_date
- Source value: `1951-02-05`
- Canonical value: `1951-01-06`
- Evidence: texas 1951-01-06: 1951-01-06
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0059467
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0059462`

### 331. CONDITIONAL-DISCREPANCY-RICE-1950-51-018-CBBG-0059462-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas
- Dates: source 1951-02-05; canonical 1951-01-06
- Field: score
- Source value: `51-77`
- Canonical value: `54-56`
- Evidence: texas 1951-01-06: 54-56
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0059467
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0059462`

### 332. CONDITIONAL-DISCREPANCY-RICE-1950-51-018-CBBG-0059462-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: rice vs texas
- Dates: source 1951-02-05; canonical 1951-01-06
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: texas 1951-01-06: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0059467
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0059462`

### 333. CONDITIONAL-DISCREPANCY-RICE-1950-51-018-CBBG-0059467-GAME_DATE

- Category: discrepancy
- Matchup: rice vs texas
- Dates: source 1951-02-05; canonical 1951-02-09
- Field: game_date
- Source value: `1951-02-05`
- Canonical value: `1951-02-09`
- Evidence: texas 1951-02-09: 1951-02-09
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Rice institutional series explicitly dates Texas 77–51 Austin Feb 5; canonical Feb 9. No independent date tie-break obtained.

0023 convergence: Recovered Texas literal TEXRAW-00870 explicitly gives Feb9 for 77–51, corroborated by both secondary chronologies. Frozen Rice Feb5 would collide with Arkansas Feb5 recommended from contemporary newspaper context. Recommend Feb9 jointly with Arkansas and Baylor recommendations; conditional chronology inference, not contemporary proof of Texas day. Preserve competing Rice date.
Evidence locators: https://riceowls.com/sports/mbball/opponent-history/4-texas/318 | https://riceowls.com/sports/mens-basketball/schedule/1950-51 | https://www.sports-reference.com/cbb/schools/rice/men/1951-schedule.html | https://mcubed.net/ncaab/yearly/rice/1951.shtml | https://github.com/pollackelliott/college-basketball-history/blob/7b0f43ddf7743626e0df10c7f2fe6c598c41f004/transport/rice-stage2-recommendations/identity-working-0003.json | https://riceowls.com/sports/mbball/opponent-history/12-texas/318
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0059467`

### 334. IDENTITY-RICE-1950-51-019

- Category: identity
- Matchup: rice vs baylor
- Dates: source 1951-02-09; canonical 1951-01-16;1951-02-12
- Field: game_identity
- Source value: `date=1951-02-09; score=58-61`
- Canonical value: `CBBG-0099513;CBBG-0099517`
- Evidence: CBBG-0099513 1950-1951 1951-01-16 69-55 sources=baylor; CBBG-0099517 1950-1951 1951-02-12 61-58 sources=baylor
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0099517`
- Basis: Unique unoccupied candidate with identical oriented score, corroborated by one literal reciprocal source row and one Rice assertion in the pair-season. Date/site disagreements remain separate Gate 1 dispositions.

### 335. CONDITIONAL-DISCREPANCY-RICE-1950-51-019-CBBG-0099513-GAME_DATE

- Category: conditional_discrepancy
- Matchup: baylor vs rice
- Dates: source 1951-02-09; canonical 1951-01-16
- Field: game_date
- Source value: `1951-02-09`
- Canonical value: `1951-01-16`
- Evidence: baylor 1951-01-16: 1951-01-16
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0099517
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099513`

### 336. CONDITIONAL-DISCREPANCY-RICE-1950-51-019-CBBG-0099513-SCORE

- Category: conditional_discrepancy
- Matchup: baylor vs rice
- Dates: source 1951-02-09; canonical 1951-01-16
- Field: score
- Source value: `61-58`
- Canonical value: `69-55`
- Evidence: baylor 1951-01-16: 69-55
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0099517
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099513`

### 337. CONDITIONAL-DISCREPANCY-RICE-1950-51-019-CBBG-0099513-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: baylor vs rice
- Dates: source 1951-02-09; canonical 1951-01-16
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: baylor 1951-01-16: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0099517
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099513`

### 338. CONDITIONAL-DISCREPANCY-RICE-1950-51-019-CBBG-0099517-GAME_DATE

- Category: discrepancy
- Matchup: baylor vs rice
- Dates: source 1951-02-09; canonical 1951-02-12
- Field: game_date
- Source value: `1951-02-09`
- Canonical value: `1951-02-12`
- Evidence: baylor 1951-02-12: 1951-02-12
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Rice series dates Baylor 61–58 at Waco Feb 9, canonical Feb 12. Baylor indexed historical date alone insufficient without exact row verification; retain contradiction.

0023 convergence: Recovered Baylor literal BAYRAW-00824 gives Feb12 61–58; Baylor and Rice Sports Reference and mcubed agree. Frozen Feb9 conflicts with recommended Texas Feb9. Recommend Feb12 on this coordinated sequence, but TCU Feb12/17 and A&M Feb17/24 must be settled or safely represented before accepting the exact map. No independent contemporary day established.
Evidence locators: https://riceowls.com/sports/mbball/opponent-history/baylor/271 | https://baylorbears.com/documents/download/2016/11/8/_bay_m_baskbl_2016_17_misc_non_event__1617-ma-section05.pdf#page=52 | https://riceowls.com/sports/mens-basketball/schedule/1950-51 | https://www.sports-reference.com/cbb/schools/rice/men/1951-schedule.html | https://www.sports-reference.com/cbb/schools/baylor/men/1951-schedule.html | https://mcubed.net/ncaab/yearly/rice/1951.shtml | https://github.com/pollackelliott/college-basketball-history/blob/7b0f43ddf7743626e0df10c7f2fe6c598c41f004/transport/rice-stage2-recommendations/identity-working-0003.json
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099517`

### 339. IDENTITY-RICE-1950-51-020

- Category: identity
- Matchup: rice vs tcu
- Dates: source 1951-02-12; canonical 1951-01-09;1951-02-17
- Field: game_identity
- Source value: `date=1951-02-12; score=54-49`
- Canonical value: `CBBG-0102781;CBBG-0102784`
- Evidence: CBBG-0102781 1950-1951 1951-01-09 66-87 sources=tcu; CBBG-0102784 1950-1951 1951-02-17 54-49 sources=tcu
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0102784`
- Basis: Unique unoccupied candidate with identical oriented score, corroborated by one literal reciprocal source row and one Rice assertion in the pair-season. Date/site disagreements remain separate Gate 1 dispositions.

### 340. CONDITIONAL-DISCREPANCY-RICE-1950-51-020-CBBG-0102781-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1951-02-12; canonical 1951-01-09
- Field: game_date
- Source value: `1951-02-12`
- Canonical value: `1951-01-09`
- Evidence: tcu 1951-01-09: 1951-01-09
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102784
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102781`

### 341. CONDITIONAL-DISCREPANCY-RICE-1950-51-020-CBBG-0102781-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1951-02-12; canonical 1951-01-09
- Field: score
- Source value: `54-49`
- Canonical value: `66-87`
- Evidence: tcu 1951-01-09: 66-87
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102784
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102781`

### 342. CONDITIONAL-DISCREPANCY-RICE-1950-51-020-CBBG-0102781-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1951-02-12; canonical 1951-01-09
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: tcu 1951-01-09: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102784
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102781`

### 343. CONDITIONAL-DISCREPANCY-RICE-1950-51-020-CBBG-0102781-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1951-02-12; canonical 1951-01-09
- Field: result_winner_team_key
- Source value: `rice`
- Canonical value: `tcu`
- Evidence: tcu 1951-01-09: tcu
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102784
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102781`

### 344. CONDITIONAL-DISCREPANCY-RICE-1950-51-020-CBBG-0102784-GAME_DATE

- Category: discrepancy
- Matchup: rice vs tcu
- Dates: source 1951-02-12; canonical 1951-02-17
- Field: game_date
- Source value: `1951-02-12`
- Canonical value: `1951-02-17`
- Evidence: tcu 1951-02-17: 1951-02-17
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice and TCU agree Rice 54–49 Houston, dates Feb 12 and Feb 17 respectively. Other meeting Jan 9 consistent. No independently dated report.

0023 convergence: Recovered TCU literal TCU-R-00693 and official TCU schedule give Feb17, and secondary schedules agree; Rice dates Feb12. Feb17 would collide with Rice A&M Feb17 (canonical candidate CBBG-0066046 undated), while Feb12 collides with Baylor recommended Feb12. Sports Reference places A&M Feb24 and SMU Feb27, but Rice/mcubed disagree on A&M date. Propose explicit unresolved TCU date, pending whole-season chronology rehearsal; do not silently move A&M or SMU. Preserve candidates and alert that exact-map semantics may require additional source patch authority or owner alternative.
Evidence locators: https://riceowls.com/sports/mbball/opponent-history/tcu/317 | https://gofrogs.com/sports/mbball/opponent-history/rice/54 | https://riceowls.com/sports/mens-basketball/schedule/1950-51 | https://www.sports-reference.com/cbb/schools/rice/men/1951-schedule.html | https://mcubed.net/ncaab/yearly/rice/1951.shtml | https://github.com/pollackelliott/college-basketball-history/blob/7b0f43ddf7743626e0df10c7f2fe6c598c41f004/transport/rice-stage2-recommendations/identity-working-0003.json | https://gofrogs.com/sports/mens-basketball/schedule/1950-51 | https://riceowls.com/sports/mbball/opponent-history/12-texas-am/319
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102784`

### 345. IDENTITY-RICE-1950-51-021

- Category: identity
- Matchup: rice vs texas-a-m
- Dates: source 1951-02-17; canonical 1951-01-04;[unknown]
- Field: game_identity
- Source value: `date=1951-02-17; score=41-45`
- Canonical value: `CBBG-0066039;CBBG-0066046`
- Evidence: CBBG-0066039 1950-1951 1951-01-04 39-51 sources=texas-a-m; CBBG-0066046 1950-1951 [unknown] 42-45 sources=texas-a-m
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0066046`
- Basis: Two-game pair-season, first exact date and score matched; second 41-45 versus 42-45, matching Rice home designation.

### 346. CONDITIONAL-DISCREPANCY-RICE-1950-51-021-CBBG-0066039-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1951-02-17; canonical 1951-01-04
- Field: game_date
- Source value: `1951-02-17`
- Canonical value: `1951-01-04`
- Evidence: texas-a-m 1951-01-04: 1951-01-04
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0066046
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0066039`

### 347. CONDITIONAL-DISCREPANCY-RICE-1950-51-021-CBBG-0066039-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1951-02-17; canonical 1951-01-04
- Field: score
- Source value: `41-45`
- Canonical value: `39-51`
- Evidence: texas-a-m 1951-01-04: 39-51
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0066046
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0066039`

### 348. CONDITIONAL-DISCREPANCY-RICE-1950-51-021-CBBG-0066039-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1951-02-17; canonical 1951-01-04
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m 1951-01-04: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0066046
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0066039`

### 349. CONDITIONAL-DISCREPANCY-RICE-1950-51-021-CBBG-0066046-SCORE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1951-02-17; canonical [unknown]
- Field: score
- Source value: `41-45`
- Canonical value: `42-45`
- Evidence: texas-a-m [unknown]: 42-45
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice 2006–07 p159 gives A&M 45–41 Feb17 at Rice, secondary agrees; A&M 2010–11 p141 gives 45–42 away. No independent contemporary confirmation.

0020 convergence (controls over earlier transcription where explicitly corrected): Rice 2007 p149 and 2023–24 p86 images confirm A&M 45–41 Feb17; reciprocal 45–42. Neither score is independently decisive. Recommend unresolved.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=37 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/tamu.sidearmsports.com/documents/2011/8/4/2010-11MBKBsupplement.pdf?timestamp=20150430065324#page=142 | https://mcubed.net/ncaab/series/txam/rice.shtml | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__records-07mbb.pdf?timestamp=20180717013649#page=37 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2023/11/3/2023-24_MBB_Fact_Book.pdf?timestamp=20231103073006#page=87
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0066046`

### 350. DISCREPANCY-RICE-1951-52-014-OVERTIME_PERIODS

- Category: discrepancy
- Matchup: rice vs tcu
- Date: 1952-01-08
- Field: overtime_periods
- Source value: `1`
- Canonical value: `0`
- Evidence: tcu 1952-01-08: 0
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice's literal Lot marker explicitly records overtime for this date/score. The exact reciprocal row TCU-R-00711 contains no affirmative regulation-only statement; its structured zero does not outweigh positive overtime notation.

### 351. DISCREPANCY-RICE-1952-53-006-GAME_DATE

- Category: discrepancy
- Matchup: rice vs tcu
- Dates: source 1952-12-26; canonical 1952-12-27
- Field: game_date
- Source value: `1952-12-26`
- Canonical value: `1952-12-27`
- Evidence: tcu 1952-12-27: 1952-12-27
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: TCU official series dates Rice 68–49 on Dec 27, Rice gives Dec 26. Baylor's tournament-specific record has Rice game on Dec 27 too, creating a same-day scheduling question, not a definitive independent tie-break. Retain date as residual instead of forcing inconsistent tournament sequence.

0018 convergence: TCU dated official schedule Dec27 vs Rice opponent series Dec26; secondary schedules divide (Sports Reference Dec26, mcubed Dec27). Contemporary Jan16 1953 Thresher confirms score 68–49 at Dallas SWC tournament, but says only about three weeks earlier. Baylor Dec29 recommendation removes duplicate-date hazard; exact TCU date remains unresolved. Preserve explicit Dallas evidence for locality reconciliation.

0022 convergence: Prior Baylor Dec29 recommendation eliminates duplicate-date hazard but does not select the TCU date. Rice Dec26 and TCU Dec27 remain competing; contemporary Thresher establishes Dallas and score only. Recommend unresolved date and retain locality evidence for venue review.
Evidence locators: https://riceowls.com/sports/mbball/opponent-history/tcu/317 | https://gofrogs.com/sports/mbball/opponent-history/rice/54 | https://baylorbears.com/documents/download/2016/11/8/_bay_m_baskbl_2016_17_misc_non_event__1617-ma-section05.pdf#page=52 | https://texashistory.unt.edu/ark:/67531/metapth230929/m1/7/ | https://gofrogs.com/sports/mens-basketball/schedule/1952-53 | https://riceowls.com/sports/mbball/opponent-history/24-tcu/317 | https://www.sports-reference.com/cbb/conferences/swc/men/1953-schedule.html | https://mcubed.net/ncaab/yearly/tcu/1953.shtml

### 352. IDENTITY-RICE-1952-53-007

- Category: identity
- Matchup: rice vs baylor
- Dates: source 1952-12-29; canonical 1952-12-27;1953-01-13;1953-02-17
- Field: game_identity
- Source value: `date=1952-12-29; score=65-56`
- Canonical value: `CBBG-0099535;CBBG-0099537;CBBG-0099542`
- Evidence: CBBG-0099535 1952-1953 1952-12-27 56-65 sources=baylor; CBBG-0099537 1952-1953 1953-01-13 63-75 sources=baylor; CBBG-0099542 1952-1953 1953-02-17 54-66 sources=baylor
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0099535`
- Basis: Unique unoccupied candidate with identical oriented score, corroborated by one literal reciprocal source row and one Rice assertion in the pair-season. Date/site disagreements remain separate Gate 1 dispositions.

### 353. CONDITIONAL-DISCREPANCY-RICE-1952-53-007-CBBG-0099535-GAME_DATE

- Category: discrepancy
- Matchup: baylor vs rice
- Dates: source 1952-12-29; canonical 1952-12-27
- Field: game_date
- Source value: `1952-12-29`
- Canonical value: `1952-12-27`
- Evidence: baylor 1952-12-27: 1952-12-27
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Baylor tournament chronology explicitly places Texas on Dec 26, Rice on Dec 27 and Arkansas on Dec 29. Rice series places Baylor Dec 29. TCU separately dates Rice game Dec 27, so accepting both canonical dates would create same-day games. Preserve tournament sequence and venue contradiction; needs joint bracket adjudication.

0018 convergence: Rice Dec29 65–56 Baylor matches both Sports Reference conference schedule and mcubed Baylor schedule; both secondary tables put Baylor–Texas Dec26 and Baylor–Arkansas Dec30. Prior Baylor guide Dec27 remains conflicting. Dec29 avoids same-day collision with disputed TCU game Dec26/27. Prefer Dec29 provisionally based on coherent three-game chronology, not asserted independent primary proof. Venue remains separate; contemporary Jan16 1953 Thresher explicitly places Rice–TCU tournament in Dallas, contradicting TCU Houston label.
Evidence locators: https://riceowls.com/sports/mbball/opponent-history/baylor/271 | https://baylorbears.com/documents/download/2016/11/8/_bay_m_baskbl_2016_17_misc_non_event__1617-ma-section05.pdf#page=52 | https://gofrogs.com/sports/mbball/opponent-history/rice/54 | https://www.sports-reference.com/cbb/conferences/swc/men/1953-schedule.html | https://mcubed.net/ncaab/yearly/baylor/1953.shtml | https://texashistory.unt.edu/ark:/67531/metapth230929/m1/7/ | https://gofrogs.com/sports/mens-basketball/schedule/1952-53
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099535`

### 354. CONDITIONAL-DISCREPANCY-RICE-1952-53-007-CBBG-0099537-GAME_DATE

- Category: conditional_discrepancy
- Matchup: baylor vs rice
- Dates: source 1952-12-29; canonical 1953-01-13
- Field: game_date
- Source value: `1952-12-29`
- Canonical value: `1953-01-13`
- Evidence: baylor 1953-01-13: 1953-01-13
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0099535
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099537`

### 355. CONDITIONAL-DISCREPANCY-RICE-1952-53-007-CBBG-0099537-SCORE

- Category: conditional_discrepancy
- Matchup: baylor vs rice
- Dates: source 1952-12-29; canonical 1953-01-13
- Field: score
- Source value: `56-65`
- Canonical value: `63-75`
- Evidence: baylor 1953-01-13: 63-75
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0099535
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099537`

### 356. CONDITIONAL-DISCREPANCY-RICE-1952-53-007-CBBG-0099537-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: baylor vs rice
- Dates: source 1952-12-29; canonical 1953-01-13
- Field: site_type
- Source value: `NEUTRAL`
- Canonical value: `TEAM_A_HOME`
- Evidence: baylor 1953-01-13: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0099535
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099537`

### 357. CONDITIONAL-DISCREPANCY-RICE-1952-53-007-CBBG-0099542-GAME_DATE

- Category: conditional_discrepancy
- Matchup: baylor vs rice
- Dates: source 1952-12-29; canonical 1953-02-17
- Field: game_date
- Source value: `1952-12-29`
- Canonical value: `1953-02-17`
- Evidence: baylor 1953-02-17: 1953-02-17
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0099535
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099542`

### 358. CONDITIONAL-DISCREPANCY-RICE-1952-53-007-CBBG-0099542-SCORE

- Category: conditional_discrepancy
- Matchup: baylor vs rice
- Dates: source 1952-12-29; canonical 1953-02-17
- Field: score
- Source value: `56-65`
- Canonical value: `54-66`
- Evidence: baylor 1953-02-17: 54-66
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0099535
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099542`

### 359. CONDITIONAL-DISCREPANCY-RICE-1952-53-007-CBBG-0099542-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: baylor vs rice
- Dates: source 1952-12-29; canonical 1953-02-17
- Field: site_type
- Source value: `NEUTRAL`
- Canonical value: `TEAM_B_HOME`
- Evidence: baylor 1953-02-17: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0099535
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099542`

### 360. DISCREPANCY-RICE-1952-53-018-SCORE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1953-02-17
- Field: score
- Source value: `54-65`
- Canonical value: `54-66`
- Evidence: baylor 1953-02-17: 54-66
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice p160 gives Rice 65–54 Feb17; Baylor p97 dates Rice 66–54 Feb17 Houston. Both dated, no contemporary tie-break.

0021 convergence: Both date Feb17 Rice victory at Houston; Rice points 65 vs 66 remain disputed. No independent score evidence beyond prior institutional comparison. Propose unresolved.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=38 | https://baylorbears.com/documents/download/2016/11/8/_bay_m_baskbl_2016_17_misc_non_event__1617-ma-section05.pdf#page=39

### 361. DISCREPANCY-RICE-1953-54-009-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1953-12-29
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: smu 1953-12-29: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Exact Rice official opponent series: 1953-12-29, W 80-79, explicitly Home Houston, TX. Rice fact book p117 confirms exact tournament edition; Houston, physical facility unspecified. Stronger target-specific host evidence; competing reciprocal NEUTRAL retained, no inference from city. Preserve reciprocal NEUTRAL assertion; recommend Rice host classification with accepted Autry Court evidence, not merely same-city inference.

### 362. DISCREPANCY-RICE-1953-54-010-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1953-12-30
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: texas 1953-12-30: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Exact Rice official opponent series: 1953-12-30, W 65-58, explicitly Home Houston, TX. Rice fact book p117 confirms exact tournament edition; Houston, physical facility unspecified. Stronger target-specific host evidence; competing reciprocal NEUTRAL retained, no inference from city. Preserve reciprocal NEUTRAL assertion; recommend Rice host classification with accepted Autry Court evidence, not merely same-city inference.

### 363. DISCREPANCY-RICE-1953-54-024-GAME_TYPE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1954-03-05
- Field: game_type
- Source value: `CONFERENCE_TOURNAMENT`
- Canonical value: `POSTSEASON`
- Evidence: texas 1954-03-05: POSTSEASON
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice literal Southwest Conference Playoffs annotation and frozen contemporary Thresher/AP or contemporary newspaper accounts establish conference playoff rather than generic POSTSEASON. Preserve exact accepted site and date evidence.

### 364. DISCREPANCY-RICE-1953-54-025-GAME_TYPE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1954-03-08
- Field: game_type
- Source value: `CONFERENCE_TOURNAMENT`
- Canonical value: `POSTSEASON`
- Evidence: texas 1954-03-08: POSTSEASON
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice literal Southwest Conference Playoffs annotation and frozen contemporary Thresher/AP or contemporary newspaper accounts establish conference playoff rather than generic POSTSEASON. Preserve exact accepted site and date evidence.

### 365. DISCREPANCY-RICE-1954-55-008-SITE_TYPE

- Category: discrepancy
- Matchup: arkansas vs rice
- Date: 1954-12-27
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `NEUTRAL`
- Evidence: arkansas 1954-12-27: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice in-season tournament results explicitly identify this edition at Autry Court, Rice home facility; exact opponent/date/result match in chronological results. Campus-host evidence, not city inference. Preserve reciprocal NEUTRAL assertion; recommend Rice host classification with accepted Autry Court evidence, not merely same-city inference.

### 366. DISCREPANCY-RICE-1954-55-009-SITE_TYPE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1954-12-28
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `NEUTRAL`
- Evidence: baylor 1954-12-28: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice in-season tournament results explicitly identify this edition at Autry Court, Rice home facility; exact opponent/date/result match in chronological results. Campus-host evidence, not city inference. Preserve reciprocal NEUTRAL assertion; recommend Rice host classification with accepted Autry Court evidence, not merely same-city inference.

### 367. DISCREPANCY-RICE-1955-56-010-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1955-12-29
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: texas 1955-12-29: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Exact Rice official opponent series: 1955-12-29, W 80-72, explicitly Home Houston, TX. Rice fact book p117 confirms exact tournament edition; explicitly Autry Court. Stronger target-specific host evidence; competing reciprocal NEUTRAL retained, no inference from city. Preserve reciprocal NEUTRAL assertion; recommend Rice host classification with accepted Autry Court evidence, not merely same-city inference.

### 368. DISCREPANCY-RICE-1955-56-021-SCORE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1956-02-14
- Field: score
- Source value: `58-65`
- Canonical value: `58-68`
- Evidence: baylor 1956-02-14: 58-68
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Rice p160 explicitly gives Rice 68–58 Feb14 at home, matching Baylor p97 dated Feb14 Houston 58–68. Current frozen 65–58 contradicted by older cross-institution agreement; recommend canonical score.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=38 | https://baylorbears.com/documents/download/2016/11/8/_bay_m_baskbl_2016_17_misc_non_event__1617-ma-section05.pdf#page=39

### 369. DISCREPANCY-RICE-1956-57-004-SITE_TYPE

- Category: discrepancy
- Matchup: auburn vs rice
- Date: 1956-12-08
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: auburn 1956-12-08: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice explicit road marker and official series Away Auburn AL; secondary schedule identifies Auburn Sports Arena, corroborating away claim. Auburn neutral marker retained.
Evidence locators: https://riceowls.com/sports/mbball/opponent-history/auburn-university/467 | https://www.sports-reference.com/cbb/schools/rice/men/1957-schedule.html
Exact existing registered identity VEN-000017 / auburn-sports-arena; Auburn's accepted primary-home chronology covers 1956-12-08 (1948–1968). Rice explicit road notation and official series Away Auburn AL plus secondary building evidence support the proposed existing identity; competing Auburn neutral assertion is retained.

### 370. DISCREPANCY-RICE-1956-57-010-GAME_DATE

- Category: discrepancy
- Matchup: baylor vs rice
- Dates: source 1956-12-27; canonical 1956-12-26
- Field: game_date
- Source value: `1956-12-27`
- Canonical value: `1956-12-26`
- Evidence: baylor 1956-12-26: 1956-12-26
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Baylor 2016–17 tournament-specific page image explicitly dates Rice 71–55 on Dec 26, then Texas Dec 27, Navy Dec 28. Rice series dates Rice game Dec 27. Prefer internally sequenced tournament record provisionally; site classification remains separate.

0018 convergence: Supersedes 0016 recommendation. Contemporary Dec28 1956 Texas City Sun p2 United Press dispatch from Houston reports Rice's 71–55 opening-round win and schedules Baylor and Rice's next games for Dec28. This corroborates Dec27 as recorded by Rice's dated opponent series and secondary SWC schedule, rather than Dec26 in Baylor historical tournament table. Preserve conflicting Baylor assertion. No inference of venue/HAN change.
Evidence locators: https://riceowls.com/sports/mbball/opponent-history/baylor/271 | https://baylorbears.com/documents/download/2016/11/8/_bay_m_baskbl_2016_17_misc_non_event__1617-ma-section05.pdf#page=52 | https://texashistory.unt.edu/ark:/67531/metapth1836829/m1/2/ | https://riceowls.com/sports/mbball/opponent-history/19-baylor/271 | https://www.sports-reference.com/cbb/conferences/swc/men/1957-schedule.html

### 371. DISCREPANCY-RICE-1956-57-010-SITE_TYPE

- Category: discrepancy
- Matchup: baylor vs rice
- Dates: source 1956-12-27; canonical 1956-12-26
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `NEUTRAL`
- Evidence: baylor 1956-12-26: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice in-season tournament results explicitly identify this edition at Autry Court, Rice home facility; exact opponent/date/result match in chronological results. Campus-host evidence, not city inference. Rice official schedule corroborates exact date/score. Baylor package places identical scores on Dec 26, not Dec 27; preserve date difference and neutral assertion; Rice schedule and tournament table agree Dec 27. Preserve reciprocal NEUTRAL assertion; recommend Rice host classification with accepted Autry Court evidence, not merely same-city inference.

### 372. DISCREPANCY-RICE-1956-57-011-SITE_TYPE

- Category: discrepancy
- Matchup: arkansas vs rice
- Date: 1956-12-28
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `NEUTRAL`
- Evidence: arkansas 1956-12-28: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice in-season tournament results explicitly identify this edition at Autry Court, Rice home facility; exact opponent/date/result match in chronological results. Campus-host evidence, not city inference. Rice official schedule corroborates exact date/score. Preserve reciprocal NEUTRAL assertion; recommend Rice host classification with accepted Autry Court evidence, not merely same-city inference.

### 373. DISCREPANCY-RICE-1956-57-013-SCORE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Date: 1957-01-03
- Field: score
- Source value: `55-39`
- Canonical value: `53-39`
- Evidence: texas-a-m 1957-01-03: 53-39
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Rice 2006–07 p160 image explicitly records Jan3 Rice 53–39 over Texas A&M at College Station, matching canonical reciprocal 53–39. Frozen Rice 55–39 conflicts; prefer older cross-institution agreement.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=38

### 374. DISCREPANCY-RICE-1957-58-003-SCORE

- Category: discrepancy
- Matchup: lsu vs rice
- Date: 1957-12-09
- Field: score
- Source value: `56-87`
- Canonical value: `56-81`
- Evidence: lsu 1957-12-09: 56-81
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Rice p160 gives Rice 87–56 Dec9 at home; LSU 2012–13 gives Rice 81–56 in December at Rice, repeated by Winsipedia. No independent contemporary tie-break.

0021 convergence: Dec10 1957 Ada Evening News p6 contemporary college scoreboard explicitly gives Rice 81, Louisiana State 56 (OCR transcribes Louisiana imperfectly but both numbers clear). LSU 2021–22 series extracted p92 agrees 81–56 Dec9, as do secondary schedules. Rice current official schedule gives 87–56; recommend canonical based on independent contemporary result, not source count. LSU PDF screenshot failed; no image inspection claimed.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=38 | https://static.lsusports.net/assets/docs/mb/pdf/13guide.pdf#page=160 | https://www.winsipedia.com/cbb/games/lsu/vs/rice | https://gateway.okhistory.org/ark:/67531/metadc2112180/m1/6/ | https://static.lsusports.net/assets/docs/mb/pdf/22guide.pdf#page=92 | https://riceowls.com/sports/mens-basketball/schedule/1957-58 | https://www.sports-reference.com/cbb/schools/rice/men/1958-schedule.html

### 375. DISCREPANCY-RICE-1957-58-006-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs st-john-s
- Date: 1957-12-21
- Field: site_type
- Source value: `NEUTRAL`
- Canonical value: `TEAM_B_HOME`
- Evidence: st-john-s 1957-12-21: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice explicit neutral marker and St John's accepted HOME MSG compete; secondary sources classify St John's HOME. MSG was not inherently neutral or home; event-specific host evidence needed.

0024 convergence: Contemporary newspaper report explicitly places Rice–St John's in the opening game of a Madison Square Garden doubleheader, with Manhattan–Memphis State second. It confirms event configuration but does not explicitly classify St John's as host or neutral participant. Rice literal neutral versus St John's accepted HOME and secondary AWAY remain genuine. Recommend unresolved H/A/N, preserving the shared physical venue and New York locality; no geography inference. PDF screenshot failed; extracted text reviewed.
Evidence locators: https://redstormsports.com/sports/mens-basketball/opponent-history/rice-university/162 | https://www.sports-reference.com/cbb/schools/st-johns-ny/men/1958-schedule.html | https://newspapers.swco.ttu.edu/server/api/core/bitstreams/e564d2d3-bf92-499f-8b95-36248a583293/content#page=8

### 376. DISCREPANCY-RICE-1957-58-007-SITE_TYPE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1957-12-26
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `NEUTRAL`
- Evidence: baylor 1957-12-26: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice in-season tournament results explicitly identify this edition at Autry Court, Rice home facility; exact opponent/date/result match in chronological results. Campus-host evidence, not city inference. Rice official schedule corroborates exact date/score. Preserve reciprocal NEUTRAL assertion; recommend Rice host classification with accepted Autry Court evidence, not merely same-city inference.

### 377. DISCREPANCY-RICE-1957-58-008-SITE_TYPE

- Category: discrepancy
- Matchup: arkansas vs rice
- Date: 1957-12-27
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `NEUTRAL`
- Evidence: arkansas 1957-12-27: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice in-season tournament results explicitly identify this edition at Autry Court, Rice home facility; exact opponent/date/result match in chronological results. Campus-host evidence, not city inference. Rice official schedule corroborates exact date/score. Preserve reciprocal NEUTRAL assertion; recommend Rice host classification with accepted Autry Court evidence, not merely same-city inference.

### 378. DISCREPANCY-RICE-1957-58-009-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs tcu
- Date: 1957-12-28
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: tcu 1957-12-28: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice in-season tournament results explicitly identify this edition at Autry Court, Rice home facility; exact opponent/date/result match in chronological results. Campus-host evidence, not city inference. Rice official schedule corroborates exact date/score. Preserve reciprocal NEUTRAL assertion; recommend Rice host classification with accepted Autry Court evidence, not merely same-city inference.

### 379. DISCREPANCY-RICE-1958-59-008-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1958-12-26
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: texas 1958-12-26: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Exact Rice official opponent series: 1958-12-26, W 62-43, explicitly Home Houston, TX. Rice fact book p117 confirms exact tournament edition; explicitly Autry Court. Stronger target-specific host evidence; competing reciprocal NEUTRAL retained, no inference from city. Preserve reciprocal NEUTRAL assertion; recommend Rice host classification with accepted Autry Court evidence, not merely same-city inference.

### 380. DISCREPANCY-RICE-1958-59-016-SCORE

- Category: discrepancy
- Matchup: rice vs texas-tech
- Date: 1959-02-03
- Field: score
- Source value: `52-61`
- Canonical value: `61-72`
- Evidence: texas-tech 1959-02-03: 61-72
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Rice 2006–07 p160 image explicitly records Feb3 Texas Tech 72–61 over Rice, matching canonical reciprocal 72–61. Frozen 61–52 conflicts; prefer older cross-institution agreement.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=38

### 381. DISCREPANCY-RICE-1959-60-008-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1959-12-28
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: texas 1959-12-28: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Exact Rice official opponent series: 1959-12-28, L 53-79, explicitly Home Houston, TX. Rice fact book p117 confirms exact tournament edition; explicitly Autry Court. Stronger target-specific host evidence; competing reciprocal NEUTRAL retained, no inference from city. Preserve reciprocal NEUTRAL assertion; recommend Rice host classification with accepted Autry Court evidence, not merely same-city inference.

### 382. DISCREPANCY-RICE-1959-60-009-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs tcu
- Date: 1959-12-29
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: tcu 1959-12-29: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice in-season tournament results explicitly identify this edition at Autry Court, Rice home facility; exact opponent/date/result match in chronological results. Campus-host evidence, not city inference. Rice official text schedule explicitly labels Home. Preserve reciprocal NEUTRAL assertion; recommend Rice host classification with accepted Autry Court evidence, not merely same-city inference.

### 383. DISCREPANCY-RICE-1959-60-012-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1960-01-09
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: texas 1960-01-09: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice official text schedule explicitly labels Away Austin, TX, Jan 9 1960 L 50-52, confirming original explicit at Texas. Preserve conflicting Texas reciprocal. Prefer the explicit additional institutional host/locale evidence over conflicting reciprocal schedule notation; competing literal assertions and venue records retained.

### 384. DISCREPANCY-RICE-1959-60-017-SCORE

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1960-02-09
- Field: score
- Source value: `58-75`
- Canonical value: `52-66`
- Evidence: smu 1960-02-09: 52-66
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Rice 2006–07 p160 repeats SMU 75–58 on Feb9 and Feb16, while SMU almanac explicitly distinguishes Feb9 SMU 66–52 at Dallas and Feb16 75–58 at Houston; secondary dated series agrees. Prefer canonical Feb9 score; preserve distinct Feb16 game and home/away obligations.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=38 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/smumustangs.com/documents/2019/3/18/2016_17SMU_MBB_Almanac.pdf?timestamp=20190318015757#page=98 | https://www.mcubed.net/ncaab/series/rice/smu.shtml

### 385. DISCREPANCY-RICE-1960-61-010-GAME_DATE

- Category: discrepancy
- Matchup: baylor vs rice
- Dates: source 1961-01-03; canonical 1961-01-04
- Field: game_date
- Source value: `1961-01-03`
- Canonical value: `1961-01-04`
- Evidence: baylor 1961-01-04: 1961-01-04
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice series dates 70–59 Jan 3 Houston; Baylor 2016–17 year-by-year text gives Jan 4 for same game. Both precise institutional assertions, no contemporary tie-break.

0022 convergence: Jan3 versus Jan4 for 70–59 Houston game survives precise institutional comparisons. No primary discriminator; recommend unresolved date.
Evidence locators: https://riceowls.com/sports/mbball/opponent-history/baylor/271 | https://baylorbears.com/documents/download/2016/11/8/_bay_m_baskbl_2016_17_misc_non_event__1617-ma-section05.pdf

### 386. DISCREPANCY-RICE-1960-61-021-SCORE

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1961-02-24
- Field: score
- Source value: `64-63`
- Canonical value: `64-62`
- Evidence: smu 1961-02-24: 64-62
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice 2006–07 p161 and secondary series give Rice 64–63; SMU dated almanac gives Rice 64–62 Feb24. No contemporary tie-break.

0020 convergence (controls over earlier transcription where explicitly corrected): Existing Rice older dated series and secondary series give 64–63, while reciprocal dated SMU series gives 64–62. One-point conflict survives bounded institutional comparison; no source of greater probative weight established. Recommend unresolved.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=39 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/smumustangs.com/documents/2019/3/18/2016_17SMU_MBB_Almanac.pdf?timestamp=20190318015757#page=98 | https://www.mcubed.net/ncaab/series/rice/smu.shtml

### 387. DISCREPANCY-RICE-1960-61-022-OVERTIME_PERIODS

- Category: discrepancy
- Matchup: rice vs texas-tech
- Date: 1961-02-27
- Field: overtime_periods
- Source value: `1`
- Canonical value: `0`
- Evidence: texas-tech 1961-02-27: 0
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice's literal Wot marker explicitly records overtime for this date/score. The exact reciprocal row TTRAW-00834 contains no affirmative regulation-only statement; its structured zero does not outweigh positive overtime notation.

### 388. DISCREPANCY-RICE-1961-62-021-OVERTIME_PERIODS

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1962-02-24
- Field: overtime_periods
- Source value: `1`
- Canonical value: `0`
- Evidence: baylor 1962-02-24: 0
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice's literal Wot marker explicitly records overtime for this date/score. The exact reciprocal row BAYRAW-01084 contains no affirmative regulation-only statement; its structured zero does not outweigh positive overtime notation.

### 389. DISCREPANCY-RICE-1962-63-002-SCORE

- Category: discrepancy
- Matchup: rice vs tennessee
- Date: 1962-12-03
- Field: score
- Source value: `52-72`
- Canonical value: `52-75`
- Evidence: tennessee 1962-12-03: 52-75
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Tennessee official opponent history gives Tennessee 75–52 on Dec 3 in Knoxville; Sports Reference and mcubed concur. Prefer canonical provisionally over frozen 72–52.
Evidence locators: https://utsports.com/sports/mens-basketball/opponent-history/rice-university/170 | https://www.sports-reference.com/cbb/schools/tennessee/men/1963-schedule.html | https://mcubed.net/ncaab/series/tn/rice.shtml

### 390. IDENTITY-RICE-1962-63-007

- Category: identity
- Matchup: rice vs florida
- Dates: source 1962-12-26; canonical 1962-12-27
- Field: game_identity
- Source value: `date=1962-12-26; score=57-67`
- Canonical value: `CBBG-0018410`
- Evidence: CBBG-0018410 1962-1963 1962-12-27 66-57 sources=florida
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0018410`
- Basis: Only pair-season game in both ledgers, both neutral, 57-67 versus 57-66 and one-day date discrepancy.

### 391. CONDITIONAL-DISCREPANCY-RICE-1962-63-007-CBBG-0018410-GAME_DATE

- Category: discrepancy
- Matchup: florida vs rice
- Dates: source 1962-12-26; canonical 1962-12-27
- Field: game_date
- Source value: `1962-12-26`
- Canonical value: `1962-12-27`
- Evidence: florida 1962-12-27: 1962-12-27
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Florida official opponent history and season schedule date Florida 66–57 Dec 27; earlier checkpoint 0012 independently recorded the same score and Jacksonville Gator Bowl context. Prefer canonical date provisionally in conjunction with prior score recommendation; preserve frozen Dec 26 and neutral locality obligation.
Evidence locators: https://floridagators.com/sports/mens-basketball/opponent-history/rice-university/402 | https://floridagators.com/sports/mens-basketball/schedule/1962-63
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0018410`

### 392. CONDITIONAL-DISCREPANCY-RICE-1962-63-007-CBBG-0018410-SCORE

- Category: discrepancy
- Matchup: florida vs rice
- Dates: source 1962-12-26; canonical 1962-12-27
- Field: score
- Source value: `67-57`
- Canonical value: `66-57`
- Evidence: florida 1962-12-27: 66-57
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Florida official schedule and opponent history give Florida 66–57 on Dec 27 in Jacksonville Gator Bowl tournament; mcubed concurs. Sports Reference agrees score but disagrees date and site. Prefer canonical score provisionally; preserve Dec 26/27 and neutral Jacksonville obligations separately.
Evidence locators: https://floridagators.com/sports/mens-basketball/schedule/1962-63 | https://floridagators.com/sports/mens-basketball/opponent-history/rice-university/402 | https://mcubed.net/ncaab/series/fla/rice.shtml | https://www.sports-reference.com/cbb/schools/florida/men/1963-schedule.html
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0018410`

### 393. DISCREPANCY-RICE-1962-63-022-GAME_DATE

- Category: discrepancy
- Matchup: rice vs tcu
- Dates: source 1963-03-01; canonical 1963-03-02
- Field: game_date
- Source value: `1963-03-01`
- Canonical value: `1963-03-02`
- Evidence: tcu 1963-03-02: 1963-03-02
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice and TCU official histories agree Rice 83–76 in Fort Worth but date March 1 and March 2 respectively. No independent date tie-break.

0022 convergence: Fresh public comparison confirms Rice official series and both Sports Reference team schedules give March1, while TCU official series and mcubed give March2. Two pages from a shared dataset do not count as separate evidence. No deciding contemporaneous report surfaced. Recommend unresolved date.
Evidence locators: https://riceowls.com/sports/mbball/opponent-history/tcu/317 | https://gofrogs.com/sports/mbball/opponent-history/rice/54 | https://riceowls.com/sports/mbball/opponent-history/24-tcu/317 | https://www.sports-reference.com/cbb/schools/rice/men/1963-schedule.html | https://www.sports-reference.com/cbb/schools/texas-christian/men/1963-schedule.html | https://mcubed.net/ncaab/yearly/rice/1963.shtml

### 394. DISCREPANCY-RICE-1963-64-012-SCORE

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1964-01-11
- Field: score
- Source value: `72-92`
- Canonical value: `76-92`
- Evidence: smu 1964-01-11: 76-92
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice official series gives SMU 92–72, canonical 92–76 corroborated by mcubed. No independent contemporary resolution.

0019 convergence: Rice 2007 p151 image explicitly gives SMU 92–72 Jan11; reciprocal 92–76 and mcubed conflict. Older Rice guide confirms consistency within institution, not independent resolution. Recommend unresolved.
Evidence locators: https://riceowls.com/sports/mbball/opponent-history/4-smu/312 | https://mcubed.net/ncaab/yearly/rice/1964.shtml | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__records-07mbb.pdf?timestamp=20180717013649#page=39

### 395. DISCREPANCY-RICE-1964-65-005-SITE_TYPE

- Category: discrepancy
- Matchup: auburn vs rice
- Date: 1964-12-17
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `NEUTRAL`
- Evidence: auburn 1964-12-17: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice official opponent history exact HOME Houston plus Houston official tournament history identifies Rice Gym for 1964-65 Bluebonnet Classic; campus-host evidence outweighs generic opponent neutral flag.
Evidence locators: https://riceowls.com/sports/mbball/opponent-history/auburn-university/467

### 396. DISCREPANCY-RICE-1964-65-008-GAME_DATE

- Category: discrepancy
- Matchup: florida-state vs rice
- Dates: source 1964-12-29; canonical 1964-12-30
- Field: game_date
- Source value: `1964-12-29`
- Canonical value: `1964-12-30`
- Evidence: florida-state 1964-12-30: 1964-12-30
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Florida State 2024 game notes p3 page image explicitly dates Florida State 81–56 Dec 30, with LSU tournament-specific chronology independently placing LSU–Rice Dec 29. Secondary tournament sequence agrees; prefer Dec 30, paired with LSU Dec 29, neutral Oklahoma City unchanged.
Evidence locators: https://seminoles.com/documents/download/2024/11/8/Rice_Note_Package.pdf#page=3 | https://static.lsusports.net/assets/docs/mb/pdf/21guide.pdf#page=96 | https://riceowls.com/sports/mens-basketball/opponent-history/florida-state-university/316 | https://mcubed.net/ncaab/yearly/rice/1965.shtml

### 397. DISCREPANCY-RICE-1964-65-009-GAME_DATE

- Category: discrepancy
- Matchup: lsu vs rice
- Dates: source 1964-12-30; canonical 1964-12-29
- Field: game_date
- Source value: `1964-12-30`
- Canonical value: `1964-12-29`
- Evidence: lsu 1964-12-29: 1964-12-29
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: LSU 2020–21 record book printed p94 page image gives Dec 28 Xavier, Dec 29 Rice 79–63, Dec 30 Creighton. Florida State institutional series dates its Rice game Dec 30. Prefer canonical Dec 29 as coupled sequence; neutral Oklahoma City preserved.
Evidence locators: https://static.lsusports.net/assets/docs/mb/pdf/21guide.pdf#page=96 | https://seminoles.com/documents/download/2024/11/8/Rice_Note_Package.pdf#page=3 | https://mcubed.net/ncaab/yearly/rice/1965.shtml

### 398. DISCREPANCY-RICE-1964-65-012-SCORE

- Category: discrepancy
- Matchup: arkansas vs rice
- Date: 1965-01-12
- Field: score
- Source value: `79-62`
- Canonical value: `79-61`
- Evidence: arkansas 1965-01-12: 79-61
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice institutional series gives Arkansas 79–62, mcubed agrees; canonical 79–61 is corroborated by Hogstats. No contemporary tie-break.

0019 convergence: Rice 2007 p151 image gives Arkansas 79–62 Jan12; reciprocal 79–61 and HogStats remain conflicting. No contemporary tie-break. Recommend unresolved.
Evidence locators: https://riceowls.com/sports/mbball/opponent-history/arkansas/408 | https://mcubed.net/ncaab/yearly/rice/1965.shtml | https://hogstats.com/schedule.php?season=1964-65 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__records-07mbb.pdf?timestamp=20180717013649#page=39

### 399. DISCREPANCY-RICE-1965-66-002-SITE_TYPE

- Category: discrepancy
- Matchup: alabama vs rice
- Date: 1965-12-04
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: alabama 1965-12-04: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice explicit at Alabama affirmative AWAY; reciprocal site UNKNOWN, no contradiction.

### 400. DISCREPANCY-RICE-1965-66-014-SCORE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1966-02-01
- Field: score
- Source value: `88-79`
- Canonical value: `88-76`
- Evidence: baylor 1966-02-01: 88-76
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice institutional series gives Baylor 88–79 and mcubed concurs; canonical 88–76 corroborated by Sports Reference. No contemporary resolution.

0019 convergence: Rice 2007 p151 image gives Baylor 88–79 Feb1, agreeing with current Rice series; reciprocal 88–76 supported by Sports Reference. No contemporary tie-break. Recommend unresolved.
Evidence locators: https://riceowls.com/sports/mbball/opponent-history/baylor-university/271 | https://mcubed.net/ncaab/yearly/rice/1966.shtml | https://www.sports-reference.com/cbb/schools/baylor/men/1966-schedule.html | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__records-07mbb.pdf?timestamp=20180717013649#page=39

### 401. DISCREPANCY-RICE-1965-66-019-SCORE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1966-02-18
- Field: score
- Source value: `70-82`
- Canonical value: `70-89`
- Evidence: baylor 1966-02-18: 70-89
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Frozen Rice 82–70 agrees with mcubed; reciprocal Rice 89–70 agrees with Sports Reference. No independent contemporary evidence obtained in bounded pass.

0019 convergence: Rice 2007 p151 image gives Rice 82–70 Feb18; reciprocal Rice 89–70 supported by Sports Reference. No independent contemporary evidence distinguishes seven-point discrepancy. Recommend unresolved.
Evidence locators: https://mcubed.net/ncaab/yearly/rice/1966.shtml | https://www.sports-reference.com/cbb/schools/baylor/men/1966-schedule.html | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__records-07mbb.pdf?timestamp=20180717013649#page=39

### 402. DISCREPANCY-RICE-1967-68-007-GAME_DATE

- Category: discrepancy
- Matchup: davidson vs rice
- Dates: source 1967-12-19; canonical 1967-12-18
- Field: game_date
- Source value: `1967-12-19`
- Canonical value: `1967-12-18`
- Evidence: davidson 1967-12-18: 1967-12-18
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Davidson 2021 guide p123 image gives Dec 18 Rice 90–68 then Dec 19 Temple. Rice official series dates Dec 19; secondary Rice season has Miami Dec 18 then Davidson Dec 19. Competing tournament sequences need bracket-level adjudication; no automatic preference.

0022 convergence: Fresh Rice official schedule explicitly places Miami Dec18 and Davidson Dec19 in Charlotte; Davidson schedule evidence in checkpoint 0016 has Rice Dec18 and Temple Dec19. Secondary series split along those chronologies. Cannot select a date without adjudicating tournament pairings. Recommend unresolved date with tournament sequence obligation retained.
Evidence locators: https://davidsonwildcats.com/documents/download/2021/11/12/Records.pdf#page=41 | https://riceowls.com/sports/mbball/opponent-history/davidson/569 | https://mcubed.net/ncaab/yearly/rice/1968.shtml | https://riceowls.com/sports/mens-basketball/schedule/1967-68 | https://www.sports-reference.com/cbb/schools/davidson/men/1968-schedule.html

### 403. DISCREPANCY-RICE-1967-68-007-SITE_TYPE

- Category: discrepancy
- Matchup: davidson vs rice
- Dates: source 1967-12-19; canonical 1967-12-18
- Field: site_type
- Source value: `NEUTRAL`
- Canonical value: `TEAM_A_HOME`
- Evidence: davidson 1967-12-18: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice exact series Neutral Charlotte and literal Charlotte Invitational; secondary Davidson schedule also N at Charlotte Coliseum. Prefer neutral while preserving date conflict and exact reciprocal venue for later reconciliation.
Evidence locators: https://riceowls.com/sports/mbball/opponent-history/davidson/569 | https://www.sports-reference.com/cbb/schools/davidson/men/1968-schedule.html?cf=1992

### 404. DISCREPANCY-RICE-1968-69-013-SITE_TYPE

- Category: discrepancy
- Matchup: georgia-tech vs rice
- Date: 1969-01-23
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: georgia-tech 1969-01-23: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Rice official series explicitly says HOME Houston; Georgia Tech explicit h and accepted Alexander Memorial Coliseum, secondary schedules favor Atlanta. Genuine institutional site conflict; no independent contemporary report established.

0024 convergence: Jan24 1969 Abilene Reporter-News p14 AP dispatch datelined Atlanta expressly reports Georgia Tech's 75–56 victory Thursday night, matching Jan23. Georgia Tech reciprocal literal h and secondary schedule with Alexander Memorial Coliseum establish supported host, against Rice's conflicting Houston home-default. Recommend Rice AWAY, Atlanta GA; existing venue identity and relationship require exact verification. Contemporary article read as archive text.
Evidence locators: https://riceowls.com/sports/mbball/opponent-history/georgia-tech/246 | https://www.sports-reference.com/cbb/schools/rice/men/1969-schedule.html | https://texashistory.unt.edu/ark:/67531/metapth1776628/m1/14/ | https://www.sports-reference.com/cbb/schools/georgia-tech/men/1969-schedule.html

### 405. DISCREPANCY-RICE-1968-69-015-SCORE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1969-02-05
- Field: score
- Source value: `76-71`
- Canonical value: `76-70`
- Evidence: texas 1969-02-05: 76-70
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice institutional series gives 76–71; canonical 76–70 corroborated by mcubed. No contemporary tie-break; retain conflict.

0019 convergence: Rice 2007 p151 image gives Rice 76–71 Feb5; canonical 76–70 corroborated by mcubed. Older Rice guide repeats Rice assertion but does not break institutional conflict. Recommend unresolved.
Evidence locators: https://riceowls.com/sports/mbball/opponent-history/4-texas/318 | https://mcubed.net/ncaab/yearly/tx/1969.shtml | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__records-07mbb.pdf?timestamp=20180717013649#page=39

### 406. DISCREPANCY-RICE-1968-69-018-SCORE

- Category: discrepancy
- Matchup: dayton vs rice
- Date: 1969-02-13
- Field: score
- Source value: `73-55`
- Canonical value: `58-55`
- Evidence: dayton 1969-02-13: 58-55
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Dayton media guide series and season tables give 58–55 at Autry Gym; secondary tables agree. Rice frozen 73–55 conflicts. Provisional preference for canonical; PDF extracted text inspected, screenshot retrieval failed.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/udayton.sidearmsports.com/documents/2024/11/4/25_Media_Guide.pdf#page=52 | https://www.sports-reference.com/cbb/schools/dayton/men/1969-schedule.html | https://mcubed.net/ncaab/yearly/dayton/1969.shtml

### 407. IDENTITY-RICE-1970-71-014

- Category: identity
- Matchup: rice vs texas-a-m
- Dates: source 1971-01-19; canonical 1971-01-26;1971-02-13
- Field: game_identity
- Source value: `date=1971-01-19; score=73-74`
- Canonical value: `CBBG-0066419;CBBG-0066422`
- Evidence: CBBG-0066419 1970-1971 1971-01-26 73-74 sources=texas-a-m; CBBG-0066422 1970-1971 1971-02-13 73-71 sources=texas-a-m
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0066419`
- Basis: Unique unoccupied candidate with identical oriented score, corroborated by one literal reciprocal source row and one Rice assertion in the pair-season. Date/site disagreements remain separate Gate 1 dispositions.

### 408. CONDITIONAL-DISCREPANCY-RICE-1970-71-014-CBBG-0066419-GAME_DATE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1971-01-19; canonical 1971-01-26
- Field: game_date
- Source value: `1971-01-19`
- Canonical value: `1971-01-26`
- Evidence: texas-a-m 1971-01-26: 1971-01-26
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Rice official schedule and opponent history date A&M loss 73–74 Jan 19; secondary season dates it Jan 26 and SMU win Jan 19. Apparent transposition, but no contemporary or separately inspected reciprocal institutional dates in this tranche. Preserve both paired dates.

0018 convergence: Rice Jan19 A&M claim conflicts with SMU independently dated Jan19 Rice win. Secondary SWC schedule explicitly gives A&M 74–73 Jan26, consistent with paired transposition. Recommend Jan26 provisionally as coupled correction; no separately dated A&M primary record obtained. Do not treat A&M date as independently confirmed by SMU.
Evidence locators: https://riceowls.com/sports/mens-basketball/schedule/1970-71 | https://riceowls.com/sports/mbball/opponent-history/12-texas-am/319 | https://mcubed.net/ncaab/yearly/rice/1971.shtml | https://smumustangs.com/documents/download/2026/10/27/057-134_Results_26x-2026-27_Layout_1-Web.pdf#page=20 | https://www.sports-reference.com/cbb/conferences/swc/men/1971-schedule.html | https://mcubed.net/ncaab/yearly/txam/1971.shtml
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0066419`

### 409. CONDITIONAL-DISCREPANCY-RICE-1970-71-014-CBBG-0066422-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1971-01-19; canonical 1971-02-13
- Field: game_date
- Source value: `1971-01-19`
- Canonical value: `1971-02-13`
- Evidence: texas-a-m 1971-02-13: 1971-02-13
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0066419
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0066422`

### 410. CONDITIONAL-DISCREPANCY-RICE-1970-71-014-CBBG-0066422-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1971-01-19; canonical 1971-02-13
- Field: score
- Source value: `73-74`
- Canonical value: `73-71`
- Evidence: texas-a-m 1971-02-13: 73-71
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0066419
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0066422`

### 411. CONDITIONAL-DISCREPANCY-RICE-1970-71-014-CBBG-0066422-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1971-01-19; canonical 1971-02-13
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m 1971-02-13: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0066419
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0066422`

### 412. CONDITIONAL-DISCREPANCY-RICE-1970-71-014-CBBG-0066422-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1971-01-19; canonical 1971-02-13
- Field: result_winner_team_key
- Source value: `texas-a-m`
- Canonical value: `rice`
- Evidence: texas-a-m 1971-02-13: rice
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0066419
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0066422`

### 413. IDENTITY-RICE-1970-71-015

- Category: identity
- Matchup: rice vs smu
- Dates: source 1971-01-26; canonical 1971-01-19;1971-02-23
- Field: game_identity
- Source value: `date=1971-01-26; score=78-67`
- Canonical value: `CBBG-0145790;CBBG-0145791`
- Evidence: CBBG-0145790 1970-1971 1971-01-19 78-67 sources=smu; CBBG-0145791 1970-1971 1971-02-23 87-95 sources=smu
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0145790`
- Basis: Unique unoccupied candidate with identical oriented score, corroborated by one literal reciprocal source row and one Rice assertion in the pair-season. Date/site disagreements remain separate Gate 1 dispositions.

### 414. CONDITIONAL-DISCREPANCY-RICE-1970-71-015-CBBG-0145790-GAME_DATE

- Category: discrepancy
- Matchup: rice vs smu
- Dates: source 1971-01-26; canonical 1971-01-19
- Field: game_date
- Source value: `1971-01-26`
- Canonical value: `1971-01-19`
- Evidence: smu 1971-01-19: 1971-01-19
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Rice official SMU series dates Rice 78–67 Jan 26; secondary dates Jan 19. Coupled to A&M Jan 19/26 contradiction; no independently verified contemporary resolution.

0018 convergence: New SMU 2026–27 season results p20 extracted table gives J19 at Rice L 67–78 and J26 at TCU L 85–93. Specific alternate opponent Jan26 independently excludes Rice date for this game. SWC secondary schedule agrees. Recommend Jan19; paired with A&M Jan26. PDF screenshot attempted but unavailable; extracted table and exact scores checked.
Evidence locators: https://riceowls.com/sports/mbball/opponent-history/smu/312 | https://riceowls.com/sports/mens-basketball/schedule/1970-71 | https://mcubed.net/ncaab/yearly/rice/1971.shtml | https://smumustangs.com/documents/download/2026/10/27/057-134_Results_26x-2026-27_Layout_1-Web.pdf#page=20 | https://www.sports-reference.com/cbb/conferences/swc/men/1971-schedule.html
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0145790`

### 415. CONDITIONAL-DISCREPANCY-RICE-1970-71-015-CBBG-0145791-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs smu
- Dates: source 1971-01-26; canonical 1971-02-23
- Field: game_date
- Source value: `1971-01-26`
- Canonical value: `1971-02-23`
- Evidence: smu 1971-02-23: 1971-02-23
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0145790
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0145791`

### 416. CONDITIONAL-DISCREPANCY-RICE-1970-71-015-CBBG-0145791-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs smu
- Dates: source 1971-01-26; canonical 1971-02-23
- Field: score
- Source value: `78-67`
- Canonical value: `87-95`
- Evidence: smu 1971-02-23: 87-95
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0145790
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0145791`

### 417. CONDITIONAL-DISCREPANCY-RICE-1970-71-015-CBBG-0145791-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: rice vs smu
- Dates: source 1971-01-26; canonical 1971-02-23
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: smu 1971-02-23: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0145790
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0145791`

### 418. CONDITIONAL-DISCREPANCY-RICE-1970-71-015-CBBG-0145791-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: rice vs smu
- Dates: source 1971-01-26; canonical 1971-02-23
- Field: result_winner_team_key
- Source value: `rice`
- Canonical value: `smu`
- Evidence: smu 1971-02-23: smu
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0145790
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0145791`

### 419. DISCREPANCY-RICE-1971-72-009-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs vanderbilt
- Date: 1971-12-30
- Field: site_type
- Source value: `NEUTRAL`
- Canonical value: `TEAM_B_HOME`
- Evidence: vanderbilt 1971-12-30: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice official series exact neutral Norfolk and literal Old Dominion Classic, secondary bilateral agrees. Frozen Memorial Gymnasium Nashville inherited from conflicting reciprocal and incompatible with Norfolk. Recommend neutral plus explicit later venue/locality patch review; do not infer Norfolk building.
Evidence locators: https://riceowls.com/sports/mbball/opponent-history/vanderbilt/396 | https://www.mcubed.net/ncaab/series/rice/vandy.shtml

### 420. DISCREPANCY-RICE-1971-72-014-SCORE

- Category: discrepancy
- Matchup: rice vs texas-tech
- Date: 1972-01-22
- Field: score
- Source value: `87-89`
- Canonical value: `85-89`
- Evidence: texas-tech 1972-01-22: 85-89
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Rice series lists 87–89; secondary sources split (mcubed 87–89, IN CC 85–89). Reciprocal canonical 85–89 remains competing evidence. No independent contemporary resolution.

0019 convergence: Rice 2007 records p152 image gives Texas Tech 89–85 Jan22, matching reciprocal canonical and IN CC; newer Rice series and mcubed give 89–87. Older cross-institution agreement supports 85 rather than 87.
Evidence locators: https://riceowls.com/sports/mbball/opponent-history/texas-tech/325 | https://mcubed.net/ncaab/yearly/rice/1972.shtml | https://inccstats.com/basketball/1971-72/team_pages/rice.html | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__records-07mbb.pdf?timestamp=20180717013649#page=40

### 421. DISCREPANCY-RICE-1971-72-022-SCORE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1972-02-19
- Field: score
- Source value: `79-77`
- Canonical value: `79-72`
- Evidence: baylor 1972-02-19: 79-72
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Rice institutional series gives Baylor 79–77, consistent with Freeze; Baylor reciprocal gives 79–72 and Sports Reference repeats the latter. Distinct competing scores remain, seek contemporary box/report.

0019 convergence: Rice 2007 records printed p152 image explicitly gives Baylor 79–72 Feb19, matching the reciprocal canonical score and Sports Reference. Current Rice series and mcubed give 79–77; older cross-institution agreement is stronger than mere secondary counts.
Evidence locators: https://riceowls.com/sports/mbball/opponent-history/baylor/271 | https://www.sports-reference.com/cbb/schools/baylor/men/1972-schedule.html | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__records-07mbb.pdf?timestamp=20180717013649#page=40 | https://riceowls.com/sports/mbball/opponent-history/19-baylor/271

### 422. DISCREPANCY-RICE-1971-72-026-SCORE

- Category: discrepancy
- Matchup: arkansas vs rice
- Date: 1972-03-04
- Field: score
- Source value: `113-103`
- Canonical value: `113-108`
- Evidence: arkansas 1972-03-04: 113-108
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Frozen Arkansas 113–103 conflicts with reciprocal 113–108; mcubed and IN CC support 113–108, but no independent institutional or contemporary adjudication in this pass.

0019 convergence: Contemporary March 6 1972 Chanute Tribune p4 newspaper archive indexed college results explicitly give Arkansas 113 Rice 108, matching reciprocal and secondary scores. Rice 2007 p152 and current Rice history give 113–103. Contemporary report preferred; OCR search extract only, no newspaper image inspection claimed.
Evidence locators: https://mcubed.net/ncaab/yearly/rice/1972.shtml | https://inccstats.com/basketball/1971-72/team_pages/rice.html | https://newspaperarchive.com/chanute-tribune-mar-06-1972-p-4/ | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__records-07mbb.pdf?timestamp=20180717013649#page=40 | https://riceowls.com/sports/mbball/opponent-history/arkansas/408 | https://www.hogstats.com/seriesresults.php?opponent=Rice

### 423. DISCREPANCY-RICE-1973-74-019-SCORE

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1974-02-02
- Field: score
- Source value: `72-69`
- Canonical value: `73-69`
- Evidence: smu 1974-02-02: 73-69
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice official opponent series and secondary SMU season table agree Rice 72–69; mcubed also gives 72–69. Prefer source provisionally; no contemporary box verified. Preserve reciprocal 73–69.
Evidence locators: https://riceowls.com/sports/mbball/opponent-history/smu/312 | https://www.sports-reference.com/cbb/schools/southern-methodist/men/1974-schedule.html | https://mcubed.net/ncaab/yearly/rice/1974.shtml

### 424. DISCREPANCY-RICE-1973-74-023-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1974-02-16
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas 1974-02-16: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice 2007 exact score explicitly marks Rice-h (PDF p39); 2026–27 chronological unmarked in demonstrated notation season and exact named series Houston corroborate. Supersede prior reciprocal classification; retain prior venue and site assertion in evidence and exact parent. Prefer the explicit additional institutional host/locale evidence over conflicting reciprocal schedule notation; competing literal assertions and venue records retained.

### 425. DISCREPANCY-RICE-1975-76-016-SCORE

- Category: discrepancy
- Matchup: rice vs tcu
- Date: 1976-01-19
- Field: score
- Source value: `85-103`
- Canonical value: `87-103`
- Evidence: tcu 1976-01-19: 87-103
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: TCU official series and contemporary Rice archival clipping agree TCU 103–87; Fort Worth. Rice frozen 85 is contradicted. Preserve literal assertion.
Evidence locators: https://gofrogs.com/sports/mbball/opponent-history/rice/54 | https://texashistory.unt.edu/ark:/67531/metapth1507529/m1/146/

### 426. DISCREPANCY-RICE-1975-76-019-SCORE

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1976-01-28
- Field: score
- Source value: `67-85`
- Canonical value: `67-90`
- Evidence: smu 1976-01-28: 67-90
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice institutional series and SMU secondary season table agree SMU 85–67; mcubed corroborates. Prefer frozen score provisionally; reciprocal 90–67 preserved.
Evidence locators: https://riceowls.com/sports/mbball/opponent-history/smu/312 | https://www.sports-reference.com/cbb/schools/southern-methodist/men/1976-schedule.html | https://mcubed.net/ncaab/yearly/smu/1976.shtml

### 427. DISCREPANCY-RICE-1975-76-021-SCORE

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1976-02-03
- Field: score
- Source value: `71-91`
- Canonical value: `71-108`
- Evidence: smu 1976-02-03: 71-108
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice institutional series and SMU secondary season table agree SMU 91–71; mcubed corroborates. Prefer frozen score provisionally; reciprocal 108–71 preserved.
Evidence locators: https://riceowls.com/sports/mbball/opponent-history/smu/312 | https://www.sports-reference.com/cbb/schools/southern-methodist/men/1976-schedule.html | https://mcubed.net/ncaab/yearly/smu/1976.shtml

### 428. DISCREPANCY-RICE-1976-77-010-SITE_TYPE

- Category: discrepancy
- Matchup: duke vs rice
- Date: 1976-12-30
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: duke 1976-12-30: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Duke exact institutional schedule explicitly neutral Holiday Doubleheader Raleigh, secondary bilateral agrees. Rice at notation contradicted by specific event evidence. Preserve raw at marker; exact venue conflicting Reynolds Coliseum vs Raleigh Memorial Auditorium requires separate verification before map.
Evidence locators: https://goduke.com/sports/mens-basketball/schedule/text/1976-77 | https://mcubed.net/ncaab/series/duke/rice.shtml | https://www.sports-reference.com/cbb/schools/rice/men/1977-schedule.html
Canonical venue retained provisionally: Reynolds Coliseum is the existing exact reciprocal assignment; Duke StatsGeek names Raleigh Coliseum for both Holiday Doubleheader dates and also the Feb16 NC State home game (https://duke.statsgeek.com/mens-basketball/season/?year=1977). Sports Reference assigns Raleigh Memorial Auditorium; competing building claim remains genuine and explicitly disclosed, not independently resolved. Recommend preserving existing registered canonical venue rather than changing the building on inconclusive evidence. Owner review and permanent rehearsal required.

### 429. DISCREPANCY-RICE-1976-77-018-SCORE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1977-01-26
- Field: score
- Source value: `89-76`
- Canonical value: `89-73`
- Evidence: baylor 1977-01-26: 89-73
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Three competing Rice point totals: Freeze 76, current Rice opponent series 67, Baylor reciprocal 73. Sports Reference supports 76, mcubed supports 73. Do not select by vote.

0019 convergence: Rice 2007 p152 image explicitly gives Baylor 89–76 Jan26 and Rice 73–60 Feb1; both Sports Reference team schedules agree 89–76 Jan26. Reciprocal 89–73 and current Rice series 89–67 are competing variants. Prefer older dated Rice season table consistent with frozen value and separately compiled schedule; provisional, not contemporary proof. Do not treat the two Sports Reference pages as independent.
Evidence locators: https://riceowls.com/sports/mbball/opponent-history/baylor/271 | https://www.sports-reference.com/cbb/schools/rice/men/1977-schedule.html | https://mcubed.net/ncaab/yearly/rice/1977.shtml | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__records-07mbb.pdf?timestamp=20180717013649#page=40 | https://www.sports-reference.com/cbb/schools/baylor/men/1977-schedule.html

### 430. DISCREPANCY-RICE-1976-77-020-SCORE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1977-02-01
- Field: score
- Source value: `60-73`
- Canonical value: `60-76`
- Evidence: baylor 1977-02-01: 60-76
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Both Sports Reference season tables support Rice 73–60 against Baylor; frozen score agrees. These tables are not independent sources; provisional recommendation with reciprocal 76–60 retained.
Evidence locators: https://www.sports-reference.com/cbb/schools/rice/men/1977-schedule.html | https://www.sports-reference.com/cbb/schools/baylor/men/1977-schedule.html

### 431. DISCREPANCY-RICE-1976-77-023-SITE_TYPE

- Category: discrepancy
- Matchup: arkansas vs rice
- Date: 1977-02-12
- Field: site_type
- Source value: `NEUTRAL`
- Canonical value: `TEAM_A_HOME`
- Evidence: arkansas 1977-02-12: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Both frozen Rice and reciprocal Arkansas literal rows use vs; Arkansas raw additionally specifies Little Rock, not the usual Fayetteville campus, and contemporary Arkansas student publication schedule confirms Little Rock. Preserve accepted neutral classification on exact event notation, not geography alone; reciprocal structured HOME and conflicting secondary listings remain preserved.
Evidence locators: https://digitalcollections.uark.edu/digital/api/collection/BADTimes/id/6/download#page=4 | https://www.hogstats.com/schedule.php?season=1976-77

### 432. DISCREPANCY-RICE-1977-78-007-GAME_DATE

- Category: discrepancy
- Matchup: oregon-state vs rice
- Dates: source 1977-12-28; canonical 1977-12-27
- Field: game_date
- Source value: `1977-12-28`
- Canonical value: `1977-12-27`
- Evidence: oregon-state 1977-12-27: 1977-12-27
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Oregon State 2023–24 guide p100 page image gives Dec 27 Rice 75–58 neutral Far West Classic, then Dec 29 Villanova. Rice schedule dates Dec 28. Secondary tournament chronology agrees Dec 27 (Sports Reference instead Dec 28). Prefer Oregon State detailed tournament sequence provisionally; preserve Portland neutral context.
Evidence locators: https://osubeavers.com/documents/download/2023/10/18/Full_Guide.pdf#page=100 | https://riceowls.com/sports/mens-basketball/schedule/1977-78 | https://mcubed.net/ncaab/yearly/rice/1978.shtml | https://www.sports-reference.com/cbb/schools/oregon-state/men/1978-schedule.html

### 433. DISCREPANCY-RICE-1977-78-009-SCORE

- Category: discrepancy
- Matchup: oregon vs rice
- Date: 1977-12-30
- Field: score
- Source value: `74-71`
- Canonical value: `77-74`
- Evidence: oregon 1977-12-30: 77-74
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Oregon 2010–11 media guide Far West Classic tournament-specific results explicitly give Oregon 77–74; secondary season tables agree. Rice opponent series gives 74–71. Prefer tournament-specific record provisionally; neutral Portland context retained; PDF page image unavailable, extracted text reviewed.
Evidence locators: https://static.goducks.com/pages/2010-11/mediaguide/2010-11_oregon_mbb_media_guide.pdf#page=94 | https://riceowls.com/sports/mens-basketball/opponent-history/university-of-oregon/304 | https://www.sports-reference.com/cbb/schools/oregon/men/1978-schedule.html

### 434. DISCREPANCY-RICE-1978-79-022-SCORE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1979-02-06
- Field: score
- Source value: `52-94`
- Canonical value: `52-95`
- Evidence: texas 1979-02-06: 52-95
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Rice institutional series agrees with frozen Texas 94–52; canonical Texas 95–52 is corroborated by mcubed. No independent contemporary resolution.

0019 convergence: Rice 2007 p153 image explicitly records Texas 95–52 Feb6, matching canonical and mcubed. Current Rice series gives 94–52. Older cross-institution agreement supports canonical.
Evidence locators: https://riceowls.com/sports/mbball/opponent-history/12-texas/318 | https://mcubed.net/ncaab/series/tx/rice.shtml | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__records-07mbb.pdf?timestamp=20180717013649#page=41

### 435. DISCREPANCY-RICE-1979-80-001-SCORE

- Category: discrepancy
- Matchup: rice vs vanderbilt
- Date: 1979-11-30
- Field: score
- Source value: `75-95`
- Canonical value: `75-94`
- Evidence: vanderbilt 1979-11-30: 75-94
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Rice institutional schedule and opponent history agree 95–75; Vanderbilt official historical season-opener summary gives 94–75, supported by secondary tables. Distinct institutional claims; no contemporary resolution.

0019 convergence: Rice 2007 p153 image gives Vanderbilt 94–75 Nov30; Vanderbilt 2026 season-by-season PDF p35 image confirms 94–75. Newer Rice series gives 95–75. Older cross-institution agreement supports 94–75.
Evidence locators: https://riceowls.com/sports/mens-basketball/schedule/text/1979-80 | https://vucommodores.com/news/2016/11/14/mbb-welcomes-belmont-for-home-opener | https://www.sports-reference.com/cbb/schools/vanderbilt/men/1980-schedule.html | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__records-07mbb.pdf?timestamp=20180717013649#page=41 | https://storage.googleapis.com/vucommodores-prod/2026/06/24/C6UsdkXVNbIDg3G6heQ9JKndl7XLsvfW83Pt6FQl.pdf#page=35

### 436. DISCREPANCY-RICE-1980-81-009-SCORE

- Category: discrepancy
- Matchup: houston vs rice
- Date: 1981-01-03
- Field: score
- Source value: `63-57`
- Canonical value: `62-57`
- Evidence: houston 1981-01-03: 62-57
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice institutional series gives Houston 63–57; Houston reciprocal and mcubed give 62–57. No contemporary corroboration established.

0019 convergence: Rice 2007 records p153 image gives Houston 63–57 on Jan3, matching Freeze; reciprocal Houston 62–57 and mcubed remain contradictory. No contemporaneous tie-break in accumulated evidence. Recommend preserving explicit unresolved discrepancy, not preferring either score solely because of institutional origin.
Evidence locators: https://riceowls.com/sports/mbball/opponent-history/houston/287 | https://mcubed.net/ncaab/series/rice/houston.shtml | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__records-07mbb.pdf?timestamp=20180717013649#page=41

### 437. DISCREPANCY-RICE-1981-82-007-SITE_TYPE

- Category: discrepancy
- Matchup: la-salle vs rice
- Date: 1981-12-19
- Field: site_type
- Source value: `NEUTRAL`
- Canonical value: `UNKNOWN`
- Evidence: la-salle 1981-12-19: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice explicit neutral and Golden Gate Classic San Francisco annotation; reciprocal site UNKNOWN, no contrary claim.

### 438. DISCREPANCY-RICE-1981-82-012-SCORE

- Category: discrepancy
- Matchup: nc-state vs rice
- Date: 1981-12-30
- Field: score
- Source value: `47-71`
- Canonical value: `47-51`
- Evidence: nc-state 1981-12-30: 47-51
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: NC State official opponent history and schedule give Rice 51–47, and the Jan 11 1982 Technician carries a contemporary UPI report explicitly giving 51–47 in the Rainbow Classic final. Rice schedule gives 71–47. PDF extracted text reviewed, page image unavailable. Honolulu neutral context remains unchanged; date evidence from institutional schedules Dec 30, secondary Dec 29 not grounds for new date correction.
Evidence locators: https://gopack.com/sports/mbball/opponent-history/rice/172 | https://gopack.com/sports/mens-basketball/schedule/text/1981-82 | https://ocr.lib.ncsu.edu/ocr/te/technician-v62n44-1982-01-11/technician-v62n44-1982-01-11.pdf#page=9 | https://riceowls.com/sports/mens-basketball/schedule/text/1981-82

### 439. IDENTITY-RICE-1981-82-027

- Category: identity
- Matchup: rice vs arkansas
- Dates: source 1982-02-20; canonical 1982-01-29;1982-02-10
- Field: game_identity
- Source value: `date=1982-02-20; score=65-72`
- Canonical value: `CBBG-0004427;CBBG-0004434`
- Evidence: CBBG-0004427 1981-1982 1982-01-29 60-54 sources=arkansas; CBBG-0004434 1981-1982 1982-02-10 72-65 sources=arkansas
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0004434`
- Basis: Unique unoccupied candidate with identical oriented score, corroborated by one literal reciprocal source row and one Rice assertion in the pair-season. Date/site disagreements remain separate Gate 1 dispositions.

### 440. CONDITIONAL-DISCREPANCY-RICE-1981-82-027-CBBG-0004427-GAME_DATE

- Category: conditional_discrepancy
- Matchup: arkansas vs rice
- Dates: source 1982-02-20; canonical 1982-01-29
- Field: game_date
- Source value: `1982-02-20`
- Canonical value: `1982-01-29`
- Evidence: arkansas 1982-01-29: 1982-01-29
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0004434
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0004427`

### 441. CONDITIONAL-DISCREPANCY-RICE-1981-82-027-CBBG-0004427-SCORE

- Category: conditional_discrepancy
- Matchup: arkansas vs rice
- Dates: source 1982-02-20; canonical 1982-01-29
- Field: score
- Source value: `72-65`
- Canonical value: `60-54`
- Evidence: arkansas 1982-01-29: 60-54
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0004434
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0004427`

### 442. CONDITIONAL-DISCREPANCY-RICE-1981-82-027-CBBG-0004427-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: arkansas vs rice
- Dates: source 1982-02-20; canonical 1982-01-29
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: arkansas 1982-01-29: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0004434
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0004427`

### 443. CONDITIONAL-DISCREPANCY-RICE-1981-82-027-CBBG-0004434-GAME_DATE

- Category: discrepancy
- Matchup: arkansas vs rice
- Dates: source 1982-02-20; canonical 1982-02-10
- Field: game_date
- Source value: `1982-02-20`
- Canonical value: `1982-02-10`
- Evidence: arkansas 1982-02-10: 1982-02-10
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice 2019 series page image gives Feb 20 Rice 65–72 at home; official schedule and both Sports Reference team schedules agree Feb 20; mcubed instead Feb 10. Prefer Feb 20 provisionally; canonical date and original reciprocal evidence preserved.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2019/11/4/Game_Notes01_Arkansas.pdf?timestamp=20191104093149#page=7 | https://riceowls.com/sports/mens-basketball/schedule/text/1981-82 | https://www.sports-reference.com/cbb/schools/arkansas/men/1982-schedule.html | https://mcubed.net/ncaab/yearly/rice/1982.shtml
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0004434`

### 444. DISCREPANCY-RICE-1982-83-011-SCORE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1983-01-05
- Field: score
- Source value: `74-54`
- Canonical value: `75-54`
- Evidence: baylor 1983-01-05: 75-54
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice institutional series confirms Baylor 74–54, while reciprocal gives 75–54. No independent contemporary corroboration established.

0019 convergence: Rice 2007 p153 image agrees Baylor 74–54 Jan5; reciprocal gives 75–54. No contemporary tie-break, minor one-point disagreement remains. Recommend explicitly unresolved rather than presume one institution controls.
Evidence locators: https://riceowls.com/sports/mbball/opponent-history/baylor/271 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__records-07mbb.pdf?timestamp=20180717013649#page=41

### 445. DISCREPANCY-RICE-1982-83-019-SCORE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1983-02-05
- Field: score
- Source value: `48-65`
- Canonical value: `48-54`
- Evidence: baylor 1983-02-05: 48-54
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice institutional series gives Rice 65–48; reciprocal and mcubed give 54–48. No independent contemporary corroboration established.

0019 convergence: Rice 2007 p153 image gives Rice 65–48 Feb5, current Rice series agrees; reciprocal and mcubed give 54–48. Material Rice point difference despite same winner; no contemporary tie-break. Recommend unresolved.
Evidence locators: https://riceowls.com/sports/mbball/opponent-history/baylor/271 | https://mcubed.net/ncaab/series/rice/baylor.shtml | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__records-07mbb.pdf?timestamp=20180717013649#page=41

### 446. DISCREPANCY-RICE-1983-84-009-GAME_DATE

- Category: discrepancy
- Matchup: ole-miss vs rice
- Dates: source 1983-12-30; canonical 1983-12-31
- Field: game_date
- Source value: `1983-12-30`
- Canonical value: `1983-12-31`
- Evidence: ole-miss 1983-12-31: 1983-12-31
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice official opponent series dates Dec 30 60–70 in neutral Chattanooga; Ole Miss secondary schedule and mcubed concur, canonical Dec 31 differs. Prefer frozen date provisionally; no independent contemporary report retrieved.
Evidence locators: https://riceowls.com/sports/mbball/opponent-history/university-of-mississippi/380 | https://www.sports-reference.com/cbb/schools/mississippi/men/1984-schedule.html | https://mcubed.net/ncaab/series/ms/rice.shtml

### 447. DISCREPANCY-RICE-1985-86-017-SCORE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1986-01-22
- Field: score
- Source value: `53-49`
- Canonical value: `55-49`
- Evidence: baylor 1986-01-22: 55-49
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice institutional series and both secondary season records agree Baylor 53–49. Jan. 23 1986 University Daily indexed contemporary report explicitly supports 53–49; PDF text search evidence, not page-image verified in this turn.
Evidence locators: https://riceowls.com/sports/mbball/opponent-history/baylor/271 | https://www.sports-reference.com/cbb/schools/baylor/men/1986-schedule.html | https://lib-dspace1.ttu.edu/bitstream/handle/20.500.12255/190519/UD_1986_01_23.pdf?isAllowed=y&sequence=1#page=4

### 448. DISCREPANCY-RICE-1986-87-002-SCORE

- Category: discrepancy
- Matchup: rice vs stanford
- Date: 1986-11-29
- Field: score
- Source value: `52-77`
- Canonical value: `52-72`
- Evidence: stanford 1986-11-29: 52-72
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Stanford 2009–10 institutional series gives 72–52 neutral; secondary season tables agree. Rice institutional series gives 77–52. Prefer Stanford reciprocal provisionally; PDF extracted text reviewed, page image unavailable; Richmond neutral context unchanged.
Evidence locators: https://stanford_ftp.sidearmsports.com/custompages/old_site/pdf/m-baskbl/0910-mg-section7.pdf#page=22 | https://riceowls.com/sports/mens-basketball/opponent-history/stanford-university/315 | https://www.sports-reference.com/cbb/schools/rice/men/1987-schedule.html

### 449. DISCREPANCY-RICE-1986-87-022-SCORE

- Category: discrepancy
- Matchup: houston vs rice
- Date: 1987-02-07
- Field: score
- Source value: `75-62`
- Canonical value: `76-62`
- Evidence: houston 1987-02-07: 76-62
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice institutional opponent history and two secondary datasets agree Houston 75–62; canonical 76–62 conflicts. Provisional preference for frozen score, not contemporary proof.
Evidence locators: https://riceowls.com/sports/mbball/opponent-history/8-houston/287 | https://www.sports-reference.com/cbb/schools/rice/men/1987-schedule.html | https://mcubed.net/ncaab/yearly/houston/1987.shtml

### 450. DISCREPANCY-RICE-1987-88-008-SCORE

- Category: discrepancy
- Matchup: nevada vs rice
- Date: 1987-12-27
- Field: score
- Source value: `86-73`
- Canonical value: `85-73`
- Evidence: nevada 1987-12-27: 85-73
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice official opponent series and Nevada season table plus mcubed agree Nevada 86–73 in Reno. Provisional preference for frozen score; preserve canonical 85–73 assertion.
Evidence locators: https://riceowls.com/sports/mens-basketball/opponent-history/nevada/429 | https://www.sports-reference.com/cbb/schools/nevada/men/1988-schedule.html | https://mcubed.net/ncaab/yearly/nv/1988.shtml

### 451. DISCREPANCY-RICE-1988-89-023-SCORE

- Category: discrepancy
- Matchup: rice vs tcu
- Date: 1989-02-15
- Field: score
- Source value: `70-67`
- Canonical value: `77-67`
- Evidence: tcu 1989-02-15: 77-67
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Contemporaneous February 17 Rice Thresher explicitly reports Rice 70–67; Rice institutional history agrees. TCU historical reciprocal 77–67 is contradicted by the contemporary report.
Evidence locators: https://texashistory.unt.edu/ark%3A/67531/metapth245714/m1/20/ | https://riceowls.com/sports/mbball/opponent-history/tcu/317

### 452. DISCREPANCY-RICE-1988-89-027-SCORE

- Category: discrepancy
- Matchup: arkansas vs rice
- Date: 1989-03-01
- Field: score
- Source value: `83-73`
- Canonical value: `83-70`
- Evidence: arkansas 1989-03-01: 83-70
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice institutional opponent history gives Arkansas 83–73; canonical 83–70 is corroborated by Sports Reference and Hogstats. No contemporary resolution; retain competing scores.

0019 convergence: Rice 2007 p154 image gives Arkansas 83–73 March1, matching current Rice series; reciprocal, Sports Reference and HogStats give 83–70. No independent contemporary tie-break. Recommend explicit unresolved score.
Evidence locators: https://riceowls.com/sports/mbball/opponent-history/arkansas/408 | https://www.sports-reference.com/cbb/schools/arkansas/men/1989-schedule.html | https://www.hogstats.com/seriesresults.php?opponent=Rice | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__records-07mbb.pdf?timestamp=20180717013649#page=42

### 453. DISCREPANCY-RICE-1989-90-015-SCORE

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1990-01-20
- Field: score
- Source value: `58-55`
- Canonical value: `58-57`
- Evidence: smu 1990-01-20: 58-57
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice opponent history and SMU secondary season table agree Rice 58–55; mcubed also reports 58–55 OT. Prefer frozen score provisionally; OT indication retained as separate evidence, not a new authorized change.
Evidence locators: https://riceowls.com/sports/mbball/opponent-history/smu/312 | https://www.sports-reference.com/cbb/schools/southern-methodist/men/1990-schedule.html | https://mcubed.net/ncaab/series/rice/smu.shtml

### 454. DISCREPANCY-RICE-1989-90-016-SCORE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Date: 1990-01-24
- Field: score
- Source value: `82-84`
- Canonical value: `82-89`
- Evidence: texas-a-m 1990-01-24: 82-89
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Rice archival scrapbook contains contemporary AP and Houston Post reporting Texas A&M 89–82 at G. Rollie White Coliseum, corroborating canonical score; Rice institutional series gives 84–82. Preserve source literal score and venue evidence.
Evidence locators: https://texashistory.unt.edu/ark:/67531/metapth1507519/m1/56/ | https://riceowls.com/sports/mens-basketball/opponent-history/texas-am-university/319

### 455. DISCREPANCY-RICE-1989-90-017-SCORE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1990-01-27
- Field: score
- Source value: `84-97`
- Canonical value: `84-96`
- Evidence: texas 1990-01-27: 84-96
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Texas official dated game center explicitly gives Texas 96–84 at Frank Erwin Center, corroborated by two secondary datasets. Prefer canonical provisionally; frozen 97 retained as literal assertion. Do not rely on current conference label in game center.
Evidence locators: https://texaslonghorns.com/game-center/23967 | https://www.sports-reference.com/cbb/schools/rice/men/1990-schedule.html | https://mcubed.net/ncaab/yearly/rice/1990.shtml

### 456. DISCREPANCY-RICE-1990-91-005-SITE_TYPE

- Category: discrepancy
- Matchup: georgetown vs rice
- Date: 1990-12-08
- Field: site_type
- Source value: `NEUTRAL`
- Canonical value: `TEAM_B_HOME`
- Evidence: georgetown 1990-12-08: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice explicit neutral The Summit vs Georgetown away at Rice and secondary history identifies Summit as Rice host; venue alone does not resolve host classification.

0024 convergence: Contemporary Washington Post Dec9 report confirms Dec8 game at The Summit in Houston, but does not explicitly identify hosting authority. Georgetown official schedule labels away, while Rice explicitly marks neutral. Venue/location are agreed and should remain; recommend unresolved H/A/N rather than treat the city or off-campus arena as dispositive.
Evidence locators: https://hoyabasketball.com/records/1991.htm | https://mcubed.net/ncaab/yearly/rice/1991.shtml | https://www.washingtonpost.com/archive/sports/1990/12/10/mournings-mates-pass-stiff-test/33767c0d-c4da-4f1d-98bf-78d5df55ad21/ | https://guhoyas.com/sports/mens-basketball/schedule/1990-91?grid=true
Owner agreed to the consolidated recovery scope on 2026-12-10. Exact physical venue is already registered as VEN-000210 / the-summit in the frozen onboarding target's venue registry and global venue reference, Houston TX. Patch only independently established physical venue/locality, preserving canonical HOME and the frozen source NEUTRAL assertion as disputed. Do not infer host classification from the building; no new HOME chronology relationship asserted.

### 457. DISCREPANCY-RICE-1990-91-021-SCORE

- Category: discrepancy
- Matchup: houston vs rice
- Date: 1991-02-10
- Field: score
- Source value: `69-70`
- Canonical value: `69-79`
- Evidence: houston 1991-02-10: 69-79
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Rice institutional series and season schedule give February 10 and Rice 70–69; Houston reciprocal gives 79–69, while mcubed gives February 9 and 79–69. Retain linked date/score question and seek contemporary report.

0019 convergence: Rice 2005–06 television history p29 image, Rice 2007 opponent record p136 image and 2007 all-time results p155 image explicitly give Rice 79–69, matching reciprocal and secondary scores. Current Rice series and 2019 notes give 70–69. Recommend 79–69 on older cross-institution agreement; older Rice guides explicitly date Feb10 while secondary datasets give Feb9. Score recommendation does not settle date; preserve date evidence and review any date obligations separately.
Evidence locators: https://riceowls.com/sports/mbball/opponent-history/university-of-houston/287 | https://riceowls.com/sports/mens-basketball/schedule/1990-91 | https://mcubed.net/ncaab/yearly/rice/1991.shtml | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__records-07mbb.pdf?timestamp=20180717013649#page=24 | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__records-07mbb.pdf?timestamp=20180717013649#page=43 | https://riceowls.com/documents/download/2005/10/12/_rice_m_baskbl__0506-mg-5-30Rice.pdf#page=25 | https://riceowls.com/documents/download/2019/11/18/Game_Notes06_Houston.pdf#page=7 | https://inccstats.com/basketball/1990-91/team_pages/rice.html

### 458. DISCREPANCY-RICE-1991-92-030-SCORE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1992-03-05
- Field: score
- Source value: `103-97`
- Canonical value: `107-93`
- Evidence: texas 1992-03-05: 107-93
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice opponent history and earlier institutional series record independently preserve Rice 103–97, supported by secondary reciprocal series; Texas frozen reciprocal 107–93 conflicts. Provisional recommendation, preserve contradictory reciprocal assertion.
Evidence locators: https://riceowls.com/sports/mbball/opponent-history/texas/318 | https://mcubed.net/ncaab/series/tx/rice.shtml

### 459. DISCREPANCY-RICE-1992-93-001-SITE_TYPE

- Category: discrepancy
- Matchup: michigan vs rice
- Date: 1992-12-01
- Field: site_type
- Source value: `NEUTRAL`
- Canonical value: `TEAM_B_HOME`
- Evidence: michigan 1992-12-01: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Rice official exact opponent history explicitly HOME Houston The Summit, Michigan literal at Rice and secondary schedule agree. Preserve competing neutral marker; special home site exact building established.
Evidence locators: https://riceowls.com/sports/mbball/opponent-history/university-of-michigan/496 | https://mcubed.net/ncaab/yearly/rice/1993.shtml

### 460. DISCREPANCY-RICE-1992-93-012-SCORE

- Category: discrepancy
- Matchup: rice vs tcu
- Date: 1993-01-16
- Field: score
- Source value: `84-67`
- Canonical value: `84-65`
- Evidence: tcu 1993-01-16: 84-65
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: TCU dated game center and institutional series support TCU 65, Rice 84; series reports TCU halves 34+31=65. Rice institutional series reports 84–67. Prefer the dated game-center score and preserve competing Rice assertion.
Evidence locators: https://gofrogs.com/game-center/14213 | https://gofrogs.com/sports/mbball/opponent-history/rice/54 | https://riceowls.com/sports/mbball/opponent-history/tcu/317

### 461. DISCREPANCY-RICE-1993-94-002-SCORE

- Category: discrepancy
- Matchup: nevada vs rice
- Date: 1993-11-28
- Field: score
- Source value: `64-74`
- Canonical value: `74-84`
- Evidence: nevada 1993-11-28: 74-84
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice institutional schedule and series both give Rice 74–64, supported by season-level secondary result; Nevada reciprocal 84–74 is contradictory. Preserve competing assertion.
Evidence locators: https://riceowls.com/sports/mens-basketball/schedule/1993-94 | https://riceowls.com/sports/mens-basketball/opponent-history/nevada/429 | https://www.sports-reference.com/cbb/schools/rice/men/1994-schedule.html

### 462. DISCREPANCY-RICE-1994-95-022-GAME_DATE

- Category: discrepancy
- Matchup: rice vs tcu
- Dates: source 1995-02-19; canonical 1995-02-18
- Field: game_date
- Source value: `1995-02-19`
- Canonical value: `1995-02-18`
- Evidence: tcu 1995-02-18: 1995-02-18
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: TCU official schedule and series date Feb18 Rice 74–73; secondary schedules agree. Rice official series gives Feb19, and Rice television history independently within same institution lists Feb19 ESPN2. No contemporaneous broadcast or report retrieved; preserve conflict rather than presume Saturday correct.

0023 convergence: Rechecked Rice official series gives Sunday Feb19, TCU official season schedule gives Saturday Feb18; multiple secondary datasets give Feb18, while Rice television history already recorded Feb19 ESPN2. Targeted AP/newspaper searches did not retrieve contemporary broadcast or report; no independent source decides the contradiction. Recommend explicit unresolved date, preserve Fort Worth site.
Evidence locators: https://gofrogs.com/sports/mens-basketball/schedule/text/1994-95 | https://gofrogs.com/sports/mbball/opponent-history/rice/54 | https://riceowls.com/sports/mbball/opponent-history/tcu/317 | https://www.sports-reference.com/cbb/schools/texas-christian/men/1995-schedule.html | https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2024/11/5/2024-25_MBB_Fact_Book.pdf?timestamp=20250619021933#page=133 | https://www.sports-reference.com/cbb/schools/rice/men/1995-schedule.html | https://inccstats.com/basketball/1994-95/team_pages/rice.html

### 463. DISCREPANCY-RICE-1994-95-026-GAME_DATE

- Category: discrepancy
- Matchup: rice vs texas
- Dates: source 1995-03-05; canonical 1995-03-04
- Field: game_date
- Source value: `1995-03-05`
- Canonical value: `1995-03-04`
- Evidence: texas 1995-03-04: 1995-03-04
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Texas 2022–23 p90 screenshot explicitly dates March4 Texas 108–74 at The Summit in Houston; Texas official season schedule corroborates same date/score, secondary schedules agree date but Sports Reference arena conflicts. Rice official history gives March5 at The Summit. Prefer Texas specific dated venue record provisionally; preserve Summit and home classification, do not import secondary arena.
Evidence locators: https://texaslonghorns.com/documents/download/2022/10/23/UPDATED_2022-23_Texas_Basketball_fact_book.pdf#page=91 | https://texaslonghorns.com/sports/mens-basketball/schedule/1994-95 | https://riceowls.com/sports/mbball/opponent-history/12-texas/318 | https://www.sports-reference.com/cbb/schools/texas/men/1995-schedule.html

### 464. DISCREPANCY-RICE-1997-98-018-SCORE

- Category: discrepancy
- Matchup: rice vs san-diego-state
- Date: 1998-01-24
- Field: score
- Source value: `51-62`
- Canonical value: `59-62`
- Evidence: san-diego-state 1998-01-24: 59-62
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice institutional fact book explicitly gives 51–62, but SDSU reciprocal and secondary season records give 59–62. No independently verified box/report; retain conflict.

0019 convergence: Rice 2005–06 television history p29 image gives SDSU 62–51 Jan24; SDSU 2024 season record extracted p129 explicitly gives 62–59, consistent with secondary schedules. SDSU screenshot request failed. Both institutions record same date and winner but different Rice total. Recommend explicit unresolved score; no contemporary tie-break obtained.
Evidence locators: https://riceowls.com/documents/download/2025/11/11/2025-26_MBB_Fact_Book.pdf#page=97 | https://www.sports-reference.com/cbb/schools/san-diego-state/men/1998-schedule.html | https://riceowls.com/documents/download/2005/10/12/_rice_m_baskbl__0506-mg-5-30Rice.pdf#page=25 | https://storage.googleapis.com/sdsu-prod/2024/06/17/4jVONejCwMkSosTRpS7GzEc5osLcrIsf9miDDdFM.pdf#page=129

### 465. DISCREPANCY-RICE-1997-98-019-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs tcu
- Date: 1998-01-29
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: tcu 1998-01-29: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice official opponent history says AWAY Fort Worth; TCU official schedule and opponent history explicitly say AWAY Houston. Sports Reference lists Daniel-Meyer Coliseum and secondary bilateral results agree with Rice; contemporaneous site confirmation not established, preserve contradiction.

0024 convergence: Rice official dated series explicitly places January 29 in Fort Worth and February 28 in Houston. TCU official schedule and series place both games in Houston. Sports Reference TCU schedule gives January 29 as a home game at Daniel-Meyer Coliseum. Paired evidence and specific compiled venue support Rice AWAY provisionally; targeted contemporary searches did not produce a deciding report. Preserve TCU literal at Rice and require exact venue/relationship validation; do not infer venue merely from host.
Evidence locators: https://riceowls.com/sports/mbball/opponent-history/tcu/317 | https://gofrogs.com/sports/mens-basketball/schedule/text/1997-98 | https://www.sports-reference.com/cbb/schools/texas-christian/men/1998-schedule.html?cf=1992

### 466. DISCREPANCY-RICE-2002-03-004-SITE_TYPE

- Category: discrepancy
- Matchup: byu vs rice
- Date: 2002-11-30
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: byu 2002-11-30: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Contemporaneous BYU Nov 29 2002 pregame explicitly home opener at Marriott Center; exact reciprocal and secondary game records agree. Rice unmarked HOME default is superseded; existing frozen Autry Court assignment cannot stand, require coherent source-site patch.
Evidence locators: https://byucougars.com/news/2002/11/29/game-4-notes-byu-hosts-rice-saturday | https://www.sports-reference.com/cbb/schools/rice/men/2003-schedule.html

### 467. DISCREPANCY-RICE-2004-05-019-SCORE

- Category: discrepancy
- Matchup: rice vs utep
- Date: 2005-02-05
- Field: score
- Source value: `72-73`
- Canonical value: `71-73`
- Evidence: utep 2005-02-05: 71-73
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Rice contemporary recap and UTEP contemporary notes confirm UTEP 73–71 at Autry Court, not 73–72. Preserve literal frozen score; source correction only through Gate 1.
Evidence locators: https://riceowls.com/news/2005/2/6/men_s_basketball_utep_73_rice_71 | https://utepminers.com/news/2005/3/11/UTEP_Basketball_Notes_Versus_Rice

### 468. DISCREPANCY-RICE-2005-06-025-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs ucf
- Date: 2006-02-25
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: ucf 2006-02-25: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Rice contemporaneous season archive and opponent history exact HOME Autry Court; UCF reciprocal at Rice and conference schedule Autry Court agree. Correct frozen road classification, preserve raw at UCF.
Evidence locators: https://riceowls.com/sports/2018/7/17/_m_baskbl_archive_m_baskbl_sched_2005_html | https://riceowls.com/sports/mbball/opponent-history/ucf/332 | https://conferenceusa.com/schedule.aspx?schedule=57

### 469. DISCREPANCY-RICE-2006-07-002-SCORE

- Category: discrepancy
- Matchup: gonzaga vs rice
- Date: 2006-11-14
- Field: score
- Source value: `80-50`
- Canonical value: `88-50`
- Evidence: gonzaga 2006-11-14: 88-50
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Rice contemporary recap and box score (42+46 Gonzaga; 28+22 Rice) and Gonzaga institutional history confirm 88–50, not 80–50. Spokane Arena locality/building evidence preserved; site classification remains separate and must not be inferred from arena alone.
Evidence locators: https://riceowls.com/news/2006/11/15/Gonzaga_88_Rice_50 | https://riceowls.com/news/2006/11/15/Rice_Falls_to_Gonzaga_in_Opening_Round_of_NIT_Season_Tip_Off | https://gozags.com/sports/mens-basketball/opponent-history/rice-university/294

### 470. DISCREPANCY-RICE-2006-07-002-SITE_TYPE

- Category: discrepancy
- Matchup: gonzaga vs rice
- Date: 2006-11-14
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: gonzaga 2006-11-14: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Contemporaneous Rice and Gonzaga reports agree 88-50 at Spokane Arena NIT West Semifinal. Rice at Gonzaga and secondary away classification conflict with Gonzaga accepted NEUTRAL; regional host versus neutral determination must be explicitly verified. Score discrepancy 80 versus 88 independently identified for next tranche.

0024 convergence: Contemporary AP game recap published on Rice's official site Nov15 explicitly calls Spokane Arena a neutral court and distinguishes Gonzaga home-court wins from arena wins. Gonzaga official opponent history independently labels NEUTRAL; regional event announcement identifies Gonzaga as organizer/host of common-site NIT West Region, not proof that the individual game is HOME. Recommend NEUTRAL at Spokane Arena, Spokane WA, preserving literal at Gonzaga and prior score reconciliation. Use registered physical venue identity rather than contemporary sponsor-name inference.
Evidence locators: https://riceowls.com/news/2006/11/15/Gonzaga_88_Rice_50 | https://gozags.com/sports/mens-basketball/opponent-history/rice-university/294 | https://gozags.com/news/2006/11/13/bullodgs_meet_rice_in_nit_season_tip_off | https://riceowls.com/news/2006/11/15/rice_falls_to_gonzaga_in_opening_round_of_nit_season_tip_off | https://gozags.com/news/2006/5/11/gonzaga_to_host_nit_season_tip_off

### 471. DISCREPANCY-RICE-2024-25-010-SCORE

- Category: discrepancy
- Matchup: rice vs texas-state
- Date: 2024-12-08
- Field: score
- Source value: `66-75`
- Canonical value: `66-74`
- Evidence: texas-state 2024-12-08: 66-74
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Both contemporary Rice and Texas State reports, and Texas State official box score, confirm Texas State 75–66 at Strahan Arena. Canonical 74 is erroneous. Preserve reciprocal literal assertion; review any necessary reciprocal normalization under Gate 1.
Evidence locators: https://riceowls.com/news/2024/12/8/mens-basketball-rice-falls-at-texas-state | https://txst.com/news/2024/12/8/mens-basketball-bobcats-clip-owls-to-push-winning-streak-to-five-games.aspx | https://txst.com/sports/mens-basketball/stats/2024-2025/rice/boxscore/10551

### 472. CONDITIONAL-DISCREPANCY-RICE-1923-24-015-CBBG-0003053-SCORE

- Category: conditional_discrepancy
- Matchup: arkansas vs rice
- Date: 1924-02-22
- Field: score
- Source value: `29-22`
- Canonical value: `19-22`
- Evidence: arkansas 1924-02-22: 19-22
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0003054
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0003053`

### 473. CONDITIONAL-DISCREPANCY-RICE-1923-24-015-CBBG-0003053-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: arkansas vs rice
- Date: 1924-02-22
- Field: result_winner_team_key
- Source value: `arkansas`
- Canonical value: `rice`
- Evidence: arkansas 1924-02-22: rice
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0003054
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0003053`

### 474. IDENTITY-RICE-1923-24-015

- Category: identity
- Matchup: rice vs arkansas
- Dates: source 1924-02-22; canonical 1924-02-23;1924-02-22
- Field: game_identity
- Source value: `date=1924-02-22; score=22-29`
- Canonical value: `CBBG-0003054;CBBG-0003053`
- Evidence: Unsafe confident many-to-one target identity collision. Distinct target source rows independently matched CBBG-0003054: rice-1923-24-015: date=1924-02-22, score=22-29, site=SOURCE_PROGRAM_HOME, type=REGULAR_SEASON | rice-1923-24-016: date=1924-02-23, score=30-19, site=SOURCE_PROGRAM_HOME, type=REGULAR_SEASON. Existing canonical fields may be hybridized across these rows; identity must be chosen before field reconciliation. CBBG-0003054 1923-1924 1924-02-23 29-22 sources=arkansas; Eligible existing alternatives: CBBG-0003054 1923-1924 1924-02-23 29-22 sources=arkansas; CBBG-0003053 1923-1924 1924-02-22 19-22 sources=arkansas
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0003054`
- Basis: Rice contemporaneous 1924 Campanile basketball record lists the two Arkansas games in sequence as 22-29 then 30-19, corroborating Rice's frozen order and scores; Arkansas gives the 22-29 loss from Rice perspective on Feb 23 and the win 22-19 on Feb 22. Pair by outcome and score rather than disputed date. Recommend Rice dates and scores separately, preserving reciprocal disagreement. Uncertainty: Date order and second score still disputed; contemporary transcription corroborates Rice order, not independently dated games.

### 475. CONDITIONAL-DISCREPANCY-RICE-1923-24-016-CBBG-0003053-GAME_DATE

- Category: discrepancy
- Matchup: arkansas vs rice
- Dates: source 1924-02-23; canonical 1924-02-22
- Field: game_date
- Source value: `1924-02-23`
- Canonical value: `1924-02-22`
- Evidence: arkansas 1924-02-22: 1924-02-22
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice p156 lists Feb22 Arkansas 29–22, Feb23 Rice 30–19. Arkansas 2024–25 lists Feb22 loss with literal 22–19 and Feb23 win 29–22; HogStats presents Feb22 Rice 22–19. Win appears assigned to opposite date, with conflicting Rice points and contradictory reciprocal score orientation. Preserve provisional identity binding to CBBG-0003053, but challenge before final map; no automatic score/date change.

0023 convergence: Same Campanile sequence as paired Feb22 loss; recommend Rice Feb23 as second game provisionally, on existing win binding CBBG-0003053. Contemporary yearbook transcription establishes order rather than exact dates; no new scan verification. Preserve Arkansas Feb22 date and compare as a coherent two-game pair.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=34 | https://arkansasrazorbacks.com/stats/mbb/2024-25/2024-25_Arkansas_MBB_Media_Guide_Full.pdf#page=176 | https://www.hogstats.com/seriesresults.php?opponent=Rice | https://www.scribd.com/document/955381823/Campanile-1924-Rice | https://github.com/pollackelliott/college-basketball-history/blob/7b0f43ddf7743626e0df10c7f2fe6c598c41f004/transport/rice-stage2-recommendations/identity-working-0003.json
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0003053`

### 476. CONDITIONAL-DISCREPANCY-RICE-1923-24-016-CBBG-0003053-SCORE

- Category: discrepancy
- Matchup: arkansas vs rice
- Dates: source 1924-02-23; canonical 1924-02-22
- Field: score
- Source value: `19-30`
- Canonical value: `19-22`
- Evidence: arkansas 1924-02-22: 19-22
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Rice p156 lists Feb22 Arkansas 29–22, Feb23 Rice 30–19. Arkansas 2024–25 lists Feb22 loss with literal 22–19 and Feb23 win 29–22; HogStats presents Feb22 Rice 22–19. Win appears assigned to opposite date, with conflicting Rice points and contradictory reciprocal score orientation. Preserve provisional identity binding to CBBG-0003053, but challenge before final map; no automatic score/date change.

0023 convergence: Recovered identity 0003 contemporaneous Rice Campanile transcription explicitly gives second Arkansas game 30–19, favoring frozen Rice score over reciprocal 22–19. Exact first 22–29 loss supports pair assignment. Recommend Rice 30–19 provisionally on existing win binding; retain both literal accounts and transcription limitation.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=34 | https://arkansasrazorbacks.com/stats/mbb/2024-25/2024-25_Arkansas_MBB_Media_Guide_Full.pdf#page=176 | https://www.hogstats.com/seriesresults.php?opponent=Rice | https://www.scribd.com/document/955381823/Campanile-1924-Rice | https://github.com/pollackelliott/college-basketball-history/blob/7b0f43ddf7743626e0df10c7f2fe6c598c41f004/transport/rice-stage2-recommendations/identity-working-0003.json
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0003053`

### 477. IDENTITY-RICE-1923-24-016

- Category: identity
- Matchup: rice vs arkansas
- Dates: source 1924-02-23; canonical 1924-02-23;1924-02-22
- Field: game_identity
- Source value: `date=1924-02-23; score=30-19`
- Canonical value: `CBBG-0003054;CBBG-0003053`
- Evidence: Unsafe confident many-to-one target identity collision. Distinct target source rows independently matched CBBG-0003054: rice-1923-24-015: date=1924-02-22, score=22-29, site=SOURCE_PROGRAM_HOME, type=REGULAR_SEASON | rice-1923-24-016: date=1924-02-23, score=30-19, site=SOURCE_PROGRAM_HOME, type=REGULAR_SEASON. Existing canonical fields may be hybridized across these rows; identity must be chosen before field reconciliation. CBBG-0003054 1923-1924 1924-02-23 29-22 sources=arkansas; Eligible existing alternatives: CBBG-0003054 1923-1924 1924-02-23 29-22 sources=arkansas; CBBG-0003053 1923-1924 1924-02-22 19-22 sources=arkansas
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0003053`
- Basis: Coupled two-game assignment: the exact 22-29 loss pairs with CBBG-0003054, leaving the corresponding Rice win with CBBG-0003053. Contemporary Rice 1924 Campanile record supports the second game 30-19; Arkansas reports 22-19 and reversed order. No third game inferred. Uncertainty: Date and score conflicts retained for separate field-level owner review.

### 478. CONDITIONAL-DISCREPANCY-RICE-1931-32-013-CBBG-0003232-GAME_DATE

- Category: conditional_discrepancy
- Matchup: arkansas vs rice
- Dates: source 1932-02-26; canonical 1932-02-29
- Field: game_date
- Source value: `1932-02-26`
- Canonical value: `1932-02-29`
- Evidence: arkansas 1932-02-29: 1932-02-29
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0003231
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0003232`

### 479. CONDITIONAL-DISCREPANCY-RICE-1931-32-013-CBBG-0003232-SCORE

- Category: conditional_discrepancy
- Matchup: arkansas vs rice
- Dates: source 1932-02-26; canonical 1932-02-29
- Field: score
- Source value: `25-23`
- Canonical value: `34-19`
- Evidence: arkansas 1932-02-29: 34-19
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0003231
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0003232`

### 480. IDENTITY-RICE-1931-32-013

- Category: identity
- Matchup: rice vs arkansas
- Dates: source 1932-02-26; canonical 1932-02-27;1932-02-29
- Field: game_identity
- Source value: `date=1932-02-26; score=23-25`
- Canonical value: `CBBG-0003231;CBBG-0003232`
- Evidence: Unsafe confident many-to-one target identity collision. Distinct target source rows independently matched CBBG-0003231: rice-1931-32-013: date=1932-02-26, score=23-25, site=SOURCE_PROGRAM_HOME, type=REGULAR_SEASON | rice-1931-32-014: date=1932-02-27, score=19-34, site=SOURCE_PROGRAM_HOME, type=REGULAR_SEASON. Existing canonical fields may be hybridized across these rows; identity must be chosen before field reconciliation. CBBG-0003231 1931-1932 1932-02-27 25-23 sources=arkansas; Eligible existing alternatives: CBBG-0003231 1931-1932 1932-02-27 25-23 sources=arkansas; CBBG-0003232 1931-1932 1932-02-29 34-19 sources=arkansas
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0003231`
- Basis: Unique unoccupied candidate with identical oriented score, corroborated by one literal reciprocal source row and one Rice assertion in the pair-season. Date/site disagreements remain separate Gate 1 dispositions.

### 481. CONDITIONAL-DISCREPANCY-RICE-1931-32-014-CBBG-0003232-GAME_DATE

- Category: discrepancy
- Matchup: arkansas vs rice
- Dates: source 1932-02-27; canonical 1932-02-29
- Field: game_date
- Source value: `1932-02-27`
- Canonical value: `1932-02-29`
- Evidence: arkansas 1932-02-29: 1932-02-29
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Rice p157 dates Arkansas 34–19 Feb27 at Rice; Arkansas 2024–25 p174 screenshot gives Feb29 same score; secondary agrees Rice date. Preserve paired Feb26/27 vs Feb27/29 conflict. Screenshot controls over inconsistent extracted text.

0023 convergence: Same two-game paired sequence, Rice second date Feb27 versus Arkansas Feb29. Matching result does not prove day. Propose unresolved date jointly; check date collision behavior before exact map.
Evidence locators: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/riceowls.com/documents/2015/4/30/_rice_m_baskbl__0607-mg-section8.pdf?timestamp=20180717013725#page=35 | https://arkansasrazorbacks.com/stats/mbb/2024-25/Section_6_-_Records_Thru_2023-24_Web.pdf#page=46 | https://www.mcubed.net/ncaab/series/ar/rice.shtml
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0003232`

### 482. IDENTITY-RICE-1931-32-014

- Category: identity
- Matchup: rice vs arkansas
- Dates: source 1932-02-27; canonical 1932-02-27;1932-02-29
- Field: game_identity
- Source value: `date=1932-02-27; score=19-34`
- Canonical value: `CBBG-0003231;CBBG-0003232`
- Evidence: Unsafe confident many-to-one target identity collision. Distinct target source rows independently matched CBBG-0003231: rice-1931-32-013: date=1932-02-26, score=23-25, site=SOURCE_PROGRAM_HOME, type=REGULAR_SEASON | rice-1931-32-014: date=1932-02-27, score=19-34, site=SOURCE_PROGRAM_HOME, type=REGULAR_SEASON. Existing canonical fields may be hybridized across these rows; identity must be chosen before field reconciliation. CBBG-0003231 1931-1932 1932-02-27 25-23 sources=arkansas; Eligible existing alternatives: CBBG-0003231 1931-1932 1932-02-27 25-23 sources=arkansas; CBBG-0003232 1931-1932 1932-02-29 34-19 sources=arkansas
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0003232`
- Basis: Unique unoccupied candidate with identical oriented score, corroborated by one literal reciprocal source row and one Rice assertion in the pair-season. Date/site disagreements remain separate Gate 1 dispositions.

### 483. CONDITIONAL-DISCREPANCY-RICE-1927-28-011-CBBG-0102513-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1928-02-24; canonical 1928-02-13
- Field: game_date
- Source value: `1928-02-24`
- Canonical value: `1928-02-13`
- Evidence: tcu 1928-02-13: 1928-02-13
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102514
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102513`

### 484. CONDITIONAL-DISCREPANCY-RICE-1927-28-011-CBBG-0102513-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1928-02-24; canonical 1928-02-13
- Field: score
- Source value: `15-21`
- Canonical value: `21-20`
- Evidence: tcu 1928-02-13: 21-20
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102514
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102513`

### 485. CONDITIONAL-DISCREPANCY-RICE-1927-28-011-CBBG-0102513-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1928-02-24; canonical 1928-02-13
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: tcu 1928-02-13: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102514
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102513`

### 486. CONDITIONAL-DISCREPANCY-RICE-1927-28-011-CBBG-0102513-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1928-02-24; canonical 1928-02-13
- Field: result_winner_team_key
- Source value: `tcu`
- Canonical value: `rice`
- Evidence: tcu 1928-02-13: rice
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102514
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102513`

### 487. IDENTITY-RICE-1927-28-011

- Category: identity
- Matchup: rice vs tcu
- Dates: source 1928-02-24; canonical 1928-02-24;1928-02-13
- Field: game_identity
- Source value: `date=1928-02-24; score=15-21`
- Canonical value: `CBBG-0102514;CBBG-0102513`
- Evidence: Unsafe confident many-to-one target identity collision. Distinct target source rows independently matched CBBG-0102514: rice-1927-28-011: date=1928-02-24, score=15-21, site=OPPONENT_HOME, type=REGULAR_SEASON | rice-1927-28-012: date=1928-02-25, score=15-21, site=OPPONENT_HOME, type=REGULAR_SEASON. Existing canonical fields may be hybridized across these rows; identity must be chosen before field reconciliation. CBBG-0102514 1927-1928 1928-02-24 15-21 sources=tcu; Eligible existing alternatives: CBBG-0102514 1927-1928 1928-02-24 15-21 sources=tcu; CBBG-0102513 1927-1928 1928-02-13 21-20 sources=tcu
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0102514`
- Basis: Exact date and oriented score in both institutional rows; other Rice same-score assertion remains distinct and separately reviewed.

### 488. CONDITIONAL-DISCREPANCY-RICE-1927-28-012-CBBG-0102513-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1928-02-25; canonical 1928-02-13
- Field: game_date
- Source value: `1928-02-25`
- Canonical value: `1928-02-13`
- Evidence: tcu 1928-02-13: 1928-02-13
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was FORCE_NEW
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102513`

### 489. CONDITIONAL-DISCREPANCY-RICE-1927-28-012-CBBG-0102513-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1928-02-25; canonical 1928-02-13
- Field: score
- Source value: `15-21`
- Canonical value: `21-20`
- Evidence: tcu 1928-02-13: 21-20
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was FORCE_NEW
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102513`

### 490. CONDITIONAL-DISCREPANCY-RICE-1927-28-012-CBBG-0102513-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1928-02-25; canonical 1928-02-13
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: tcu 1928-02-13: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was FORCE_NEW
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102513`

### 491. CONDITIONAL-DISCREPANCY-RICE-1927-28-012-CBBG-0102513-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1928-02-25; canonical 1928-02-13
- Field: result_winner_team_key
- Source value: `tcu`
- Canonical value: `rice`
- Evidence: tcu 1928-02-13: rice
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was FORCE_NEW
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102513`

### 492. IDENTITY-RICE-1927-28-012

- Category: identity
- Matchup: rice vs tcu
- Dates: source 1928-02-25; canonical 1928-02-24;1928-02-13
- Field: game_identity
- Source value: `date=1928-02-25; score=15-21`
- Canonical value: `CBBG-0102514;CBBG-0102513`
- Evidence: Unsafe confident many-to-one target identity collision. Distinct target source rows independently matched CBBG-0102514: rice-1927-28-011: date=1928-02-24, score=15-21, site=OPPONENT_HOME, type=REGULAR_SEASON | rice-1927-28-012: date=1928-02-25, score=15-21, site=OPPONENT_HOME, type=REGULAR_SEASON. Existing canonical fields may be hybridized across these rows; identity must be chosen before field reconciliation. CBBG-0102514 1927-1928 1928-02-24 15-21 sources=tcu; Eligible existing alternatives: CBBG-0102514 1927-1928 1928-02-24 15-21 sources=tcu; CBBG-0102513 1927-1928 1928-02-13 21-20 sources=tcu
- Recommended: `REVIEW_REQUIRED`
- Decision: `FORCE_NEW`
- Basis: Rice frozen rows assert separate consecutive Feb 24 and 25 15-21 losses; TCU official 1927-28 schedule and opponent history list only Feb 24, which is already exactly paired. No available canonical identity for Feb 25 without collapsing two accepted frozen rows. Preserve distinct assertion for owner review; not independent proof of second game. Uncertainty: TCU and secondary records omit Feb 25 and secondary Rice schedule gives a different opponent that day. Possible duplicate or mistaken opponent; no authority to remove accepted row.

### 493. CANONICAL-SITE-PATCH-CBBG-0003053

- Category: canonical_site_patch
- Matchup: arkansas vs rice
- Dates: source [unknown]; canonical 1924-02-22
- Field: site_metadata
- Source value: `[no target source row]`
- Canonical value: `{"site_city":"","site_state":"","site_type":"TEAM_B_HOME","venue_id":"","venue_key":""}`
- Evidence: Canonical target-HOME game is preserved only by reciprocal assertion(s) from arkansas; documented target HOME chronology yields 0 candidate physical venue(s): no uniquely covering HOME venue relationship. An explicit owner-reviewed site patch is required rather than a chronology guess. This review applies only if no pending target identity is approved as a match to this canonical game.
- Recommended: `REVIEW_REQUIRED`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because target identity was matched to this canonical game: rice-1923-24-016

### 494. CANONICAL-SITE-PATCH-CBBG-0003054

- Category: canonical_site_patch
- Matchup: arkansas vs rice
- Dates: source [unknown]; canonical 1924-02-23
- Field: site_metadata
- Source value: `[no target source row]`
- Canonical value: `{"site_city":"","site_state":"","site_type":"TEAM_B_HOME","venue_id":"","venue_key":""}`
- Evidence: Canonical target-HOME game is preserved only by reciprocal assertion(s) from arkansas; documented target HOME chronology yields 0 candidate physical venue(s): no uniquely covering HOME venue relationship. An explicit owner-reviewed site patch is required rather than a chronology guess. This review applies only if no pending target identity is approved as a match to this canonical game.
- Recommended: `REVIEW_REQUIRED`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because target identity was matched to this canonical game: rice-1923-24-015

### 495. CANONICAL-SITE-PATCH-CBBG-0003231

- Category: canonical_site_patch
- Matchup: arkansas vs rice
- Dates: source [unknown]; canonical 1932-02-27
- Field: site_metadata
- Source value: `[no target source row]`
- Canonical value: `{"site_city":"","site_state":"","site_type":"TEAM_B_HOME","venue_id":"","venue_key":""}`
- Evidence: Canonical target-HOME game is preserved only by reciprocal assertion(s) from arkansas; documented target HOME chronology yields 0 candidate physical venue(s): no uniquely covering HOME venue relationship. An explicit owner-reviewed site patch is required rather than a chronology guess. This review applies only if no pending target identity is approved as a match to this canonical game.
- Recommended: `REVIEW_REQUIRED`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because target identity was matched to this canonical game: rice-1931-32-013

### 496. CANONICAL-SITE-PATCH-CBBG-0003232

- Category: canonical_site_patch
- Matchup: arkansas vs rice
- Dates: source [unknown]; canonical 1932-02-29
- Field: site_metadata
- Source value: `[no target source row]`
- Canonical value: `{"site_city":"","site_state":"","site_type":"TEAM_B_HOME","venue_id":"","venue_key":""}`
- Evidence: Canonical target-HOME game is preserved only by reciprocal assertion(s) from arkansas; documented target HOME chronology yields 0 candidate physical venue(s): no uniquely covering HOME venue relationship. An explicit owner-reviewed site patch is required rather than a chronology guess. This review applies only if no pending target identity is approved as a match to this canonical game.
- Recommended: `REVIEW_REQUIRED`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because target identity was matched to this canonical game: rice-1931-32-014

### 497. CANONICAL-SITE-PATCH-CBBG-0065549

- Category: canonical_site_patch
- Matchup: rice vs texas-a-m
- Date: [unknown]
- Field: site_metadata
- Source value: `[no target source row]`
- Canonical value: `{"site_city":"","site_state":"","site_type":"TEAM_A_HOME","venue_id":"","venue_key":""}`
- Evidence: Canonical target-HOME game is preserved only by reciprocal assertion(s) from texas-a-m; documented target HOME chronology yields 0 candidate physical venue(s): no uniquely covering HOME venue relationship. An explicit owner-reviewed site patch is required rather than a chronology guess. This review applies only if no pending target identity is approved as a match to this canonical game.
- Recommended: `REVIEW_REQUIRED`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because target identity was matched to this canonical game: rice-1920-21-004

### 498. CANONICAL-SITE-PATCH-CBBG-0065629

- Category: canonical_site_patch
- Matchup: rice vs texas-a-m
- Date: [unknown]
- Field: site_metadata
- Source value: `[no target source row]`
- Canonical value: `{"site_city":"","site_state":"","site_type":"TEAM_A_HOME","venue_id":"","venue_key":""}`
- Evidence: Canonical target-HOME game is preserved only by reciprocal assertion(s) from texas-a-m; documented target HOME chronology yields 0 candidate physical venue(s): no uniquely covering HOME venue relationship. An explicit owner-reviewed site patch is required rather than a chronology guess. This review applies only if no pending target identity is approved as a match to this canonical game.
- Recommended: `REVIEW_REQUIRED`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because target identity was matched to this canonical game: rice-1925-26-006

### 499. CANONICAL-SITE-PATCH-CBBG-0065859

- Category: canonical_site_patch
- Matchup: rice vs texas-a-m
- Date: [unknown]
- Field: site_metadata
- Source value: `[no target source row]`
- Canonical value: `{"site_city":"","site_state":"","site_type":"TEAM_A_HOME","venue_id":"","venue_key":""}`
- Evidence: Canonical target-HOME game is preserved only by reciprocal assertion(s) from texas-a-m; documented target HOME chronology yields 0 candidate physical venue(s): no uniquely covering HOME venue relationship. An explicit owner-reviewed site patch is required rather than a chronology guess. This review applies only if no pending target identity is approved as a match to this canonical game.
- Recommended: `REVIEW_REQUIRED`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because target identity was matched to this canonical game: rice-1940-41-011

### 500. CANONICAL-SITE-PATCH-CBBG-0066046

- Category: canonical_site_patch
- Matchup: rice vs texas-a-m
- Date: [unknown]
- Field: site_metadata
- Source value: `[no target source row]`
- Canonical value: `{"site_city":"","site_state":"","site_type":"TEAM_A_HOME","venue_id":"","venue_key":""}`
- Evidence: Canonical target-HOME game is preserved only by reciprocal assertion(s) from texas-a-m; documented target HOME chronology yields 0 candidate physical venue(s): no uniquely covering HOME venue relationship. An explicit owner-reviewed site patch is required rather than a chronology guess. This review applies only if no pending target identity is approved as a match to this canonical game.
- Recommended: `REVIEW_REQUIRED`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because target identity was matched to this canonical game: rice-1950-51-021

### 501. CANONICAL-SITE-PATCH-CBBG-0099052

- Category: canonical_site_patch
- Matchup: baylor vs rice
- Dates: source [unknown]; canonical 1915-12-31
- Field: site_metadata
- Source value: `[no target source row]`
- Canonical value: `{"site_city":"","site_state":"","site_type":"TEAM_B_HOME","venue_id":"","venue_key":""}`
- Evidence: Canonical target-HOME game is preserved only by reciprocal assertion(s) from baylor; documented target HOME chronology yields 0 candidate physical venue(s): no uniquely covering HOME venue relationship. An explicit owner-reviewed site patch is required rather than a chronology guess. This review applies only if no pending target identity is approved as a match to this canonical game.
- Recommended: `REVIEW_REQUIRED`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because target identity was matched to this canonical game: rice-1915-16-005

### 502. CANONICAL-SITE-PATCH-CBBG-0099053

- Category: canonical_site_patch
- Matchup: baylor vs rice
- Dates: source [unknown]; canonical 1916-01-01
- Field: site_metadata
- Source value: `[no target source row]`
- Canonical value: `{"site_city":"","site_state":"","site_type":"TEAM_B_HOME","venue_id":"","venue_key":""}`
- Evidence: Canonical target-HOME game is preserved only by reciprocal assertion(s) from baylor; documented target HOME chronology yields 0 candidate physical venue(s): no uniquely covering HOME venue relationship. An explicit owner-reviewed site patch is required rather than a chronology guess. This review applies only if no pending target identity is approved as a match to this canonical game.
- Recommended: `REVIEW_REQUIRED`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because target identity was matched to this canonical game: rice-1915-16-006

### 503. CANONICAL-SITE-PATCH-CBBG-0099130

- Category: canonical_site_patch
- Matchup: baylor vs rice
- Dates: source [unknown]; canonical 1922-03-04
- Field: site_metadata
- Source value: `[no target source row]`
- Canonical value: `{"site_city":"","site_state":"","site_type":"TEAM_B_HOME","venue_id":"","venue_key":""}`
- Evidence: Canonical target-HOME game is preserved only by reciprocal assertion(s) from baylor; documented target HOME chronology yields 0 candidate physical venue(s): no uniquely covering HOME venue relationship. An explicit owner-reviewed site patch is required rather than a chronology guess. This review applies only if no pending target identity is approved as a match to this canonical game.
- Recommended: `REVIEW_REQUIRED`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because target identity was matched to this canonical game: rice-1921-22-014

### 504. CANONICAL-SITE-PATCH-CBBG-0102758

- Category: canonical_site_patch
- Matchup: rice vs tcu
- Dates: source [unknown]; canonical 1949-02-11
- Field: site_metadata
- Source value: `[no target source row]`
- Canonical value: `{"site_city":"","site_state":"","site_type":"TEAM_A_HOME","venue_id":"","venue_key":""}`
- Evidence: Canonical target-HOME game is preserved only by reciprocal assertion(s) from tcu; documented target HOME chronology yields 0 candidate physical venue(s): no uniquely covering HOME venue relationship. An explicit owner-reviewed site patch is required rather than a chronology guess. This review applies only if no pending target identity is approved as a match to this canonical game.
- Recommended: `REVIEW_REQUIRED`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because target identity was matched to this canonical game: rice-1948-49-017

### 505. CANONICAL-SITE-PATCH-CBBG-0102769

- Category: canonical_site_patch
- Matchup: rice vs tcu
- Dates: source [unknown]; canonical 1950-01-04
- Field: site_metadata
- Source value: `[no target source row]`
- Canonical value: `{"site_city":"","site_state":"","site_type":"TEAM_A_HOME","venue_id":"","venue_key":""}`
- Evidence: Canonical target-HOME game is preserved only by reciprocal assertion(s) from tcu; documented target HOME chronology yields 0 candidate physical venue(s): no uniquely covering HOME venue relationship. An explicit owner-reviewed site patch is required rather than a chronology guess. This review applies only if no pending target identity is approved as a match to this canonical game.
- Recommended: `REVIEW_REQUIRED`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because target identity was matched to this canonical game: rice-1949-50-012

### 506. ACCOMPLISHMENTS-RICE

- Category: accomplishments
- Matchup: rice
- Date: [unknown]
- Field: program_accomplishments
- Source value: `{"best_finish_key":"ELITE_EIGHT","best_finish_year":"1942","conference_regular_season_championships":"10","conference_tournament_championships":"0","final_four_appearances":"0","national_championships":"0","ncaa_tournament_appearances":"4"}`
- Canonical value: `{"best_finish_key":"ELITE_EIGHT","best_finish_year":1942,"final_four_appearances":0,"national_championships":0,"ncaa_tournament_appearances":4}`
- Evidence: Canonical NCAA fields match; conference titles still require authoritative source verification.
- Recommended: `VERIFY_REFERENCE_VALUES`
- Decision: `VERIFY_REFERENCE_VALUES`
- Basis: Rice 2025–26 Men's Basketball Fact Book printed pp. 53–54 (PDF pp. 54–55), exact first/tied-first conference finishes in 1917–18, 1934–35, 1939–40, 1941–42, 1942–43, 1943–44, 1944–45, 1948–49, 1953–54 and 1969–70: ten SWC regular-season championships including six shared. Printed p. 124 (PDF p. 125) conference postseason history records the 1953–54 two-team SWC tiebreak playoff, not a separate conference tournament title; subsequent tournament runs did not win a title. Official final 2025–26 season report confirms 7–11 American and completed season without conference title. Sports Reference independently reports ten regular-season and zero conference tournament championships. Fact Book printed p. 1 lists four NCAA appearances (1940, 1942, 1954, 1970); accepted frozen NCAA round audit and census canonical fields agree on four appearances, no Final Four or national championship, Elite Eight best finish in 1942 (latest tied best). Preserve baseline values; permanent accomplishment check still required. https://riceowls.com/documents/download/2025/11/11/2025-26_MBB_Fact_Book.pdf#page=54 | https://riceowls.com/documents/download/2025/11/11/2025-26_MBB_Fact_Book.pdf#page=55 | https://riceowls.com/documents/download/2025/11/11/2025-26_MBB_Fact_Book.pdf#page=125 | https://riceowls.com/documents/download/2025/11/11/2025-26_MBB_Fact_Book.pdf#page=2 | https://riceowls.com/news/2026/3/8/mens-basketball-rice-earns-senior-day-victory-over-utsa | https://www.sports-reference.com/cbb/schools/rice/men/ | https://s3.amazonaws.com/fs.ncaa.org/Docs/stats/m_final4/Brackets.pdf

### 507. PUBLICATION-RICE

- Category: publication
- Matchup: rice
- Date: [unknown]
- Field: public_page_enabled
- Source value: `No`
- Canonical value: `Yes`
- Evidence: 2,778 publication-eligible source rows; 2,778 top-level source rows; 51 identity reviews; 199 definite and 242 conditional discrepancies.
- Recommended: `ENABLE_PUBLIC_PAGE`
- Decision: `ENABLE_PUBLIC_PAGE`
- Basis: Recommend enabling the ordinary complete-institutional Rice page for the accepted 2,778-game INCEPTION+ source population through 2025–26, only after exact proposal rehearsal, explicit Owner Gate 1, sealed apply, validated release, exact Preview approval at Owner Gate 2, protected-main merge and independent Production proof. Preserve every unresolved field and disclosed canonical-retention consequence, including four disputed winners; do not imply historical certainty or actual publication approval.
