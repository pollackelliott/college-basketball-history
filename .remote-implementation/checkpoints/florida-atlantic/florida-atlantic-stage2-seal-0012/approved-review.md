# florida-atlantic onboarding review

Generated: 2026-12-21T17:54:40.960087+00:00
Input fingerprint: `64c4e152c94139f457434c8849a647b3999a9bb20b7e9764799f17ba8c918963`
Approved plan: `0d4570550689d7b7b513bc9227f7e5d3cac3ea69fda6f62c70bf884c444283e5`

## Preflight summary

- Source rows: 1,140
- Publication-eligible rows: 1,140
- Top-level rows: 1,001
- Publication-excluded researched rows: 0
- Existing matches: 299
- New canonical games: 838
- Identity reviews: 3
- Safe enrichment fields: 455
- Discrepancies: 15
- Conditional discrepancies: 3
- Canonical-only site reviews: 0
- Affected existing public programs: alabama, arizona, auburn, boston-college, butler, clemson, colorado-state, creighton, davidson, dayton, depaul, duke, duquesne, fairleigh-dickinson, florida, florida-state, fordham, fresno-state, george-mason, georgetown, georgia, hawai-i, illinois, indiana, iowa, iowa-state, kansas, kansas-state, kentucky, loyola-chicago, maryland, memphis, miami, michigan-state, minnesota, mississippi-state, nc-state, nevada, new-mexico, north-carolina, north-texas, northwestern, ohio-state, oklahoma, oklahoma-state, ole-miss, rhode-island, rice, richmond, saint-louis, san-diego-state, seton-hall, smu, st-bonaventure, syracuse, tennessee, texas-a-m, texas-state, texas-tech, tulane, tulsa, uab, uc-davis, ucf, unlv, usc, utep, utsa, vcu, virginia-tech, washington, west-virginia, wichita-state

## Blockers

- None.

## Warnings

- None.

## Non-substantive site-gap provenance

- None.

## Owner decisions

### 1. DISCREPANCY-FAU-0114-SITE_TYPE

- Category: discrepancy
- Matchup: florida-atlantic vs ucf
- Date: 1992-12-08
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: ucf 1992-12-08: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: FAU official 1992-93 schedule and opponent series explicitly Away Orlando, 62-79. UCF source UCF-R-199293-002 literal 'D8 Florida Atlantic W 79-62' lacks at; return UCF-R-199293-021 explicitly 'F6 at Florida Atlantic W 91-80'. UCF opponent-series table conflicting A retained as contrary evidence. FAU and UCF year-by-year contrast plus independent home/away series support UCF home. UCF official arena history confirms old UCF Arena (now The Venue at UCF), 1991-2007; established era-based home assignment, not exact box-score venue proof. Registry VEN-000694 already in FAU portfolio. https://fausports.com/sports/mens-basketball/schedule/text/1992 ; https://fausports.com/sports/mens-basketball/opponent-history/university-of-central-florida/33 ; https://mcubed.net/ncaab/yearly/centfl/1993.shtml ; https://ucfknights.com/facilities/addition-financial-arena

### 2. IDENTITY-FAU-0127

- Category: identity
- Matchup: florida-atlantic vs virginia-tech
- Dates: source 1993-01-19; canonical 1993-01-09
- Field: game_identity
- Source value: `date=1993-01-19; score=55-80`
- Canonical value: `CBBG-0136752`
- Evidence: CBBG-0136752 1992-1993 1993-01-09 55-80 sources=virginia-tech
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0136752`
- Basis: Unique same-season pair and 55-80 score; FAU official series lists only one 1992-93 meeting. https://fausports.com/sports/mbball/opponent-history/virginia-tech/344

### 3. CONDITIONAL-DISCREPANCY-FAU-0127-CBBG-0136752-GAME_DATE

- Category: discrepancy
- Matchup: florida-atlantic vs virginia-tech
- Dates: source 1993-01-19; canonical 1993-01-09
- Field: game_date
- Source value: `1993-01-19`
- Canonical value: `1993-01-09`
- Evidence: virginia-tech 1993-01-09: 1993-01-09
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: FAU official series January 19; reciprocal Virginia Tech January 9. No contemporary tie-breaker established. https://fausports.com/sports/mbball/opponent-history/virginia-tech/344
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0136752`

### 4. IDENTITY-FAU-0157

- Category: identity
- Matchup: florida-atlantic vs iowa-state
- Dates: source 1994-01-26; canonical 1994-01-24
- Field: game_identity
- Source value: `date=1994-01-26; score=54-86`
- Canonical value: `CBBG-0089030`
- Evidence: CBBG-0089030 1993-1994 1994-01-24 54-86 sources=iowa-state
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0089030`
- Basis: Both official series list exactly one 1993-94 meeting, 54-86, Ames; date differs. https://cyclones.com/sports/mens-basketball/opponent-history/florida-atlantic-university/185 ; https://fausports.com/sports/mbball/opponent-history/iowa-state/309

### 5. CONDITIONAL-DISCREPANCY-FAU-0157-CBBG-0089030-GAME_DATE

- Category: discrepancy
- Matchup: florida-atlantic vs iowa-state
- Dates: source 1994-01-26; canonical 1994-01-24
- Field: game_date
- Source value: `1994-01-26`
- Canonical value: `1994-01-24`
- Evidence: iowa-state 1994-01-24: 1994-01-24
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Official Iowa State January 24 versus FAU January 26; no contemporary tie-breaker. https://cyclones.com/sports/mens-basketball/opponent-history/florida-atlantic-university/185 ; https://fausports.com/sports/mbball/opponent-history/iowa-state/309
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0089030`

### 6. DISCREPANCY-FAU-0160-GAME_DATE

- Category: discrepancy
- Matchup: auburn vs florida-atlantic
- Dates: source 1994-02-04; canonical 1994-02-05
- Field: game_date
- Source value: `1994-02-04`
- Canonical value: `1994-02-05`
- Evidence: auburn 1994-02-05: 1994-02-05
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Auburn guide February 5 versus frozen FAU February 4, also printed in 2016-17 prospectus. No contemporary tie-breaker. https://storage.googleapis.com/auburn-prod/2024/05/16/XsvmrdXKX1qxzUm10aBCu4lcYXNwdbGCPKmxJpGJ.pdf#page=109

### 7. DISCREPANCY-FAU-0179-GAME_DATE

- Category: discrepancy
- Matchup: florida-atlantic vs georgetown
- Dates: source 1995-01-18; canonical 1995-01-19
- Field: game_date
- Source value: `1995-01-18`
- Canonical value: `1995-01-19`
- Evidence: georgetown 1995-01-19: 1995-01-19
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Georgetown official schedule January 19 and older FAU prospectus also January 19, same 55-70. https://guhoyas.com/sports/mens-basketball/schedule/1994-95?grid=true ; https://nyc3.digitaloceanspaces.com/sportsarchive-documents/prod/65fbdbf231591/_fau_m_baskbl_2016_17_prospectus__prospectus.pdf#page=21

### 8. DISCREPANCY-FAU-0209-GAME_DATE

- Category: discrepancy
- Matchup: florida-atlantic vs ucf
- Dates: source 1996-01-26; canonical 1996-01-25
- Field: game_date
- Source value: `1996-01-26`
- Canonical value: `1996-01-25`
- Evidence: ucf 1996-01-25: 1996-01-25
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: FAU historical series January 26 versus UCF reciprocal January 25; no decisive contemporary source located. https://fausports.com/documents/download/2022/4/1/2021_22_MBB_Record_Book.pdf#page=13

### 9. DISCREPANCY-FAU-0215-GAME_DATE

- Category: discrepancy
- Matchup: florida-atlantic vs saint-louis
- Dates: source 1996-02-13; canonical 1996-02-12
- Field: game_date
- Source value: `1996-02-13`
- Canonical value: `1996-02-12`
- Evidence: saint-louis 1996-02-12: 1996-02-12
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Saint Louis archived exact box score February 12, 65-55, two regulation halves, Kiel Center. https://saintlouisu_ftp.sidearmsports.com/custompages/MBB/stats/199596Stats.pdf#page=6

### 10. DISCREPANCY-FAU-0247-SCORE

- Category: discrepancy
- Matchup: florida-atlantic vs ucf
- Date: 1997-02-22
- Field: score
- Source value: `81-56`
- Canonical value: `81-66`
- Evidence: ucf 1997-02-22: 81-66
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: FAU 2021-22 record book series table independently agrees with UCF reciprocal 81-66, not frozen 81-56. https://fausports.com/documents/download/2022/4/1/2021_22_MBB_Record_Book.pdf#page=13

### 11. DISCREPANCY-FAU-0353-GAME_DATE

- Category: discrepancy
- Matchup: florida-atlantic vs ucf
- Dates: source 2001-02-03; canonical 2001-02-02
- Field: game_date
- Source value: `2001-02-03`
- Canonical value: `2001-02-02`
- Evidence: ucf 2001-02-02: 2001-02-02
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Contemporary FAU recap dated Saturday February 3, 2001, exact 62-55 home game. https://fausports.com/news/2001/2/3/FAU_Men_s_Basketball_Defeats_UCF_62_55

### 12. DISCREPANCY-FAU-0450-SCORE

- Category: discrepancy
- Matchup: florida vs florida-atlantic
- Date: 2004-11-23
- Field: score
- Source value: `90-47`
- Canonical value: `90-45`
- Evidence: florida 2004-11-23: 90-45
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Contemporary FAU preview and Florida recap both 90-45, Florida archived box totals 45; later FAU digital box and guide 47 conflict. https://fausports.com/news/2004/11/28/Owls_to_Face_Hurricanes ; https://floridagators.com/documents/download/2005/4/15/20041229130000.pdf#page=18

### 13. IDENTITY-FAU-0535

- Category: identity
- Matchup: florida-atlantic vs rhode-island
- Dates: source 2007-11-09; canonical 2007-11-19
- Field: game_identity
- Source value: `date=2007-11-09; score=63-90`
- Canonical value: `CBBG-0196127`
- Evidence: CBBG-0196127 2007-2008 2007-11-19 63-90 sources=rhode-island
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0196127`
- Basis: Unique same-season pair and exact 63-90 score; contemporary FAU season opener November 9, subsequent November 11 preview confirms. https://fausports.com/news/2007/11/9/FAU_Men_s_Basketball_Drops_Opener_at_Rhode_Island

### 14. CONDITIONAL-DISCREPANCY-FAU-0535-CBBG-0196127-GAME_DATE

- Category: discrepancy
- Matchup: florida-atlantic vs rhode-island
- Dates: source 2007-11-09; canonical 2007-11-19
- Field: game_date
- Source value: `2007-11-09`
- Canonical value: `2007-11-19`
- Evidence: rhode-island 2007-11-19: 2007-11-19
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Contemporary FAU exact recap November 9 and November 11 preview confirm Friday opener, not November 19. https://fausports.com/news/2007/11/9/FAU_Men_s_Basketball_Drops_Opener_at_Rhode_Island ; https://fausports.com/news/2007/11/11/FAU_Continues_Northeast_Swing_at_Boston_College
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0196127`

### 15. DISCREPANCY-FAU-0820-GAME_DATE

- Category: discrepancy
- Matchup: florida-atlantic vs hawai-i
- Dates: source 2016-11-15; canonical 2016-11-14
- Field: game_date
- Source value: `2016-11-15`
- Canonical value: `2016-11-14`
- Evidence: hawai-i 2016-11-14: 2016-11-14
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Local Honolulu tipoff November 14 at 11:15 PM HT, FAU eastern listing November 15 4:15 AM; local date controls. https://hawaiiathletics.com/sports/mens-basketball/schedule/2016-2017 ; https://fausports.com/news/2016/11/15/Owls_Drop_Heartbreaker_to_Hawaii_64_63

### 16. DISCREPANCY-FAU-0914-SITE_TYPE

- Category: discrepancy
- Matchup: alabama vs florida-atlantic
- Date: 2019-11-11
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: alabama 2019-11-11: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Alabama official exact box confirms Coleman Coliseum Tuscaloosa, Alabama home, 78-59. https://rolltide.com/sports/mens-basketball/stats/2019-20/florida-atlantic/boxscore/12135

### 17. DISCREPANCY-FAU-1028-SCORE

- Category: discrepancy
- Matchup: florida-atlantic vs utsa
- Date: 2023-02-23
- Field: score
- Source value: `101-66`
- Canonical value: `106-66`
- Evidence: utsa 2023-02-23: 106-66
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: FAU exact official box score 106-66, halves 45+61. https://fausports.com/sports/mens-basketball/stats/2022/utsa/boxscore/20253

### 18. DISCREPANCY-FAU-1114-SITE_TYPE

- Category: discrepancy
- Matchup: florida-atlantic vs george-mason
- Date: 2025-11-25
- Field: site_type
- Source value: `NEUTRAL`
- Canonical value: `TEAM_A_HOME`
- Evidence: george-mason 2025-11-25: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: FAU official series and American conference schedule both neutral Daytona Beach; frozen exact Ocean Center. https://fausports.com/sports/mbball/opponent-history/george-mason-university/83 ; https://theamerican.org/schedule.aspx?schedule=1408

### 19. ACCOMPLISHMENTS-FLORIDA-ATLANTIC

- Category: accomplishments
- Matchup: florida-atlantic
- Date: [unknown]
- Field: program_accomplishments
- Source value: `{"best_finish_key":"FINAL_FOUR","best_finish_year":"2023","conference_regular_season_championships":"2","conference_tournament_championships":"2","final_four_appearances":"1","national_championships":"0","ncaa_tournament_appearances":"3"}`
- Canonical value: `{"best_finish_key":"FINAL_FOUR","best_finish_year":2023,"final_four_appearances":1,"national_championships":0,"ncaa_tournament_appearances":3}`
- Evidence: Canonical NCAA fields match; conference titles still require authoritative source verification.
- Recommended: `VERIFY_REFERENCE_VALUES`
- Decision: `VERIFY_REFERENCE_VALUES`
- Basis: Official FAU championship list confirms regular season 2011 and 2023, tournament 2002 and 2023, NCAA 2002/2023/2024, Final Four 2023. https://fausports.com/sports/2018/5/25/ot-championships-html

### 20. PUBLICATION-FLORIDA-ATLANTIC

- Category: publication
- Matchup: florida-atlantic
- Date: [unknown]
- Field: public_page_enabled
- Source value: `No`
- Canonical value: `Yes`
- Evidence: 1,140 publication-eligible source rows; 1,001 top-level source rows; 3 identity reviews; 12 definite and 3 conditional discrepancies.
- Recommended: `ENABLE_PUBLIC_PAGE`
- Decision: `ENABLE_PUBLIC_PAGE`
- Basis: All 1140 institutional rows preserved, 1001 top-level source rows, 1993-94+ scope, zero blockers. Publication only after both owner gates and independent Production proof.
