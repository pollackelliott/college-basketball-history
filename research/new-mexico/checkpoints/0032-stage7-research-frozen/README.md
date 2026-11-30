# New Mexico -- Stage 7 RESEARCH_FROZEN

**Research: COMPLETE.** This is the final ordinary complete-institutional New Mexico Research Freeze, not an Implementation release. No protected-main basketball state is mutated.

- Immutable research base: `242370fc551fd749c157c74d92917ddfafbe40e0`
- Verified protected main at freeze: `9cffca5cc3d0ca14c6fd202197acd21f16870fff`
- Accepted authoritative Research parent (Stage 6 PASS): `7d533df124958836419d6a9a7345280bc3ca6521`
- Six-file frozen ZIP SHA-256: `72392219e7adb8298dd79787040d2a266826f3dee9be124a499b63a1b582510f`
- ZIP size: 1,000,402 bytes

## Recover the exact frozen ZIP

From this checkpoint directory, run:

```sh
cat package-parts/new-mexico-stage6-six-file.zip.xz.part* | xz -dc > new-mexico-research-frozen-six-files.zip
sha256sum new-mexico-research-frozen-six-files.zip
unzip -l new-mexico-research-frozen-six-files.zip
```

Expected original SHA-256: `72392219e7adb8298dd79787040d2a266826f3dee9be124a499b63a1b582510f`. The archive contains exactly six flat files: `source-games.csv`, `opponents.csv`, `venues.csv`, `conferences.csv`, `notes.md`, `source-notes.md`. Every part is bound to Git blob and SHA-256 hashes in `package-transport.json`, and the exact archive bytes are identical to accepted Stage 6. No post-audit historical reconstruction took place.

## Scope authority

Program inception: **1899-00**; complete ordinary institutional publication universe: **INCEPTION_THROUGH_PRESENT**. The accepted top-level/D-I-equivalent scope is **INCEPTION+**, explicitly **SUPERSEDING** the protected-main baseline `1950-51+` under the owner ruling of November 28, 2026. The immutable institutional-scope capsule and `source-notes.md` both preserve the owner-ruling provenance. Do not treat the stale reference baseline as a reason to clip the Research game universe; reconcile the already accepted scope in serialized Implementation under current policy.

## Frozen facts

- Competitive games: **2,891**, on-court record **1,667-1,224**.
- Opponent labels: **986**; local physical-venue rows: **61**; conference chronology intervals: **5**.
- Site classifications: SOURCE_PROGRAM_HOME 1,605 / OPPONENT_HOME 1,082 / NEUTRAL 202 / UNKNOWN 2.
- H/A/N UNKNOWN 2: both 1919-20 Arizona games with irreconcilable first-party evidence.
- Original genuinely missing exact date and score: one 1933-34 Belen Merchants game.
- Early HOME physical-venue researched unknown: 113, with zero missing HOME locality and zero chronology conflicts.
- Historical regular-season neutral exact-building blank: 39, of which five also lack researched city/state; modern regular-season neutral exact-building blank: zero.
- NCAA venue gaps: zero; 27 NCAA games reviewed; 25 standardized rounds and 2 historically correct blank third-place round labels.
- NON_D1 owner sanity scan: 93 identities / 373 games, approved; Stage 6 adversarial self-challenge: PASS.
- All 154 material site gaps researched/accounted, zero unaccounted gaps, zero current-program opponent key splits or physical venue ambiguity.

## Gate and handoff

A fresh permanent `research-check` under the frozen main SHA returned PASS. Authoritative Stage 6 QA and parent-semantic checks are included unchanged. The immutable Research Freeze ZIP can be recovered without owner uploads, tools-specific guesswork, or historical reconsideration.

**RESEARCH_FROZEN: YES**

**CURRENT-MAIN REBASE REQUIRED BEFORE TRACKED PHASE 0: YES**

**Implementation is not authorized here.** Control Center inventory/holster admission and later one-active-lane Implementation authorization remain separate decisions.
