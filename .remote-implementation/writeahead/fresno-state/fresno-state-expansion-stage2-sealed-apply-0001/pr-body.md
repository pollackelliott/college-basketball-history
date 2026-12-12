## Summary

- onboards `fresno-state` through the permanent sealed-plan workflow
- preserves 2,713 source rows (0 pre-cutoff)
- matches 1,965 existing games and creates 725
- applies 23 owner-approved identity decisions
- records 70 dated discrepancy decisions
- approved plan `952be10d291ee4ca5d8a9829bc70a623db704cb062a3acaa12b13383ea59505c`
- discrepancy dispositions: KEEP_CANONICAL=4, LEAVE_UNRESOLVED=57, USE_SOURCE=9

## Validation

- repository validation — PASS
- target package no-op — PASS
- All-History expansion site nonregression — PASS; inherited full-gate failures remain reported
- accomplishment cross-check — PASS
- deterministic site build — PASS
- unit tests — PASS
- changed-file whitespace check — PASS

## Sealed apply boundary

The paths below are the transactional sealed-plan mutation boundary. The full PR diff also includes committed Phase 0 package/reference changes already present on the onboarding branch.

- `data/canonical/games.csv`
- `data/evidence/game-assertions-0002.csv`
- `data/reconciliation/discrepancies.csv`
- `data/reconciliation/onboarding-decisions/fresno-state-952be10d291e.json`
- `site/data/manifest.json`
- `site/data/primary-home-history.json`
- `site/data/programs.json`
- `site/data/teams/arizona-state.json`
- `site/data/teams/california.json`
- `site/data/teams/colorado-state.json`
- `site/data/teams/fresno-state.json`
- `site/data/teams/nevada.json`
- `site/data/teams/new-mexico.json`
- `site/data/teams/oregon-state.json`
- `site/data/teams/san-diego-state.json`
- `site/data/teams/san-jose-state.json`
- `site/data/teams/stanford.json`
- `site/data/teams/uc-davis.json`
- `site/data/teams/ucla.json`
- `site/data/teams/unlv.json`
- `site/data/teams/usc.json`
