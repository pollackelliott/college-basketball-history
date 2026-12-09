# Implementation Efficiency and Recovery Standard

- **Status:** Required operating standard after Texas A&M
- **Applies to:** every serialized school Implementation lane
- **Goal:** reduce owner relay work, terminal fragility, repeated phase work, and chat-context growth without weakening historical or release safeguards

Texas A&M proved that the sealed-plan architecture can still be operationally inefficient even when the final result is correct. The remaining friction was not caused by parallel-school chat reuse: the project already uses a fresh Research chat and a fresh Implementation chat per school. The main costs were repeated owner copy/paste, verbose diagnostics, Codespace/runtime failures, and large transcripts created by restating durable repository state.

This standard treats those as process defects to minimize rather than an unavoidable reason to relax quality.

## 1. Fresh chat is necessary but not sufficient

Continue using one fresh Implementation chat per school.

Do not expect that alone to prevent lag. A single school can still accumulate a large transcript if the lane repeatedly pastes raw CSVs, long logs, full test output, or state that already exists durably in the repository.

The implementation lane should keep the conversation focused on:

- phase boundaries;
- genuine historical decisions;
- compact failure summaries;
- exact owner approvals;
- final release proof.

Verbose evidence should live in files or ignored `.onboarding/` / `/tmp` artifacts whenever possible.

## 2. One owner relay per phase, not per command

The default interaction unit is a complete reversible phase.

A phase handoff should normally contain one direct permanent repository command, not a sequence of messages where the owner must execute and paste one command at a time.

When several deterministic commands are required, the repository should own their phase orchestration. Stage 2 uses `python tools/implementation_stage2.py <school>` and its `--map` form. Use a guarded child script only when no permanent operation represents genuinely bespoke work cleanly; recurring gaps belong in permanent tooling instead. The Stanford retrospective showed that large bespoke wrapper/heredoc orchestration can create ambiguity even when the underlying permanent tools are sound.

When a guarded child script is genuinely required, it should:

1. performs the complete phase;
2. stops safely on the first real blocker;
3. writes verbose diagnostics to an artifact;
4. prints a compact terminal summary;
5. preserves enough state to resume without reconstructing the phase from chat history.

Owner attention is not a transport mechanism for routine technical state.

### 2.1 Phase authorization persists until the named phase reaches a real boundary

Once the owner authorizes a clearly named Implementation phase, that authorization persists through the deterministic repository-owned substeps needed to complete that phase. Internal request names, checkpoints, independent verification records, and successful runner handoffs are durable technical boundaries, not new owner gates.

Default phase continuations are:

- initial All-History expansion authorization continues through the repository-owned
  expansion startup coordinator: exact-current-main Stage 1 reproduction, independent
  proof, Integration Freeze, disposable Phase 0 preview, queuing of the ordinary guarded
  `EXPANSION_PHASE0` request, and its independent fresh verification. These are
  deterministic substeps of one initial phase; the owner does not schedule the child
  Phase 0 request separately;
- Stage 2 technical/reconciliation authorization continues through census, any policy-permitted deterministic representation repair, regeneration, recommendation-map preparation/rehearsal, and stops at `OWNER_GATE_1_READY` or a genuine blocker;
- if a generic technical repair corrects planner eligibility/coverage and therefore changes the Stage 2 decision-universe fingerprint, invalidate the stale map/universe and recompute from the unchanged frozen authority; do not create an owner relay merely because the SHA changed. Newly surfaced genuine historical decisions are handled in the ordinary Gate 1 packet;
- explicit Owner Gate 1 approval continues through fill/encode, pre-seal rehearsal, cryptographic seal, transactional sealed apply, and independent post-apply verification;
- one release-preparation `Proceed` continues through release readiness, exact PR creation/reuse, CI/mergeability checks, exact Preview verification, and stops at `OWNER_GATE_2_READY`;
- exact Preview `APPROVED. Proceed` continues through durable Gate 2 approval verification, exact approved two-parent merge, Production-proof request, and independent Production verification through `IMPLEMENTATION COMPLETE`.

For the common post-tooling Stage 2 case, use the repository-owned
`STAGE2_REFRESH_CENSUS_PROPOSAL_V1` continuation rather than making the owner schedule
three separate remote requests. The initiating current-main refresh remains the only
mutation-capable substep; after its fresh PASS, the repository queues the ordinary census,
requires its fresh PASS plus exact decision-universe preservation, then queues the ordinary
exact-map proposal. Every child request/checkpoint/verifier remains intact.

After explicit Owner Gate 1 approval, use the repository-owned
`STAGE2_GATE1_FILL_TO_APPLY_V1` continuation for the technical Stage 3 chain when exact
identities remain unchanged. The ordinary fill request is still the only request that may
carry `owner_gate_1=true`; its fresh PASS queues ordinary pre-seal, `READY_TO_SEAL` plus
fresh PASS queues ordinary seal, and fresh seal PASS queues ordinary sealed apply. The
apply keeps its existing mutation lock, write-ahead, CAS publication, and independent
fresh verification. Any technical blocker or identity change stops the chain.

For release preparation, one owner `Proceed` authorizes the whole reversible phase through
`OWNER_GATE_2_READY`. Prefer `RELEASE_READINESS_TO_PREVIEW_V1` on the readiness request.
Fresh readiness preserves an exact PR body and deterministic connector handoff packet.
The school lane then creates or reuses the exact same-repository/head/base PR through its
GitHub connector, restores the exact packet body, immediately submits the packet-bound
Preview-verification request, and supervises CI/Preview through fresh
`OWNER_GATE_2_READY`. This connector seam is intentional: do not broaden Actions
`GITHUB_TOKEN` to PR-write merely to remove it.

After exact Preview `APPROVED. Proceed`, use `RELEASE_GATE2_TO_PRODUCTION_V1` on the
Gate 2 approval request. Fresh Gate 2 verification preserves an exact connector merge
packet binding the approved PR/head, approved protected-main predecessor, required merge
method, and one future Production-proof request ID. The school lane executes only that
packet through its GitHub connector, immediately submits the bound Production-proof request
with the returned merge SHA, and supervises exact Production deployment plus fresh proof
through `IMPLEMENTATION COMPLETE`. No additional owner relay belongs between Gate 2
approval and completion unless exact authority changes or a genuine blocker appears.

Any changed PR head, changed approved historical meaning, moved/unauthorized main identity, shared/global mutation requirement, unsafe recovery state, or other genuine blocker ends the persisted phase authority and requires the repository-defined stop/owner boundary.

A healthy in-flight workflow is not a completed owner-facing phase, and owner attention is not a scheduling primitive. When the active assistant turn can safely remain open, use **low-frequency heartbeat polling at roughly 120-second intervals**: one read per heartbeat, a compact visible progress update, and immediate advancement when the workflow materially changes. Do not use rapid 20–30 second polling or multiple equivalent reads inside the heartbeat interval. If the turn cannot remain active safely, preserve the exact request/run identity, provide the direct workflow link, and yield with `CONTINUE — SAME PHASE AUTHORITY PERSISTS`. Repeated such yields across one deterministic phase are a repository-orchestration defect: fix the phase bundling instead of normalizing owner-scheduled continuation.

## 3. Compact-output contract

Implementation tools and agent-authored shell work should default to compact output.

The live terminal should normally show:

- phase name;
- branch / HEAD / expected base SHA;
- important input fingerprint or plan hash;
- pass/fail counts;
- exact failing decision IDs or paths;
- path to verbose diagnostics when applicable;
- the next safe phase boundary.

Do not print thousands of successful rows merely to prove that they were inspected.

When a command is inherently verbose, redirect full output to `/tmp/<school>-<phase>.log` or an ignored `.onboarding/<school>/` artifact and print only the concise tail/summary needed for diagnosis.

## 4. Durable state outranks chat state

After every successful major phase, the implementation lane should identify the durable checkpoint that proves completion.

Examples include:

- immutable Research ZIP SHA-256;
- `.onboarding/<school>/integration-freeze.json`;
- Phase 0 commit SHA;
- authoritative preflight review files;
- filled review plus exact decision-ID set, including the durable remote `STAGE2_GATE1_FILL` checkpoint when that execution path is used;
- pre-seal technical rehearsal result, including the durable remote `STAGE2_PRESEAL_REHEARSAL` checkpoint when that execution path is used;
- cryptographic Gate 1 seal checkpoint and exact approved-plan hash, including durable remote `STAGE2_GATE1_SEAL` authority when that execution path is used;
- sealed apply successor commit plus write-ahead/fresh-equivalence authority, including durable remote `STAGE2_SEALED_APPLY` artifacts when that execution path is used;
- release PR number and exact PR-head SHA;
- merged-main SHA;
- exact Production deployment proof.

Do not restate or reconstruct a completed phase from memory if its durable artifact still exists.

## 5. Failure recovery rule

A Codespace, shell, browser, chat, or remote-request failure does not automatically restart Implementation or create a new owner gate.

For an already-authorized phase, **deterministic safe recovery is collaborator work**. If an accepted failed request made no tracked basketball mutation and permanent recovery can objectively classify it as `NOT_ATTEMPTED` / `PREPARED_NOT_PUBLISHED` (including a read-only payload-hash or request-envelope failure), the school lane should recover/abandon that exact request, require control to return to `IDLE`, correct the mechanical defect, submit a new request ID with exact bindings, and resume the same phase. Do not ask the owner to schedule those steps separately.

The accepted failed request is never replayed. A new request after safe abandonment must use a fresh request ID and the exact current authority. Escalate only when permanent recovery reports `DIVERGED_STOP`, target mutation/publication state is ambiguous, authority has materially changed, or recovery itself would require a new historical/shared mutation decision.

On recovery, inspect in this order:

1. current protected `origin/main`;
2. current branch and HEAD;
3. tracked worktree status;
4. current onboarding branch ancestry;
5. ignored `.onboarding/<school>/` state;
6. latest stable Phase 0 / apply / release commit;
7. existing PR and its exact head SHA;
8. previously sealed hashes/fingerprints.

Then resume from the earliest incomplete phase.

Do not rerun a successful phase merely because the prior chat turn ended unexpectedly, unless its fingerprint or repository prerequisites have changed.

Unexpected tracked state remains a STOP; recovery must not use blind reset, stash, force-push, or branch deletion.

## 6. Chat interruption recovery capsule

During Implementation Stage 2, the primary recovery capsule is machine-readable:

`.onboarding/<school>/implementation-stage2-status.json`

The companion population-level discovery record is:

`.onboarding/<school>/implementation-stage2-capability-census.json`

A recovery chat must inspect both before restarting Stage-2 diagnosis. The census prevents a
replacement chat from fixing only the first visible topology while forgetting other
currently detected capability/representation defects from the same stage.

If proposal rehearsal reached the site gate, the latest structured site result is preserved at:

`.onboarding/<school>/last-rehearsal-site-gate.json`

If a blocked proposal requires one-game reconciliation-path diagnosis, the permanent diagnostic preserves:

`.onboarding/<school>/last-rehearsal-reconciliation-trace.json`

Use that compact trace instead of reopening interactive CSV/code archaeology for the same failure. A replacement chat must inspect these durable artifacts and actual Git/GitHub state before reconstructing Stage 2 from prose. Do not rerun preflight, proposal rehearsal, or an already-equivalent reconciliation diagnostic merely because the chat changed.

For other stages, or when the Stage-2 artifact itself cannot exist yet, use the compact manual capsule below.

If the chat becomes laggy or unusable before the school is complete, the lane should be able to emit a compact recovery capsule rather than a giant narrative handoff.

Recommended fields:

```text
TEAM: <school>
IMPLEMENTATION STATE: <REBASE_REQUIRED|INTEGRATION_FROZEN|PHASE_0|GATE_1|SEALED|RELEASE_PREP|PREVIEW_APPROVED|MERGED>
origin/main: <sha>
branch: <branch>
HEAD: <sha>
research ZIP SHA-256: <sha>
integration freeze: <path/hash or none>
preflight/review state: <path/hash or none>
Gate 1 owner approval: <pending|approved; decision count>
approved plan SHA-256: <sha or none>
PR: <number or none>
PR head: <sha or none>
Preview approval: <pending|approved for exact sha>
Production proof: <pending|complete>
tracked worktree: <clean or exact unexpected paths>
NEXT SAFE ACTION: <one phase-sized action>
```

A replacement chat should verify this capsule against actual repository state before acting.

The capsule is an accelerator, not an authority that overrides Git/GitHub state.

## 7. Avoid copy/paste loops

Do not ask the owner to paste back data that the agent can reasonably inspect from:

- repository files;
- ignored onboarding artifacts already described by the current output;
- GitHub PR state;
- committed QA manifests;
- generated review files.

If the owner's Codespace is the only available execution environment, request the smallest output needed to diagnose the next action.

Prefer commands that print machine-readable or deliberately compact summaries.

## 8. Gate 1 remains one human decision packet

Operational efficiency must not fragment historical judgment.

Authoritative preflight still becomes one consolidated owner packet. The owner should not receive separate messages for deterministic identity consequences, routine normalization, and each individual discrepancy when they can be researched and presented together.

**Packet size is not an efficiency metric.** Do not spend pre-Gate turns rewriting
frozen historical assertions merely to reduce the number of decisions. The agent should
research the packet, compress repetitive recommendations, and use Gate 1 patch payloads
for supported historical corrections discovered during Implementation.

The first blocker-free preflight is the point at which the lane should switch from
"clear technical/current-main incompatibilities" to "mature and rehearse the owner
packet." A later change to substantive historical meaning belongs in Gate 1 unless a
permanent machine rule explicitly classifies it as deterministic.

If technical repair after approval leaves the substantive decision universe unchanged, use supported carry-forward rather than asking for another full Gate 1 review.

## 9. Do not make chat lag a data-quality tradeoff

When transcript size becomes a problem, reduce transcript size rather than reduce validation.

Preferred response order:

1. write verbose evidence to durable artifacts;
2. print smaller summaries;
3. batch commands by phase;
4. resume from checkpoints rather than replaying phases;
5. if necessary, move to a fresh Implementation chat using the recovery capsule.

Never skip research acceptance, current-main rebase, owner decisions, pre-seal rehearsal, transactional apply, exact Preview approval, or Production proof merely to make a chat shorter.

### 9.1 Bound the assistant turn, not the owner-authorized phase

Persistent phase authorization is not a mandate to finish an arbitrarily large phase inside one assistant response.

A healthy turn should make one coherent durable advance or a small deterministic chain, then reassess. **Treat one tooling PR merge, one tracked school mutation, or one read-only remote transaction/recovery chain as the normal maximum durable unit for a single response.** A tooling PR may receive one remote validation failure and one corrected replacement attempt in the same turn; a second remote failure/new topology ends the turn at a durable checkpoint. Continue inside the same turn only while the next operation is known, bounded, and producing new durable state. Stop at the latest authenticated checkpoint when any of these appear:

- repeated repository archaeology/search with no narrowing result;
- the same blocker/state is being rechecked without new evidence;
- multiple unrelated diagnostic families would need to be opened;
- transcript/context is growing materially faster than durable progress;
- an external workflow remains healthy but in flight after a bounded status observation and there is no useful independent repository work to perform in the same turn.

Do not keep a school-chat response open merely to watch GitHub Actions. After dispatching or authenticating an external workflow, perform at most one follow-up status read in that turn. If it is still running and repository automation will continue without another chat action, yield immediately with the exact workflow link and `NEXT OWNER ACTION: NONE — AUTHORIZED PHASE RUNNING`. The owner need not return merely to supervise it. Reserve `CONTINUE — SAME PHASE AUTHORITY PERSISTS` for a durable same-phase point where automation has stopped and another chat turn must genuinely submit or execute the next deterministic operation.

This transport yield is acceptable for one genuinely long external operation. It is **not** acceptable as the normal scheduler for a deterministic chain such as refresh -> census -> proposal. If one owner-authorized phase repeatedly requires transport yields between its internal operations, the repository is missing phase-sized orchestration and that gap should be repaired before the pattern is normalized for later schools.

When stopping for this reason, preserve the exact active request/checkpoint, residual population, next internal step, and current phase authority. Do not reset or replay completed work.

This is **transport continuation**, not a new owner decision. Report:

`NEXT OWNER ACTION: CONTINUE — SAME PHASE AUTHORITY PERSISTS`

Use that classification only when another chat turn is actually required. If repository automation is already carrying the authorized phase, report `NEXT OWNER ACTION: NONE — AUTHORIZED PHASE RUNNING` instead; the owner need not answer. When `CONTINUE` is appropriate, the owner may answer `Continue`, `Proceed`, or start a replacement chat with the recovery capsule; none of those supplies new authority. The next turn must reauthenticate durable state and resume the same already-authorized phase. Do not use this classification routinely after every successful internal request; it exists specifically to prevent overlong/stalled turns while preserving phase-sized owner interaction.

## 10. Tooling direction

Generic tooling should continue moving toward:

- resumable phase-sized commands;
- an implementation status command/capsule generated from repository state;
- concise diagnostics with verbose log artifacts;
- idempotent no-op behavior after successful phases;
- automatic detection of the earliest incomplete safe phase;
- fewer owner-mediated command/result round trips;
- pre-merge candidate-runtime replay of the exact blocked Stage 2 proposal for generic repair PRs; and
- repository-owned continuation for deterministic multi-request chains instead of chat-side scheduling.

Until those capabilities are fully automated, agents should follow the same operating model manually using existing durable state.

## 11. Success criterion

A normal school should require owner interaction only for:

- startup inputs when not already supplied;
- one consolidated Gate 1 historical decision packet;
- exact Preview visual approval;
- genuinely unexpected owner-level historical questions.

Technical failures may require an owner relay when the Codespace is the only execution surface, but each failure should produce a compact diagnosis and resume point rather than a new command-by-command conversation.

The objective remains:

> **MORE THROUGHPUT, LESS RELAY WORK, SAME HISTORICAL AND RELEASE QUALITY.**


### CI historical witness applicability

Keep the complete VCU, Arizona State, Houston and UCF known-good expansion
witness cohort. The aggregate conformance check must remain present for every
triggered workflow. Full replay remains the default, including manual dispatch,
shared runtime or control-schema changes, additions/deletions/renames, mixed or
unclassified changes, stale base or unavailable scope evidence.

A same-repository PR may omit the historical replay matrix only when the
current protected-base version of the exact-path scheduling-only classifier
proves that the complete base-to-head diff consists exclusively of its
allowlisted ordinary modifications, with exact current main and head,
base ancestry and regular-file modes authenticated. Independently repeat
that applicability check at aggregation. Report
`NOT_APPLICABLE_SCHEDULING_ONLY`, not historical replay PASS, and retain
ordinary mandatory PR validation and applicable candidate rehearsals.
Any changed classification policy or witness workflow is itself full-scope.
This CI routing is not historical acceptance, live gate or mutation authority.


### CI reuse of identical pre-transaction unit-suite evidence

The bundled opponent-identity validation may run the unchanged full
pre-transaction repository unit suite once, alongside the independent
transaction rehearsal, rather than duplicate that suite on equivalent
merge candidates. Both workers must independently construct the exact
live-main/PR-head merge candidate and bind the same clean tracked tree,
runner image, operating system, architecture and Python runtime version.
The existing `validate` check retains the full unit suite and its other
validations. The independent transaction worker retains its targeted
tests, acceptance checks, lifecycle-specific rehearsal and the complete
post-transaction suite whenever the disposable transaction changes the
repository.

The existing `rehearse` check must fail closed unless both workers succeed
in the same workflow execution, their candidate/runtime bindings match
exactly, and protected main still equals their common bound main.
Missing, mismatched, failed, skipped or stale proof is not reusable.
The two substantive workers remain parallel; only the lightweight join
waits for both. No live implementation or historical acceptance gate is
altered by this CI optimization.
