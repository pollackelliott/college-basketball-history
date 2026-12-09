# Implementation Gate 1 Authority Boundary

- **Status:** Controlling serialized-Implementation policy
- **Applies to:** every school after `RESEARCH_FROZEN` / `INTEGRATION_FROZEN` and before Owner Gate 1
- **Approved:** 2026-09-23 after the Stanford / Washington State Implementation retrospective
- **Purpose:** keep pre-Gate cleanup deterministic without allowing Implementation to become a second Research/adjudication pass

## 1. Governing principle

> **Pre-Gate Implementation may correct representation. It may investigate history and recommend corrections, but it may not adjudicate newly disputed historical meaning merely because the agent believes it has found the better answer.**

The objective of pre-Gate work is a **mature decision packet**, not the smallest possible decision packet.

A large Gate 1 universe is not a process failure. The collaborator should research and compress it into supported recommendations rather than rewrite frozen history until decisions disappear.

## 2. Historical meaning versus integration representation

After Research freezes, distinguish two different kinds of change.

### Integration representation — normally valid before Gate 1

These changes preserve an already-settled historical conclusion while reconciling it against current protected main or current project representation. Examples include:

- rebasing provisional Research-time venue IDs to existing/current global venue identities;
- allocating a new global numeric venue ID for a physical identity already settled by Research;
- applying an already-settled shared-reference proposal during current-main rebase;
- correcting stale current-program stable keys when the institutional identity itself is unchanged and current registry authority is unambiguous;
- current project display-name normalization;
- attaching an exact reciprocal/canonical assertion to the correct game when game identity is deterministic **without changing which disputed historical field should control**;
- technical/tooling repairs that do not choose between competing historical assertions.

### Historical meaning — Owner Gate 1 authority

These fields describe what happened in the historical game and may not be silently rewritten after `INTEGRATION_FROZEN` merely because Implementation finds new evidence:

- exact date / season placement;
- team or opponent score;
- winner / played result;
- overtime count;
- H/A/N / canonical site classification;
- physical venue or game geography when the correction changes the accepted historical conclusion rather than only a current-main identity/display mapping;
- game type;
- postseason round;
- game inclusion/identity when competing plausible historical interpretations remain;
- preserved literal source evidence.

When new evidence supports a correction to historical meaning, the normal path is:

```text
challenge -> understand -> recommend -> encode proposed patch -> rehearse -> Owner Gate 1
```

not:

```text
challenge -> understand -> mutate frozen source -> rerun preflight until discrepancy disappears
```

## 3. Integration Freeze semantic guard

`tools/stage_research_portfolio.py` records an ignored semantic snapshot of the staged `source-games.csv` inside:

```text
.onboarding/<school>/integration-freeze.json
```

The snapshot is taken **after** the authorized current-main representation rebase. That makes `INTEGRATION_FROZEN` the comparison baseline.

The guard covers substantive/evidentiary source-game fields, including date, scores, result, overtime, site type, venue/location, event/game type, postseason round, source opponent label, and raw source evidence.

Representation-only opponent key/display normalization is intentionally outside this semantic snapshot.

Authoritative preflight, pre-seal rehearsal, sealing, and sealed apply must fail if protected historical meaning has drifted from the Integration Freeze baseline before Gate 1 authorization.

For explicit inspection:

```bash
python tools/onboarding_hardening.py freeze-drift <school_key>
```

A semantic-drift failure is not permission to update the baseline. Restore the frozen fields and represent the proposed historical correction through Gate 1.

If a future deterministic historical normalization can truly be proven from already-frozen information alone, it must be implemented as a **specific permanent machine rule with tests**. Ad hoc editing plus an assertion that the change is "deterministic" does not bypass the guard.

The repository now has one such explicit permanent exception for **representation-only post-publication micro-corrections**. When `tools/correction_lifecycle.py stage --micro-correction` proves `ONE_GAME_IDENTITY_NORMALIZATION` under `docs/post-publication-correction-lifecycle.md`, including the existing source-scoped in-place canonical/assertion transaction and public-data rebuild, the correction does not enter Gate 1 because the machine proof establishes that no protected historical-semantic field changed. Any failure of that proof returns the correction to this ordinary Gate 1 boundary; owner preference alone cannot classify a correction as micro.

## 4. Pre-Gate execution model

The normal path after Phase 0 is:

1. run authoritative preflight;
2. clear true blockers caused by current-main representation/reference incompatibility;
3. once a blocker-free preflight exists, perform one comprehensive deterministic representation/identity sweep;
4. make at most one coherent deterministic repair batch;
5. rerun authoritative preflight;
6. investigate every material remaining discrepancy enough to provide a recommendation;
7. encode any recommended historical corrections as Gate 1 review patches;
8. rehearse the complete proposed recommendation map;
9. present one consolidated Owner Gate 1 packet.

The first blocker-free preflight is a meaningful milestone. From that point forward, **decision-count reduction is not an optimization target**.

A second fingerprint-changing repair cycle is justified only by a newly discovered technical/current-main representation defect that could not reasonably have been included in the first deterministic sweep. Historical disagreement is not such a reason.

## 5. Gate 1 patch path

The review machinery already supports owner-authorized source and canonical patches.

The compact decision map may now include:

```json
{
  "source_patch_by_decision": {
    "DISCREPANCY-...": {
      "overtime_periods": "1"
    }
  },
  "canonical_patch_by_decision": {
    "DISCREPANCY-...": {
      "overtime_periods": "1"
    }
  },
  "venue_relationship_patch_by_decision": {
    "DISCREPANCY-...": {
      "venue_id": "VEN-000123",
      "venue_key": "existing-global-venue"
    }
  },
  "notes_by_decision": {
    "DISCREPANCY-...": "Evidence basis / explanatory note."
  }
}
```

Use these fields when Implementation discovers a supported historical correction after freeze. Rehearsal proves the exact proposed outcome before owner approval without mutating the tracked frozen package.

A `venue_relationship_patch_by_decision` is narrower than a global venue mutation. It may
add one decision-bound `GAME_SITE` relationship to the target school's `venues.csv` only
when the physical `venue_id` / `venue_key` pair already exists in the protected-main
global venue registry, the paired source patch supplies the exact registered venue name and
matching city/state, and the reviewed source game has an exact date. The sealed transaction
derives the local relationship row from that authenticated global identity and exact game;
the patch cannot create a new global venue, infer H/A/N, reuse an ambiguous name, or mutate
an unrelated relationship. The target `venues.csv` path remains outside the normal sealed
apply allow-list unless the approved plan contains such a nonempty sealed relationship patch.

When an Integration Freeze carries frozen per-game venue-split authority, ordinary
pre-ingest authentication remains byte-exact for the target `venues.csv`. Final
post-reconciliation verification may accept a different target venue-file hash only
for this same sealed relationship capability. The mutation must preserve every frozen
venue byte as an exact prefix and append only the deterministic CSV rows derivable
from the sealed `venue_relationship_patch`, reviewed source site/date/basis, and
existing global venue authority. Final authentication hashes the unchanged prefix
against the Integration Freeze and requires the exact sealed rows as the complete
suffix. Any edited frozen row, missing/malformed sealed row, unrelated extra row,
different venue/date/locality, or unsealed venue drift remains a hard failure.

The sealed transactional apply remains the authority that performs an approved source/canonical historical patch.

When the guarded remote runner is used after an explicit owner approval, `STAGE2_GATE1_FILL` may encode that exact approved map into a filled ignored review only when the request hash-binds the fresh-verified `OWNER_GATE_1_READY` proposal checkpoint, decision universe, recommendation map, approved-plan preview, and owner approval. This fill-only operation does not seal or apply the review and must prove tracked repository mutation remains `NONE`.

After a fresh-verified remote fill, `STAGE2_PRESEAL_REHEARSAL` may run the permanent disposable `rehearse-review` suite against that exact filled review. It is technical verification only: `READY_TO_SEAL` does not itself create a cryptographic seal or apply any approved historical mutation.

After a fresh-verified `READY_TO_SEAL` result, guarded remote `STAGE2_GATE1_SEAL` may create the cryptographic Gate 1 seal. It must re-run the permanent pre-seal suite on current protected-main runtime before invoking the unchanged permanent `onboard_school.py --approve` path, preserve the exact final `approved_plan_hash`, and independently reconstruct that seal from the exact filled review plus the seal's own approval timestamp. Sealing creates authority only; sealed apply remains the separate mutation boundary.

After a fresh-verified remote seal, guarded remote `STAGE2_SEALED_APPLY` may cross that mutation boundary only with the exact sealed `approved_plan_hash`. It must reauthenticate the full seal chain, replay current-main technical readiness, acquire the serialized mutation lock, run the unchanged permanent transactional `--apply`, persist write-ahead before publication, publish one exact prepared successor through expected-predecessor CAS, and fresh-replay the apply to reproduce the published Git tree. No new historical authority is created by apply; the seal is the sole historical authority.

### Read-only recommendation packet preparation

Use `tools/gate1_packet_preparation.py --control-repo <checkout> --control-commit <exact-sha>`
to prepare a complete game-linked research worklist from the current independently
verified blocker-free Stage 2 census. The tool authenticates the checkpoint and
verification, exact artifact hashes, plan/review decision population, decision
universe, and current control/main/target refs. The optional `--archive-only`
mode explicitly labels historical snapshots and never establishes live authority.
Redirect stdout to a local packet JSON file if desired; the tool never publishes
or submits a control request.

All original decision records, evidence, allowed actions, coupled identity
groups and cardinality constraints remain intact. Machine-suggested actions
are labeled as suggestions, not findings or approved historical choices.
A supplied researched map (`--map <path> --map-sha256 <exact-sha256>`) may be
expanded using the permanent review parser in a temporary directory. The draft
retains every effective action, basis and patch alongside original evidence,
with a filled-review hash and exact action counts. It is not an owner packet
certified as Gate 1 ready: the existing permanent exact-map proposal rehearsal,
independent verification and explicit owner approval still control that boundary.
The remote fresh-census verification job also attempts this preparation before
its existing continuation step. A verified blocked census emits no worklist.
For a verified ready census, the diagnostic artifact includes
`gate1-research-worklist.json`; it is reproducible from the durable census.
This convenience step is not another gate: a preparation or upload problem
does not revoke verified census authority or interrupt an otherwise authorized
continuation. The durable controller and checkpoint remain the sole authority.

The preparation helper does not choose or infer any recommendation, patch,
identity, scope or historical outcome. No new owner gate is created.

## 6. Owner interaction

Do not interrupt the owner merely because one difficult historical row appears before Gate 1.

Research the row, form a recommendation, and include it in the consolidated packet unless:

- repository policy explicitly requires an earlier owner decision;
- no safe technical continuation is possible without that decision; or
- the question changes the authorized history scope/fundamental implementation premise rather than an ordinary reconciliation item.

The Stanford reciprocal-only TCU case is evidence that an early owner question can be handled safely, but it is not the preferred default.

## 7. Generic tooling changes during a school lane

A school may expose a genuine generic modeling or validator gap.

A pre-Gate tooling repair is acceptable only when:

- the represented state is generally valid, not school-specific;
- the historical premise is already settled or is represented in Gate 1 rather than silently assumed;
- the implementation is narrow;
- regression tests cover both acceptance and rejection cases; and
- the repair does not create a bypass around the sealed-plan decision authority.

When the current authorized school workflow itself exposes a generic prerequisite defect that
blocks the current phase, the same serialized school Implementation lane may perform one
bounded generic tooling-repair subphase without creating a second Implementation lane when
all of the following are true:

- the school historical/package state is frozen and remains unchanged during the repair;
- the complete currently detectable defect topology is classified before the first repair merge;
- the repair is reusable generic tooling, not a school-name or school-value special case;
- regression coverage includes the exposed topology plus relevant rejection/nonregression cases;
- protected-main mutation uses an isolated tooling branch, normal PR/check/merge governance,
  and no direct protected-main writes;
- any remote-control runtime activation copies only the exact merged generic runtime required
  by the already-authorized remote architecture;
- after the tooling merge, the lane proves the school onboarding head and substantive decision
  universe are unchanged before carrying recommendations forward; and
- the lane returns to the exact durable school checkpoint rather than restarting Research,
  Integration Freeze, or already-completed Implementation phases.

This bounded repair authority does **not** cover a new historical choice, a global-data truth
decision, an explicit owner gate, an unrelated repository migration, or a second school
Implementation mutation. Those remain stop/escalation boundaries under the ordinary policy.

"Make this school pass" is not sufficient justification for a generic gate exception.

## 8. What this does not change

This policy does not weaken adversarial Implementation review.

The collaborator should still inspect current-main reciprocal/canonical evidence, identify source drift, research discrepancies, challenge identity matches, and discover likely historical corrections before Gate 1.

The change is **where authority lives**:

- discovery and recommendation belong to the collaborator;
- current-main representation reconciliation belongs to pre-Gate Implementation;
- disputed/new historical meaning belongs to Owner Gate 1;
- approved mutation belongs to sealed transactional apply.

The intended result is Stanford-like decision discipline without reproducing Stanford's avoidable terminal-wrapper friction, and without repeating Washington State's pre-Gate second-research-cycle behavior.

### Accepted aggregate season-coverage authority

An exact-owner-authorized and independently verified Stage 1
EARLY_HISTORY_AGGREGATE_RECONCILED_GAP does not turn unidentified games into
tracked source or canonical games. The terminal season-level evidence is
carried in the existing Research Freeze's source-notes.md. During ordinary
sealed apply (never Phase 0 or an ungated preflight), permanent
publish_historical_season_coverage.py may deterministically add the one
matching school/season row in historical-season-coverage.csv. It requires
the exact parent/owner registry, terminal classification, audit hash, and
institutional-versus-documented arithmetic, and rejects any conflicting
existing row. The site builder independently requires equality to the
published canonical game-derived record; it displays official aggregate
and documented game records separately. No game, opponent series,
historical score, or result is changed. All ordinary Gate 1, sealed
apply, Preview, and Production safeguards remain mandatory.

