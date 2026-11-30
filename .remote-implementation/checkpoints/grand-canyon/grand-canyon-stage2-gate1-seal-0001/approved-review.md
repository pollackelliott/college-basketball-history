# grand-canyon onboarding review

Generated: 2026-11-30T00:25:58.054289+00:00
Input fingerprint: `90a44a0b36ad334732851a85dac700a4cdb75c6d8bc4bf7f6bf13397e07305f1`
Approved plan: `6e9dba73a67a620416afec43de891cb252353caf4be3f52abd5543e09336e14b`

## Preflight summary

- Source rows: 2,147
- Publication-eligible rows: 2,147
- Top-level rows: 417
- Publication-excluded researched rows: 0
- Existing matches: 111
- New canonical games: 2,036
- Identity reviews: 0
- Safe enrichment fields: 188
- Discrepancies: 0
- Conditional discrepancies: 0
- Canonical-only site reviews: 0
- Affected existing public programs: alabama, arizona, arizona-state, boise-state, chicago-state, colorado, colorado-state, duke, fordham, fresno-state, georgia, gonzaga, hawai-i, houston, illinois, indiana, iowa, kansas-state, kentucky, la-salle, louisville, maryland, nevada, oklahoma-state, penn-state, saint-louis, san-diego-state, seton-hall, south-carolina, st-john-s, stanford, texas, uc-davis, unlv, usc, utah, utah-state, west-virginia, wyoming

## Blockers

- None.

## Warnings

- None.

## Non-substantive site-gap provenance

- None.

## Owner decisions

### 1. ACCOMPLISHMENTS-GRAND-CANYON

- Category: accomplishments
- Matchup: grand-canyon
- Date: [unknown]
- Field: program_accomplishments
- Source value: `{"best_finish_key":"ROUND_OF_32","best_finish_year":"2024","conference_regular_season_championships":"2","conference_tournament_championships":"4","final_four_appearances":"0","national_championships":"0","ncaa_tournament_appearances":"4"}`
- Canonical value: `{"best_finish_key":"ROUND_OF_32","best_finish_year":2024,"final_four_appearances":0,"national_championships":0,"ncaa_tournament_appearances":4}`
- Evidence: Canonical NCAA fields match; conference titles still require authoritative source verification.
- Recommended: `VERIFY_REFERENCE_VALUES`
- Decision: `VERIFY_REFERENCE_VALUES`
- Basis: VERIFY_REFERENCE_VALUES. Grand Canyon University Athletics official Division I championships ledger identifies exactly 2 WAC regular-season men's basketball titles (2020-21, 2023-24) and 4 WAC tournament titles (2021, 2023, 2024, 2025): https://gculopes.com/sports/2019/6/26/championships . The institutional men's basketball history documents 4 NCAA Division I tournament appearances (2021, 2023, 2024, 2025), 1949-50 program inception, and separately lists three NAIA national titles (1975, 1978, 1988): https://gculopes.com/sports/2013/10/29/MBB_1029132527 . The official NCAA Tournament record and 2024 second-round recap identify 2024 Round of 32 as the program's NCAA D-I best finish: https://gculopes.com/sports/2023/8/5/mens-basketball-game-records-ncaat ; https://gculopes.com/news/2024/3/24/mens-basketball-ncaa-tournament-2nd-round-recap-alabama-grand-canyon . Existing reference values already match the authoritative 2 regular-season, 4 tournament, 4 NCAA appearances, 0 NCAA D-I Final Fours, 0 NCAA D-I national titles, ROUND_OF_32 in 2024; the current planner's canonical NCAA derivation agrees. Three NAIA national championships remain distinct from the NCAA D-I national-championship field. No reference value patch and no historical game mutation.

### 2. PUBLICATION-GRAND-CANYON

- Category: publication
- Matchup: grand-canyon
- Date: [unknown]
- Field: public_page_enabled
- Source value: `No`
- Canonical value: `Yes`
- Evidence: 2,147 publication-eligible source rows; 417 top-level source rows; 0 identity reviews; 0 definite and 0 conditional discrepancies.
- Recommended: `ENABLE_PUBLIC_PAGE`
- Decision: `ENABLE_PUBLIC_PAGE`
- Basis: Recommend ENABLE_PUBLIC_PAGE for Grand Canyon only when the owner expressly approves this exact two-decision packet and it passes the ordinary pre-seal rehearsal, cryptographic seal, transactional apply, exact Preview approval, merge and Production-proof gates. The independently fresh-verified census grand-canyon-stage2-census-0003 finds 2,147 institutionally researched publication-eligible competitive games (417 top-level classified; complete inception 1949-50 through 2025-26), 111 existing canonical matches, 2,036 new canonical games, zero identity review, zero definite/conditional discrepancy, zero site patch review, zero blockers and zero warnings. No opponent/H-A-N/venue/historical facts are changed by this recommendation; publication remains disabled until the authorized sealed transaction and release.
