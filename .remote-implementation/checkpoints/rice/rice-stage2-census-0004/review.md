# rice onboarding review

Generated: 2026-12-10T13:44:29.828339+00:00
Input fingerprint: `7b34421c28b259764386ec835de9599a96468bfa650ede578e7c9ab85d50db29`

## Preflight summary

- Source rows: 2,778
- Publication-eligible rows: 2,778
- Top-level rows: 2,778
- Publication-excluded researched rows: 0
- Existing matches: 1,693
- New canonical games: 1,034
- Identity reviews: 51
- Safe enrichment fields: 3,530
- Discrepancies: 199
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
- Decision: `PENDING`
- Basis: [required before approval]

### 2. DISCREPANCY-RICE-1914-15-005-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1915-02-03
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas 1915-02-03: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 3. IDENTITY-RICE-1914-15-008

- Category: identity
- Matchup: rice vs texas-a-m
- Dates: source 1915-02-06; canonical [unknown]
- Field: game_identity
- Source value: `date=1915-02-06; score=27-15`
- Canonical value: `CBBG-0065464`
- Evidence: CBBG-0065464 1914-1915 [unknown] 27-16 sources=texas-a-m
- Recommended: `REVIEW_REQUIRED`
- Decision: `PENDING`
- Basis: [required before approval]

### 4. CONDITIONAL-DISCREPANCY-RICE-1914-15-008-CBBG-0065464-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1915-02-06; canonical [unknown]
- Field: score
- Source value: `27-15`
- Canonical value: `27-16`
- Evidence: texas-a-m [unknown]: 27-16
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065464`

### 5. CONDITIONAL-DISCREPANCY-RICE-1914-15-008-CBBG-0065464-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1915-02-06; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 7. CONDITIONAL-DISCREPANCY-RICE-1915-16-005-CBBG-0099052-GAME_DATE

- Category: conditional_discrepancy
- Matchup: baylor vs rice
- Dates: source 1916-01-31; canonical 1915-12-31
- Field: game_date
- Source value: `1916-01-31`
- Canonical value: `1915-12-31`
- Evidence: baylor 1915-12-31: 1915-12-31
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 11. CONDITIONAL-DISCREPANCY-RICE-1915-16-006-CBBG-0099052-GAME_DATE

- Category: conditional_discrepancy
- Matchup: baylor vs rice
- Dates: source 1916-02-01; canonical 1915-12-31
- Field: game_date
- Source value: `1916-02-01`
- Canonical value: `1915-12-31`
- Evidence: baylor 1915-12-31: 1915-12-31
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099052`

### 13. CONDITIONAL-DISCREPANCY-RICE-1915-16-006-CBBG-0099053-GAME_DATE

- Category: conditional_discrepancy
- Matchup: baylor vs rice
- Dates: source 1916-02-01; canonical 1916-01-01
- Field: game_date
- Source value: `1916-02-01`
- Canonical value: `1916-01-01`
- Evidence: baylor 1916-01-01: 1916-01-01
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 15. DISCREPANCY-RICE-1916-17-004-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1917-01-16; canonical [unknown]
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: texas-a-m [unknown]: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 16. DISCREPANCY-RICE-1916-17-008-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1917-01-30
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas 1917-01-30: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 17. IDENTITY-RICE-1916-17-014

- Category: identity
- Matchup: rice vs texas-a-m
- Dates: source 1917-02-26; canonical [unknown];[unknown];[unknown];[unknown]
- Field: game_identity
- Source value: `date=1917-02-26; score=23-24`
- Canonical value: `CBBG-0065491;CBBG-0065492;CBBG-0065500;CBBG-0065501`
- Evidence: CBBG-0065491 1916-1917 [unknown] 19-16 sources=texas-a-m; CBBG-0065492 1916-1917 [unknown] 13-21 sources=texas-a-m; CBBG-0065500 1916-1917 [unknown] 25-24 sources=texas-a-m; CBBG-0065501 1916-1917 [unknown] 20-27 sources=texas-a-m
- Recommended: `REVIEW_REQUIRED`
- Decision: `PENDING`
- Basis: [required before approval]

### 18. CONDITIONAL-DISCREPANCY-RICE-1916-17-014-CBBG-0065491-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1917-02-26; canonical [unknown]
- Field: score
- Source value: `23-24`
- Canonical value: `19-16`
- Evidence: texas-a-m [unknown]: 19-16
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065492`

### 21. CONDITIONAL-DISCREPANCY-RICE-1916-17-014-CBBG-0065500-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1917-02-26; canonical [unknown]
- Field: score
- Source value: `23-24`
- Canonical value: `25-24`
- Evidence: texas-a-m [unknown]: 25-24
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065500`

### 22. CONDITIONAL-DISCREPANCY-RICE-1916-17-014-CBBG-0065500-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1917-02-26; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065500`

### 23. CONDITIONAL-DISCREPANCY-RICE-1916-17-014-CBBG-0065500-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1917-02-26; canonical [unknown]
- Field: result_winner_team_key
- Source value: `texas-a-m`
- Canonical value: `rice`
- Evidence: texas-a-m [unknown]: rice
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 27. DISCREPANCY-RICE-1917-18-008-SITE_TYPE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1918-02-14
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: baylor 1918-02-14: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 28. DISCREPANCY-RICE-1917-18-013-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1918-03-01; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 29. DISCREPANCY-RICE-1917-18-014-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1918-03-02; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 30. DISCREPANCY-RICE-1918-19-005-GAME_DATE

- Category: discrepancy
- Matchup: rice vs texas
- Dates: source 1919-02-01; canonical 1919-01-31
- Field: game_date
- Source value: `1919-02-01`
- Canonical value: `1919-01-31`
- Evidence: texas 1919-01-31: 1919-01-31
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 31. DISCREPANCY-RICE-1918-19-006-GAME_DATE

- Category: discrepancy
- Matchup: rice vs texas
- Dates: source 1919-02-02; canonical 1919-02-01
- Field: game_date
- Source value: `1919-02-02`
- Canonical value: `1919-02-01`
- Evidence: texas 1919-02-01: 1919-02-01
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 32. DISCREPANCY-RICE-1918-19-007-SCORE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1919-02-05
- Field: score
- Source value: `25-37`
- Canonical value: `20-28`
- Evidence: baylor 1919-02-05: 20-28
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 33. DISCREPANCY-RICE-1918-19-008-SCORE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1919-02-06
- Field: score
- Source value: `22-34`
- Canonical value: `24-32`
- Evidence: baylor 1919-02-06: 24-32
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 34. DISCREPANCY-RICE-1919-20-009-GAME_DATE

- Category: discrepancy
- Matchup: rice vs texas
- Dates: source 1920-02-11; canonical 1920-02-12
- Field: game_date
- Source value: `1920-02-11`
- Canonical value: `1920-02-12`
- Evidence: texas 1920-02-12: 1920-02-12
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 35. IDENTITY-RICE-1920-21-004

- Category: identity
- Matchup: rice vs texas-a-m
- Dates: source 1921-01-21; canonical [unknown];[unknown];[unknown];[unknown]
- Field: game_identity
- Source value: `date=1921-01-21; score=17-19`
- Canonical value: `CBBG-0065549;CBBG-0065550;CBBG-0065555;CBBG-0065556`
- Evidence: CBBG-0065549 1920-1921 [unknown] 19-20 sources=texas-a-m; CBBG-0065550 1920-1921 [unknown] 17-35 sources=texas-a-m; CBBG-0065555 1920-1921 [unknown] 16-26 sources=texas-a-m; CBBG-0065556 1920-1921 [unknown] 18-28 sources=texas-a-m
- Recommended: `REVIEW_REQUIRED`
- Decision: `PENDING`
- Basis: [required before approval]

### 36. CONDITIONAL-DISCREPANCY-RICE-1920-21-004-CBBG-0065549-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1921-01-21; canonical [unknown]
- Field: score
- Source value: `17-19`
- Canonical value: `19-20`
- Evidence: texas-a-m [unknown]: 19-20
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 43. DISCREPANCY-RICE-1921-22-008-SCORE

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1922-02-04
- Field: score
- Source value: `16-20`
- Canonical value: `20-26`
- Evidence: smu 1922-02-04: 20-26
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 44. IDENTITY-RICE-1921-22-014

- Category: identity
- Matchup: rice vs baylor
- Dates: source 1922-03-03; canonical 1922-02-03;1922-03-04
- Field: game_identity
- Source value: `date=1922-03-03; score=11-26`
- Canonical value: `CBBG-0099125;CBBG-0099130`
- Evidence: CBBG-0099125 1921-1922 1922-02-03 22-25 sources=baylor; CBBG-0099130 1921-1922 1922-03-04 26-13 sources=baylor
- Recommended: `REVIEW_REQUIRED`
- Decision: `PENDING`
- Basis: [required before approval]

### 45. CONDITIONAL-DISCREPANCY-RICE-1921-22-014-CBBG-0099125-GAME_DATE

- Category: conditional_discrepancy
- Matchup: baylor vs rice
- Dates: source 1922-03-03; canonical 1922-02-03
- Field: game_date
- Source value: `1922-03-03`
- Canonical value: `1922-02-03`
- Evidence: baylor 1922-02-03: 1922-02-03
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099125`

### 49. CONDITIONAL-DISCREPANCY-RICE-1921-22-014-CBBG-0099130-GAME_DATE

- Category: conditional_discrepancy
- Matchup: baylor vs rice
- Dates: source 1922-03-03; canonical 1922-03-04
- Field: game_date
- Source value: `1922-03-03`
- Canonical value: `1922-03-04`
- Evidence: baylor 1922-03-04: 1922-03-04
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099130`

### 50. CONDITIONAL-DISCREPANCY-RICE-1921-22-014-CBBG-0099130-SCORE

- Category: conditional_discrepancy
- Matchup: baylor vs rice
- Dates: source 1922-03-03; canonical 1922-03-04
- Field: score
- Source value: `26-11`
- Canonical value: `26-13`
- Evidence: baylor 1922-03-04: 26-13
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 52. CONDITIONAL-DISCREPANCY-RICE-1922-23-007-CBBG-0065584-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1923-01-26; canonical [unknown]
- Field: score
- Source value: `24-33`
- Canonical value: `24-32`
- Evidence: texas-a-m [unknown]: 24-32
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 58. DISCREPANCY-RICE-1922-23-010-SITE_TYPE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1923-02-03
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: baylor 1923-02-03: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 59. IDENTITY-RICE-1922-23-011

- Category: identity
- Matchup: rice vs texas
- Dates: source 1923-02-09; canonical 1923-02-07;1923-02-08;1923-02-23;1923-02-24
- Field: game_identity
- Source value: `date=1923-02-09; score=17-36`
- Canonical value: `CBBG-0058887;CBBG-0058888;CBBG-0058892;CBBG-0058893`
- Evidence: CBBG-0058887 1922-1923 1923-02-07 17-36 sources=texas; CBBG-0058888 1922-1923 1923-02-08 17-24 sources=texas; CBBG-0058892 1922-1923 1923-02-23 29-21 sources=texas; CBBG-0058893 1922-1923 1923-02-24 33-26 sources=texas
- Recommended: `REVIEW_REQUIRED`
- Decision: `PENDING`
- Basis: [required before approval]

### 60. CONDITIONAL-DISCREPANCY-RICE-1922-23-011-CBBG-0058887-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs texas
- Dates: source 1923-02-09; canonical 1923-02-07
- Field: game_date
- Source value: `1923-02-09`
- Canonical value: `1923-02-07`
- Evidence: texas 1923-02-07: 1923-02-07
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 72. CONDITIONAL-DISCREPANCY-RICE-1922-23-012-CBBG-0058887-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs texas
- Dates: source 1923-02-10; canonical 1923-02-07
- Field: game_date
- Source value: `1923-02-10`
- Canonical value: `1923-02-07`
- Evidence: texas 1923-02-07: 1923-02-07
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0058887`

### 74. CONDITIONAL-DISCREPANCY-RICE-1922-23-012-CBBG-0058888-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs texas
- Dates: source 1923-02-10; canonical 1923-02-08
- Field: game_date
- Source value: `1923-02-10`
- Canonical value: `1923-02-08`
- Evidence: texas 1923-02-08: 1923-02-08
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 84. CONDITIONAL-DISCREPANCY-RICE-1922-23-013-CBBG-0065584-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1923-02-16; canonical [unknown]
- Field: score
- Source value: `25-29`
- Canonical value: `24-32`
- Evidence: texas-a-m [unknown]: 24-32
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065585`

### 89. CONDITIONAL-DISCREPANCY-RICE-1922-23-013-CBBG-0065588-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1923-02-16; canonical [unknown]
- Field: score
- Source value: `25-29`
- Canonical value: `24-29`
- Evidence: texas-a-m [unknown]: 24-29
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065588`

### 90. CONDITIONAL-DISCREPANCY-RICE-1922-23-013-CBBG-0065588-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1923-02-16; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 94. DISCREPANCY-RICE-1922-23-016-SCORE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1923-02-24
- Field: score
- Source value: `32-26`
- Canonical value: `33-26`
- Evidence: texas 1923-02-24: 33-26
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 95. DISCREPANCY-RICE-1922-23-019-GAME_DATE

- Category: discrepancy
- Matchup: oklahoma-state vs rice
- Dates: source 1923-03-05; canonical 1923-03-06
- Field: game_date
- Source value: `1923-03-05`
- Canonical value: `1923-03-06`
- Evidence: oklahoma-state 1923-03-06: 1923-03-06
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 96. DISCREPANCY-RICE-1922-23-019-SITE_TYPE

- Category: discrepancy
- Matchup: oklahoma-state vs rice
- Dates: source 1923-03-05; canonical 1923-03-06
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: oklahoma-state 1923-03-06: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 97. DISCREPANCY-RICE-1923-24-003-SCORE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1924-01-14
- Field: score
- Source value: `17-14`
- Canonical value: `18-15`
- Evidence: baylor 1924-01-14: 18-15
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 98. DISCREPANCY-RICE-1923-24-004-SCORE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1924-01-15
- Field: score
- Source value: `12-8`
- Canonical value: `11-5`
- Evidence: baylor 1924-01-15: 11-5
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 99. DISCREPANCY-RICE-1923-24-005-SCORE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1924-01-18
- Field: score
- Source value: `14-33`
- Canonical value: `14-32`
- Evidence: texas 1924-01-18: 14-32
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 100. DISCREPANCY-RICE-1923-24-009-GAME_DATE

- Category: discrepancy
- Matchup: baylor vs rice
- Dates: source 1924-02-01; canonical 1924-02-02
- Field: game_date
- Source value: `1924-02-01`
- Canonical value: `1924-02-02`
- Evidence: baylor 1924-02-02: 1924-02-02
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 101. DISCREPANCY-RICE-1923-24-009-SITE_TYPE

- Category: discrepancy
- Matchup: baylor vs rice
- Dates: source 1924-02-01; canonical 1924-02-02
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: baylor 1924-02-02: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 102. DISCREPANCY-RICE-1923-24-010-GAME_DATE

- Category: discrepancy
- Matchup: baylor vs rice
- Dates: source 1924-02-02; canonical 1924-02-01
- Field: game_date
- Source value: `1924-02-02`
- Canonical value: `1924-02-01`
- Evidence: baylor 1924-02-01: 1924-02-01
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 103. DISCREPANCY-RICE-1923-24-010-SITE_TYPE

- Category: discrepancy
- Matchup: baylor vs rice
- Dates: source 1924-02-02; canonical 1924-02-01
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: baylor 1924-02-01: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 104. DISCREPANCY-RICE-1923-24-011-SCORE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1924-02-08
- Field: score
- Source value: `10-39`
- Canonical value: `10-38`
- Evidence: texas 1924-02-08: 10-38
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 105. CONDITIONAL-DISCREPANCY-RICE-1923-24-015-CBBG-0003054-GAME_DATE

- Category: conditional_discrepancy
- Matchup: arkansas vs rice
- Dates: source 1924-02-22; canonical 1924-02-23
- Field: game_date
- Source value: `1924-02-22`
- Canonical value: `1924-02-23`
- Evidence: arkansas 1924-02-23: 1924-02-23
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 109. DISCREPANCY-RICE-1925-26-004-SCORE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1926-01-18
- Field: score
- Source value: `23-21`
- Canonical value: `14-13`
- Evidence: baylor 1926-01-18: 14-13
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 110. DISCREPANCY-RICE-1925-26-004-SITE_TYPE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1926-01-18
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: baylor 1926-01-18: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 111. IDENTITY-RICE-1925-26-006

- Category: identity
- Matchup: rice vs texas-a-m
- Dates: source 1926-01-22; canonical [unknown];[unknown]
- Field: game_identity
- Source value: `date=1926-01-22; score=29-31`
- Canonical value: `CBBG-0065629;CBBG-0065630`
- Evidence: CBBG-0065629 1925-1926 [unknown] 30-32 sources=texas-a-m; CBBG-0065630 1925-1926 [unknown] 28-32 sources=texas-a-m
- Recommended: `REVIEW_REQUIRED`
- Decision: `PENDING`
- Basis: [required before approval]

### 112. CONDITIONAL-DISCREPANCY-RICE-1925-26-006-CBBG-0065629-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1926-01-22; canonical [unknown]
- Field: score
- Source value: `29-31`
- Canonical value: `30-32`
- Evidence: texas-a-m [unknown]: 30-32
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 116. DISCREPANCY-RICE-1925-26-014-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1926-02-26
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: smu 1926-02-26: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 117. DISCREPANCY-RICE-1926-27-002-SCORE

- Category: discrepancy
- Matchup: arkansas vs rice
- Date: 1927-01-08
- Field: score
- Source value: `33-18`
- Canonical value: `34-18`
- Evidence: arkansas 1927-01-08: 34-18
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 118. DISCREPANCY-RICE-1926-27-005-SCORE

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1927-01-22
- Field: score
- Source value: `15-44`
- Canonical value: `14-45`
- Evidence: smu 1927-01-22: 14-45
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 119. IDENTITY-RICE-1926-27-008

- Category: identity
- Matchup: rice vs texas-a-m
- Dates: source 1927-02-23; canonical [unknown];[unknown]
- Field: game_identity
- Source value: `date=1927-02-23; score=20-40`
- Canonical value: `CBBG-0065641;CBBG-0065647`
- Evidence: CBBG-0065641 1926-1927 [unknown] 28-29 sources=texas-a-m; CBBG-0065647 1926-1927 [unknown] 20-44 sources=texas-a-m
- Recommended: `REVIEW_REQUIRED`
- Decision: `PENDING`
- Basis: [required before approval]

### 120. CONDITIONAL-DISCREPANCY-RICE-1926-27-008-CBBG-0065641-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1927-02-23; canonical [unknown]
- Field: score
- Source value: `20-40`
- Canonical value: `28-29`
- Evidence: texas-a-m [unknown]: 28-29
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065641`

### 122. CONDITIONAL-DISCREPANCY-RICE-1926-27-008-CBBG-0065647-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1927-02-23; canonical [unknown]
- Field: score
- Source value: `20-40`
- Canonical value: `20-44`
- Evidence: texas-a-m [unknown]: 20-44
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 124. DISCREPANCY-RICE-1927-28-008-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs tcu
- Date: 1928-02-13
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: tcu 1928-02-13: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 125. DISCREPANCY-RICE-1927-28-009-SCORE

- Category: discrepancy
- Matchup: arkansas vs rice
- Date: 1928-02-17
- Field: score
- Source value: `21-11`
- Canonical value: `20-11`
- Evidence: arkansas 1928-02-17: 20-11
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 126. DISCREPANCY-RICE-1927-28-010-SCORE

- Category: discrepancy
- Matchup: arkansas vs rice
- Date: 1928-02-18
- Field: score
- Source value: `27-23`
- Canonical value: `28-23`
- Evidence: arkansas 1928-02-18: 28-23
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 127. CONDITIONAL-DISCREPANCY-RICE-1927-28-012-CBBG-0102514-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1928-02-25; canonical 1928-02-24
- Field: game_date
- Source value: `1928-02-25`
- Canonical value: `1928-02-24`
- Evidence: tcu 1928-02-24: 1928-02-24
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 129. DISCREPANCY-RICE-1928-29-006-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1929-02-09
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: smu 1929-02-09: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 130. DISCREPANCY-RICE-1928-29-009-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1929-02-18
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: smu 1929-02-18: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 131. IDENTITY-RICE-1928-29-012

- Category: identity
- Matchup: rice vs baylor
- Dates: source 1929-03-02; canonical 1929-01-26;[unknown];[unknown]
- Field: game_identity
- Source value: `date=1929-03-02; score=43-28`
- Canonical value: `CBBG-0099210;CBBG-0099215;CBBG-0099216`
- Evidence: CBBG-0099210 1928-1929 1929-01-26 41-38 sources=baylor; CBBG-0099215 1928-1929 [unknown] 40-20 sources=baylor; CBBG-0099216 1928-1929 [unknown] 36-28 sources=baylor
- Recommended: `REVIEW_REQUIRED`
- Decision: `PENDING`
- Basis: [required before approval]

### 132. CONDITIONAL-DISCREPANCY-RICE-1928-29-012-CBBG-0099210-GAME_DATE

- Category: conditional_discrepancy
- Matchup: baylor vs rice
- Dates: source 1929-03-02; canonical 1929-01-26
- Field: game_date
- Source value: `1929-03-02`
- Canonical value: `1929-01-26`
- Evidence: baylor 1929-01-26: 1929-01-26
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 143. DISCREPANCY-RICE-1929-30-007-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1930-01-17
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: smu 1930-01-17: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 144. IDENTITY-RICE-1929-30-010

- Category: identity
- Matchup: rice vs tcu
- Dates: source 1930-02-03; canonical 1930-01-18;1930-01-27
- Field: game_identity
- Source value: `date=1930-02-03; score=24-23`
- Canonical value: `CBBG-0102529;CBBG-0102530`
- Evidence: CBBG-0102529 1929-1930 1930-01-18 24-33 sources=tcu; CBBG-0102530 1929-1930 1930-01-27 24-23 sources=tcu
- Recommended: `REVIEW_REQUIRED`
- Decision: `PENDING`
- Basis: [required before approval]

### 145. CONDITIONAL-DISCREPANCY-RICE-1929-30-010-CBBG-0102529-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1930-02-03; canonical 1930-01-18
- Field: game_date
- Source value: `1930-02-03`
- Canonical value: `1930-01-18`
- Evidence: tcu 1930-01-18: 1930-01-18
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102529`

### 149. CONDITIONAL-DISCREPANCY-RICE-1929-30-010-CBBG-0102530-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1930-02-03; canonical 1930-01-27
- Field: game_date
- Source value: `1930-02-03`
- Canonical value: `1930-01-27`
- Evidence: tcu 1930-01-27: 1930-01-27
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 151. DISCREPANCY-RICE-1929-30-016-SITE_TYPE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1930-03-01
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: baylor 1930-03-01: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 152. DISCREPANCY-RICE-1930-31-009-SCORE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1931-01-17
- Field: score
- Source value: `34-37`
- Canonical value: `33-37`
- Evidence: baylor 1931-01-17: 33-37
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 153. DISCREPANCY-RICE-1930-31-010-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1931-01-24; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 154. DISCREPANCY-RICE-1930-31-016-GAME_DATE

- Category: discrepancy
- Matchup: rice vs texas
- Dates: source 1931-02-25; canonical 1931-02-26
- Field: game_date
- Source value: `1931-02-25`
- Canonical value: `1931-02-26`
- Evidence: texas 1931-02-26: 1931-02-26
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 155. IDENTITY-RICE-1931-32-003

- Category: identity
- Matchup: rice vs texas-a-m
- Dates: source 1932-01-09; canonical [unknown];[unknown]
- Field: game_identity
- Source value: `date=1932-01-09; score=40-26`
- Canonical value: `CBBG-0065710;CBBG-0065718`
- Evidence: CBBG-0065710 1931-1932 [unknown] 40-29 sources=texas-a-m; CBBG-0065718 1931-1932 [unknown] 6-27 sources=texas-a-m
- Recommended: `REVIEW_REQUIRED`
- Decision: `PENDING`
- Basis: [required before approval]

### 156. CONDITIONAL-DISCREPANCY-RICE-1931-32-003-CBBG-0065710-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1932-01-09; canonical [unknown]
- Field: score
- Source value: `40-26`
- Canonical value: `40-29`
- Evidence: texas-a-m [unknown]: 40-29
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065710`

### 157. CONDITIONAL-DISCREPANCY-RICE-1931-32-003-CBBG-0065710-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1932-01-09; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 162. DISCREPANCY-RICE-1931-32-006-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1932-01-23
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: texas 1932-01-23: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 163. DISCREPANCY-RICE-1931-32-006-RESULT_WINNER_TEAM_KEY

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1932-01-23
- Field: result_winner_team_key
- Source value: `texas`
- Canonical value: `rice`
- Evidence: texas 1932-01-23: rice
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 164. DISCREPANCY-RICE-1931-32-011-SCORE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1932-02-23
- Field: score
- Source value: `36-21`
- Canonical value: `36-23`
- Evidence: baylor 1932-02-23: 36-23
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 165. DISCREPANCY-RICE-1931-32-012-SCORE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1932-02-24
- Field: score
- Source value: `25-22`
- Canonical value: `19-26`
- Evidence: texas 1932-02-24: 19-26
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 166. DISCREPANCY-RICE-1931-32-012-RESULT_WINNER_TEAM_KEY

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1932-02-24
- Field: result_winner_team_key
- Source value: `rice`
- Canonical value: `texas`
- Evidence: texas 1932-02-24: texas
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 167. CONDITIONAL-DISCREPANCY-RICE-1931-32-013-CBBG-0003231-GAME_DATE

- Category: conditional_discrepancy
- Matchup: arkansas vs rice
- Dates: source 1932-02-26; canonical 1932-02-27
- Field: game_date
- Source value: `1932-02-26`
- Canonical value: `1932-02-27`
- Evidence: arkansas 1932-02-27: 1932-02-27
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 170. CONDITIONAL-DISCREPANCY-RICE-1932-33-001-CBBG-0065728-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1932-12-13; canonical [unknown]
- Field: score
- Source value: `50-35`
- Canonical value: `18-35`
- Evidence: texas-a-m [unknown]: 18-35
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 177. CONDITIONAL-DISCREPANCY-RICE-1932-33-005-CBBG-0065728-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1933-01-07; canonical [unknown]
- Field: score
- Source value: `35-18`
- Canonical value: `18-35`
- Evidence: texas-a-m [unknown]: 18-35
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065728`

### 178. CONDITIONAL-DISCREPANCY-RICE-1932-33-005-CBBG-0065728-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1933-01-07; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065728`

### 179. CONDITIONAL-DISCREPANCY-RICE-1932-33-005-CBBG-0065728-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1933-01-07; canonical [unknown]
- Field: result_winner_team_key
- Source value: `rice`
- Canonical value: `texas-a-m`
- Evidence: texas-a-m [unknown]: texas-a-m
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 184. DISCREPANCY-RICE-1932-33-017-SCORE

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1933-02-28
- Field: score
- Source value: `24-26`
- Canonical value: `22-26`
- Evidence: smu 1933-02-28: 22-26
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 185. IDENTITY-RICE-1933-34-001

- Category: identity
- Matchup: rice vs texas-a-m
- Dates: source 1934-01-10; canonical [unknown];[unknown]
- Field: game_identity
- Source value: `date=1934-01-10; score=31-29`
- Canonical value: `CBBG-0065744;CBBG-0065751`
- Evidence: CBBG-0065744 1933-1934 [unknown] 31-28 sources=texas-a-m; CBBG-0065751 1933-1934 [unknown] 36-40 sources=texas-a-m
- Recommended: `REVIEW_REQUIRED`
- Decision: `PENDING`
- Basis: [required before approval]

### 186. CONDITIONAL-DISCREPANCY-RICE-1933-34-001-CBBG-0065744-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1934-01-10; canonical [unknown]
- Field: score
- Source value: `31-29`
- Canonical value: `31-28`
- Evidence: texas-a-m [unknown]: 31-28
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065744`

### 187. CONDITIONAL-DISCREPANCY-RICE-1933-34-001-CBBG-0065744-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1934-01-10; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 192. DISCREPANCY-RICE-1933-34-012-SCORE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1934-03-03
- Field: score
- Source value: `32-39`
- Canonical value: `28-39`
- Evidence: baylor 1934-03-03: 28-39
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 193. DISCREPANCY-RICE-1934-35-009-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1935-01-05; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 194. DISCREPANCY-RICE-1934-35-013-SCORE

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1935-01-15
- Field: score
- Source value: `19-24`
- Canonical value: `19-32`
- Evidence: smu 1935-01-15: 19-32
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 195. DISCREPANCY-RICE-1934-35-018-SCORE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1935-02-09
- Field: score
- Source value: `43-35`
- Canonical value: `49-35`
- Evidence: texas 1935-02-09: 49-35
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 196. IDENTITY-RICE-1934-35-022

- Category: identity
- Matchup: rice vs texas
- Dates: source 1935-03-03; canonical 1935-02-09;1935-03-01
- Field: game_identity
- Source value: `date=1935-03-03; score=34-28`
- Canonical value: `CBBG-0059131;CBBG-0059134`
- Evidence: CBBG-0059131 1934-1935 1935-02-09 49-35 sources=texas; CBBG-0059134 1934-1935 1935-03-01 34-28 sources=texas
- Recommended: `REVIEW_REQUIRED`
- Decision: `PENDING`
- Basis: [required before approval]

### 197. CONDITIONAL-DISCREPANCY-RICE-1934-35-022-CBBG-0059131-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs texas
- Dates: source 1935-03-03; canonical 1935-02-09
- Field: game_date
- Source value: `1935-03-03`
- Canonical value: `1935-02-09`
- Evidence: texas 1935-02-09: 1935-02-09
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0059131`

### 200. CONDITIONAL-DISCREPANCY-RICE-1934-35-022-CBBG-0059134-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs texas
- Dates: source 1935-03-03; canonical 1935-03-01
- Field: game_date
- Source value: `1935-03-03`
- Canonical value: `1935-03-01`
- Evidence: texas 1935-03-01: 1935-03-01
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 202. IDENTITY-RICE-1935-36-013

- Category: identity
- Matchup: rice vs lsu
- Dates: source 1936-01-22; canonical 1936-01-23;1936-01-24
- Field: game_identity
- Source value: `date=1936-01-22; score=42-37`
- Canonical value: `CBBG-0040310;CBBG-0040311`
- Evidence: CBBG-0040310 1935-1936 1936-01-23 38-42 sources=lsu; CBBG-0040311 1935-1936 1936-01-24 30-38 sources=lsu
- Recommended: `REVIEW_REQUIRED`
- Decision: `PENDING`
- Basis: [required before approval]

### 203. CONDITIONAL-DISCREPANCY-RICE-1935-36-013-CBBG-0040310-GAME_DATE

- Category: conditional_discrepancy
- Matchup: lsu vs rice
- Dates: source 1936-01-22; canonical 1936-01-23
- Field: game_date
- Source value: `1936-01-22`
- Canonical value: `1936-01-23`
- Evidence: lsu 1936-01-23: 1936-01-23
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0040310`

### 204. CONDITIONAL-DISCREPANCY-RICE-1935-36-013-CBBG-0040310-SCORE

- Category: conditional_discrepancy
- Matchup: lsu vs rice
- Dates: source 1936-01-22; canonical 1936-01-23
- Field: score
- Source value: `37-42`
- Canonical value: `38-42`
- Evidence: lsu 1936-01-23: 38-42
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 208. DISCREPANCY-RICE-1936-37-006-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1937-01-06; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 209. DISCREPANCY-RICE-1936-37-017-SCORE

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1937-02-27
- Field: score
- Source value: `32-35`
- Canonical value: `35-32`
- Evidence: smu 1937-02-27: 35-32
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 210. DISCREPANCY-RICE-1936-37-017-RESULT_WINNER_TEAM_KEY

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1937-02-27
- Field: result_winner_team_key
- Source value: `smu`
- Canonical value: `rice`
- Evidence: smu 1937-02-27: rice
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 211. DISCREPANCY-RICE-1937-38-010-SCORE

- Category: discrepancy
- Matchup: lsu vs rice
- Date: 1938-01-08
- Field: score
- Source value: `53-38`
- Canonical value: `58-38`
- Evidence: lsu 1938-01-08: 58-38
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 212. IDENTITY-RICE-1937-38-012

- Category: identity
- Matchup: rice vs arkansas
- Dates: source 1938-01-11; canonical 1938-01-20;1938-01-21
- Field: game_identity
- Source value: `date=1938-01-11; score=31-38`
- Canonical value: `CBBG-0003354;CBBG-0003355`
- Evidence: CBBG-0003354 1937-1938 1938-01-20 38-31 sources=arkansas; CBBG-0003355 1937-1938 1938-01-21 59-37 sources=arkansas
- Recommended: `REVIEW_REQUIRED`
- Decision: `PENDING`
- Basis: [required before approval]

### 213. CONDITIONAL-DISCREPANCY-RICE-1937-38-012-CBBG-0003354-GAME_DATE

- Category: conditional_discrepancy
- Matchup: arkansas vs rice
- Dates: source 1938-01-11; canonical 1938-01-20
- Field: game_date
- Source value: `1938-01-11`
- Canonical value: `1938-01-20`
- Evidence: arkansas 1938-01-20: 1938-01-20
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0003354`

### 214. CONDITIONAL-DISCREPANCY-RICE-1937-38-012-CBBG-0003354-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: arkansas vs rice
- Dates: source 1938-01-11; canonical 1938-01-20
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: arkansas 1938-01-20: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 219. CONDITIONAL-DISCREPANCY-RICE-1937-38-013-CBBG-0003354-GAME_DATE

- Category: conditional_discrepancy
- Matchup: arkansas vs rice
- Dates: source 1938-01-12; canonical 1938-01-20
- Field: game_date
- Source value: `1938-01-12`
- Canonical value: `1938-01-20`
- Evidence: arkansas 1938-01-20: 1938-01-20
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0003354`

### 222. CONDITIONAL-DISCREPANCY-RICE-1937-38-013-CBBG-0003355-GAME_DATE

- Category: conditional_discrepancy
- Matchup: arkansas vs rice
- Dates: source 1938-01-12; canonical 1938-01-21
- Field: game_date
- Source value: `1938-01-12`
- Canonical value: `1938-01-21`
- Evidence: arkansas 1938-01-21: 1938-01-21
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0003355`

### 223. CONDITIONAL-DISCREPANCY-RICE-1937-38-013-CBBG-0003355-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: arkansas vs rice
- Dates: source 1938-01-12; canonical 1938-01-21
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: arkansas 1938-01-21: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 225. IDENTITY-RICE-1938-39-009

- Category: identity
- Matchup: rice vs texas-a-m
- Dates: source 1939-01-05; canonical [unknown];[unknown]
- Field: game_identity
- Source value: `date=1939-01-05; score=51-49`
- Canonical value: `CBBG-0065826;CBBG-0065828`
- Evidence: CBBG-0065826 1938-1939 [unknown] 51-39 sources=texas-a-m; CBBG-0065828 1938-1939 [unknown] 37-29 sources=texas-a-m
- Recommended: `REVIEW_REQUIRED`
- Decision: `PENDING`
- Basis: [required before approval]

### 226. CONDITIONAL-DISCREPANCY-RICE-1938-39-009-CBBG-0065826-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1939-01-05; canonical [unknown]
- Field: score
- Source value: `51-49`
- Canonical value: `51-39`
- Evidence: texas-a-m [unknown]: 51-39
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 229. DISCREPANCY-RICE-1939-40-011-SITE_TYPE

- Category: discrepancy
- Matchup: loyola-chicago vs rice
- Date: [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: loyola-chicago [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 230. DISCREPANCY-RICE-1939-40-015-SCORE

- Category: discrepancy
- Matchup: rice vs tcu
- Date: 1940-01-12
- Field: score
- Source value: `48-24`
- Canonical value: `57-24`
- Evidence: tcu 1940-01-12: 57-24
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 231. DISCREPANCY-RICE-1939-40-018-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1940-01-22
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: smu 1940-01-22: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 232. DISCREPANCY-RICE-1939-40-020-SITE_TYPE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1940-01-26
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: baylor 1940-01-26: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 233. DISCREPANCY-RICE-1940-41-007-GAME_DATE

- Category: discrepancy
- Matchup: la-salle vs rice
- Dates: source 1940-12-23; canonical 1940-12-24
- Field: game_date
- Source value: `1940-12-23`
- Canonical value: `1940-12-24`
- Evidence: la-salle 1940-12-24: 1940-12-24
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 234. IDENTITY-RICE-1940-41-011

- Category: identity
- Matchup: rice vs texas-a-m
- Dates: source 1941-01-11; canonical [unknown];[unknown]
- Field: game_identity
- Source value: `date=1941-01-11; score=68-43`
- Canonical value: `CBBG-0065859;CBBG-0065866`
- Evidence: CBBG-0065859 1940-1941 [unknown] 68-34 sources=texas-a-m; CBBG-0065866 1940-1941 [unknown] 50-46 sources=texas-a-m
- Recommended: `REVIEW_REQUIRED`
- Decision: `PENDING`
- Basis: [required before approval]

### 235. CONDITIONAL-DISCREPANCY-RICE-1940-41-011-CBBG-0065859-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1941-01-11; canonical [unknown]
- Field: score
- Source value: `68-43`
- Canonical value: `68-34`
- Evidence: texas-a-m [unknown]: 68-34
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 239. CONDITIONAL-DISCREPANCY-RICE-1940-41-020-CBBG-0102649-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1941-02-17; canonical 1941-01-20
- Field: game_date
- Source value: `1941-02-17`
- Canonical value: `1941-01-20`
- Evidence: tcu 1941-01-20: 1941-01-20
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 243. DISCREPANCY-RICE-1941-42-009-GAME_DATE

- Category: discrepancy
- Matchup: la-salle vs rice
- Dates: source 1941-12-28; canonical 1941-12-29
- Field: game_date
- Source value: `1941-12-28`
- Canonical value: `1941-12-29`
- Evidence: la-salle 1941-12-29: 1941-12-29
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 244. IDENTITY-RICE-1941-42-019

- Category: identity
- Matchup: rice vs tcu
- Dates: source 1942-02-12; canonical 1942-02-14;1942-02-20
- Field: game_identity
- Source value: `date=1942-02-12; score=44-37`
- Canonical value: `CBBG-0102664;CBBG-0102665`
- Evidence: CBBG-0102664 1941-1942 1942-02-14 44-37 sources=tcu; CBBG-0102665 1941-1942 1942-02-20 52-32 sources=tcu
- Recommended: `REVIEW_REQUIRED`
- Decision: `PENDING`
- Basis: [required before approval]

### 245. CONDITIONAL-DISCREPANCY-RICE-1941-42-019-CBBG-0102664-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1942-02-12; canonical 1942-02-14
- Field: game_date
- Source value: `1942-02-12`
- Canonical value: `1942-02-14`
- Evidence: tcu 1942-02-14: 1942-02-14
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 250. DISCREPANCY-RICE-1942-43-014-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1943-01-20; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 251. IDENTITY-RICE-1942-43-022

- Category: identity
- Matchup: rice vs tcu
- Dates: source 1943-02-22; canonical 1943-01-11;1943-02-27
- Field: game_identity
- Source value: `date=1943-02-22; score=36-28`
- Canonical value: `CBBG-0102678;CBBG-0102683`
- Evidence: CBBG-0102678 1942-1943 1943-01-11 23-27 sources=tcu; CBBG-0102683 1942-1943 1943-02-27 36-28 sources=tcu
- Recommended: `REVIEW_REQUIRED`
- Decision: `PENDING`
- Basis: [required before approval]

### 252. CONDITIONAL-DISCREPANCY-RICE-1942-43-022-CBBG-0102678-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1943-02-22; canonical 1943-01-11
- Field: game_date
- Source value: `1943-02-22`
- Canonical value: `1943-01-11`
- Evidence: tcu 1943-01-11: 1943-01-11
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102678`

### 256. CONDITIONAL-DISCREPANCY-RICE-1942-43-022-CBBG-0102683-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1943-02-22; canonical 1943-02-27
- Field: game_date
- Source value: `1943-02-22`
- Canonical value: `1943-02-27`
- Evidence: tcu 1943-02-27: 1943-02-27
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 258. CONDITIONAL-DISCREPANCY-RICE-1943-44-007-CBBG-0097456-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs texas-tech
- Dates: source 1943-12-28; canonical 1943-12-29
- Field: game_date
- Source value: `1943-12-28`
- Canonical value: `1943-12-29`
- Evidence: texas-tech 1943-12-29: 1943-12-29
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0097456`

### 259. CONDITIONAL-DISCREPANCY-RICE-1943-44-007-CBBG-0097456-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas-tech
- Dates: source 1943-12-28; canonical 1943-12-29
- Field: score
- Source value: `60-37`
- Canonical value: `60-36`
- Evidence: texas-tech 1943-12-29: 60-36
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 261. DISCREPANCY-RICE-1943-44-017-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1944-02-08; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 262. DISCREPANCY-RICE-1944-45-010-SCORE

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1945-01-12
- Field: score
- Source value: `70-62`
- Canonical value: `70-52`
- Evidence: smu 1945-01-12: 70-52
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 263. IDENTITY-RICE-1944-45-013

- Category: identity
- Matchup: rice vs texas-a-m
- Dates: source 1945-01-20; canonical [unknown];[unknown]
- Field: game_identity
- Source value: `date=1945-01-20; score=66-25`
- Canonical value: `CBBG-0065925;CBBG-0065929`
- Evidence: CBBG-0065925 1944-1945 [unknown] 53-22 sources=texas-a-m; CBBG-0065929 1944-1945 [unknown] 68-25 sources=texas-a-m
- Recommended: `REVIEW_REQUIRED`
- Decision: `PENDING`
- Basis: [required before approval]

### 264. CONDITIONAL-DISCREPANCY-RICE-1944-45-013-CBBG-0065925-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1945-01-20; canonical [unknown]
- Field: score
- Source value: `66-25`
- Canonical value: `53-22`
- Evidence: texas-a-m [unknown]: 53-22
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065925`

### 266. CONDITIONAL-DISCREPANCY-RICE-1944-45-013-CBBG-0065929-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1945-01-20; canonical [unknown]
- Field: score
- Source value: `66-25`
- Canonical value: `68-25`
- Evidence: texas-a-m [unknown]: 68-25
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0065929`

### 267. CONDITIONAL-DISCREPANCY-RICE-1944-45-013-CBBG-0065929-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1945-01-20; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas-a-m [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 269. DISCREPANCY-RICE-1944-45-020-SCORE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1945-02-14
- Field: score
- Source value: `74-65`
- Canonical value: `74-45`
- Evidence: texas 1945-02-14: 74-45
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 270. DISCREPANCY-RICE-1945-46-006-GAME_DATE

- Category: discrepancy
- Matchup: kansas vs rice
- Dates: source 1945-12-27; canonical 1945-12-26
- Field: game_date
- Source value: `1945-12-27`
- Canonical value: `1945-12-26`
- Evidence: kansas 1945-12-26: 1945-12-26
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 271. IDENTITY-RICE-1945-46-007

- Category: identity
- Matchup: rice vs texas
- Dates: source 1945-12-28; canonical 1945-12-27;1946-02-02;1946-02-13
- Field: game_identity
- Source value: `date=1945-12-28; score=55-35`
- Canonical value: `CBBG-0059353;CBBG-0059361;CBBG-0059364`
- Evidence: CBBG-0059353 1945-1946 1945-12-27 55-52 sources=texas; CBBG-0059361 1945-1946 1946-02-02 46-71 sources=texas; CBBG-0059364 1945-1946 1946-02-13 48-50 sources=texas
- Recommended: `REVIEW_REQUIRED`
- Decision: `PENDING`
- Basis: [required before approval]

### 272. CONDITIONAL-DISCREPANCY-RICE-1945-46-007-CBBG-0059353-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs texas
- Dates: source 1945-12-28; canonical 1945-12-27
- Field: game_date
- Source value: `1945-12-28`
- Canonical value: `1945-12-27`
- Evidence: texas 1945-12-27: 1945-12-27
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0059353`

### 273. CONDITIONAL-DISCREPANCY-RICE-1945-46-007-CBBG-0059353-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas
- Dates: source 1945-12-28; canonical 1945-12-27
- Field: score
- Source value: `55-35`
- Canonical value: `55-52`
- Evidence: texas 1945-12-27: 55-52
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 283. DISCREPANCY-RICE-1945-46-014-SCORE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1946-01-19
- Field: score
- Source value: `43-36`
- Canonical value: `43-35`
- Evidence: baylor 1946-01-19: 43-35
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 284. DISCREPANCY-RICE-1945-46-016-SCORE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1946-01-26
- Field: score
- Source value: `41-32`
- Canonical value: `40-32`
- Evidence: baylor 1946-01-26: 40-32
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 285. IDENTITY-RICE-1945-46-020

- Category: identity
- Matchup: rice vs arkansas
- Dates: source 1946-02-22; canonical 1946-02-04;1946-02-05
- Field: game_identity
- Source value: `date=1946-02-22; score=45-62`
- Canonical value: `CBBG-0003546;CBBG-0003547`
- Evidence: CBBG-0003546 1945-1946 1946-02-04 62-45 sources=arkansas; CBBG-0003547 1945-1946 1946-02-05 68-25 sources=arkansas
- Recommended: `REVIEW_REQUIRED`
- Decision: `PENDING`
- Basis: [required before approval]

### 286. CONDITIONAL-DISCREPANCY-RICE-1945-46-020-CBBG-0003546-GAME_DATE

- Category: conditional_discrepancy
- Matchup: arkansas vs rice
- Dates: source 1946-02-22; canonical 1946-02-04
- Field: game_date
- Source value: `1946-02-22`
- Canonical value: `1946-02-04`
- Evidence: arkansas 1946-02-04: 1946-02-04
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 290. CONDITIONAL-DISCREPANCY-RICE-1945-46-021-CBBG-0003546-GAME_DATE

- Category: conditional_discrepancy
- Matchup: arkansas vs rice
- Dates: source 1946-02-23; canonical 1946-02-04
- Field: game_date
- Source value: `1946-02-23`
- Canonical value: `1946-02-04`
- Evidence: arkansas 1946-02-04: 1946-02-04
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0003546`

### 292. CONDITIONAL-DISCREPANCY-RICE-1945-46-021-CBBG-0003547-GAME_DATE

- Category: conditional_discrepancy
- Matchup: arkansas vs rice
- Dates: source 1946-02-23; canonical 1946-02-05
- Field: game_date
- Source value: `1946-02-23`
- Canonical value: `1946-02-05`
- Evidence: arkansas 1946-02-05: 1946-02-05
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 294. DISCREPANCY-RICE-1946-47-004-SITE_TYPE

- Category: discrepancy
- Matchup: marquette vs rice
- Date: 1946-12-16
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: marquette 1946-12-16: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 295. DISCREPANCY-RICE-1946-47-013-SCORE

- Category: discrepancy
- Matchup: arkansas vs rice
- Date: 1947-01-11
- Field: score
- Source value: `65-53`
- Canonical value: `66-53`
- Evidence: arkansas 1947-01-11: 66-53
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 296. DISCREPANCY-RICE-1946-47-017-SCORE

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1947-02-07
- Field: score
- Source value: `66-46`
- Canonical value: `46-66`
- Evidence: smu 1947-02-07: 46-66
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 297. DISCREPANCY-RICE-1946-47-017-RESULT_WINNER_TEAM_KEY

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1947-02-07
- Field: result_winner_team_key
- Source value: `rice`
- Canonical value: `smu`
- Evidence: smu 1947-02-07: smu
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 298. DISCREPANCY-RICE-1947-48-003-SCORE

- Category: discrepancy
- Matchup: rice vs texas-tech
- Date: 1947-12-09
- Field: score
- Source value: `50-45`
- Canonical value: `50-43`
- Evidence: texas-tech 1947-12-09: 50-43
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 299. DISCREPANCY-RICE-1947-48-006-SITE_TYPE

- Category: discrepancy
- Matchup: creighton vs rice
- Date: 1947-12-18
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: creighton 1947-12-18: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 300. DISCREPANCY-RICE-1947-48-007-GAME_DATE

- Category: discrepancy
- Matchup: rice vs saint-louis
- Dates: source 1947-12-19; canonical 1947-12-20
- Field: game_date
- Source value: `1947-12-19`
- Canonical value: `1947-12-20`
- Evidence: saint-louis 1947-12-20: 1947-12-20
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 301. DISCREPANCY-RICE-1947-48-011-SCORE

- Category: discrepancy
- Matchup: rice vs wyoming
- Date: 1947-12-31
- Field: score
- Source value: `43-56`
- Canonical value: `43-58`
- Evidence: wyoming 1947-12-31: 43-58
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 302. DISCREPANCY-RICE-1948-49-002-GAME_DATE

- Category: discrepancy
- Matchup: lsu vs rice
- Dates: source 1948-12-03; canonical 1948-12-04
- Field: game_date
- Source value: `1948-12-03`
- Canonical value: `1948-12-04`
- Evidence: lsu 1948-12-04: 1948-12-04
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 303. DISCREPANCY-RICE-1948-49-008-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs saint-louis
- Date: 1948-12-21
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: saint-louis 1948-12-21: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 304. DISCREPANCY-RICE-1948-49-009-SITE_TYPE

- Category: discrepancy
- Matchup: long-island-university vs rice
- Dates: source 1948-12-27; canonical [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: long-island-university [unknown]: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 305. IDENTITY-RICE-1948-49-017

- Category: identity
- Matchup: rice vs tcu
- Dates: source 1949-02-09; canonical 1949-02-11;1949-02-18
- Field: game_identity
- Source value: `date=1949-02-09; score=66-59`
- Canonical value: `CBBG-0102758;CBBG-0102759`
- Evidence: CBBG-0102758 1948-1949 1949-02-11 66-59 sources=tcu; CBBG-0102759 1948-1949 1949-02-18 62-44 sources=tcu
- Recommended: `REVIEW_REQUIRED`
- Decision: `PENDING`
- Basis: [required before approval]

### 306. CONDITIONAL-DISCREPANCY-RICE-1948-49-017-CBBG-0102758-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1949-02-09; canonical 1949-02-11
- Field: game_date
- Source value: `1949-02-09`
- Canonical value: `1949-02-11`
- Evidence: tcu 1949-02-11: 1949-02-11
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 311. IDENTITY-RICE-1949-50-012

- Category: identity
- Matchup: rice vs tcu
- Dates: source 1950-01-06; canonical 1950-01-04;1950-02-11
- Field: game_identity
- Source value: `date=1950-01-06; score=80-61`
- Canonical value: `CBBG-0102769;CBBG-0102773`
- Evidence: CBBG-0102769 1949-1950 1950-01-04 80-61 sources=tcu; CBBG-0102773 1949-1950 1950-02-11 36-64 sources=tcu
- Recommended: `REVIEW_REQUIRED`
- Decision: `PENDING`
- Basis: [required before approval]

### 312. CONDITIONAL-DISCREPANCY-RICE-1949-50-012-CBBG-0102769-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1950-01-06; canonical 1950-01-04
- Field: game_date
- Source value: `1950-01-06`
- Canonical value: `1950-01-04`
- Evidence: tcu 1950-01-04: 1950-01-04
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 318. DISCREPANCY-RICE-1949-50-020-SCORE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1950-02-15
- Field: score
- Source value: `60-59`
- Canonical value: `60-49`
- Evidence: baylor 1950-02-15: 60-49
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 319. IDENTITY-RICE-1950-51-014

- Category: identity
- Matchup: rice vs baylor
- Dates: source 1951-01-13; canonical 1951-01-16;1951-02-12
- Field: game_identity
- Source value: `date=1951-01-13; score=55-69`
- Canonical value: `CBBG-0099513;CBBG-0099517`
- Evidence: CBBG-0099513 1950-1951 1951-01-16 69-55 sources=baylor; CBBG-0099517 1950-1951 1951-02-12 61-58 sources=baylor
- Recommended: `REVIEW_REQUIRED`
- Decision: `PENDING`
- Basis: [required before approval]

### 320. CONDITIONAL-DISCREPANCY-RICE-1950-51-014-CBBG-0099513-GAME_DATE

- Category: conditional_discrepancy
- Matchup: baylor vs rice
- Dates: source 1951-01-13; canonical 1951-01-16
- Field: game_date
- Source value: `1951-01-13`
- Canonical value: `1951-01-16`
- Evidence: baylor 1951-01-16: 1951-01-16
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 325. CONDITIONAL-DISCREPANCY-RICE-1950-51-017-CBBG-0003668-GAME_DATE

- Category: conditional_discrepancy
- Matchup: arkansas vs rice
- Dates: source 1951-02-01; canonical 1951-02-05
- Field: game_date
- Source value: `1951-02-01`
- Canonical value: `1951-02-05`
- Evidence: arkansas 1951-02-05: 1951-02-05
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 330. CONDITIONAL-DISCREPANCY-RICE-1950-51-018-CBBG-0059462-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs texas
- Dates: source 1951-02-05; canonical 1951-01-06
- Field: game_date
- Source value: `1951-02-05`
- Canonical value: `1951-01-06`
- Evidence: texas 1951-01-06: 1951-01-06
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0059462`

### 333. CONDITIONAL-DISCREPANCY-RICE-1950-51-018-CBBG-0059467-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs texas
- Dates: source 1951-02-05; canonical 1951-02-09
- Field: game_date
- Source value: `1951-02-05`
- Canonical value: `1951-02-09`
- Evidence: texas 1951-02-09: 1951-02-09
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 335. CONDITIONAL-DISCREPANCY-RICE-1950-51-019-CBBG-0099513-GAME_DATE

- Category: conditional_discrepancy
- Matchup: baylor vs rice
- Dates: source 1951-02-09; canonical 1951-01-16
- Field: game_date
- Source value: `1951-02-09`
- Canonical value: `1951-01-16`
- Evidence: baylor 1951-01-16: 1951-01-16
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099513`

### 338. CONDITIONAL-DISCREPANCY-RICE-1950-51-019-CBBG-0099517-GAME_DATE

- Category: conditional_discrepancy
- Matchup: baylor vs rice
- Dates: source 1951-02-09; canonical 1951-02-12
- Field: game_date
- Source value: `1951-02-09`
- Canonical value: `1951-02-12`
- Evidence: baylor 1951-02-12: 1951-02-12
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 340. CONDITIONAL-DISCREPANCY-RICE-1950-51-020-CBBG-0102781-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1951-02-12; canonical 1951-01-09
- Field: game_date
- Source value: `1951-02-12`
- Canonical value: `1951-01-09`
- Evidence: tcu 1951-01-09: 1951-01-09
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102781`

### 344. CONDITIONAL-DISCREPANCY-RICE-1950-51-020-CBBG-0102784-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1951-02-12; canonical 1951-02-17
- Field: game_date
- Source value: `1951-02-12`
- Canonical value: `1951-02-17`
- Evidence: tcu 1951-02-17: 1951-02-17
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 346. CONDITIONAL-DISCREPANCY-RICE-1950-51-021-CBBG-0066039-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1951-02-17; canonical 1951-01-04
- Field: game_date
- Source value: `1951-02-17`
- Canonical value: `1951-01-04`
- Evidence: texas-a-m 1951-01-04: 1951-01-04
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0066039`

### 349. CONDITIONAL-DISCREPANCY-RICE-1950-51-021-CBBG-0066046-SCORE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1951-02-17; canonical [unknown]
- Field: score
- Source value: `41-45`
- Canonical value: `42-45`
- Evidence: texas-a-m [unknown]: 42-45
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 351. DISCREPANCY-RICE-1952-53-006-GAME_DATE

- Category: discrepancy
- Matchup: rice vs tcu
- Dates: source 1952-12-26; canonical 1952-12-27
- Field: game_date
- Source value: `1952-12-26`
- Canonical value: `1952-12-27`
- Evidence: tcu 1952-12-27: 1952-12-27
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 352. IDENTITY-RICE-1952-53-007

- Category: identity
- Matchup: rice vs baylor
- Dates: source 1952-12-29; canonical 1952-12-27;1953-01-13;1953-02-17
- Field: game_identity
- Source value: `date=1952-12-29; score=65-56`
- Canonical value: `CBBG-0099535;CBBG-0099537;CBBG-0099542`
- Evidence: CBBG-0099535 1952-1953 1952-12-27 56-65 sources=baylor; CBBG-0099537 1952-1953 1953-01-13 63-75 sources=baylor; CBBG-0099542 1952-1953 1953-02-17 54-66 sources=baylor
- Recommended: `REVIEW_REQUIRED`
- Decision: `PENDING`
- Basis: [required before approval]

### 353. CONDITIONAL-DISCREPANCY-RICE-1952-53-007-CBBG-0099535-GAME_DATE

- Category: conditional_discrepancy
- Matchup: baylor vs rice
- Dates: source 1952-12-29; canonical 1952-12-27
- Field: game_date
- Source value: `1952-12-29`
- Canonical value: `1952-12-27`
- Evidence: baylor 1952-12-27: 1952-12-27
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 361. DISCREPANCY-RICE-1953-54-009-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1953-12-29
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: smu 1953-12-29: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 362. DISCREPANCY-RICE-1953-54-010-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1953-12-30
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: texas 1953-12-30: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 363. DISCREPANCY-RICE-1953-54-024-GAME_TYPE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1954-03-05
- Field: game_type
- Source value: `CONFERENCE_TOURNAMENT`
- Canonical value: `POSTSEASON`
- Evidence: texas 1954-03-05: POSTSEASON
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 364. DISCREPANCY-RICE-1953-54-025-GAME_TYPE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1954-03-08
- Field: game_type
- Source value: `CONFERENCE_TOURNAMENT`
- Canonical value: `POSTSEASON`
- Evidence: texas 1954-03-08: POSTSEASON
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 365. DISCREPANCY-RICE-1954-55-008-SITE_TYPE

- Category: discrepancy
- Matchup: arkansas vs rice
- Date: 1954-12-27
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `NEUTRAL`
- Evidence: arkansas 1954-12-27: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 366. DISCREPANCY-RICE-1954-55-009-SITE_TYPE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1954-12-28
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `NEUTRAL`
- Evidence: baylor 1954-12-28: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 367. DISCREPANCY-RICE-1955-56-010-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1955-12-29
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: texas 1955-12-29: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 368. DISCREPANCY-RICE-1955-56-021-SCORE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1956-02-14
- Field: score
- Source value: `58-65`
- Canonical value: `58-68`
- Evidence: baylor 1956-02-14: 58-68
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 369. DISCREPANCY-RICE-1956-57-004-SITE_TYPE

- Category: discrepancy
- Matchup: auburn vs rice
- Date: 1956-12-08
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: auburn 1956-12-08: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 370. DISCREPANCY-RICE-1956-57-010-GAME_DATE

- Category: discrepancy
- Matchup: baylor vs rice
- Dates: source 1956-12-27; canonical 1956-12-26
- Field: game_date
- Source value: `1956-12-27`
- Canonical value: `1956-12-26`
- Evidence: baylor 1956-12-26: 1956-12-26
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 371. DISCREPANCY-RICE-1956-57-010-SITE_TYPE

- Category: discrepancy
- Matchup: baylor vs rice
- Dates: source 1956-12-27; canonical 1956-12-26
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `NEUTRAL`
- Evidence: baylor 1956-12-26: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 372. DISCREPANCY-RICE-1956-57-011-SITE_TYPE

- Category: discrepancy
- Matchup: arkansas vs rice
- Date: 1956-12-28
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `NEUTRAL`
- Evidence: arkansas 1956-12-28: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 373. DISCREPANCY-RICE-1956-57-013-SCORE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Date: 1957-01-03
- Field: score
- Source value: `55-39`
- Canonical value: `53-39`
- Evidence: texas-a-m 1957-01-03: 53-39
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 374. DISCREPANCY-RICE-1957-58-003-SCORE

- Category: discrepancy
- Matchup: lsu vs rice
- Date: 1957-12-09
- Field: score
- Source value: `56-87`
- Canonical value: `56-81`
- Evidence: lsu 1957-12-09: 56-81
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 375. DISCREPANCY-RICE-1957-58-006-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs st-john-s
- Date: 1957-12-21
- Field: site_type
- Source value: `NEUTRAL`
- Canonical value: `TEAM_B_HOME`
- Evidence: st-john-s 1957-12-21: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 376. DISCREPANCY-RICE-1957-58-007-SITE_TYPE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1957-12-26
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `NEUTRAL`
- Evidence: baylor 1957-12-26: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 377. DISCREPANCY-RICE-1957-58-008-SITE_TYPE

- Category: discrepancy
- Matchup: arkansas vs rice
- Date: 1957-12-27
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `NEUTRAL`
- Evidence: arkansas 1957-12-27: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 378. DISCREPANCY-RICE-1957-58-009-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs tcu
- Date: 1957-12-28
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: tcu 1957-12-28: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 379. DISCREPANCY-RICE-1958-59-008-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1958-12-26
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: texas 1958-12-26: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 380. DISCREPANCY-RICE-1958-59-016-SCORE

- Category: discrepancy
- Matchup: rice vs texas-tech
- Date: 1959-02-03
- Field: score
- Source value: `52-61`
- Canonical value: `61-72`
- Evidence: texas-tech 1959-02-03: 61-72
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 381. DISCREPANCY-RICE-1959-60-008-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1959-12-28
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: texas 1959-12-28: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 382. DISCREPANCY-RICE-1959-60-009-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs tcu
- Date: 1959-12-29
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: tcu 1959-12-29: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 383. DISCREPANCY-RICE-1959-60-012-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1960-01-09
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: texas 1960-01-09: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 384. DISCREPANCY-RICE-1959-60-017-SCORE

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1960-02-09
- Field: score
- Source value: `58-75`
- Canonical value: `52-66`
- Evidence: smu 1960-02-09: 52-66
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 385. DISCREPANCY-RICE-1960-61-010-GAME_DATE

- Category: discrepancy
- Matchup: baylor vs rice
- Dates: source 1961-01-03; canonical 1961-01-04
- Field: game_date
- Source value: `1961-01-03`
- Canonical value: `1961-01-04`
- Evidence: baylor 1961-01-04: 1961-01-04
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 386. DISCREPANCY-RICE-1960-61-021-SCORE

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1961-02-24
- Field: score
- Source value: `64-63`
- Canonical value: `64-62`
- Evidence: smu 1961-02-24: 64-62
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 387. DISCREPANCY-RICE-1960-61-022-OVERTIME_PERIODS

- Category: discrepancy
- Matchup: rice vs texas-tech
- Date: 1961-02-27
- Field: overtime_periods
- Source value: `1`
- Canonical value: `0`
- Evidence: texas-tech 1961-02-27: 0
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 388. DISCREPANCY-RICE-1961-62-021-OVERTIME_PERIODS

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1962-02-24
- Field: overtime_periods
- Source value: `1`
- Canonical value: `0`
- Evidence: baylor 1962-02-24: 0
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 389. DISCREPANCY-RICE-1962-63-002-SCORE

- Category: discrepancy
- Matchup: rice vs tennessee
- Date: 1962-12-03
- Field: score
- Source value: `52-72`
- Canonical value: `52-75`
- Evidence: tennessee 1962-12-03: 52-75
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 390. IDENTITY-RICE-1962-63-007

- Category: identity
- Matchup: rice vs florida
- Dates: source 1962-12-26; canonical 1962-12-27
- Field: game_identity
- Source value: `date=1962-12-26; score=57-67`
- Canonical value: `CBBG-0018410`
- Evidence: CBBG-0018410 1962-1963 1962-12-27 66-57 sources=florida
- Recommended: `REVIEW_REQUIRED`
- Decision: `PENDING`
- Basis: [required before approval]

### 391. CONDITIONAL-DISCREPANCY-RICE-1962-63-007-CBBG-0018410-GAME_DATE

- Category: conditional_discrepancy
- Matchup: florida vs rice
- Dates: source 1962-12-26; canonical 1962-12-27
- Field: game_date
- Source value: `1962-12-26`
- Canonical value: `1962-12-27`
- Evidence: florida 1962-12-27: 1962-12-27
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0018410`

### 392. CONDITIONAL-DISCREPANCY-RICE-1962-63-007-CBBG-0018410-SCORE

- Category: conditional_discrepancy
- Matchup: florida vs rice
- Dates: source 1962-12-26; canonical 1962-12-27
- Field: score
- Source value: `67-57`
- Canonical value: `66-57`
- Evidence: florida 1962-12-27: 66-57
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 394. DISCREPANCY-RICE-1963-64-012-SCORE

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1964-01-11
- Field: score
- Source value: `72-92`
- Canonical value: `76-92`
- Evidence: smu 1964-01-11: 76-92
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 395. DISCREPANCY-RICE-1964-65-005-SITE_TYPE

- Category: discrepancy
- Matchup: auburn vs rice
- Date: 1964-12-17
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `NEUTRAL`
- Evidence: auburn 1964-12-17: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 396. DISCREPANCY-RICE-1964-65-008-GAME_DATE

- Category: discrepancy
- Matchup: florida-state vs rice
- Dates: source 1964-12-29; canonical 1964-12-30
- Field: game_date
- Source value: `1964-12-29`
- Canonical value: `1964-12-30`
- Evidence: florida-state 1964-12-30: 1964-12-30
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 397. DISCREPANCY-RICE-1964-65-009-GAME_DATE

- Category: discrepancy
- Matchup: lsu vs rice
- Dates: source 1964-12-30; canonical 1964-12-29
- Field: game_date
- Source value: `1964-12-30`
- Canonical value: `1964-12-29`
- Evidence: lsu 1964-12-29: 1964-12-29
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 398. DISCREPANCY-RICE-1964-65-012-SCORE

- Category: discrepancy
- Matchup: arkansas vs rice
- Date: 1965-01-12
- Field: score
- Source value: `79-62`
- Canonical value: `79-61`
- Evidence: arkansas 1965-01-12: 79-61
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 399. DISCREPANCY-RICE-1965-66-002-SITE_TYPE

- Category: discrepancy
- Matchup: alabama vs rice
- Date: 1965-12-04
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: alabama 1965-12-04: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 400. DISCREPANCY-RICE-1965-66-014-SCORE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1966-02-01
- Field: score
- Source value: `88-79`
- Canonical value: `88-76`
- Evidence: baylor 1966-02-01: 88-76
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 401. DISCREPANCY-RICE-1965-66-019-SCORE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1966-02-18
- Field: score
- Source value: `70-82`
- Canonical value: `70-89`
- Evidence: baylor 1966-02-18: 70-89
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 402. DISCREPANCY-RICE-1967-68-007-GAME_DATE

- Category: discrepancy
- Matchup: davidson vs rice
- Dates: source 1967-12-19; canonical 1967-12-18
- Field: game_date
- Source value: `1967-12-19`
- Canonical value: `1967-12-18`
- Evidence: davidson 1967-12-18: 1967-12-18
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 403. DISCREPANCY-RICE-1967-68-007-SITE_TYPE

- Category: discrepancy
- Matchup: davidson vs rice
- Dates: source 1967-12-19; canonical 1967-12-18
- Field: site_type
- Source value: `NEUTRAL`
- Canonical value: `TEAM_A_HOME`
- Evidence: davidson 1967-12-18: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 404. DISCREPANCY-RICE-1968-69-013-SITE_TYPE

- Category: discrepancy
- Matchup: georgia-tech vs rice
- Date: 1969-01-23
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: georgia-tech 1969-01-23: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 405. DISCREPANCY-RICE-1968-69-015-SCORE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1969-02-05
- Field: score
- Source value: `76-71`
- Canonical value: `76-70`
- Evidence: texas 1969-02-05: 76-70
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 406. DISCREPANCY-RICE-1968-69-018-SCORE

- Category: discrepancy
- Matchup: dayton vs rice
- Date: 1969-02-13
- Field: score
- Source value: `73-55`
- Canonical value: `58-55`
- Evidence: dayton 1969-02-13: 58-55
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 407. IDENTITY-RICE-1970-71-014

- Category: identity
- Matchup: rice vs texas-a-m
- Dates: source 1971-01-19; canonical 1971-01-26;1971-02-13
- Field: game_identity
- Source value: `date=1971-01-19; score=73-74`
- Canonical value: `CBBG-0066419;CBBG-0066422`
- Evidence: CBBG-0066419 1970-1971 1971-01-26 73-74 sources=texas-a-m; CBBG-0066422 1970-1971 1971-02-13 73-71 sources=texas-a-m
- Recommended: `REVIEW_REQUIRED`
- Decision: `PENDING`
- Basis: [required before approval]

### 408. CONDITIONAL-DISCREPANCY-RICE-1970-71-014-CBBG-0066419-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs texas-a-m
- Dates: source 1971-01-19; canonical 1971-01-26
- Field: game_date
- Source value: `1971-01-19`
- Canonical value: `1971-01-26`
- Evidence: texas-a-m 1971-01-26: 1971-01-26
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 414. CONDITIONAL-DISCREPANCY-RICE-1970-71-015-CBBG-0145790-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs smu
- Dates: source 1971-01-26; canonical 1971-01-19
- Field: game_date
- Source value: `1971-01-26`
- Canonical value: `1971-01-19`
- Evidence: smu 1971-01-19: 1971-01-19
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 420. DISCREPANCY-RICE-1971-72-014-SCORE

- Category: discrepancy
- Matchup: rice vs texas-tech
- Date: 1972-01-22
- Field: score
- Source value: `87-89`
- Canonical value: `85-89`
- Evidence: texas-tech 1972-01-22: 85-89
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 421. DISCREPANCY-RICE-1971-72-022-SCORE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1972-02-19
- Field: score
- Source value: `79-77`
- Canonical value: `79-72`
- Evidence: baylor 1972-02-19: 79-72
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 422. DISCREPANCY-RICE-1971-72-026-SCORE

- Category: discrepancy
- Matchup: arkansas vs rice
- Date: 1972-03-04
- Field: score
- Source value: `113-103`
- Canonical value: `113-108`
- Evidence: arkansas 1972-03-04: 113-108
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 423. DISCREPANCY-RICE-1973-74-019-SCORE

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1974-02-02
- Field: score
- Source value: `72-69`
- Canonical value: `73-69`
- Evidence: smu 1974-02-02: 73-69
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 424. DISCREPANCY-RICE-1973-74-023-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1974-02-16
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas 1974-02-16: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 425. DISCREPANCY-RICE-1975-76-016-SCORE

- Category: discrepancy
- Matchup: rice vs tcu
- Date: 1976-01-19
- Field: score
- Source value: `85-103`
- Canonical value: `87-103`
- Evidence: tcu 1976-01-19: 87-103
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 426. DISCREPANCY-RICE-1975-76-019-SCORE

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1976-01-28
- Field: score
- Source value: `67-85`
- Canonical value: `67-90`
- Evidence: smu 1976-01-28: 67-90
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 427. DISCREPANCY-RICE-1975-76-021-SCORE

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1976-02-03
- Field: score
- Source value: `71-91`
- Canonical value: `71-108`
- Evidence: smu 1976-02-03: 71-108
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 428. DISCREPANCY-RICE-1976-77-010-SITE_TYPE

- Category: discrepancy
- Matchup: duke vs rice
- Date: 1976-12-30
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: duke 1976-12-30: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 429. DISCREPANCY-RICE-1976-77-018-SCORE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1977-01-26
- Field: score
- Source value: `89-76`
- Canonical value: `89-73`
- Evidence: baylor 1977-01-26: 89-73
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 430. DISCREPANCY-RICE-1976-77-020-SCORE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1977-02-01
- Field: score
- Source value: `60-73`
- Canonical value: `60-76`
- Evidence: baylor 1977-02-01: 60-76
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 431. DISCREPANCY-RICE-1976-77-023-SITE_TYPE

- Category: discrepancy
- Matchup: arkansas vs rice
- Date: 1977-02-12
- Field: site_type
- Source value: `NEUTRAL`
- Canonical value: `TEAM_A_HOME`
- Evidence: arkansas 1977-02-12: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 432. DISCREPANCY-RICE-1977-78-007-GAME_DATE

- Category: discrepancy
- Matchup: oregon-state vs rice
- Dates: source 1977-12-28; canonical 1977-12-27
- Field: game_date
- Source value: `1977-12-28`
- Canonical value: `1977-12-27`
- Evidence: oregon-state 1977-12-27: 1977-12-27
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 433. DISCREPANCY-RICE-1977-78-009-SCORE

- Category: discrepancy
- Matchup: oregon vs rice
- Date: 1977-12-30
- Field: score
- Source value: `74-71`
- Canonical value: `77-74`
- Evidence: oregon 1977-12-30: 77-74
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 434. DISCREPANCY-RICE-1978-79-022-SCORE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1979-02-06
- Field: score
- Source value: `52-94`
- Canonical value: `52-95`
- Evidence: texas 1979-02-06: 52-95
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 435. DISCREPANCY-RICE-1979-80-001-SCORE

- Category: discrepancy
- Matchup: rice vs vanderbilt
- Date: 1979-11-30
- Field: score
- Source value: `75-95`
- Canonical value: `75-94`
- Evidence: vanderbilt 1979-11-30: 75-94
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 436. DISCREPANCY-RICE-1980-81-009-SCORE

- Category: discrepancy
- Matchup: houston vs rice
- Date: 1981-01-03
- Field: score
- Source value: `63-57`
- Canonical value: `62-57`
- Evidence: houston 1981-01-03: 62-57
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 437. DISCREPANCY-RICE-1981-82-007-SITE_TYPE

- Category: discrepancy
- Matchup: la-salle vs rice
- Date: 1981-12-19
- Field: site_type
- Source value: `NEUTRAL`
- Canonical value: `UNKNOWN`
- Evidence: la-salle 1981-12-19: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 438. DISCREPANCY-RICE-1981-82-012-SCORE

- Category: discrepancy
- Matchup: nc-state vs rice
- Date: 1981-12-30
- Field: score
- Source value: `47-71`
- Canonical value: `47-51`
- Evidence: nc-state 1981-12-30: 47-51
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 439. IDENTITY-RICE-1981-82-027

- Category: identity
- Matchup: rice vs arkansas
- Dates: source 1982-02-20; canonical 1982-01-29;1982-02-10
- Field: game_identity
- Source value: `date=1982-02-20; score=65-72`
- Canonical value: `CBBG-0004427;CBBG-0004434`
- Evidence: CBBG-0004427 1981-1982 1982-01-29 60-54 sources=arkansas; CBBG-0004434 1981-1982 1982-02-10 72-65 sources=arkansas
- Recommended: `REVIEW_REQUIRED`
- Decision: `PENDING`
- Basis: [required before approval]

### 440. CONDITIONAL-DISCREPANCY-RICE-1981-82-027-CBBG-0004427-GAME_DATE

- Category: conditional_discrepancy
- Matchup: arkansas vs rice
- Dates: source 1982-02-20; canonical 1982-01-29
- Field: game_date
- Source value: `1982-02-20`
- Canonical value: `1982-01-29`
- Evidence: arkansas 1982-01-29: 1982-01-29
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0004427`

### 443. CONDITIONAL-DISCREPANCY-RICE-1981-82-027-CBBG-0004434-GAME_DATE

- Category: conditional_discrepancy
- Matchup: arkansas vs rice
- Dates: source 1982-02-20; canonical 1982-02-10
- Field: game_date
- Source value: `1982-02-20`
- Canonical value: `1982-02-10`
- Evidence: arkansas 1982-02-10: 1982-02-10
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 445. DISCREPANCY-RICE-1982-83-019-SCORE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1983-02-05
- Field: score
- Source value: `48-65`
- Canonical value: `48-54`
- Evidence: baylor 1983-02-05: 48-54
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 446. DISCREPANCY-RICE-1983-84-009-GAME_DATE

- Category: discrepancy
- Matchup: ole-miss vs rice
- Dates: source 1983-12-30; canonical 1983-12-31
- Field: game_date
- Source value: `1983-12-30`
- Canonical value: `1983-12-31`
- Evidence: ole-miss 1983-12-31: 1983-12-31
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 447. DISCREPANCY-RICE-1985-86-017-SCORE

- Category: discrepancy
- Matchup: baylor vs rice
- Date: 1986-01-22
- Field: score
- Source value: `53-49`
- Canonical value: `55-49`
- Evidence: baylor 1986-01-22: 55-49
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 448. DISCREPANCY-RICE-1986-87-002-SCORE

- Category: discrepancy
- Matchup: rice vs stanford
- Date: 1986-11-29
- Field: score
- Source value: `52-77`
- Canonical value: `52-72`
- Evidence: stanford 1986-11-29: 52-72
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 449. DISCREPANCY-RICE-1986-87-022-SCORE

- Category: discrepancy
- Matchup: houston vs rice
- Date: 1987-02-07
- Field: score
- Source value: `75-62`
- Canonical value: `76-62`
- Evidence: houston 1987-02-07: 76-62
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 450. DISCREPANCY-RICE-1987-88-008-SCORE

- Category: discrepancy
- Matchup: nevada vs rice
- Date: 1987-12-27
- Field: score
- Source value: `86-73`
- Canonical value: `85-73`
- Evidence: nevada 1987-12-27: 85-73
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 451. DISCREPANCY-RICE-1988-89-023-SCORE

- Category: discrepancy
- Matchup: rice vs tcu
- Date: 1989-02-15
- Field: score
- Source value: `70-67`
- Canonical value: `77-67`
- Evidence: tcu 1989-02-15: 77-67
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 452. DISCREPANCY-RICE-1988-89-027-SCORE

- Category: discrepancy
- Matchup: arkansas vs rice
- Date: 1989-03-01
- Field: score
- Source value: `83-73`
- Canonical value: `83-70`
- Evidence: arkansas 1989-03-01: 83-70
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 453. DISCREPANCY-RICE-1989-90-015-SCORE

- Category: discrepancy
- Matchup: rice vs smu
- Date: 1990-01-20
- Field: score
- Source value: `58-55`
- Canonical value: `58-57`
- Evidence: smu 1990-01-20: 58-57
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 454. DISCREPANCY-RICE-1989-90-016-SCORE

- Category: discrepancy
- Matchup: rice vs texas-a-m
- Date: 1990-01-24
- Field: score
- Source value: `82-84`
- Canonical value: `82-89`
- Evidence: texas-a-m 1990-01-24: 82-89
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 455. DISCREPANCY-RICE-1989-90-017-SCORE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1990-01-27
- Field: score
- Source value: `84-97`
- Canonical value: `84-96`
- Evidence: texas 1990-01-27: 84-96
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 456. DISCREPANCY-RICE-1990-91-005-SITE_TYPE

- Category: discrepancy
- Matchup: georgetown vs rice
- Date: 1990-12-08
- Field: site_type
- Source value: `NEUTRAL`
- Canonical value: `TEAM_B_HOME`
- Evidence: georgetown 1990-12-08: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 457. DISCREPANCY-RICE-1990-91-021-SCORE

- Category: discrepancy
- Matchup: houston vs rice
- Date: 1991-02-10
- Field: score
- Source value: `69-70`
- Canonical value: `69-79`
- Evidence: houston 1991-02-10: 69-79
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 458. DISCREPANCY-RICE-1991-92-030-SCORE

- Category: discrepancy
- Matchup: rice vs texas
- Date: 1992-03-05
- Field: score
- Source value: `103-97`
- Canonical value: `107-93`
- Evidence: texas 1992-03-05: 107-93
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 459. DISCREPANCY-RICE-1992-93-001-SITE_TYPE

- Category: discrepancy
- Matchup: michigan vs rice
- Date: 1992-12-01
- Field: site_type
- Source value: `NEUTRAL`
- Canonical value: `TEAM_B_HOME`
- Evidence: michigan 1992-12-01: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 460. DISCREPANCY-RICE-1992-93-012-SCORE

- Category: discrepancy
- Matchup: rice vs tcu
- Date: 1993-01-16
- Field: score
- Source value: `84-67`
- Canonical value: `84-65`
- Evidence: tcu 1993-01-16: 84-65
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 461. DISCREPANCY-RICE-1993-94-002-SCORE

- Category: discrepancy
- Matchup: nevada vs rice
- Date: 1993-11-28
- Field: score
- Source value: `64-74`
- Canonical value: `74-84`
- Evidence: nevada 1993-11-28: 74-84
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 462. DISCREPANCY-RICE-1994-95-022-GAME_DATE

- Category: discrepancy
- Matchup: rice vs tcu
- Dates: source 1995-02-19; canonical 1995-02-18
- Field: game_date
- Source value: `1995-02-19`
- Canonical value: `1995-02-18`
- Evidence: tcu 1995-02-18: 1995-02-18
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 463. DISCREPANCY-RICE-1994-95-026-GAME_DATE

- Category: discrepancy
- Matchup: rice vs texas
- Dates: source 1995-03-05; canonical 1995-03-04
- Field: game_date
- Source value: `1995-03-05`
- Canonical value: `1995-03-04`
- Evidence: texas 1995-03-04: 1995-03-04
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 464. DISCREPANCY-RICE-1997-98-018-SCORE

- Category: discrepancy
- Matchup: rice vs san-diego-state
- Date: 1998-01-24
- Field: score
- Source value: `51-62`
- Canonical value: `59-62`
- Evidence: san-diego-state 1998-01-24: 59-62
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 465. DISCREPANCY-RICE-1997-98-019-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs tcu
- Date: 1998-01-29
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: tcu 1998-01-29: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 466. DISCREPANCY-RICE-2002-03-004-SITE_TYPE

- Category: discrepancy
- Matchup: byu vs rice
- Date: 2002-11-30
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: byu 2002-11-30: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 467. DISCREPANCY-RICE-2004-05-019-SCORE

- Category: discrepancy
- Matchup: rice vs utep
- Date: 2005-02-05
- Field: score
- Source value: `72-73`
- Canonical value: `71-73`
- Evidence: utep 2005-02-05: 71-73
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 468. DISCREPANCY-RICE-2005-06-025-SITE_TYPE

- Category: discrepancy
- Matchup: rice vs ucf
- Date: 2006-02-25
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: ucf 2006-02-25: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 469. DISCREPANCY-RICE-2006-07-002-SCORE

- Category: discrepancy
- Matchup: gonzaga vs rice
- Date: 2006-11-14
- Field: score
- Source value: `80-50`
- Canonical value: `88-50`
- Evidence: gonzaga 2006-11-14: 88-50
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 470. DISCREPANCY-RICE-2006-07-002-SITE_TYPE

- Category: discrepancy
- Matchup: gonzaga vs rice
- Date: 2006-11-14
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `NEUTRAL`
- Evidence: gonzaga 2006-11-14: NEUTRAL
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 471. DISCREPANCY-RICE-2024-25-010-SCORE

- Category: discrepancy
- Matchup: rice vs texas-state
- Date: 2024-12-08
- Field: score
- Source value: `66-75`
- Canonical value: `66-74`
- Evidence: texas-state 2024-12-08: 66-74
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]

### 472. CONDITIONAL-DISCREPANCY-RICE-1923-24-015-CBBG-0003053-SCORE

- Category: conditional_discrepancy
- Matchup: arkansas vs rice
- Date: 1924-02-22
- Field: score
- Source value: `29-22`
- Canonical value: `19-22`
- Evidence: arkansas 1924-02-22: 19-22
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 475. CONDITIONAL-DISCREPANCY-RICE-1923-24-016-CBBG-0003053-GAME_DATE

- Category: conditional_discrepancy
- Matchup: arkansas vs rice
- Dates: source 1924-02-23; canonical 1924-02-22
- Field: game_date
- Source value: `1924-02-23`
- Canonical value: `1924-02-22`
- Evidence: arkansas 1924-02-22: 1924-02-22
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0003053`

### 476. CONDITIONAL-DISCREPANCY-RICE-1923-24-016-CBBG-0003053-SCORE

- Category: conditional_discrepancy
- Matchup: arkansas vs rice
- Dates: source 1924-02-23; canonical 1924-02-22
- Field: score
- Source value: `19-30`
- Canonical value: `19-22`
- Evidence: arkansas 1924-02-22: 19-22
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 478. CONDITIONAL-DISCREPANCY-RICE-1931-32-013-CBBG-0003232-GAME_DATE

- Category: conditional_discrepancy
- Matchup: arkansas vs rice
- Dates: source 1932-02-26; canonical 1932-02-29
- Field: game_date
- Source value: `1932-02-26`
- Canonical value: `1932-02-29`
- Evidence: arkansas 1932-02-29: 1932-02-29
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 481. CONDITIONAL-DISCREPANCY-RICE-1931-32-014-CBBG-0003232-GAME_DATE

- Category: conditional_discrepancy
- Matchup: arkansas vs rice
- Dates: source 1932-02-27; canonical 1932-02-29
- Field: game_date
- Source value: `1932-02-27`
- Canonical value: `1932-02-29`
- Evidence: arkansas 1932-02-29: 1932-02-29
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 483. CONDITIONAL-DISCREPANCY-RICE-1927-28-011-CBBG-0102513-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1928-02-24; canonical 1928-02-13
- Field: game_date
- Source value: `1928-02-24`
- Canonical value: `1928-02-13`
- Evidence: tcu 1928-02-13: 1928-02-13
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 488. CONDITIONAL-DISCREPANCY-RICE-1927-28-012-CBBG-0102513-GAME_DATE

- Category: conditional_discrepancy
- Matchup: rice vs tcu
- Dates: source 1928-02-25; canonical 1928-02-13
- Field: game_date
- Source value: `1928-02-25`
- Canonical value: `1928-02-13`
- Evidence: tcu 1928-02-13: 1928-02-13
- Recommended: `KEEP_CANONICAL`
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]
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
- Decision: `PENDING`
- Basis: [required before approval]

### 493. CANONICAL-SITE-PATCH-CBBG-0003053

- Category: canonical_site_patch
- Matchup: arkansas vs rice
- Dates: source [unknown]; canonical 1924-02-22
- Field: site_metadata
- Source value: `[no target source row]`
- Canonical value: `{"site_city":"","site_state":"","site_type":"TEAM_B_HOME","venue_id":"","venue_key":""}`
- Evidence: Canonical target-HOME game is preserved only by reciprocal assertion(s) from arkansas; documented target HOME chronology yields 0 candidate physical venue(s): no uniquely covering HOME venue relationship. An explicit owner-reviewed site patch is required rather than a chronology guess. This review applies only if no pending target identity is approved as a match to this canonical game.
- Recommended: `REVIEW_REQUIRED`
- Decision: `PENDING`
- Basis: [required before approval]

### 494. CANONICAL-SITE-PATCH-CBBG-0003054

- Category: canonical_site_patch
- Matchup: arkansas vs rice
- Dates: source [unknown]; canonical 1924-02-23
- Field: site_metadata
- Source value: `[no target source row]`
- Canonical value: `{"site_city":"","site_state":"","site_type":"TEAM_B_HOME","venue_id":"","venue_key":""}`
- Evidence: Canonical target-HOME game is preserved only by reciprocal assertion(s) from arkansas; documented target HOME chronology yields 0 candidate physical venue(s): no uniquely covering HOME venue relationship. An explicit owner-reviewed site patch is required rather than a chronology guess. This review applies only if no pending target identity is approved as a match to this canonical game.
- Recommended: `REVIEW_REQUIRED`
- Decision: `PENDING`
- Basis: [required before approval]

### 495. CANONICAL-SITE-PATCH-CBBG-0003231

- Category: canonical_site_patch
- Matchup: arkansas vs rice
- Dates: source [unknown]; canonical 1932-02-27
- Field: site_metadata
- Source value: `[no target source row]`
- Canonical value: `{"site_city":"","site_state":"","site_type":"TEAM_B_HOME","venue_id":"","venue_key":""}`
- Evidence: Canonical target-HOME game is preserved only by reciprocal assertion(s) from arkansas; documented target HOME chronology yields 0 candidate physical venue(s): no uniquely covering HOME venue relationship. An explicit owner-reviewed site patch is required rather than a chronology guess. This review applies only if no pending target identity is approved as a match to this canonical game.
- Recommended: `REVIEW_REQUIRED`
- Decision: `PENDING`
- Basis: [required before approval]

### 496. CANONICAL-SITE-PATCH-CBBG-0003232

- Category: canonical_site_patch
- Matchup: arkansas vs rice
- Dates: source [unknown]; canonical 1932-02-29
- Field: site_metadata
- Source value: `[no target source row]`
- Canonical value: `{"site_city":"","site_state":"","site_type":"TEAM_B_HOME","venue_id":"","venue_key":""}`
- Evidence: Canonical target-HOME game is preserved only by reciprocal assertion(s) from arkansas; documented target HOME chronology yields 0 candidate physical venue(s): no uniquely covering HOME venue relationship. An explicit owner-reviewed site patch is required rather than a chronology guess. This review applies only if no pending target identity is approved as a match to this canonical game.
- Recommended: `REVIEW_REQUIRED`
- Decision: `PENDING`
- Basis: [required before approval]

### 497. CANONICAL-SITE-PATCH-CBBG-0065549

- Category: canonical_site_patch
- Matchup: rice vs texas-a-m
- Date: [unknown]
- Field: site_metadata
- Source value: `[no target source row]`
- Canonical value: `{"site_city":"","site_state":"","site_type":"TEAM_A_HOME","venue_id":"","venue_key":""}`
- Evidence: Canonical target-HOME game is preserved only by reciprocal assertion(s) from texas-a-m; documented target HOME chronology yields 0 candidate physical venue(s): no uniquely covering HOME venue relationship. An explicit owner-reviewed site patch is required rather than a chronology guess. This review applies only if no pending target identity is approved as a match to this canonical game.
- Recommended: `REVIEW_REQUIRED`
- Decision: `PENDING`
- Basis: [required before approval]

### 498. CANONICAL-SITE-PATCH-CBBG-0065629

- Category: canonical_site_patch
- Matchup: rice vs texas-a-m
- Date: [unknown]
- Field: site_metadata
- Source value: `[no target source row]`
- Canonical value: `{"site_city":"","site_state":"","site_type":"TEAM_A_HOME","venue_id":"","venue_key":""}`
- Evidence: Canonical target-HOME game is preserved only by reciprocal assertion(s) from texas-a-m; documented target HOME chronology yields 0 candidate physical venue(s): no uniquely covering HOME venue relationship. An explicit owner-reviewed site patch is required rather than a chronology guess. This review applies only if no pending target identity is approved as a match to this canonical game.
- Recommended: `REVIEW_REQUIRED`
- Decision: `PENDING`
- Basis: [required before approval]

### 499. CANONICAL-SITE-PATCH-CBBG-0065859

- Category: canonical_site_patch
- Matchup: rice vs texas-a-m
- Date: [unknown]
- Field: site_metadata
- Source value: `[no target source row]`
- Canonical value: `{"site_city":"","site_state":"","site_type":"TEAM_A_HOME","venue_id":"","venue_key":""}`
- Evidence: Canonical target-HOME game is preserved only by reciprocal assertion(s) from texas-a-m; documented target HOME chronology yields 0 candidate physical venue(s): no uniquely covering HOME venue relationship. An explicit owner-reviewed site patch is required rather than a chronology guess. This review applies only if no pending target identity is approved as a match to this canonical game.
- Recommended: `REVIEW_REQUIRED`
- Decision: `PENDING`
- Basis: [required before approval]

### 500. CANONICAL-SITE-PATCH-CBBG-0066046

- Category: canonical_site_patch
- Matchup: rice vs texas-a-m
- Date: [unknown]
- Field: site_metadata
- Source value: `[no target source row]`
- Canonical value: `{"site_city":"","site_state":"","site_type":"TEAM_A_HOME","venue_id":"","venue_key":""}`
- Evidence: Canonical target-HOME game is preserved only by reciprocal assertion(s) from texas-a-m; documented target HOME chronology yields 0 candidate physical venue(s): no uniquely covering HOME venue relationship. An explicit owner-reviewed site patch is required rather than a chronology guess. This review applies only if no pending target identity is approved as a match to this canonical game.
- Recommended: `REVIEW_REQUIRED`
- Decision: `PENDING`
- Basis: [required before approval]

### 501. CANONICAL-SITE-PATCH-CBBG-0099052

- Category: canonical_site_patch
- Matchup: baylor vs rice
- Dates: source [unknown]; canonical 1915-12-31
- Field: site_metadata
- Source value: `[no target source row]`
- Canonical value: `{"site_city":"","site_state":"","site_type":"TEAM_B_HOME","venue_id":"","venue_key":""}`
- Evidence: Canonical target-HOME game is preserved only by reciprocal assertion(s) from baylor; documented target HOME chronology yields 0 candidate physical venue(s): no uniquely covering HOME venue relationship. An explicit owner-reviewed site patch is required rather than a chronology guess. This review applies only if no pending target identity is approved as a match to this canonical game.
- Recommended: `REVIEW_REQUIRED`
- Decision: `PENDING`
- Basis: [required before approval]

### 502. CANONICAL-SITE-PATCH-CBBG-0099053

- Category: canonical_site_patch
- Matchup: baylor vs rice
- Dates: source [unknown]; canonical 1916-01-01
- Field: site_metadata
- Source value: `[no target source row]`
- Canonical value: `{"site_city":"","site_state":"","site_type":"TEAM_B_HOME","venue_id":"","venue_key":""}`
- Evidence: Canonical target-HOME game is preserved only by reciprocal assertion(s) from baylor; documented target HOME chronology yields 0 candidate physical venue(s): no uniquely covering HOME venue relationship. An explicit owner-reviewed site patch is required rather than a chronology guess. This review applies only if no pending target identity is approved as a match to this canonical game.
- Recommended: `REVIEW_REQUIRED`
- Decision: `PENDING`
- Basis: [required before approval]

### 503. CANONICAL-SITE-PATCH-CBBG-0099130

- Category: canonical_site_patch
- Matchup: baylor vs rice
- Dates: source [unknown]; canonical 1922-03-04
- Field: site_metadata
- Source value: `[no target source row]`
- Canonical value: `{"site_city":"","site_state":"","site_type":"TEAM_B_HOME","venue_id":"","venue_key":""}`
- Evidence: Canonical target-HOME game is preserved only by reciprocal assertion(s) from baylor; documented target HOME chronology yields 0 candidate physical venue(s): no uniquely covering HOME venue relationship. An explicit owner-reviewed site patch is required rather than a chronology guess. This review applies only if no pending target identity is approved as a match to this canonical game.
- Recommended: `REVIEW_REQUIRED`
- Decision: `PENDING`
- Basis: [required before approval]

### 504. CANONICAL-SITE-PATCH-CBBG-0102758

- Category: canonical_site_patch
- Matchup: rice vs tcu
- Dates: source [unknown]; canonical 1949-02-11
- Field: site_metadata
- Source value: `[no target source row]`
- Canonical value: `{"site_city":"","site_state":"","site_type":"TEAM_A_HOME","venue_id":"","venue_key":""}`
- Evidence: Canonical target-HOME game is preserved only by reciprocal assertion(s) from tcu; documented target HOME chronology yields 0 candidate physical venue(s): no uniquely covering HOME venue relationship. An explicit owner-reviewed site patch is required rather than a chronology guess. This review applies only if no pending target identity is approved as a match to this canonical game.
- Recommended: `REVIEW_REQUIRED`
- Decision: `PENDING`
- Basis: [required before approval]

### 505. CANONICAL-SITE-PATCH-CBBG-0102769

- Category: canonical_site_patch
- Matchup: rice vs tcu
- Dates: source [unknown]; canonical 1950-01-04
- Field: site_metadata
- Source value: `[no target source row]`
- Canonical value: `{"site_city":"","site_state":"","site_type":"TEAM_A_HOME","venue_id":"","venue_key":""}`
- Evidence: Canonical target-HOME game is preserved only by reciprocal assertion(s) from tcu; documented target HOME chronology yields 0 candidate physical venue(s): no uniquely covering HOME venue relationship. An explicit owner-reviewed site patch is required rather than a chronology guess. This review applies only if no pending target identity is approved as a match to this canonical game.
- Recommended: `REVIEW_REQUIRED`
- Decision: `PENDING`
- Basis: [required before approval]

### 506. ACCOMPLISHMENTS-RICE

- Category: accomplishments
- Matchup: rice
- Date: [unknown]
- Field: program_accomplishments
- Source value: `{"best_finish_key":"ELITE_EIGHT","best_finish_year":"1942","conference_regular_season_championships":"10","conference_tournament_championships":"0","final_four_appearances":"0","national_championships":"0","ncaa_tournament_appearances":"4"}`
- Canonical value: `{"best_finish_key":"ELITE_EIGHT","best_finish_year":1942,"final_four_appearances":0,"national_championships":0,"ncaa_tournament_appearances":4}`
- Evidence: Canonical NCAA fields match; conference titles still require authoritative source verification.
- Recommended: `VERIFY_REFERENCE_VALUES`
- Decision: `PENDING`
- Basis: [required before approval]

### 507. PUBLICATION-RICE

- Category: publication
- Matchup: rice
- Date: [unknown]
- Field: public_page_enabled
- Source value: `No`
- Canonical value: `Yes`
- Evidence: 2,778 publication-eligible source rows; 2,778 top-level source rows; 51 identity reviews; 199 definite and 242 conditional discrepancies.
- Recommended: `ENABLE_PUBLIC_PAGE`
- Decision: `PENDING`
- Basis: [required before approval]
