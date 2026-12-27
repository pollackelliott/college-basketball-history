# charlotte onboarding review

Generated: 2026-12-27T05:42:38.383437+00:00
Input fingerprint: `cc8bb8574fd55366008d7c872c60a494a8fd9c8129361257706749a216146026`
Approved plan: `3cfb508043e4ecc034ed5051a9243c66ea7efc9168f03eadb51299a3155ff8de`

## Preflight summary

- Source rows: 1,791
- Publication-eligible rows: 1,791
- Top-level rows: 1,618
- Publication-excluded researched rows: 0
- Existing matches: 862
- New canonical games: 920
- Identity reviews: 9
- Safe enrichment fields: 1,758
- Discrepancies: 45
- Conditional discrepancies: 24
- Canonical-only site reviews: 2
- Affected existing public programs: alabama, arizona-state, arkansas, baylor, boise-state, boston-college, butler, byu, california, central-connecticut, cincinnati, clemson, colorado, creighton, davidson, dayton, depaul, duke, duquesne, fairleigh-dickinson, florida, florida-atlantic, florida-state, fordham, george-mason, george-washington, georgetown, georgia-tech, hawai-i, houston, illinois, indiana, iowa, iowa-state, kansas-state, kentucky, la-salle, long-island-university, louisville, loyola-chicago, marquette, maryland, memphis, miami, michigan, mississippi-state, nc-state, nebraska, new-mexico, north-carolina, north-texas, northwestern, notre-dame, oklahoma, oklahoma-state, ole-miss, oregon, oregon-state, penn-state, providence, purdue, rhode-island, rice, richmond, rutgers, saint-joseph-s, saint-louis, san-diego-state, seton-hall, smu, south-carolina, south-florida, st-bonaventure, stanford, syracuse, tcu, tennessee, texas, texas-a-m, texas-state, texas-tech, tulane, tulsa, uab, ucf, uconn, unlv, usc, utah, utah-state, utep, utsa, vanderbilt, vcu, virginia-tech, wake-forest, washington, west-virginia, wichita-state, wisconsin, wyoming, xavier

## Blockers

- None.

## Warnings

- None.

## Non-substantive site-gap provenance

- None.

## Owner decisions

### 1. DISCREPANCY-CHA-1974-009-GAME_DATE

- Category: discrepancy
- Matchup: charlotte vs north-texas
- Dates: source 1974-12-29; canonical 1974-12-28
- Field: game_date
- Source value: `1974-12-29`
- Canonical value: `1974-12-28`
- Evidence: north-texas 1974-12-28: 1974-12-28
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Freeze Stage 6 explicitly preserves Charlotte December 29 and North Texas December 28 exact All-College game date variant. No adjudicating contemporary evidence established.

### 2. IDENTITY-CHA-1974-025

- Category: identity
- Matchup: charlotte vs nc-state
- Dates: source 1975-03-03; canonical 1975-03-01
- Field: game_identity
- Source value: `date=1975-03-03; score=80-103`
- Canonical value: `CBBG-0134817`
- Evidence: CBBG-0134817 1974-1975 1975-03-01 80-103 sources=nc-state
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0134817`
- Basis: NC State 103-80: sole season pair, both institutional ledgers agree score and Raleigh away status; date dispute separate.

### 3. CONDITIONAL-DISCREPANCY-CHA-1974-025-CBBG-0134817-GAME_DATE

- Category: discrepancy
- Matchup: charlotte vs nc-state
- Dates: source 1975-03-03; canonical 1975-03-01
- Field: game_date
- Source value: `1975-03-03`
- Canonical value: `1975-03-01`
- Evidence: nc-state 1975-03-01: 1975-03-01
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: NC State 103-80: sole season pair, both institutional ledgers agree score and Raleigh away status; date dispute separate. Preserve conflicting original assertion.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0134817`

### 4. DISCREPANCY-CHA-1975-026-SITE_TYPE

- Category: discrepancy
- Matchup: charlotte vs creighton
- Date: 1976-03-02
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: creighton 1976-03-02: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Charlotte away at Creighton corroborated by exact March 2, 1976 result at Omaha Civic Auditorium, https://www.sports-reference.com/cbb/schools/charlotte/men/1976-schedule.html. Existing global venue VEN-000615.

### 5. DISCREPANCY-CHA-1976-013-SITE_TYPE

- Category: discrepancy
- Matchup: charlotte vs wake-forest
- Date: 1977-01-22
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `NEUTRAL`
- Evidence: wake-forest 1977-01-22: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Wake Forest exact institutional N1 Greensboro neutral notation and researched partial location; Charlotte at marker is weaker. Retain raw Charlotte evidence; no physical venue inference.

### 6. DISCREPANCY-CHA-1976-021-SITE_TYPE

- Category: discrepancy
- Matchup: charlotte vs seton-hall
- Date: 1977-02-19
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `NEUTRAL`
- Evidence: seton-hall 1977-02-19: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Seton Hall exact game neutral MSG notation, researched New York venue; Charlotte at marker insufficient against explicit neutral event.

### 7. DISCREPANCY-CHA-1977-005-SITE_TYPE

- Category: discrepancy
- Matchup: boston-college vs charlotte
- Date: 1977-12-09
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `NEUTRAL`
- Evidence: boston-college 1977-12-09: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Charlotte frozen HOME at principal 1955 Coliseum and exact secondary home game listing. https://www.sports-reference.com/cbb/schools/charlotte/men/1978-schedule.html ; same First Union Invitational host classification corroborated by La Salle official next-day schedule. Boston College neutral claim preserved.

### 8. DISCREPANCY-CHA-1977-006-SITE_TYPE

- Category: discrepancy
- Matchup: charlotte vs la-salle
- Date: 1977-12-10
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: la-salle 1977-12-10: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: La Salle official exact schedule specifically classifies December 10 as away at Charlotte and December 9 versus ECU neutral; Charlotte hosted at 1955 Coliseum. https://goexplorers.com/sports/mens-basketball/schedule/1977-78?grid=true.

### 9. DISCREPANCY-CHA-1978-024-SITE_TYPE

- Category: discrepancy
- Matchup: charlotte vs davidson
- Date: 1979-02-19
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: davidson 1979-02-19: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Exact same game and physical Coliseum agree; Charlotte accepted principal-home row versus Davidson exact institutional neutral footnote. Home arena or rivalry designation alone cannot settle event administration. Preserve competing claims without changing canonical classification; source and reciprocal evidence at exact target and protected-main SHA. No decisive H/A/N evidence established.

### 10. DISCREPANCY-CHA-1979-004-SITE_TYPE

- Category: discrepancy
- Matchup: charlotte vs davidson
- Date: 1979-12-08
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: davidson 1979-12-08: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Exact same game and physical Coliseum agree; Charlotte accepted principal-home row versus Davidson exact institutional neutral footnote. Home arena or rivalry designation alone cannot settle event administration. Preserve competing claims without changing canonical classification; source and reciprocal evidence at exact target and protected-main SHA. No decisive H/A/N evidence established.

### 11. DISCREPANCY-CHA-1979-008-SITE_TYPE

- Category: discrepancy
- Matchup: charlotte vs oregon
- Date: 1979-12-27
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `NEUTRAL`
- Evidence: oregon 1979-12-27: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Oregon institutional Far West Classic event/location Portland, neutral exact game; Charlotte at Oregon marker alone does not establish opponent home.

### 12. DISCREPANCY-CHA-1979-026-SITE_TYPE

- Category: discrepancy
- Matchup: charlotte vs davidson
- Date: 1980-02-18
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: davidson 1980-02-18: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Exact same game and physical Coliseum agree; Charlotte accepted principal-home row versus Davidson exact institutional neutral footnote. Home arena or rivalry designation alone cannot settle event administration. Preserve competing claims without changing canonical classification; source and reciprocal evidence at exact target and protected-main SHA. No decisive H/A/N evidence established.

### 13. DISCREPANCY-CHA-1980-026-SITE_TYPE

- Category: discrepancy
- Matchup: charlotte vs davidson
- Date: 1981-02-23
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: davidson 1981-02-23: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Charlotte frozen home at 1955 Coliseum corroborated by Davidson exact secondary schedule 89-91 away at Charlotte Coliseum, contradicting archived Johnston Gym interpretation. https://www.sports-reference.com/cbb/schools/davidson/men/1981-schedule.html.

### 14. DISCREPANCY-CHA-1980-027-GAME_DATE

- Category: discrepancy
- Matchup: charlotte vs uab
- Dates: source 1981-02-26; canonical 1981-02-27
- Field: game_date
- Source value: `1981-02-26`
- Canonical value: `1981-02-27`
- Evidence: uab 1981-02-27: 1981-02-27
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: UAB accepted February 27 tournament game in Jacksonville versus Charlotte February 26; preserve both assertions pending decisive contemporary date evidence.

### 15. DISCREPANCY-CHA-1981-005-SITE_TYPE

- Category: discrepancy
- Matchup: charlotte vs davidson
- Date: 1981-12-12
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: davidson 1981-12-12: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Exact same game and physical Coliseum agree; Charlotte accepted principal-home row versus Davidson exact institutional neutral footnote. Home arena or rivalry designation alone cannot settle event administration. Preserve competing claims without changing canonical classification; source and reciprocal evidence at exact target and protected-main SHA. No decisive H/A/N evidence established.

### 16. DISCREPANCY-CHA-1981-026-SITE_TYPE

- Category: discrepancy
- Matchup: charlotte vs davidson
- Date: 1982-02-22
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: davidson 1982-02-22: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Exact same game and physical Coliseum agree; Charlotte accepted principal-home row versus Davidson exact institutional neutral footnote. Home arena or rivalry designation alone cannot settle event administration. Preserve competing claims without changing canonical classification; source and reciprocal evidence at exact target and protected-main SHA. No decisive H/A/N evidence established.

### 17. DISCREPANCY-CHA-1982-025-SITE_TYPE

- Category: discrepancy
- Matchup: charlotte vs davidson
- Date: 1983-02-21
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: davidson 1983-02-21: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Exact same game and physical Coliseum agree; Charlotte accepted principal-home row versus Davidson exact institutional neutral footnote. Home arena or rivalry designation alone cannot settle event administration. Preserve competing claims without changing canonical classification; source and reciprocal evidence at exact target and protected-main SHA. No decisive H/A/N evidence established.

### 18. DISCREPANCY-CHA-1983-013-SITE_TYPE

- Category: discrepancy
- Matchup: charlotte vs davidson
- Date: 1984-01-09
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: davidson 1984-01-09: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Exact same game and physical Coliseum agree; Charlotte accepted principal-home row versus Davidson exact institutional neutral footnote. Home arena or rivalry designation alone cannot settle event administration. Preserve competing claims without changing canonical classification; source and reciprocal evidence at exact target and protected-main SHA. No decisive H/A/N evidence established.

### 19. DISCREPANCY-CHA-1984-005-SITE_TYPE

- Category: discrepancy
- Matchup: charlotte vs davidson
- Date: 1984-12-08
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: davidson 1984-12-08: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Exact same game and physical Coliseum agree; Charlotte accepted principal-home row versus Davidson exact institutional neutral footnote. Home arena or rivalry designation alone cannot settle event administration. Preserve competing claims without changing canonical classification; source and reciprocal evidence at exact target and protected-main SHA. No decisive H/A/N evidence established.

### 20. DISCREPANCY-CHA-1984-020-SCORE

- Category: discrepancy
- Matchup: charlotte vs south-florida
- Date: 1985-01-28
- Field: score
- Source value: `52-84`
- Canonical value: `54-86`
- Evidence: south-florida 1985-01-28: 54-86
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Frozen Stage 6: Charlotte institutional guide and 2017 series notes 52-84; USF institutional 54-86 and secondary corroboration; no deciding contemporary report. Both preserved, canonical retained provisionally. https://gousfbulls.com/sports/mbball/opponent-history/charlotte/303.

### 21. DISCREPANCY-CHA-1985-006-SITE_TYPE

- Category: discrepancy
- Matchup: charlotte vs davidson
- Date: 1985-12-14
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: davidson 1985-12-14: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Exact same game and physical Coliseum agree; Charlotte accepted principal-home row versus Davidson exact institutional neutral footnote. Home arena or rivalry designation alone cannot settle event administration. Preserve competing claims without changing canonical classification; source and reciprocal evidence at exact target and protected-main SHA. No decisive H/A/N evidence established.

### 22. DISCREPANCY-CHA-1986-008-SITE_TYPE

- Category: discrepancy
- Matchup: charlotte vs davidson
- Date: 1986-12-13
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: davidson 1986-12-13: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Exact same game and physical Coliseum agree; Charlotte accepted principal-home row versus Davidson exact institutional neutral footnote. Home arena or rivalry designation alone cannot settle event administration. Preserve competing claims without changing canonical classification; source and reciprocal evidence at exact target and protected-main SHA. No decisive H/A/N evidence established.

### 23. DISCREPANCY-CHA-1987-005-SITE_TYPE

- Category: discrepancy
- Matchup: charlotte vs davidson
- Date: 1987-12-12
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: davidson 1987-12-12: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Exact same game and physical Coliseum agree; Charlotte accepted principal-home row versus Davidson exact institutional neutral footnote. Home arena or rivalry designation alone cannot settle event administration. Preserve competing claims without changing canonical classification; source and reciprocal evidence at exact target and protected-main SHA. No decisive H/A/N evidence established.

### 24. IDENTITY-CHA-1988-021

- Category: identity
- Matchup: charlotte vs virginia-tech
- Dates: source 1989-02-08; canonical 1989-02-11
- Field: game_identity
- Source value: `date=1989-02-08; score=76-84`
- Canonical value: `CBBG-0136680`
- Evidence: CBBG-0136680 1988-1989 1989-02-11 76-84 sources=virginia-tech
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0136680`
- Basis: Virginia Tech detailed box-score archive identifies February 8, 1989, Charlotte Coliseum; https://stats.hokiesports.com/mbasketball/season/1988.

### 25. CONDITIONAL-DISCREPANCY-CHA-1988-021-CBBG-0136680-GAME_DATE

- Category: discrepancy
- Matchup: charlotte vs virginia-tech
- Dates: source 1989-02-08; canonical 1989-02-11
- Field: game_date
- Source value: `1989-02-08`
- Canonical value: `1989-02-11`
- Evidence: virginia-tech 1989-02-11: 1989-02-11
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Virginia Tech detailed box-score archive identifies February 8, 1989, Charlotte Coliseum; https://stats.hokiesports.com/mbasketball/season/1988. Preserve conflicting original assertion.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0136680`

### 26. DISCREPANCY-CHA-1989-005-SCORE

- Category: discrepancy
- Matchup: charlotte vs davidson
- Date: 1989-12-08
- Field: score
- Source value: `67-64`
- Canonical value: `67-63`
- Evidence: davidson 1989-12-08: 67-63
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Frozen Stage 6: Charlotte 67-64 versus Davidson institutional 67-63 with secondary support; no deciding contemporary report. Preserve both. https://www.sports-reference.com/cbb/schools/charlotte/men/1990-schedule.html.

### 27. DISCREPANCY-CHA-1989-005-SITE_TYPE

- Category: discrepancy
- Matchup: charlotte vs davidson
- Date: 1989-12-08
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: davidson 1989-12-08: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Exact same game and physical Coliseum agree; Charlotte accepted principal-home row versus Davidson exact institutional neutral footnote. Home arena or rivalry designation alone cannot settle event administration. Preserve competing claims without changing canonical classification; source and reciprocal evidence at exact target and protected-main SHA. No decisive H/A/N evidence established.

### 28. DISCREPANCY-CHA-1991-005-SITE_TYPE

- Category: discrepancy
- Matchup: alabama vs charlotte
- Date: 1991-12-07
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `UNKNOWN`
- Evidence: alabama 1991-12-07: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Charlotte accepted exact HOME at 1988 Coliseum; Alabama UNKNOWN not contrary site evidence. Preserve explicit Charlotte venue and home designation without manufacturing reciprocal assertion.

### 29. IDENTITY-CHA-1991-026

- Category: identity
- Matchup: charlotte vs virginia-tech
- Dates: source 1992-02-29; canonical 1992-01-08;1992-02-26;1992-03-13
- Field: game_identity
- Source value: `date=1992-02-29; score=65-73`
- Canonical value: `CBBG-0136727;CBBG-0136740;CBBG-0136743`
- Evidence: CBBG-0136727 1991-1992 1992-01-08 62-53 sources=virginia-tech; CBBG-0136740 1991-1992 1992-02-26 65-73 sources=virginia-tech; CBBG-0136743 1991-1992 1992-03-13 70-52 sources=virginia-tech
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0136740`
- Basis: Exact 65-73 result February 29 at Blacksburg in Virginia Tech box-score archive; January 8 and March 13 separately matched target rows. https://stats.hokiesports.com/mbasketball/season/1991.

### 30. CONDITIONAL-DISCREPANCY-CHA-1991-026-CBBG-0136727-GAME_DATE

- Category: conditional_discrepancy
- Matchup: charlotte vs virginia-tech
- Dates: source 1992-02-29; canonical 1992-01-08
- Field: game_date
- Source value: `1992-02-29`
- Canonical value: `1992-01-08`
- Evidence: virginia-tech 1992-01-08: 1992-01-08
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0136740
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0136727`

### 31. CONDITIONAL-DISCREPANCY-CHA-1991-026-CBBG-0136727-SCORE

- Category: conditional_discrepancy
- Matchup: charlotte vs virginia-tech
- Dates: source 1992-02-29; canonical 1992-01-08
- Field: score
- Source value: `65-73`
- Canonical value: `62-53`
- Evidence: virginia-tech 1992-01-08: 62-53
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0136740
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0136727`

### 32. CONDITIONAL-DISCREPANCY-CHA-1991-026-CBBG-0136727-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: charlotte vs virginia-tech
- Dates: source 1992-02-29; canonical 1992-01-08
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: virginia-tech 1992-01-08: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0136740
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0136727`

### 33. CONDITIONAL-DISCREPANCY-CHA-1991-026-CBBG-0136727-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: charlotte vs virginia-tech
- Dates: source 1992-02-29; canonical 1992-01-08
- Field: result_winner_team_key
- Source value: `virginia-tech`
- Canonical value: `charlotte`
- Evidence: virginia-tech 1992-01-08: charlotte
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0136740
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0136727`

### 34. CONDITIONAL-DISCREPANCY-CHA-1991-026-CBBG-0136740-GAME_DATE

- Category: discrepancy
- Matchup: charlotte vs virginia-tech
- Dates: source 1992-02-29; canonical 1992-02-26
- Field: game_date
- Source value: `1992-02-29`
- Canonical value: `1992-02-26`
- Evidence: virginia-tech 1992-02-26: 1992-02-26
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Exact 65-73 result February 29 at Blacksburg in Virginia Tech box-score archive; January 8 and March 13 separately matched target rows. https://stats.hokiesports.com/mbasketball/season/1991. Preserve conflicting original assertion.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0136740`

### 35. CONDITIONAL-DISCREPANCY-CHA-1991-026-CBBG-0136743-GAME_DATE

- Category: conditional_discrepancy
- Matchup: charlotte vs virginia-tech
- Dates: source 1992-02-29; canonical 1992-03-13
- Field: game_date
- Source value: `1992-02-29`
- Canonical value: `1992-03-13`
- Evidence: virginia-tech 1992-03-13: 1992-03-13
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0136740
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0136743`

### 36. CONDITIONAL-DISCREPANCY-CHA-1991-026-CBBG-0136743-SCORE

- Category: conditional_discrepancy
- Matchup: charlotte vs virginia-tech
- Dates: source 1992-02-29; canonical 1992-03-13
- Field: score
- Source value: `65-73`
- Canonical value: `70-52`
- Evidence: virginia-tech 1992-03-13: 70-52
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0136740
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0136743`

### 37. CONDITIONAL-DISCREPANCY-CHA-1991-026-CBBG-0136743-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: charlotte vs virginia-tech
- Dates: source 1992-02-29; canonical 1992-03-13
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `NEUTRAL`
- Evidence: virginia-tech 1992-03-13: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0136740
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0136743`

### 38. CONDITIONAL-DISCREPANCY-CHA-1991-026-CBBG-0136743-GAME_TYPE

- Category: conditional_discrepancy
- Matchup: charlotte vs virginia-tech
- Dates: source 1992-02-29; canonical 1992-03-13
- Field: game_type
- Source value: `REGULAR_SEASON`
- Canonical value: `CONFERENCE_TOURNAMENT`
- Evidence: virginia-tech 1992-03-13: CONFERENCE_TOURNAMENT
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0136740
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0136743`

### 39. CONDITIONAL-DISCREPANCY-CHA-1991-026-CBBG-0136743-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: charlotte vs virginia-tech
- Dates: source 1992-02-29; canonical 1992-03-13
- Field: result_winner_team_key
- Source value: `virginia-tech`
- Canonical value: `charlotte`
- Evidence: virginia-tech 1992-03-13: charlotte
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0136740
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0136743`

### 40. DISCREPANCY-CHA-1991-028-SITE_TYPE

- Category: discrepancy
- Matchup: charlotte vs vcu
- Date: 1992-03-07
- Field: site_type
- Source value: `NEUTRAL`
- Canonical value: `TEAM_A_HOME`
- Evidence: vcu 1992-03-07: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Owner supplied exact venue/date correction: 'VCU game was definitely 3/7 at bell arena in Davidson, North Carolina, due to a circus at Charlotte coliseum!' Owner-provided Newspapers.com search-result crops, Richmond Times-Dispatch March 8, 1992 p.36, show Davidson's Belk Arena, jersey retirement and reference to circus occupying Charlotte's home court. IMG_6339.png SHA256 32b855df6e039fbe0cf15e0db138c4c09153ecb603dacc93d41529bd15f21d97; IMG_6340.png SHA256 46ebc157f86245b6ce755dca6a3647274d6638212ff7a968bb42befa6ee29659. The cropped evidence and owner statement support temporary Charlotte HOME at Davidson, consistent with VCU reciprocal away designation; not Davidson institutional home or neutral by geography. Preserve frozen neutral assertion and prior partial-site research in original Freeze and predecessor map. Full article not independently inspected.

### 41. IDENTITY-CHA-1992-012

- Category: identity
- Matchup: charlotte vs virginia-tech
- Dates: source 1993-01-14; canonical 1993-01-02;1993-03-06
- Field: game_identity
- Source value: `date=1993-01-14; score=65-56`
- Canonical value: `CBBG-0136750;CBBG-0136766`
- Evidence: CBBG-0136750 1992-1993 1993-01-02 65-56 sources=virginia-tech; CBBG-0136766 1992-1993 1993-03-06 89-80 sources=virginia-tech
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0136750`
- Basis: Virginia Tech box-score archive confirms January 14, 1993, 65-56 at Cassell; March 6 already matched. https://stats.hokiesports.com/mbasketball/season/1992/.

### 42. CONDITIONAL-DISCREPANCY-CHA-1992-012-CBBG-0136750-GAME_DATE

- Category: discrepancy
- Matchup: charlotte vs virginia-tech
- Dates: source 1993-01-14; canonical 1993-01-02
- Field: game_date
- Source value: `1993-01-14`
- Canonical value: `1993-01-02`
- Evidence: virginia-tech 1993-01-02: 1993-01-02
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Virginia Tech box-score archive confirms January 14, 1993, 65-56 at Cassell; March 6 already matched. https://stats.hokiesports.com/mbasketball/season/1992/. Preserve conflicting original assertion.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0136750`

### 43. CONDITIONAL-DISCREPANCY-CHA-1992-012-CBBG-0136766-GAME_DATE

- Category: conditional_discrepancy
- Matchup: charlotte vs virginia-tech
- Dates: source 1993-01-14; canonical 1993-03-06
- Field: game_date
- Source value: `1993-01-14`
- Canonical value: `1993-03-06`
- Evidence: virginia-tech 1993-03-06: 1993-03-06
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0136750
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0136766`

### 44. CONDITIONAL-DISCREPANCY-CHA-1992-012-CBBG-0136766-SCORE

- Category: conditional_discrepancy
- Matchup: charlotte vs virginia-tech
- Dates: source 1993-01-14; canonical 1993-03-06
- Field: score
- Source value: `65-56`
- Canonical value: `89-80`
- Evidence: virginia-tech 1993-03-06: 89-80
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0136750
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0136766`

### 45. CONDITIONAL-DISCREPANCY-CHA-1992-012-CBBG-0136766-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: charlotte vs virginia-tech
- Dates: source 1993-01-14; canonical 1993-03-06
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `NEUTRAL`
- Evidence: virginia-tech 1993-03-06: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0136750
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0136766`

### 46. DISCREPANCY-CHA-1992-019-SCORE

- Category: discrepancy
- Matchup: charlotte vs davidson
- Date: 1993-02-10
- Field: score
- Source value: `80-69`
- Canonical value: `80-78`
- Evidence: davidson 1993-02-10: 80-78
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Frozen Stage 6: Charlotte 80-69 and secondary corroboration versus Davidson 80-78; no contemporary decisive box score. https://mcubed.net/ncaab/yearly/davidson/1993.shtml.

### 47. DISCREPANCY-CHA-1993-007-SITE_TYPE

- Category: discrepancy
- Matchup: butler vs charlotte
- Date: 1993-12-29
- Field: site_type
- Source value: `NEUTRAL`
- Canonical value: `UNKNOWN`
- Evidence: butler 1993-12-29: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Exact Charlotte Cable Car Classic neutral Santa Clara CA event legend; Butler UNKNOWN after documented reciprocal research is absence, not counterevidence. Preserve researched building gap.

### 48. DISCREPANCY-CHA-1995-008-GAME_DATE

- Category: discrepancy
- Matchup: charlotte vs purdue
- Dates: source 1995-12-30; canonical 1995-12-29
- Field: game_date
- Source value: `1995-12-30`
- Canonical value: `1995-12-29`
- Evidence: purdue 1995-12-29: 1995-12-29
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Charlotte December 30, 1995 Puerto Rico result corroborated by Purdue 2019-20 institutional opponent table exact 73-67 on December 30; https://s3.amazonaws.com/bigten.org/documents/2019/9/30/2_OFFICIAL_2019_20_Purdue_MBB_Media_Guide.pdf#page=40 ; archived December 29 retained.

### 49. IDENTITY-CHA-1995-009

- Category: identity
- Matchup: charlotte vs virginia-tech
- Dates: source 1996-01-04; canonical 1995-12-22
- Field: game_identity
- Source value: `date=1996-01-04; score=60-76`
- Canonical value: `CBBG-0136824`
- Evidence: CBBG-0136824 1995-1996 1995-12-22 60-76 sources=virginia-tech
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0136824`
- Basis: Virginia Tech detailed archive confirms January 4, 1996, 76-60 in Worcester; https://stats.hokiesports.com/mbasketball/season/1995/.

### 50. CONDITIONAL-DISCREPANCY-CHA-1995-009-CBBG-0136824-GAME_DATE

- Category: discrepancy
- Matchup: charlotte vs virginia-tech
- Dates: source 1996-01-04; canonical 1995-12-22
- Field: game_date
- Source value: `1996-01-04`
- Canonical value: `1995-12-22`
- Evidence: virginia-tech 1995-12-22: 1995-12-22
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Virginia Tech detailed archive confirms January 4, 1996, 76-60 in Worcester; https://stats.hokiesports.com/mbasketball/season/1995/. Preserve conflicting original assertion.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0136824`

### 51. DISCREPANCY-CHA-1996-005-SITE_TYPE

- Category: discrepancy
- Matchup: charlotte vs usc
- Date: 1996-12-07
- Field: site_type
- Source value: `NEUTRAL`
- Canonical value: `TEAM_A_HOME`
- Evidence: usc 1996-12-07: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NORMALIZE_SOURCE_TO_CANONICAL`
- Basis: Owner exact game ruling: 'USC game was Charlotte coliseum, Charlotte home'. December 7, 1996; accepted frozen venue is Charlotte Coliseum (1988 building), Charlotte NC, and USC reciprocal classification is Charlotte HOME. Retain canonical HOME, normalize Charlotte curated H/A/N from NEUTRAL, explicitly preserve the frozen physical building; no new venue or historical inference.

### 52. DISCREPANCY-CHA-2000-003-SITE_TYPE

- Category: discrepancy
- Matchup: charlotte vs st-bonaventure
- Date: 2000-11-25
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `NEUTRAL`
- Evidence: st-bonaventure 2000-11-25: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: St Bonaventure exact institutional site-code 3 and Rochester War Memorial, Rochester NY neutral; Charlotte at marker insufficient against explicit venue evidence.

### 53. DISCREPANCY-CHA-2001-019-SCORE

- Category: discrepancy
- Matchup: charlotte vs depaul
- Date: 2002-01-29
- Field: score
- Source value: `97-83`
- Canonical value: `83-79`
- Evidence: depaul 2002-01-29: 83-79
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Frozen Stage 6 Charlotte 97-83 corroborated by exact secondary DePaul series and schedule; contrary DePaul archived 83-79 retained. https://mcubed.net/ncaab/series/depaul/nchar.shtml ; https://www.sports-reference.com/cbb/schools/depaul/men/2002-schedule.html. Recommendation not a claim that contemporary primary box was found.

### 54. DISCREPANCY-CHA-2001-027-GAME_DATE

- Category: discrepancy
- Matchup: charlotte vs louisville
- Dates: source 2002-03-01; canonical 2002-03-02
- Field: game_date
- Source value: `2002-03-01`
- Canonical value: `2002-03-02`
- Evidence: louisville 2002-03-02: 2002-03-02
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Louisville contemporary March 2 exact 90-88 OT game report confirms archived date; https://gocards.com/news/2002/3/2/O_Bannon_Leads_Louisville_Past_Charlotte_In_OT_90_88.

### 55. IDENTITY-CHA-2003-001

- Category: identity
- Matchup: charlotte vs george-washington
- Dates: source 2003-11-21; canonical 2003-11-02
- Field: game_identity
- Source value: `date=2003-11-21; score=76-80`
- Canonical value: `CBBG-0205269`
- Evidence: CBBG-0205269 2003-2004 2003-11-02 76-80 sources=george-washington
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0205269`
- Basis: Reciprocal contemporary GW box score November 21, 2003 season opener 80-76; https://gwsports.com/news/2003/11/21/George_Washington_80_Charlotte_76.

### 56. CONDITIONAL-DISCREPANCY-CHA-2003-001-CBBG-0205269-GAME_DATE

- Category: discrepancy
- Matchup: charlotte vs george-washington
- Dates: source 2003-11-21; canonical 2003-11-02
- Field: game_date
- Source value: `2003-11-21`
- Canonical value: `2003-11-02`
- Evidence: george-washington 2003-11-02: 2003-11-02
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Reciprocal contemporary GW box score November 21, 2003 season opener 80-76; https://gwsports.com/news/2003/11/21/George_Washington_80_Charlotte_76. Preserve conflicting original assertion.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0205269`

### 57. IDENTITY-CHA-2005-029

- Category: identity
- Matchup: charlotte vs george-washington
- Dates: source 2006-03-04; canonical 2006-01-21;2006-03-02
- Field: game_identity
- Source value: `date=2006-03-04; score=85-86`
- Canonical value: `CBBG-0205302;CBBG-0205306`
- Evidence: CBBG-0205302 2005-2006 2006-01-21 69-83 sources=george-washington; CBBG-0205306 2005-2006 2006-03-02 85-86 sources=george-washington
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0205306`
- Basis: GW contemporary March 4, 2006 86-85 OT report; January 21 separately matched. https://gwsports.com/news/2006/3/4/Colonials_Hold_Off_49ers_In_Overtime_86_85.

### 58. CONDITIONAL-DISCREPANCY-CHA-2005-029-CBBG-0205302-GAME_DATE

- Category: conditional_discrepancy
- Matchup: charlotte vs george-washington
- Dates: source 2006-03-04; canonical 2006-01-21
- Field: game_date
- Source value: `2006-03-04`
- Canonical value: `2006-01-21`
- Evidence: george-washington 2006-01-21: 2006-01-21
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0205306
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0205302`

### 59. CONDITIONAL-DISCREPANCY-CHA-2005-029-CBBG-0205302-SCORE

- Category: conditional_discrepancy
- Matchup: charlotte vs george-washington
- Dates: source 2006-03-04; canonical 2006-01-21
- Field: score
- Source value: `85-86`
- Canonical value: `69-83`
- Evidence: george-washington 2006-01-21: 69-83
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0205306
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0205302`

### 60. CONDITIONAL-DISCREPANCY-CHA-2005-029-CBBG-0205302-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: charlotte vs george-washington
- Dates: source 2006-03-04; canonical 2006-01-21
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: george-washington 2006-01-21: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0205306
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0205302`

### 61. CONDITIONAL-DISCREPANCY-CHA-2005-029-CBBG-0205306-GAME_DATE

- Category: discrepancy
- Matchup: charlotte vs george-washington
- Dates: source 2006-03-04; canonical 2006-03-02
- Field: game_date
- Source value: `2006-03-04`
- Canonical value: `2006-03-02`
- Evidence: george-washington 2006-03-02: 2006-03-02
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: GW contemporary March 4, 2006 86-85 OT report; January 21 separately matched. https://gwsports.com/news/2006/3/4/Colonials_Hold_Off_49ers_In_Overtime_86_85. Preserve conflicting original assertion.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0205306`

### 62. IDENTITY-CHA-2011-023

- Category: identity
- Matchup: charlotte vs rhode-island
- Dates: source 2012-02-11; canonical 2012-02-01
- Field: game_identity
- Source value: `date=2012-02-11; score=73-66`
- Canonical value: `CBBG-0196228`
- Evidence: CBBG-0196228 2011-2012 2012-02-01 73-66 sources=rhode-island
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0196228`
- Basis: URI exact February 11, 2012 box score 73-66 at Halton Arena; https://gorhody.com/sports/mens-basketball/stats/2011-12/charlotte/boxscore/1627.

### 63. CONDITIONAL-DISCREPANCY-CHA-2011-023-CBBG-0196228-GAME_DATE

- Category: discrepancy
- Matchup: charlotte vs rhode-island
- Dates: source 2012-02-11; canonical 2012-02-01
- Field: game_date
- Source value: `2012-02-11`
- Canonical value: `2012-02-01`
- Evidence: rhode-island 2012-02-01: 2012-02-01
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: URI exact February 11, 2012 box score 73-66 at Halton Arena; https://gorhody.com/sports/mens-basketball/stats/2011-12/charlotte/boxscore/1627. Preserve conflicting original assertion.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0196228`

### 64. DISCREPANCY-CHA-2014-028-SCORE

- Category: discrepancy
- Matchup: charlotte vs north-texas
- Date: 2015-02-26
- Field: score
- Source value: `65-81`
- Canonical value: `76-78`
- Evidence: north-texas 2015-02-26: 76-78
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Freeze Stage 6 contemporary North Texas institutional box score and official conference schedules establish Charlotte 65-81, contrary archived 76-78. https://conferenceusa.com/schedule.aspx?schedule=243 ; https://conferenceusa.com/schedule.aspx?schedule=231.

### 65. DISCREPANCY-CHA-2015-007-SITE_TYPE

- Category: discrepancy
- Matchup: charlotte vs davidson
- Date: 2015-12-01
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: davidson 2015-12-01: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Davidson official retrospective confirms December 1 exact 109-74 game at Halton Arena, correcting archived Davidson home classification; https://d1dt5ds10ckjgn.cloudfront.net/news/2016/11/24/mens-basketball-wildcats-return-to-belk-for-saturday-tilt-with-cross-county-rival.

### 66. IDENTITY-CHA-2019-023

- Category: identity
- Matchup: charlotte vs utsa
- Dates: source 2020-02-08; canonical 2020-02-05
- Field: game_identity
- Source value: `date=2020-02-08; score=91-84`
- Canonical value: `CBBG-0233099`
- Evidence: CBBG-0233099 2019-2020 2020-02-05 91-84 sources=utsa
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0233099`
- Basis: UTSA contemporary exact February 8, 2020 box score 91-84; https://static.goutsa.com/stats/m_basketball/2019_20/mbb25.htm.

### 67. CONDITIONAL-DISCREPANCY-CHA-2019-023-CBBG-0233099-GAME_DATE

- Category: discrepancy
- Matchup: charlotte vs utsa
- Dates: source 2020-02-08; canonical 2020-02-05
- Field: game_date
- Source value: `2020-02-08`
- Canonical value: `2020-02-05`
- Evidence: utsa 2020-02-05: 2020-02-05
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: UTSA contemporary exact February 8, 2020 box score 91-84; https://static.goutsa.com/stats/m_basketball/2019_20/mbb25.htm. Preserve conflicting original assertion.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0233099`

### 68. DISCREPANCY-CHA-2021-010-SITE_TYPE

- Category: discrepancy
- Matchup: charlotte vs wake-forest
- Date: 2021-12-17
- Field: site_type
- Source value: `NEUTRAL`
- Canonical value: `TEAM_A_HOME`
- Evidence: wake-forest 2021-12-17: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Exact neutral event at Spectrum Center, inaugural Basketball Hall of Fame Shootout; official Wake Forest recap https://godeacs.com/news/2021/12/17/mens-basketball-mucius-drains-triple-at-the-buzzer-to-defeat-charlotte-82-79 ; organizer https://www.spectrumcentercharlotte.com/events/detail/naismith-basketball-hall-of-fame-shootout.

### 69. DISCREPANCY-CHA-2023-014-SCORE

- Category: discrepancy
- Matchup: charlotte vs florida-atlantic
- Date: 2024-01-06
- Field: score
- Source value: `70-68`
- Canonical value: `72-68`
- Evidence: florida-atlantic 2024-01-06: 72-68
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Freeze Stage 6 FAU contemporary official box score confirms 70-68 Charlotte; https://fausports.com/sports/mens-basketball/stats/2023-24/charlotte/boxscore/22763. Preserve archived 72-68 claim.

### 70. CANONICAL-SITE-PATCH-CBBG-0136680

- Category: canonical_site_patch
- Matchup: charlotte vs virginia-tech
- Dates: source [unknown]; canonical 1989-02-11
- Field: site_metadata
- Source value: `[no target source row]`
- Canonical value: `{"site_city":"","site_state":"","site_type":"TEAM_A_HOME","venue_id":"","venue_key":""}`
- Evidence: Canonical target-HOME game is preserved only by reciprocal assertion(s) from virginia-tech; documented target HOME chronology yields 2 candidate physical venue(s): Belk Gymnasium (Mine Shaft), Charlotte Coliseum (1988 building). An explicit owner-reviewed site patch is required rather than a chronology guess. This review applies only if no pending target identity is approved as a match to this canonical game.
- Recommended: `REVIEW_REQUIRED`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because target identity was matched to this canonical game: CHA-1988-021

### 71. CANONICAL-SITE-PATCH-CBBG-0196228

- Category: canonical_site_patch
- Matchup: charlotte vs rhode-island
- Dates: source [unknown]; canonical 2012-02-01
- Field: site_metadata
- Source value: `[no target source row]`
- Canonical value: `{"site_city":"","site_state":"","site_type":"TEAM_A_HOME","venue_id":"","venue_key":""}`
- Evidence: Canonical target-HOME game is preserved only by reciprocal assertion(s) from rhode-island; documented target HOME chronology yields 2 candidate physical venue(s): Halton Arena, Spectrum Center. An explicit owner-reviewed site patch is required rather than a chronology guess. This review applies only if no pending target identity is approved as a match to this canonical game.
- Recommended: `REVIEW_REQUIRED`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because target identity was matched to this canonical game: CHA-2011-023

### 72. ACCOMPLISHMENTS-CHARLOTTE

- Category: accomplishments
- Matchup: charlotte
- Date: [unknown]
- Field: program_accomplishments
- Source value: `{"best_finish_key":"ELITE_EIGHT","best_finish_year":"1977","conference_regular_season_championships":"5","conference_tournament_championships":"5","final_four_appearances":"1","national_championships":"0","ncaa_tournament_appearances":"11"}`
- Canonical value: `{"best_finish_key":"FINAL_FOUR","best_finish_year":1977,"final_four_appearances":1,"national_championships":0,"ncaa_tournament_appearances":11}`
- Evidence: Reference accomplishment values differ from the preserved on-court canonical derivation. Gate 1 must either correct the accomplishment values to an exact canonical MATCH or explicitly authorize EXPLAINED_ADMIN_DIFFERENCE with an authoritative administrative basis. Canonical game history is unchanged unless a separate historical game decision independently authorizes it.
- Recommended: `KEEP_UNDER_REVIEW`
- Decision: `APPLY_ACCOMPLISHMENT_PATCH`
- Basis: 1977 national semifinal and third-place game, 11 NCAA appearances, one Final Four, no NCAA titles confirmed by institutional tournament history and canonical derivation. https://charlotte49ers.com/documents/download/2025/2/3/24-25_-_Records_ALL_3_PARTS.pdf#page=56 . Retain five Division I regular-season titles (1977, 1978, 1988, 1995, 2004) and five Division I tournament titles (1977, 1988, 1992, 1999, 2001). Exclude pre-DI Dixie titles and 1997 White Division-only title. Institutional historical narrative and conference season records support the full-conference counts; the 1995 Metro title was regular season, not tournament. https://charlotte49ers.com/documents/download/2024/2/1/23-24_Complete_MBK_Records.pdf#page=29 ; https://www.sports-reference.com/cbb/conferences/metro/men/1995-schedule.html . Correct only best finish from ELITE_EIGHT to FINAL_FOUR.

### 73. PUBLICATION-CHARLOTTE

- Category: publication
- Matchup: charlotte
- Date: [unknown]
- Field: public_page_enabled
- Source value: `No`
- Canonical value: `Yes`
- Evidence: 1,791 publication-eligible source rows; 1,618 top-level source rows; 9 identity reviews; 36 definite and 24 conditional discrepancies.
- Recommended: `ENABLE_PUBLIC_PAGE`
- Decision: `ENABLE_PUBLIC_PAGE`
- Basis: Preserve all 1791 institutional games, 1618 top-level source rows, 1972-73+ scope, approved NON_D1 identities and research-accounted site gaps. Publication subject to both gates and independent Production proof.
