## Summary

- onboards `gonzaga` through the permanent sealed-plan workflow
- preserves 2,621 source rows (0 pre-cutoff)
- matches 2,212 existing games and creates 408
- applies 1 owner-approved identity decisions
- records 1 dated discrepancy decisions
- approved plan `e714af05dfc7fecf183c69b76d9adfd7122e879e6d9d653abae69a07fa8aa1f5`
- discrepancy dispositions: KEEP_CANONICAL=1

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
- `data/reconciliation/onboarding-decisions/gonzaga-e714af05dfc7.json`
- `data/reference/historical-season-accounting.csv`
- `data/reference/historical-season-coverage.csv`
- `site/data/manifest.json`
- `site/data/primary-home-history.json`
- `site/data/programs.json`
- `site/data/teams/byu.json`
- `site/data/teams/colorado-state.json`
- `site/data/teams/fresno-state.json`
- `site/data/teams/gonzaga.json`
- `site/data/teams/missouri.json`
- `site/data/teams/oregon-state.json`
- `site/data/teams/oregon.json`
- `site/data/teams/syracuse.json`
- `site/data/teams/usc.json`
- `site/data/teams/utah.json`
- `site/data/teams/washington-state.json`
- `site/data/teams/washington.json`
- `site/data/teams/west-virginia.json`
