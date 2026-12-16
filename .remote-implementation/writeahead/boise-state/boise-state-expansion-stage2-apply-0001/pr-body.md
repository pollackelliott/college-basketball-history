## Summary

- onboards `boise-state` through the permanent sealed-plan workflow
- preserves 1,924 source rows (0 pre-cutoff)
- matches 1,671 existing games and creates 253
- applies 0 owner-approved identity decisions
- records 1 dated discrepancy decisions
- approved plan `2bea16b2e43b16bd4196b5c6401473c89874866d2c6d8102ebd2a29f63641272`
- discrepancy dispositions: LEAVE_UNRESOLVED=1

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
- `data/reconciliation/onboarding-decisions/boise-state-2bea16b2e43b.json`
- `data/reference/historical-season-coverage.csv`
- `site/data/manifest.json`
- `site/data/primary-home-history.json`
- `site/data/programs.json`
- `site/data/teams/boise-state.json`
- `site/data/teams/gonzaga.json`
