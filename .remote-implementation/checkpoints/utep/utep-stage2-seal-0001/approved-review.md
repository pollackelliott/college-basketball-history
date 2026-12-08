# utep onboarding review

Generated: 2026-12-08T21:13:32.995700+00:00
Input fingerprint: `159b6adef3af8d38989f4e9c7c888538b2bdc82921248d58cb2a733dc99cac97`
Approved plan: `26ecde08581cb50f5399800e5a964c11cb33090142cd2d711cb151df92d8c95b`

## Preflight summary

- Source rows: 2,676
- Publication-eligible rows: 2,676
- Top-level rows: 2,676
- Publication-excluded researched rows: 0
- Existing matches: 1,138
- New canonical games: 1,515
- Identity reviews: 23
- Safe enrichment fields: 2,398
- Discrepancies: 133
- Conditional discrepancies: 108
- Canonical-only site reviews: 5
- Affected existing public programs: air-force, alabama, arizona, arizona-state, auburn, baylor, boise-state, boston-college, butler, byu, california, chicago-state, cincinnati, clemson, colorado, colorado-state, creighton, depaul, fresno-state, george-mason, george-washington, georgetown, georgia-tech, hawai-i, houston, illinois, indiana, iowa, iowa-state, kansas, kansas-state, kentucky, la-salle, louisville, loyola-chicago, lsu, marquette, maryland, michigan, minnesota, mississippi-state, missouri, nc-state, nebraska, nevada, new-mexico, northwestern, ohio-state, oklahoma, oklahoma-state, ole-miss, oregon, oregon-state, penn-state, providence, purdue, rhode-island, richmond, rutgers, saint-joseph-s, saint-louis, san-diego-state, san-jose-state, seton-hall, smu, south-carolina, syracuse, tcu, tennessee, texas, texas-a-m, texas-state, texas-tech, uc-davis, ucf, ucla, unlv, usc, utah, utah-state, vanderbilt, vcu, villanova, wake-forest, washington, washington-state, wisconsin, wyoming, xavier

## Blockers

- None.

## Warnings

- None.

## Non-substantive site-gap provenance

- None.

## Owner decisions

### 1. IDENTITY-UTEP-1919-20-007

- Category: identity
- Matchup: utep vs arizona
- Dates: source [unknown]; canonical 1920-02-02
- Field: game_identity
- Source value: `date=[unknown]; score=13-23`
- Canonical value: `CBBG-0109304`
- Evidence: CBBG-0109304 1919-1920 1920-02-02 24-15 sources=arizona
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0109304`
- Basis: Only listed opponent-pair season game, compatible loss; Arizona official dated schedule explicitly Tucson 24-15. UTEP 13-23 and HOME differ. Recommend same game with Arizona date/site; score conflict disclosed. https://arizonawildcats.com/sports/mens-basketball/schedule/1919-20

### 2. CONDITIONAL-DISCREPANCY-UTEP-1919-20-007-CBBG-0109304-SCORE

- Category: discrepancy
- Matchup: arizona vs utep
- Dates: source [unknown]; canonical 1920-02-02
- Field: score
- Source value: `23-13`
- Canonical value: `24-15`
- Evidence: arizona 1920-02-02: 24-15
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target Arizona L 13-23 p.125 supports 23-13; existing reciprocal arizona 1920-02-02: 24-15 supports 24-15. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0109304`

### 3. CONDITIONAL-DISCREPANCY-UTEP-1919-20-007-CBBG-0109304-SITE_TYPE

- Category: discrepancy
- Matchup: arizona vs utep
- Dates: source [unknown]; canonical 1920-02-02
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: arizona 1920-02-02: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Arizona dated official record shows host Tucson; target raw lacks host token and score differs. Provisional identity, preserve target assertion and disclose conflicting site.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0109304`

### 4. DISCREPANCY-UTEP-1928-29-012-SITE_TYPE

- Category: discrepancy
- Matchup: new-mexico vs utep
- Date: 1929-02-21
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: new-mexico 1929-02-21: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: UNM NM-1928-29-0018 explicitly at UTEP; UTEP undated original lacks host token. Preserve competing evidence and apply accepted home geography only, no invented venue.

### 5. DISCREPANCY-UTEP-1929-30-013-SITE_TYPE

- Category: discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Accepted target curated SOURCE_PROGRAM_HOME and explicitly preserved building uncertainty El Paso TX; reciprocal UNKNOWN supplies no contradictory site. Source Arizona State W 43-40 (p.125). Propagate supported site, not inferred geography.

### 6. IDENTITY-UTEP-1929-30-014

- Category: identity
- Matchup: utep vs arizona-state
- Dates: source [unknown]; canonical [unknown];[unknown]
- Field: game_identity
- Source value: `date=[unknown]; score=39-44`
- Canonical value: `CBBG-0209378;CBBG-0209379`
- Evidence: CBBG-0209378 1929-1930 [unknown] 40-43 sources=arizona-state; CBBG-0209379 1929-1930 [unknown] 43-39 sources=arizona-state
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0209379`
- Basis: Reverse score differs one point, other canonical candidate occupied by UTEP 013; ASU raw 43-39, target 39-44; site UNKNOWN vs accepted away.

### 7. CONDITIONAL-DISCREPANCY-UTEP-1929-30-014-CBBG-0209378-SCORE

- Category: conditional_discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: score
- Source value: `44-39`
- Canonical value: `40-43`
- Evidence: arizona-state [unknown]: 40-43
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0209379
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0209378`

### 8. CONDITIONAL-DISCREPANCY-UTEP-1929-30-014-CBBG-0209378-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0209379
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0209378`

### 9. CONDITIONAL-DISCREPANCY-UTEP-1929-30-014-CBBG-0209378-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: result_winner_team_key
- Source value: `arizona-state`
- Canonical value: `utep`
- Evidence: arizona-state [unknown]: utep
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0209379
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0209378`

### 10. CONDITIONAL-DISCREPANCY-UTEP-1929-30-014-CBBG-0209379-SCORE

- Category: discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: score
- Source value: `44-39`
- Canonical value: `43-39`
- Evidence: arizona-state [unknown]: 43-39
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target Arizona State L 39-44 p.125 supports 44-39; existing reciprocal arizona-state [unknown]: 43-39 supports 43-39. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0209379`

### 11. CONDITIONAL-DISCREPANCY-UTEP-1929-30-014-CBBG-0209379-SITE_TYPE

- Category: discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Accepted target curated OPPONENT_HOME and explicitly preserved building uncertainty ; reciprocal UNKNOWN supplies no contradictory site. Source Arizona State L 39-44 (p.125). Propagate supported site, not inferred geography.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0209379`

### 12. IDENTITY-UTEP-1930-31-014

- Category: identity
- Matchup: utep vs new-mexico
- Dates: source [unknown]; canonical 1930-02-24
- Field: game_identity
- Source value: `date=[unknown]; score=26-49`
- Canonical value: `CBBG-0222781`
- Evidence: CBBG-0222781 1929-1930 1930-02-24 49-26 sources=new-mexico
- Recommended: `REVIEW_REQUIRED`
- Decision: `FORCE_NEW`
- Basis: Adjacent-season exact score candidate CBBG-0222781 already occupied by UTEP-1929-30-017. Distinct frozen season row remains separate; possible duplicate or season attribution error requires explicit owner treatment, not double assignment.

### 13. CONDITIONAL-DISCREPANCY-UTEP-1930-31-014-CBBG-0222781-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: new-mexico vs utep
- Date: 1930-02-24
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_A_HOME`
- Evidence: new-mexico 1930-02-24: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was FORCE_NEW
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0222781`

### 14. DISCREPANCY-UTEP-1933-34-003-SITE_TYPE

- Category: discrepancy
- Matchup: new-mexico vs utep
- Date: 1934-01-13
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: new-mexico 1934-01-13: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: UNM NM-1933-34-0008 J13 UTEP W30-29, official Carlisle Gymnasium HOME; UTEP literal lacks site token. Canonical Albuquerque stronger than inferred target HOME.

### 15. CONDITIONAL-DISCREPANCY-UTEP-1933-34-004-CBBG-0097238-SITE_TYPE

- Category: discrepancy
- Matchup: texas-tech vs utep
- Dates: source [unknown]; canonical 1934-01-17
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-tech 1934-01-17: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Texas Tech TTRAW-00161 explicitly Jan 17 at UTEP and exact reversed score; accepted Holliday Hall principal chronology covers season; target UNKNOWN preserved. Coupled identity still provisional.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0097238`

### 16. IDENTITY-UTEP-1933-34-007

- Category: identity
- Matchup: utep vs arizona-state
- Date: [unknown]
- Field: game_identity
- Source value: `date=[unknown]; score=26-53`
- Canonical value: `CBBG-0209429`
- Evidence: CBBG-0209429 1933-1934 [unknown] 67-24 sources=arizona-state
- Recommended: `REVIEW_REQUIRED`
- Decision: `FORCE_NEW`
- Basis: Only candidate CBBG-0209429 occupied by exact 24-67 target 016. Accepted distinct 26-53 away row remains separate.

### 17. CONDITIONAL-DISCREPANCY-UTEP-1933-34-007-CBBG-0209429-SCORE

- Category: conditional_discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: score
- Source value: `53-26`
- Canonical value: `67-24`
- Evidence: arizona-state [unknown]: 67-24
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was FORCE_NEW
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0209429`

### 18. CONDITIONAL-DISCREPANCY-UTEP-1933-34-007-CBBG-0209429-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was FORCE_NEW
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0209429`

### 19. IDENTITY-UTEP-1933-34-008

- Category: identity
- Matchup: utep vs arizona-state
- Date: [unknown]
- Field: game_identity
- Source value: `date=[unknown]; score=22-43`
- Canonical value: `CBBG-0209429`
- Evidence: CBBG-0209429 1933-1934 [unknown] 67-24 sources=arizona-state
- Recommended: `REVIEW_REQUIRED`
- Decision: `FORCE_NEW`
- Basis: Same occupied candidate; accepted distinct 22-43 away row remains separate.

### 20. CONDITIONAL-DISCREPANCY-UTEP-1933-34-008-CBBG-0209429-SCORE

- Category: conditional_discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: score
- Source value: `43-22`
- Canonical value: `67-24`
- Evidence: arizona-state [unknown]: 67-24
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was FORCE_NEW
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0209429`

### 21. CONDITIONAL-DISCREPANCY-UTEP-1933-34-008-CBBG-0209429-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was FORCE_NEW
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0209429`

### 22. CONDITIONAL-DISCREPANCY-UTEP-1933-34-015-CBBG-0097238-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: texas-tech vs utep
- Dates: source [unknown]; canonical 1934-01-17
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-tech 1934-01-17: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was FORCE_NEW
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0097238`

### 23. DISCREPANCY-UTEP-1933-34-016-SITE_TYPE

- Category: discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Accepted target curated SOURCE_PROGRAM_HOME and Holliday Hall El Paso TX; reciprocal UNKNOWN supplies no contradictory site. Source Arizona State L 24-67 (p.125). Propagate supported site, not inferred geography.

### 24. IDENTITY-UTEP-1933-34-017

- Category: identity
- Matchup: utep vs arizona-state
- Date: [unknown]
- Field: game_identity
- Source value: `date=[unknown]; score=29-64`
- Canonical value: `CBBG-0209429`
- Evidence: CBBG-0209429 1933-1934 [unknown] 67-24 sources=arizona-state
- Recommended: `REVIEW_REQUIRED`
- Decision: `FORCE_NEW`
- Basis: Same occupied candidate; accepted distinct 29-64 HOME row remains separate.

### 25. CONDITIONAL-DISCREPANCY-UTEP-1933-34-017-CBBG-0209429-SCORE

- Category: conditional_discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: score
- Source value: `64-29`
- Canonical value: `67-24`
- Evidence: arizona-state [unknown]: 67-24
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was FORCE_NEW
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0209429`

### 26. CONDITIONAL-DISCREPANCY-UTEP-1933-34-017-CBBG-0209429-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was FORCE_NEW
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0209429`

### 27. IDENTITY-UTEP-1935-36-005

- Category: identity
- Matchup: utep vs arizona
- Dates: source [unknown]; canonical 1936-01-17;1936-01-18
- Field: game_identity
- Source value: `date=[unknown]; score=16-53`
- Canonical value: `CBBG-0109554;CBBG-0109555`
- Evidence: CBBG-0109554 1935-1936 1936-01-17 54-16 sources=arizona; CBBG-0109555 1935-1936 1936-01-18 36-25 sources=arizona
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0109554`
- Basis: Reverse score one point apart, Arizona Jan 17 Tucson vs UTEP unknown date and visiting site; Jan 18 exact match fixed by 006.

### 28. CONDITIONAL-DISCREPANCY-UTEP-1935-36-005-CBBG-0109554-SCORE

- Category: discrepancy
- Matchup: arizona vs utep
- Dates: source [unknown]; canonical 1936-01-17
- Field: score
- Source value: `53-16`
- Canonical value: `54-16`
- Evidence: arizona 1936-01-17: 54-16
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target Arizona* L 16-53 p.126 supports 53-16; existing reciprocal arizona 1936-01-17: 54-16 supports 54-16. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0109554`

### 29. CONDITIONAL-DISCREPANCY-UTEP-1935-36-005-CBBG-0109555-SCORE

- Category: conditional_discrepancy
- Matchup: arizona vs utep
- Dates: source [unknown]; canonical 1936-01-18
- Field: score
- Source value: `53-16`
- Canonical value: `36-25`
- Evidence: arizona 1936-01-18: 36-25
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0109554
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0109555`

### 30. DISCREPANCY-UTEP-1936-37-005-SITE_TYPE

- Category: discrepancy
- Matchup: new-mexico vs utep
- Date: 1937-01-29
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: new-mexico 1937-01-29: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: UNM NM-1936-37-0011 explicitly at UTEP Jan 29; UTEP raw date/score agrees, host token absent. Accepted Holliday Hall principal chronology covers this date.

### 31. DISCREPANCY-UTEP-1936-37-006-SITE_TYPE

- Category: discrepancy
- Matchup: new-mexico vs utep
- Date: 1937-01-30
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: new-mexico 1937-01-30: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: UNM NM-1936-37-0012 explicitly at UTEP Jan 30; target raw date/score agrees, host token absent. Accepted Holliday Hall principal chronology covers this date.

### 32. DISCREPANCY-UTEP-1936-37-008-OVERTIME_PERIODS

- Category: discrepancy
- Matchup: texas-tech vs utep
- Date: 1937-02-03
- Field: overtime_periods
- Source value: `1`
- Canonical value: `0`
- Evidence: texas-tech 1937-02-03: 0
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Explicit target overtime token Texas Tech* L 25-28 (ot) p.126 versus reciprocal default zero. Positive literal OT evidence stronger than absent/zero unless independently contradicted.

### 33. DISCREPANCY-UTEP-1936-37-009-SITE_TYPE

- Category: discrepancy
- Matchup: new-mexico vs utep
- Date: 1937-02-09
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: new-mexico 1937-02-09: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: UNM NM-1936-37-0016 explicit Albuquerque HOME Feb 9; target raw host token absent; reciprocal Carlisle Gymnasium. Preserve conflicting target assertion.

### 34. DISCREPANCY-UTEP-1936-37-010-SITE_TYPE

- Category: discrepancy
- Matchup: new-mexico vs utep
- Date: 1937-02-08
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: new-mexico 1937-02-08: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: UNM NM-1936-37-0015 explicit Albuquerque HOME Feb 8; target raw host token absent; reciprocal Carlisle Gymnasium. Preserve conflicting target assertion.

### 35. DISCREPANCY-UTEP-1936-37-015-SITE_TYPE

- Category: discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Accepted target curated OPPONENT_HOME and explicitly preserved building uncertainty ; reciprocal UNKNOWN supplies no contradictory site. Source Arizona State* L 37-44 (p.126). Propagate supported site, not inferred geography.

### 36. DISCREPANCY-UTEP-1936-37-016-SITE_TYPE

- Category: discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Accepted target curated OPPONENT_HOME and explicitly preserved building uncertainty ; reciprocal UNKNOWN supplies no contradictory site. Source Arizona State* L 44-46 (p.126). Propagate supported site, not inferred geography.

### 37. DISCREPANCY-UTEP-1937-38-012-SITE_TYPE

- Category: discrepancy
- Matchup: arizona-state vs utep
- Dates: source 1938-02-07; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Accepted target curated OPPONENT_HOME and explicitly preserved building uncertainty ; reciprocal UNKNOWN supplies no contradictory site. Source 2/7 Arizona State* W 42-35 (p.126). Propagate supported site, not inferred geography.

### 38. DISCREPANCY-UTEP-1937-38-013-SITE_TYPE

- Category: discrepancy
- Matchup: arizona-state vs utep
- Dates: source 1938-02-08; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Accepted target curated OPPONENT_HOME and explicitly preserved building uncertainty ; reciprocal UNKNOWN supplies no contradictory site. Source 2/8 Arizona State* L 35-40 (p.126). Propagate supported site, not inferred geography.

### 39. DISCREPANCY-UTEP-1937-38-014-SITE_TYPE

- Category: discrepancy
- Matchup: arizona vs utep
- Date: 1938-02-18
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_B_HOME`
- Evidence: arizona 1938-02-18: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Target 2/18 at Arizona* L 31-47 remains researched UNKNOWN, not an assertion of opposite site; reciprocal arizona 1938-02-18: TEAM_B_HOME supplies known classification. Preserve target uncertainty and supported reciprocal site information.

### 40. DISCREPANCY-UTEP-1937-38-015-SITE_TYPE

- Category: discrepancy
- Matchup: arizona vs utep
- Date: 1938-02-19
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_B_HOME`
- Evidence: arizona 1938-02-19: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Target 2/19 at Arizona* L 40-44 remains researched UNKNOWN, not an assertion of opposite site; reciprocal arizona 1938-02-19: TEAM_B_HOME supplies known classification. Preserve target uncertainty and supported reciprocal site information.

### 41. DISCREPANCY-UTEP-1938-39-011-SITE_TYPE

- Category: discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Accepted target curated OPPONENT_HOME and explicitly preserved building uncertainty ; reciprocal UNKNOWN supplies no contradictory site. Source Arizona State W 57-35 (p.126). Propagate supported site, not inferred geography.

### 42. IDENTITY-UTEP-1938-39-012

- Category: identity
- Matchup: utep vs arizona-state
- Dates: source [unknown]; canonical [unknown];[unknown];[unknown];[unknown]
- Field: game_identity
- Source value: `date=[unknown]; score=37-43`
- Canonical value: `CBBG-0209476;CBBG-0209477;CBBG-0209478;CBBG-0209479`
- Evidence: CBBG-0209476 1938-1939 [unknown] 35-57 sources=arizona-state; CBBG-0209477 1938-1939 [unknown] 43-27 sources=arizona-state; CBBG-0209478 1938-1939 [unknown] 32-40 sources=arizona-state; CBBG-0209479 1938-1939 [unknown] 43-27 sources=arizona-state
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0209477`
- Basis: Coupled ASU sequence 009/010 then 013/014, exact-score fixed first member of each pair, second member target 012 away. Two identical ASU 43-27 entries have no site/date; source ordering supports provisional correspondence, not certain identity.

### 43. CONDITIONAL-DISCREPANCY-UTEP-1938-39-012-CBBG-0209476-SCORE

- Category: conditional_discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: score
- Source value: `43-37`
- Canonical value: `35-57`
- Evidence: arizona-state [unknown]: 35-57
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0209477
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0209476`

### 44. CONDITIONAL-DISCREPANCY-UTEP-1938-39-012-CBBG-0209476-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0209477
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0209476`

### 45. CONDITIONAL-DISCREPANCY-UTEP-1938-39-012-CBBG-0209476-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: result_winner_team_key
- Source value: `arizona-state`
- Canonical value: `utep`
- Evidence: arizona-state [unknown]: utep
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0209477
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0209476`

### 46. CONDITIONAL-DISCREPANCY-UTEP-1938-39-012-CBBG-0209477-SCORE

- Category: discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: score
- Source value: `43-37`
- Canonical value: `43-27`
- Evidence: arizona-state [unknown]: 43-27
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target Arizona State L 37-43 p.126 supports 43-37; existing reciprocal arizona-state [unknown]: 43-27 supports 43-27. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0209477`

### 47. CONDITIONAL-DISCREPANCY-UTEP-1938-39-012-CBBG-0209477-SITE_TYPE

- Category: discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Accepted target curated OPPONENT_HOME and explicitly preserved building uncertainty ; reciprocal UNKNOWN supplies no contradictory site. Source Arizona State L 37-43 (p.126). Propagate supported site, not inferred geography.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0209477`

### 48. CONDITIONAL-DISCREPANCY-UTEP-1938-39-012-CBBG-0209478-SCORE

- Category: conditional_discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: score
- Source value: `43-37`
- Canonical value: `32-40`
- Evidence: arizona-state [unknown]: 32-40
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0209477
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0209478`

### 49. CONDITIONAL-DISCREPANCY-UTEP-1938-39-012-CBBG-0209478-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0209477
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0209478`

### 50. CONDITIONAL-DISCREPANCY-UTEP-1938-39-012-CBBG-0209478-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: result_winner_team_key
- Source value: `arizona-state`
- Canonical value: `utep`
- Evidence: arizona-state [unknown]: utep
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0209477
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0209478`

### 51. CONDITIONAL-DISCREPANCY-UTEP-1938-39-012-CBBG-0209479-SCORE

- Category: conditional_discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: score
- Source value: `43-37`
- Canonical value: `43-27`
- Evidence: arizona-state [unknown]: 43-27
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0209477
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0209479`

### 52. CONDITIONAL-DISCREPANCY-UTEP-1938-39-012-CBBG-0209479-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0209477
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0209479`

### 53. DISCREPANCY-UTEP-1938-39-013-SITE_TYPE

- Category: discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Accepted target curated SOURCE_PROGRAM_HOME and Holliday Hall El Paso TX; reciprocal UNKNOWN supplies no contradictory site. Source Arizona State W 40-32 (p.126). Propagate supported site, not inferred geography.

### 54. IDENTITY-UTEP-1938-39-014

- Category: identity
- Matchup: utep vs arizona-state
- Dates: source [unknown]; canonical [unknown];[unknown];[unknown];[unknown]
- Field: game_identity
- Source value: `date=[unknown]; score=27-42`
- Canonical value: `CBBG-0209476;CBBG-0209477;CBBG-0209478;CBBG-0209479`
- Evidence: CBBG-0209476 1938-1939 [unknown] 35-57 sources=arizona-state; CBBG-0209477 1938-1939 [unknown] 43-27 sources=arizona-state; CBBG-0209478 1938-1939 [unknown] 32-40 sources=arizona-state; CBBG-0209479 1938-1939 [unknown] 43-27 sources=arizona-state
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0209479`
- Basis: Same coupled evidence, target 014 HOME and score 27-42 close to second reciprocal 43-27; no exact date or site proof. Swapping 9477/9479 remains plausible.

### 55. CONDITIONAL-DISCREPANCY-UTEP-1938-39-014-CBBG-0209476-SCORE

- Category: conditional_discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: score
- Source value: `42-27`
- Canonical value: `35-57`
- Evidence: arizona-state [unknown]: 35-57
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0209479
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0209476`

### 56. CONDITIONAL-DISCREPANCY-UTEP-1938-39-014-CBBG-0209476-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0209479
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0209476`

### 57. CONDITIONAL-DISCREPANCY-UTEP-1938-39-014-CBBG-0209476-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: result_winner_team_key
- Source value: `arizona-state`
- Canonical value: `utep`
- Evidence: arizona-state [unknown]: utep
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0209479
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0209476`

### 58. CONDITIONAL-DISCREPANCY-UTEP-1938-39-014-CBBG-0209477-SCORE

- Category: conditional_discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: score
- Source value: `42-27`
- Canonical value: `43-27`
- Evidence: arizona-state [unknown]: 43-27
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0209479
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0209477`

### 59. CONDITIONAL-DISCREPANCY-UTEP-1938-39-014-CBBG-0209477-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0209479
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0209477`

### 60. CONDITIONAL-DISCREPANCY-UTEP-1938-39-014-CBBG-0209478-SCORE

- Category: conditional_discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: score
- Source value: `42-27`
- Canonical value: `32-40`
- Evidence: arizona-state [unknown]: 32-40
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0209479
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0209478`

### 61. CONDITIONAL-DISCREPANCY-UTEP-1938-39-014-CBBG-0209478-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0209479
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0209478`

### 62. CONDITIONAL-DISCREPANCY-UTEP-1938-39-014-CBBG-0209478-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: result_winner_team_key
- Source value: `arizona-state`
- Canonical value: `utep`
- Evidence: arizona-state [unknown]: utep
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0209479
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0209478`

### 63. CONDITIONAL-DISCREPANCY-UTEP-1938-39-014-CBBG-0209479-SCORE

- Category: discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: score
- Source value: `42-27`
- Canonical value: `43-27`
- Evidence: arizona-state [unknown]: 43-27
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target Arizona State L 27-42 p.126 supports 42-27; existing reciprocal arizona-state [unknown]: 43-27 supports 43-27. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0209479`

### 64. CONDITIONAL-DISCREPANCY-UTEP-1938-39-014-CBBG-0209479-SITE_TYPE

- Category: discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Accepted target curated SOURCE_PROGRAM_HOME and Holliday Hall El Paso TX; reciprocal UNKNOWN supplies no contradictory site. Source Arizona State L 27-42 (p.126). Propagate supported site, not inferred geography.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0209479`

### 65. DISCREPANCY-UTEP-1939-40-009-SITE_TYPE

- Category: discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Accepted target curated SOURCE_PROGRAM_HOME and Holliday Hall El Paso TX; reciprocal UNKNOWN supplies no contradictory site. Source Arizona State W 65-49 (p.126). Propagate supported site, not inferred geography.

### 66. DISCREPANCY-UTEP-1939-40-010-SITE_TYPE

- Category: discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Accepted target curated SOURCE_PROGRAM_HOME and Holliday Hall El Paso TX; reciprocal UNKNOWN supplies no contradictory site. Source Arizona State W 63-46 (p.126). Propagate supported site, not inferred geography.

### 67. IDENTITY-UTEP-1939-40-012

- Category: identity
- Matchup: utep vs new-mexico
- Dates: source [unknown]; canonical 1940-01-08;1940-01-09;1940-02-05;1940-02-06
- Field: game_identity
- Source value: `date=[unknown]; score=62-53`
- Canonical value: `CBBG-0222910;CBBG-0222911;CBBG-0222917;CBBG-0222918`
- Evidence: CBBG-0222910 1939-1940 1940-01-08 49-57 sources=new-mexico; CBBG-0222911 1939-1940 1940-01-09 55-62 sources=new-mexico; CBBG-0222917 1939-1940 1940-02-05 37-67 sources=new-mexico; CBBG-0222918 1939-1940 1940-02-06 36-62 sources=new-mexico
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0222911`
- Basis: Only free candidate, similar score and same visiting site, Jan 9 UNM 55-62. UTEP 62-53.

### 68. CONDITIONAL-DISCREPANCY-UTEP-1939-40-012-CBBG-0222910-SCORE

- Category: conditional_discrepancy
- Matchup: new-mexico vs utep
- Dates: source [unknown]; canonical 1940-01-08
- Field: score
- Source value: `53-62`
- Canonical value: `49-57`
- Evidence: new-mexico 1940-01-08: 49-57
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0222911
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0222910`

### 69. CONDITIONAL-DISCREPANCY-UTEP-1939-40-012-CBBG-0222911-SCORE

- Category: discrepancy
- Matchup: new-mexico vs utep
- Dates: source [unknown]; canonical 1940-01-09
- Field: score
- Source value: `53-62`
- Canonical value: `55-62`
- Evidence: new-mexico 1940-01-09: 55-62
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target New Mexico W 62-53 p.126 supports 53-62; existing reciprocal new-mexico 1940-01-09: 55-62 supports 55-62. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0222911`

### 70. CONDITIONAL-DISCREPANCY-UTEP-1939-40-012-CBBG-0222917-SCORE

- Category: conditional_discrepancy
- Matchup: new-mexico vs utep
- Dates: source [unknown]; canonical 1940-02-05
- Field: score
- Source value: `53-62`
- Canonical value: `37-67`
- Evidence: new-mexico 1940-02-05: 37-67
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0222911
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0222917`

### 71. CONDITIONAL-DISCREPANCY-UTEP-1939-40-012-CBBG-0222917-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: new-mexico vs utep
- Dates: source [unknown]; canonical 1940-02-05
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: new-mexico 1940-02-05: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0222911
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0222917`

### 72. CONDITIONAL-DISCREPANCY-UTEP-1939-40-012-CBBG-0222918-SCORE

- Category: conditional_discrepancy
- Matchup: new-mexico vs utep
- Dates: source [unknown]; canonical 1940-02-06
- Field: score
- Source value: `53-62`
- Canonical value: `36-62`
- Evidence: new-mexico 1940-02-06: 36-62
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0222911
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0222918`

### 73. CONDITIONAL-DISCREPANCY-UTEP-1939-40-012-CBBG-0222918-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: new-mexico vs utep
- Dates: source [unknown]; canonical 1940-02-06
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: new-mexico 1940-02-06: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0222911
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0222918`

### 74. DISCREPANCY-UTEP-1939-40-021-SITE_TYPE

- Category: discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Accepted target curated OPPONENT_HOME and explicitly preserved building uncertainty ; reciprocal UNKNOWN supplies no contradictory site. Source Arizona State L 39-41 (p.126). Propagate supported site, not inferred geography.

### 75. DISCREPANCY-UTEP-1939-40-022-SITE_TYPE

- Category: discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Accepted target curated OPPONENT_HOME and explicitly preserved building uncertainty ; reciprocal UNKNOWN supplies no contradictory site. Source Arizona State W 44-41 (p.126). Propagate supported site, not inferred geography.

### 76. DISCREPANCY-UTEP-1940-41-003-SITE_TYPE

- Category: discrepancy
- Matchup: new-mexico vs utep
- Date: 1940-12-12
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: new-mexico 1940-12-12: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: UNM NM-1940-41-0003 D12 at UTEP L36-63; target raw lacks host marker; accepted Holliday Hall principal chronology covers date.

### 77. DISCREPANCY-UTEP-1940-41-009-SITE_TYPE

- Category: discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Accepted target curated OPPONENT_HOME and explicitly preserved building uncertainty ; reciprocal UNKNOWN supplies no contradictory site. Source Arizona State W 55-50 (p.126). Propagate supported site, not inferred geography.

### 78. IDENTITY-UTEP-1940-41-014

- Category: identity
- Matchup: utep vs arizona
- Dates: source [unknown]; canonical [unknown];1941-02-10;1941-02-17
- Field: game_identity
- Source value: `date=[unknown]; score=50-62`
- Canonical value: `CBBG-0109652;CBBG-0109659;CBBG-0109661`
- Evidence: CBBG-0109652 1940-1941 [unknown] 44-55 sources=arizona; CBBG-0109659 1940-1941 1941-02-10 35-47 sources=arizona; CBBG-0109661 1940-1941 1941-02-17 62-54 sources=arizona
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0109661`
- Basis: Remaining candidate, Arizona host and same winner 62-54 vs UTEP 50-62; other two occupied.

### 79. CONDITIONAL-DISCREPANCY-UTEP-1940-41-014-CBBG-0109652-SCORE

- Category: conditional_discrepancy
- Matchup: arizona vs utep
- Date: [unknown]
- Field: score
- Source value: `62-50`
- Canonical value: `44-55`
- Evidence: arizona [unknown]: 44-55
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0109661
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0109652`

### 80. CONDITIONAL-DISCREPANCY-UTEP-1940-41-014-CBBG-0109652-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: arizona vs utep
- Date: [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: arizona [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0109661
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0109652`

### 81. CONDITIONAL-DISCREPANCY-UTEP-1940-41-014-CBBG-0109652-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: arizona vs utep
- Date: [unknown]
- Field: result_winner_team_key
- Source value: `arizona`
- Canonical value: `utep`
- Evidence: arizona [unknown]: utep
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0109661
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0109652`

### 82. CONDITIONAL-DISCREPANCY-UTEP-1940-41-014-CBBG-0109659-SCORE

- Category: conditional_discrepancy
- Matchup: arizona vs utep
- Dates: source [unknown]; canonical 1941-02-10
- Field: score
- Source value: `62-50`
- Canonical value: `35-47`
- Evidence: arizona 1941-02-10: 35-47
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0109661
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0109659`

### 83. CONDITIONAL-DISCREPANCY-UTEP-1940-41-014-CBBG-0109659-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: arizona vs utep
- Dates: source [unknown]; canonical 1941-02-10
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: arizona 1941-02-10: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0109661
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0109659`

### 84. CONDITIONAL-DISCREPANCY-UTEP-1940-41-014-CBBG-0109659-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: arizona vs utep
- Dates: source [unknown]; canonical 1941-02-10
- Field: result_winner_team_key
- Source value: `arizona`
- Canonical value: `utep`
- Evidence: arizona 1941-02-10: utep
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0109661
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0109659`

### 85. CONDITIONAL-DISCREPANCY-UTEP-1940-41-014-CBBG-0109661-SCORE

- Category: discrepancy
- Matchup: arizona vs utep
- Dates: source [unknown]; canonical 1941-02-17
- Field: score
- Source value: `62-50`
- Canonical value: `62-54`
- Evidence: arizona 1941-02-17: 62-54
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target at Arizona L 50-62 p.126 supports 62-50; existing reciprocal arizona 1941-02-17: 62-54 supports 62-54. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0109661`

### 86. DISCREPANCY-UTEP-1940-41-016-SITE_TYPE

- Category: discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Accepted target curated SOURCE_PROGRAM_HOME and Holliday Hall El Paso TX; reciprocal UNKNOWN supplies no contradictory site. Source Arizona State L 39-41 (p.126). Propagate supported site, not inferred geography.

### 87. DISCREPANCY-UTEP-1940-41-017-SITE_TYPE

- Category: discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Accepted target curated SOURCE_PROGRAM_HOME and Holliday Hall El Paso TX; reciprocal UNKNOWN supplies no contradictory site. Source Arizona State L 39-44 (p.126). Propagate supported site, not inferred geography.

### 88. DISCREPANCY-UTEP-1940-41-018-SITE_TYPE

- Category: discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Accepted target curated OPPONENT_HOME and explicitly preserved building uncertainty ; reciprocal UNKNOWN supplies no contradictory site. Source Arizona State L 31-42 (p.126). Propagate supported site, not inferred geography.

### 89. DISCREPANCY-UTEP-1940-41-019-SITE_TYPE

- Category: discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Accepted target curated SOURCE_PROGRAM_HOME and Holliday Hall El Paso TX; reciprocal UNKNOWN supplies no contradictory site. Source Arizona State L 41-44 (p.126). Propagate supported site, not inferred geography.

### 90. IDENTITY-UTEP-1941-42-007

- Category: identity
- Matchup: utep vs new-mexico
- Dates: source [unknown]; canonical 1942-01-09;1942-02-20
- Field: game_identity
- Source value: `date=[unknown]; score=33-56`
- Canonical value: `CBBG-0222940;CBBG-0222949`
- Evidence: CBBG-0222940 1941-1942 1942-01-09 42-38 sources=new-mexico; CBBG-0222949 1941-1942 1942-02-20 43-64 sources=new-mexico
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0222940`
- Basis: One free candidate with compatible visiting loss and opponent pairing; UNM 42-38 vs UTEP 33-56. Secondary indexed 1942 school yearbook transcription mentions 42-38 Lobos game but no game-specific date verified. https://doczz.net/doc/4042344/--digitalcommons%40utep-football . Provisional match, present large score disagreement explicitly.

### 91. CONDITIONAL-DISCREPANCY-UTEP-1941-42-007-CBBG-0222940-SCORE

- Category: discrepancy
- Matchup: new-mexico vs utep
- Dates: source [unknown]; canonical 1942-01-09
- Field: score
- Source value: `56-33`
- Canonical value: `42-38`
- Evidence: new-mexico 1942-01-09: 42-38
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target New Mexico L 33-56 p.126 supports 56-33; existing reciprocal new-mexico 1942-01-09: 42-38 supports 42-38. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0222940`

### 92. CONDITIONAL-DISCREPANCY-UTEP-1941-42-007-CBBG-0222949-SCORE

- Category: conditional_discrepancy
- Matchup: new-mexico vs utep
- Dates: source [unknown]; canonical 1942-02-20
- Field: score
- Source value: `56-33`
- Canonical value: `43-64`
- Evidence: new-mexico 1942-02-20: 43-64
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0222940
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0222949`

### 93. CONDITIONAL-DISCREPANCY-UTEP-1941-42-007-CBBG-0222949-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: new-mexico vs utep
- Dates: source [unknown]; canonical 1942-02-20
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: new-mexico 1942-02-20: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0222940
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0222949`

### 94. CONDITIONAL-DISCREPANCY-UTEP-1941-42-007-CBBG-0222949-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: new-mexico vs utep
- Dates: source [unknown]; canonical 1942-02-20
- Field: result_winner_team_key
- Source value: `new-mexico`
- Canonical value: `utep`
- Evidence: new-mexico 1942-02-20: utep
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0222940
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0222949`

### 95. DISCREPANCY-UTEP-1941-42-011-SITE_TYPE

- Category: discrepancy
- Matchup: arizona-state vs utep
- Dates: source 1942-02-07; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Accepted target curated OPPONENT_HOME and explicitly preserved building uncertainty ; reciprocal UNKNOWN supplies no contradictory site. Source 2/7 Arizona State L 28-36 (p.126). Propagate supported site, not inferred geography.

### 96. DISCREPANCY-UTEP-1941-42-013-SITE_TYPE

- Category: discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Accepted target curated OPPONENT_HOME and explicitly preserved building uncertainty ; reciprocal UNKNOWN supplies no contradictory site. Source at Arizona State L 40-51 (p.126). Propagate supported site, not inferred geography.

### 97. DISCREPANCY-UTEP-1942-43-009-SITE_TYPE

- Category: discrepancy
- Matchup: new-mexico vs utep
- Date: 1943-01-29
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: new-mexico 1943-01-29: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: UNM NM-1942-43-0008 Jan29 HOME Carlisle Gymnasium, reversed exact score; target undated lacks host token. Full four-game host inversion in UTEP series, prefer dated reciprocal site.

### 98. IDENTITY-UTEP-1942-43-010

- Category: identity
- Matchup: utep vs new-mexico
- Dates: source [unknown]; canonical 1943-01-29;1943-01-30;1943-02-12;1943-02-13
- Field: game_identity
- Source value: `date=[unknown]; score=58-32`
- Canonical value: `CBBG-0222957;CBBG-0222958;CBBG-0222961;CBBG-0222962`
- Evidence: CBBG-0222957 1942-1943 1943-01-29 48-58 sources=new-mexico; CBBG-0222958 1942-1943 1943-01-30 32-59 sources=new-mexico; CBBG-0222961 1942-1943 1943-02-12 53-57 sources=new-mexico; CBBG-0222962 1942-1943 1943-02-13 43-51 sources=new-mexico
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0222958`
- Basis: One remaining close-score win (58-32 vs reverse 59-32); whole series has reversed host assertions, Jan 29 and Feb 13 already fixed. UNM dated raw shows Jan 30 HOME. Do not silently preserve erroneous target HOME.

### 99. CONDITIONAL-DISCREPANCY-UTEP-1942-43-010-CBBG-0222957-SCORE

- Category: conditional_discrepancy
- Matchup: new-mexico vs utep
- Dates: source [unknown]; canonical 1943-01-29
- Field: score
- Source value: `32-58`
- Canonical value: `48-58`
- Evidence: new-mexico 1943-01-29: 48-58
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0222958
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0222957`

### 100. CONDITIONAL-DISCREPANCY-UTEP-1942-43-010-CBBG-0222957-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: new-mexico vs utep
- Dates: source [unknown]; canonical 1943-01-29
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: new-mexico 1943-01-29: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0222958
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0222957`

### 101. CONDITIONAL-DISCREPANCY-UTEP-1942-43-010-CBBG-0222958-SCORE

- Category: discrepancy
- Matchup: new-mexico vs utep
- Dates: source [unknown]; canonical 1943-01-30
- Field: score
- Source value: `32-58`
- Canonical value: `32-59`
- Evidence: new-mexico 1943-01-30: 32-59
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target New Mexico W 58-32 p.126 supports 32-58; existing reciprocal new-mexico 1943-01-30: 32-59 supports 32-59. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0222958`

### 102. CONDITIONAL-DISCREPANCY-UTEP-1942-43-010-CBBG-0222958-SITE_TYPE

- Category: discrepancy
- Matchup: new-mexico vs utep
- Dates: source [unknown]; canonical 1943-01-30
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: new-mexico 1943-01-30: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: UNM NM-1942-43-0009 Jan30 HOME Carlisle Gymnasium; near reverse score; series host inversion, target raw no host marker.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0222958`

### 103. CONDITIONAL-DISCREPANCY-UTEP-1942-43-010-CBBG-0222961-SCORE

- Category: conditional_discrepancy
- Matchup: new-mexico vs utep
- Dates: source [unknown]; canonical 1943-02-12
- Field: score
- Source value: `32-58`
- Canonical value: `53-57`
- Evidence: new-mexico 1943-02-12: 53-57
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0222958
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0222961`

### 104. CONDITIONAL-DISCREPANCY-UTEP-1942-43-010-CBBG-0222962-SCORE

- Category: conditional_discrepancy
- Matchup: new-mexico vs utep
- Dates: source [unknown]; canonical 1943-02-13
- Field: score
- Source value: `32-58`
- Canonical value: `43-51`
- Evidence: new-mexico 1943-02-13: 43-51
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0222958
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0222962`

### 105. IDENTITY-UTEP-1942-43-011

- Category: identity
- Matchup: utep vs new-mexico
- Dates: source [unknown]; canonical 1943-01-29;1943-01-30;1943-02-12;1943-02-13
- Field: game_identity
- Source value: `date=[unknown]; score=57-33`
- Canonical value: `CBBG-0222957;CBBG-0222958;CBBG-0222961;CBBG-0222962`
- Evidence: CBBG-0222957 1942-1943 1943-01-29 48-58 sources=new-mexico; CBBG-0222958 1942-1943 1943-01-30 32-59 sources=new-mexico; CBBG-0222961 1942-1943 1943-02-12 53-57 sources=new-mexico; CBBG-0222962 1942-1943 1943-02-13 43-51 sources=new-mexico
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0222961`
- Basis: Remaining win 57-33 vs reverse 57-53 OT. UNM dated raw explicitly at UTEP Feb 12 and OT; target away conflicts. Recommend match; separate site, score and overtime evidence handling, possible canonical-only HOME supplement.

### 106. CONDITIONAL-DISCREPANCY-UTEP-1942-43-011-CBBG-0222957-SCORE

- Category: conditional_discrepancy
- Matchup: new-mexico vs utep
- Dates: source [unknown]; canonical 1943-01-29
- Field: score
- Source value: `33-57`
- Canonical value: `48-58`
- Evidence: new-mexico 1943-01-29: 48-58
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0222961
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0222957`

### 107. CONDITIONAL-DISCREPANCY-UTEP-1942-43-011-CBBG-0222958-SCORE

- Category: conditional_discrepancy
- Matchup: new-mexico vs utep
- Dates: source [unknown]; canonical 1943-01-30
- Field: score
- Source value: `33-57`
- Canonical value: `32-59`
- Evidence: new-mexico 1943-01-30: 32-59
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0222961
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0222958`

### 108. CONDITIONAL-DISCREPANCY-UTEP-1942-43-011-CBBG-0222961-SCORE

- Category: discrepancy
- Matchup: new-mexico vs utep
- Dates: source [unknown]; canonical 1943-02-12
- Field: score
- Source value: `33-57`
- Canonical value: `53-57`
- Evidence: new-mexico 1943-02-12: 53-57
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target New Mexico W 57-33 p.126 supports 33-57; existing reciprocal new-mexico 1943-02-12: 53-57 supports 53-57. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0222961`

### 109. CONDITIONAL-DISCREPANCY-UTEP-1942-43-011-CBBG-0222961-SITE_TYPE

- Category: discrepancy
- Matchup: new-mexico vs utep
- Dates: source [unknown]; canonical 1943-02-12
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: new-mexico 1943-02-12: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: UNM NM-1942-43-0014 explicit Feb12 at UTEP, overtime, opposite site; target original no host marker. Preserve material score conflict; supported El Paso locality, unresolved transition building.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0222961`

### 110. CONDITIONAL-DISCREPANCY-UTEP-1942-43-011-CBBG-0222962-SCORE

- Category: conditional_discrepancy
- Matchup: new-mexico vs utep
- Dates: source [unknown]; canonical 1943-02-13
- Field: score
- Source value: `33-57`
- Canonical value: `43-51`
- Evidence: new-mexico 1943-02-13: 43-51
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0222961
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0222962`

### 111. CONDITIONAL-DISCREPANCY-UTEP-1942-43-011-CBBG-0222962-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: new-mexico vs utep
- Dates: source [unknown]; canonical 1943-02-13
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: new-mexico 1943-02-13: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0222961
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0222962`

### 112. DISCREPANCY-UTEP-1942-43-012-SITE_TYPE

- Category: discrepancy
- Matchup: new-mexico vs utep
- Date: 1943-02-13
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: new-mexico 1943-02-13: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: UNM NM-1942-43-0015 explicit Feb13 at UTEP, exact reverse score, whole-series host inversion; preserve target assertion and no unsupported building.

### 113. DISCREPANCY-UTEP-1942-43-017-GAME_TYPE

- Category: discrepancy
- Matchup: texas-tech vs utep
- Date: 1943-02-18
- Field: game_type
- Source value: `REGULAR_SEASON`
- Canonical value: `CONFERENCE_TOURNAMENT`
- Evidence: texas-tech 1943-02-18: CONFERENCE_TOURNAMENT
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Texas Tech accepted conference tournament designation, February 1943/ March 1946 tournament schedule context; target regular-season raw omits event. 1946 official record book p64 confirms Border Conference postseason tournament Albuquerque. 1943 accepted Texas Tech Stage3B overlay and tournament context https://mcubed.net/ncaab/yearly/azst/1943.shtml .

### 114. IDENTITY-UTEP-1945-46-004

- Category: identity
- Matchup: utep vs new-mexico
- Dates: source [unknown]; canonical 1946-01-11;1946-01-12;1946-02-11;1946-02-12
- Field: game_identity
- Source value: `date=[unknown]; score=38-68`
- Canonical value: `CBBG-0222991;CBBG-0222992;CBBG-0222998;CBBG-0222999`
- Evidence: CBBG-0222991 1945-1946 1946-01-11 63-38 sources=new-mexico; CBBG-0222992 1945-1946 1946-01-12 45-36 sources=new-mexico; CBBG-0222998 1945-1946 1946-02-11 61-27 sources=new-mexico; CBBG-0222999 1945-1946 1946-02-12 45-28 sources=new-mexico
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0222991`
- Basis: Only remaining candidate, UTEP home both records, 38-68 vs 38-63; Jan 11 UNM raw at UTEP.

### 115. CONDITIONAL-DISCREPANCY-UTEP-1945-46-004-CBBG-0222991-SCORE

- Category: discrepancy
- Matchup: new-mexico vs utep
- Dates: source [unknown]; canonical 1946-01-11
- Field: score
- Source value: `68-38`
- Canonical value: `63-38`
- Evidence: new-mexico 1946-01-11: 63-38
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target New Mexico L 38-68 p.126 supports 68-38; existing reciprocal new-mexico 1946-01-11: 63-38 supports 63-38. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0222991`

### 116. CONDITIONAL-DISCREPANCY-UTEP-1945-46-004-CBBG-0222992-SCORE

- Category: conditional_discrepancy
- Matchup: new-mexico vs utep
- Dates: source [unknown]; canonical 1946-01-12
- Field: score
- Source value: `68-38`
- Canonical value: `45-36`
- Evidence: new-mexico 1946-01-12: 45-36
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0222991
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0222992`

### 117. CONDITIONAL-DISCREPANCY-UTEP-1945-46-004-CBBG-0222998-SCORE

- Category: conditional_discrepancy
- Matchup: new-mexico vs utep
- Dates: source [unknown]; canonical 1946-02-11
- Field: score
- Source value: `68-38`
- Canonical value: `61-27`
- Evidence: new-mexico 1946-02-11: 61-27
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0222991
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0222998`

### 118. CONDITIONAL-DISCREPANCY-UTEP-1945-46-004-CBBG-0222998-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: new-mexico vs utep
- Dates: source [unknown]; canonical 1946-02-11
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: new-mexico 1946-02-11: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0222991
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0222998`

### 119. CONDITIONAL-DISCREPANCY-UTEP-1945-46-004-CBBG-0222999-SCORE

- Category: conditional_discrepancy
- Matchup: new-mexico vs utep
- Dates: source [unknown]; canonical 1946-02-12
- Field: score
- Source value: `68-38`
- Canonical value: `45-28`
- Evidence: new-mexico 1946-02-12: 45-28
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0222991
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0222999`

### 120. CONDITIONAL-DISCREPANCY-UTEP-1945-46-004-CBBG-0222999-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: new-mexico vs utep
- Dates: source [unknown]; canonical 1946-02-12
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: new-mexico 1946-02-12: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0222991
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0222999`

### 121. DISCREPANCY-UTEP-1945-46-009-SITE_TYPE

- Category: discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Accepted target curated SOURCE_PROGRAM_HOME and explicitly preserved building uncertainty El Paso TX; reciprocal UNKNOWN supplies no contradictory site. Source Arizona State L 26-46 (p.127). Propagate supported site, not inferred geography.

### 122. DISCREPANCY-UTEP-1945-46-015-SITE_TYPE

- Category: discrepancy
- Matchup: texas-tech vs utep
- Date: 1946-03-01
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `NEUTRAL`
- Evidence: texas-tech 1946-03-01: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Texas Tech record book identifies Border Conference tournament Albuquerque, not El Paso HOME; https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/texastech.com/documents/2023/6/27/Record_Book_-_2023__6-27-2023_.pdf#page=64

### 123. DISCREPANCY-UTEP-1945-46-015-GAME_TYPE

- Category: discrepancy
- Matchup: texas-tech vs utep
- Date: 1946-03-01
- Field: game_type
- Source value: `REGULAR_SEASON`
- Canonical value: `CONFERENCE_TOURNAMENT`
- Evidence: texas-tech 1946-03-01: CONFERENCE_TOURNAMENT
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Texas Tech accepted conference tournament designation, February 1943/ March 1946 tournament schedule context; target regular-season raw omits event. 1946 official record book p64 confirms Border Conference postseason tournament Albuquerque. 1943 accepted Texas Tech Stage3B overlay and tournament context https://mcubed.net/ncaab/yearly/azst/1943.shtml .

### 124. DISCREPANCY-UTEP-1946-47-002-SITE_TYPE

- Category: discrepancy
- Matchup: new-mexico vs utep
- Date: 1946-12-17
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: new-mexico 1946-12-17: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: UNM NM-1946-47-0003 D17 at UTEP exact reverse score; target raw lacks host token. Accepted El Paso geography; transition building unresolved.

### 125. DISCREPANCY-UTEP-1946-47-007-SITE_TYPE

- Category: discrepancy
- Matchup: new-mexico vs utep
- Date: 1947-01-15
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: new-mexico 1947-01-15: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: UNM NM-1946-47-0006 J15 UTEP HOME Carlisle Gymnasium; target raw lacks host token. Dated reciprocal stronger than inferred target HOME.

### 126. DISCREPANCY-UTEP-1946-47-016-SITE_TYPE

- Category: discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Accepted target curated SOURCE_PROGRAM_HOME and explicitly preserved building uncertainty El Paso TX; reciprocal UNKNOWN supplies no contradictory site. Source Arizona State W 61-55 (p.127). Propagate supported site, not inferred geography.

### 127. IDENTITY-UTEP-1946-47-019

- Category: identity
- Matchup: utep vs arizona-state
- Dates: source [unknown]; canonical [unknown];[unknown]
- Field: game_identity
- Source value: `date=[unknown]; score=60-54`
- Canonical value: `CBBG-0209579;CBBG-0209580`
- Evidence: CBBG-0209579 1946-1947 [unknown] 55-61 sources=arizona-state; CBBG-0209580 1946-1947 [unknown] 54-59 sources=arizona-state
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0209580`
- Basis: Close reverse score 60-54 vs 59-54, other game fixed; ASU site/date unknown.

### 128. CONDITIONAL-DISCREPANCY-UTEP-1946-47-019-CBBG-0209579-SCORE

- Category: conditional_discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: score
- Source value: `54-60`
- Canonical value: `55-61`
- Evidence: arizona-state [unknown]: 55-61
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0209580
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0209579`

### 129. CONDITIONAL-DISCREPANCY-UTEP-1946-47-019-CBBG-0209579-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0209580
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0209579`

### 130. CONDITIONAL-DISCREPANCY-UTEP-1946-47-019-CBBG-0209580-SCORE

- Category: discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: score
- Source value: `54-60`
- Canonical value: `54-59`
- Evidence: arizona-state [unknown]: 54-59
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target Arizona State W 60-54 p.127 supports 54-60; existing reciprocal arizona-state [unknown]: 54-59 supports 54-59. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0209580`

### 131. CONDITIONAL-DISCREPANCY-UTEP-1946-47-019-CBBG-0209580-SITE_TYPE

- Category: discrepancy
- Matchup: arizona-state vs utep
- Date: [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Accepted target curated OPPONENT_HOME and explicitly preserved building uncertainty ; reciprocal UNKNOWN supplies no contradictory site. Source Arizona State W 60-54 (p.127). Propagate supported site, not inferred geography.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0209580`

### 132. DISCREPANCY-UTEP-1947-48-012-SITE_TYPE

- Category: discrepancy
- Matchup: arizona-state vs utep
- Dates: source 1948-01-10; canonical [unknown]
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Accepted target curated SOURCE_PROGRAM_HOME and explicitly preserved building uncertainty El Paso TX; reciprocal UNKNOWN supplies no contradictory site. Source 1/10 Arizona State* W 75-53 (p.127). Propagate supported site, not inferred geography.

### 133. DISCREPANCY-UTEP-1947-48-013-SITE_TYPE

- Category: discrepancy
- Matchup: new-mexico vs utep
- Date: 1948-01-13
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_B_HOME`
- Evidence: new-mexico 1948-01-13: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Owner expressly approved retained UTEP HOME, El Paso TX, unknown building after diagnostic 0002. New Mexico NM-1947-48-0017 J13 at UTEP L 42-72 p.123 agrees with UTEP individual series history p.120 1948 W72-42H; UTEP year-by-year p.127 1/13 at New Mexico* W72-42 conflicts and remains preserved as frozen RESEARCHED_UNRESOLVED UNKNOWN. Established UTEP HOME geography supports El Paso TX; exact building unsupported. No source normalization.

### 134. DISCREPANCY-UTEP-1947-48-023-SITE_TYPE

- Category: discrepancy
- Matchup: arizona vs utep
- Date: 1948-02-14
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_B_HOME`
- Evidence: arizona 1948-02-14: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Owner ruling: UTEP HOME. Contemporary Associated Press report, Arizona Daily Star (Tucson), Sunday February 15, 1948, p.34, dateline 'EL PASO, Tex., Feb. 14.—(AP)—', reports Arizona's victory from Texas Mines that night. Owner-provided Newspapers.com screenshot IMG_6073.jpeg SHA-256 d4bba07e3be3dbe3e27d2da6664a7b8108ffc741df8afbbd07d7ee839abaf8fe. Together with Arizona record book F14 *at UTEP W 68-49, this supports retained canonical UTEP HOME and El Paso TX. UTEP frozen 2/14 at Arizona* L 49-68 and RESEARCHED_UNRESOLVED UNKNOWN remain unchanged. Exact building unsupported. Owner expressly selected UTEP HOME after diagnostic 0001; no source normalization.

### 135. IDENTITY-UTEP-1947-48-028

- Category: identity
- Matchup: utep vs arizona-state
- Dates: source 1948-02-26; canonical [unknown];[unknown]
- Field: game_identity
- Source value: `date=1948-02-26; score=49-68`
- Canonical value: `CBBG-0209588;CBBG-0209597`
- Evidence: CBBG-0209588 1947-1948 [unknown] 53-75 sources=arizona-state; CBBG-0209597 1947-1948 [unknown] 70-49 sources=arizona-state
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0209597`
- Basis: Close reverse score 49-68 vs 49-70, other game fixed; literal UTEP Feb 26 at Arizona State.

### 136. CONDITIONAL-DISCREPANCY-UTEP-1947-48-028-CBBG-0209588-SCORE

- Category: conditional_discrepancy
- Matchup: arizona-state vs utep
- Dates: source 1948-02-26; canonical [unknown]
- Field: score
- Source value: `68-49`
- Canonical value: `53-75`
- Evidence: arizona-state [unknown]: 53-75
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0209597
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0209588`

### 137. CONDITIONAL-DISCREPANCY-UTEP-1947-48-028-CBBG-0209588-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: arizona-state vs utep
- Dates: source 1948-02-26; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0209597
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0209588`

### 138. CONDITIONAL-DISCREPANCY-UTEP-1947-48-028-CBBG-0209588-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: arizona-state vs utep
- Dates: source 1948-02-26; canonical [unknown]
- Field: result_winner_team_key
- Source value: `arizona-state`
- Canonical value: `utep`
- Evidence: arizona-state [unknown]: utep
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0209597
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0209588`

### 139. CONDITIONAL-DISCREPANCY-UTEP-1947-48-028-CBBG-0209597-SCORE

- Category: discrepancy
- Matchup: arizona-state vs utep
- Dates: source 1948-02-26; canonical [unknown]
- Field: score
- Source value: `68-49`
- Canonical value: `70-49`
- Evidence: arizona-state [unknown]: 70-49
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target 2/26 at Arizona State* L 49-68 p.127 supports 68-49; existing reciprocal arizona-state [unknown]: 70-49 supports 70-49. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0209597`

### 140. CONDITIONAL-DISCREPANCY-UTEP-1947-48-028-CBBG-0209597-SITE_TYPE

- Category: discrepancy
- Matchup: arizona-state vs utep
- Dates: source 1948-02-26; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Accepted target curated OPPONENT_HOME and explicitly preserved building uncertainty ; reciprocal UNKNOWN supplies no contradictory site. Source 2/26 at Arizona State* L 49-68 (p.127). Propagate supported site, not inferred geography.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0209597`

### 141. DISCREPANCY-UTEP-1948-49-018-OVERTIME_PERIODS

- Category: discrepancy
- Matchup: arizona vs utep
- Date: 1949-02-28
- Field: overtime_periods
- Source value: `2`
- Canonical value: `1`
- Evidence: arizona 1949-02-28: 1
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target 2/28 Arizona* W 70-69 (2ot) p.127 supports 2; existing reciprocal arizona 1949-02-28: 1 supports 1. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.

### 142. DISCREPANCY-UTEP-1949-50-001-SITE_TYPE

- Category: discrepancy
- Matchup: arizona-state vs utep
- Dates: source 1949-12-01; canonical [unknown]
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Accepted target curated SOURCE_PROGRAM_HOME and explicitly preserved building uncertainty El Paso TX; reciprocal UNKNOWN supplies no contradictory site. Source 12/1 #Arizona State W 67-61 (p.127). Propagate supported site, not inferred geography.

### 143. DISCREPANCY-UTEP-1949-50-014-SITE_TYPE

- Category: discrepancy
- Matchup: arizona-state vs utep
- Dates: source 1950-01-10; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Accepted target curated OPPONENT_HOME and explicitly preserved building uncertainty ; reciprocal UNKNOWN supplies no contradictory site. Source 1/10 at Arizona State* L 58-80 (p.127). Propagate supported site, not inferred geography.

### 144. IDENTITY-UTEP-1949-50-026

- Category: identity
- Matchup: utep vs texas-tech
- Dates: source 1950-02-22; canonical 1950-01-05;1950-02-24
- Field: game_identity
- Source value: `date=1950-02-22; score=49-67`
- Canonical value: `CBBG-0097606;CBBG-0097618`
- Evidence: CBBG-0097606 1949-1950 1950-01-05 59-58 sources=texas-tech; CBBG-0097618 1949-1950 1950-02-24 67-49 sources=texas-tech
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0097618`
- Basis: Exact reverse score and host, other candidate fixed; Feb 22 vs Feb 24 date conflict.

### 145. CONDITIONAL-DISCREPANCY-UTEP-1949-50-026-CBBG-0097606-GAME_DATE

- Category: conditional_discrepancy
- Matchup: texas-tech vs utep
- Dates: source 1950-02-22; canonical 1950-01-05
- Field: game_date
- Source value: `1950-02-22`
- Canonical value: `1950-01-05`
- Evidence: texas-tech 1950-01-05: 1950-01-05
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0097618
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0097606`

### 146. CONDITIONAL-DISCREPANCY-UTEP-1949-50-026-CBBG-0097606-SCORE

- Category: conditional_discrepancy
- Matchup: texas-tech vs utep
- Dates: source 1950-02-22; canonical 1950-01-05
- Field: score
- Source value: `67-49`
- Canonical value: `59-58`
- Evidence: texas-tech 1950-01-05: 59-58
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0097618
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0097606`

### 147. CONDITIONAL-DISCREPANCY-UTEP-1949-50-026-CBBG-0097606-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: texas-tech vs utep
- Dates: source 1950-02-22; canonical 1950-01-05
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-tech 1950-01-05: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0097618
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0097606`

### 148. CONDITIONAL-DISCREPANCY-UTEP-1949-50-026-CBBG-0097618-GAME_DATE

- Category: discrepancy
- Matchup: texas-tech vs utep
- Dates: source 1950-02-22; canonical 1950-02-24
- Field: game_date
- Source value: `1950-02-22`
- Canonical value: `1950-02-24`
- Evidence: texas-tech 1950-02-24: 1950-02-24
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target 2/22 at Texas Tech* L 49-67 p.127 supports 1950-02-22; existing reciprocal texas-tech 1950-02-24: 1950-02-24 supports 1950-02-24. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0097618`

### 149. DISCREPANCY-UTEP-1949-50-029-SITE_TYPE

- Category: discrepancy
- Matchup: arizona-state vs utep
- Dates: source 1950-03-01; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: arizona-state [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Accepted target curated OPPONENT_HOME and explicitly preserved building uncertainty ; reciprocal UNKNOWN supplies no contradictory site. Source 3/1 Arizona State* L 59-73 (p.127). Propagate supported site, not inferred geography.

### 150. IDENTITY-UTEP-1950-51-018

- Category: identity
- Matchup: utep vs texas-tech
- Dates: source 1951-02-08; canonical 1951-02-04;1951-02-20
- Field: game_identity
- Source value: `date=1951-02-08; score=80-76`
- Canonical value: `CBBG-0097639;CBBG-0097645`
- Evidence: CBBG-0097639 1950-1951 1951-02-04 76-80 sources=texas-tech; CBBG-0097645 1950-1951 1951-02-20 67-49 sources=texas-tech
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0097639`
- Basis: Exact reverse score and host, other candidate fixed; Feb 8 vs Feb 4 date conflict.

### 151. CONDITIONAL-DISCREPANCY-UTEP-1950-51-018-CBBG-0097639-GAME_DATE

- Category: discrepancy
- Matchup: texas-tech vs utep
- Dates: source 1951-02-08; canonical 1951-02-04
- Field: game_date
- Source value: `1951-02-08`
- Canonical value: `1951-02-04`
- Evidence: texas-tech 1951-02-04: 1951-02-04
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target 2/8 Texas Tech* W 80-76 p.127 supports 1951-02-08; existing reciprocal texas-tech 1951-02-04: 1951-02-04 supports 1951-02-04. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0097639`

### 152. CONDITIONAL-DISCREPANCY-UTEP-1950-51-018-CBBG-0097645-GAME_DATE

- Category: conditional_discrepancy
- Matchup: texas-tech vs utep
- Dates: source 1951-02-08; canonical 1951-02-20
- Field: game_date
- Source value: `1951-02-08`
- Canonical value: `1951-02-20`
- Evidence: texas-tech 1951-02-20: 1951-02-20
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0097639
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0097645`

### 153. CONDITIONAL-DISCREPANCY-UTEP-1950-51-018-CBBG-0097645-SCORE

- Category: conditional_discrepancy
- Matchup: texas-tech vs utep
- Dates: source 1951-02-08; canonical 1951-02-20
- Field: score
- Source value: `76-80`
- Canonical value: `67-49`
- Evidence: texas-tech 1951-02-20: 67-49
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0097639
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0097645`

### 154. CONDITIONAL-DISCREPANCY-UTEP-1950-51-018-CBBG-0097645-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: texas-tech vs utep
- Dates: source 1951-02-08; canonical 1951-02-20
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: texas-tech 1951-02-20: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0097639
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0097645`

### 155. CONDITIONAL-DISCREPANCY-UTEP-1950-51-018-CBBG-0097645-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: texas-tech vs utep
- Dates: source 1951-02-08; canonical 1951-02-20
- Field: result_winner_team_key
- Source value: `utep`
- Canonical value: `texas-tech`
- Evidence: texas-tech 1951-02-20: texas-tech
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0097639
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0097645`

### 156. DISCREPANCY-UTEP-1951-52-025-SCORE

- Category: discrepancy
- Matchup: new-mexico vs utep
- Date: 1952-03-01
- Field: score
- Source value: `74-69`
- Canonical value: `73-69`
- Evidence: new-mexico 1952-03-01: 73-69
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target 3/1 New Mexico L 69-74 p.127 supports 74-69; existing reciprocal new-mexico 1952-03-01: 73-69 supports 73-69. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.

### 157. DISCREPANCY-UTEP-1952-53-004-SCORE

- Category: discrepancy
- Matchup: new-mexico vs utep
- Date: 1952-12-12
- Field: score
- Source value: `76-65`
- Canonical value: `76-66`
- Evidence: new-mexico 1952-12-12: 76-66
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target 12/12 New Mexico L 65-76 p.127 supports 76-65; existing reciprocal new-mexico 1952-12-12: 76-66 supports 76-66. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.

### 158. IDENTITY-UTEP-1952-53-023

- Category: identity
- Matchup: utep vs arizona-state
- Dates: source 1953-02-18; canonical 1953-01-13;1953-02-16
- Field: game_identity
- Source value: `date=1953-02-18; score=63-73`
- Canonical value: `CBBG-0111374;CBBG-0111380`
- Evidence: CBBG-0111374 1952-1953 1953-01-13 90-54 sources=arizona-state; CBBG-0111380 1952-1953 1953-02-16 73-64 sources=arizona-state
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0111380`
- Basis: Close reverse score and same HOME, other fixed; Feb 18 vs Feb 16 and 63-73 vs 64-73.

### 159. CONDITIONAL-DISCREPANCY-UTEP-1952-53-023-CBBG-0111374-GAME_DATE

- Category: conditional_discrepancy
- Matchup: arizona-state vs utep
- Dates: source 1953-02-18; canonical 1953-01-13
- Field: game_date
- Source value: `1953-02-18`
- Canonical value: `1953-01-13`
- Evidence: arizona-state 1953-01-13: 1953-01-13
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0111380
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0111374`

### 160. CONDITIONAL-DISCREPANCY-UTEP-1952-53-023-CBBG-0111374-SCORE

- Category: conditional_discrepancy
- Matchup: arizona-state vs utep
- Dates: source 1953-02-18; canonical 1953-01-13
- Field: score
- Source value: `73-63`
- Canonical value: `90-54`
- Evidence: arizona-state 1953-01-13: 90-54
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0111380
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0111374`

### 161. CONDITIONAL-DISCREPANCY-UTEP-1952-53-023-CBBG-0111374-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: arizona-state vs utep
- Dates: source 1953-02-18; canonical 1953-01-13
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: arizona-state 1953-01-13: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0111380
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0111374`

### 162. CONDITIONAL-DISCREPANCY-UTEP-1952-53-023-CBBG-0111380-GAME_DATE

- Category: discrepancy
- Matchup: arizona-state vs utep
- Dates: source 1953-02-18; canonical 1953-02-16
- Field: game_date
- Source value: `1953-02-18`
- Canonical value: `1953-02-16`
- Evidence: arizona-state 1953-02-16: 1953-02-16
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target 2/18 Arizona State* L 63-73 p.127 supports 1953-02-18; existing reciprocal arizona-state 1953-02-16: 1953-02-16 supports 1953-02-16. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0111380`

### 163. CONDITIONAL-DISCREPANCY-UTEP-1952-53-023-CBBG-0111380-SCORE

- Category: discrepancy
- Matchup: arizona-state vs utep
- Dates: source 1953-02-18; canonical 1953-02-16
- Field: score
- Source value: `73-63`
- Canonical value: `73-64`
- Evidence: arizona-state 1953-02-16: 73-64
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target 2/18 Arizona State* L 63-73 p.127 supports 73-63; existing reciprocal arizona-state 1953-02-16: 73-64 supports 73-64. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0111380`

### 164. DISCREPANCY-UTEP-1954-55-015-SCORE

- Category: discrepancy
- Matchup: arizona-state vs utep
- Date: 1955-02-12
- Field: score
- Source value: `77-90`
- Canonical value: `90-77`
- Evidence: arizona-state 1955-02-12: 90-77
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Arizona State dated record and independent schedule show ASU 90-77 Feb12 1955 at Sun Devil Gymnasium https://www.sports-reference.com/cbb/schools/arizona-state/men/1955-schedule.html . UTEP opposite winner is preserved as conflicting evidence.

### 165. DISCREPANCY-UTEP-1954-55-015-RESULT_WINNER_TEAM_KEY

- Category: discrepancy
- Matchup: arizona-state vs utep
- Date: 1955-02-12
- Field: result_winner_team_key
- Source value: `utep`
- Canonical value: `arizona-state`
- Evidence: arizona-state 1955-02-12: arizona-state
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Arizona State dated record and independent schedule show ASU 90-77 Feb12 1955 at Sun Devil Gymnasium https://www.sports-reference.com/cbb/schools/arizona-state/men/1955-schedule.html . UTEP opposite winner is preserved as conflicting evidence.

### 166. DISCREPANCY-UTEP-1954-55-016-OVERTIME_PERIODS

- Category: discrepancy
- Matchup: arizona vs utep
- Date: 1955-02-14
- Field: overtime_periods
- Source value: `1`
- Canonical value: `0`
- Evidence: arizona 1955-02-14: 0
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Explicit target overtime token 2/14 at Arizona* W 60-58 (ot) p.128 versus reciprocal default zero. Positive literal OT evidence stronger than absent/zero unless independently contradicted.

### 167. DISCREPANCY-UTEP-1955-56-010-SCORE

- Category: discrepancy
- Matchup: new-mexico vs utep
- Date: 1955-12-30
- Field: score
- Source value: `93-86`
- Canonical value: `93-85`
- Evidence: new-mexico 1955-12-30: 93-85
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target 12/30 at New Mexico L 86-93 (ot) p.128 supports 93-86; existing reciprocal new-mexico 1955-12-30: 93-85 supports 93-85. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.

### 168. DISCREPANCY-UTEP-1955-56-011-OVERTIME_PERIODS

- Category: discrepancy
- Matchup: arizona-state vs utep
- Date: 1956-01-06
- Field: overtime_periods
- Source value: `1`
- Canonical value: `0`
- Evidence: arizona-state 1956-01-06: 0
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Explicit target overtime token 1/6 Arizona State* L 72-74 (ot) p.128 versus reciprocal default zero. Positive literal OT evidence stronger than absent/zero unless independently contradicted.

### 169. DISCREPANCY-UTEP-1956-57-010-SITE_TYPE

- Category: discrepancy
- Matchup: new-mexico vs utep
- Date: 1956-12-28
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `NEUTRAL`
- Evidence: new-mexico 1956-12-28: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: UNM NM-1956-57-0010 D28 vs UTEP at Canyon TX neutral; target unmarked home and default Coliseum not supported by event-specific location. Preserve opposing assertion.

### 170. DISCREPANCY-UTEP-1956-57-017-OVERTIME_PERIODS

- Category: discrepancy
- Matchup: arizona-state vs utep
- Date: 1957-02-02
- Field: overtime_periods
- Source value: `1`
- Canonical value: `0`
- Evidence: arizona-state 1957-02-02: 0
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Explicit target overtime token 2/2 at Arizona State* L 88-89 (ot) p.128 versus reciprocal default zero. Positive literal OT evidence stronger than absent/zero unless independently contradicted.

### 171. DISCREPANCY-UTEP-1961-62-013-SCORE

- Category: discrepancy
- Matchup: arizona vs utep
- Date: 1962-01-13
- Field: score
- Source value: `55-57`
- Canonical value: `56-57`
- Evidence: arizona 1962-01-13: 56-57
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target 1/13 Arizona W 57-55 (ot) p.128 supports 55-57; existing reciprocal arizona 1962-01-13: 56-57 supports 56-57. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.

### 172. DISCREPANCY-UTEP-1963-64-020-SITE_TYPE

- Category: discrepancy
- Matchup: new-mexico vs utep
- Date: 1964-02-08
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: new-mexico 1964-02-08: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: UTEP raw explicitly at New Mexico; UTEP 2004-05 guide p28 explicitly W62-60 Albuquerque, corroborated by series schedule https://mcubed.net/ncaab/yearly/nm/1964.shtml . UNM raw incorrectly at UTEP; use supported Albuquerque venue only if existing exact identity and chronology support.

### 173. DISCREPANCY-UTEP-1963-64-026-POSTSEASON_ROUND

- Category: discrepancy
- Matchup: texas-a-m vs utep
- Date: 1964-03-09
- Field: postseason_round
- Source value: `R32`
- Canonical value: `Play-in`
- Evidence: texas-a-m 1964-03-09: Play-in
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: UTEP official NCAA results page77 labels March9 1964 First Round, before regional semifinals in 25-team bracket; frozen R32 classification retained, no R64 or modern play-in inference. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/utepathletics.com/documents/2024/11/4/2024-25MBB_RecordBook.pdf#page=77 . Existing Texas A&M Play-in representation is competing project interpretation; owner review required.

### 174. DISCREPANCY-UTEP-1964-65-020-GAME_DATE

- Category: discrepancy
- Matchup: arizona vs utep
- Dates: source 1965-02-05; canonical 1965-02-06
- Field: game_date
- Source value: `1965-02-05`
- Canonical value: `1965-02-06`
- Evidence: arizona 1965-02-06: 1965-02-06
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target 2/5 Arizona W 51-39 p.129 supports 1965-02-05; existing reciprocal arizona 1965-02-06: 1965-02-06 supports 1965-02-06. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.

### 175. DISCREPANCY-UTEP-1965-66-008-GAME_DATE

- Category: discrepancy
- Matchup: nevada vs utep
- Dates: source 1965-12-22; canonical 1965-12-21
- Field: game_date
- Source value: `1965-12-22`
- Canonical value: `1965-12-21`
- Evidence: nevada 1965-12-21: 1965-12-21
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target 12/22 ^Nevada W 86-49 p.129 supports 1965-12-22; existing reciprocal nevada 1965-12-21: 1965-12-21 supports 1965-12-21. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.

### 176. DISCREPANCY-UTEP-1965-66-008-SITE_TYPE

- Category: discrepancy
- Matchup: nevada vs utep
- Dates: source 1965-12-22; canonical 1965-12-21
- Field: site_type
- Source value: `NEUTRAL`
- Canonical value: `TEAM_B_HOME`
- Evidence: nevada 1965-12-21: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: UTEP accepted Rock Island Tournament neutral and locality, historical building residual; contemporary Dec23 Lawton Constitution https://gateway.okhistory.org/ark:/67531/metadc2034109/m1/8/ .

### 177. DISCREPANCY-UTEP-1965-66-017-SITE_TYPE

- Category: discrepancy
- Matchup: arizona vs utep
- Date: 1966-02-10
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_B_HOME`
- Evidence: arizona 1966-02-10: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Target 2/10 at Arizona W 81-72 remains researched UNKNOWN, not an assertion of opposite site; reciprocal arizona 1966-02-10: TEAM_B_HOME supplies known classification. Preserve target uncertainty and supported reciprocal site information.

### 178. DISCREPANCY-UTEP-1966-67-028-GAME_DATE

- Category: discrepancy
- Matchup: utep vs wyoming
- Dates: source 1967-03-18; canonical 1967-03-19
- Field: game_date
- Source value: `1967-03-18`
- Canonical value: `1967-03-19`
- Evidence: wyoming 1967-03-19: 1967-03-19
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target 3/18 +Wyoming W 69-67 p.129 supports 1967-03-18; existing reciprocal wyoming 1967-03-19: 1967-03-19 supports 1967-03-19. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.

### 179. DISCREPANCY-UTEP-1967-68-008-SCORE

- Category: discrepancy
- Matchup: loyola-chicago vs utep
- Date: 1967-12-28
- Field: score
- Source value: `68-76`
- Canonical value: `70-76`
- Evidence: loyola-chicago 1967-12-28: 70-76
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target 12/28 ΩLoyola W 76-68 p.129 supports 68-76; existing reciprocal loyola-chicago 1967-12-28: 70-76 supports 70-76. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.

### 180. DISCREPANCY-UTEP-1969-70-004-SCORE

- Category: discrepancy
- Matchup: smu vs utep
- Date: 1969-12-20
- Field: score
- Source value: `68-73`
- Canonical value: `69-73`
- Evidence: smu 1969-12-20: 69-73
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target 12/20 @SMU W 73-68 p.129 supports 68-73; existing reciprocal smu 1969-12-20: 69-73 supports 69-73. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.

### 181. DISCREPANCY-UTEP-1969-70-006-SCORE

- Category: discrepancy
- Matchup: missouri vs utep
- Date: 1969-12-23
- Field: score
- Source value: `78-98`
- Canonical value: `79-98`
- Evidence: missouri 1969-12-23: 79-98
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target 12/23 †Missouri W 98-78 p.129 supports 78-98; existing reciprocal missouri 1969-12-23: 79-98 supports 79-98. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.

### 182. DISCREPANCY-UTEP-1969-70-007-SCORE

- Category: discrepancy
- Matchup: smu vs utep
- Date: 1969-12-27
- Field: score
- Source value: `69-73`
- Canonical value: `82-86`
- Evidence: smu 1969-12-27: 82-86
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target 12/27 SMU W 73-69 p.129 supports 69-73; existing reciprocal smu 1969-12-27: 82-86 supports 82-86. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.

### 183. DISCREPANCY-UTEP-1970-71-007-SITE_TYPE

- Category: discrepancy
- Matchup: usc vs utep
- Date: 1970-12-19
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `NEUTRAL`
- Evidence: usc 1970-12-19: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: UTEP accepted dagger Sun Carnival home designation and Memorial Gym, USC raw generic vs with no site locality/building. Preserve accepted home host, no stronger contrary geographic evidence.

### 184. DISCREPANCY-UTEP-1971-72-019-SCORE

- Category: discrepancy
- Matchup: byu vs utep
- Date: 1972-02-05
- Field: score
- Source value: `57-54`
- Canonical value: `57-53`
- Evidence: byu 1972-02-05: 57-53
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target 2/5 at [10] BYU* L 54-57 p.130 supports 57-54; existing reciprocal byu 1972-02-05: 57-53 supports 57-53. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.

### 185. DISCREPANCY-UTEP-1971-72-023-GAME_DATE

- Category: discrepancy
- Matchup: arizona-state vs utep
- Dates: source 1972-02-24; canonical 1972-02-25
- Field: game_date
- Source value: `1972-02-24`
- Canonical value: `1972-02-25`
- Evidence: arizona-state 1972-02-25: 1972-02-25
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target 2/24 at Arizona State* L 74-77 p.130 supports 1972-02-24; existing reciprocal arizona-state 1972-02-25: 1972-02-25 supports 1972-02-25. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.

### 186. DISCREPANCY-UTEP-1972-73-020-SCORE

- Category: discrepancy
- Matchup: arizona-state vs utep
- Date: 1973-02-08
- Field: score
- Source value: `67-61`
- Canonical value: `72-57`
- Evidence: arizona-state 1973-02-08: 72-57
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: ASU February8 raw repeats Jan6 72-57 and Tempe host, distinct Feb8 game 67-61 Arizona State at Memorial Gym per both schedule sides https://www.sports-reference.com/cbb/schools/texas-el-paso/men/1973-schedule.html and https://www.sports-reference.com/cbb/schools/arizona-state/men/1973-schedule.html . Retain Feb8 identity, correct site and score.

### 187. DISCREPANCY-UTEP-1972-73-020-SITE_TYPE

- Category: discrepancy
- Matchup: arizona-state vs utep
- Date: 1973-02-08
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: arizona-state 1973-02-08: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: ASU February8 raw repeats Jan6 72-57 and Tempe host, distinct Feb8 game 67-61 Arizona State at Memorial Gym per both schedule sides https://www.sports-reference.com/cbb/schools/texas-el-paso/men/1973-schedule.html and https://www.sports-reference.com/cbb/schools/arizona-state/men/1973-schedule.html . Retain Feb8 identity, correct site and score.

### 188. DISCREPANCY-UTEP-1973-74-013-GAME_DATE

- Category: discrepancy
- Matchup: arizona-state vs utep
- Dates: source 1974-01-11; canonical 1974-01-10
- Field: game_date
- Source value: `1974-01-11`
- Canonical value: `1974-01-10`
- Evidence: arizona-state 1974-01-10: 1974-01-10
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target 1/11 at Arizona State* L 53-73 p.130 supports 1974-01-11; existing reciprocal arizona-state 1974-01-10: 1974-01-10 supports 1974-01-10. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.

### 189. DISCREPANCY-UTEP-1973-74-016-SITE_TYPE

- Category: discrepancy
- Matchup: colorado-state vs utep
- Date: 1974-01-25
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_B_HOME`
- Evidence: colorado-state 1974-01-25: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Target 1/25 at Colorado State* W 53-52 remains researched UNKNOWN, not an assertion of opposite site; reciprocal colorado-state 1974-01-25: TEAM_B_HOME supplies known classification. Preserve target uncertainty and supported reciprocal site information.

### 190. DISCREPANCY-UTEP-1973-74-017-SITE_TYPE

- Category: discrepancy
- Matchup: utep vs wyoming
- Date: 1974-01-26
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_A_HOME`
- Evidence: wyoming 1974-01-26: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Target 1/26 at Wyoming* W 68-38 remains researched UNKNOWN, not an assertion of opposite site; reciprocal wyoming 1974-01-26: TEAM_A_HOME supplies known classification. Preserve target uncertainty and supported reciprocal site information.

### 191. DISCREPANCY-UTEP-1974-75-019-SCORE

- Category: discrepancy
- Matchup: utep vs wyoming
- Date: 1975-02-14
- Field: score
- Source value: `64-54`
- Canonical value: `64-43`
- Evidence: wyoming 1975-02-14: 64-43
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target 2/14 at Wyoming* W 64-54 p.130 supports 64-54; existing reciprocal wyoming 1975-02-14: 64-43 supports 64-43. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.

### 192. DISCREPANCY-UTEP-1974-75-020-SCORE

- Category: discrepancy
- Matchup: colorado-state vs utep
- Date: 1975-02-15
- Field: score
- Source value: `60-61`
- Canonical value: `57-60`
- Evidence: colorado-state 1975-02-15: 57-60
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target 2/15 at Colorado State* W 61-60 p.130 supports 60-61; existing reciprocal colorado-state 1975-02-15: 57-60 supports 57-60. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.

### 193. DISCREPANCY-UTEP-1976-77-025-GAME_DATE

- Category: discrepancy
- Matchup: colorado-state vs utep
- Dates: source 1977-03-03; canonical 1977-03-04
- Field: game_date
- Source value: `1977-03-03`
- Canonical value: `1977-03-04`
- Evidence: colorado-state 1977-03-04: 1977-03-04
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target 3/3 at Colorado State* L 57-82 p.130 supports 1977-03-03; existing reciprocal colorado-state 1977-03-04: 1977-03-04 supports 1977-03-04. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.

### 194. DISCREPANCY-UTEP-1977-78-018-SCORE

- Category: discrepancy
- Matchup: colorado-state vs utep
- Date: 1978-02-02
- Field: score
- Source value: `65-49`
- Canonical value: `56-49`
- Evidence: colorado-state 1978-02-02: 56-49
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target 2/2 at Colorado State* L 49-65 p.131 supports 65-49; existing reciprocal colorado-state 1978-02-02: 56-49 supports 56-49. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.

### 195. DISCREPANCY-UTEP-1978-79-025-GAME_DATE

- Category: discrepancy
- Matchup: unlv vs utep
- Dates: source 1979-02-24; canonical 1979-02-25
- Field: game_date
- Source value: `1979-02-24`
- Canonical value: `1979-02-25`
- Evidence: unlv 1979-02-25: 1979-02-25
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target 2/24 UNLV L 66-68 p.131 supports 1979-02-24; existing reciprocal unlv 1979-02-25: 1979-02-25 supports 1979-02-25. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.

### 196. DISCREPANCY-UTEP-1980-81-011-GAME_DATE

- Category: discrepancy
- Matchup: utep vs villanova
- Dates: source 1980-12-29; canonical 1980-12-30
- Field: game_date
- Source value: `1980-12-29`
- Canonical value: `1980-12-30`
- Evidence: villanova 1980-12-30: 1980-12-30
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target 12/29 †Villanova L 41-43 p.131 supports 1980-12-29; existing reciprocal villanova 1980-12-30: 1980-12-30 supports 1980-12-30. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.

### 197. DISCREPANCY-UTEP-1981-82-008-SITE_TYPE

- Category: discrepancy
- Matchup: georgia-tech vs utep
- Date: 1981-12-18
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `NEUTRAL`
- Evidence: georgia-tech 1981-12-18: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: UTEP accepted home event notation and Don Haskins; GT neutral event tag but confirms El Paso; host at actual home facility supports HOME under accepted project rule.

### 198. DISCREPANCY-UTEP-1981-82-023-SCORE

- Category: discrepancy
- Matchup: utep vs wyoming
- Date: 1982-02-13
- Field: score
- Source value: `43-37`
- Canonical value: `45-37`
- Evidence: wyoming 1982-02-13: 45-37
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target 2/13 at Wyoming* W 43-37 p.131 supports 43-37; existing reciprocal wyoming 1982-02-13: 45-37 supports 45-37. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.

### 199. DISCREPANCY-UTEP-1982-83-010-SITE_TYPE

- Category: discrepancy
- Matchup: clemson vs utep
- Date: 1982-12-29
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `NEUTRAL`
- Evidence: clemson 1982-12-29: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Target 12/29 †Clemson W 69-59 remains researched UNKNOWN, not an assertion of opposite site; reciprocal clemson 1982-12-29: NEUTRAL supplies known classification. Preserve target uncertainty and supported reciprocal site information.

### 200. DISCREPANCY-UTEP-1982-83-024-SCORE

- Category: discrepancy
- Matchup: new-mexico vs utep
- Date: 1983-02-19
- Field: score
- Source value: `50-61`
- Canonical value: `51-60`
- Evidence: new-mexico 1983-02-19: 51-60
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target 2/19 at New Mexico* W 61-50 p.131 supports 50-61; existing reciprocal new-mexico 1983-02-19: 51-60 supports 51-60. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.

### 201. DISCREPANCY-UTEP-1982-83-026-GAME_DATE

- Category: discrepancy
- Matchup: byu vs utep
- Dates: source 1983-02-26; canonical 1983-02-27
- Field: game_date
- Source value: `1983-02-26`
- Canonical value: `1983-02-27`
- Evidence: byu 1983-02-27: 1983-02-27
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target 2/26 BYU* L 54-58 p.131 supports 1983-02-26; existing reciprocal byu 1983-02-27: 1983-02-27 supports 1983-02-27. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.

### 202. DISCREPANCY-UTEP-1983-84-009-SITE_TYPE

- Category: discrepancy
- Matchup: michigan vs utep
- Date: 1983-12-27
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `NEUTRAL`
- Evidence: michigan 1983-12-27: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Target 12/27 †[15] Michigan W 72-71 remains researched UNKNOWN, not an assertion of opposite site; reciprocal michigan 1983-12-27: NEUTRAL supplies known classification. Preserve target uncertainty and supported reciprocal site information.

### 203. DISCREPANCY-UTEP-1983-84-021-SCORE

- Category: discrepancy
- Matchup: byu vs utep
- Date: 1984-02-04
- Field: score
- Source value: `77-85`
- Canonical value: `77-86`
- Evidence: byu 1984-02-04: 77-86
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target 2/4 BYU* W 85-77 p.131 supports 77-85; existing reciprocal byu 1984-02-04: 77-86 supports 77-86. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.

### 204. DISCREPANCY-UTEP-1985-86-011-GAME_DATE

- Category: discrepancy
- Matchup: ohio-state vs utep
- Dates: source 1985-12-28; canonical 1985-12-29
- Field: game_date
- Source value: `1985-12-28`
- Canonical value: `1985-12-29`
- Evidence: ohio-state 1985-12-29: 1985-12-29
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target 12/28 †Ohio State W 58-57 p.132 supports 1985-12-28; existing reciprocal ohio-state 1985-12-29: 1985-12-29 supports 1985-12-29. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.

### 205. DISCREPANCY-UTEP-1985-86-013-OVERTIME_PERIODS

- Category: discrepancy
- Matchup: byu vs utep
- Date: 1986-01-02
- Field: overtime_periods
- Source value: `1`
- Canonical value: `0`
- Evidence: byu 1986-01-02: 0
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Explicit target overtime token 1/2 BYU* W 69-64 (ot) p.132 versus reciprocal default zero. Positive literal OT evidence stronger than absent/zero unless independently contradicted.

### 206. DISCREPANCY-UTEP-1986-87-019-GAME_DATE

- Category: discrepancy
- Matchup: colorado-state vs utep
- Dates: source 1987-01-23; canonical 1987-01-22
- Field: game_date
- Source value: `1987-01-23`
- Canonical value: `1987-01-22`
- Evidence: colorado-state 1987-01-22: 1987-01-22
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target 1/23 Colorado State* W 74-70 (ot) p.132 supports 1987-01-23; existing reciprocal colorado-state 1987-01-22: 1987-01-22 supports 1987-01-22. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.

### 207. DISCREPANCY-UTEP-1987-88-029-OVERTIME_PERIODS

- Category: discrepancy
- Matchup: byu vs utep
- Date: 1988-03-05
- Field: overtime_periods
- Source value: `1`
- Canonical value: `2`
- Evidence: byu 1988-03-05: 2
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target 3/5 at [15] BYU* W 83-80 (ot) p.132 supports 1; existing reciprocal byu 1988-03-05: 2 supports 2. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.

### 208. DISCREPANCY-UTEP-1988-89-017-SCORE

- Category: discrepancy
- Matchup: san-diego-state vs utep
- Date: 1989-01-19
- Field: score
- Source value: `75-76`
- Canonical value: `65-76`
- Evidence: san-diego-state 1989-01-19: 65-76
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target 1/19 at San Diego State* W 76-75 p.132 supports 75-76; existing reciprocal san-diego-state 1989-01-19: 65-76 supports 65-76. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.

### 209. DISCREPANCY-UTEP-1990-91-026-SCORE

- Category: discrepancy
- Matchup: new-mexico vs utep
- Date: 1991-02-23
- Field: score
- Source value: `80-74`
- Canonical value: `80-73`
- Evidence: new-mexico 1991-02-23: 80-73
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target 2/23 at New Mexico* L 74-80 p.133 supports 80-74; existing reciprocal new-mexico 1991-02-23: 80-73 supports 80-73. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.

### 210. DISCREPANCY-UTEP-1991-92-024-SITE_TYPE

- Category: discrepancy
- Matchup: utep vs wyoming
- Date: 1992-02-20
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_A_HOME`
- Evidence: wyoming 1992-02-20: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Target 2/20 at Wyoming* W 74-72 (ot) remains researched UNKNOWN, not an assertion of opposite site; reciprocal wyoming 1992-02-20: TEAM_A_HOME supplies known classification. Preserve target uncertainty and supported reciprocal site information.

### 211. DISCREPANCY-UTEP-1994-95-005-GAME_DATE

- Category: discrepancy
- Matchup: arizona vs utep
- Dates: source 1994-12-17; canonical 1994-12-18
- Field: game_date
- Source value: `1994-12-17`
- Canonical value: `1994-12-18`
- Evidence: arizona 1994-12-18: 1994-12-18
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target 12/17 [7] Arizona L 61-75 p.133 supports 1994-12-17; existing reciprocal arizona 1994-12-18: 1994-12-18 supports 1994-12-18. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.

### 212. DISCREPANCY-UTEP-1994-95-011-GAME_DATE

- Category: discrepancy
- Matchup: fresno-state vs utep
- Dates: source 1995-01-04; canonical 1995-01-03
- Field: game_date
- Source value: `1995-01-04`
- Canonical value: `1995-01-03`
- Evidence: fresno-state 1995-01-03: 1995-01-03
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target 1/4 Fresno State* W 97-84 p.133 supports 1995-01-04; existing reciprocal fresno-state 1995-01-03: 1995-01-03 supports 1995-01-03. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.

### 213. DISCREPANCY-UTEP-1994-95-025-GAME_DATE

- Category: discrepancy
- Matchup: hawai-i vs utep
- Dates: source 1995-02-26; canonical 1995-02-25
- Field: game_date
- Source value: `1995-02-26`
- Canonical value: `1995-02-25`
- Evidence: hawai-i 1995-02-25: 1995-02-25
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target 2/26 Hawaii* W 69-64 p.133 supports 1995-02-26; existing reciprocal hawai-i 1995-02-25: 1995-02-25 supports 1995-02-25. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.

### 214. DISCREPANCY-UTEP-1995-96-008-SITE_TYPE

- Category: discrepancy
- Matchup: la-salle vs utep
- Date: 1995-12-27
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `NEUTRAL`
- Evidence: la-salle 1995-12-27: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: UTEP accepted home event notation and Don Haskins; LaSalle neutral event tag confirms El Paso; preserve target home facility/host under accepted project rule.

### 215. IDENTITY-UTEP-1995-96-011

- Category: identity
- Matchup: utep vs fresno-state
- Dates: source 1996-01-06; canonical 1996-01-04;1996-02-29
- Field: game_identity
- Source value: `date=1996-01-06; score=71-83`
- Canonical value: `CBBG-0179747;CBBG-0179756`
- Evidence: CBBG-0179747 1995-1996 1996-01-04 83-71 sources=fresno-state; CBBG-0179756 1995-1996 1996-02-29 88-87 sources=fresno-state
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0179747`
- Basis: Exact reverse score and host, other candidate fixed; Jan 6 vs Jan 4.

### 216. CONDITIONAL-DISCREPANCY-UTEP-1995-96-011-CBBG-0179747-GAME_DATE

- Category: discrepancy
- Matchup: fresno-state vs utep
- Dates: source 1996-01-06; canonical 1996-01-04
- Field: game_date
- Source value: `1996-01-06`
- Canonical value: `1996-01-04`
- Evidence: fresno-state 1996-01-04: 1996-01-04
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target 1/6 at Fresno State* L 71-83 p.133 supports 1996-01-06; existing reciprocal fresno-state 1996-01-04: 1996-01-04 supports 1996-01-04. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0179747`

### 217. CONDITIONAL-DISCREPANCY-UTEP-1995-96-011-CBBG-0179756-GAME_DATE

- Category: conditional_discrepancy
- Matchup: fresno-state vs utep
- Dates: source 1996-01-06; canonical 1996-02-29
- Field: game_date
- Source value: `1996-01-06`
- Canonical value: `1996-02-29`
- Evidence: fresno-state 1996-02-29: 1996-02-29
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0179747
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0179756`

### 218. CONDITIONAL-DISCREPANCY-UTEP-1995-96-011-CBBG-0179756-SCORE

- Category: conditional_discrepancy
- Matchup: fresno-state vs utep
- Dates: source 1996-01-06; canonical 1996-02-29
- Field: score
- Source value: `83-71`
- Canonical value: `88-87`
- Evidence: fresno-state 1996-02-29: 88-87
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0179747
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0179756`

### 219. CONDITIONAL-DISCREPANCY-UTEP-1995-96-011-CBBG-0179756-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: fresno-state vs utep
- Dates: source 1996-01-06; canonical 1996-02-29
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: fresno-state 1996-02-29: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0179747
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0179756`

### 220. DISCREPANCY-UTEP-1996-97-007-SCORE

- Category: discrepancy
- Matchup: iowa-state vs utep
- Date: 1996-12-22
- Field: score
- Source value: `59-48`
- Canonical value: `58-48`
- Evidence: iowa-state 1996-12-22: 58-48
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target 12/22 ^at [5] Iowa State L 48-59 p.133 supports 59-48; existing reciprocal iowa-state 1996-12-22: 58-48 supports 58-48. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.

### 221. DISCREPANCY-UTEP-1997-98-014-SCORE

- Category: discrepancy
- Matchup: air-force vs utep
- Date: 1998-01-15
- Field: score
- Source value: `58-69`
- Canonical value: `58-59`
- Evidence: air-force 1998-01-15: 58-59
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target 1/15 Air Force* W 69-58 p.134 supports 58-69; existing reciprocal air-force 1998-01-15: 58-59 supports 58-59. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.

### 222. DISCREPANCY-UTEP-2001-02-011-SITE_TYPE

- Category: discrepancy
- Matchup: ole-miss vs utep
- Date: 2001-12-22
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `NEUTRAL`
- Evidence: ole-miss 2001-12-22: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Ole Miss official boxscore identifies Don Haskins Center and SunClassic championship El Paso, matches UTEP accepted home host. https://olemisssports.com/sports/mens-basketball/stats/2001-02/utep/boxscore/2065

### 223. DISCREPANCY-UTEP-2003-04-024-SCORE

- Category: discrepancy
- Matchup: san-jose-state vs utep
- Date: 2004-02-19
- Field: score
- Source value: `62-65`
- Canonical value: `52-65`
- Evidence: san-jose-state 2004-02-19: 52-65
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target 2/19 San Jose State* W 65-62 p.135 supports 62-65; existing reciprocal san-jose-state 2004-02-19: 52-65 supports 52-65. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.

### 224. DISCREPANCY-UTEP-2005-06-018-SCORE

- Category: discrepancy
- Matchup: houston vs utep
- Date: 2006-02-01
- Field: score
- Source value: `63-57`
- Canonical value: `62-58`
- Evidence: houston 2006-02-01: 62-58
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Accepted target 2/1 at Houston* L 57-63 p.135 supports 63-57; existing reciprocal houston 2006-02-01: 62-58 supports 62-58. No stronger independently verified exact field evidence in bounded comparison. Preserve both assertions and explicit unresolved discrepancy; canonical value remains provisional, not new historical authority.

### 225. DISCREPANCY-UTEP-2007-08-012-SITE_TYPE

- Category: discrepancy
- Matchup: new-mexico vs utep
- Date: 2008-01-02
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: new-mexico 2008-01-02: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Both contemporary official recaps confirm El Paso Don Haskins Center, UTEP curated away conflicts. https://utepminers.com/news/2008/1/2/Lobos_Outlast_Miners_in_OT_86_85.aspx ; retain source assertion.

### 226. DISCREPANCY-UTEP-2010-11-035-GAME_TYPE

- Category: discrepancy
- Matchup: new-mexico vs utep
- Date: 2011-03-15
- Field: game_type
- Source value: `NIT`
- Canonical value: `POSTSEASON`
- Evidence: new-mexico 2011-03-15: POSTSEASON
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Official contemporary UTEP recap explicitly NIT opening round https://utepminers.com/news/2011/3/15/UTEP_Tripped_Up_at_New_Mexico_in_NIT_Opening_Round.aspx ; UNM raw likewise NIT. Specific NIT classification preferred over POSTSEASON.

### 227. DISCREPANCY-UTEP-2024-25-005-SCORE

- Category: discrepancy
- Matchup: san-jose-state vs utep
- Date: 2024-11-25
- Field: score
- Source value: `71-67`
- Canonical value: `71-65`
- Evidence: san-jose-state 2024-11-25: 71-65
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: UTEP contemporary recap and CUSA official box score confirm SJSU 71 UTEP 65; target 67 unsupported. https://utepminers.com/news/2024/11/25/mens-basketball-utep-mens-basketball-comeback-bid-falls-shy-in-71-65-loss-to-san-jose-state.aspx https://utepminers.com/sports/mens-basketball/stats/2024-25/san-jose-state/boxscore/11845

### 228. CONDITIONAL-DISCREPANCY-UTEP-1933-34-004-CBBG-0097247-SCORE

- Category: conditional_discrepancy
- Matchup: texas-tech vs utep
- Dates: source [unknown]; canonical 1934-02-22
- Field: score
- Source value: `34-20`
- Canonical value: `40-19`
- Evidence: texas-tech 1934-02-22: 40-19
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0097238
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0097247`

### 229. CONDITIONAL-DISCREPANCY-UTEP-1933-34-004-CBBG-0097247-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: texas-tech vs utep
- Dates: source [unknown]; canonical 1934-02-22
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_A_HOME`
- Evidence: texas-tech 1934-02-22: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0097238
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0097247`

### 230. CONDITIONAL-DISCREPANCY-UTEP-1933-34-004-CBBG-0097248-SCORE

- Category: conditional_discrepancy
- Matchup: texas-tech vs utep
- Dates: source [unknown]; canonical 1934-02-23
- Field: score
- Source value: `34-20`
- Canonical value: `36-18`
- Evidence: texas-tech 1934-02-23: 36-18
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0097238
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0097248`

### 231. CONDITIONAL-DISCREPANCY-UTEP-1933-34-004-CBBG-0097248-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: texas-tech vs utep
- Dates: source [unknown]; canonical 1934-02-23
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_A_HOME`
- Evidence: texas-tech 1934-02-23: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0097238
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0097248`

### 232. IDENTITY-UTEP-1933-34-004

- Category: identity
- Matchup: utep vs texas-tech
- Dates: source [unknown]; canonical 1934-01-17;1934-02-22;1934-02-23
- Field: game_identity
- Source value: `date=[unknown]; score=20-34`
- Canonical value: `CBBG-0097238;CBBG-0097247;CBBG-0097248`
- Evidence: Unsafe confident many-to-one target identity collision. Distinct target source rows independently matched CBBG-0097238: UTEP-1933-34-004: date=[unknown], score=20-34, site=UNKNOWN, type=REGULAR_SEASON | UTEP-1933-34-015: date=[unknown], score=20-34, site=UNKNOWN, type=REGULAR_SEASON. Existing canonical fields may be hybridized across these rows; identity must be chosen before field reconciliation. CBBG-0097238 1933-1934 1934-01-17 34-20 sources=texas-tech; Eligible existing alternatives: CBBG-0097238 1933-1934 1934-01-17 34-20 sources=texas-tech; CBBG-0097247 1933-1934 1934-02-22 40-19 sources=texas-tech; CBBG-0097248 1933-1934 1934-02-23 36-18 sources=texas-tech
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0097238`
- Basis: Coupled group: target 004 directly follows Jan 12/13 games in printed sequence, earlier than 015; Texas Tech Jan 17 away at UTEP 34-20 exact score. Later Texas Tech Feb 22/23 40-19 and 36-18. Provisional exact match for earlier row, not exact chronological proof. https://texastech.com/sports/2016/6/9/sports-m-baskbl-archive-text-m-baskbl-a-pastres-html

### 233. CONDITIONAL-DISCREPANCY-UTEP-1933-34-015-CBBG-0097247-SCORE

- Category: conditional_discrepancy
- Matchup: texas-tech vs utep
- Dates: source [unknown]; canonical 1934-02-22
- Field: score
- Source value: `34-20`
- Canonical value: `40-19`
- Evidence: texas-tech 1934-02-22: 40-19
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was FORCE_NEW
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0097247`

### 234. CONDITIONAL-DISCREPANCY-UTEP-1933-34-015-CBBG-0097247-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: texas-tech vs utep
- Dates: source [unknown]; canonical 1934-02-22
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_A_HOME`
- Evidence: texas-tech 1934-02-22: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was FORCE_NEW
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0097247`

### 235. CONDITIONAL-DISCREPANCY-UTEP-1933-34-015-CBBG-0097248-SCORE

- Category: conditional_discrepancy
- Matchup: texas-tech vs utep
- Dates: source [unknown]; canonical 1934-02-23
- Field: score
- Source value: `34-20`
- Canonical value: `36-18`
- Evidence: texas-tech 1934-02-23: 36-18
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was FORCE_NEW
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0097248`

### 236. CONDITIONAL-DISCREPANCY-UTEP-1933-34-015-CBBG-0097248-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: texas-tech vs utep
- Dates: source [unknown]; canonical 1934-02-23
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_A_HOME`
- Evidence: texas-tech 1934-02-23: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was FORCE_NEW
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0097248`

### 237. IDENTITY-UTEP-1933-34-015

- Category: identity
- Matchup: utep vs texas-tech
- Dates: source [unknown]; canonical 1934-01-17;1934-02-22;1934-02-23
- Field: game_identity
- Source value: `date=[unknown]; score=20-34`
- Canonical value: `CBBG-0097238;CBBG-0097247;CBBG-0097248`
- Evidence: Unsafe confident many-to-one target identity collision. Distinct target source rows independently matched CBBG-0097238: UTEP-1933-34-004: date=[unknown], score=20-34, site=UNKNOWN, type=REGULAR_SEASON | UTEP-1933-34-015: date=[unknown], score=20-34, site=UNKNOWN, type=REGULAR_SEASON. Existing canonical fields may be hybridized across these rows; identity must be chosen before field reconciliation. CBBG-0097238 1933-1934 1934-01-17 34-20 sources=texas-tech; Eligible existing alternatives: CBBG-0097238 1933-1934 1934-01-17 34-20 sources=texas-tech; CBBG-0097247 1933-1934 1934-02-22 40-19 sources=texas-tech; CBBG-0097248 1933-1934 1934-02-23 36-18 sources=texas-tech
- Recommended: `REVIEW_REQUIRED`
- Decision: `FORCE_NEW`
- Basis: Second frozen 20-34 row is separately printed much later. Cannot reuse Jan 17 identity; Feb 22/23 candidate scores differ and no decisive site/date. Recommend FORCE_NEW rather than arbitrarily bind to either; potential duplicate/canonical overcount explicitly owner-relevant, not assertion of a newly proved game.

### 238. CANONICAL-SITE-PATCH-CBBG-0097180

- Category: canonical_site_patch
- Matchup: texas-tech vs utep
- Dates: source [unknown]; canonical 1931-02-27
- Field: site_metadata
- Source value: `[no target source row]`
- Canonical value: `{"site_city":"","site_state":"","site_type":"TEAM_B_HOME","venue_id":"","venue_key":""}`
- Evidence: Canonical target-HOME game is preserved only by reciprocal assertion(s) from texas-tech; documented target HOME chronology yields 0 candidate physical venue(s): no uniquely covering HOME venue relationship. An explicit owner-reviewed site patch is required rather than a chronology guess.
- Recommended: `REVIEW_REQUIRED`
- Decision: `APPLY_CANONICAL_PATCH`
- Basis: Reciprocal assertion independently establishes UTEP HOME on 1931-02-27. Accepted target facility audit establishes El Paso TX home geography; exact physical building unsupported in pre-Holliday or 1942–51 transition. Apply locality only; no fabricated source assertion or venue. Conditional applicability remains controlled by permanent parser. schools/utep/source-notes.md principal HOME chronology.

### 239. CANONICAL-SITE-PATCH-CBBG-0097181

- Category: canonical_site_patch
- Matchup: texas-tech vs utep
- Dates: source [unknown]; canonical 1931-02-28
- Field: site_metadata
- Source value: `[no target source row]`
- Canonical value: `{"site_city":"","site_state":"","site_type":"TEAM_B_HOME","venue_id":"","venue_key":""}`
- Evidence: Canonical target-HOME game is preserved only by reciprocal assertion(s) from texas-tech; documented target HOME chronology yields 0 candidate physical venue(s): no uniquely covering HOME venue relationship. An explicit owner-reviewed site patch is required rather than a chronology guess.
- Recommended: `REVIEW_REQUIRED`
- Decision: `APPLY_CANONICAL_PATCH`
- Basis: Reciprocal assertion independently establishes UTEP HOME on 1931-02-28. Accepted target facility audit establishes El Paso TX home geography; exact physical building unsupported in pre-Holliday or 1942–51 transition. Apply locality only; no fabricated source assertion or venue. Conditional applicability remains controlled by permanent parser. schools/utep/source-notes.md principal HOME chronology.

### 240. CANONICAL-SITE-PATCH-CBBG-0222810

- Category: canonical_site_patch
- Matchup: new-mexico vs utep
- Dates: source [unknown]; canonical 1933-01-31
- Field: site_metadata
- Source value: `[no target source row]`
- Canonical value: `{"site_city":"","site_state":"","site_type":"TEAM_B_HOME","venue_id":"","venue_key":""}`
- Evidence: Canonical target-HOME game is preserved only by reciprocal assertion(s) from new-mexico; documented target HOME chronology yields 0 candidate physical venue(s): no uniquely covering HOME venue relationship. An explicit owner-reviewed site patch is required rather than a chronology guess.
- Recommended: `REVIEW_REQUIRED`
- Decision: `APPLY_CANONICAL_PATCH`
- Basis: Reciprocal assertion independently establishes UTEP HOME on 1933-01-31. Accepted target facility audit establishes El Paso TX home geography; exact physical building unsupported in pre-Holliday or 1942–51 transition. Apply locality only; no fabricated source assertion or venue. Conditional applicability remains controlled by permanent parser. schools/utep/source-notes.md principal HOME chronology.

### 241. CANONICAL-SITE-PATCH-CBBG-0222961

- Category: canonical_site_patch
- Matchup: new-mexico vs utep
- Dates: source [unknown]; canonical 1943-02-12
- Field: site_metadata
- Source value: `[no target source row]`
- Canonical value: `{"site_city":"El Paso","site_state":"TX","site_type":"TEAM_B_HOME","venue_id":"","venue_key":""}`
- Evidence: Canonical target-HOME game is preserved only by reciprocal assertion(s) from new-mexico; documented target HOME chronology yields 0 candidate physical venue(s): no uniquely covering HOME venue relationship. An explicit owner-reviewed site patch is required rather than a chronology guess. This review applies only if no pending target identity is approved as a match to this canonical game.
- Recommended: `REVIEW_REQUIRED`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because target identity was matched to this canonical game: UTEP-1942-43-011

### 242. CANONICAL-SITE-PATCH-CBBG-0222991

- Category: canonical_site_patch
- Matchup: new-mexico vs utep
- Dates: source [unknown]; canonical 1946-01-11
- Field: site_metadata
- Source value: `[no target source row]`
- Canonical value: `{"site_city":"","site_state":"","site_type":"TEAM_B_HOME","venue_id":"","venue_key":""}`
- Evidence: Canonical target-HOME game is preserved only by reciprocal assertion(s) from new-mexico; documented target HOME chronology yields 0 candidate physical venue(s): no uniquely covering HOME venue relationship. An explicit owner-reviewed site patch is required rather than a chronology guess. This review applies only if no pending target identity is approved as a match to this canonical game.
- Recommended: `REVIEW_REQUIRED`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because target identity was matched to this canonical game: UTEP-1945-46-004

### 243. ACCOMPLISHMENTS-UTEP

- Category: accomplishments
- Matchup: utep
- Date: [unknown]
- Field: program_accomplishments
- Source value: `{"best_finish_key":"NATIONAL_CHAMPION","best_finish_year":"1966","conference_regular_season_championships":"11","conference_tournament_championships":"5","final_four_appearances":"1","national_championships":"1","ncaa_tournament_appearances":"17"}`
- Canonical value: `{"best_finish_key":"NATIONAL_CHAMPION","best_finish_year":1966,"final_four_appearances":1,"national_championships":1,"ncaa_tournament_appearances":17}`
- Evidence: Canonical NCAA fields match; conference titles still require authoritative source verification.
- Recommended: `VERIFY_REFERENCE_VALUES`
- Decision: `APPLY_ACCOMPLISHMENT_PATCH`
- Basis: Official UTEP 2011 summary enumerates seven outright and five shared regular-season titles https://utepminers.com/news/2011/11/9/Miners_Set_to_Launch_91st_Season_of_Hoops ; five tournament titles https://utepminers.com/news/2012/3/4/Miners_Start_Fresh_in_Conference_USA_Championship . NCAA reference fields agree, unchanged.

### 244. PUBLICATION-UTEP

- Category: publication
- Matchup: utep
- Date: [unknown]
- Field: public_page_enabled
- Source value: `No`
- Canonical value: `Yes`
- Evidence: 2,676 publication-eligible source rows; 2,676 top-level source rows; 23 identity reviews; 106 definite and 108 conditional discrepancies.
- Recommended: `ENABLE_PUBLIC_PAGE`
- Decision: `ENABLE_PUBLIC_PAGE`
- Basis: All 2676 accepted institutional source rows in INCEPTION+ scope. Proposal only, conditioned on permanent rehearsal, explicit Gate 1, subsequent gates and independent Production proof.
