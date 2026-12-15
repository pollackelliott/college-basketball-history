# texas-state onboarding review

Generated: 2026-12-15T21:27:14.191899+00:00
Input fingerprint: `3468afdf8d45c7584adbb4bfb4ff1adc004b55a3e48bbe690c1c8af27fa32f6c`
Approved plan: `89da4e28dbe80855c361fb1b1402b8cf98b2ff1a294ed9c230f2851c8d8f665e`

## Preflight summary

- Source rows: 2,707
- Publication-eligible rows: 2,707
- Top-level rows: 1,249
- Publication-excluded researched rows: 0
- Existing matches: 1,367
- New canonical games: 1,327
- Identity reviews: 13
- Safe enrichment fields: 76
- Discrepancies: 35
- Conditional discrepancies: 48
- Canonical-only site reviews: 0
- Affected existing public programs: air-force, arizona-state, arkansas, baylor, boise-state, california, central-connecticut, colorado, colorado-state, davidson, depaul, duquesne, fordham, gonzaga, hawai-i, houston, iowa, kansas-state, kentucky, long-island-university, lsu, miami, minnesota, mississippi-state, missouri, nebraska, new-mexico, north-texas, northwestern, oklahoma, ole-miss, penn-state, purdue, rhode-island, rice, saint-louis, san-diego-state, san-jose-state, smu, tcu, texas, texas-a-m, texas-tech, uconn, unlv, utah, utah-state, utep, vanderbilt, washington-state, wyoming

## Blockers

- None.

## Warnings

- None.

## Non-substantive site-gap provenance

- None.

## Owner decisions

### 1. IDENTITY-TXST-EXP-S1-000002

- Category: identity
- Matchup: texas-state vs texas
- Dates: source [unknown]; canonical 1921-01-08
- Field: game_identity
- Source value: `date=[unknown]; score=4-31`
- Canonical value: `CBBG-0058837`
- Evidence: CBBG-0058837 1920-1921 1921-01-08 34-6 sources=texas
- Recommended: `REVIEW_REQUIRED`
- Decision: `FORCE_NEW`
- Basis: Separate admitted 4-31 loss; the 6-34 loss already matches CBBG-0058837. Preserve unknown date. Target date=[unknown]; score=4-31; reciprocal CBBG-0058837 1920-1921 1921-01-08 34-6 sources=texas

### 2. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000002-CBBG-0058837-SCORE

- Category: conditional_discrepancy
- Matchup: texas vs texas-state
- Dates: source [unknown]; canonical 1921-01-08
- Field: score
- Source value: `31-4`
- Canonical value: `34-6`
- Evidence: texas 1921-01-08: 34-6
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was FORCE_NEW
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0058837`

### 3. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000002-CBBG-0058837-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: texas vs texas-state
- Dates: source [unknown]; canonical 1921-01-08
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_A_HOME`
- Evidence: texas 1921-01-08: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was FORCE_NEW
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0058837`

### 4. DISCREPANCY-TXST-EXP-S1-000022-SITE_TYPE

- Category: discrepancy
- Matchup: north-texas vs texas-state
- Dates: source [unknown]; canonical 1922-01-20
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_B_HOME`
- Evidence: north-texas 1922-01-20: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Reciprocal positive site versus researched unknown; no competing positive claim. Target: UNKNOWN; canonical: TEAM_B_HOME.

### 5. DISCREPANCY-TXST-EXP-S1-000048-SCORE

- Category: discrepancy
- Matchup: north-texas vs texas-state
- Date: [unknown]
- Field: score
- Source value: `12-21`
- Canonical value: `21-26`
- Evidence: north-texas [unknown]: 21-26
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing institutional assertions not decisively resolved by accepted evidence; preserve uncertainty and both claims. Target: 12-21; canonical: 21-26.

### 6. DISCREPANCY-TXST-EXP-S1-000048-SITE_TYPE

- Category: discrepancy
- Matchup: north-texas vs texas-state
- Date: [unknown]
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_B_HOME`
- Evidence: north-texas [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Reciprocal positive site versus researched unknown; no competing positive claim. Target: UNKNOWN; canonical: TEAM_B_HOME.

### 7. DISCREPANCY-TXST-EXP-S1-000056-SITE_TYPE

- Category: discrepancy
- Matchup: north-texas vs texas-state
- Date: [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: north-texas [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Accepted frozen positive site versus canonical unknown; no invented venue. Target: TEAM_A_HOME; canonical: UNKNOWN.

### 8. DISCREPANCY-TXST-EXP-S1-000057-SITE_TYPE

- Category: discrepancy
- Matchup: north-texas vs texas-state
- Date: [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: north-texas [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Accepted frozen positive site versus canonical unknown; no invented venue. Target: TEAM_A_HOME; canonical: UNKNOWN.

### 9. IDENTITY-TXST-EXP-S1-000066

- Category: identity
- Matchup: texas-state vs north-texas
- Dates: source [unknown]; canonical [unknown];[unknown]
- Field: game_identity
- Source value: `date=[unknown]; score=19-25`
- Canonical value: `CBBG-0228623;CBBG-0228624`
- Evidence: CBBG-0228623 1924-1925 [unknown] 23-21 sources=north-texas; CBBG-0228624 1924-1925 [unknown] 25-18 sources=north-texas
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0228624`
- Basis: Other candidate already has fixed confident target identity; remaining candidate agrees most closely on result and score. Exact score/date uncertainty remains. Target date=[unknown]; score=19-25; reciprocal CBBG-0228623 1924-1925 [unknown] 23-21 sources=north-texas; CBBG-0228624 1924-1925 [unknown] 25-18 sources=north-texas

### 10. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000066-CBBG-0228623-SCORE

- Category: conditional_discrepancy
- Matchup: north-texas vs texas-state
- Date: [unknown]
- Field: score
- Source value: `25-19`
- Canonical value: `23-21`
- Evidence: north-texas [unknown]: 23-21
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0228624
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0228623`

### 11. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000066-CBBG-0228624-SCORE

- Category: discrepancy
- Matchup: north-texas vs texas-state
- Date: [unknown]
- Field: score
- Source value: `25-19`
- Canonical value: `25-18`
- Evidence: north-texas [unknown]: 25-18
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing institutional assertions not decisively resolved by accepted evidence; preserve uncertainty and both claims. Target: 25-19; canonical: 25-18.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0228624`

### 12. IDENTITY-TXST-EXP-S1-000085

- Category: identity
- Matchup: texas-state vs north-texas
- Dates: source [unknown]; canonical [unknown];[unknown]
- Field: game_identity
- Source value: `date=[unknown]; score=20-24`
- Canonical value: `CBBG-0228647;CBBG-0228648`
- Evidence: CBBG-0228647 1925-1926 [unknown] 27-20 sources=north-texas; CBBG-0228648 1925-1926 [unknown] 24-17 sources=north-texas
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0228648`
- Basis: Other candidate already has fixed confident target identity; remaining candidate agrees most closely on result and score. Exact score/date uncertainty remains. Target date=[unknown]; score=20-24; reciprocal CBBG-0228647 1925-1926 [unknown] 27-20 sources=north-texas; CBBG-0228648 1925-1926 [unknown] 24-17 sources=north-texas

### 13. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000085-CBBG-0228647-SCORE

- Category: conditional_discrepancy
- Matchup: north-texas vs texas-state
- Date: [unknown]
- Field: score
- Source value: `24-20`
- Canonical value: `27-20`
- Evidence: north-texas [unknown]: 27-20
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0228648
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0228647`

### 14. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000085-CBBG-0228648-SCORE

- Category: discrepancy
- Matchup: north-texas vs texas-state
- Date: [unknown]
- Field: score
- Source value: `24-20`
- Canonical value: `24-17`
- Evidence: north-texas [unknown]: 24-17
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing institutional assertions not decisively resolved by accepted evidence; preserve uncertainty and both claims. Target: 24-20; canonical: 24-17.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0228648`

### 15. DISCREPANCY-TXST-EXP-S1-000099-SITE_TYPE

- Category: discrepancy
- Matchup: north-texas vs texas-state
- Date: 1927-02-12
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: north-texas 1927-02-12: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Accepted frozen positive site versus canonical unknown; no invented venue. Target: TEAM_A_HOME; canonical: UNKNOWN.

### 16. DISCREPANCY-TXST-EXP-S1-000100-SITE_TYPE

- Category: discrepancy
- Matchup: north-texas vs texas-state
- Date: 1927-02-11
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: north-texas 1927-02-11: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Accepted frozen positive site versus canonical unknown; no invented venue. Target: TEAM_A_HOME; canonical: UNKNOWN.

### 17. IDENTITY-TXST-EXP-S1-000114

- Category: identity
- Matchup: texas-state vs north-texas
- Dates: source [unknown]; canonical [unknown];[unknown]
- Field: game_identity
- Source value: `date=[unknown]; score=34-18`
- Canonical value: `CBBG-0228680;CBBG-0228681`
- Evidence: CBBG-0228680 1927-1928 [unknown] 28-34 sources=north-texas; CBBG-0228681 1927-1928 [unknown] 34-17 sources=north-texas
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0228680`
- Basis: Other candidate already has fixed confident target identity; remaining candidate agrees most closely on result and score. Exact score/date uncertainty remains. Target date=[unknown]; score=34-18; reciprocal CBBG-0228680 1927-1928 [unknown] 28-34 sources=north-texas; CBBG-0228681 1927-1928 [unknown] 34-17 sources=north-texas

### 18. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000114-CBBG-0228680-SCORE

- Category: discrepancy
- Matchup: north-texas vs texas-state
- Date: [unknown]
- Field: score
- Source value: `18-34`
- Canonical value: `28-34`
- Evidence: north-texas [unknown]: 28-34
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing institutional assertions not decisively resolved by accepted evidence; preserve uncertainty and both claims. Target: 18-34; canonical: 28-34.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0228680`

### 19. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000114-CBBG-0228681-SCORE

- Category: conditional_discrepancy
- Matchup: north-texas vs texas-state
- Date: [unknown]
- Field: score
- Source value: `18-34`
- Canonical value: `34-17`
- Evidence: north-texas [unknown]: 34-17
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0228680
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0228681`

### 20. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000114-CBBG-0228681-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: north-texas vs texas-state
- Date: [unknown]
- Field: result_winner_team_key
- Source value: `texas-state`
- Canonical value: `north-texas`
- Evidence: north-texas [unknown]: north-texas
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0228680
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0228681`

### 21. IDENTITY-TXST-EXP-S1-000142

- Category: identity
- Matchup: texas-state vs texas
- Dates: source [unknown]; canonical 1929-12-06;1929-12-10
- Field: game_identity
- Source value: `date=[unknown]; score=22-32`
- Canonical value: `CBBG-0059014;CBBG-0059015`
- Evidence: CBBG-0059014 1929-1930 1929-12-06 34-22 sources=texas; CBBG-0059015 1929-1930 1929-12-10 24-27 sources=texas
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0059014`
- Basis: Other candidate already has fixed confident target identity; remaining candidate agrees most closely on result and score. Exact score/date uncertainty remains. Target date=[unknown]; score=22-32; reciprocal CBBG-0059014 1929-1930 1929-12-06 34-22 sources=texas; CBBG-0059015 1929-1930 1929-12-10 24-27 sources=texas

### 22. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000142-CBBG-0059014-SCORE

- Category: discrepancy
- Matchup: texas vs texas-state
- Dates: source [unknown]; canonical 1929-12-06
- Field: score
- Source value: `32-22`
- Canonical value: `34-22`
- Evidence: texas 1929-12-06: 34-22
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing institutional assertions not decisively resolved by accepted evidence; preserve uncertainty and both claims. Target: 32-22; canonical: 34-22.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0059014`

### 23. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000142-CBBG-0059015-SCORE

- Category: conditional_discrepancy
- Matchup: texas vs texas-state
- Dates: source [unknown]; canonical 1929-12-10
- Field: score
- Source value: `32-22`
- Canonical value: `24-27`
- Evidence: texas 1929-12-10: 24-27
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0059014
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0059015`

### 24. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000142-CBBG-0059015-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: texas vs texas-state
- Dates: source [unknown]; canonical 1929-12-10
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas 1929-12-10: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0059014
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0059015`

### 25. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000142-CBBG-0059015-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: texas vs texas-state
- Dates: source [unknown]; canonical 1929-12-10
- Field: result_winner_team_key
- Source value: `texas`
- Canonical value: `texas-state`
- Evidence: texas 1929-12-10: texas-state
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0059014
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0059015`

### 26. DISCREPANCY-TXST-EXP-S1-000155-SCORE

- Category: discrepancy
- Matchup: north-texas vs texas-state
- Date: [unknown]
- Field: score
- Source value: `17-15`
- Canonical value: `19-17`
- Evidence: north-texas [unknown]: 19-17
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing institutional assertions not decisively resolved by accepted evidence; preserve uncertainty and both claims. Target: 17-15; canonical: 19-17.

### 27. DISCREPANCY-TXST-EXP-S1-000178-SCORE

- Category: discrepancy
- Matchup: texas vs texas-state
- Dates: source [unknown]; canonical 1931-12-18
- Field: score
- Source value: `26-14`
- Canonical value: `25-13`
- Evidence: texas 1931-12-18: 25-13
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing institutional assertions not decisively resolved by accepted evidence; preserve uncertainty and both claims. Target: 26-14; canonical: 25-13.

### 28. DISCREPANCY-TXST-EXP-S1-000178-SITE_TYPE

- Category: discrepancy
- Matchup: texas vs texas-state
- Dates: source [unknown]; canonical 1931-12-18
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: texas 1931-12-18: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing institutional assertions not decisively resolved by accepted evidence; preserve uncertainty and both claims. Target: TEAM_B_HOME; canonical: TEAM_A_HOME.

### 29. IDENTITY-TXST-EXP-S1-000203

- Category: identity
- Matchup: texas-state vs north-texas
- Dates: source [unknown]; canonical [unknown];[unknown]
- Field: game_identity
- Source value: `date=[unknown]; score=15-24`
- Canonical value: `CBBG-0228754;CBBG-0228757`
- Evidence: CBBG-0228754 1932-1933 [unknown] 33-22 sources=north-texas; CBBG-0228757 1932-1933 [unknown] 24-16 sources=north-texas
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0228757`
- Basis: Other candidate already has fixed confident target identity; remaining candidate agrees most closely on result and score. Exact score/date uncertainty remains. Target date=[unknown]; score=15-24; reciprocal CBBG-0228754 1932-1933 [unknown] 33-22 sources=north-texas; CBBG-0228757 1932-1933 [unknown] 24-16 sources=north-texas

### 30. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000203-CBBG-0228754-SCORE

- Category: conditional_discrepancy
- Matchup: north-texas vs texas-state
- Date: [unknown]
- Field: score
- Source value: `24-15`
- Canonical value: `33-22`
- Evidence: north-texas [unknown]: 33-22
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0228757
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0228754`

### 31. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000203-CBBG-0228757-SCORE

- Category: discrepancy
- Matchup: north-texas vs texas-state
- Date: [unknown]
- Field: score
- Source value: `24-15`
- Canonical value: `24-16`
- Evidence: north-texas [unknown]: 24-16
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing institutional assertions not decisively resolved by accepted evidence; preserve uncertainty and both claims. Target: 24-15; canonical: 24-16.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0228757`

### 32. IDENTITY-TXST-EXP-S1-000213

- Category: identity
- Matchup: texas-state vs texas
- Dates: source [unknown]; canonical 1933-12-14;1933-12-16
- Field: game_identity
- Source value: `date=[unknown]; score=22-64`
- Canonical value: `CBBG-0059095;CBBG-0059096`
- Evidence: CBBG-0059095 1933-1934 1933-12-14 40-22 sources=texas; CBBG-0059096 1933-1934 1933-12-16 66-22 sources=texas
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0059096`
- Basis: Other candidate already has fixed confident target identity; remaining candidate agrees most closely on result and score. Exact score/date uncertainty remains. Target date=[unknown]; score=22-64; reciprocal CBBG-0059095 1933-1934 1933-12-14 40-22 sources=texas; CBBG-0059096 1933-1934 1933-12-16 66-22 sources=texas

### 33. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000213-CBBG-0059095-SCORE

- Category: conditional_discrepancy
- Matchup: texas vs texas-state
- Dates: source [unknown]; canonical 1933-12-14
- Field: score
- Source value: `64-22`
- Canonical value: `40-22`
- Evidence: texas 1933-12-14: 40-22
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0059096
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0059095`

### 34. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000213-CBBG-0059095-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: texas vs texas-state
- Dates: source [unknown]; canonical 1933-12-14
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas 1933-12-14: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0059096
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0059095`

### 35. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000213-CBBG-0059096-SCORE

- Category: discrepancy
- Matchup: texas vs texas-state
- Dates: source [unknown]; canonical 1933-12-16
- Field: score
- Source value: `64-22`
- Canonical value: `66-22`
- Evidence: texas 1933-12-16: 66-22
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing institutional assertions not decisively resolved by accepted evidence; preserve uncertainty and both claims. Target: 64-22; canonical: 66-22.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0059096`

### 36. DISCREPANCY-TXST-EXP-S1-000220-SITE_TYPE

- Category: discrepancy
- Matchup: north-texas vs texas-state
- Date: [unknown]
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_A_HOME`
- Evidence: north-texas [unknown]: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Reciprocal positive site versus researched unknown; no competing positive claim. Target: UNKNOWN; canonical: TEAM_A_HOME.

### 37. IDENTITY-TXST-EXP-S1-000224

- Category: identity
- Matchup: texas-state vs north-texas
- Dates: source [unknown]; canonical [unknown];[unknown]
- Field: game_identity
- Source value: `date=[unknown]; score=34-21`
- Canonical value: `CBBG-0228770;CBBG-0228775`
- Evidence: CBBG-0228770 1933-1934 [unknown] 28-26 sources=north-texas; CBBG-0228775 1933-1934 [unknown] 21-31 sources=north-texas
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0228775`
- Basis: Other candidate already has fixed confident target identity; remaining candidate agrees most closely on result and score. Exact score/date uncertainty remains. Target date=[unknown]; score=34-21; reciprocal CBBG-0228770 1933-1934 [unknown] 28-26 sources=north-texas; CBBG-0228775 1933-1934 [unknown] 21-31 sources=north-texas

### 38. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000224-CBBG-0228770-SCORE

- Category: conditional_discrepancy
- Matchup: north-texas vs texas-state
- Date: [unknown]
- Field: score
- Source value: `21-34`
- Canonical value: `28-26`
- Evidence: north-texas [unknown]: 28-26
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0228775
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0228770`

### 39. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000224-CBBG-0228770-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: north-texas vs texas-state
- Date: [unknown]
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_A_HOME`
- Evidence: north-texas [unknown]: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0228775
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0228770`

### 40. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000224-CBBG-0228770-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: north-texas vs texas-state
- Date: [unknown]
- Field: result_winner_team_key
- Source value: `texas-state`
- Canonical value: `north-texas`
- Evidence: north-texas [unknown]: north-texas
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0228775
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0228770`

### 41. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000224-CBBG-0228775-SCORE

- Category: discrepancy
- Matchup: north-texas vs texas-state
- Date: [unknown]
- Field: score
- Source value: `21-34`
- Canonical value: `21-31`
- Evidence: north-texas [unknown]: 21-31
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing institutional assertions not decisively resolved by accepted evidence; preserve uncertainty and both claims. Target: 21-34; canonical: 21-31.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0228775`

### 42. DISCREPANCY-TXST-EXP-S1-000264-SITE_TYPE

- Category: discrepancy
- Matchup: north-texas vs texas-state
- Date: 1936-02-16
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: north-texas 1936-02-16: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Accepted frozen positive site versus canonical unknown; no invented venue. Target: TEAM_A_HOME; canonical: UNKNOWN.

### 43. IDENTITY-TXST-EXP-S1-000334

- Category: identity
- Matchup: texas-state vs texas
- Dates: source [unknown]; canonical 1939-12-11;1939-12-19
- Field: game_identity
- Source value: `date=[unknown]; score=43-55`
- Canonical value: `CBBG-0059220;CBBG-0059223`
- Evidence: CBBG-0059220 1939-1940 1939-12-11 52-28 sources=texas; CBBG-0059223 1939-1940 1939-12-19 56-43 sources=texas
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0059223`
- Basis: Other candidate already has fixed confident target identity; remaining candidate agrees most closely on result and score. Exact score/date uncertainty remains. Target date=[unknown]; score=43-55; reciprocal CBBG-0059220 1939-1940 1939-12-11 52-28 sources=texas; CBBG-0059223 1939-1940 1939-12-19 56-43 sources=texas

### 44. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000334-CBBG-0059220-SCORE

- Category: conditional_discrepancy
- Matchup: texas vs texas-state
- Dates: source [unknown]; canonical 1939-12-11
- Field: score
- Source value: `55-43`
- Canonical value: `52-28`
- Evidence: texas 1939-12-11: 52-28
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0059223
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0059220`

### 45. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000334-CBBG-0059220-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: texas vs texas-state
- Dates: source [unknown]; canonical 1939-12-11
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: texas 1939-12-11: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0059223
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0059220`

### 46. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000334-CBBG-0059223-SCORE

- Category: discrepancy
- Matchup: texas vs texas-state
- Dates: source [unknown]; canonical 1939-12-19
- Field: score
- Source value: `55-43`
- Canonical value: `56-43`
- Evidence: texas 1939-12-19: 56-43
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing institutional assertions not decisively resolved by accepted evidence; preserve uncertainty and both claims. Target: 55-43; canonical: 56-43.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0059223`

### 47. DISCREPANCY-TXST-EXP-S1-000357-SCORE

- Category: discrepancy
- Matchup: texas vs texas-state
- Dates: source [unknown]; canonical 1940-12-20
- Field: score
- Source value: `40-30`
- Canonical value: `49-39`
- Evidence: texas 1940-12-20: 49-39
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing institutional assertions not decisively resolved by accepted evidence; preserve uncertainty and both claims. Target: 40-30; canonical: 49-39.

### 48. IDENTITY-TXST-EXP-S1-000389

- Category: identity
- Matchup: texas-state vs north-texas
- Dates: source [unknown]; canonical 1942-01-28;1942-02-02
- Field: game_identity
- Source value: `date=[unknown]; score=45-31`
- Canonical value: `CBBG-0228897;CBBG-0228898`
- Evidence: CBBG-0228897 1941-1942 1942-01-28 31-35 sources=north-texas; CBBG-0228898 1941-1942 1942-02-02 50-39 sources=north-texas
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0228897`
- Basis: Other candidate already has fixed confident target identity; remaining candidate agrees most closely on result and score. Exact score/date uncertainty remains. Target date=[unknown]; score=45-31; reciprocal CBBG-0228897 1941-1942 1942-01-28 31-35 sources=north-texas; CBBG-0228898 1941-1942 1942-02-02 50-39 sources=north-texas

### 49. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000389-CBBG-0228897-SCORE

- Category: discrepancy
- Matchup: north-texas vs texas-state
- Dates: source [unknown]; canonical 1942-01-28
- Field: score
- Source value: `31-45`
- Canonical value: `31-35`
- Evidence: north-texas 1942-01-28: 31-35
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing institutional assertions not decisively resolved by accepted evidence; preserve uncertainty and both claims. Target: 31-45; canonical: 31-35.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0228897`

### 50. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000389-CBBG-0228897-SITE_TYPE

- Category: discrepancy
- Matchup: north-texas vs texas-state
- Dates: source [unknown]; canonical 1942-01-28
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_B_HOME`
- Evidence: north-texas 1942-01-28: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Reciprocal positive site versus researched unknown; no competing positive claim. Target: UNKNOWN; canonical: TEAM_B_HOME.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0228897`

### 51. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000389-CBBG-0228898-SCORE

- Category: conditional_discrepancy
- Matchup: north-texas vs texas-state
- Dates: source [unknown]; canonical 1942-02-02
- Field: score
- Source value: `31-45`
- Canonical value: `50-39`
- Evidence: north-texas 1942-02-02: 50-39
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0228897
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0228898`

### 52. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000389-CBBG-0228898-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: north-texas vs texas-state
- Dates: source [unknown]; canonical 1942-02-02
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_A_HOME`
- Evidence: north-texas 1942-02-02: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0228897
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0228898`

### 53. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000389-CBBG-0228898-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: north-texas vs texas-state
- Dates: source [unknown]; canonical 1942-02-02
- Field: result_winner_team_key
- Source value: `texas-state`
- Canonical value: `north-texas`
- Evidence: north-texas 1942-02-02: north-texas
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0228897
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0228898`

### 54. IDENTITY-TXST-EXP-S1-000442

- Category: identity
- Matchup: texas-state vs north-texas
- Dates: source [unknown]; canonical [unknown];[unknown]
- Field: game_identity
- Source value: `date=[unknown]; score=53-60`
- Canonical value: `CBBG-0228934;CBBG-0228936`
- Evidence: CBBG-0228934 1945-1946 [unknown] 59-53 sources=north-texas; CBBG-0228936 1945-1946 [unknown] 41-52 sources=north-texas
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0228934`
- Basis: Other candidate already has fixed confident target identity; remaining candidate agrees most closely on result and score. Exact score/date uncertainty remains. Target date=[unknown]; score=53-60; reciprocal CBBG-0228934 1945-1946 [unknown] 59-53 sources=north-texas; CBBG-0228936 1945-1946 [unknown] 41-52 sources=north-texas

### 55. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000442-CBBG-0228934-SCORE

- Category: discrepancy
- Matchup: north-texas vs texas-state
- Date: [unknown]
- Field: score
- Source value: `60-53`
- Canonical value: `59-53`
- Evidence: north-texas [unknown]: 59-53
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing institutional assertions not decisively resolved by accepted evidence; preserve uncertainty and both claims. Target: 60-53; canonical: 59-53.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0228934`

### 56. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000442-CBBG-0228936-SCORE

- Category: conditional_discrepancy
- Matchup: north-texas vs texas-state
- Date: [unknown]
- Field: score
- Source value: `60-53`
- Canonical value: `41-52`
- Evidence: north-texas [unknown]: 41-52
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0228934
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0228936`

### 57. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000442-CBBG-0228936-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: north-texas vs texas-state
- Date: [unknown]
- Field: result_winner_team_key
- Source value: `north-texas`
- Canonical value: `texas-state`
- Evidence: north-texas [unknown]: texas-state
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0228934
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0228936`

### 58. IDENTITY-TXST-EXP-S1-000469

- Category: identity
- Matchup: texas-state vs houston
- Dates: source [unknown]; canonical 1947-01-06;1947-02-15
- Field: game_identity
- Source value: `date=[unknown]; score=60-96`
- Canonical value: `CBBG-0209675;CBBG-0209682`
- Evidence: CBBG-0209675 1946-1947 1947-01-06 55-39 sources=houston; CBBG-0209682 1946-1947 1947-02-15 98-60 sources=houston
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0209682`
- Basis: Other candidate already has fixed confident target identity; remaining candidate agrees most closely on result and score. Exact score/date uncertainty remains. Target date=[unknown]; score=60-96; reciprocal CBBG-0209675 1946-1947 1947-01-06 55-39 sources=houston; CBBG-0209682 1946-1947 1947-02-15 98-60 sources=houston

### 59. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000469-CBBG-0209675-SCORE

- Category: conditional_discrepancy
- Matchup: houston vs texas-state
- Dates: source [unknown]; canonical 1947-01-06
- Field: score
- Source value: `96-60`
- Canonical value: `55-39`
- Evidence: houston 1947-01-06: 55-39
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0209682
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0209675`

### 60. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000469-CBBG-0209675-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: houston vs texas-state
- Dates: source [unknown]; canonical 1947-01-06
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_B_HOME`
- Evidence: houston 1947-01-06: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0209682
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0209675`

### 61. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000469-CBBG-0209682-SCORE

- Category: discrepancy
- Matchup: houston vs texas-state
- Dates: source [unknown]; canonical 1947-02-15
- Field: score
- Source value: `96-60`
- Canonical value: `98-60`
- Evidence: houston 1947-02-15: 98-60
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing institutional assertions not decisively resolved by accepted evidence; preserve uncertainty and both claims. Target: 96-60; canonical: 98-60.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0209682`

### 62. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000469-CBBG-0209682-SITE_TYPE

- Category: discrepancy
- Matchup: houston vs texas-state
- Dates: source [unknown]; canonical 1947-02-15
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_A_HOME`
- Evidence: houston 1947-02-15: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Reciprocal positive site versus researched unknown; no competing positive claim. Target: UNKNOWN; canonical: TEAM_A_HOME.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0209682`

### 63. DISCREPANCY-TXST-EXP-S1-000492-SITE_TYPE

- Category: discrepancy
- Matchup: north-texas vs texas-state
- Date: [unknown]
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `UNKNOWN`
- Evidence: north-texas [unknown]: UNKNOWN
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Accepted frozen positive site versus canonical unknown; no invented venue. Target: TEAM_A_HOME; canonical: UNKNOWN.

### 64. DISCREPANCY-TXST-EXP-S1-000540-SITE_TYPE

- Category: discrepancy
- Matchup: north-texas vs texas-state
- Date: 1950-02-22
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: north-texas 1950-02-22: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing institutional assertions not decisively resolved by accepted evidence; preserve uncertainty and both claims. Target: TEAM_B_HOME; canonical: TEAM_A_HOME.

### 65. IDENTITY-TXST-EXP-S1-000565

- Category: identity
- Matchup: texas-state vs north-texas
- Dates: source 1951-03-05; canonical 1951-01-15;1951-01-16;1951-03-03
- Field: game_identity
- Source value: `date=1951-03-05; score=79-57`
- Canonical value: `CBBG-0229009;CBBG-0229010;CBBG-0229015`
- Evidence: CBBG-0229009 1950-1951 1951-01-15 64-60 sources=north-texas; CBBG-0229010 1950-1951 1951-01-16 50-48 sources=north-texas; CBBG-0229015 1950-1951 1951-03-03 57-79 sources=north-texas
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0229015`
- Basis: Exact 79-57 postseason score; both January games already matched. Frozen Pedagog and AP March 6 prior-night account support owner-approved March 5 (e0b12c212c66738f05e795c640383e2edbf4bf76). Target date=1951-03-05; score=79-57; reciprocal CBBG-0229009 1950-1951 1951-01-15 64-60 sources=north-texas; CBBG-0229010 1950-1951 1951-01-16 50-48 sources=north-texas; CBBG-0229015 1950-1951 1951-03-03 57-79 sources=north-texas

### 66. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000565-CBBG-0229009-GAME_DATE

- Category: conditional_discrepancy
- Matchup: north-texas vs texas-state
- Dates: source 1951-03-05; canonical 1951-01-15
- Field: game_date
- Source value: `1951-03-05`
- Canonical value: `1951-01-15`
- Evidence: north-texas 1951-01-15: 1951-01-15
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0229015
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0229009`

### 67. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000565-CBBG-0229009-SCORE

- Category: conditional_discrepancy
- Matchup: north-texas vs texas-state
- Dates: source 1951-03-05; canonical 1951-01-15
- Field: score
- Source value: `57-79`
- Canonical value: `64-60`
- Evidence: north-texas 1951-01-15: 64-60
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0229015
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0229009`

### 68. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000565-CBBG-0229009-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: north-texas vs texas-state
- Dates: source 1951-03-05; canonical 1951-01-15
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: north-texas 1951-01-15: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0229015
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0229009`

### 69. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000565-CBBG-0229009-GAME_TYPE

- Category: conditional_discrepancy
- Matchup: north-texas vs texas-state
- Dates: source 1951-03-05; canonical 1951-01-15
- Field: game_type
- Source value: `POSTSEASON`
- Canonical value: `REGULAR_SEASON`
- Evidence: north-texas 1951-01-15: REGULAR_SEASON
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0229015
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0229009`

### 70. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000565-CBBG-0229009-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: north-texas vs texas-state
- Dates: source 1951-03-05; canonical 1951-01-15
- Field: result_winner_team_key
- Source value: `texas-state`
- Canonical value: `north-texas`
- Evidence: north-texas 1951-01-15: north-texas
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0229015
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0229009`

### 71. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000565-CBBG-0229010-GAME_DATE

- Category: conditional_discrepancy
- Matchup: north-texas vs texas-state
- Dates: source 1951-03-05; canonical 1951-01-16
- Field: game_date
- Source value: `1951-03-05`
- Canonical value: `1951-01-16`
- Evidence: north-texas 1951-01-16: 1951-01-16
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0229015
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0229010`

### 72. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000565-CBBG-0229010-SCORE

- Category: conditional_discrepancy
- Matchup: north-texas vs texas-state
- Dates: source 1951-03-05; canonical 1951-01-16
- Field: score
- Source value: `57-79`
- Canonical value: `50-48`
- Evidence: north-texas 1951-01-16: 50-48
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0229015
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0229010`

### 73. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000565-CBBG-0229010-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: north-texas vs texas-state
- Dates: source 1951-03-05; canonical 1951-01-16
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: north-texas 1951-01-16: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0229015
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0229010`

### 74. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000565-CBBG-0229010-GAME_TYPE

- Category: conditional_discrepancy
- Matchup: north-texas vs texas-state
- Dates: source 1951-03-05; canonical 1951-01-16
- Field: game_type
- Source value: `POSTSEASON`
- Canonical value: `REGULAR_SEASON`
- Evidence: north-texas 1951-01-16: REGULAR_SEASON
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0229015
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0229010`

### 75. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000565-CBBG-0229010-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: north-texas vs texas-state
- Dates: source 1951-03-05; canonical 1951-01-16
- Field: result_winner_team_key
- Source value: `texas-state`
- Canonical value: `north-texas`
- Evidence: north-texas 1951-01-16: north-texas
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0229015
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0229010`

### 76. CONDITIONAL-DISCREPANCY-TXST-EXP-S1-000565-CBBG-0229015-GAME_DATE

- Category: discrepancy
- Matchup: north-texas vs texas-state
- Dates: source 1951-03-05; canonical 1951-03-03
- Field: game_date
- Source value: `1951-03-05`
- Canonical value: `1951-03-03`
- Evidence: north-texas 1951-03-03: 1951-03-03
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Owner-approved March 5: Pedagog schedule and March 6 AP prior-night report; approval e0b12c212c66738f05e795c640383e2edbf4bf76. Target: 1951-03-05; canonical: 1951-03-03.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0229015`

### 77. DISCREPANCY-TXST-EXP-S1-000566-GAME_DATE

- Category: discrepancy
- Matchup: texas-state vs texas-tech
- Dates: source 1951-03-09; canonical 1951-03-10
- Field: game_date
- Source value: `1951-03-09`
- Canonical value: `1951-03-10`
- Evidence: texas-tech 1951-03-10: 1951-03-10
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing institutional assertions not decisively resolved by accepted evidence; preserve uncertainty and both claims. Target: 1951-03-09; canonical: 1951-03-10.

### 78. DISCREPANCY-TXST-EXP-S1-000604-SCORE

- Category: discrepancy
- Matchup: baylor vs texas-state
- Date: 1952-12-13
- Field: score
- Source value: `56-69`
- Canonical value: `56-58`
- Evidence: baylor 1952-12-13: 56-58
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing institutional assertions not decisively resolved by accepted evidence; preserve uncertainty and both claims. Target: 56-69; canonical: 56-58.

### 79. DISCREPANCY-TXST-EXP-S1-000649-SCORE

- Category: discrepancy
- Matchup: north-texas vs texas-state
- Date: 1954-12-08
- Field: score
- Source value: `70-64`
- Canonical value: `70-60`
- Evidence: north-texas 1954-12-08: 70-60
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing institutional assertions not decisively resolved by accepted evidence; preserve uncertainty and both claims. Target: 70-64; canonical: 70-60.

### 80. DISCREPANCY-TXST-EXP-S1-000694-SITE_TYPE

- Category: discrepancy
- Matchup: north-texas vs texas-state
- Date: 1956-12-04
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: north-texas 1956-12-04: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing institutional assertions not decisively resolved by accepted evidence; preserve uncertainty and both claims. Target: TEAM_B_HOME; canonical: TEAM_A_HOME.

### 81. DISCREPANCY-TXST-EXP-S1-000727-SITE_TYPE

- Category: discrepancy
- Matchup: texas-state vs utep
- Date: 1957-12-14
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: utep 1957-12-14: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing institutional assertions not decisively resolved by accepted evidence; preserve uncertainty and both claims. Target: TEAM_B_HOME; canonical: TEAM_A_HOME.

### 82. DISCREPANCY-TXST-EXP-S1-001077-SCORE

- Category: discrepancy
- Matchup: rice vs texas-state
- Date: 1970-12-23
- Field: score
- Source value: `982-94`
- Canonical value: `98-94`
- Evidence: rice 1970-12-23: 98-94
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Frozen 94-982OT literal contains obvious extra digit; reciprocal Rice 98-94. Preserve raw literal. Target: 982-94; canonical: 98-94.
