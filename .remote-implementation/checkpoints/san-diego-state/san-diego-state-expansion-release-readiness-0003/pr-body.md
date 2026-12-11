## Summary

- onboards `san-diego-state` through the permanent sealed-plan workflow
- preserves 2,795 source rows (0 pre-cutoff)
- matches 1,811 existing games and creates 981
- applies 3 owner-approved identity decisions
- records 20 dated discrepancy decisions
- approved plan `97a133ac07c47a3d00d25a575df9570ad1bea8bea9cfef741c5048145499630a`
- discrepancy dispositions: KEEP_CANONICAL=3, LEAVE_UNRESOLVED=7, USE_SOURCE=10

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
- `data/reconciliation/onboarding-decisions/san-diego-state-97a133ac07c4.json`
- `site/data/manifest.json`
- `site/data/primary-home-history.json`
- `site/data/programs.json`
- `site/data/teams/arizona-state.json`
- `site/data/teams/arizona.json`
- `site/data/teams/byu.json`
- `site/data/teams/california.json`
- `site/data/teams/colorado-state.json`
- `site/data/teams/iowa-state.json`
- `site/data/teams/minnesota.json`
- `site/data/teams/nevada.json`
- `site/data/teams/san-diego-state.json`
- `site/data/teams/san-jose-state.json`
- `site/data/teams/stanford.json`
- `site/data/teams/uc-davis.json`
- `site/data/teams/ucla.json`
- `site/data/teams/unlv.json`
- `site/data/teams/usc.json`
- `site/data/teams/utep.json`
