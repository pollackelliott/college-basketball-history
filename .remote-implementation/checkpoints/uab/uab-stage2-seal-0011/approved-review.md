# uab onboarding review

Generated: 2026-12-21T06:24:13.682430+00:00
Input fingerprint: `e698103ac947e3547aa3d4d2bc22273a075b8717c378759f619992089eae23b0`
Approved plan: `02b3666eab7636d98e72950ed3ec7101f95e8b4dfc7ea3d919d77114ae77022d`

## Preflight summary

- Source rows: 1,553
- Publication-eligible rows: 1,553
- Top-level rows: 1,553
- Publication-excluded researched rows: 0
- Existing matches: 683
- New canonical games: 868
- Identity reviews: 2
- Safe enrichment fields: 1,393
- Discrepancies: 29
- Conditional discrepancies: 3
- Canonical-only site reviews: 0
- Affected existing public programs: air-force, alabama, arizona, arizona-state, arkansas, auburn, baylor, boston-college, butler, byu, california, cincinnati, clemson, creighton, dayton, depaul, duke, duquesne, florida, florida-state, fresno-state, george-mason, george-washington, georgetown, georgia, hawai-i, houston, illinois, indiana, iowa, iowa-state, kansas, kentucky, la-salle, long-island-university, louisville, lsu, marquette, maryland, memphis, miami, michigan, michigan-state, minnesota, mississippi-state, missouri, nc-state, nebraska, new-mexico, north-carolina, north-texas, notre-dame, ohio-state, oklahoma, oklahoma-state, ole-miss, oregon, penn-state, pittsburgh, providence, purdue, rhode-island, rice, richmond, rutgers, saint-joseph-s, saint-louis, san-diego-state, smu, south-carolina, st-bonaventure, st-john-s, stanford, syracuse, tcu, tennessee, texas, texas-a-m, texas-state, texas-tech, tulane, tulsa, ucf, ucla, uconn, unlv, usc, utep, utsa, vanderbilt, vcu, villanova, virginia, virginia-tech, washington, washington-state, west-virginia, wichita-state, wisconsin, wyoming, xavier

## Blockers

- None.

## Warnings

- None.

## Non-substantive site-gap provenance

- None.

## Owner decisions

### 1. DISCREPANCY-UAB-R0006-OVERTIME_PERIODS

- Category: discrepancy
- Matchup: ole-miss vs uab
- Date: 1978-12-09
- Field: overtime_periods
- Source value: `1`
- Canonical value: `0`
- Evidence: ole-miss 1978-12-09: 0
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Frozen UAB guide explicitly prints OT; reciprocal Ole Miss OMRAW-01366 has zero and no OT annotation. Same final score and date; no decisive independent period evidence. Preserve both.

### 2. DISCREPANCY-UAB-R0009-SCORE

- Category: discrepancy
- Matchup: iowa-state vs uab
- Date: 1978-12-20
- Field: score
- Source value: `67-79`
- Canonical value: `65-79`
- Evidence: iowa-state 1978-12-20: 65-79
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: UAB official schedule and guide 79-67; Iowa State official series 79-65. Same matchup/date/winner; unresolved. https://uabsports.com/sports/mens-basketball/schedule/text/1978-79 ; https://cyclones.com/sports/mens-basketball/opponent-history/university-of-alabama-at-birmingham/336

### 3. DISCREPANCY-UAB-R0011-GAME_DATE

- Category: discrepancy
- Matchup: florida-state vs uab
- Dates: source 1978-12-30; canonical 1978-12-31
- Field: game_date
- Source value: `1978-12-30`
- Canonical value: `1978-12-31`
- Evidence: florida-state 1978-12-31: 1978-12-31
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Frozen UAB and institutional series Dec 30; existing FSU reciprocal and historical box index Dec 31. No decisive contemporary date established. https://uabsports.com/sports/mbball/opponent-history/florida-state/139 ; https://nolefan.org/summary/b1979.html

### 4. DISCREPANCY-UAB-R0029-SITE_TYPE

- Category: discrepancy
- Matchup: ole-miss vs uab
- Date: 1979-12-08
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: ole-miss 1979-12-08: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: UAB guide explicit at Ole Miss and official series Away Oxford; Ole Miss reciprocal guide incorrectly marks away. Established Ole Miss home venue in this era Tad Smith Coliseum, registered VEN-000240 and already in UAB venue portfolio. https://uabsports.com/sports/mbball/opponent-history/ole-miss-exh/94 ; https://uabsports.com/sports/mens-basketball/schedule/1979-80

### 5. DISCREPANCY-UAB-R0118-SITE_TYPE

- Category: discrepancy
- Matchup: uab vs virginia
- Date: 1982-03-18
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: virginia 1982-03-18: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Both Virginia guide UVA-R-1981-034 and UAB official opponent history explicitly neutral NCAA regional at BJCC; hosting and normal arena use do not make this particular event home. Preserve accepted venue/date/score. https://uabsports.com/sports/mbball/opponent-history/virginia/265

### 6. IDENTITY-UAB-R0165

- Category: identity
- Matchup: uab vs smu
- Dates: source 1983-12-28; canonical 1983-12-29
- Field: game_identity
- Source value: `date=1983-12-28; score=63-77`
- Canonical value: `CBBG-0145902`
- Evidence: CBBG-0145902 1983-1984 1983-12-29 79-63 sources=smu
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0145902`
- Basis: Unique same-season meeting, same opponent, winner, UAB 63, and exact Rainbow Classic event. Host Hawaii all-time event results establish Dec 29 SMU 77-63. SMU reciprocal has Dec 29 79-63; this is one game, not two. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/hawaiiathletics.com/documents/2008/12/26/08RC_packet.pdf#page=7

### 7. CONDITIONAL-DISCREPANCY-UAB-R0165-CBBG-0145902-GAME_DATE

- Category: discrepancy
- Matchup: smu vs uab
- Dates: source 1983-12-28; canonical 1983-12-29
- Field: game_date
- Source value: `1983-12-28`
- Canonical value: `1983-12-29`
- Evidence: smu 1983-12-29: 1983-12-29
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Hawaii host event bracket results confirm Dec 29, not UAB guide Dec 28. SMU reciprocal date agrees. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/hawaiiathletics.com/documents/2008/12/26/08RC_packet.pdf#page=7
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0145902`

### 8. CONDITIONAL-DISCREPANCY-UAB-R0165-CBBG-0145902-SCORE

- Category: discrepancy
- Matchup: smu vs uab
- Dates: source 1983-12-28; canonical 1983-12-29
- Field: score
- Source value: `77-63`
- Canonical value: `79-63`
- Evidence: smu 1983-12-29: 79-63
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Independent Hawaii host event results confirm SMU 77, UAB 63, consistent with frozen UAB score, rather than SMU guide 79-63. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/hawaiiathletics.com/documents/2008/12/26/08RC_packet.pdf#page=7
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0145902`

### 9. DISCREPANCY-UAB-R0166-GAME_DATE

- Category: discrepancy
- Matchup: tennessee vs uab
- Dates: source 1983-12-29; canonical 1983-12-30
- Field: game_date
- Source value: `1983-12-29`
- Canonical value: `1983-12-30`
- Evidence: tennessee 1983-12-30: 1983-12-30
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Hawaii host event results confirm Dec 30 UAB 84-66, consistent with Tennessee guide and schedule. Preserve independently repaired Honolulu HI and unresolved building. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/hawaiiathletics.com/documents/2008/12/26/08RC_packet.pdf#page=7 ; https://utsports.com/sports/mens-basketball/schedule/1983-84

### 10. DISCREPANCY-UAB-R0278-SCORE

- Category: discrepancy
- Matchup: uab vs vcu
- Date: 1987-02-05
- Field: score
- Source value: `79-71`
- Canonical value: `77-71`
- Evidence: vcu 1987-02-05: 77-71
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: UAB frozen and 2000 contemporaneous institutional series notes 79-71, also VCU current official series record (Feb 5 1987), contrary to old VCU 77-71 row. https://uabsports.com/news/2000/12/29/Men_s_Basketball_Game_Notes_Versus_Virginia_Commonwealth ; https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/vcuathletics.com/documents/2026/6/16/2026-27MBB-Record-Book.pdf#page=31

### 11. DISCREPANCY-UAB-R0288-SITE_TYPE

- Category: discrepancy
- Matchup: providence vs uab
- Date: 1987-03-12
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `NEUTRAL`
- Evidence: providence 1987-03-12: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Both UAB official 1986-87 schedule and Providence PROV-S1-01435 explicitly neutral NCAA championship at BJCC. Preserve exact established building. https://uabsports.com/sports/mens-basketball/schedule/text/1986-87

### 12. DISCREPANCY-UAB-R0296-SITE_TYPE

- Category: discrepancy
- Matchup: georgia vs uab
- Date: 1987-12-19
- Field: site_type
- Source value: `NEUTRAL`
- Canonical value: `TEAM_A_HOME`
- Evidence: georgia 1987-12-19: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Both official schedules expressly neutral Tokyo, Phenix NCAA Ball; Georgia source event itself says Tokyo. Athens/Stegeman are contradicted. Preserve accepted historical locality-only research; clear incorrect venue identity, do not infer a building. https://uabsports.com/sports/mens-basketball/schedule/text/1987-88 ; https://georgiadogs.com/sports/mens-basketball/schedule/text/1987-88

### 13. DISCREPANCY-UAB-R0352-SITE_TYPE

- Category: discrepancy
- Matchup: st-john-s vs uab
- Date: 1989-03-27
- Field: site_type
- Source value: `NEUTRAL`
- Canonical value: `TEAM_A_HOME`
- Evidence: st-john-s 1989-03-27: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: UAB official series explicitly neutral New York; NIT national semifinal at established Madison Square Garden IV, not ordinary St John's home game. Preserve venue/date/score. https://uabsports.com/sports/mbball/opponent-history/st-johns/230

### 14. DISCREPANCY-UAB-R0361-SITE_TYPE

- Category: discrepancy
- Matchup: penn-state vs uab
- Date: 1989-12-21
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: penn-state 1989-12-21: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: UAB Invitational exact game official home UAB Arena Dec 21; Penn State's home/Rec Hall entry conflicts with named UAB event and immediately following UAB Invitational game. https://uabsports.com/sports/mens-basketball/schedule/text/1989-90 ; https://uabsports.com/sports/mbball/opponent-history/penn-state/347

### 15. DISCREPANCY-UAB-R0362-GAME_DATE

- Category: discrepancy
- Matchup: san-diego-state vs uab
- Dates: source 1989-12-22; canonical 1989-12-23
- Field: game_date
- Source value: `1989-12-22`
- Canonical value: `1989-12-23`
- Evidence: san-diego-state 1989-12-23: 1989-12-23
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: UAB official dated home Invitational schedule explicitly Dec 22; preceding Dec 21 game and both UAB institutional records support Dec 22 rather than SDSU Dec 23. https://uabsports.com/sports/mens-basketball/schedule/text/1989-90

### 16. DISCREPANCY-UAB-R0376-SCORE

- Category: discrepancy
- Matchup: uab vs vcu
- Date: 1990-02-08
- Field: score
- Source value: `74-51`
- Canonical value: `74-54`
- Evidence: vcu 1990-02-08: 74-54
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Frozen UAB and UAB 2000 series notes 74-51, VCU 2026-27 series ledger also 51-74. Prior VCU 54-74 conflict superseded as proposal. https://uabsports.com/news/2000/12/29/Men_s_Basketball_Game_Notes_Versus_Virginia_Commonwealth ; https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/vcuathletics.com/documents/2026/6/16/2026-27MBB-Record-Book.pdf#page=31

### 17. DISCREPANCY-UAB-R0382-SITE_TYPE

- Category: discrepancy
- Matchup: uab vs vcu
- Date: 1990-03-03
- Field: site_type
- Source value: `NEUTRAL`
- Canonical value: `TEAM_A_HOME`
- Evidence: vcu 1990-03-03: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Frozen UAB marks neutral and official schedule confirms Sun Belt Championship neutral. Preserve accepted shared exact-edition BJCC venue, not the conflicting retrospective UAB Arena label; VCU away notation does not override event designation. https://uabsports.com/sports/mens-basketball/schedule/text/1989-90

### 18. DISCREPANCY-UAB-R0419-SITE_TYPE

- Category: discrepancy
- Matchup: auburn vs uab
- Date: 1991-11-29
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `NEUTRAL`
- Evidence: auburn 1991-11-29: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Freeze accepted exact occasional HOME at BJCC; official UAB series corroborates Home BJCC. Auburn reciprocal neutral; retain previously settled UAB site and separate accepted date discrepancy. https://uabsports.com/sports/mbball/opponent-history/auburn-university/97

### 19. DISCREPANCY-UAB-R0436-SCORE

- Category: discrepancy
- Matchup: depaul vs uab
- Date: 1992-02-01
- Field: score
- Source value: `94-82`
- Canonical value: `92-81`
- Evidence: depaul 1992-02-01: 92-81
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Frozen UAB guide and official series 82-94; DePaul DEPRAW-01644 92-81. Same result and game identity, independent decisive score not established. https://uabsports.com/sports/mbball/opponent-history/depaul/129

### 20. DISCREPANCY-UAB-R0539-SITE_TYPE

- Category: discrepancy
- Matchup: marquette vs uab
- Date: 1995-03-09
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: marquette 1995-03-09: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Frozen UAB explicit at Marquette and official schedule Away Milwaukee; same established Marquette regular home building Bradley Center. Preserve accepted venue, tournament classification and explicit UAB away designation despite reciprocal neutral. https://uabsports.com/sports/mens-basketball/schedule/text/1994-95

### 21. DISCREPANCY-UAB-R0645-SITE_TYPE

- Category: discrepancy
- Matchup: ohio-state vs uab
- Date: 1998-12-21
- Field: site_type
- Source value: `NEUTRAL`
- Canonical value: `TEAM_A_HOME`
- Evidence: ohio-state 1998-12-21: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Ohio State contemporary AP recap confirms Puerto Rico Holiday Classic, contradicting Columbus home. Frozen UAB neutral Bayamon and accepted exact-edition Eugenio Guerra Sports Complex. Preserve Ohio State administrative authority. https://ohiostatebuckeyes.com/news/1998/12/21/buckeyes-down-uab-71-64-4 ; https://uabsports.com/sports/mens-basketball/schedule/text/1998-99

### 22. DISCREPANCY-UAB-R0664-SITE_TYPE

- Category: discrepancy
- Matchup: depaul vs uab
- Date: 1999-03-04
- Field: site_type
- Source value: `NEUTRAL`
- Canonical value: `TEAM_B_HOME`
- Evidence: depaul 1999-03-04: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Frozen UAB neutral, official conference tournament event and accepted shared reference BJCC, distinct from principal Bartow Arena tenure. Reciprocal away/home designation conflicts. Retain accepted neutral and exact building. https://uabsports.com/sports/mens-basketball/schedule/text/1998-99

### 23. DISCREPANCY-UAB-R0665-SITE_TYPE

- Category: discrepancy
- Matchup: louisville vs uab
- Date: 1999-03-05
- Field: site_type
- Source value: `NEUTRAL`
- Canonical value: `TEAM_B_HOME`
- Evidence: louisville 1999-03-05: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Frozen UAB neutral, official conference tournament event and accepted shared reference BJCC, distinct from principal Bartow Arena tenure. Reciprocal away/home designation conflicts. Retain accepted neutral and exact building. https://uabsports.com/sports/mens-basketball/schedule/text/1998-99

### 24. DISCREPANCY-UAB-R0673-SCORE

- Category: discrepancy
- Matchup: fresno-state vs uab
- Date: 1999-12-11
- Field: score
- Source value: `99-102`
- Canonical value: `99-103`
- Evidence: fresno-state 1999-12-11: 99-103
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Contemporary AP report published by Fresno State confirms UAB 103-99 overtime, rather than frozen 102-99. Preserve literal source and accepted building. https://gobulldogs.com/news/1999/12/11/Bulldogs_Fall_To_UAB_In_Overtime_103_99

### 25. DISCREPANCY-UAB-R0682-SCORE

- Category: discrepancy
- Matchup: tulane vs uab
- Date: 2000-01-23
- Field: score
- Source value: `73-62`
- Canonical value: `72-60`
- Evidence: tulane 2000-01-23: 72-60
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Tulane's contemporary box/statistics and game center confirm 73-62, agreeing with frozen UAB, not canonical 72-60. https://tulanegreenwave.com/sports/2016/6/30/_m_baskbl_stats_012300aaa_html ; https://tulanegreenwave.com/game-center/1948

### 26. DISCREPANCY-UAB-R0894-OVERTIME_PERIODS

- Category: discrepancy
- Matchup: depaul vs uab
- Date: 2006-12-09
- Field: overtime_periods
- Source value: `1`
- Canonical value: `0`
- Evidence: depaul 2006-12-09: 0
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Contemporary recaps from both schools confirm overtime, UAB 58-57. https://uabsports.com/news/2006/12/9/UAB_Edges_DePaul_58_57_in_Overtime ; https://depaulbluedemons.com/news/2006/12/9/Men_s_Basketball_Falls_in_Heartbreaking_Fashion_at_UAB

### 27. IDENTITY-UAB-R0949

- Category: identity
- Matchup: uab vs vcu
- Dates: source 2008-03-19; canonical 2008-03-13
- Field: game_identity
- Source value: `date=2008-03-19; score=80-77`
- Canonical value: `CBBG-0203953`
- Evidence: CBBG-0203953 2007-2008 2008-03-13 80-77 sources=vcu
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0203953`
- Basis: Unique same-season pairing and exact score 80-77, same NIT first round in Richmond; contemporary UAB recap and C-USA notes March 19. One game; VCU ledger March 13 is date discrepancy. https://uabsports.com/news/2008/3/19/uab_slips_by_vcu_80_77

### 28. CONDITIONAL-DISCREPANCY-UAB-R0949-CBBG-0203953-GAME_DATE

- Category: discrepancy
- Matchup: uab vs vcu
- Dates: source 2008-03-19; canonical 2008-03-13
- Field: game_date
- Source value: `2008-03-19`
- Canonical value: `2008-03-13`
- Evidence: vcu 2008-03-13: 2008-03-13
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Contemporary AP report and UAB NIT invitation establish March 19, not March 13. https://uabsports.com/news/2008/3/19/uab_slips_by_vcu_80_77 ; https://uabsports.com/news/2008/3/16/uab_accepts_bid_to_national_invitation_tournament
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0203953`

### 29. DISCREPANCY-UAB-R1005-OVERTIME_PERIODS

- Category: discrepancy
- Matchup: uab vs utep
- Date: 2010-01-30
- Field: overtime_periods
- Source value: `1`
- Canonical value: `2`
- Evidence: utep 2010-01-30: 2
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Both contemporary institutional recaps establish double overtime 74-65 UTEP. Preserve literal guide OT. https://uabsports.com/news/2010/1/30/no_25_uab_falls_to_utep_74_65_in_double_overtime ; https://utepminers.com/news/2010/1/30/UTEP_Knocks_Off_UAB_For_First_Win_Over_Ranked_Team_Since_2001.aspx

### 30. DISCREPANCY-UAB-R1476-SCORE

- Category: discrepancy
- Matchup: tulane vs uab
- Date: 2024-02-25
- Field: score
- Source value: `67-78`
- Canonical value: `67-81`
- Evidence: tulane 2024-02-25: 67-81
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Contemporary UAB recap and official exact box score confirm 78-67, not 81-67. https://uabsports.com/news/2024/2/25/mens-basketball-uab-mbb-gets-road-win-over-tulane ; https://tulanegreenwave.com/sports/mens-basketball/stats/2023-24/uab/boxscore/22243

### 31. DISCREPANCY-UAB-R1515-GAME_DATE

- Category: discrepancy
- Matchup: tulane vs uab
- Dates: source 2025-03-09; canonical 2025-03-08
- Field: game_date
- Source value: `2025-03-09`
- Canonical value: `2025-03-08`
- Evidence: tulane 2025-03-08: 2025-03-08
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Contemporary UAB recap and official box dated Sunday March 9, 2025; Tulane opponent history agrees. https://uabsports.com/news/2025/3/9/mens-basketball-uab-drops-regular-season-finale-at-tulane ; https://tulanegreenwave.com/sports/mbball/opponent-history/uab/121

### 32. ACCOMPLISHMENTS-UAB

- Category: accomplishments
- Matchup: uab
- Date: [unknown]
- Field: program_accomplishments
- Source value: `{"best_finish_key":"ELITE_EIGHT","best_finish_year":"1982","conference_regular_season_championships":"6","conference_tournament_championships":"7","final_four_appearances":"0","national_championships":"0","ncaa_tournament_appearances":"17"}`
- Canonical value: `{"best_finish_key":"ELITE_EIGHT","best_finish_year":1982,"final_four_appearances":0,"national_championships":0,"ncaa_tournament_appearances":17}`
- Evidence: Canonical NCAA fields match; conference titles still require authoritative source verification.
- Recommended: `VERIFY_REFERENCE_VALUES`
- Decision: `VERIFY_REFERENCE_VALUES`
- Basis: 2026-27 UAB guide printed p.74 individual season rows support six conference-wide regular season titles (1981, 1982, 1990, 2004, 2011, 2016) and seven tournament titles (1982, 1983, 1984, 1987, 2015, 2022, 2024); 1999 National Division title is not conference-wide. Footer appears transposed/stale; individual rows and 2022 sixth tournament title plus 2024 American title control. 17 NCAA appearances, Elite Eight 1982, zero Final Fours/championships. https://uabsports.com/documents/download/2026/10/20/MBB_2026-27_Media_Guide.pdf#page=75

### 33. PUBLICATION-UAB

- Category: publication
- Matchup: uab
- Date: [unknown]
- Field: public_page_enabled
- Source value: `No`
- Canonical value: `Yes`
- Evidence: 1,553 publication-eligible source rows; 1,553 top-level source rows; 2 identity reviews; 26 definite and 3 conditional discrepancies.
- Recommended: `ENABLE_PUBLIC_PAGE`
- Decision: `ENABLE_PUBLIC_PAGE`
- Basis: Owner-authorized INCEPTION+ 1978-79 through 2025-26, 1553 source rows and 980-573 on-court record; publication only after exact Gate 1 approval and all permanent checks.
