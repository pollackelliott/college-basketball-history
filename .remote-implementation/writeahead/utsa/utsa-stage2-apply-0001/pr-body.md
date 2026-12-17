## Summary

- onboards `utsa` through the permanent sealed-plan workflow
- preserves 1,337 source rows (0 pre-cutoff)
- matches 304 existing games and creates 1,031
- applies 2 owner-approved identity decisions
- records 15 dated discrepancy decisions
- approved plan `262e6d68785090e6913561da64cda756a5a9ee9586530275bf2c6e52ba097c3b`
- discrepancy dispositions: KEEP_CANONICAL=5, NORMALIZE_SOURCE_TO_CANONICAL=1, USE_SOURCE=9

## Validation

- repository validation — PASS
- target package no-op — PASS
- implementation site completeness — PASS
- accomplishment cross-check — PASS
- deterministic site build — PASS
- unit tests — PASS
- changed-file whitespace check — PASS

## Sealed apply boundary

The paths below are the transactional sealed-plan mutation boundary. The full PR diff also includes committed Phase 0 package/reference changes already present on the onboarding branch.

- `data/canonical/games.csv`
- `data/evidence/game-assertions-0002.csv`
- `data/reconciliation/discrepancies.csv`
- `data/reconciliation/onboarding-decisions/utsa-262e6d687850.json`
- `data/reference/program-accomplishments.csv`
- `data/reference/programs.csv`
- `schools/utsa/source-games.csv`
- `site/data/manifest.json`
- `site/data/primary-home-history.json`
- `site/data/programs.json`
- `site/data/teams/alabama.json`
- `site/data/teams/arizona-state.json`
- `site/data/teams/arizona.json`
- `site/data/teams/arkansas.json`
- `site/data/teams/baylor.json`
- `site/data/teams/byu.json`
- `site/data/teams/clemson.json`
- `site/data/teams/colorado-state.json`
- `site/data/teams/colorado.json`
- `site/data/teams/creighton.json`
- `site/data/teams/depaul.json`
- `site/data/teams/fairleigh-dickinson.json`
- `site/data/teams/fresno-state.json`
- `site/data/teams/gonzaga.json`
- `site/data/teams/grand-canyon.json`
- `site/data/teams/houston.json`
- `site/data/teams/illinois.json`
- `site/data/teams/iowa.json`
- `site/data/teams/kansas-state.json`
- `site/data/teams/kansas.json`
- `site/data/teams/la-salle.json`
- `site/data/teams/loyola-chicago.json`
- `site/data/teams/marquette.json`
- `site/data/teams/minnesota.json`
- `site/data/teams/mississippi-state.json`
- `site/data/teams/missouri.json`
- `site/data/teams/nebraska.json`
- `site/data/teams/new-mexico.json`
- `site/data/teams/north-texas.json`
- `site/data/teams/ohio-state.json`
- `site/data/teams/oklahoma-state.json`
- `site/data/teams/oklahoma.json`
- `site/data/teams/oregon-state.json`
- `site/data/teams/oregon.json`
- `site/data/teams/rice.json`
- `site/data/teams/san-jose-state.json`
- `site/data/teams/smu.json`
- `site/data/teams/st-bonaventure.json`
- `site/data/teams/stanford.json`
- `site/data/teams/syracuse.json`
- `site/data/teams/tcu.json`
- `site/data/teams/texas-a-m.json`
- `site/data/teams/texas-state.json`
- `site/data/teams/texas-tech.json`
- `site/data/teams/texas.json`
- `site/data/teams/uconn.json`
- `site/data/teams/usc.json`
- `site/data/teams/utah-state.json`
- `site/data/teams/utah.json`
- `site/data/teams/utep.json`
- `site/data/teams/utsa.json`
- `site/data/teams/villanova.json`
- `site/data/teams/washington-state.json`
