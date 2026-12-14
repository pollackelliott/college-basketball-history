# north-texas onboarding review

Generated: 2026-12-14T15:46:45.776960+00:00
Input fingerprint: `961f4917732c3b385c63487b1fe31e03ad595ddae6aa2fefed0d61f53f5b88c9`
Approved plan: `49ece851e6eb6a638569545c087bc40f0237cbe92c4eaed79b56d83fc85aceaa`

## Preflight summary

- Source rows: 2,738
- Publication-eligible rows: 2,738
- Top-level rows: 1,968
- Publication-excluded researched rows: 0
- Existing matches: 621
- New canonical games: 2,091
- Identity reviews: 26
- Safe enrichment fields: 1,074
- Discrepancies: 74
- Conditional discrepancies: 96
- Canonical-only site reviews: 0
- Affected existing public programs: air-force, alabama, arizona, arizona-state, arkansas, auburn, baylor, boise-state, byu, chicago-state, cincinnati, colorado, colorado-state, creighton, davidson, dayton, depaul, fordham, fresno-state, georgetown, georgia-tech, gonzaga, grand-canyon, hawai-i, houston, indiana, iowa, iowa-state, kansas, kansas-state, louisville, loyola-chicago, lsu, marquette, maryland, miami, minnesota, mississippi-state, missouri, nc-state, nebraska, nevada, new-mexico, north-carolina, northwestern, oklahoma, oklahoma-state, ole-miss, oregon-state, purdue, rhode-island, rice, rutgers, saint-joseph-s, saint-louis, san-diego-state, san-jose-state, seton-hall, smu, st-bonaventure, st-john-s, syracuse, tcu, tennessee, texas, texas-a-m, texas-state, texas-tech, ucla, unlv, utah, utah-state, utep, vcu, villanova, virginia, west-virginia, wisconsin, wyoming

## Blockers

- None.

## Warnings

- None.

## Non-substantive site-gap provenance

- None.

## Owner decisions

### 1. IDENTITY-UNT-1916-17-001

- Category: identity
- Matchup: north-texas vs smu
- Dates: source 1917-01-17; canonical 1917-01-19
- Field: game_identity
- Source value: `date=1917-01-17; score=23-25`
- Canonical value: `CBBG-0145413`
- Evidence: CBBG-0145413 1916-1917 1917-01-19 23-25 sources=smu
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0145413`
- Basis: Identical 23–25 score, single same-season SMU game and corroborating SMU away/Denton home; retain Jan 17/19 conflict separately. Frozen target evidence: Jan. 17 -- SMU...............................................................L........23-25 (almanac page 49). Reciprocal candidate evidence: CBBG-0145413 1916-1917 1917-01-19 23-25 sources=smu

### 2. CONDITIONAL-DISCREPANCY-UNT-1916-17-001-CBBG-0145413-GAME_DATE

- Category: discrepancy
- Matchup: north-texas vs smu
- Dates: source 1917-01-17; canonical 1917-01-19
- Field: game_date
- Source value: `1917-01-17`
- Canonical value: `1917-01-19`
- Evidence: smu 1917-01-19: 1917-01-19
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of game_date for the proposed same game: target 1917-01-17 versus existing reciprocal 1917-01-19. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page 49: Jan. 17 -- SMU...............................................................L........23-25. Reciprocal: smu 1917-01-19: 1917-01-19.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0145413`

### 3. IDENTITY-UNT-1916-17-004

- Category: identity
- Matchup: north-texas vs tcu
- Dates: source 1917-02-04; canonical [unknown]
- Field: game_identity
- Source value: `date=1917-02-04; score=27-28`
- Canonical value: `CBBG-0102417`
- Evidence: CBBG-0102417 1916-1917 [unknown] 26-28 sources=tcu
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0102417`
- Basis: TCU's undated 28–26 away win most plausibly corresponds to UNT's Feb 4 27–28 loss, not the separately dated Feb 9 14–21 away game. Residual score uncertainty. Frozen target evidence: Feb. 4 -- TCU...................................................................L........27-28 (almanac page 49). Reciprocal candidate evidence: CBBG-0102417 1916-1917 [unknown] 26-28 sources=tcu

### 4. CONDITIONAL-DISCREPANCY-UNT-1916-17-004-CBBG-0102417-SCORE

- Category: discrepancy
- Matchup: north-texas vs tcu
- Dates: source 1917-02-04; canonical [unknown]
- Field: score
- Source value: `27-28`
- Canonical value: `26-28`
- Evidence: tcu [unknown]: 26-28
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of score for the proposed same game: target 27-28 versus existing reciprocal 26-28. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page 49: Feb. 4 -- TCU...................................................................L........27-28. Reciprocal: tcu [unknown]: 26-28.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102417`

### 5. CONDITIONAL-DISCREPANCY-UNT-1916-17-004-CBBG-0102417-SITE_TYPE

- Category: discrepancy
- Matchup: north-texas vs tcu
- Dates: source 1917-02-04; canonical [unknown]
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_A_HOME`
- Evidence: tcu [unknown]: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Frozen target does not establish H/A/N; its UNKNOWN is absence of a supported site claim, not contrary site evidence. Existing reciprocal institutional assertion establishes site TEAM_A_HOME for this proposed game identity. Do not infer a physical building or alter the frozen target literal. Target accepted source page 49: Feb. 4 -- TCU...................................................................L........27-28. Reciprocal: tcu [unknown]: TEAM_A_HOME. Canonical-only locality supplement: reciprocal TCU-R-00052 independently establishes target HOME for the selected identity; frozen target UNKNOWN and RESEARCHED_UNRESOLVED remain unchanged. Accepted Stage 3A-2 checkpoint 0049 early HOME geography supports Denton TX for independently established pre-1950 HOME, with exact building unestablished. No agreeing venue or contrary complete locality identified. Preserve all score/date conflicts. Proposed under docs/home-venue-research-unresolved-policy.md; not owner-approved.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102417`

### 6. IDENTITY-UNT-1916-17-005

- Category: identity
- Matchup: north-texas vs tcu
- Dates: source 1917-02-09; canonical [unknown]
- Field: game_identity
- Source value: `date=1917-02-09; score=14-21`
- Canonical value: `CBBG-0102417`
- Evidence: CBBG-0102417 1916-1917 [unknown] 26-28 sources=tcu
- Recommended: `REVIEW_REQUIRED`
- Decision: `FORCE_NEW`
- Basis: Distinct exact Feb 9 away loss 14–21 versus Feb 4 loss 27–28 and TCU's single 28–26 win at UNT; do not reuse the one reciprocal identity twice. Frozen target evidence: Feb. 9 -- @ TCU................................................................L........14-21 (almanac page 49). Reciprocal candidate evidence: CBBG-0102417 1916-1917 [unknown] 26-28 sources=tcu

### 7. CONDITIONAL-DISCREPANCY-UNT-1916-17-005-CBBG-0102417-SCORE

- Category: conditional_discrepancy
- Matchup: north-texas vs tcu
- Dates: source 1917-02-09; canonical [unknown]
- Field: score
- Source value: `14-21`
- Canonical value: `26-28`
- Evidence: tcu [unknown]: 26-28
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was FORCE_NEW
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102417`

### 8. CONDITIONAL-DISCREPANCY-UNT-1916-17-005-CBBG-0102417-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: north-texas vs tcu
- Dates: source 1917-02-09; canonical [unknown]
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: tcu [unknown]: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was FORCE_NEW
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102417`

### 9. IDENTITY-UNT-1918-19-002

- Category: identity
- Matchup: north-texas vs texas
- Dates: source [unknown]; canonical 1919-01-17;1919-01-18
- Field: game_identity
- Source value: `date=[unknown]; score=19-52`
- Canonical value: `CBBG-0058804;CBBG-0058805`
- Evidence: CBBG-0058804 1918-1919 1919-01-17 24-52 sources=texas; CBBG-0058805 1918-1919 1919-01-18 25-18 sources=texas
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0058804`
- Basis: Texas Jan 17 away win 52–24 corresponds to UNT home loss 19–52; Jan 18 already occupied by exact 25–18 UNT win. Frozen target evidence: Texas.............................................................................. L....... 19-52 (almanac page 49). Reciprocal candidate evidence: CBBG-0058804 1918-1919 1919-01-17 24-52 sources=texas; CBBG-0058805 1918-1919 1919-01-18 25-18 sources=texas

### 10. CONDITIONAL-DISCREPANCY-UNT-1918-19-002-CBBG-0058804-SCORE

- Category: discrepancy
- Matchup: north-texas vs texas
- Dates: source [unknown]; canonical 1919-01-17
- Field: score
- Source value: `19-52`
- Canonical value: `24-52`
- Evidence: texas 1919-01-17: 24-52
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of score for the proposed same game: target 19-52 versus existing reciprocal 24-52. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page 49: Texas.............................................................................. L....... 19-52. Reciprocal: texas 1919-01-17: 24-52.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0058804`

### 11. CONDITIONAL-DISCREPANCY-UNT-1918-19-002-CBBG-0058805-SCORE

- Category: conditional_discrepancy
- Matchup: north-texas vs texas
- Dates: source [unknown]; canonical 1919-01-18
- Field: score
- Source value: `19-52`
- Canonical value: `25-18`
- Evidence: texas 1919-01-18: 25-18
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0058804
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0058805`

### 12. CONDITIONAL-DISCREPANCY-UNT-1918-19-002-CBBG-0058805-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: north-texas vs texas
- Dates: source [unknown]; canonical 1919-01-18
- Field: result_winner_team_key
- Source value: `texas`
- Canonical value: `north-texas`
- Evidence: texas 1919-01-18: north-texas
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0058804
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0058805`

### 13. IDENTITY-UNT-1918-19-004

- Category: identity
- Matchup: north-texas vs baylor
- Date: [unknown]
- Field: game_identity
- Source value: `date=[unknown]; score=20-19`
- Canonical value: `CBBG-0099082`
- Evidence: CBBG-0099082 1918-1919 [unknown] 20-21 sources=baylor
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0099082`
- Basis: Single same-season meeting, both institutions report UNT one-point win (20–19 versus 21–20); preserve score disagreement. Frozen target evidence: Baylor............................................................................. W...... 20-19 (almanac page 49). Reciprocal candidate evidence: CBBG-0099082 1918-1919 [unknown] 20-21 sources=baylor

### 14. CONDITIONAL-DISCREPANCY-UNT-1918-19-004-CBBG-0099082-SCORE

- Category: discrepancy
- Matchup: baylor vs north-texas
- Date: [unknown]
- Field: score
- Source value: `19-20`
- Canonical value: `20-21`
- Evidence: baylor [unknown]: 20-21
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of score for the proposed same game: target 19-20 versus existing reciprocal 20-21. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page 49: Baylor............................................................................. W...... 20-19. Reciprocal: baylor [unknown]: 20-21.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099082`

### 15. CONDITIONAL-DISCREPANCY-UNT-1918-19-004-CBBG-0099082-SITE_TYPE

- Category: discrepancy
- Matchup: baylor vs north-texas
- Date: [unknown]
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_A_HOME`
- Evidence: baylor [unknown]: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Frozen target does not establish H/A/N; its UNKNOWN is absence of a supported site claim, not contrary site evidence. Existing reciprocal institutional assertion establishes site TEAM_A_HOME for this proposed game identity. Do not infer a physical building or alter the frozen target literal. Target accepted source page 49: Baylor............................................................................. W...... 20-19. Reciprocal: baylor [unknown]: TEAM_A_HOME.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099082`

### 16. IDENTITY-UNT-1922-23-002

- Category: identity
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1923-01-11;1923-01-12;1923-02-05;1923-02-06
- Field: game_identity
- Source value: `date=[unknown]; score=33-18`
- Canonical value: `CBBG-0102450;CBBG-0102451;CBBG-0102458;CBBG-0102459`
- Evidence: CBBG-0102450 1922-1923 1923-01-11 26-10 sources=tcu; CBBG-0102451 1922-1923 1923-01-12 23-18 sources=tcu; CBBG-0102458 1922-1923 1923-02-05 37-14 sources=tcu; CBBG-0102459 1922-1923 1923-02-06 27-20 sources=tcu
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0102451`
- Basis: Four reciprocal meetings. Jan 11 and Feb 6 fixed by exact score/date; January pair precedes February pair in UNT ledger. Remaining 33–18 vs TCU's Jan 12 23–18, shared opponent score, distinct from Feb 5 37–14. Chronology supports identity, not score correction. Frozen target evidence: TCU..................................................................................W......33-18 (almanac page 49). Reciprocal candidate evidence: CBBG-0102450 1922-1923 1923-01-11 26-10 sources=tcu; CBBG-0102451 1922-1923 1923-01-12 23-18 sources=tcu; CBBG-0102458 1922-1923 1923-02-05 37-14 sources=tcu; CBBG-0102459 1922-1923 1923-02-06 27-20 sources=tcu

### 17. CONDITIONAL-DISCREPANCY-UNT-1922-23-002-CBBG-0102450-SCORE

- Category: conditional_discrepancy
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1923-01-11
- Field: score
- Source value: `33-18`
- Canonical value: `26-10`
- Evidence: tcu 1923-01-11: 26-10
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102451
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102450`

### 18. CONDITIONAL-DISCREPANCY-UNT-1922-23-002-CBBG-0102450-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1923-01-11
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_B_HOME`
- Evidence: tcu 1923-01-11: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102451
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102450`

### 19. CONDITIONAL-DISCREPANCY-UNT-1922-23-002-CBBG-0102451-SCORE

- Category: discrepancy
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1923-01-12
- Field: score
- Source value: `33-18`
- Canonical value: `23-18`
- Evidence: tcu 1923-01-12: 23-18
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of score for the proposed same game: target 33-18 versus existing reciprocal 23-18. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page 49: TCU..................................................................................W......33-18. Reciprocal: tcu 1923-01-12: 23-18.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102451`

### 20. CONDITIONAL-DISCREPANCY-UNT-1922-23-002-CBBG-0102451-SITE_TYPE

- Category: discrepancy
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1923-01-12
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_B_HOME`
- Evidence: tcu 1923-01-12: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Frozen target does not establish H/A/N; its UNKNOWN is absence of a supported site claim, not contrary site evidence. Existing reciprocal institutional assertion establishes site TEAM_B_HOME for this proposed game identity. Do not infer a physical building or alter the frozen target literal. Target accepted source page 49: TCU..................................................................................W......33-18. Reciprocal: tcu 1923-01-12: TEAM_B_HOME.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102451`

### 21. CONDITIONAL-DISCREPANCY-UNT-1922-23-002-CBBG-0102458-SCORE

- Category: conditional_discrepancy
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1923-02-05
- Field: score
- Source value: `33-18`
- Canonical value: `37-14`
- Evidence: tcu 1923-02-05: 37-14
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102451
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102458`

### 22. CONDITIONAL-DISCREPANCY-UNT-1922-23-002-CBBG-0102458-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1923-02-05
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_A_HOME`
- Evidence: tcu 1923-02-05: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102451
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102458`

### 23. CONDITIONAL-DISCREPANCY-UNT-1922-23-002-CBBG-0102459-SCORE

- Category: conditional_discrepancy
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1923-02-06
- Field: score
- Source value: `33-18`
- Canonical value: `27-20`
- Evidence: tcu 1923-02-06: 27-20
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102451
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102459`

### 24. CONDITIONAL-DISCREPANCY-UNT-1922-23-002-CBBG-0102459-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1923-02-06
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_A_HOME`
- Evidence: tcu 1923-02-06: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102451
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102459`

### 25. IDENTITY-UNT-1922-23-011

- Category: identity
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1923-01-11;1923-01-12;1923-02-05;1923-02-06
- Field: game_identity
- Source value: `date=[unknown]; score=34-14`
- Canonical value: `CBBG-0102450;CBBG-0102451;CBBG-0102458;CBBG-0102459`
- Evidence: CBBG-0102450 1922-1923 1923-01-11 26-10 sources=tcu; CBBG-0102451 1922-1923 1923-01-12 23-18 sources=tcu; CBBG-0102458 1922-1923 1923-02-05 37-14 sources=tcu; CBBG-0102459 1922-1923 1923-02-06 27-20 sources=tcu
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0102458`
- Basis: Remaining later meeting in four-game chronology, 34–14 vs Feb 5 37–14. Jan 11/Feb 6 fixed and Jan 12 earlier ledger entry; preserve score conflict. Frozen target evidence: TCU................................................................................ W.......34-14 (almanac page 49). Reciprocal candidate evidence: CBBG-0102450 1922-1923 1923-01-11 26-10 sources=tcu; CBBG-0102451 1922-1923 1923-01-12 23-18 sources=tcu; CBBG-0102458 1922-1923 1923-02-05 37-14 sources=tcu; CBBG-0102459 1922-1923 1923-02-06 27-20 sources=tcu

### 26. CONDITIONAL-DISCREPANCY-UNT-1922-23-011-CBBG-0102450-SCORE

- Category: conditional_discrepancy
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1923-01-11
- Field: score
- Source value: `34-14`
- Canonical value: `26-10`
- Evidence: tcu 1923-01-11: 26-10
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102458
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102450`

### 27. CONDITIONAL-DISCREPANCY-UNT-1922-23-011-CBBG-0102450-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1923-01-11
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_B_HOME`
- Evidence: tcu 1923-01-11: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102458
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102450`

### 28. CONDITIONAL-DISCREPANCY-UNT-1922-23-011-CBBG-0102451-SCORE

- Category: conditional_discrepancy
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1923-01-12
- Field: score
- Source value: `34-14`
- Canonical value: `23-18`
- Evidence: tcu 1923-01-12: 23-18
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102458
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102451`

### 29. CONDITIONAL-DISCREPANCY-UNT-1922-23-011-CBBG-0102451-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1923-01-12
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_B_HOME`
- Evidence: tcu 1923-01-12: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102458
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102451`

### 30. CONDITIONAL-DISCREPANCY-UNT-1922-23-011-CBBG-0102458-SCORE

- Category: discrepancy
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1923-02-05
- Field: score
- Source value: `34-14`
- Canonical value: `37-14`
- Evidence: tcu 1923-02-05: 37-14
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of score for the proposed same game: target 34-14 versus existing reciprocal 37-14. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page 49: TCU................................................................................ W.......34-14. Reciprocal: tcu 1923-02-05: 37-14.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102458`

### 31. CONDITIONAL-DISCREPANCY-UNT-1922-23-011-CBBG-0102458-SITE_TYPE

- Category: discrepancy
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1923-02-05
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_A_HOME`
- Evidence: tcu 1923-02-05: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Frozen target does not establish H/A/N; its UNKNOWN is absence of a supported site claim, not contrary site evidence. Existing reciprocal institutional assertion establishes site TEAM_A_HOME for this proposed game identity. Do not infer a physical building or alter the frozen target literal. Target accepted source page 49: TCU................................................................................ W.......34-14. Reciprocal: tcu 1923-02-05: TEAM_A_HOME. Canonical-only locality supplement: reciprocal TCU-R-00106 independently establishes target HOME for the selected identity; frozen target UNKNOWN and RESEARCHED_UNRESOLVED remain unchanged. Accepted Stage 3A-2 checkpoint 0049 early HOME geography supports Denton TX for independently established pre-1950 HOME, with exact building unestablished. No agreeing venue or contrary complete locality identified. Preserve all score/date conflicts. Proposed under docs/home-venue-research-unresolved-policy.md; not owner-approved.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102458`

### 32. CONDITIONAL-DISCREPANCY-UNT-1922-23-011-CBBG-0102459-SCORE

- Category: conditional_discrepancy
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1923-02-06
- Field: score
- Source value: `34-14`
- Canonical value: `27-20`
- Evidence: tcu 1923-02-06: 27-20
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102458
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102459`

### 33. CONDITIONAL-DISCREPANCY-UNT-1922-23-011-CBBG-0102459-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1923-02-06
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_A_HOME`
- Evidence: tcu 1923-02-06: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102458
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102459`

### 34. IDENTITY-UNT-1926-27-002

- Category: identity
- Matchup: north-texas vs baylor
- Dates: source [unknown]; canonical [unknown];[unknown]
- Field: game_identity
- Source value: `date=[unknown]; score=15-22`
- Canonical value: `CBBG-0099184;CBBG-0099185`
- Evidence: CBBG-0099184 1926-1927 [unknown] 32-18 sources=baylor; CBBG-0099185 1926-1927 [unknown] 28-20 sources=baylor
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0099184`
- Basis: New Baylor 2026-27 official almanac printed p.116 / PDF p.119 series vs North Texas lists undated Waco wins 22-15 and 29-8 in same order as frozen UNT losses 15-22 and 8-29. Earlier Baylor frozen rows BAYRAW-00319/00320 give 32-18 and 28-20. Pair the two old canonical IDs by same series order as a provisional lineage mapping; the newer scores independently corroborate UNT, but old score-to-game linkage is not separately proven. Preserve both literal older records, no inferred dates. https://baylorbears.com/documents/download/2026/10/31/2026-27_MBB_Almanac.pdf#page=119 (extracted text inspected; page screenshot unavailable). Frozen target evidence: Baylor............................................................................. L....... 15-22 (almanac page 49). Reciprocal candidate evidence: CBBG-0099184 1926-1927 [unknown] 32-18 sources=baylor; CBBG-0099185 1926-1927 [unknown] 28-20 sources=baylor

### 35. CONDITIONAL-DISCREPANCY-UNT-1926-27-002-CBBG-0099184-SCORE

- Category: discrepancy
- Matchup: baylor vs north-texas
- Date: [unknown]
- Field: score
- Source value: `22-15`
- Canonical value: `32-18`
- Evidence: baylor [unknown]: 32-18
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Baylor 2026-27 official series p.116 / PDF p.119 gives both Waco wins 22–15 and 29–8, exact agreement with frozen UNT source. Earlier reciprocal score conflicts retained; identity pairing is provisional same-order lineage mapping, no new dates. https://baylorbears.com/documents/download/2026/10/31/2026-27_MBB_Almanac.pdf#page=119 Target accepted source page 49: Baylor............................................................................. L....... 15-22. Reciprocal: baylor [unknown]: 32-18.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099184`

### 36. CONDITIONAL-DISCREPANCY-UNT-1926-27-002-CBBG-0099185-SCORE

- Category: conditional_discrepancy
- Matchup: baylor vs north-texas
- Date: [unknown]
- Field: score
- Source value: `22-15`
- Canonical value: `28-20`
- Evidence: baylor [unknown]: 28-20
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0099184
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099185`

### 37. IDENTITY-UNT-1926-27-003

- Category: identity
- Matchup: north-texas vs baylor
- Dates: source [unknown]; canonical [unknown];[unknown]
- Field: game_identity
- Source value: `date=[unknown]; score=8-29`
- Canonical value: `CBBG-0099184;CBBG-0099185`
- Evidence: CBBG-0099184 1926-1927 [unknown] 32-18 sources=baylor; CBBG-0099185 1926-1927 [unknown] 28-20 sources=baylor
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0099185`
- Basis: New Baylor 2026-27 official almanac printed p.116 / PDF p.119 series vs North Texas lists undated Waco wins 22-15 and 29-8 in same order as frozen UNT losses 15-22 and 8-29. Earlier Baylor frozen rows BAYRAW-00319/00320 give 32-18 and 28-20. Pair the two old canonical IDs by same series order as a provisional lineage mapping; the newer scores independently corroborate UNT, but old score-to-game linkage is not separately proven. Preserve both literal older records, no inferred dates. https://baylorbears.com/documents/download/2026/10/31/2026-27_MBB_Almanac.pdf#page=119 (extracted text inspected; page screenshot unavailable). Frozen target evidence: Baylor............................................................................. L..........8-29 (almanac page 49). Reciprocal candidate evidence: CBBG-0099184 1926-1927 [unknown] 32-18 sources=baylor; CBBG-0099185 1926-1927 [unknown] 28-20 sources=baylor

### 38. CONDITIONAL-DISCREPANCY-UNT-1926-27-003-CBBG-0099184-SCORE

- Category: conditional_discrepancy
- Matchup: baylor vs north-texas
- Date: [unknown]
- Field: score
- Source value: `29-8`
- Canonical value: `32-18`
- Evidence: baylor [unknown]: 32-18
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0099185
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099184`

### 39. CONDITIONAL-DISCREPANCY-UNT-1926-27-003-CBBG-0099185-SCORE

- Category: discrepancy
- Matchup: baylor vs north-texas
- Date: [unknown]
- Field: score
- Source value: `29-8`
- Canonical value: `28-20`
- Evidence: baylor [unknown]: 28-20
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Baylor 2026-27 official series p.116 / PDF p.119 gives both Waco wins 22–15 and 29–8, exact agreement with frozen UNT source. Earlier reciprocal score conflicts retained; identity pairing is provisional same-order lineage mapping, no new dates. https://baylorbears.com/documents/download/2026/10/31/2026-27_MBB_Almanac.pdf#page=119 Target accepted source page 49: Baylor............................................................................. L..........8-29. Reciprocal: baylor [unknown]: 28-20.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099185`

### 40. IDENTITY-UNT-1928-29-006

- Category: identity
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1929-01-17
- Field: game_identity
- Source value: `date=[unknown]; score=33-39`
- Canonical value: `CBBG-0102517`
- Evidence: CBBG-0102517 1928-1929 1929-01-17 23-25 sources=tcu
- Recommended: `REVIEW_REQUIRED`
- Decision: `FORCE_NEW`
- Basis: 33–39 UNT home loss is a different score pair from TCU Jan 17 25–23 (2OT) win at UNT; other UNT 25–23 row carries that exact unordered pair. Preserve distinct candidate with genuine reciprocal gap. Frozen target evidence: TCU.................................................................................L.........33-39 (almanac page 49). Reciprocal candidate evidence: CBBG-0102517 1928-1929 1929-01-17 23-25 sources=tcu

### 41. CONDITIONAL-DISCREPANCY-UNT-1928-29-006-CBBG-0102517-SCORE

- Category: conditional_discrepancy
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1929-01-17
- Field: score
- Source value: `33-39`
- Canonical value: `23-25`
- Evidence: tcu 1929-01-17: 23-25
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was FORCE_NEW
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102517`

### 42. IDENTITY-UNT-1928-29-009

- Category: identity
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1929-01-17
- Field: game_identity
- Source value: `date=[unknown]; score=25-23`
- Canonical value: `CBBG-0102517`
- Evidence: CBBG-0102517 1928-1929 1929-01-17 23-25 sources=tcu
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0102517`
- Basis: Same unordered 25/23 score pair as TCU's sole Jan 17 25–23 2OT win at UNT; UNT reports 25–23 win. Recommend identity but explicitly preserve outcome and score orientation conflict for owner. Frozen target evidence: TCU.................................................................................W.......25-23 (almanac page 49). Reciprocal candidate evidence: CBBG-0102517 1928-1929 1929-01-17 23-25 sources=tcu

### 43. CONDITIONAL-DISCREPANCY-UNT-1928-29-009-CBBG-0102517-SCORE

- Category: discrepancy
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1929-01-17
- Field: score
- Source value: `25-23`
- Canonical value: `23-25`
- Evidence: tcu 1929-01-17: 23-25
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: TCU's official Jan 17 1929 series records TCU win 25–23 at UNT, matching its frozen 2OT assertion but opposite UNT 25–23 win. Proposed identity by exact unordered scores; recommend retain canonical score and winner together under review; do not independently flip winner or infer score. https://gofrogs.com/sports/mbball/opponent-history/north-texas/44 Target accepted source page 49: TCU.................................................................................W.......25-23. Reciprocal: tcu 1929-01-17: 23-25.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102517`

### 44. CONDITIONAL-DISCREPANCY-UNT-1928-29-009-CBBG-0102517-SITE_TYPE

- Category: discrepancy
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1929-01-17
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_A_HOME`
- Evidence: tcu 1929-01-17: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Frozen target does not establish H/A/N; its UNKNOWN is absence of a supported site claim, not contrary site evidence. Existing reciprocal institutional assertion establishes site TEAM_A_HOME for this proposed game identity. Do not infer a physical building or alter the frozen target literal. Target accepted source page 49: TCU.................................................................................W.......25-23. Reciprocal: tcu 1929-01-17: TEAM_A_HOME. Canonical-only locality supplement: reciprocal TCU-R-00211 independently establishes target HOME for the selected identity; frozen target UNKNOWN and RESEARCHED_UNRESOLVED remain unchanged. Accepted Stage 3A-2 checkpoint 0049 early HOME geography supports Denton TX for independently established pre-1950 HOME, with exact building unestablished. No agreeing venue or contrary complete locality identified. Preserve all score/date conflicts. Proposed under docs/home-venue-research-unresolved-policy.md; not owner-approved.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102517`

### 45. CONDITIONAL-DISCREPANCY-UNT-1928-29-009-CBBG-0102517-RESULT_WINNER_TEAM_KEY

- Category: discrepancy
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1929-01-17
- Field: result_winner_team_key
- Source value: `north-texas`
- Canonical value: `tcu`
- Evidence: tcu 1929-01-17: tcu
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: TCU's official Jan 17 1929 series records TCU win 25–23 at UNT, matching its frozen 2OT assertion but opposite UNT 25–23 win. Proposed identity by exact unordered scores; recommend retain canonical score and winner together under review; do not independently flip winner or infer score. https://gofrogs.com/sports/mbball/opponent-history/north-texas/44 Target accepted source page 49: TCU.................................................................................W.......25-23. Reciprocal: tcu 1929-01-17: tcu.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102517`

### 46. IDENTITY-UNT-1930-31-001

- Category: identity
- Matchup: north-texas vs texas
- Dates: source [unknown]; canonical 1930-12-05;1930-12-06
- Field: game_identity
- Source value: `date=[unknown]; score=32-33`
- Canonical value: `CBBG-0059032;CBBG-0059033`
- Evidence: CBBG-0059032 1930-1931 1930-12-05 33-34 sources=texas; CBBG-0059033 1930-1931 1930-12-06 29-26 sources=texas
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0059032`
- Basis: Texas Dec 5 home win 34–33 parallels UNT away loss 32–33; Dec 6 counterpart fixed exact 29–26. Frozen target evidence: Texas...............................................................................L........32-33 (almanac page 50). Reciprocal candidate evidence: CBBG-0059032 1930-1931 1930-12-05 33-34 sources=texas; CBBG-0059033 1930-1931 1930-12-06 29-26 sources=texas

### 47. CONDITIONAL-DISCREPANCY-UNT-1930-31-001-CBBG-0059032-SCORE

- Category: discrepancy
- Matchup: north-texas vs texas
- Dates: source [unknown]; canonical 1930-12-05
- Field: score
- Source value: `32-33`
- Canonical value: `33-34`
- Evidence: texas 1930-12-05: 33-34
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of score for the proposed same game: target 32-33 versus existing reciprocal 33-34. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page 50: Texas...............................................................................L........32-33. Reciprocal: texas 1930-12-05: 33-34.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0059032`

### 48. CONDITIONAL-DISCREPANCY-UNT-1930-31-001-CBBG-0059033-SCORE

- Category: conditional_discrepancy
- Matchup: north-texas vs texas
- Dates: source [unknown]; canonical 1930-12-06
- Field: score
- Source value: `32-33`
- Canonical value: `29-26`
- Evidence: texas 1930-12-06: 29-26
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0059032
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0059033`

### 49. CONDITIONAL-DISCREPANCY-UNT-1930-31-001-CBBG-0059033-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: north-texas vs texas
- Dates: source [unknown]; canonical 1930-12-06
- Field: result_winner_team_key
- Source value: `texas`
- Canonical value: `north-texas`
- Evidence: texas 1930-12-06: north-texas
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0059032
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0059033`

### 50. IDENTITY-UNT-1930-31-003

- Category: identity
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1930-12-17;1931-01-03
- Field: game_identity
- Source value: `date=[unknown]; score=25-28`
- Canonical value: `CBBG-0102536;CBBG-0102541`
- Evidence: CBBG-0102536 1930-1931 1930-12-17 24-27 sources=tcu; CBBG-0102541 1930-1931 1931-01-03 29-30 sources=tcu
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0102536`
- Basis: TCU Dec 17 win 27–24 versus UNT loss 25–28; Jan 3 counterpart fixed exact 29–30. Remaining meeting in same season. Frozen target evidence: TCU.................................................................................L........25-28 (almanac page 50). Reciprocal candidate evidence: CBBG-0102536 1930-1931 1930-12-17 24-27 sources=tcu; CBBG-0102541 1930-1931 1931-01-03 29-30 sources=tcu

### 51. CONDITIONAL-DISCREPANCY-UNT-1930-31-003-CBBG-0102536-SCORE

- Category: discrepancy
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1930-12-17
- Field: score
- Source value: `25-28`
- Canonical value: `24-27`
- Evidence: tcu 1930-12-17: 24-27
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of score for the proposed same game: target 25-28 versus existing reciprocal 24-27. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page 50: TCU.................................................................................L........25-28. Reciprocal: tcu 1930-12-17: 24-27.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102536`

### 52. CONDITIONAL-DISCREPANCY-UNT-1930-31-003-CBBG-0102536-SITE_TYPE

- Category: discrepancy
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1930-12-17
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_B_HOME`
- Evidence: tcu 1930-12-17: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Frozen target does not establish H/A/N; its UNKNOWN is absence of a supported site claim, not contrary site evidence. Existing reciprocal institutional assertion establishes site TEAM_B_HOME for this proposed game identity. Do not infer a physical building or alter the frozen target literal. Target accepted source page 50: TCU.................................................................................L........25-28. Reciprocal: tcu 1930-12-17: TEAM_B_HOME.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102536`

### 53. CONDITIONAL-DISCREPANCY-UNT-1930-31-003-CBBG-0102541-SCORE

- Category: conditional_discrepancy
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1931-01-03
- Field: score
- Source value: `25-28`
- Canonical value: `29-30`
- Evidence: tcu 1931-01-03: 29-30
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102536
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102541`

### 54. CONDITIONAL-DISCREPANCY-UNT-1930-31-003-CBBG-0102541-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1931-01-03
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_A_HOME`
- Evidence: tcu 1931-01-03: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102536
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102541`

### 55. IDENTITY-UNT-1931-32-007

- Category: identity
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1931-12-18;1932-01-02
- Field: game_identity
- Source value: `date=[unknown]; score=12-30`
- Canonical value: `CBBG-0102550;CBBG-0102555`
- Evidence: CBBG-0102550 1931-1932 1931-12-18 12-40 sources=tcu; CBBG-0102555 1931-1932 1932-01-02 19-34 sources=tcu
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0102550`
- Basis: TCU Dec 18 home win 40–12 vs UNT loss 12–30; Jan 2 19–34 already fixed exact. Remaining meeting; score conflict. Frozen target evidence: TCU.................................................................................L......... 12-30 (almanac page 50). Reciprocal candidate evidence: CBBG-0102550 1931-1932 1931-12-18 12-40 sources=tcu; CBBG-0102555 1931-1932 1932-01-02 19-34 sources=tcu

### 56. CONDITIONAL-DISCREPANCY-UNT-1931-32-007-CBBG-0102550-SCORE

- Category: discrepancy
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1931-12-18
- Field: score
- Source value: `12-30`
- Canonical value: `12-40`
- Evidence: tcu 1931-12-18: 12-40
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of score for the proposed same game: target 12-30 versus existing reciprocal 12-40. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page 50: TCU.................................................................................L......... 12-30. Reciprocal: tcu 1931-12-18: 12-40.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102550`

### 57. CONDITIONAL-DISCREPANCY-UNT-1931-32-007-CBBG-0102550-SITE_TYPE

- Category: discrepancy
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1931-12-18
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_B_HOME`
- Evidence: tcu 1931-12-18: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Frozen target does not establish H/A/N; its UNKNOWN is absence of a supported site claim, not contrary site evidence. Existing reciprocal institutional assertion establishes site TEAM_B_HOME for this proposed game identity. Do not infer a physical building or alter the frozen target literal. Target accepted source page 50: TCU.................................................................................L......... 12-30. Reciprocal: tcu 1931-12-18: TEAM_B_HOME.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102550`

### 58. CONDITIONAL-DISCREPANCY-UNT-1931-32-007-CBBG-0102555-SCORE

- Category: conditional_discrepancy
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1932-01-02
- Field: score
- Source value: `12-30`
- Canonical value: `19-34`
- Evidence: tcu 1932-01-02: 19-34
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102550
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102555`

### 59. CONDITIONAL-DISCREPANCY-UNT-1931-32-007-CBBG-0102555-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1932-01-02
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_A_HOME`
- Evidence: tcu 1932-01-02: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102550
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102555`

### 60. IDENTITY-UNT-1931-32-010

- Category: identity
- Matchup: north-texas vs smu
- Dates: source [unknown]; canonical [unknown];[unknown]
- Field: game_identity
- Source value: `date=[unknown]; score=17-36`
- Canonical value: `CBBG-0145508;CBBG-0145509`
- Evidence: CBBG-0145508 1931-1932 [unknown] 31-32 sources=smu; CBBG-0145509 1931-1932 [unknown] 17-34 sources=smu
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0145509`
- Basis: SMU 34–17 away win versus UNT home loss 17–36; other 32–31 away win fixed to UNT 31–32. Frozen target evidence: SMU................................................................................L......... 17-36 (almanac page 50). Reciprocal candidate evidence: CBBG-0145508 1931-1932 [unknown] 31-32 sources=smu; CBBG-0145509 1931-1932 [unknown] 17-34 sources=smu

### 61. CONDITIONAL-DISCREPANCY-UNT-1931-32-010-CBBG-0145508-SCORE

- Category: conditional_discrepancy
- Matchup: north-texas vs smu
- Date: [unknown]
- Field: score
- Source value: `17-36`
- Canonical value: `31-32`
- Evidence: smu [unknown]: 31-32
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0145509
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0145508`

### 62. CONDITIONAL-DISCREPANCY-UNT-1931-32-010-CBBG-0145509-SCORE

- Category: discrepancy
- Matchup: north-texas vs smu
- Date: [unknown]
- Field: score
- Source value: `17-36`
- Canonical value: `17-34`
- Evidence: smu [unknown]: 17-34
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of score for the proposed same game: target 17-36 versus existing reciprocal 17-34. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page 50: SMU................................................................................L......... 17-36. Reciprocal: smu [unknown]: 17-34.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0145509`

### 63. IDENTITY-UNT-1934-35-003

- Category: identity
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1935-02-01;1935-02-04
- Field: game_identity
- Source value: `date=[unknown]; score=19-34`
- Canonical value: `CBBG-0102584;CBBG-0102586`
- Evidence: CBBG-0102584 1934-1935 1935-02-01 18-34 sources=tcu; CBBG-0102586 1934-1935 1935-02-04 17-36 sources=tcu
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0102584`
- Basis: TCU Feb 1 home win 34–18 vs UNT 19–34; Feb 4 counterpart fixed 17–36. Frozen target evidence: TCU.............................................................................. 	L..........19-34 (almanac page 50). Reciprocal candidate evidence: CBBG-0102584 1934-1935 1935-02-01 18-34 sources=tcu; CBBG-0102586 1934-1935 1935-02-04 17-36 sources=tcu

### 64. CONDITIONAL-DISCREPANCY-UNT-1934-35-003-CBBG-0102584-SCORE

- Category: discrepancy
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1935-02-01
- Field: score
- Source value: `19-34`
- Canonical value: `18-34`
- Evidence: tcu 1935-02-01: 18-34
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of score for the proposed same game: target 19-34 versus existing reciprocal 18-34. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page 50: TCU.............................................................................. 	L..........19-34. Reciprocal: tcu 1935-02-01: 18-34.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102584`

### 65. CONDITIONAL-DISCREPANCY-UNT-1934-35-003-CBBG-0102584-SITE_TYPE

- Category: discrepancy
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1935-02-01
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_B_HOME`
- Evidence: tcu 1935-02-01: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Frozen target does not establish H/A/N; its UNKNOWN is absence of a supported site claim, not contrary site evidence. Existing reciprocal institutional assertion establishes site TEAM_B_HOME for this proposed game identity. Do not infer a physical building or alter the frozen target literal. Target accepted source page 50: TCU.............................................................................. 	L..........19-34. Reciprocal: tcu 1935-02-01: TEAM_B_HOME.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102584`

### 66. CONDITIONAL-DISCREPANCY-UNT-1934-35-003-CBBG-0102586-SCORE

- Category: conditional_discrepancy
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1935-02-04
- Field: score
- Source value: `19-34`
- Canonical value: `17-36`
- Evidence: tcu 1935-02-04: 17-36
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102584
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102586`

### 67. CONDITIONAL-DISCREPANCY-UNT-1934-35-003-CBBG-0102586-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1935-02-04
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_A_HOME`
- Evidence: tcu 1935-02-04: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102584
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102586`

### 68. DISCREPANCY-UNT-1937-38-003-SCORE

- Category: discrepancy
- Matchup: north-texas vs rice
- Date: 1937-12-28
- Field: score
- Source value: `43-23`
- Canonical value: `43-33`
- Evidence: rice 1937-12-28: 43-33
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Rice official score 33–43 and secondary tournament series 33–43 favor existing 43–33 UNT win over UNT 43–23. Preserve differing literal source and acknowledge secondary dependency uncertainty. https://www.mcubed.net/ncaab/series/nt/rice.shtml Target accepted source page 50: Dec. 28 -- vs. Rice *........................................................ W........43-23. Reciprocal: rice 1937-12-28: 43-33.

### 69. DISCREPANCY-UNT-1937-38-003-SITE_TYPE

- Category: discrepancy
- Matchup: north-texas vs rice
- Date: 1937-12-28
- Field: site_type
- Source value: `NEUTRAL`
- Canonical value: `TEAM_B_HOME`
- Evidence: rice 1937-12-28: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Frozen Stage 3A accepted neutral Oklahoma City event locality; Rice ledger Houston conflicts. Secondary series explicitly identifies All-College Tournament at Oklahoma City; recommend neutral with known locality and unknown building. https://www.mcubed.net/ncaab/series/nt/rice.shtml Target accepted source page 50: Dec. 28 -- vs. Rice *........................................................ W........43-23. Reciprocal: rice 1937-12-28: TEAM_B_HOME.

### 70. IDENTITY-UNT-1938-39-006

- Category: identity
- Matchup: north-texas vs rice
- Dates: source [unknown]; canonical 1938-12-19
- Field: game_identity
- Source value: `date=[unknown]; score=43-38`
- Canonical value: `CBBG-0225460`
- Evidence: CBBG-0225460 1938-1939 1938-12-19 45-38 sources=rice
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0225460`
- Basis: Single Rice reciprocal meeting, 45–38 UNT win vs UNT 43–38 win; same opponent score and outcome. Frozen target evidence: Rice................................................................................ W........43-38 (almanac page 50). Reciprocal candidate evidence: CBBG-0225460 1938-1939 1938-12-19 45-38 sources=rice

### 71. CONDITIONAL-DISCREPANCY-UNT-1938-39-006-CBBG-0225460-SCORE

- Category: discrepancy
- Matchup: north-texas vs rice
- Dates: source [unknown]; canonical 1938-12-19
- Field: score
- Source value: `43-38`
- Canonical value: `45-38`
- Evidence: rice 1938-12-19: 45-38
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of score for the proposed same game: target 43-38 versus existing reciprocal 45-38. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page 50: Rice................................................................................ W........43-38. Reciprocal: rice 1938-12-19: 45-38.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0225460`

### 72. CONDITIONAL-DISCREPANCY-UNT-1938-39-006-CBBG-0225460-SITE_TYPE

- Category: discrepancy
- Matchup: north-texas vs rice
- Dates: source [unknown]; canonical 1938-12-19
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_A_HOME`
- Evidence: rice 1938-12-19: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Frozen target does not establish H/A/N; its UNKNOWN is absence of a supported site claim, not contrary site evidence. Existing reciprocal institutional assertion establishes site TEAM_A_HOME for this proposed game identity. Do not infer a physical building or alter the frozen target literal. Target accepted source page 50: Rice................................................................................ W........43-38. Reciprocal: rice 1938-12-19: TEAM_A_HOME. Canonical-only locality supplement: reciprocal rice-1938-39-005 independently establishes target HOME for the selected identity; frozen target UNKNOWN and RESEARCHED_UNRESOLVED remain unchanged. Accepted Stage 3A-2 checkpoint 0049 early HOME geography supports Denton TX for independently established pre-1950 HOME, with exact building unestablished. No agreeing venue or contrary complete locality identified. Preserve all score/date conflicts. Proposed under docs/home-venue-research-unresolved-policy.md; not owner-approved.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0225460`

### 73. IDENTITY-UNT-1938-39-016

- Category: identity
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1938-12-09
- Field: game_identity
- Source value: `date=[unknown]; score=37-42`
- Canonical value: `CBBG-0102616`
- Evidence: CBBG-0102616 1938-1939 1938-12-09 34-28 sources=tcu
- Recommended: `REVIEW_REQUIRED`
- Decision: `FORCE_NEW`
- Basis: TCU Dec 9 loss 28–34 already fixed to UNT exact home win 34–28. UNT's separate 37–42 loss has no remaining reciprocal candidate; no duplicate match. Frozen target evidence: TCU................................................................................ L.........37-42 (almanac page 50). Reciprocal candidate evidence: CBBG-0102616 1938-1939 1938-12-09 34-28 sources=tcu

### 74. CONDITIONAL-DISCREPANCY-UNT-1938-39-016-CBBG-0102616-SCORE

- Category: conditional_discrepancy
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1938-12-09
- Field: score
- Source value: `37-42`
- Canonical value: `34-28`
- Evidence: tcu 1938-12-09: 34-28
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was FORCE_NEW
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102616`

### 75. CONDITIONAL-DISCREPANCY-UNT-1938-39-016-CBBG-0102616-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1938-12-09
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_A_HOME`
- Evidence: tcu 1938-12-09: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was FORCE_NEW
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102616`

### 76. CONDITIONAL-DISCREPANCY-UNT-1938-39-016-CBBG-0102616-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1938-12-09
- Field: result_winner_team_key
- Source value: `tcu`
- Canonical value: `north-texas`
- Evidence: tcu 1938-12-09: north-texas
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was FORCE_NEW
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102616`

### 77. IDENTITY-UNT-1939-40-005

- Category: identity
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1939-12-18;1940-01-17
- Field: game_identity
- Source value: `date=[unknown]; score=29-38`
- Canonical value: `CBBG-0102631;CBBG-0102638`
- Evidence: CBBG-0102631 1939-1940 1939-12-18 28-39 sources=tcu; CBBG-0102638 1939-1940 1940-01-17 42-36 sources=tcu
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0102631`
- Basis: TCU Dec 18 home win 39–28 versus UNT loss 29–38; Jan 17 fixed exact 42–36 UNT win. Frozen target evidence: TCU................................................................................ L......... 29-38 (almanac page 51). Reciprocal candidate evidence: CBBG-0102631 1939-1940 1939-12-18 28-39 sources=tcu; CBBG-0102638 1939-1940 1940-01-17 42-36 sources=tcu

### 78. CONDITIONAL-DISCREPANCY-UNT-1939-40-005-CBBG-0102631-SCORE

- Category: discrepancy
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1939-12-18
- Field: score
- Source value: `29-38`
- Canonical value: `28-39`
- Evidence: tcu 1939-12-18: 28-39
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of score for the proposed same game: target 29-38 versus existing reciprocal 28-39. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page 51: TCU................................................................................ L......... 29-38. Reciprocal: tcu 1939-12-18: 28-39.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102631`

### 79. CONDITIONAL-DISCREPANCY-UNT-1939-40-005-CBBG-0102631-SITE_TYPE

- Category: discrepancy
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1939-12-18
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_B_HOME`
- Evidence: tcu 1939-12-18: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Frozen target does not establish H/A/N; its UNKNOWN is absence of a supported site claim, not contrary site evidence. Existing reciprocal institutional assertion establishes site TEAM_B_HOME for this proposed game identity. Do not infer a physical building or alter the frozen target literal. Target accepted source page 51: TCU................................................................................ L......... 29-38. Reciprocal: tcu 1939-12-18: TEAM_B_HOME.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102631`

### 80. CONDITIONAL-DISCREPANCY-UNT-1939-40-005-CBBG-0102638-SCORE

- Category: conditional_discrepancy
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1940-01-17
- Field: score
- Source value: `29-38`
- Canonical value: `42-36`
- Evidence: tcu 1940-01-17: 42-36
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102631
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102638`

### 81. CONDITIONAL-DISCREPANCY-UNT-1939-40-005-CBBG-0102638-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1940-01-17
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_A_HOME`
- Evidence: tcu 1940-01-17: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102631
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102638`

### 82. CONDITIONAL-DISCREPANCY-UNT-1939-40-005-CBBG-0102638-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1940-01-17
- Field: result_winner_team_key
- Source value: `tcu`
- Canonical value: `north-texas`
- Evidence: tcu 1940-01-17: north-texas
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102631
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102638`

### 83. IDENTITY-UNT-1942-43-003

- Category: identity
- Matchup: north-texas vs tcu
- Dates: source 1942-12-04; canonical 1942-12-05;1942-12-06;1942-12-09;1942-12-10
- Field: game_identity
- Source value: `date=1942-12-04; score=43-35`
- Canonical value: `CBBG-0102666;CBBG-0102667;CBBG-0102668;CBBG-0102669`
- Evidence: CBBG-0102666 1942-1943 1942-12-05 35-32 sources=tcu; CBBG-0102667 1942-1943 1942-12-06 34-46 sources=tcu; CBBG-0102668 1942-1943 1942-12-09 40-49 sources=tcu; CBBG-0102669 1942-1943 1942-12-10 34-43 sources=tcu
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0102666`
- Basis: Four games in both institutions' close December sequence; other three scores fix Dec 6/9/10. Remaining UNT Dec 4 43–35 win vs TCU Dec 5 32–35 loss at UNT; preserve date and score conflicts. Frozen target evidence: Dec. 4 -- TCU.................................................................. W...... 43-35 (almanac page 51). Reciprocal candidate evidence: CBBG-0102666 1942-1943 1942-12-05 35-32 sources=tcu; CBBG-0102667 1942-1943 1942-12-06 34-46 sources=tcu; CBBG-0102668 1942-1943 1942-12-09 40-49 sources=tcu; CBBG-0102669 1942-1943 1942-12-10 34-43 sources=tcu

### 84. CONDITIONAL-DISCREPANCY-UNT-1942-43-003-CBBG-0102666-GAME_DATE

- Category: discrepancy
- Matchup: north-texas vs tcu
- Dates: source 1942-12-04; canonical 1942-12-05
- Field: game_date
- Source value: `1942-12-04`
- Canonical value: `1942-12-05`
- Evidence: tcu 1942-12-05: 1942-12-05
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of game_date for the proposed same game: target 1942-12-04 versus existing reciprocal 1942-12-05. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page 51: Dec. 4 -- TCU.................................................................. W...... 43-35. Reciprocal: tcu 1942-12-05: 1942-12-05.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102666`

### 85. CONDITIONAL-DISCREPANCY-UNT-1942-43-003-CBBG-0102666-SCORE

- Category: discrepancy
- Matchup: north-texas vs tcu
- Dates: source 1942-12-04; canonical 1942-12-05
- Field: score
- Source value: `43-35`
- Canonical value: `35-32`
- Evidence: tcu 1942-12-05: 35-32
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of score for the proposed same game: target 43-35 versus existing reciprocal 35-32. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page 51: Dec. 4 -- TCU.................................................................. W...... 43-35. Reciprocal: tcu 1942-12-05: 35-32.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102666`

### 86. CONDITIONAL-DISCREPANCY-UNT-1942-43-003-CBBG-0102666-SITE_TYPE

- Category: discrepancy
- Matchup: north-texas vs tcu
- Dates: source 1942-12-04; canonical 1942-12-05
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_A_HOME`
- Evidence: tcu 1942-12-05: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Frozen target does not establish H/A/N; its UNKNOWN is absence of a supported site claim, not contrary site evidence. Existing reciprocal institutional assertion establishes site TEAM_A_HOME for this proposed game identity. Do not infer a physical building or alter the frozen target literal. Target accepted source page 51: Dec. 4 -- TCU.................................................................. W...... 43-35. Reciprocal: tcu 1942-12-05: TEAM_A_HOME. Canonical-only locality supplement: reciprocal TCU-R-00478 independently establishes target HOME for the selected identity; frozen target UNKNOWN and RESEARCHED_UNRESOLVED remain unchanged. Accepted Stage 3A-2 checkpoint 0049 early HOME geography supports Denton TX for independently established pre-1950 HOME, with exact building unestablished. No agreeing venue or contrary complete locality identified. Preserve all score/date conflicts. Proposed under docs/home-venue-research-unresolved-policy.md; not owner-approved.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102666`

### 87. CONDITIONAL-DISCREPANCY-UNT-1942-43-003-CBBG-0102667-GAME_DATE

- Category: conditional_discrepancy
- Matchup: north-texas vs tcu
- Dates: source 1942-12-04; canonical 1942-12-06
- Field: game_date
- Source value: `1942-12-04`
- Canonical value: `1942-12-06`
- Evidence: tcu 1942-12-06: 1942-12-06
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102666
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102667`

### 88. CONDITIONAL-DISCREPANCY-UNT-1942-43-003-CBBG-0102667-SCORE

- Category: conditional_discrepancy
- Matchup: north-texas vs tcu
- Dates: source 1942-12-04; canonical 1942-12-06
- Field: score
- Source value: `43-35`
- Canonical value: `34-46`
- Evidence: tcu 1942-12-06: 34-46
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102666
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102667`

### 89. CONDITIONAL-DISCREPANCY-UNT-1942-43-003-CBBG-0102667-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: north-texas vs tcu
- Dates: source 1942-12-04; canonical 1942-12-06
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_A_HOME`
- Evidence: tcu 1942-12-06: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102666
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102667`

### 90. CONDITIONAL-DISCREPANCY-UNT-1942-43-003-CBBG-0102667-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: north-texas vs tcu
- Dates: source 1942-12-04; canonical 1942-12-06
- Field: result_winner_team_key
- Source value: `north-texas`
- Canonical value: `tcu`
- Evidence: tcu 1942-12-06: tcu
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102666
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102667`

### 91. CONDITIONAL-DISCREPANCY-UNT-1942-43-003-CBBG-0102668-GAME_DATE

- Category: conditional_discrepancy
- Matchup: north-texas vs tcu
- Dates: source 1942-12-04; canonical 1942-12-09
- Field: game_date
- Source value: `1942-12-04`
- Canonical value: `1942-12-09`
- Evidence: tcu 1942-12-09: 1942-12-09
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102666
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102668`

### 92. CONDITIONAL-DISCREPANCY-UNT-1942-43-003-CBBG-0102668-SCORE

- Category: conditional_discrepancy
- Matchup: north-texas vs tcu
- Dates: source 1942-12-04; canonical 1942-12-09
- Field: score
- Source value: `43-35`
- Canonical value: `40-49`
- Evidence: tcu 1942-12-09: 40-49
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102666
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102668`

### 93. CONDITIONAL-DISCREPANCY-UNT-1942-43-003-CBBG-0102668-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: north-texas vs tcu
- Dates: source 1942-12-04; canonical 1942-12-09
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_B_HOME`
- Evidence: tcu 1942-12-09: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102666
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102668`

### 94. CONDITIONAL-DISCREPANCY-UNT-1942-43-003-CBBG-0102668-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: north-texas vs tcu
- Dates: source 1942-12-04; canonical 1942-12-09
- Field: result_winner_team_key
- Source value: `north-texas`
- Canonical value: `tcu`
- Evidence: tcu 1942-12-09: tcu
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102666
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102668`

### 95. CONDITIONAL-DISCREPANCY-UNT-1942-43-003-CBBG-0102669-GAME_DATE

- Category: conditional_discrepancy
- Matchup: north-texas vs tcu
- Dates: source 1942-12-04; canonical 1942-12-10
- Field: game_date
- Source value: `1942-12-04`
- Canonical value: `1942-12-10`
- Evidence: tcu 1942-12-10: 1942-12-10
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102666
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102669`

### 96. CONDITIONAL-DISCREPANCY-UNT-1942-43-003-CBBG-0102669-SCORE

- Category: conditional_discrepancy
- Matchup: north-texas vs tcu
- Dates: source 1942-12-04; canonical 1942-12-10
- Field: score
- Source value: `43-35`
- Canonical value: `34-43`
- Evidence: tcu 1942-12-10: 34-43
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102666
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102669`

### 97. CONDITIONAL-DISCREPANCY-UNT-1942-43-003-CBBG-0102669-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: north-texas vs tcu
- Dates: source 1942-12-04; canonical 1942-12-10
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_B_HOME`
- Evidence: tcu 1942-12-10: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102666
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102669`

### 98. CONDITIONAL-DISCREPANCY-UNT-1942-43-003-CBBG-0102669-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: north-texas vs tcu
- Dates: source 1942-12-04; canonical 1942-12-10
- Field: result_winner_team_key
- Source value: `north-texas`
- Canonical value: `tcu`
- Evidence: tcu 1942-12-10: tcu
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102666
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102669`

### 99. DISCREPANCY-UNT-1942-43-004-GAME_DATE

- Category: discrepancy
- Matchup: north-texas vs tcu
- Dates: source 1942-12-05; canonical 1942-12-06
- Field: game_date
- Source value: `1942-12-05`
- Canonical value: `1942-12-06`
- Evidence: tcu 1942-12-06: 1942-12-06
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of game_date for the proposed same game: target 1942-12-05 versus existing reciprocal 1942-12-06. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page 51: Dec. 5 -- TCU.................................................................. L....... 34-46. Reciprocal: tcu 1942-12-06: 1942-12-06.

### 100. IDENTITY-UNT-1945-46-004

- Category: identity
- Matchup: north-texas vs baylor
- Dates: source [unknown]; canonical [unknown];[unknown]
- Field: game_identity
- Source value: `date=[unknown]; score=28-76`
- Canonical value: `CBBG-0099425;CBBG-0099426`
- Evidence: CBBG-0099425 1945-1946 [unknown] 58-29 sources=baylor; CBBG-0099426 1945-1946 [unknown] 78-28 sources=baylor
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0099426`
- Basis: Baylor 78–28 win at UNT vs UNT 28–76 loss; Waco 58–29 counterpart already fixed exact. Frozen target evidence: Baylor............................................................................. L.......28-76 (almanac page 51). Reciprocal candidate evidence: CBBG-0099425 1945-1946 [unknown] 58-29 sources=baylor; CBBG-0099426 1945-1946 [unknown] 78-28 sources=baylor

### 101. CONDITIONAL-DISCREPANCY-UNT-1945-46-004-CBBG-0099425-SCORE

- Category: conditional_discrepancy
- Matchup: baylor vs north-texas
- Date: [unknown]
- Field: score
- Source value: `76-28`
- Canonical value: `58-29`
- Evidence: baylor [unknown]: 58-29
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0099426
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099425`

### 102. CONDITIONAL-DISCREPANCY-UNT-1945-46-004-CBBG-0099425-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: baylor vs north-texas
- Date: [unknown]
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_A_HOME`
- Evidence: baylor [unknown]: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0099426
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099425`

### 103. CONDITIONAL-DISCREPANCY-UNT-1945-46-004-CBBG-0099426-SCORE

- Category: discrepancy
- Matchup: baylor vs north-texas
- Date: [unknown]
- Field: score
- Source value: `76-28`
- Canonical value: `78-28`
- Evidence: baylor [unknown]: 78-28
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of score for the proposed same game: target 76-28 versus existing reciprocal 78-28. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page 51: Baylor............................................................................. L.......28-76. Reciprocal: baylor [unknown]: 78-28.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099426`

### 104. CONDITIONAL-DISCREPANCY-UNT-1945-46-004-CBBG-0099426-SITE_TYPE

- Category: discrepancy
- Matchup: baylor vs north-texas
- Date: [unknown]
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_B_HOME`
- Evidence: baylor [unknown]: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Frozen target does not establish H/A/N; its UNKNOWN is absence of a supported site claim, not contrary site evidence. Existing reciprocal institutional assertion establishes site TEAM_B_HOME for this proposed game identity. Do not infer a physical building or alter the frozen target literal. Target accepted source page 51: Baylor............................................................................. L.......28-76. Reciprocal: baylor [unknown]: TEAM_B_HOME. Canonical-only locality supplement: reciprocal BAYRAW-00672 independently establishes target HOME for the selected identity; frozen target UNKNOWN and RESEARCHED_UNRESOLVED remain unchanged. Accepted Stage 3A-2 checkpoint 0049 early HOME geography supports Denton TX for independently established pre-1950 HOME, with exact building unestablished. No agreeing venue or contrary complete locality identified. Preserve all score/date conflicts. Proposed under docs/home-venue-research-unresolved-policy.md; not owner-approved.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0099426`

### 105. DISCREPANCY-UNT-1946-47-001-SCORE

- Category: discrepancy
- Matchup: north-texas vs texas
- Date: 1946-12-02
- Field: score
- Source value: `41-61`
- Canonical value: `41-63`
- Evidence: texas 1946-12-02: 41-63
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of score for the proposed same game: target 41-61 versus existing reciprocal 41-63. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page 51: Dec. 2 -- @ Texas.............................................................L.........41-61. Reciprocal: texas 1946-12-02: 41-63.

### 106. DISCREPANCY-UNT-1946-47-008-GAME_DATE

- Category: discrepancy
- Matchup: north-texas vs rice
- Dates: source 1946-12-19; canonical 1946-12-20
- Field: game_date
- Source value: `1946-12-19`
- Canonical value: `1946-12-20`
- Evidence: rice 1946-12-20: 1946-12-20
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of game_date for the proposed same game: target 1946-12-19 versus existing reciprocal 1946-12-20. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page 51: Dec. 19 -- Rice #..............................................................W.......55-54. Reciprocal: rice 1946-12-20: 1946-12-20.

### 107. DISCREPANCY-UNT-1946-47-008-SITE_TYPE

- Category: discrepancy
- Matchup: north-texas vs rice
- Dates: source 1946-12-19; canonical 1946-12-20
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_A_HOME`
- Evidence: rice 1946-12-20: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Frozen target does not establish H/A/N; its UNKNOWN is absence of a supported site claim, not contrary site evidence. Existing reciprocal institutional assertion establishes site TEAM_A_HOME for this proposed game identity. Do not infer a physical building or alter the frozen target literal. Target accepted source page 51: Dec. 19 -- Rice #..............................................................W.......55-54. Reciprocal: rice 1946-12-20: TEAM_A_HOME. Canonical-only locality supplement: reciprocal rice-1946-47-005 independently establishes target HOME for the selected identity; frozen target UNKNOWN and RESEARCHED_UNRESOLVED remain unchanged. Accepted Stage 3A-2 checkpoint 0049 early HOME geography supports Denton TX for independently established pre-1950 HOME, with exact building unestablished. No agreeing venue or contrary complete locality identified. Preserve all score/date conflicts. Proposed under docs/home-venue-research-unresolved-policy.md; not owner-approved.

### 108. DISCREPANCY-UNT-1946-47-009-GAME_DATE

- Category: discrepancy
- Matchup: north-texas vs texas-tech
- Dates: source 1946-12-20; canonical 1946-12-21
- Field: game_date
- Source value: `1946-12-20`
- Canonical value: `1946-12-21`
- Evidence: texas-tech 1946-12-21: 1946-12-21
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of game_date for the proposed same game: target 1946-12-20 versus existing reciprocal 1946-12-21. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page 51: Dec. 20 -- Texas Tech #...................................................W.......59-46. Reciprocal: texas-tech 1946-12-21: 1946-12-21.

### 109. IDENTITY-UNT-1947-48-011

- Category: identity
- Matchup: north-texas vs texas-tech
- Dates: source 1947-12-27; canonical 1947-12-29
- Field: game_identity
- Source value: `date=1947-12-27; score=59-46`
- Canonical value: `CBBG-0097547`
- Evidence: CBBG-0097547 1947-1948 1947-12-29 59-46 sources=texas-tech
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0097547`
- Basis: Identical 59–46 UNT win and Fort Worth neutral locality in both sources, Dec 27 versus Dec 29 date conflict. Frozen target evidence: Dec. 27............ vs. Texas Tech (in Ft. Worth)...................W.......59-46 (almanac page 51). Reciprocal candidate evidence: CBBG-0097547 1947-1948 1947-12-29 59-46 sources=texas-tech

### 110. CONDITIONAL-DISCREPANCY-UNT-1947-48-011-CBBG-0097547-GAME_DATE

- Category: discrepancy
- Matchup: north-texas vs texas-tech
- Dates: source 1947-12-27; canonical 1947-12-29
- Field: game_date
- Source value: `1947-12-27`
- Canonical value: `1947-12-29`
- Evidence: texas-tech 1947-12-29: 1947-12-29
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of game_date for the proposed same game: target 1947-12-27 versus existing reciprocal 1947-12-29. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page 51: Dec. 27............ vs. Texas Tech (in Ft. Worth)...................W.......59-46. Reciprocal: texas-tech 1947-12-29: 1947-12-29.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0097547`

### 111. IDENTITY-UNT-1948-49-005

- Category: identity
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1948-12-04;1948-12-06
- Field: game_identity
- Source value: `date=[unknown]; score=62-53`
- Canonical value: `CBBG-0102745;CBBG-0102746`
- Evidence: CBBG-0102745 1948-1949 1948-12-04 63-52 sources=tcu; CBBG-0102746 1948-1949 1948-12-06 71-44 sources=tcu
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0102745`
- Basis: TCU Dec 4 home loss 52–63 vs UNT win 62–53; Dec 6 counterpart fixed exact 71–44. Frozen target evidence: TCU.................................................................................W.......62-53 (almanac page 51). Reciprocal candidate evidence: CBBG-0102745 1948-1949 1948-12-04 63-52 sources=tcu; CBBG-0102746 1948-1949 1948-12-06 71-44 sources=tcu

### 112. CONDITIONAL-DISCREPANCY-UNT-1948-49-005-CBBG-0102745-SCORE

- Category: discrepancy
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1948-12-04
- Field: score
- Source value: `62-53`
- Canonical value: `63-52`
- Evidence: tcu 1948-12-04: 63-52
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of score for the proposed same game: target 62-53 versus existing reciprocal 63-52. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page 51: TCU.................................................................................W.......62-53. Reciprocal: tcu 1948-12-04: 63-52.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102745`

### 113. CONDITIONAL-DISCREPANCY-UNT-1948-49-005-CBBG-0102745-SITE_TYPE

- Category: discrepancy
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1948-12-04
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_B_HOME`
- Evidence: tcu 1948-12-04: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Frozen target does not establish H/A/N; its UNKNOWN is absence of a supported site claim, not contrary site evidence. Existing reciprocal institutional assertion establishes site TEAM_B_HOME for this proposed game identity. Do not infer a physical building or alter the frozen target literal. Target accepted source page 51: TCU.................................................................................W.......62-53. Reciprocal: tcu 1948-12-04: TEAM_B_HOME.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102745`

### 114. CONDITIONAL-DISCREPANCY-UNT-1948-49-005-CBBG-0102746-SCORE

- Category: conditional_discrepancy
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1948-12-06
- Field: score
- Source value: `62-53`
- Canonical value: `71-44`
- Evidence: tcu 1948-12-06: 71-44
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102745
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102746`

### 115. CONDITIONAL-DISCREPANCY-UNT-1948-49-005-CBBG-0102746-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: north-texas vs tcu
- Dates: source [unknown]; canonical 1948-12-06
- Field: site_type
- Source value: `UNKNOWN`
- Canonical value: `TEAM_A_HOME`
- Evidence: tcu 1948-12-06: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0102745
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0102746`

### 116. DISCREPANCY-UNT-1951-52-010-SCORE

- Category: discrepancy
- Matchup: north-texas vs utep
- Date: 1951-12-29
- Field: score
- Source value: `78-58`
- Canonical value: `77-58`
- Evidence: utep 1951-12-29: 77-58
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of score for the proposed same game: target 78-58 versus existing reciprocal 77-58. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page 52: Dec. 29 -- @ UTEP %..................................................... W..........78-58. Reciprocal: utep 1951-12-29: 77-58.

### 117. DISCREPANCY-UNT-1953-54-002-SCORE

- Category: discrepancy
- Matchup: baylor vs north-texas
- Date: 1953-12-01
- Field: score
- Source value: `70-65`
- Canonical value: `70-54`
- Evidence: baylor 1953-12-01: 70-54
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of score for the proposed same game: target 70-65 versus existing reciprocal 70-54. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page 52: Dec. 1 -- Baylor............................................................... L.........65-70. Reciprocal: baylor 1953-12-01: 70-54.

### 118. DISCREPANCY-UNT-1953-54-002-SITE_TYPE

- Category: discrepancy
- Matchup: baylor vs north-texas
- Date: 1953-12-01
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: baylor 1953-12-01: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Frozen UNT claims Denton home Men's Gym 65–70; Baylor's frozen ledger reports Waco home Heart O' Texas Coliseum 70–54, and its 2026–27 official series again lists Waco 70–54. Competing institutional claims; stronger explicit Baylor locality supports provisionally retaining canonical, but do not erase UNT evidence. https://baylorbears.com/documents/download/2026/10/31/2026-27_MBB_Almanac.pdf#page=119 Target accepted source page 52: Dec. 1 -- Baylor............................................................... L.........65-70. Reciprocal: baylor 1953-12-01: TEAM_A_HOME.

### 119. DISCREPANCY-UNT-1953-54-007-SCORE

- Category: discrepancy
- Matchup: north-texas vs texas-tech
- Date: 1953-12-12
- Field: score
- Source value: `66-75`
- Canonical value: `66-73`
- Evidence: texas-tech 1953-12-12: 66-73
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of score for the proposed same game: target 66-75 versus existing reciprocal 66-73. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page 52: Dec. 12 -- Texas Tech #.................................................. L.........66-75. Reciprocal: texas-tech 1953-12-12: 66-73.

### 120. DISCREPANCY-UNT-1956-57-004-SCORE

- Category: discrepancy
- Matchup: baylor vs north-texas
- Date: 1956-12-10
- Field: score
- Source value: `71-58`
- Canonical value: `77-55`
- Evidence: baylor 1956-12-10: 77-55
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of score for the proposed same game: target 71-58 versus existing reciprocal 77-55. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page 52: Dec. 10 -- @ Baylor_ _ .....................................................L.........58-71. Reciprocal: baylor 1956-12-10: 77-55.

### 121. DISCREPANCY-UNT-1957-58-006-SCORE

- Category: discrepancy
- Matchup: cincinnati vs north-texas
- Date: 1957-12-20
- Field: score
- Source value: `94-52`
- Canonical value: `94-53`
- Evidence: cincinnati 1957-12-20: 94-53
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of score for the proposed same game: target 94-52 versus existing reciprocal 94-53. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page 52: Dec. 20 -- Cincinnati *.................................................. L........ 52-94. Reciprocal: cincinnati 1957-12-20: 94-53.

### 122. DISCREPANCY-UNT-1959-60-012-SCORE

- Category: discrepancy
- Matchup: north-texas vs saint-louis
- Date: 1960-01-09
- Field: score
- Source value: `65-95`
- Canonical value: `65-75`
- Evidence: saint-louis 1960-01-09: 65-75
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of score for the proposed same game: target 65-95 versus existing reciprocal 65-75. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page 53: Jan. 9 -- @ Saint Louis *................................................. L.........65-95. Reciprocal: saint-louis 1960-01-09: 65-75.

### 123. DISCREPANCY-UNT-1962-63-011-SCORE

- Category: discrepancy
- Matchup: cincinnati vs north-texas
- Date: 1963-01-10
- Field: score
- Source value: `75-58`
- Canonical value: `73-58`
- Evidence: cincinnati 1963-01-10: 73-58
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of score for the proposed same game: target 75-58 versus existing reciprocal 73-58. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page 53: Jan. 10 -- Cincinnati *.................................................. L........ 58-75. Reciprocal: cincinnati 1963-01-10: 73-58.

### 124. DISCREPANCY-UNT-1962-63-022-SCORE

- Category: discrepancy
- Matchup: cincinnati vs north-texas
- Date: 1963-02-21
- Field: score
- Source value: `94-61`
- Canonical value: `91-61`
- Evidence: cincinnati 1963-02-21: 91-61
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of score for the proposed same game: target 94-61 versus existing reciprocal 91-61. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page 53: Feb. 21 -- @ Cincinnati *................................................. L.........61-94. Reciprocal: cincinnati 1963-02-21: 91-61.

### 125. DISCREPANCY-UNT-1963-64-004-GAME_DATE

- Category: discrepancy
- Matchup: houston vs north-texas
- Dates: source 1963-12-10; canonical 1963-12-11
- Field: game_date
- Source value: `1963-12-10`
- Canonical value: `1963-12-11`
- Evidence: houston 1963-12-11: 1963-12-11
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of game_date for the proposed same game: target 1963-12-10 versus existing reciprocal 1963-12-11. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page 53: Dec. 10 -- Houston__ .................................................... L........ 56-58. Reciprocal: houston 1963-12-11: 1963-12-11.

### 126. IDENTITY-UNT-1963-64-014

- Category: identity
- Matchup: north-texas vs houston
- Dates: source 1964-01-20; canonical 1963-12-11;1964-01-30
- Field: game_identity
- Source value: `date=1964-01-20; score=66-65`
- Canonical value: `CBBG-0100915;CBBG-0100924`
- Evidence: CBBG-0100915 1963-1964 1963-12-11 58-56 sources=houston; CBBG-0100924 1963-1964 1964-01-30 65-66 sources=houston
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0100924`
- Basis: Exact reciprocal 66–65 UNT away win; Houston Jan 30 vs UNT Jan 20. Dec 11 candidate already occupied by other 56–58 loss. Frozen target evidence: Jan. 20 -- @ Houston_ .................................................... W........66-65 (almanac page 53). Reciprocal candidate evidence: CBBG-0100915 1963-1964 1963-12-11 58-56 sources=houston; CBBG-0100924 1963-1964 1964-01-30 65-66 sources=houston

### 127. CONDITIONAL-DISCREPANCY-UNT-1963-64-014-CBBG-0100915-GAME_DATE

- Category: conditional_discrepancy
- Matchup: houston vs north-texas
- Dates: source 1964-01-20; canonical 1963-12-11
- Field: game_date
- Source value: `1964-01-20`
- Canonical value: `1963-12-11`
- Evidence: houston 1963-12-11: 1963-12-11
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0100924
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0100915`

### 128. CONDITIONAL-DISCREPANCY-UNT-1963-64-014-CBBG-0100915-SCORE

- Category: conditional_discrepancy
- Matchup: houston vs north-texas
- Dates: source 1964-01-20; canonical 1963-12-11
- Field: score
- Source value: `65-66`
- Canonical value: `58-56`
- Evidence: houston 1963-12-11: 58-56
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0100924
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0100915`

### 129. CONDITIONAL-DISCREPANCY-UNT-1963-64-014-CBBG-0100915-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: houston vs north-texas
- Dates: source 1964-01-20; canonical 1963-12-11
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: houston 1963-12-11: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0100924
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0100915`

### 130. CONDITIONAL-DISCREPANCY-UNT-1963-64-014-CBBG-0100915-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: houston vs north-texas
- Dates: source 1964-01-20; canonical 1963-12-11
- Field: result_winner_team_key
- Source value: `north-texas`
- Canonical value: `houston`
- Evidence: houston 1963-12-11: houston
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0100924
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0100915`

### 131. CONDITIONAL-DISCREPANCY-UNT-1963-64-014-CBBG-0100924-GAME_DATE

- Category: discrepancy
- Matchup: houston vs north-texas
- Dates: source 1964-01-20; canonical 1964-01-30
- Field: game_date
- Source value: `1964-01-20`
- Canonical value: `1964-01-30`
- Evidence: houston 1964-01-30: 1964-01-30
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of game_date for the proposed same game: target 1964-01-20 versus existing reciprocal 1964-01-30. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page 53: Jan. 20 -- @ Houston_ .................................................... W........66-65. Reciprocal: houston 1964-01-30: 1964-01-30.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0100924`

### 132. DISCREPANCY-UNT-1963-64-017-SCORE

- Category: discrepancy
- Matchup: cincinnati vs north-texas
- Date: 1964-02-08
- Field: score
- Source value: `78-68`
- Canonical value: `76-68`
- Evidence: cincinnati 1964-02-08: 76-68
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of score for the proposed same game: target 78-68 versus existing reciprocal 76-68. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page 53: Feb. 8 -- Cincinnati *_.................................................... L........ 68-78. Reciprocal: cincinnati 1964-02-08: 76-68.

### 133. DISCREPANCY-UNT-1966-67-007-SCORE

- Category: discrepancy
- Matchup: north-texas vs oklahoma
- Date: 1966-12-17
- Field: score
- Source value: `86-68`
- Canonical value: `86-78`
- Evidence: oklahoma 1966-12-17: 86-78
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of score for the proposed same game: target 86-68 versus existing reciprocal 86-78. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page 54: Dec. 17 -- @ Oklahoma........................................W_ __ 86-68. Reciprocal: oklahoma 1966-12-17: 86-78.

### 134. DISCREPANCY-UNT-1967-68-009-GAME_DATE

- Category: discrepancy
- Matchup: north-texas vs northwestern
- Dates: source 1967-12-29; canonical 1967-12-28
- Field: game_date
- Source value: `1967-12-29`
- Canonical value: `1967-12-28`
- Evidence: northwestern 1967-12-28: 1967-12-28
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of game_date for the proposed same game: target 1967-12-29 versus existing reciprocal 1967-12-28. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page 54: Dec. 29 -- Northwestern #...............................W_ __ 83-66. Reciprocal: northwestern 1967-12-28: 1967-12-28.

### 135. DISCREPANCY-UNT-1969-70-007-SCORE

- Category: discrepancy
- Matchup: arizona vs north-texas
- Date: 1969-12-18
- Field: score
- Source value: `88-98`
- Canonical value: `83-98`
- Evidence: arizona 1969-12-18: 83-98
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of score for the proposed same game: target 88-98 versus existing reciprocal 83-98. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page 54: Dec. 18 -- Arizona_..............................................W.....98-88. Reciprocal: arizona 1969-12-18: 83-98.

### 136. DISCREPANCY-UNT-1969-70-013-SITE_TYPE

- Category: discrepancy
- Matchup: north-texas vs saint-louis
- Date: 1970-01-10
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: saint-louis 1970-01-10: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: UNT literal @ Saint Louis and current SLU official opponent history both place Jan 10 1970 67–62 at SLU home in St. Louis; frozen SLU row incorrectly A. No exact arena established by these sources. https://slubillikens.com/sports/mens-basketball/opponent-history/university-of-north-texas/668 Target accepted source page 54: Jan. 10 -- @ Saint Louis *..........................................W......67-62. Reciprocal: saint-louis 1970-01-10: TEAM_A_HOME.

### 137. DISCREPANCY-UNT-1972-73-024-SITE_TYPE

- Category: discrepancy
- Matchup: creighton vs north-texas
- Date: 1973-03-02
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: creighton 1973-03-02: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `KEEP_CANONICAL`
- Basis: Contemporaneous North Texas Daily March 2 1973 p.4 explicitly identifies that night's Creighton game as final home game in the Pit; Creighton reciprocal guide says at North Texas with attendance 4250. The UNT almanac @ is contradicted by its own contemporary paper. Exact existing 1950 Men's Gym registry relationship; retain literal source claim. https://texashistory.unt.edu/ark:/67531/metapth760344/m1/4/ Target accepted source page 54: Mar. 2 -- @ Creighton *............................................W...... 72-69. Reciprocal: creighton 1973-03-02: TEAM_B_HOME.

### 138. DISCREPANCY-UNT-1973-74-016-SITE_TYPE

- Category: discrepancy
- Matchup: north-texas vs saint-louis
- Date: 1974-01-26
- Field: site_type
- Source value: `TEAM_B_HOME`
- Canonical value: `TEAM_A_HOME`
- Evidence: saint-louis 1974-01-26: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Recommend target OPPONENT_HOME, preserving both original institutional assertions and unchanged 88-89 result. Contemporary North Texas Daily Jan 23 1974 p5 explicitly reports North Texas will travel to St. Louis Saturday (Jan 26): https://texashistory.unt.edu/ark:/67531/metapth723490/m1/5/ . Game-specific Sports Reference schedule lists away at Saint Louis, Kiel Auditorium: https://www.sports-reference.com/cbb/schools/north-texas/men/1974-schedule.html . Saint Louis accepted venue register identifies Kiel Auditorium VEN-000500, St. Louis MO, as principal home in this era. SLU frozen A and current official series Away Denton remain contrary evidence https://slubillikens.com/sports/mens-basketball/opponent-history/university-of-north-texas/668 . Contemporary travel report plus frozen UNT away and game-specific venue support outweigh retrospective contradiction. Not owner approved; no source patch.

### 139. DISCREPANCY-UNT-1974-75-026-SCORE

- Category: discrepancy
- Matchup: louisville vs north-texas
- Date: 1975-03-01
- Field: score
- Source value: `92-83`
- Canonical value: `92-73`
- Evidence: louisville 1975-03-01: 92-73
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of score for the proposed same game: target 92-83 versus existing reciprocal 92-73. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page LOUISVILLE_GAME_CENTER_1975_03_01: Louisville 92, North Texas State 83; March 1 1975. Reciprocal: louisville 1975-03-01: 92-73.

### 140. DISCREPANCY-UNT-1975-76-007-GAME_DATE

- Category: discrepancy
- Matchup: north-texas vs utah-state
- Dates: source 1975-12-27; canonical 1975-12-28
- Field: game_date
- Source value: `1975-12-27`
- Canonical value: `1975-12-28`
- Evidence: utah-state 1975-12-28: 1975-12-28
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of game_date for the proposed same game: target 1975-12-27 versus existing reciprocal 1975-12-28. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page 55: Dec. 27 -- Utah State #............................................ L.....87-105. Reciprocal: utah-state 1975-12-28: 1975-12-28.

### 141. DISCREPANCY-UNT-1976-77-002-SITE_TYPE

- Category: discrepancy
- Matchup: north-texas vs saint-louis
- Date: 1976-12-03
- Field: site_type
- Source value: `NEUTRAL`
- Canonical value: `TEAM_A_HOME`
- Evidence: saint-louis 1976-12-03: TEAM_A_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Previously owner-approved frozen Show Me Classic neutral Hearnes Center Columbia MO assignment; SLU current official series independently confirms same date, neutral Columbia Hearnes Center and 60–62 SLU loss. Preserve old SLU away assertion. https://slubillikens.com/sports/mens-basketball/opponent-history/university-of-north-texas/668 Target accepted source page 55: Dec. 3 -- Saint Louis #............................................. W.....62-60. Reciprocal: saint-louis 1976-12-03: TEAM_A_HOME.

### 142. DISCREPANCY-UNT-1976-77-005-SCORE

- Category: discrepancy
- Matchup: baylor vs north-texas
- Date: 1976-12-08
- Field: score
- Source value: `83-97`
- Canonical value: `83-96`
- Evidence: baylor 1976-12-08: 83-96
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of score for the proposed same game: target 83-97 versus existing reciprocal 83-96. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page 55: Dec. 8 -- Baylor...................................................W.....97-83. Reciprocal: baylor 1976-12-08: 83-96.

### 143. DISCREPANCY-UNT-1977-78-006-SCORE

- Category: discrepancy
- Matchup: north-texas vs tcu
- Date: 1977-12-10
- Field: score
- Source value: `74-46`
- Canonical value: `73-46`
- Evidence: tcu 1977-12-10: 73-46
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of score for the proposed same game: target 74-46 versus existing reciprocal 73-46. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page 55: Dec. 10 -- TCU..................................................W...... 74-46. Reciprocal: tcu 1977-12-10: 73-46.

### 144. DISCREPANCY-UNT-1977-78-006-SITE_TYPE

- Category: discrepancy
- Matchup: north-texas vs tcu
- Date: 1977-12-10
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: tcu 1977-12-10: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: UNT frozen home UNT Coliseum, 74–46; TCU frozen guide and current series Fort Worth home 46–73 loss. Exact same date and outcome. Recommend canonical retention under review, conflicting home assignment remains disclosed. https://gofrogs.com/sports/mbball/opponent-history/north-texas/44 Target accepted source page 55: Dec. 10 -- TCU..................................................W...... 74-46. Reciprocal: tcu 1977-12-10: TEAM_B_HOME.

### 145. DISCREPANCY-UNT-1977-78-008-SCORE

- Category: discrepancy
- Matchup: north-texas vs rice
- Date: 1977-12-16
- Field: score
- Source value: `80-66`
- Canonical value: `88-66`
- Evidence: rice 1977-12-16: 88-66
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of score for the proposed same game: target 80-66 versus existing reciprocal 88-66. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page 55: Dec. 16 -- Rice %__ ...............................................W....... 80-66. Reciprocal: rice 1977-12-16: 88-66.

### 146. DISCREPANCY-UNT-1979-80-010-GAME_DATE

- Category: discrepancy
- Matchup: north-texas vs wyoming
- Dates: source 1979-12-28; canonical 1979-12-29
- Field: game_date
- Source value: `1979-12-28`
- Canonical value: `1979-12-29`
- Evidence: wyoming 1979-12-29: 1979-12-29
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of game_date for the proposed same game: target 1979-12-28 versus existing reciprocal 1979-12-29. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page 55: Dec. 28 -- Wyoming #.............................................. L.......59-79. Reciprocal: wyoming 1979-12-29: 1979-12-29.

### 147. DISCREPANCY-UNT-1980-81-011-GAME_DATE

- Category: discrepancy
- Matchup: north-texas vs oklahoma-state
- Dates: source 1980-12-27; canonical 1980-12-28
- Field: game_date
- Source value: `1980-12-27`
- Canonical value: `1980-12-28`
- Evidence: oklahoma-state 1980-12-28: 1980-12-28
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of game_date for the proposed same game: target 1980-12-27 versus existing reciprocal 1980-12-28. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page 55: Dec. 27 -- Oklahoma State #................................... L.......85-93. Reciprocal: oklahoma-state 1980-12-28: 1980-12-28.

### 148. DISCREPANCY-UNT-1985-86-005-SITE_TYPE

- Category: discrepancy
- Matchup: north-texas vs tcu
- Date: 1985-12-10
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: tcu 1985-12-10: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: UNT frozen home UNT Coliseum 56–55; TCU frozen guide and current series Fort Worth home 55–56 loss. Same exact date and score, incompatible site claims; retain canonical under review. https://gofrogs.com/sports/mbball/opponent-history/north-texas/44 Target accepted source page 56: Dec. 10 -- TCU....................................................W.....56-55. Reciprocal: tcu 1985-12-10: TEAM_B_HOME.

### 149. DISCREPANCY-UNT-1993-94-002-SCORE

- Category: discrepancy
- Matchup: colorado vs north-texas
- Date: 1993-11-29
- Field: score
- Source value: `76-68`
- Canonical value: `76-58`
- Evidence: colorado 1993-11-29: 76-58
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of score for the proposed same game: target 76-68 versus existing reciprocal 76-58. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page 58: Nov. 29 -- @ Colorado..............................................L.......68-76. Reciprocal: colorado 1993-11-29: 76-58.

### 150. IDENTITY-UNT-1997-98-020

- Category: identity
- Matchup: north-texas vs boise-state
- Dates: source 1998-02-07; canonical 1998-02-05;1998-02-14
- Field: game_identity
- Source value: `date=1998-02-07; score=79-83`
- Canonical value: `CBBG-0172575;CBBG-0172577`
- Evidence: CBBG-0172575 1997-1998 1998-02-05 83-79 sources=boise-state; CBBG-0172577 1997-1998 1998-02-14 66-71 sources=boise-state
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0172575`
- Basis: Exact reciprocal 79–83 UNT away loss; Boise Feb 5 vs UNT Feb 7. Feb 14 counterpart already fixed exact 71–66 win. Frozen target evidence: Feb. 7 -- @ Boise State +...........................................L.......79-83 (almanac page 58). Reciprocal candidate evidence: CBBG-0172575 1997-1998 1998-02-05 83-79 sources=boise-state; CBBG-0172577 1997-1998 1998-02-14 66-71 sources=boise-state

### 151. CONDITIONAL-DISCREPANCY-UNT-1997-98-020-CBBG-0172575-GAME_DATE

- Category: discrepancy
- Matchup: boise-state vs north-texas
- Dates: source 1998-02-07; canonical 1998-02-05
- Field: game_date
- Source value: `1998-02-07`
- Canonical value: `1998-02-05`
- Evidence: boise-state 1998-02-05: 1998-02-05
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of game_date for the proposed same game: target 1998-02-07 versus existing reciprocal 1998-02-05. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page 58: Feb. 7 -- @ Boise State +...........................................L.......79-83. Reciprocal: boise-state 1998-02-05: 1998-02-05.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0172575`

### 152. CONDITIONAL-DISCREPANCY-UNT-1997-98-020-CBBG-0172577-GAME_DATE

- Category: conditional_discrepancy
- Matchup: boise-state vs north-texas
- Dates: source 1998-02-07; canonical 1998-02-14
- Field: game_date
- Source value: `1998-02-07`
- Canonical value: `1998-02-14`
- Evidence: boise-state 1998-02-14: 1998-02-14
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0172575
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0172577`

### 153. CONDITIONAL-DISCREPANCY-UNT-1997-98-020-CBBG-0172577-SCORE

- Category: conditional_discrepancy
- Matchup: boise-state vs north-texas
- Dates: source 1998-02-07; canonical 1998-02-14
- Field: score
- Source value: `83-79`
- Canonical value: `66-71`
- Evidence: boise-state 1998-02-14: 66-71
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0172575
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0172577`

### 154. CONDITIONAL-DISCREPANCY-UNT-1997-98-020-CBBG-0172577-SITE_TYPE

- Category: conditional_discrepancy
- Matchup: boise-state vs north-texas
- Dates: source 1998-02-07; canonical 1998-02-14
- Field: site_type
- Source value: `TEAM_A_HOME`
- Canonical value: `TEAM_B_HOME`
- Evidence: boise-state 1998-02-14: TEAM_B_HOME
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0172575
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0172577`

### 155. CONDITIONAL-DISCREPANCY-UNT-1997-98-020-CBBG-0172577-RESULT_WINNER_TEAM_KEY

- Category: conditional_discrepancy
- Matchup: boise-state vs north-texas
- Dates: source 1998-02-07; canonical 1998-02-14
- Field: result_winner_team_key
- Source value: `boise-state`
- Canonical value: `north-texas`
- Evidence: boise-state 1998-02-14: north-texas
- Recommended: `KEEP_CANONICAL`
- Decision: `NOT_APPLICABLE`
- Basis: Not applicable because the sealed identity decision was MATCH_CANONICAL:CBBG-0172575
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0172577`

### 156. IDENTITY-UNT-2000-01-008

- Category: identity
- Matchup: north-texas vs alabama
- Dates: source 2000-12-16; canonical 2000-12-19
- Field: game_identity
- Source value: `date=2000-12-16; score=55-94`
- Canonical value: `CBBG-0029246`
- Evidence: CBBG-0029246 2000-2001 2000-12-19 94-55 sources=alabama
- Recommended: `REVIEW_REQUIRED`
- Decision: `MATCH_CANONICAL:CBBG-0029246`
- Basis: Same game, December 16 2000, neutral Coors Classic, Mobile AL, 55–94 UNT loss. Preserve conflicting Dec 19/San Juan original reciprocal assertion; inspect dependent canonical location/venue fields. https://rolltide.com/news/2008/12/6/Men_s_Basketball_Plays_Louisiana_in_Sunday_Matinee Frozen target evidence: Dec. 16 -- vs. Alabama %........................................L........55-94 (almanac page 59). Reciprocal candidate evidence: CBBG-0029246 2000-2001 2000-12-19 94-55 sources=alabama

### 157. CONDITIONAL-DISCREPANCY-UNT-2000-01-008-CBBG-0029246-GAME_DATE

- Category: discrepancy
- Matchup: alabama vs north-texas
- Dates: source 2000-12-16; canonical 2000-12-19
- Field: game_date
- Source value: `2000-12-16`
- Canonical value: `2000-12-19`
- Evidence: alabama 2000-12-19: 2000-12-19
- Recommended: `KEEP_CANONICAL`
- Decision: `USE_SOURCE`
- Basis: Owner-accepted frozen Mitchell Center neutral Mobile event and Alabama Athletics 2008 notes explicitly confirm Dec 16 2000, 94–55 Alabama win, Coors Classic Mobile; current canonical Dec 19 San Juan is contradicted. Exact existing venue ID from frozen relationship, preserve literal reciprocal date/site. https://rolltide.com/news/2008/12/6/Men_s_Basketball_Plays_Louisiana_in_Sunday_Matinee Target accepted source page 59: Dec. 16 -- vs. Alabama %........................................L........55-94. Reciprocal: alabama 2000-12-19: 2000-12-19.
- Applies if identity decision: `MATCH_CANONICAL:CBBG-0029246`

### 158. DISCREPANCY-UNT-2013-14-029-GAME_DATE

- Category: discrepancy
- Matchup: north-texas vs utep
- Dates: source 2014-03-03; canonical 2014-03-02
- Field: game_date
- Source value: `2014-03-03`
- Canonical value: `2014-03-02`
- Evidence: utep 2014-03-02: 2014-03-02
- Recommended: `KEEP_CANONICAL`
- Decision: `LEAVE_UNRESOLVED`
- Basis: Competing frozen institutional accounts of game_date for the proposed same game: target 2014-03-03 versus existing reciprocal 2014-03-02. Neither literal account alone settles the conflict; retain existing canonical value provisionally with explicit under-review status and both literal assertions. Do not normalize source or infer a replacement. Target accepted source page 61: Mar. 3 -- UTEP *................................................ L........54-74. Reciprocal: utep 2014-03-02: 2014-03-02.

### 159. ACCOMPLISHMENTS-NORTH-TEXAS

- Category: accomplishments
- Matchup: north-texas
- Date: [unknown]
- Field: program_accomplishments
- Source value: `{"best_finish_key":"ROUND_OF_32","best_finish_year":"2021","conference_regular_season_championships":"5","conference_tournament_championships":"4","final_four_appearances":"0","national_championships":"0","ncaa_tournament_appearances":"4"}`
- Canonical value: `{"best_finish_key":"ROUND_OF_32","best_finish_year":2021,"final_four_appearances":0,"national_championships":0,"ncaa_tournament_appearances":4}`
- Evidence: Canonical NCAA fields match; conference titles still require authoritative source verification.
- Recommended: `VERIFY_REFERENCE_VALUES`
- Decision: `VERIFY_REFERENCE_VALUES`
- Basis: Top-level scope 1957-58+; official UNT championships list top-level regular season 1987-88, 1988-89, 2009-10, 2019-20, 2021-22 (5); tournament 1987-88, 2006-07, 2009-10, 2020-21 (4). Earlier 12 conference titles remain institutional history outside top-level accomplishment totals. NCAA trips 1988, 2007, 2010, 2021; first NCAA victory vs Purdue 2021 and second-round exit, no Final Four or NCAA title. NIT and CBI not NCAA championship. https://meangreensports.com/sports/2018/7/6/trads-conference-Championships-html | https://meangreensports.com/news/2021/3/14/mens-basketball-ncaa-tournament-first-round | https://meangreensports.com/news/2021/7/15/mens-basketball-mbb-draw-kansas-in-espn-events-invitational. Verify against permanent derived totals.

### 160. PUBLICATION-NORTH-TEXAS

- Category: publication
- Matchup: north-texas
- Date: [unknown]
- Field: public_page_enabled
- Source value: `No`
- Canonical value: `Yes`
- Evidence: 2,738 publication-eligible source rows; 1,968 top-level source rows; 26 identity reviews; 36 definite and 96 conditional discrepancies.
- Recommended: `ENABLE_PUBLIC_PAGE`
- Decision: `ENABLE_PUBLIC_PAGE`
- Basis: Recommend complete-institutional publication of all 2738 accepted source games, 1968 top-level classification rows, only after both explicit owner gates, sealed apply, exact Preview and independent Production proof. Retain literal assertions and unresolved conflicts; no actual release authority.
