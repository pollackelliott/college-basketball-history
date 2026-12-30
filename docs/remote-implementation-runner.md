# Guarded Remote Implementation Runner

- **Status:** Controlling execution-environment policy for serialized remote Implementation, including the authenticated release and Production-proof lifecycle
- **Applies to:** RESEARCH_FROZEN intake, Implementation Stage 1 inventory, current-main reconciliation, Integration Freeze, stable Phase 0, guarded `ALL_HISTORY_EXPANSION` Phase 0 against an exact accepted published predecessor, the read-only Stage 2 capability census through `CAPABILITY_CENSUS_READY` or an honest permanent-tool `BLOCKED` checkpoint, the single census-bound representation-only `STAGE2_OPPONENT_DISPLAY_NORMALIZE` repair, exact-map read-only `STAGE2_PROPOSAL_REHEARSAL` through permanent-tool `OWNER_GATE_1_READY` or an honest durable `BLOCKED` checkpoint, the read-only exact-owner-approval `STAGE2_GATE1_FILL` boundary, the read-only filled-review `STAGE2_PRESEAL_REHEARSAL` boundary, the read-only cryptographic `STAGE2_GATE1_SEAL` boundary, the transactional `STAGE2_SEALED_APPLY` boundary, and the read-only reconciliation diagnostic
- **Does not apply to:** arbitrary unapproved Stage 2 tracked repairs or uncontrolled release/merge bypasses; the remote runner does not itself create or merge PRs or push protected main

## 1. Execution environments

Serialized Implementation may execute either:

1. in the project Codespace under the existing onboarding workflow; or
2. through the repository-owned guarded remote Implementation runner defined here.

Both environments use the same permanent basketball/reconciliation commands and the same historical authority. Remote execution is an orchestration and durability layer only. It does not weaken current-main requirements, owner gates, shared-reference policy, repository validation, release rules, or the one-active-Implementation invariant.


For push-driven execution, the control branch is **data authority, not software authority**. The workflow checks the triggering control commit into a dedicated `control/` working directory, reads the request-bound `expected_protected_main_sha`, fetches protected `main`, and refuses execution unless the fetched main tip exactly equals that request SHA. It then checks out that exact SHA separately under `runtime/` and launches `remote_implementation_runner.py` from the runtime checkout while keeping the process working directory on `control/`. All request, checkpoint, write-ahead, verification, and control-state reads/writes therefore remain on the control branch, while executable runner imports come from authenticated protected main. Fresh verification jobs use the same request-bound protected-main SHA and execute `remote_implementation_verify.py` from `runtime/`, never from a stale control-branch tool copy. Control-branch copies of runner/verifier modules are transport residue only and must not be treated as an independent executable authority.

The control branch's workflow file is scheduling authority only, but it must still equal the exact `.github/workflows/remote-implementation.yml` bytes on the request-bound protected-main runtime before any new request is allowed to execute. Every request push therefore fails closed on a stale control-workflow snapshot. When a completed operation is already durable but its independent fresh verifier was not scheduled because an older control-workflow snapshot lacked that job, a non-request control-workflow synchronization push may detect the IDLE operation's durable `fresh_runner_verification=PENDING` state and run only `remote_implementation_verify.py` from that operation's exact protected-main runtime. This recovery path never calls `remote_implementation_runner.py`, never replays the mutation, and may persist PASS only through the ordinary verifier's exact equivalence checks. A consumed or abandoned request left in the control inbox is not replayed merely because the workflow snapshot is synchronized.

For a completed `EXPANSION_PHASE0` whose target publication and durable write-ahead/successor checkpoint succeeded but whose independent fresh verifier is still `PENDING`, the published target ref is expected to equal the prepared successor, not the request-bound predecessor. Fresh verification must first authenticate that exact published successor, its parent/tree/write-ahead/successor hashes, then reconstruct the candidate against the original request-bound predecessor and original protected-main SHA. It must never replay the mutation or require the published target ref to move backward. If protected main has advanced linearly while verification is pending, the no-replay pending-verification recovery may execute the verifier implementation from the exact current protected-main SHA only when the original expansion-bound SHA remains an ancestor of current main. The transaction authority remains bound to the original SHA; the newer SHA is verifier runtime only. Any target ref other than the exact durable prepared successor, any non-ancestor main transition, or any reconstructed-tree/hash mismatch fails closed.

For a completed `STAGE2_CURRENT_MAIN_REFRESH` whose publication succeeded but whose independent verifier has not yet persisted PASS, a later **linear** protected-main advance does not invalidate the already-published refresh transaction. The ordinary fresh verifier still executes from the refresh-bound runtime. If that verifier was stranded by a later linear main advance, the no-replay **pending-verification recovery** may execute the verifier implementation from one exact current protected-main SHA only when the original refresh-bound SHA remains an ancestor of the observed live main; the transaction being verified remains bound to the original refresh SHA. The verifier must bind parents, reconstructed tree, changed paths/file hashes, package hashes, Integration Freeze, semantic snapshot, and repository validation to the original refresh SHA; it records the newer observed live-main SHA separately. If main diverged or was rewritten, verification fails closed. When live main has advanced after such a PASS, Stage 2 continuation must not queue a census from the stale refresh; the school must perform a second ordinary disjoint `STAGE2_CURRENT_MAIN_REFRESH` to the newer protected main before continuing.

The same software/data authority split continues inside disposable onboarding transactions. A target onboarding worktree or rehearsal copy is basketball-data authority only; its tracked `tools/` and `tests/` bytes must not become a nested executable authority merely because the data repository is passed as `--repo`. `onboard_school.py` therefore resolves ingestion, validation, implementation site-gate, accomplishment verification, site-build, and transaction test execution from the runtime checkout containing the executing `onboard_school.py`, while each command still receives the disposable onboarding repository as its data path. This prevents an older onboarding branch from silently running stale inner tooling after the outer remote runner has already authenticated a newer protected-main runtime.

For the currently productionized remote lifecycle, the permanent commands remain:

```bash
python tools/implementation_stage1_inventory.py ...
python tools/stage_research_portfolio.py ... --apply --commit
python tools/implementation_stage2.py <school>
python tools/implementation_stage2.py <school> --map <recommendation-map.json>
python tools/onboarding_hardening.py fill-review <school> --map <recommendation-map.json>
python tools/onboarding_hardening.py rehearse-review <school>
python tools/onboard_school.py <school> --approve --approved-by project-owner
python tools/onboard_school.py <school> --apply --approved-plan <exact-sealed-hash>
python tools/normalize_historical_opponent_displays.py <school> --sync-source-games [--apply]
```

The remote runner must not reimplement their basketball, venue, opponent, conference, scope, reconciliation, or validation logic.

### Post-publication correction target authority

This section applies only to the **ordinary/full** correction path. A one-game identity correction carrying a valid `MICRO_CORRECTION_READY` proof under `docs/post-publication-correction-lifecycle.md` does not enter the remote Stage 2 control plane and must not transport its Integration Freeze onto the control branch merely to manufacture Stage 2 authority. Package-only conference corrections do not qualify for this exception yet. It proceeds through exact PR/CI/Preview, one explicit owner Preview approval, exact merge, and Production proof instead.

For a staged post-publication correction that is not using the micro path, the remote Stage 2 chain may use the
repository-owned correction branch instead of a normal onboarding branch.

The first remote `STAGE2_CENSUS` request must bind exactly:

- `target_branch=data/<school>-correction`;
- the exact current correction-branch head SHA;
- one hash-bound `correction_integration_freeze` payload whose
  `workflow_kind=POST_PUBLICATION_CORRECTION`, `status=INTEGRATION_FROZEN`,
  school key, package hashes, correction source-game population, pre/post
  semantic snapshots, and original protected-main base all validate;
- no Phase 0 successor and no opponent-display successor.

The runner fetches the exact correction ref, proves that its six-file package
matches the correction Integration Freeze, proves that the correction base is
an ancestor of both the correction head and the request-bound protected-main
runtime, and then invokes the unchanged permanent Stage 2 tool. The resulting
census checkpoint records `target_authority_kind=POST_PUBLICATION_CORRECTION`
and the exact correction-Freeze path/hash.

After that first authority hop, proposal rehearsal, Gate 1 fill, pre-seal,
seal, sealed apply, release readiness, Preview verification, Gate 2 approval,
and Production proof preserve the same correction branch through their normal
hash-bound predecessor checkpoints. They do not reconstruct or substitute
Phase 0 authority. The ordinary global mutation lock, write-ahead, expected-
predecessor CAS, exact-tree fresh replay, PR/Preview approval, merge-parent
proof, and Production proof remain unchanged.

This mode does not relax or alter normal new-school onboarding. A normal
`data/<school>-onboarding` Stage 2 census still requires its Phase 0
successor. The remote opponent-display normalization mutation remains
onboarding-only; a correction census that exposes a new representation repair
outside the frozen correction must stop rather than silently broaden scope.

## 2. Permanent entrypoints

Tracked repository capability:

- `tools/remote_implementation_control.py` — request/state validation, replay refusal, mutation classification, sidecar hashing, and Git-ref CAS primitives.
- `tools/remote_implementation_io.py` — hash-bound checkpoint transport, isolated worktrees, permanent-command invocation, and control-branch CAS helpers.
- `tools/remote_implementation_runner.py` — bounded request processor for Stage 1, ordinary Phase 0, guarded expansion Phase 0, read-only Stage 2 census, exact-map proposal rehearsal, exact-owner-approval Gate 1 fill, read-only pre-seal rehearsal, read-only cryptographic Gate 1 sealing, transactional sealed apply, the opponent-display normalization mutation, reconciliation diagnostics, and explicit recovery.
- `tools/remote_implementation_expansion_phase0.py` — expansion Research-Freeze materialization, exact current-main Integration-Freeze/preview reconstruction, existing-predecessor prepared-tree construction, repository validation, write-ahead/CAS publication, and independent exact-tree replay using the ordinary global control primitives.\n- `tools/remote_implementation_stage2_census.py` — exact Phase 0 authority restoration, read-only Stage 2 coordinator invocation, artifact hashing, and tracked-mutation proof shared by the runner and verifier.
- `tools/remote_implementation_stage2_opponent_display.py` — exact census/Freeze authentication, permanent normalizer dry-run/apply orchestration, representation-only field proof, and post-repair Stage 2 regeneration.
- `tools/remote_implementation_stage2_proposal.py` — exact blocker-free Stage 2 authority authentication, immutable recommendation-map transport binding, runtime/target-worktree separation, permanent `--map` invocation, proposal artifact hashing, and tracked-mutation proof.
- `tools/remote_implementation_stage2_gate1_fill.py` — exact `OWNER_GATE_1_READY` proposal plus fresh-verification authentication, exact owner-approval binding, permanent `fill-review` invocation, filled-review hashing, and tracked-mutation proof.
- `tools/remote_implementation_stage2_preseal.py` — exact fresh-verified Gate 1 fill authentication, permanent `rehearse-review` invocation, normalized technical-readiness proof, site-gate capture, and tracked-mutation proof.
- `tools/remote_implementation_stage2_seal.py` — exact fresh-verified `READY_TO_SEAL` authentication, permanent `onboard_school.py --approve` invocation, exact approved-plan/review checkpointing, and independent seal reconstruction without apply.
- `tools/remote_implementation_stage2_apply.py` — exact fresh-verified seal authentication, current-main technical-readiness replay, permanent transactional `onboard_school.py --apply` invocation, exact successor preparation, release-manifest proof, and deterministic prepared-tree verification.
- `tools/remote_implementation_stage2_diagnostic.py` — exact blocked-proposal checkpoint authentication, one-canonical-game diagnostic input restoration, permanent reconciliation-trace invocation, trace hashing, and tracked-mutation proof.
- `tools/remote_implementation_release_readiness.py` — hash-bound sealed-apply release-gate proof.
- `tools/remote_implementation_release_preview.py` — exact existing school PR, successful CI/mergeability and PR-head Preview verification.
- `tools/remote_implementation_production.py` — exact independently verified Owner Gate 2 approval and read-only Production proof.
- `tools/remote_implementation_verify.py` — independent fresh-runner reconstruction of all guarded stages, exact Gate 2 approval, and post-merge Production equality.
- `.github/workflows/remote-implementation.yml` — push-driven repository Action for ordinary control-branch request pushes, with guarded `workflow_dispatch` support used only to launch Actions-authored child continuation requests whose `GITHUB_TOKEN` push cannot recursively trigger another workflow run.
- `config/remote-implementation-control-state.initial.json` — canonical initial IDLE state for creating the operational control branch.

The operational machine authority lives on the dedicated branch:

```text
control/remote-implementation
```

Protected `main` remains the source of permanent code and basketball state. The control branch is durable orchestration/checkpoint state and must never become a substitute source of basketball truth.

## 3. Global control authority

The control branch contains:

```text
.remote-implementation/control-state.json
.remote-implementation/request.json
.remote-implementation/requests/<request_id>/...
.remote-implementation/checkpoints/<school>/<request_id>/...
.remote-implementation/phase0-inputs/<school>/<request_id>/...
.remote-implementation/writeahead/<school>/<request_id>/...
.remote-implementation/successors/<school>/<request_id>/...
.remote-implementation/recoveries/<school>/<request_id>/...
.remote-implementation/verifications/<school>/<request_id>/...
```

There is one global control state, not one lock per school.

The state records accepted, consumed, and abandoned request IDs; lifecycle and transaction state; the active school/request/operation; exact expected protected-main SHA; lock owner/run/attempt identity; exact lock commit; write-ahead identity; prepared commit/tree; target branch; and whether explicit recovery is required.

An IDLE state has no active request or lock. An ACTIVE mutation lock remains durable after runner failure until an explicit recovery request resolves it.

## 4. Bounded request contract

Every push-driven transition is an explicit JSON request bound to:

- schema version;
- unique request ID;
- school key;
- exact operation;
- exact predecessor control commit;
- SHA-256 of the exact predecessor control-state bytes;
- exact expected protected-main SHA;
- immutable Research Freeze SHA-256 and research-base SHA when applicable;
- immutable Git checkpoint transport identity;
- exact reconciliation payload paths/hashes when applicable;
- creation provenance and authorization boundary.

Supported operations are:

- `STAGE1_INVENTORY`
- `PHASE0`\n- `EXPANSION_PHASE0`\n- `EXPANSION_REBOOTSTRAP_FROM_FREEZE`\n- `PHASE0_SCOPE_SUPERSESSION`\n- `STAGE2_CENSUS`
- `STAGE2_OPPONENT_DISPLAY_NORMALIZE`
- `STAGE2_PROPOSAL_REHEARSAL`
- `STAGE2_GATE1_FILL`
- `STAGE2_PRESEAL_REHEARSAL`
- `STAGE2_GATE1_SEAL`
- `STAGE2_SEALED_APPLY`
- `STAGE2_RECONCILIATION_DIAGNOSTIC`
- `RELEASE_READINESS`
- `RELEASE_PREVIEW_VERIFY`
- `RELEASE_GATE2_APPROVAL`
- `RELEASE_PRODUCTION_PROOF`
- `RECOVER`

### Exact request envelope construction and publication

For a distinct, already-authorized manual/connector-originated remote request,
use the permanent `tools/remote_implementation_request_submit.py` helper when
the school lane has repository shell access. The owner need not operate the
GitHub Actions interface or assemble predecessor hashes by hand.

```bash
python tools/remote_implementation_request_submit.py \
  --template /tmp/school-request-template.json
# Only after the dry-run validation is clean:
python tools/remote_implementation_request_submit.py \
  --template /tmp/school-request-template.json --submit
```

The input is a **complete, independently authorized request body** containing
the exact `expected_protected_main_sha`, school, operation, target/checkpoint
references, provenance, and any explicit owner approval required by the
ordinary permanent request validator. It must **omit both**
`previous_control_state_commit` and `previous_control_state_sha256`;
pre-filled or stale values are rejected, not quietly repaired. The helper
never creates authority, updates an expected-main SHA, synthesizes historical
decisions, recovers an active request, or supplies a missing owner gate.

The helper freshly fetches protected `main` and the exact global control
branch, hashes the **raw control-state Git blob bytes** (not parsed/reformatted
JSON), verifies the IDLE control and request identity, derives both predecessor
fields from that same control commit, and invokes the unchanged permanent
`verify_request_predecessor`/request validators. By default it validates
without writing anything. With `--submit`, it creates only an updated
`.remote-implementation/request.json` on an exact-head temporary worktree,
rechecks both authoritative refs, and publishes **one** request commit through
the existing expected-head Git CAS. A moved main/control ref, replayed ID,
occupied lock, unsafe recovery state, or push rejection stops without an
automatic retry. Missing or mismatched payload bytes remain a fail-closed
permanent-runner validation boundary. As usual, a published request
is **not** an accepted or successful operation until the independent runner
authenticates it.

For GitHub-connector-only school lanes, use the *same* exact-byte and
immediate-predecessor procedure when preparing the one connector-owned
control-branch commit: obtain fresh main/control refs, hash the raw bytes at
that exact control commit, validate the whole request, create its commit with
that control SHA as the immediate parent, and update the ref by compare-and-swap
against that same SHA. Never reuse a prior turn's control hash, a hash of
JSON reserialization, or a guessed parent. If the connector cannot faithfully
perform those checks, stop rather than requesting the owner to supply
technical workflow inputs. The repository helper is a reusable execution
surface for school-lane operators with shell access, not a new owner action.

This one-request constructor is **not** an automatic phase continuation.
Use existing repository-owned `phase_continuation` chains instead of
submitting their ordinary child requests individually. The helper refuses
`RECOVER` and Actions-token publication: recovery uses its separate explicit
permanent authority path, and `GITHUB_TOKEN` pushes must not be mistaken for
a workflow-triggering user/connector push. No policy gate, one-active-mutation
lock, source evidence, seal, Preview, merge or Production proof is changed.

### 4.1 Repository-owned All-History expansion startup

The initial expansion Implementation phase uses one repository-owned startup
coordinator rather than a school-specific scratch workflow. The school lane first
stages the immutable Research Freeze through the existing hash-bound
`git_base64_parts` transport and then commits exactly one startup intent at:

`.remote-implementation/expansion-startup.json`

The permanent `tools/remote_implementation_expansion_startup.py` coordinator is
read-only with respect to tracked basketball state. Against the exact startup-bound
protected-main SHA it:

1. requires global control to be `IDLE / COMPLETE` with no recovery condition;
2. authenticates the existing accepted `data/<school>-onboarding` predecessor;
3. reruns the repository-wide expansion Implementation acceptance gate;
4. reconstructs and fresh-verifies the immutable expansion Research Freeze;
5. executes permanent expansion Stage 1 twice and requires byte-identical output;
6. builds the generic independent Stage 1 proof consumed by Integration Freeze;
7. creates the permanent Integration Freeze and disposable Phase 0 preview;
8. preserves those read-only artifacts under
   `.remote-implementation/startups/<school>/<startup_id>/`; and
9. queues one ordinary, separately validated `EXPANSION_PHASE0` request and dispatches
   the existing remote control workflow.

The startup intent is orchestration authority only. It is not a new remote mutation
operation, does not acquire the global mutation lock, and carries no Stage 2, Owner Gate,
release, merge, or Production authority. Any Stage 1, Integration Freeze, venue-identity,
main-drift, target-drift, or acceptance failure stops before the child
`EXPANSION_PHASE0` request is queued.

One owner `Proceed` for the initial expansion Implementation phase persists through this
deterministic startup and the child guarded `EXPANSION_PHASE0` transaction through its
independent fresh verification. The owner must not be asked to schedule the child request.

### 4.1A Guarded pre-Gate-1 expansion re-bootstrap

`EXPANSION_REBOOTSTRAP_FROM_FREEZE` is an exceptional Control Center recovery
operation for an All-History expansion whose unmerged
`data/<school>-onboarding` ref has advanced beyond protected `main` and can no
longer enter the ordinary expansion startup. It is **not** a second Phase 0,
does not interpret basketball history, and is forbidden at or after Owner Gate 1.

The request must bind the exact stale target head, the original expansion Phase 0
successor, the latest target-changing pre-Gate-1 successor and its fresh
verification, the immutable Research Freeze transport/hash/base, the superseded
Integration Freeze and semantic snapshot hashes, and explicit Control Center
authorization scoped to that target, protected-main SHA, and Research Freeze.

Before changing the ref, the runner requires the global control to be idle and
the latest same-school stopping point to be fresh-verified and pre-Gate-1. It
authenticates the complete durable lineage and immutable Freeze, creates a Git
bundle containing the target-only superseded commits, verifies that bundle, and
commits the bundle plus write-ahead to the control branch. Only then may it
force-with-lease/CAS the single onboarding ref from the exact stale head back to
the exact request-bound protected-main commit. No basketball file is authored or
changed by this transaction.

Fresh verification reauthenticates the superseded lineage and Freeze, verifies
the preserved Git bundle and exact reset tree, and requires the onboarding ref to
remain at the bound reset-main commit. A later linear protected-main advance is
permitted because the reset commit remains an ancestor. The operation does not
queue Phase 0 or Stage 2. After it is fresh-verified, the school returns to the
ordinary repository-owned expansion startup, which reruns the normal acceptance
gate, Stage 1, Integration Freeze, preview, and ordinary `EXPANSION_PHASE0`
transaction. No school-specific execution path exists.

### 4.2 Guarded All-History expansion Phase 0

`EXPANSION_PHASE0` is the mutation-capable Phase 0 operation for an already
published school whose immutable Research authority is
`EXPANSION_RESEARCH_FROZEN`. It is not ordinary new-school `PHASE0` and it
must not create a second school branch or a second control plane.

The request must bind the exact expansion Research Freeze SHA-256 and immutable
`research_base_sha`, one exact independent expansion Stage 1 proof, the
deterministically reconstructed expansion Integration Freeze SHA-256, current
protected main, `target_branch=data/<school>-onboarding`, and the exact
existing target head as `target_sha`. That target predecessor must already be
an ancestor of the accepted current main. A missing, moved, or unaccepted
predecessor is a STOP.

The runner acquires the ordinary global mutation lock, reconstructs the
expansion Integration Freeze and disposable Phase 0 preview from the exact
protected-main runtime, and reruns the physical-venue identity guard before any
publication. A venue alias/locality collision remains a historical/shared-
identity blocker; the operation may not infer sameness, infer separation,
register a second physical identity, or rewrite historical locality.

A clean candidate may change only the complete target-school six-file package
and the expansion preview's declared target-school global rows
(`programs.csv`, `venues.csv`, and `venue-names.csv`). For a freshly
verified schema-v2 Freeze carrying an authenticated owner scope supersession,
the exact declared global set may additionally include only
`program-top-level-scope.csv`, with the frozen target row and matching target
program scope fields hash-bound by Integration Freeze. V1 and v2-without-scope-
change requests may not add that path, and accomplishments remain outside this
Phase 0 authority.

The expansion Integration Freeze carries the ordinary package-hash and
source-game semantic snapshot fields required by downstream Stage 2 while
preserving its expansion Research provenance. The runner derives its changed-
path allowlist from those authenticated projected global hashes, validates the
repository, persists write-ahead before publication, updates the existing
onboarding ref only through expected-predecessor force-with-lease CAS, and
releases the global lock only after a durable successor checkpoint.

The fresh verifier independently reconstructs the Integration Freeze, venue
guard, Phase 0 preview, changed-path set, projected file hashes, semantic
snapshot, repository validation, and prepared Git tree from the same exact
protected-main runtime. Stage 2 authority exists only after this exact-tree
verification is `PASS`. `EXPANSION_PHASE0` carries no Stage 2, Owner Gate,
release, merge, or protected-main authority.

Only `STAGE2_GATE1_FILL` may carry Owner Gate 1 authority, bound to its exact fresh-verified proposal checkpoint, decision universe, recommendation map and approved-plan preview. Only `RELEASE_GATE2_APPROVAL` may carry Owner Gate 2 authority, bound to an explicit affirmative owner decision on one exact fresh-verified PR-head Preview. No other operation may carry either owner gate or GitHub merge authority; all guarded Production requests remain read-only.

A generic owner `Proceed` may be converted into a request only when the next bounded operation is already unambiguous under repository policy. It is never an owner-gate approval or recovery authorization. `STAGE2_GATE1_FILL` therefore requires a separately explicit Owner Gate 1 approval before the request may be authored.

Owner authorization is **phase-persistent**, not request-consumed. Once an owner has authorized a named phase, the school lane may author and monitor the distinct exact requests required inside that phase serially, provided each predecessor reaches its required fresh-verified durable state and no new owner authority, changed historical meaning, changed exact approved identity, recovery authority, or shared/global mutation is introduced. A successful internal request/checkpoint or a still-running verifier does not require another owner `Proceed`.

### 4.3 Pre-merge candidate-runtime replay for Stage 2 repair PRs

When one exact durable `STAGE2_PROPOSAL_REHEARSAL` is BLOCKED by a generic permanent-tool defect and a repair PR is prepared, do not wait until that PR merges to discover the next executable boundary.

Run `.github/workflows/stage2-candidate-runtime-rehearsal.yml` against:

- the exact candidate repair commit SHA;
- the exact remote-control commit containing the blocked proposal checkpoint; and
- the exact blocked proposal checkpoint-manifest path.

The workflow executes `tools/stage2_candidate_runtime_rehearsal.py`. It authenticates the archived request/checkpoint/map, recreates the exact target onboarding worktree and Integration Freeze, and invokes the candidate runtime's unchanged permanent `implementation_stage2.py --map` against that data. When the immutable expansion Freeze carries venue-reconciliation authority, proposal rehearsal must also recover the original exact `venue-reconciliation.json` bytes through the authenticated Phase 0 successor/write-ahead chain, verify the sidecar hash against the Freeze and write-ahead, and transport only those exact bytes into nested disposable rehearsals. A later Phase 0 venue representation may differ from frozen `venues.csv` only when the frozen reconciliation census mechanically reverses that exact committed transformation to the original frozen member hash; arbitrary venue drift remains forbidden.

The candidate rehearsal is read-only. It rejects any candidate diff outside generic tooling/tests/docs/workflow paths, proves tracked basketball mutation remains NONE, and classifies the result as:

- `RESOLVED_TO_GATE1`;
- `ADVANCED_TO_DIFFERENT_BLOCKER`; or
- `NO_PROGRESS_SAME_BLOCKER`.

`NO_PROGRESS_SAME_BLOCKER` is a failed repair gate.

`ADVANCED_TO_DIFFERENT_BLOCKER` is not automatic merge authority. Before merge, classify the new blocker. If it belongs to the same repair family, expand the repair and rerun the candidate rehearsal. If it is a materially different generic family or a genuine historical/owner boundary, record that classification explicitly before deciding whether the repair PR is complete.

This gate exists specifically to prevent the St. Bonaventure pattern of merge -> current-main refresh -> census -> proposal -> adjacent defect discovery.

## 5. Research/checkpoint transport

The permanent Research transport uses immutable Git-part payloads. The ordinary form is:

```text
kind = git_base64_parts
commit_sha = exact immutable commit
path_prefix = exact part prefix
part_count = exact expected count
sha256 = exact reconstructed Research Freeze SHA-256
```

For large text-heavy Research Freezes, connector-originated lanes may use the lossless compressed representation:

```text
kind = git_gzip_base64_parts
commit_sha = exact immutable commit
path_prefix = exact part prefix
part_count = exact expected count
sha256 = exact reconstructed Research Freeze SHA-256
```

The gzip layer is transport representation only. The runner base64-decodes the Git parts, losslessly decompresses the compressed form when selected, reconstructs the exact original ZIP outside the tracked worktree, verifies the original ZIP SHA-256, requires exactly the six package members, and only then passes that unchanged file to the existing permanent commands.

Reconciliation JSON payloads are exact request-commit files with SHA-256 bindings.

Large Research artifacts are not copied blindly into control state. The control branch preserves identities, hashes, exact small sidecars, and durable output checkpoints.

## 6. Stage 1 request

`STAGE1_INVENTORY` is read-only with respect to basketball repository branches.

The runner:

1. authenticates current protected `main`, predecessor control state, request identity, and replay status;
2. durably accepts the request;
3. reconstructs the exact Research Freeze and optional reconciliation specs;
4. creates an isolated runner-local `data/<school>-onboarding` worktree at exact current main;
5. invokes unchanged `tools/implementation_stage1_inventory.py`;
6. persists exact `.onboarding/<school>/stage1-reconciliation.json` plus request/reconciliation sidecars under a hash-bound Stage 1 checkpoint;
7. returns global control to IDLE.

A blocked Stage 1 inventory may be checkpointed honestly; it does not authorize Phase 0.

A failed accepted request is not replayable. Explicit recovery is required before normal progression resumes.

### Ordinary startup continuation

For an explicitly authorized ordinary startup through first census, the
`STAGE1_INVENTORY` request may opt in to
`phase_continuation.kind=ORDINARY_STAGE1_TO_CENSUS_V1` with distinct
`phase0_request_id` and `census_request_id` and the exact already-authorized
`history_scope` object. The inventory itself remains read-only; no Phase 0
authority flag is permitted on it. The scheduling spec is not an inference
of historical scope, a shared-reference maintenance authorization, or a gate.

Only durable PASS with zero blockers, unchanged protected main, an idle safe
controller and an absent onboarding target permits the helper to queue the
ordinary guarded Phase 0 child. It authenticates the archived request,
manifest, exact reconciliation report and all sidecars, and transports the
same Freeze and reconciliation payloads plus the explicitly bound scope.
A blocked inventory ends the chain. Phase 0 must independently reproduce
Stage 1 PASS using its existing permanent command before preparing and
publishing under the ordinary mutation lock, write-ahead and CAS contract.
Fresh Phase 0 verification then permits the existing
`PHASE0_TO_STAGE2_CENSUS_V1` read-only child. No recommendations or owner
gates are automated by this startup spec. A pre-existing target, changed
authority or conflicting pending request stops the chain; no replay.
Legacy requests without the opt-in remain unchanged.

## 7. Phase 0 request and global lock

`PHASE0` requires a hash-bound PASS Stage 1 checkpoint from the same current protected main and Research Freeze.

The mutation sequence is:

```text
IDLE
→ request authenticated
→ global lock durable
→ fresh current-main Stage 1 PASS
→ isolated permanent Phase 0 preparation
→ exact Integration Freeze captured
→ write-ahead authority durable
→ create-once target ref CAS
→ durable successor checkpoint
→ lock release
→ IDLE
→ fresh-runner verification
```

The target is exactly:

```text
data/<school_key>-onboarding
```

The request's `history_scope.start_season` is a machine-format field, not the
human-facing compact scope label. It must be one canonical consecutive-season string
`YYYY-YYYY` (for example `1973-1974`, not `1973-74` or `1973-74+`).
Request validation rejects malformed or non-consecutive values before Phase 0 enters
transactional execution.

Normal Phase 0 refuses a pre-existing target branch. It never silently overwrites or force-adopts an existing onboarding branch.

The permanent Phase 0 command owns the commit/tree. Remote orchestration does not incrementally edit the target branch through GitHub file APIs. The Phase 0 path contract permits the target school's exact `program-top-level-scope.csv` row to change when—and only when—the frozen six-file package carries a different accepted scope expression; that target-row reconciliation is part of the school onboarding transaction, not a separate maintenance workflow.

## 7A. Control Center-authorized pre-publication scope supersession

`PHASE0_SCOPE_SUPERSESSION` is an exceptional serialized mutation for a school whose
ordinary Phase 0 already exists but whose public history scope is explicitly superseded
by the owner before first publication. It requires explicit Control Center authorization
bound to one hash-bound supersession spec. It is not a generic way to revise Research,
and it is not the post-publication correction workflow.

The request binds the immutable original Research Freeze identity, exact current
protected main, exact existing onboarding predecessor, prior Phase 0 successor,
current fresh-verified successor, superseded Integration Freeze/semantic hashes, new
scope metadata, exact excluded source-game IDs/counts, and the Control Center-approved
spec hash. No Stage 2, owner-gate, release, venue-maintenance, or recovery authority may
be bundled into the request. Its `history_scope.start_season` uses the same canonical
consecutive `YYYY-YYYY` validation as ordinary Phase 0.

The runner acquires the global mutation lock, reauthenticates the original Research
Freeze without rewriting it, derives the candidate package from the exact onboarding
predecessor, requires the scope-derived deletion set to equal the authorized IDs
exactly, and proves every retained source-game semantic row unchanged. Supporting
opponent counts/ranges and conference rows are regenerated mechanically; a school venue
may be removed only when the spec names it and no retained game uses it. Provisional
venue IDs absent from current main are cleared so unchanged ordinary Phase 0
reconciliation allocates current-main-safe IDs.

The derived candidate is then passed through unchanged permanent Stage 1 and ordinary
`stage_research_portfolio.py` Phase 0 against current protected main. The resulting
tree receives a fresh Integration Freeze augmented with the supersession audit chain.
That exact current-main-rebased tree is committed as a child of the existing onboarding
predecessor and published only through expected-predecessor CAS. Standard create-once
Phase 0 and post-publication correction invariants are not weakened.

Write-ahead preserves the spec, proof, Stage 1 result, exact Integration Freeze,
candidate/package hashes, predecessor, prepared tree, changed paths/file hashes, and
superseded authority hashes. Recovery may adopt only an exact prepared publication.
Fresh verification independently reconstructs the candidate and permanent Phase 0 tree
from the predecessor/spec/original Research transport and requires exact tree, proof,
freeze, semantic snapshot, package and changed-file equivalence before recording
`remote_phase0_scope_supersession_equivalence=PASS`.

All earlier checkpoints remain immutable audit evidence. Every prior Stage 2 decision
universe is stale after scope supersession; Stage 2 must restart with a fresh census
bound to the new successor. Owner Gate 1 is not created by this operation.

### 7A.1. Exceptional zero-deletion post-seal widening (candidate policy extension)

Before first publication only, a strictly wider top-level scope may be authorized
from an exact independently verified sealed-apply predecessor. This exception is
limited to complete-institutional history and requires a separately recorded
Control Center **live execution** authorization, bound to the exact owner scope,
immutable draft-spec bytes, approved protected-main runtime, held release and
fresh-verified sealed predecessor. A tooling-development authorization, release
hold, rehearsal fixture or original draft specification is not live authority.

Unlike the existing narrowing route, this mode requires zero source deletions,
zero dropped venue relationships and an exact strictly positive newly eligible
source-game ID set. All source rows and conference relationships must survive,
including previously approved source corrections. Only scope metadata and
mechanical derived representation changes may be made during Phase 0. The
original Freeze and prior sealed tree remain immutable. The old sealed decision
archive and its independent Gate 1 verification must be authenticated and bound
into the new Integration Freeze as carry-forward historical evidence, not a
reusable gate approval. The target's current main must still be unpublished.
The historical main and separately approved new runtime must be explicitly bound.

The existing global lock, write-ahead, expected-predecessor CAS, exact recovery
classification and fresh independent tree replay remain mandatory. The prior
Preview, Gate 1 seal and any release authority are stale. A fresh Stage 2 census
and exact decision-equivalence challenge must carry every unchanged historical
judgment forward, distinguish actual scope-dependent deltas from unchanged
evidence, and stop on unexplained drift. A fresh owner approval/seal, exact
Preview, Gate 2 and independent Production proof remain mandatory. No historical
decision may be inferred from an eligibility change. The scope-only publication
rebuild is not a substitute for that fresh Stage 2 decision-equivalence proof.

This extension may not be merged or used for live execution until the Control
Center accepts exact candidate validation and explicitly authorizes the guarded
tooling merge; live school execution is a separate authorization.

## 7B. Control Center-authorized venue identity maintenance\n
`VENUE_IDENTITY_MAINTENANCE` is a serialized tracked-mutation operation for one already
authorized duplicate physical-venue reconciliation or exact in-place geography correction
that changes existing shared/published state. Geography correction preserves the venue ID,
venue key, and physical identity; it updates only registry-backed canonical/published
geography and must preserve literal source assertions and documentary site evidence. The
operation is not a substitute for normal Phase 0 registration of a genuinely new
target-school venue.

The request is bound to exact protected-main SHA, predecessor control state/hash, school
context, a dedicated `maintenance/<school>-...` target branch, one hash-bound JSON spec,
the repository path where that spec will be preserved, the exact expected permanent-tool
plan SHA-256, and explicit `CONTROL_CENTER_EXPLICIT` authorization bound to the same spec
hash. No Phase 0, Research, Stage 2, owner-gate, release, recovery, or merge authority may
be smuggled into the request.

The runner:

1. requires the maintenance target to be absent or still exactly at request-bound current main;
2. acquires the one-active-Implementation global mutation lock;
3. materializes the exact spec from the accepted control request;
4. writes that spec under `data/reconciliation/venue-identity-maintenance/`;
5. invokes unchanged `tools/venue_identity_transaction.py plan` and requires the exact
   authorized plan hash with zero blockers;
6. invokes unchanged sealed-plan `apply`, including repository validation and deterministic
   site-data refresh;
7. rejects every changed path outside the permanent transaction's fixed global surfaces,
   planner-reported school venue files, the exact spec path, and deterministic
   `site/data/*.json` outputs;
8. prepares exactly one child of current protected main and writes complete changed-path/file
   hashes plus spec/plan/apply-result sidecars into durable write-ahead;
9. publishes only the dedicated maintenance branch through create-once/existing-ref CAS; and
10. finalizes a durable successor checkpoint.

A separate fresh runner reconstructs the exact spec from durable control state, reruns the
same permanent plan/apply against the same protected-main parent, and requires the exact same
successor tree, changed paths, file hashes, deletion set, plan bytes, and apply result before
recording `remote_venue_maintenance_equivalence=PASS`.

The remote operation never edits or pushes protected `main`, creates a pull request, merges,
or performs Production proof. After fresh verification, the school Implementation chat uses
its authenticated GitHub connector to create/review/merge the dedicated maintenance PR under
normal protected-main rules, then reruns the complete Stage 1 inventory on refreshed main.

## 7B. Fail-closed Stage 2 current-main refresh

`STAGE2_CURRENT_MAIN_REFRESH` is a narrow serialized representation operation for an
already-in-Stage-2 `data/<school>-onboarding` branch when protected `main` has
advanced and the stale target would otherwise evaluate against obsolete canonical or
shared project state.

It is not a second Phase 0 and does not recreate, replace, or mutate the immutable
Research Freeze or Integration Freeze. It authenticates the existing Phase 0 authority,
any supported opponent-display successor, and any earlier refresh successor, then binds
the exact current onboarding predecessor and exact protected-main SHA.

This refresh does not require a separate Control Center authorization when it is invoked inside an already-authorized school Stage 2 phase and the permanent changed-path proof below establishes a disjoint mechanical refresh with no historical/shared authority conflict. A Control Center stop is required only for overlapping path populations, ambiguous/diverged state, or changed historical/shared meaning.

For request validation, school-lane delegated refresh uses
`current_main_refresh_authorization.authority_kind=SCHOOL_STAGE2_DISJOINT_DELEGATED`
with `approved=true` and a nonempty basis identifying the existing Stage 2 authority.
Legacy exact Control Center grants remain valid as
`authority_kind=CONTROL_CENTER_EXPLICIT`. In either case, the authority label never
substitutes for the permanent disjoint-path proof below; overlap or ambiguity still fails
closed.

Automatic refresh is permitted only when the Git changed-path population from the exact
merge base to the onboarding target is disjoint from the changed-path population from
that same merge base to current protected `main`. Protected main also must not have
changed `schools/<school>/...` for the in-flight target. Any overlapping path is a
STOP requiring explicit reconciliation; the operation must never guess how to merge
shared-reference or school-package changes.

For the disjoint topology, the runner:

1. proves the prior target authority and unchanged Integration Freeze / semantic guard;
2. computes and records the exact target-only and main-only path populations;
3. prepares an actual two-parent merge commit with parents
   `[exact onboarding predecessor, exact protected main]`;
4. proves every target-only path and all six target package members remain byte-identical;
5. imports exactly the intervening protected-main path population;
6. reruns repository validation and the semantic-drift guard;
7. writes durable refresh proof and write-ahead under the global mutation lock;
8. publishes the prepared merge by expected-predecessor CAS;
9. independently reconstructs the merge tree on a fresh runner and requires exact-tree,
   parent, path, package-hash, semantic, and validation equivalence.

The fresh-verified successor kind is
`REMOTE_IMPLEMENTATION_STAGE2_CURRENT_MAIN_REFRESH_SUCCESSOR`. A later
`STAGE2_CENSUS` must bind that exact successor and its independent PASS verification.
The refresh may be chained after another fresh-verified refresh using immutable successor
authority. It creates no Owner Gate 1 authority and does not carry forward a stale Stage 2
decision universe by assertion: Stage 2 must regenerate from the refreshed target.

### Ordinary Phase 0 -> Stage 2 census continuation

An expressly authorized ordinary startup phase may include the read-only first
Stage 2 census. The ordinary `PHASE0` request may opt in using
`phase_continuation.kind=PHASE0_TO_STAGE2_CENSUS_V1` and one distinct future
`census_request_id`. No additional fields or owner-gate authority are permitted
in that specification. Legacy requests without the opt-in are unchanged.

Only after the ordinary Phase 0 verifier durably records fresh equivalence
PASS may the existing continuation helper queue the ordinary
`STAGE2_CENSUS` child. It checks the exact archived request hash, complete
successor manifest, independent verification, unchanged main and target, idle
control, absence of a conflicting pending request and unused child identity.
The child binds the original Phase 0 successor and Integration Freeze and
semantic snapshot hashes. Ordinary request validation, control CAS, dispatch
and independent census verification still apply. A duplicate is not replayed;
an authority change stops the chain. The child carries only read-only census
authority and terminates at the ordinary census result. It neither creates a
recommendation map nor grants Gate 1, repair, or release authority.

This opt-in does not automate earlier startup steps, expansion or correction
startup, or recovery of a failed Phase 0 transaction.

### 7B.1 Repository-owned refresh -> census -> proposal continuation

When the current-main refresh exists only because a generic tooling repair advanced
protected main and the previously authenticated Stage 2 decision universe plus exact
recommendation map are expected to remain unchanged, the refresh request may carry one
optional hash-bound `phase_continuation` object.

The continuation is scheduling authority only. It does not combine the guarded operations,
skip fresh verification, or create Owner Gate 1 authority. It contains:

- `kind=STAGE2_REFRESH_CENSUS_PROPOSAL_V1`;
- exact future census and proposal request IDs;
- the exact previously authenticated decision-universe SHA-256 expected after refresh;
- an exact path/SHA-256 recommendation-map reference; and
- when already authorized, an optional exact historical-game-type challenge reference.

Before any refresh mutation, the runner proves the continuation's referenced map/challenge
bytes exist at the exact refresh request commit and match their hashes.

After the ordinary `STAGE2_CURRENT_MAIN_REFRESH` reaches independent fresh PASS, the
protected-main runtime executes
`tools/remote_implementation_stage2_continuation.py`. That helper authors the next
ordinary `STAGE2_CENSUS` request against the exact fresh-verified refresh successor.
The new request is committed normally on the control branch. For an ordinary external
connector/user push, the existing `push` event starts the guarded runner. When the helper
itself is running inside GitHub Actions, its control-branch push is authenticated by the
workflow's `GITHUB_TOKEN`, whose ordinary push event does not recursively create another
workflow run. In that case only, after the exact control-ref CAS succeeds, the helper
explicitly dispatches the same `remote-implementation.yml` workflow on
`control/remote-implementation`. Dispatch failure is fail-closed. This is scheduling
transport only: it does not alter request bytes, fresh-verification requirements, owner
authority, concurrency, or any guarded operation boundary.

After that census reaches independent fresh PASS, the helper continues only when:

- census status is exactly `CAPABILITY_CENSUS_READY`; and
- the regenerated decision-universe SHA-256 equals the continuation's exact expected hash.

Only then does it author the ordinary exact-map `STAGE2_PROPOSAL_REHEARSAL` request.
Any changed universe, blocked census, changed protected main, payload mismatch, moved target,
stale control predecessor, or failed verifier stops the automatic chain before proposal.

Thus the chain remains:

`refresh + fresh verify -> census + fresh verify -> proposal + fresh verify`

with the same durable requests, checkpoints and independent verifiers as before. The
difference is only that the repository, rather than the owner/chat, schedules the two
deterministic child requests.

This path is deliberately narrow. It is for carry-forward after tooling-only main
advancement where the exact historical decision universe/map are expected unchanged.
A newly discovered historical challenge, changed recommendation, changed decision universe,
shared/global mutation, recovery state, or owner gate remains an explicit stop.

## 8. Stage 2 capability census request

`STAGE2_CENSUS` is read-only with respect to tracked basketball state and stops at the permanent coordinator's first discovery boundary.

The request binds the exact current protected-main SHA, exact existing onboarding branch and SHA, exact Phase 0 successor manifest path/hash, exact Integration Freeze SHA-256, and exact source-game semantic snapshot SHA-256. A changed or missing onboarding head is a STOP.

When the request-bound onboarding SHA is still the exact Phase 0 successor, the original Phase 0 authentication path remains unchanged.

When an already-authorized, independently fresh-verified `STAGE2_OPPONENT_DISPLAY_NORMALIZE` operation has published a later onboarding successor, a new census request must additionally bind that exact opponent-display successor manifest through `stage2_opponent_display_successor.path/sha256`. The census authenticator then proves the complete Phase 0 → display-successor chain rather than requiring the older Phase 0 commit to remain the branch head. This compatibility is specific to the productionized opponent-display repair; it is not a generic later-head escape hatch.

For that later-head path the runner must authenticate all of the following before accepting the census request:

- the Phase 0 successor, write-ahead, Integration Freeze, semantic snapshot, and all six Phase 0 package-member hashes at the exact Phase 0 commit;
- the bound opponent-display successor kind/operation, exact Phase 0 predecessor, exact request target SHA/tree, successful repository validation, completed transaction, and successful existing-ref CAS publication;
- the actual Git target commit has exactly one parent equal to the Phase 0 successor and its complete Git diff equals the display successor's declared changed-path set;
- changed paths are a nonempty subset of only `schools/<school>/opponents.csv` and `schools/<school>/source-games.csv`;
- the display write-ahead and field-level proof match the successor, with zero opponent-key changes, zero literal-evidence changes, and zero non-name source-game field changes;
- the independent `REMOTE_IMPLEMENTATION_STAGE2_OPPONENT_DISPLAY_VERIFICATION` for the same request/predecessor/successor is present and records semantic-drift `PASS`, tracked Stage 2 mutation `NONE`, and `remote_stage2_opponent_display_equivalence=PASS`;
- every changed display file matches the successor's exact post-change SHA-256; and
- every untouched member of the six-file school package remains byte-identical to its Phase 0 Integration Freeze hash.

A blank or malformed successor binding, changed predecessor, unrelated Git path, altered historical field, failed fresh verification, or unproved package byte is a STOP.

After that authority authentication, the runner restores only the exact ignored `.onboarding/<school>/integration-freeze.json` required by the permanent Stage 2 coordinator. It does not regenerate Integration Freeze and does not copy arbitrary historical `.onboarding` state.

It then invokes unchanged:

```bash
python tools/implementation_stage2.py <school>
```

inside an isolated worktree at the exact onboarding SHA. Before and after execution it records HEAD/tree and a complete non-ignored worktree status. Success requires:

```text
TRACKED_STAGE2_MUTATION = NONE
```

The runner persists only the defined discovery artifacts emitted by that invocation when present: `implementation-stage2-status.json`, `implementation-stage2-capability-census.json`, `plan.json`, `review.csv`, and `review.md`. The checkpoint records exact and runner-path-normalized SHA-256 values, permanent-command exit code, Stage 2 status, preflight counts, decision-universe SHA, capability-census status/topology, exact onboarding tree, Phase 0 authority hashes, and the tracked-mutation proof.

A normal result is either:

- `CAPABILITY_CENSUS_READY`; or
- an honest permanent-tool `BLOCKED` checkpoint.

A permanent Stage 2 blocker is durable discovery evidence, not a remote-execution failure. An accepted request that fails before a durable checkpoint remains non-replayable and requires explicit `RECOVER`, using the same read-only recovery boundary as Stage 1.

Fresh verification reconstructs the same onboarding SHA and exact Integration Freeze, reruns unchanged `implementation_stage2.py <school>`, requires the same decision-universe SHA and capability-census semantics, and again proves no tracked mutation. Exact artifact bytes must match when deterministic; the only permitted normalized equivalence is replacement of the fresh runner's absolute repository path with the explicit `<REPO>` token.

`STAGE2_CENSUS` itself does **not** authorize tracked Stage 2 repairs, recommendation-map submission, `--map`, proposal rehearsal, `OWNER_GATE_1_READY`, owner approval, sealing/apply, Preview, or release. A separate exact-map `STAGE2_PROPOSAL_REHEARSAL` request is required after blocker-free Stage 2 authority and a mature recommendation map exist.

### Stage 2 opponent-display normalization mutation

`STAGE2_OPPONENT_DISPLAY_NORMALIZE` is the sole productionized remote tracked Stage 2 repair. It is not a generic repair executor. It may run only when an exact prior `STAGE2_CENSUS` checkpoint is `BLOCKED` solely by deterministic historical opponent-display conflicts, with zero warnings and zero owner decisions.

The request binds the exact current protected-main SHA, existing onboarding branch and predecessor SHA, authoritative Stage 2 census checkpoint path/hash, Integration Freeze SHA-256, semantic snapshot SHA-256, and an authority boundary that excludes Phase 0, recovery, owner gates, release, and unrelated Stage 2 work. A changed onboarding head is a STOP.

The runner uses the real global mutation lock and executes this sequence:

```text
IDLE
→ exact request/census/Freeze authenticated
→ global Implementation lock durable
→ isolated exact predecessor worktree
→ permanent normalizer dry-run with --sync-source-games --limit-source-games-to-opponent-changes
→ exact census blocker-key equality + ambiguous-key count zero
→ permanent normalizer --sync-source-games --limit-source-games-to-opponent-changes --apply
→ representation-only field proof + semantic-drift PASS
→ repository validation
→ exact prepared commit/tree/diff
→ write-ahead authority durable
→ existing onboarding ref predecessor→prepared CAS
→ unchanged implementation_stage2.py <school> regeneration without --map
→ durable successor + lock release → IDLE
→ fresh-runner equivalence verification
```

The permanent helper, not the remote runner, chooses the authoritative display. The mutation boundary is exact:

- only `schools/<school>/opponents.csv` and `schools/<school>/source-games.csv` may change;
- `opponents.csv` may change only `canonical_opponent_name`;
- `source-games.csv` may change only `normalized_opponent_name`;
- opponent keys, literal source opponent labels, raw text, game identity, dates, scores/results, H/A/N, venues/locations, game type/postseason fields, and every other column must remain unchanged;
- the Integration Freeze semantic guard must be `PASS` before and after;
- the dry-run key population must equal the complete bound census blocker population exactly. A broader proposal is a STOP, not opportunistic cleanup.
- guarded source-name synchronization is restricted to the keys whose opponent names change in that exact census. Historical source-only display variants for other keys remain byte-identical; the general-purpose normalizer's unscoped default remains unchanged.

Before publication, write-ahead state preserves the exact request, lock, census binding, target predecessor, prepared commit/tree, changed paths/file hashes, normalization report, field-level proof, Integration Freeze/semantic hashes, and semantic-drift proof. Publication is an expected-head CAS on the already-existing onboarding ref; unrestricted force updates are forbidden.

Recovery reuses the ordinary mutation classifier. `PREPARED_NOT_PUBLISHED` may be abandoned by explicit recovery; `PUBLISHED_NOT_FINALIZED` may be adopted only when the target is the exact prepared commit and all write-ahead/field proofs match, after which Stage 2 is regenerated before completion. Any other target is `DIVERGED_STOP`.

Fresh verification independently reauthenticates the original census request, reproduces the permanent normalizer dry run from the predecessor, recomputes the predecessor→prepared field proof, authenticates/restores the exact Integration Freeze, confirms semantic drift remains `PASS`, reruns unchanged Stage 2 without `--map`, compares exact/normalized discovery artifacts, and verifies no further tracked mutation.

This operation authorizes no recommendation map, proposal rehearsal, `OWNER_GATE_1_READY`, Gate 1, sealed apply, Preview, release, or arbitrary Stage 2 repair.

### Explicit ordinary census/display/recensus continuation

An ordinary initial `STAGE2_CENSUS` may opt in with
`phase_continuation.kind=STAGE2_CENSUS_DISPLAY_RECENSUS_V1`,
`initial_census_request_id` (the census itself), and distinct
`display_request_id` and `recensus_request_id`. This binds one separately
authorized ordinary repair batch; it does not grant mutation authority to
the census. After independent census verification, the helper may queue
the existing guarded display normalization request only for a direct
ordinary Phase 0 census with nonempty exclusively display-conflict blockers,
zero warnings and zero decisions. It authenticates the current state,
exact archived parent, census manifest/status and verification, unchanged
main/target and the permanent census/Freeze authenticator. Other blockers,
corrections, expansion, current-D1, registered-key and refresh successors
remain outside this automatic route.

After the existing independent repair verification, an exact archived
initial census and verified successor authorize one ordinary read-only
census child against the new target. No continuation spec is carried into
that final census. Neither repeated repair nor recommendation-map creation,
Gate 1 or publication is authorized. Legacy requests are unchanged.
The initial ordinary startup specification (and ordinary Phase 0 census
specification) may include this exact nested object as `display_continuation`.
All five Stage 1/Phase 0/census/display/recensus IDs must be distinct;
the nested initial census ID must equal the startup census ID. Used future
repair IDs stop scheduling. The helper transports the nested object unchanged
through the ordinary Phase 0 and initial census requests; their immediate
authorities remain unchanged. Without this explicit optional spec, startup
still ends at the first census. The final recensus never carries the spec.

### Stage 2 proposal rehearsal request

`STAGE2_PROPOSAL_REHEARSAL` is read-only with respect to tracked basketball state. It exists only to authenticate one exact blocker-free Stage 2 authority record and one exact recommendation-map payload, then invoke the unchanged permanent coordinator through its existing `--map` path.

The request binds:

- exact current protected-main SHA;
- exact existing onboarding branch and SHA;
- exact blocker-free Stage 2 census checkpoint or post-repair successor path/hash;
- exact Integration Freeze SHA-256 and semantic snapshot SHA-256;
- exact decision-universe SHA-256;
- exact recommendation-map path in the request commit and exact map SHA-256;
- explicit proposal-rehearsal authority with Owner Gate 1, Owner Gate 2, fill/seal/apply, release, and unrelated tracked-repair authority absent.

The recommendation map is immutable request transport. The runner verifies its bytes/hash and never derives, rewrites, completes, or interprets recommendation actions. The permanent `validate_decision_map` path inside `implementation_stage2.py` remains the only map schema/completeness/action authority.

For All-History expansion successors, the inner disposable rehearsal also transports
the **original immutable Integration Freeze**, not a manufactured replacement.
A productionized opponent-display normalization may legitimately change the
committed `opponents.csv` and `source-games.csv` display-name columns after
the original Freeze. The nested `onboard_school.copy_repository` guard must
independently prove that exact committed, scoped representation successor:
frozen six-file predecessor hashes, bounded first-parent/disjoint-merge
ancestry, clean tracked package, no other committed changed paths, unchanged
non-display columns, canonical names supported by established project
opponent-display authority, and source-name synchronization only for changed
opponent keys. Any uncommitted, historical/semantic, unsupported-name,
source-only, or broader package mutation continues to fail closed. This is
a package-transport compatibility proof and does **not** change the original
Freeze or grant new historical, Gate 1, or publication authority.

A future All-History expansion Integration Freeze always freezes the deterministic
supplemental-venue census, including automatic reuse of a registered global
venue without an explicit sidecar. The sidecar remains optional and supplies
explicit reconciliation choices only when needed. Older, immutable no-sidecar
Freezes with a null census can use the bounded legacy guard solely for a
hash-proven automatic registered-venue reuse: exact Phase 0 ancestry, the
frozen supplemental population, unchanged inherited venues, exact registry IDs
and deterministic note suffixes, and byte-identical frozen venue reconstruction.
It never confers historical, shared-reference, or owner-gate authority.

The runner authenticates the request-bound Stage 2 authority, restores only the exact ignored `.onboarding/<school>/integration-freeze.json`, creates an exact worktree at the request-bound onboarding SHA, and invokes current production runtime tooling conceptually as:

```bash
python <runtime>/tools/implementation_stage2.py <school> --repo <exact-target-worktree> --map <exact-map>
```

Basketball/package bytes come from the exact target worktree. Permanent tooling comes from the current production runtime checkout. Stale tool copies embedded in an older onboarding commit are not executed.

Before and after the permanent invocation, the runner proves exact HEAD/tree stability and a clean non-ignored worktree. The required result is:

```text
TRACKED_STAGE2_MUTATION = NONE
```

No target-branch push or tracked-mutation CAS exists for this operation.

A normal permanent result is either:

- `OWNER_GATE_1_READY`, meaning only that the exact recommendation map survived the permanent disposable proposal rehearsal; or
- `BLOCKED`, preserving the permanent failure evidence without synthesizing a replacement outcome.

The durable checkpoint preserves, where generated: the exact recommendation map, Stage 2 status/capability census, plan, review CSV/Markdown, site-gate diagnostic, permanent proposal-rehearsal summary, approved-plan-hash preview, action/changed-path counts, exact and normalized artifact hashes, runtime tool hash/current-main commit, Stage 2 authority binding, Integration Freeze/semantic bindings, decision-universe hash, and tracked-mutation proof.

A malformed/incomplete/stale recommendation map, invalid action, proposal-apply failure, site/releaseability gate failure, or other permanent coordinator stop is a **PERMANENT PROPOSAL REHEARSAL BLOCKED** result when the permanent status artifact is successfully produced. Failure before a durable permanent result—such as payload hash mismatch, changed target ref, authority tampering, or runner/tool execution failure—is a **REMOTE EXECUTION FAILURE** and uses the existing non-replayable accepted-request recovery model.

Fresh verification independently reauthenticates the same target SHA, Stage 2 authority, Integration Freeze, semantic snapshot, decision universe, and map bytes; reruns unchanged `implementation_stage2.py --map`; reproduces the same permanent status, approved-plan-hash preview when present, site/capability semantics, and exact/normalized artifact set; and again proves no tracked mutation.

`OWNER_GATE_1_READY` is not owner approval. This operation does not authorize filling, sealing, or applying the real review; Owner Gate 1 approval; Preview; Owner Gate 2; merge; Production proof; or arbitrary Stage 2 tracked repair.


### Stage 2 Owner Gate 1 fill request

`STAGE2_GATE1_FILL` is read-only with respect to tracked basketball state. It exists only after the owner has explicitly approved one exact proposal that already has a durable `OWNER_GATE_1_READY` checkpoint and independent fresh-runner proposal equivalence `PASS`.

The request binds:

- exact current protected-main SHA;
- exact existing onboarding branch, SHA, and proposal-bound tree;
- exact `OWNER_GATE_1_READY` proposal checkpoint path/hash;
- exact independent proposal-verification artifact path/hash;
- exact Integration Freeze and semantic snapshot SHA-256 values;
- exact decision-universe SHA-256;
- exact recommendation-map SHA-256;
- exact approved-plan preview hash;
- an explicit `owner_gate_1_approval` object whose proposal-checkpoint, decision-universe, recommendation-map, and approved-plan-preview bindings exactly equal the request;
- explicit `stage2_gate1_fill=true` and `owner_gate_1=true`, with Phase 0, census, opponent-display repair, proposal rehearsal, reconciliation diagnostic, recovery, Owner Gate 2, and release authority absent.

The runner independently authenticates both the proposal checkpoint and its fresh verification, reauthenticates the proposal's original Stage 2/Integration Freeze authority, recovers the exact checkpointed `plan.json`, unfilled `review.csv`, and recommendation map, and restores them only as ignored onboarding state inside an exact target worktree.

It then invokes current production runtime tooling conceptually as:

```bash
python <runtime>/tools/onboarding_hardening.py fill-review <school> \
  --repo <exact-target-worktree> \
  --review-file <checkpointed-review> \
  --map <checkpointed-map>
```

Success requires the permanent command to reproduce the exact proposal action counts and decision count, populate every review decision and resolution basis, preserve the exact decision-ID set, and leave target HEAD/tree and non-ignored worktree state unchanged. The durable checkpoint stores the exact filled review bytes/hash, source review hash, exact plan/map bytes and hashes, owner-approval hash, proposal/verification bindings, action counts, decision-ID-set hash, runtime tool hash, and tracked-mutation proof.

Fresh verification repeats the same authority checks and permanent fill on an independent runner and requires exact filled-review SHA-256, action counts, decision count, decision-ID-set SHA-256, runtime tool hash, and tracked-mutation proof.

This is a **fill-only** boundary. It does not run pre-seal rehearsal, cryptographically seal Gate 1, apply the sealed plan, mutate the onboarding branch, create Preview, approve Gate 2, merge, or release.

#### Repository-owned post-Gate-1 continuation

After the owner has explicitly approved the exact Gate 1 packet, the ordinary
`STAGE2_GATE1_FILL` request may carry one optional
`phase_continuation.kind=STAGE2_GATE1_FILL_TO_APPLY_V1` object with exact future
request IDs for pre-seal, seal, and sealed apply.

This continuation is scheduling authority only. The fill request remains the only
request that may carry `owner_gate_1=true`, and the continuation cannot appear on a
proposal request or otherwise originate before explicit Gate 1 approval.

The repository then advances only through fresh-verified durable boundaries:

1. fresh Gate 1 fill PASS queues the ordinary `STAGE2_PRESEAL_REHEARSAL` request;
2. fresh pre-seal PASS queues the ordinary `STAGE2_GATE1_SEAL` request only when the
   durable result is exactly `READY_TO_SEAL`;
3. fresh cryptographic seal PASS queues the ordinary `STAGE2_SEALED_APPLY` request;
4. sealed apply retains its ordinary mutation lock, write-ahead, expected-predecessor
   CAS publication, recovery model, and independent fresh verification.

Actions-authored child requests use the same guarded post-CAS `workflow_dispatch`
transport described for refresh -> census -> proposal above; ordinary external pushes
continue to use the normal push trigger.

Each child request binds the exact checkpoint and verification artifact created by the
prior operation. The owner approval hash, decision universe, recommendation map,
approved-plan preview, filled review, decision-ID set, and final approved-plan hash are
therefore carried only through ordinary authenticated checkpoint authority, not copied
from conversational state.

A changed protected main, moved target, failed fresh verifier, `BLOCKED` pre-seal,
binding mismatch, recovery condition, or other existing guard stops the chain. This
continuation never creates new historical authority and never crosses Owner Gate 2.

**Bounded post-repair resumption:** A replacement pre-seal request may reach an
independently fresh-verified `READY_TO_SEAL` checkpoint after an independently
verified `BLOCKED` pre-seal in the same exact owner-approved Gate 1 lineage.
If the replacement itself omitted `phase_continuation`, the repository-owned
continuation helper may resume only through one of two fail-closed topologies:

- the originally authorized child pre-seal itself was independently verified
  `BLOCKED`, and neither original seal nor apply request was ever used; or
- the originally authorized child pre-seal was independently verified
  `READY_TO_SEAL`, its original seal completed with fresh verification, its
  original apply is durably abandoned with write-ahead
  `PREPARED_NOT_PUBLISHED`, the target head never moved, and the replacement's
  bounded `previous_control_state_commit` ancestry reaches a later consumed
  independently verified `BLOCKED` pre-seal against the same fill authority.
  Intervening ancestry entries may be independently fresh-verified
  `READY_TO_SEAL` replacement pre-seals created only because tooling repair or
  protected-main advancement required another current-main rehearsal; each such
  bridge must preserve the exact fill/target/hash authority and have no used or
  queued seal/apply child.

Both topologies require the original approved fill request/checkpoint/fresh
verification, unchanged target head/tree and complete historical/hash authority,
exact Gate 1 fill references, healthy IDLE/COMPLETE control state, and exact
checkpoint/request hashes throughout. The second topology additionally requires
the abandoned apply to remain unconsumed and its prepared parent/expected target
predecessor to equal the unchanged onboarding target. This is recovery from a
verified technical stop, not permission to invent a continuation for an
unrelated fresh pre-seal or to treat an abandoned apply as published.

The resumed seal and apply request IDs are deterministic new single-use IDs
suffixed to the exact replacement pre-seal request ID. Reused IDs, missing
original authorization, changed historical hashes, an unsafe lock/recovery
state, ancestry that does not reach a verified `BLOCKED` pre-seal within
the bounded walk, any READY bridge with a used/queued child, published/consumed
original apply, or a second active child fail closed. The ordinary seal/apply
commands, exact current-main binding, checkpoint validation, serialized lock,
write-ahead, CAS, and independent verification remain unchanged. The helper
never retries a previously accepted request, creates owner approval, or
continues into release preparation or Gate 2.



### Stage 2 pre-seal rehearsal request

`STAGE2_PRESEAL_REHEARSAL` is read-only with respect to tracked basketball state. It exists only after an exact `STAGE2_GATE1_FILL` checkpoint has completed as `FILLED` and its independent fresh-runner fill equivalence is `PASS`.

The request binds:

- exact current protected-main SHA;
- exact existing onboarding branch, SHA, and fill-bound tree;
- exact Gate 1 fill checkpoint path/hash;
- exact Gate 1 fill verification artifact path/hash;
- exact Integration Freeze and semantic snapshot SHA-256 values;
- exact decision-universe and recommendation-map SHA-256 values;
- exact approved-plan preview hash;
- exact filled-review SHA-256;
- exact decision-ID-set SHA-256;
- explicit `stage2_preseal_rehearsal=true`, with mutation, proposal, fill, diagnostic, recovery, Owner Gate 1, Owner Gate 2, and release authority absent.

The runner reauthenticates the entire Gate 1 fill authority chain, including the original explicit Owner Gate 1 approval. It restores the exact checkpointed Integration Freeze, plan, and filled review only as ignored onboarding state in an exact target worktree, then invokes current production runtime tooling conceptually as:

```bash
python <runtime>/tools/onboarding_hardening.py rehearse-review <school> \
  --repo <exact-target-worktree> \
  --plan-file <checkpointed-plan> \
  --review-file <checkpointed-filled-review>
```

The permanent command owns the disposable transaction and gate suite. The remote layer does not reproduce reconciliation or validation logic. It captures the permanent result as either:

- `READY_TO_SEAL` when the technical-readiness marker, approved-plan preview hash, changed-path count, and full gate suite pass; or
- `BLOCKED` when the permanent rehearsal itself exits nonzero.

A permanent `BLOCKED` rehearsal is durable technical evidence, not a remote-execution failure. Authority/hash drift, changed target refs, runtime failures, or tracked mutation remain remote-execution failures.

Before and after execution, target HEAD/tree and non-ignored status must remain unchanged. The durable checkpoint records the filled-review and approval bindings, runtime tool hashes, pre-seal status, changed-path count when available, normalized site-gate hash when emitted, tracked-mutation proof, and both raw/normalized rehearsal-log hashes as diagnostic evidence.

Fresh verification independently reauthenticates the same fill checkpoint and target SHA and reruns the same permanent rehearsal. Equivalence is determined only from stable structured technical-readiness facts: the `READY_TO_SEAL`/`BLOCKED` result, permanent-command exit code, approved-plan preview hash, changed-path count, normalized site-gate proof, runtime tool hashes, exact target tree, and tracked-mutation result. Those facts are hashed into a deterministic `equivalence_sha256`. Rehearsal-log hashes are not equivalence authority because disposable temp paths, warning paths, runner timing, and similar diagnostics may differ across otherwise equivalent runs. Raw and normalized log hashes remain preserved for audit and diagnosis, and normalization removes ephemeral `/tmp/<root>` basenames and unittest elapsed time where possible.

This operation supplies **technical readiness only**. It does not cryptographically seal Gate 1, run sealed apply, mutate the onboarding branch, create Preview, approve Owner Gate 2, merge, or release.



### Stage 2 Gate 1 seal request

`STAGE2_GATE1_SEAL` creates cryptographic Owner Gate 1 authority while remaining read-only with respect to tracked basketball state. It exists only after an exact pre-seal checkpoint is `READY_TO_SEAL` and its independent fresh-runner pre-seal equivalence is `PASS`.

The request binds:

- exact current protected-main SHA;
- exact onboarding branch, SHA, and pre-seal-bound tree;
- exact pre-seal checkpoint path/hash and independent verification path/hash;
- exact Integration Freeze and semantic snapshot SHA-256 values;
- exact decision-universe and recommendation-map SHA-256 values;
- exact technical approved-plan preview hash;
- exact filled-review SHA-256 and decision-ID-set SHA-256;
- exact prior Owner Gate 1 approval SHA-256;
- exact source pre-seal structured-equivalence SHA-256;
- explicit `stage2_gate1_seal=true`, with new Owner Gate 1 authority, Stage 2 fill/pre-seal mutation authority, recovery, Owner Gate 2, release, and sealed-apply authority absent.

The source pre-seal checkpoint may have been created before a later tooling-only protected-main advance. The seal operation therefore does not merely trust the old runtime result. After authenticating the complete prior Owner Gate 1/pre-seal chain, it re-runs the permanent `rehearse-review` suite on the request-bound current protected-main runtime against the same exact target SHA, plan, filled review, and Integration Freeze. Current-main sealing may continue only when that replay remains `READY_TO_SEAL` and reproduces the same approved-plan preview hash, changed-path count, normalized site-gate proof, and no tracked mutation.

Only then does the runner invoke the unchanged permanent seal path conceptually as:

```bash
python <runtime>/tools/onboard_school.py <school> --approve \
  --repo <exact-target-worktree> \
  --output-dir <ignored-seal-output> \
  --plan-file <checkpointed-plan> \
  --review-file <checkpointed-filled-review> \
  --approved-by project-owner
```

The final sealed `approved_plan_hash` is the real mutation authority for the later apply step. It is distinct from the deterministic technical preview hash because the real seal contains approval metadata, including its actual approval timestamp. The checkpoint preserves the exact `approved-plan.json` and `approved-review.md` bytes/hashes, approved-plan hash, approval metadata, source pre-seal authority, current-main pre-seal replay proof, permanent-tool hashes, exact target tree, and tracked-mutation proof.

Fresh verification must not mint a second seal with a new timestamp. Instead it independently:

1. reauthenticates the same pre-seal authority and exact target;
2. reruns the permanent pre-seal suite on current protected-main runtime;
3. verifies the current permanent `onboard_school.py` / `onboarding_plan.py` tool hashes;
4. verifies the checkpointed approved-plan cryptographic hash and input fingerprint;
5. reconstructs the exact approved plan from the checkpointed plan/review using the seal's own `approved_by` and `approved_at` metadata through permanent `approve_plan`;
6. reproduces the exact approved-plan bytes and approved-review rendering; and
7. again proves tracked basketball mutation remains `NONE`.

Only then may the verification record say `remote_stage2_gate1_seal_equivalence = PASS`.

This is a **seal-only** boundary. It creates the exact approved-plan authority but does not run `--apply`, archive sealed decisions into tracked basketball state, mutate the onboarding branch, create Preview, approve Owner Gate 2, merge, or release.



### Stage 2 sealed apply request

`STAGE2_SEALED_APPLY` is the tracked-mutation boundary that consumes one exact fresh-verified cryptographic Owner Gate 1 seal. Unlike fill, pre-seal, and seal, it is a serialized mutation operation: it acquires the one-active-Implementation global lock and must remain recoverable from durable write-ahead state.

The request binds:

- exact current protected-main SHA;
- exact existing onboarding branch, predecessor SHA, and seal-bound tree;
- exact Gate 1 seal checkpoint path/hash and independent seal-verification path/hash;
- exact final sealed `approved_plan_hash` and approved-plan file SHA-256;
- exact prior Owner Gate 1 approval SHA-256;
- exact Integration Freeze and semantic snapshot SHA-256 values;
- exact decision-universe and recommendation-map SHA-256 values;
- exact filled-review and decision-ID-set SHA-256 values;
- explicit `stage2_sealed_apply=true`, with new Owner Gate 1 authority, Gate 2 authority, release authority, unrelated Stage 2 mutation authority, and recovery authority absent.

The runner authenticates the complete seal chain and exact approved-plan bytes before acquiring the mutation lock. After the lock is durably bound, it creates an exact worktree at the request-bound onboarding predecessor and replays the permanent pre-seal technical suite on current protected-main runtime. Mutation may continue only when that replay remains `READY_TO_SEAL` and reproduces the seal-bound technical preview, changed-path count, site-gate proof, and no tracked mutation.

The runner then invokes current production runtime tooling conceptually as:

```bash
python <runtime>/tools/onboard_school.py <school> --apply \
  --repo <exact-target-worktree> \
  --output-dir <ignored-apply-output> \
  --approved-plan <exact-final-sealed-hash> \
  --approved-plan-file <checkpointed-approved-plan.json>
```

The permanent `--apply` path owns basketball mutation and validation. It first rehearses the complete sealed transaction in a disposable repository, runs the full automated gate suite, and only then copies the allow-listed validated changes into the real target worktree. The remote layer does not duplicate reconciliation or gate logic.

After permanent apply succeeds, the remote layer requires the target worktree's tracked path set to equal the permanent `release-manifest.json` changed-path set exactly. It stages only those exact paths, never `git add -A`, and creates one successor commit whose parent is the request-bound predecessor. The prepared commit records the exact tree, changed paths, post-commit file hashes, explicit deletion set, runtime tool hashes, and permanent release-manifest proof.

Before any target-branch publication, control must durably commit a write-ahead bundle containing at minimum:

- exact request/seal authority;
- global lock commit;
- current protected-main SHA;
- exact predecessor/prepared commit/tree/parent;
- changed-path list, changed-file hashes, and explicit deletion list;
- exact approved-plan bytes/hash;
- Integration Freeze;
- seal checkpoint and seal verification;
- current-main pre-seal replay proof;
- permanent release manifest plus its SHA-256;
- review/visual-QA sidecars emitted by permanent apply when present.

Only after write-ahead is committed and bound may the runner publish the prepared successor to the existing onboarding branch, using expected-predecessor CAS. A changed target is a STOP; no force push or blind overwrite is permitted.

Recovery follows objective mutation state:

- `NOT_ATTEMPTED` or `PREPARED_NOT_PUBLISHED`: explicit recovery may abandon the active request without mutating the target ref.
- `PUBLISHED_NOT_FINALIZED`: recovery may adopt only when the target ref is the exact write-ahead prepared commit and its parent, tree, path set, file hashes, and deletion set all match.
- any other target state: `DIVERGED_STOP`.

After publication, the durable successor records the exact predecessor and prepared successor, seal authority, write-ahead identity, changed paths/hashes/deletions, release-manifest hash, current-main pre-seal proof, runtime hashes, publication CAS result, and recovery status when applicable. Control then returns to `IDLE / COMPLETE`, but fresh verification remains pending.

Fresh verification independently starts again from the exact predecessor commit. It:

1. authenticates the successor, write-ahead bundle/sidecars, original request, and fresh-verified seal;
2. verifies the published successor commit's exact parent/tree/path/file/deletion proof;
3. replays current-main pre-seal;
4. reruns the full permanent sealed apply against the same predecessor without creating a second published commit;
5. requires the fresh staged Git tree to equal the published successor tree exactly;
6. requires exact changed paths, post-mutation file hashes, and deletions;
7. compares stable release-manifest authority fields and deterministic PR-body / visual-QA sidecars when present.

Only then may the verification artifact say `remote_stage2_sealed_apply_equivalence = PASS`.

This operation ends at a fresh-verified tracked apply successor. It does **not** prepare the release PR or Preview, approve Owner Gate 2, merge, or perform Production proof.



### Guarded post-seal presentation-only successor — exact historical authority preserved

`RELEASE_PRESENTATION_REFRESH` is a narrowly scoped, serialized **tracked website-code publication** available only after the exact original `STAGE2_SEALED_APPLY` commit G and its independent fresh verification. It never unseals or rewrites G, changes approved basketball data, changes global registries, approves Owner Gate 2, merges a PR, or declares Implementation complete. A defective Preview of G remains unapproved. This is a technical repair of the shared website selector, not an invitation to reopen historical adjudication.

The request binds current protected-main commit (which must already contain the independently reviewed generic site fix), the exact accepted `site/index.html` Git blob, existing school branch at G, original G tree, original Stage 2 apply successor and fresh verification sidecar path/hash, original `approved_plan_hash`, and original `release_manifest_sha256`. Exclusive `release_presentation_refresh=true` is required; any other mutation, release, or owner-gate power is forbidden. The permanent runner authenticates original sealed Gate 1 and apply authority *before acquiring the one-active-Implementation lock*. It constructs an otherwise unreferenced direct child C of G with precisely one modified path, `site/index.html`, and verifies the full Git tree equivalence (all basketball/reference/generated-site JSON blobs exactly as at G). No release-manifest reinterpretation is allowed.

For an explicit owner-directed card-only correction on a still-unapproved, fresh-verified G Preview, the alternative `direct_card` request documented in `docs/card-presentation-corrections.md` derives the exact accepted asset from G's structured configuration (G's original renderer must match current protected main). The request binds the existing Preview/PR identity and entire target-school stanza, not arbitrary HTML. The permanent actual-data renderer guard is replayed before lock, during intent verification and independent fresh verification, and again at dual release readiness. Only the target school configuration changes. Existing generic protected-main asset repair remains unchanged; no separate repair PR is needed in direct mode. Exact live Production HTML equivalence is additionally mandatory for direct card corrections.

The runner durably acquires and binds the global lock, archives the request, persists a hash-bound prepared-commit/write-ahead manifest and proof **before** school-branch publication, then publishes C using expected-G compare-and-swap. It refuses a moved target, changed main, altered accepted site blob, wrong parent, extra file, missing or tampered sidecar, or nonunique recovery authority. Its irreversible phase is only this one site-asset Git ref update. Recovery classifies the exact remote ref: G means unpublished, C means recover/adopt exact prepared publication using the original write-ahead and archived request, any other target means diverged and stop. No new competing school lane or repeated uncontrolled retry is permitted.

Independent fresh verification starts from exact Git objects and archived control hashes. It refetches the *actual published remote C*, replays original sealed G parent/tree/file-hash evidence and the exact one-asset candidate C, requires exact source site blob and intact basketball data, and persists `remote_presentation_refresh_equivalence=PASS`. The repaired existing school release PR must then advance from G to C through the existing lane, with a new exact-head PR/CI/Vercel Preview. The *original* G release manifest still governs the historical apply; the *new* C proof governs the one-file presentation overlay.

For `RELEASE_READINESS`, the original G-only mode is unchanged. A G→C request must instead supply **both** hash-bound C successor and fresh verification references, reauthenticate the original Stage 2 apply and original manifest, and execute the unchanged permanent gates on an isolated C worktree with a **dual historical G + presentation C** path check before and after the gates. The original `release_school.verify_committed_change_boundary` stays strict and is not falsely applied to C. Its combined test path population is original seven historical apply paths plus the exact `site/index.html` path; the approved-plan/release-manifest hashes remain those of G. Existing connector-owned PR packet, Preview verification, explicit Owner Gate 2 and exact two-parent merge/Production proof remain separate guarded steps bound to **C**, not G. No old G Preview may supply Gate 2 authority for C.

This operation is intended only for a genuinely necessary, already-authorized generic post-seal presentation repair or the exact direct-card mode above. A new planned feature or school-data correction is not permitted through this mechanism. Before activating it in protected main, independently rehearse the exact school G+C Git tree and affected browser matchup output; the synthetic selector tests alone are insufficient. For the George Mason pilot the immutable required evidence is **102 George Mason–James Madison games, 51–51, of which 16 predate top-level 1978–1979**. The rehearsal must check actual sealed generated public JSON against the actual repaired site selector without moving any school ref. Stop on any mismatch; neither owner approval nor generic CI success replaces this proof.

### Read-only remote release readiness (not PR preparation)

`RELEASE_READINESS` is a bounded **read-only** technical boundary available only after an exact independently fresh-verified `STAGE2_SEALED_APPLY` successor. It does not create a pull request, start or approve Preview, request Owner Gate 2, merge, or change tracked basketball state.

Its request is bound to exact current protected-main SHA, existing onboarding branch and successor SHA, the exact earlier Stage 2 sealed-apply successor manifest path/hash, the independent sealed-apply verification path/hash, final `approved_plan_hash`, release-manifest SHA-256, and an exclusive `release_readiness=true` authority field. All other operation/owner/PR/release authority flags must be false. A generic owner `Proceed` can authorize this reversible technical boundary only after the predecessor is unambiguous and the control state is IDLE.

The runner authenticates the original applied predecessor/successor tree, exact write-ahead sidecars, per-file hashes and deletions, sealed approved-plan bytes, changed-path set, and independent fresh-runner equivalent apply tree. It requires unchanged protected main and exact target ref before and after execution. The global read-only operation state is durably checkpointed; a failed accepted request requires explicit recovery and is not replayable.

The permanent release validation gates are invoked against an isolated clean checkout of the committed successor, using the current runtime's unchanged `release_school.run_gates`. For original G-only releases, the exact committed path boundary is checked before and afterward through `release_school.verify_committed_change_boundary`. For separately verified post-seal G→C presentation successors, the strict independent G historical boundary plus the single-site-file C boundary are both replayed before and after the same gates; the sealed-only validator is not weakened. Only exact authenticated ignored release artifacts may be restored from the durable write-ahead. The runner never calls `release_school.py --prepare`, GitHub `gh pr create`, or any deployment mutation.

A successful request checkpoints `RELEASE_READINESS_PASS` with exact proof SHA, source successor and verification hashes, release-manifest hash, a tracked-mutation `NONE` declaration, and explicit `pr_created=false`, `preview_verified=false`, `owner_gate_2=false`. When the owner-authorized release-preparation request carries `release_phase_continuation.kind=RELEASE_READINESS_TO_PREVIEW_V1`, the checkpoint additionally preserves the exact approved `pr-body.md` and a deterministic `release-pr-packet.json` containing the exact head branch/SHA, base `main`, canonical title for a newly created PR, body SHA-256, and the exact future Preview-verification request ID. A fresh independent runner authenticates the same authority, reruns the permanent final gates, reproduces the packet and body exactly, confirms the target ref is unchanged, and durably records `remote_release_readiness_equivalence = PASS`.

This is **not** `OWNER_GATE_2_READY`. The packet is a connector handoff, not PR/Gate-2 authority. The operational GitHub Action still has no `pull-requests:write` scope and must not create PRs using its ordinary `GITHUB_TOKEN` as a shortcut that could suppress or complicate ordinary PR-triggered CI. The school Implementation lane's authorized GitHub connector owns PR creation/reuse after fresh readiness PASS.

### Exact remote PR/CI/Preview verification

`RELEASE_PREVIEW_VERIFY` is a separate bounded, read-only control operation after a completed and independently fresh-verified `RELEASE_READINESS` checkpoint **and** creation of the onboarding release PR by the school Implementation chat through its authorized GitHub connector. The ordinary GitHub Actions `GITHUB_TOKEN` is never used to create the PR: PR creation must trigger the repository's ordinary required CI and Vercel Preview workflows without a routine owner-side `Approve workflows to run` step.

When an existing sealed release PR predates later generic protected-main tooling, refresh its required CI without changing the sealed head: perform one controlled close/reopen cycle of the already-open PR through the GitHub connector. The reopened event triggers the repository-owned tooling/transaction workflows; each independently fetches live `main`, constructs the exact two-parent candidate from live main plus the frozen PR head, and fails if main moves during validation. Require the exact PR head SHA and body to match before close and immediately after reopen. A later generic main advance may use another bounded close/reopen cycle. This transient PR-state change does not alter the PR body/head, create Owner Gate 2 approval, or authorize merge.

A school Implementation lane may advance both internal boundaries within **one** owner-authorized release `Proceed`: submit `RELEASE_READINESS` with `RELEASE_READINESS_TO_PREVIEW_V1` and one exact future Preview request ID; supervise it through independent PASS; read the fresh-verified PR packet; use the GitHub connector to create a new PR with `new_pr_title` and the exact packet body or reuse the already-open same-repository/same-head/same-base PR while restoring the exact packet body; then immediately submit the packet-bound `RELEASE_PREVIEW_VERIFY` request and supervise it through fresh `OWNER_GATE_2_READY`. These are bounded, serialized operations; do not submit a second remote request while an earlier request is active or unverified. If any intermediate phase blocks, stop at its durable checkpoint and do not keep advancing.

Do not treat PR creation, CI start, or submission of `RELEASE_PREVIEW_VERIFY` as a new owner-authorization boundary. Those are continuations of the same release-preparation phase. Do not keep a chat turn open merely to poll them. When the request/workflow is accepted, queued, or running and no further chat action can advance it, yield with the exact run link and `NEXT OWNER ACTION: NONE — AUTHORIZED PHASE RUNNING`. Use `CONTINUE — SAME PHASE AUTHORITY PERSISTS` only if automation has stopped at a durable same-phase point and another chat turn must actually submit the next deterministic operation.

The preview-verification request binds current main, exact school target ref/SHA, approved-plan hash, sealed release-manifest hash, the exact release-readiness checkpoint path/SHA-256, its independently fresh PASS verification path/SHA-256, and the **existing** PR number. When readiness carried `RELEASE_READINESS_TO_PREVIEW_V1`, the Preview request ID must equal the packet-bound future request ID and the readiness checkpoint/verification must agree on the exact PR-body and PR-packet hashes. It carries only `release_preview_verify=true`, with all mutation, `release`, Owner Gate 1, and Owner Gate 2 authority false. It authenticates the complete earlier sealed apply and readiness chain, the prior exact approved PR-body bytes, the ancestry of any later tooling main, and the unchanged target SHA.

The permanent `release_school` helpers, not new replica release logic, check the PR's exact open/non-draft state, base `main`, correct head branch and **exact independently verified release target SHA (sealed G, or the proven one-file direct child C)**, exact PR body SHA-256, successful GitHub PR checks, clean mergeability, and the successful Vercel `Preview` deployment associated with **that exact PR head SHA**. The PR state, target Git ref, and body are rechecked after Preview. A Preview deployment is never accepted as Production proof.

On success, the runner durably checkpoints `OWNER_GATE_2_READY` with PR number/URL, exact head, Preview URL/deployment ID/SHA, earlier readiness authority, and explicit `owner_gate_2_approved=false`, `merged=false`, `production_proof=false`. An independent fresh runner repeats exact PR/CI/Preview verification, compares the stable structured result, and checkpoints `remote_release_preview_equivalence=PASS`. The school chat then presents the exact PR-head Preview and `visual-qa.md` to the owner and **stops**. Ordinary `Proceed` never constitutes Owner Gate 2 approval. No merge or Production proof is available through this new operation.

A failed accepted request remains durable and non-replayable; explicit authorized recovery is required. A missing PR or mismatched head, unauthorized changed body, failed/absent checks, missing/mismatched Preview, moved target branch or main, or lack of fresh prior readiness must fail closed, not be bypassed.

### Explicit Owner Gate 2 approval (read-only) and exact post-merge Production proof

`RELEASE_GATE2_APPROVAL` is an **explicit owner-authority** boundary, never inferred from generic `Proceed`. It accepts the exact previously fresh-verified `OWNER_GATE_2_READY` checkpoint and its independent verification, PR number and head SHA, successful Preview deployment ID/URL, approved-plan/release-manifest hashes, current protected-main SHA, and a scoped `owner_gate_2_approval` object with `approved=true` and the same exact preview/checkpoint/PR bindings. The request must state the owner's affirmative approval basis; any missing or conflicting authority fails closed. It carries `owner_gate_2=true` and `release_gate2_approval=true`; no merge/release or other operation authority is granted.

The runner authenticates the complete previous sealed-apply/readiness/Preview chain, rechecks the currently open non-draft same-repository PR, exact approved head and body, passing PR checks and clean mergeability, and the precise successful Preview deployment. It then persists `OWNER_GATE_2_APPROVED` with `merged=false`, `production_proof=false` and the exact approved scope. When the exact owner-approved request carries `final_release_continuation.kind=RELEASE_GATE2_TO_PRODUCTION_V1`, the checkpoint additionally preserves a deterministic `gate2-merge-packet.json` containing the exact PR number/head, target branch, base `main`, exact approved main predecessor, required merge method `merge`, and exact future Production-proof request ID. A separate fresh runner repeats the PR/Preview proof, reproduces the merge packet exactly, and independently records `remote_gate2_approval_equivalence=PASS`. No PR merge occurs inside the runner.

When the owner supplies an exact Preview `APPROVED. Proceed`, that affirmative decision authorizes the complete final owner-facing release phase while all exact identities remain unchanged. Prefer a `RELEASE_GATE2_TO_PRODUCTION_V1` Gate 2 request with one exact future Production-proof request ID: supervise Gate 2 approval through fresh PASS, consume its exact merge packet, perform the exact approved merge through the school lane's authorized GitHub connector, immediately submit the packet-bound `RELEASE_PRODUCTION_PROOF` request, and supervise Production deployment plus independent verification through `COMPLETE`. The runner operations remain separately bounded and carry only their documented authorities; the persisted owner-facing phase authorization removes redundant conversational relays, not technical safeguards.

**Only after the fresh Gate 2 approval PASS**, the school Implementation chat may use its authorized GitHub connector to execute the fresh-verified merge packet: recheck protected main equals `approved_main_sha`, PR/head/base remain exact, required checks and mergeability are passing, and no other Implementation lane is active; then merge with `expected_head_sha=pr_head_sha` and merge method exactly `merge`. Squash/rebase or unapproved main changes are not acceptable. The returned merge SHA becomes both the exact protected-main identity and `merge_sha` for the already-bound Production-proof request ID. If connector permissions cannot perform the protected merge, STOP and escalate the permission boundary: do not bypass through an uncontrolled tool or broaden Actions credentials. A successful GitHub merge response is not Implementation COMPLETE.

`RELEASE_PRODUCTION_PROOF` is a separately bounded **read-only** remote request after that merge. It authenticates the exact independently fresh-verified Gate 2 approval checkpoint/verification, prior approved Preview head, PR identity/mergedAt/mergeCommit, and new exact protected-main SHA. The permanent release checker requires `main` to equal that exact merge commit with first parent equal to the Gate-2-approved main and second parent the exact approved PR head. The standard permanent `release_school` merged-main reproducibility checks run on an isolated detached merge checkout; exact SHA successful Vercel `Production` deployment is required, followed by public Production JSON equality for the target and **all** changed generated JSON from the complete merge diff (including earlier Phase 0 paths). The remote action is not allowed to change the merge, PR, or main.

The runner preserves a durable `PRODUCTION_PROOF_PASS` checkpoint with the precise merge SHA, both parents, Production deployment ID/SHA, counts and hashes of the checked generated files, and the original owner approval scope. Its independent fresh-runner verification reconstructs the exact merge, reruns the permanent gates and Production JSON comparisons, requires stable structured equivalence, and persists `remote_production_proof_equivalence=PASS`. Only then is Implementation `COMPLETE`; merge alone, successful Preview, or GitHub deployment metadata alone never suffice.

A healthy accepted `RELEASE_PRODUCTION_PROOF` request remains part of that already-authorized final phase while its workflow or fresh verifier is running. Do not turn pending Production deployment/verification into a new `NEXT OWNER ACTION: PROCEED` unless the prior phase authority has actually been invalidated or a genuine recovery boundary appears. When the accepted request is still queued/running and no further chat action can advance it, yield with the direct workflow link and `NEXT OWNER ACTION: NONE — AUTHORIZED PHASE RUNNING`. Use `CONTINUE — SAME PHASE AUTHORITY PERSISTS` only if automation has stopped and another chat turn must actually submit the next deterministic same-phase operation. Never duplicate the accepted Production-proof request merely because the prior turn yielded.

After explicit successful read-only `RECOVER` of an accepted interrupted Production-proof request, a fresh request ID may replace it through `production_recovery` (the exact `recovered_request_id` and `recovery_request_id`). The request must bind the immediate control predecessor with unchanged durable abandonment state. If an intervening request failed before acceptance, only linear single-parent inbox-only commits with byte-identical control state may be traversed to the original recovery checkpoint; all other intervening control changes fail closed. Both initial and fresh verifiers authenticate the archived original request hash, recovery envelope and manifest, and the unchanged original Gate 2 packet/merge authority. A replacement cannot reuse any accepted, consumed or abandoned ID, introduce merge or mutation authority, or substitute a changed merge or approval. Each subsequent replacement must independently trace the full chain of abandoned requests to the original packet. For this recovery only, a request-bound linear tooling-only protected-main advance (Python tooling/tests, Markdown docs, or the exact Stage 2 candidate-runtime rehearsal workflow needed to authenticate the recovered Production PR base; no basketball or public site paths) is permitted. The original approved two-parent merge remains the isolated checkout and expected public content; the exact current-main successful Production deployment is checked against those unchanged expected bytes. The proof records original merge and deployed runtime SHA separately; the independent verifier repeats the same gates, deployment and comparisons. Ordinary unrecovered requests retain the exact-merge requirement.

Failures after explicit Gate 2 approval or after the external GitHub merge require evidence-first recovery. Never blindly retry a merge. Inspect the exact PR merge SHA, current main SHA, global control state, pending request and durable checkpoints; distinguish missing Production deployment from mismatched JSON or wrong commit. Any accepted failed remote request remains non-replayable until authorized recovery. Never infer new owner approval from earlier gate evidence if PR HEAD, approved Preview, or merge identity changes.

These are generic capabilities and **the school Implementation chat**, not the Control Center, executes them for every authorized school. The Owner Gate 2 approval is a real, necessary owner decision; technical request submission and post-merge checks are not additional owner gates.

### Stage 2 reconciliation diagnostic request

`STAGE2_RECONCILIATION_DIAGNOSTIC` is read-only with respect to tracked basketball state. It exists only after an exact `STAGE2_PROPOSAL_REHEARSAL` has durably completed as `BLOCKED`, when one canonical game requires compact transaction-path diagnosis rather than conversational repository archaeology.

The request binds:

- exact current protected-main SHA, which supplies the diagnostic runtime;
- exact existing onboarding branch and SHA;
- exact prior blocked Stage 2 proposal checkpoint path/hash;
- exact Integration Freeze SHA-256 and semantic snapshot SHA-256 inherited from that checkpoint;
- exact decision-universe and recommendation-map SHA-256 values inherited from that checkpoint;
- one exact canonical game ID;
- explicit diagnostic authority with census, opponent-display mutation, proposal rehearsal, recovery, Owner Gate 1, Owner Gate 2, and release authority absent.

The runner authenticates the prior blocked proposal checkpoint and its original proposal request, recovers the exact checkpointed `plan.json`, `review.csv`, recommendation map, and Integration Freeze, and restores those ignored inputs only inside an exact worktree at the request-bound onboarding SHA. It then invokes current production runtime tooling conceptually as:

```bash
python <runtime>/tools/onboarding_hardening.py diagnose-reconciliation <school> \
  --repo <exact-target-worktree> \
  --plan-file <checkpointed-plan> \
  --review-file <checkpointed-review> \
  --map <checkpointed-map> \
  --canonical-game-id <CBBG-ID>
```

The permanent diagnostic observes the real reconciliation implementation rather than reimplementing basketball logic. Its durable trace records the selected game's canonical/source/assertion path, actual decision order and mutations, site-metadata synchronization branch where applicable, final integrity result, and whether a partial city/state pair was introduced, mutated, or merely persisted.

Before and after execution the runner proves exact target HEAD/tree stability and a clean non-ignored worktree. The checkpoint preserves the exact trace bytes/hash, source proposal authority, runtime tool hashes, target/Freeze/semantic/decision/map bindings, and tracked-mutation proof. No target-branch push exists for this operation. A permanent diagnostic that exits `1` after emitting a valid `diagnostic_status=FAIL` trace is durable diagnostic evidence rather than a remote-execution failure; missing or malformed traces, tracked mutation, or an exit/status mismatch remain fail-closed remote failures.

Fresh verification independently reauthenticates the same prior proposal checkpoint and target SHA, reruns the same permanent diagnostic with the same canonical game ID using current protected-main runtime, requires the exact same trace SHA-256 and summary classification, and again proves no tracked mutation.

This operation supplies no historical decision, repair recommendation, Owner Gate 1 approval, tracked Stage 2 mutation, Preview authority, merge authority, or release authority. Its output is diagnostic evidence for the next bounded Implementation unit.

## 9. Write-ahead and objective mutation state

Before target publication, the control branch must durably preserve a write-ahead manifest containing at minimum:

- request identity/hash;
- global lock commit;
- exact protected-main SHA;
- Research Freeze/research-base identity;
- exact prepared commit/tree/parent;
- exact changed paths and changed-file hashes;
- exact allowed-path contract;
- exact `integration-freeze.json` bytes/hash;
- exact Stage 1 reconciliation bytes/hash;
- exact reconciliation sidecars/hashes when used;
- package-member hashes;
- semantic snapshot hash;
- venue/conference/program-alias mappings and scope metadata exposed by the Integration Freeze, including the prior/final reusable target top-level-scope expression.

Recovery classifies durable state objectively as:

- `NOT_ATTEMPTED`
- `PREPARED_NOT_PUBLISHED`
- `PUBLISHED_NOT_FINALIZED`
- `COMPLETE`
- `DIVERGED_STOP`

An Action conclusion alone is never mutation authority.

## 10. Publication and fresh verification

Tracked mutation publication is one exact Git ref update using expected-head/create-once CAS.

A fresh runner then independently reconstructs from GitHub-visible durable state and verifies:

- protected-main binding;
- target branch exact SHA;
- prepared parent/tree;
- changed-path census and file hashes;
- exact write-ahead sidecars;
- exact Integration Freeze bindings;
- package-member hashes;
- source-game semantic snapshot;
- repository validation.

Only then may the durable verification record say:

```text
REMOTE PHASE 0 EQUIVALENCE: PASS
```

## 11. Recovery

There is no automatic retry of an accepted request.

A recovery request must bind the exact active request and exact lock commit. It inspects durable write-ahead authority and the actual target ref.

- `NOT_ATTEMPTED` or `PREPARED_NOT_PUBLISHED`: the failed request may be explicitly abandoned and the lock released.
- `PUBLISHED_NOT_FINALIZED`: the already-published commit may be adopted only when the exact commit/tree/ref/write-ahead authority matches.
- `DIVERGED_STOP`: fail closed. Do not reset, overwrite, or guess.
- stale recovery authority is refused.

A successful abandonment leaves the global lifecycle `IDLE` with a durable
`transaction_state` of `ABANDONED_NOT_ATTEMPTED` or
`ABANDONED_PREPARED_NOT_PUBLISHED`, not an invented `COMPLETE` result. Both
are valid only with matching `RECOVER` last-operation evidence, a recorded
abandoned original request, a consumed recovery request, and a matching
mutation classification in the immutable recovery manifest. The fresh verifier
may then report the ordinary Phase 0 check as not applicable. Do not rewrite
historical recovery checkpoints simply to normalize the transaction label.

Another school may not enter while the global control is not IDLE.

## 12. Permissions and protected main

The permanent workflow receives only repository `contents: write` permission because it must:

- commit durable control/checkpoint state to the control branch; and
- create the authorized onboarding branch ref.

It does not receive pull-request, deployment, environment, administration, or protected-main bypass authority.

Protected `main` is read as the exact integration base. The runner never pushes to `main`.

Remote Stage 2 capability is limited to the read-only census, the census-bound `STAGE2_OPPONENT_DISPLAY_NORMALIZE` representation repair, the mechanically proven disjoint-path `STAGE2_CURRENT_MAIN_REFRESH`, exact-map read-only `STAGE2_PROPOSAL_REHEARSAL` through permanent-tool `OWNER_GATE_1_READY` or durable `BLOCKED`, exact-owner-approval read-only `STAGE2_GATE1_FILL`, read-only filled-review `STAGE2_PRESEAL_REHEARSAL`, read-only cryptographic `STAGE2_GATE1_SEAL`, transactional `STAGE2_SEALED_APPLY`, read-only `RELEASE_READINESS` final-gate verification, read-only `RELEASE_PREVIEW_VERIFY` exact PR-head CI/Preview verification, and the read-only blocked-proposal `STAGE2_RECONCILIATION_DIAGNOSTIC` described above. Other tracked Stage 2 repairs remain unauthorized. The remote runner cannot merge or push protected main; explicit scoped Owner Gate 2 approval and post-merge Production proof are separately guarded, and merge is performed only by the authorized school Implementation connector after approval.

## 13. Mobile / ChatGPT operation

The normal remote interaction is:

```text
owner in ChatGPT
→ bounded Proceed / explicit authorization
→ ChatGPT authenticates current durable state
→ ChatGPT writes one exact control request
→ push starts repository Action
→ permanent tool runs
→ durable checkpoint/successor appears
→ ChatGPT authenticates and reports it
```

Routine owner desktop, Codespaces, or GitHub UI interaction is not required for the supported lifecycle.

## 14. Experimental provenance

The accepted architecture experiments remain historical audit evidence on the existing `experiment/remote-implementation-proof*` branches.

Production code was extracted from the proven invariants; experimental `.remote-implementation-poc/` state is not merged into protected main.

The accepted Proof 6 end-to-end evidence includes the LIU disposable Phase 0 result and fresh-runner equivalence proof on the Proof 6 control branch. Those branches should be retained unless a separately authorized cleanup policy preserves equivalent audit provenance elsewhere.
