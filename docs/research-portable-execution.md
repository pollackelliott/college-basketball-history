# Portable Research Execution Contract

- **Status:** Controlling Research-lane execution policy
- **Applies to:** deterministic Research operations that need repository-owned executable/state
- **Purpose:** preserve mobile-first Research without forcing the owner to operate Codespaces

## Governing rule

A Research lane must not require an owner-managed Codespace merely because a deterministic repository-owned operation needs to run.

The normal owner experience remains:

`attach checkpoint -> Proceed -> bounded Research work -> durable checkpoint`

Use the smallest exact-state transport that the operation actually needs. Do not transport an entire repository when one exact permanent tool file is sufficient.

## Stage 3A-0: tool-only portable execution

Stage 3A-0 is checkpoint-only. It does not require canonical games, assertions, published opponent packages, registries, or another repository data surface.

After confirming the exact protected-main SHA:

1. if an exact-state runnable checkout already exists, run the permanent command there;
2. otherwise use the authenticated GitHub connector to fetch the exact `tools/research_stage3a0.py` file and its exact repository-owned runtime dependency `tools/research_authoring_capsule.py` at that full SHA;
3. when those authenticated bytes can be written together to temporary storage, run that exact Stage 3A-0 tool against the authoritative Stage 2 checkpoint/ledger with explicit `--main-sha`;
4. if the connector can read the file but cannot materialize/write those bytes into the execution filesystem, use the authenticated exact-SHA Stage 3A-0 artifact fallback described below;
5. preserve the emitted Stage 3A-0 artifacts.

A repository archive is not required for Stage 3A-0.

The connector fetch and the exact-SHA artifact are executable transport. Do not inspect the tool source to derive basketball conclusions, edit the fetched algorithm conversationally, or substitute a hand-reimplemented census.

### Stage 3A-0 authenticated exact-SHA artifact fallback

Protected `main` publishes a short-retention GitHub Actions artifact named
`research-stage3a0-tool-<exact-protected-main-sha>`. It is built from the exact pushed
commit by `.github/workflows/research-stage3a0-portable.yml`.

The artifact contains exactly:

- `tools/research_stage3a0.py`;
- `tools/research_authoring_capsule.py`, the permanent Stage 3A-0 tool's repository-owned runtime dependency;
- `tools/research_stage3a0_portable.py`;
- `research-stage3a0-tool-manifest.json` with the exact protected-main SHA, file sizes,
  and SHA-256 hashes.

It deliberately contains no canonical games, registries, school packages, or other
basketball/project state because Stage 3A-0 does not read them.

When direct exact-file transport cannot be materialized into the execution filesystem:

1. query GitHub Actions through the authenticated GitHub connector for the successful
   `Research Stage 3A-0 portable tool` push run whose `head_sha` is the exact
   protected-main SHA;
2. require the artifact name to contain that exact SHA;
3. download/materialize that artifact into temporary storage;
4. verify the extracted bundle with
   `python tools/research_stage3a0_portable.py verify <bundle-dir> --main-sha <exact-sha>`;
5. only after verification succeeds, run the unchanged
   `tools/research_stage3a0.py` against the authoritative Stage 2 checkpoint/ledger with
   the same exact `--main-sha`.

Do not use an artifact from another commit, an expired artifact without re-establishing
exact state, a hand-reconstructed tool file, codeload, a clone, a full repository archive,
or owner-operated Codespaces merely to run Stage 3A-0.

The Stage 3A-0 invariant is:

`same checkpoint + same permanent-tool/runtime-dependency bytes = same census/partition/queues`

The protected-main SHA remains recorded so the exact tool/policy version is auditable.

## Deterministic stages that genuinely require project state

Some later mechanical operations may legitimately require protected-main basketball/project files. Stage 3A-3 Tier 1 currently does.

For such an operation:

1. confirm the exact protected-main SHA;
2. use an already-runnable checkout at that exact state when available;
3. otherwise, if direct HTTPS download/extraction works, fetch one disposable repository archive pinned to that exact SHA;
4. if the archive transport is unavailable, use the authenticated GitHub exact-SHA artifact fallback described below;
5. run the permanent repository command from the verified snapshot, passing the exact protected-main SHA explicitly;
6. preserve the command outputs/checkpoint;
7. discard the temporary snapshot.

The authorized full-repository portable archive for a stateful operation remains:

`https://codeload.github.com/pollackelliott/college-basketball-history/zip/<exact-protected-main-sha>`

Use the full 40-character commit SHA. Never use `main`, `HEAD`, a tag, or another moving reference.

This archive path is **not** the Stage 3A-0 execution path.

### Authenticated exact-SHA artifact fallback

Protected `main` publishes a short-retention GitHub Actions artifact named
`research-stage3a3-tier1-state-<exact-protected-main-sha>`. It is built from the
exact pushed commit by `.github/workflows/research-stage3a3-tier1-portable.yml`.

The artifact contains exactly the permanent Tier-1 executable surface and its complete
repository evidence surface:

- `tools/research_stage3a3_tier1.py`;
- `tools/research_stage3a3_tier1_portable.py`;
- `data/canonical/games.csv`;
- every `schools/*/source-games.csv`;
- `research-stage3a3-tier1-state-manifest.json` with the exact protected-main SHA,
  file sizes, and SHA-256 hashes.

This is not a row-filtered or conversationally selected evidence subset. It is the
complete set of repository files the permanent Tier-1 algorithm reads.

When codeload/archive transport is unavailable:

1. query GitHub Actions through the authenticated GitHub connector for the successful
   `Research Stage 3A-3 Tier 1 portable state` push run whose `head_sha` is the
   exact protected-main SHA;
2. require the artifact name to contain that exact SHA;
3. download/materialize that artifact into temporary storage;
4. verify the extracted snapshot with
   `python tools/research_stage3a3_tier1_portable.py verify <snapshot-dir> --main-sha <exact-sha>`;
5. only after verification succeeds, run the unchanged permanent Tier-1 command using
   that snapshot as `--repo-root` and the same exact `--main-sha`.

Do not use an artifact from another commit, an expired artifact without re-establishing
exact state, a hand-selected file subset, or reconstructed project evidence.

## Stage 3A-3 Tier 1

Stage 3A-3 Tier 1 continues to use the unchanged permanent
`tools/research_stage3a3_tier1.py` accepted-evidence pass and therefore requires exact
protected-main project state.

When no exact-state checkout exists, use the exact-SHA codeload snapshot when available.
If that transport fails, use the authenticated exact-SHA Actions artifact above. Both
transports expose the same complete Tier-1 evidence surface.

The snapshot does not broaden evidence authority. The permanent Tier-1 tool still owns
the canonical/published-reciprocal evidence scan and exact-game reuse logic.

Do not substitute a different evidence surface merely because portable transport is inconvenient.

## Research Stage 4 deterministic authoring + closeout

Stage 4 is portable because a current-policy Stage 3B COMPLETE checkpoint already carries the package-ready `stage4-authoring/` capsule. The Stage 4 command therefore consumes only that checkpoint plus repository-owned authoring/validation code. It does not require canonical basketball state, current registries, web research, or a mutable checkout.

The permanent entrypoint is:

```bash
python tools/research_stage4.py author <school_key> <stage3b-complete-checkpoint.zip> --main-sha <exact-protected-main-sha>
```

Before Stage 3B is reported complete, the same exact tool is used as:

```bash
python tools/research_stage4.py preflight <school_key> <stage3b-complete-checkpoint.zip>
```

Protected `main` publishes a short-retention exact-SHA Actions artifact named `research-stage4-tool-<exact-protected-main-sha>` from `.github/workflows/research-stage4-portable.yml`. The bundle contains the exact `tools/*.py` dependency surface, including `research_stage4.py` and `research_stage4_closeout.py`, plus `research-stage4-tool-manifest.json`. It contains no canonical games, registries, school packages, or other basketball evidence.

When no runnable checkout exists:

1. confirm the exact protected-main SHA;
2. retrieve the successful `Research Stage 4 portable tool` push artifact whose `head_sha` and artifact name both contain that exact SHA;
3. materialize it into temporary storage;
4. verify it with `python tools/research_stage4_portable.py verify <bundle-dir> --main-sha <exact-sha>`;
5. run the unchanged permanent `research_stage4.py` preflight/author command from that verified bundle against the authoritative Stage 3B checkpoint.

`STAGE4_AUTHORING_INPUT_INCOMPLETE` or `STAGE4_AUTHORING_INPUT_INVALID` is not an execution-environment failure. For a current-policy lane it means the prior Research checkpoint is not yet durably package-authoring-ready; repair only that serialized state while remaining at the Stage 3B closeout boundary. Do not compensate by reconstructing prior decisions from current repository state.

## Execution-unavailable sentinels

For Stage 3A-0, `STAGE_3A0_EXECUTION_ENVIRONMENT_UNAVAILABLE` is appropriate only when the lane cannot access the authoritative checkpoint/ledger, cannot obtain and execute the exact permanent Stage 3A-0 tool through either the direct authenticated-file path or the authenticated exact-SHA artifact fallback, or lacks temporary Python/filesystem execution after those transports are exhausted.

For a stateful deterministic pass, the relevant execution-unavailable state applies only when no exact-state checkout is available and both authorized exact-SHA transports fail: the pinned codeload/archive path and the authenticated GitHub Actions artifact path.

Execution difficulty is never permission to begin historical research, clone moving state, use an unpinned snapshot, or transfer routine command execution to the owner.

## Scope discipline

Portable execution changes transport only. It does not change:

- historical evidence standards;
- Research stage boundaries;
- protected-main mutation authority;
- shared-reference authority;
- checkpoint hashes or immutable Research baselines;
- the rule that the permanent repository tool, not conversational reconstruction, owns deterministic output.


### Stage 4 expansion: authenticated Git-object transport

An `ALL_HISTORY_EXPANSION` Stage 4 closeout additionally requires real Git
objects for the original immutable `research_base_sha`. A tools-only snapshot
or a repository ZIP cannot substitute for `git show <base>:<path>`.

When local GitHub connectivity is unavailable, the repository-owned workflow
`.github/workflows/research-stage4-git-transport.yml` can produce an exact
protected-main Git bundle through an Actions runner with full history. This
transport does **not** run a different Stage 4 algorithm, copy a synthetic
historical subset, alter the checkpoint, or mutate tracked school data.

1. Authenticate protected main, the 40-character immutable Research-base SHA,
   and the original Stage 3B checkpoint ZIP SHA-256. Preserve that original ZIP.
2. Create a disposable `research/stage4-git-requests/<nonce>` branch from the
   exact protected-main commit; add only `.github/stage4-git-request.json` with
   `protected_main_sha`, `research_base_sha`, `stage3b_checkpoint_sha256`,
   `school_key`, and `validation_mode="PROTECTED_MAIN"`. The resulting push
   triggers the read-only workflow. Do not merge the request branch.
3. The workflow refuses a moved protected main, absent/non-ancestor Research
   base, changed request-branch workflow/tool files, or extraneous changes.
   It creates a genuine Git bundle of protected-main history and publishes the
   bundle plus a manifest with exact request/bundle SHA-256 bindings.
4. Download the artifact and run the **protected-main** tool
   `tools/research_stage4_git_transport.py run --artifact-dir <directory>
   --stage3b-checkpoint <original-stage3b-zip> --output-dir <results>
   --main-sha <exact-protected-main-sha> --research-base-sha <exact-base-sha>
   --school-key <school> --checkpoint-sha256 <exact-zip-sha256>`.
   The consumer checks the input hash, clones genuine Git objects, requires the
   exact main HEAD and base commit, verifies unmodified permanent tools against
   their committed bytes, and invokes the ordinary `research_stage4.py author`.
5. The **unchanged permanent Stage 4 closeout** owns acceptance and checksum
   generation. A nonzero exit or missing immutable Git proof is BLOCKED, not
   Stage 4 COMPLETE. Authenticate the produced closeout checkpoint independently
   and stop at the Stage 5 owner NON_D1 scan. No automatic Research Freeze.

`CANDIDATE_VALIDATION` is permitted only on the fixed isolated candidate
rehearsal ref; it transports genuine protected-main objects for maintenance
pre-merge testing but is not protected-main merge or historical acceptance
certification. Ordinary production requests require identical workflow/tool
bytes from the bound protected-main commit.

### Direct authenticated Stage 4 runner

Direct checkpoint-transport and Stage 4 requests retain the exact bound main,
immutable Research base and runtime. Both transport/authoring and independent
Stage 4 verification record compatible main observations at entry and exit.
The same conservative first-parent compatibility guard as Stage 7 applies:
unknown paths, controlling runtime/policy changes and target authority changes
fail closed. Stage 4 also fails closed on any change to the frozen HOME venue
exception registry. No current-main package substitution or historical
reclassification is permitted. Legacy Stage 4 Git-bundle transport retains its
existing strict main guard. Candidate requests use the exact scoped ref
`research/checkpoint-transport-requests/stage4/candidate/<legacy-mode>/<school_key>/<runtime_sha>/<checkpoint_sha256-or-manifest_blob_sha>`;
legacy candidate refs remain available for recovery only. Production modes
cannot use candidate refs. Existing exact changed-path/parent guards remain.

When local consumption of a genuine Git bundle is unavailable, the existing
checkpoint-directory transport workflow also accepts a Stage 4 authoring request.
Use the exact checkpoint-directory request fields plus the previously verified
`checkpoint_sha256` and `validation_mode="STAGE4_AUTHOR"`. The request commit
must directly descend from exact current protected main and change only the
request JSON. The runner verifies the original manifested directory, materializes
the deterministic parent ZIP, fetches full genuine main history, and invokes
unchanged permanent authoring in a detached exact-main checkout. No history bundle
is exported. Candidate mode `STAGE4_AUTHOR_CANDIDATE_VALIDATION` is restricted to
the reserved author-candidate request ref and exact declared tooling-only diff.
It invokes the same unchanged main authoring runtime; candidate success is not
merged-runtime acceptance.

The read-only workflow retains the exact parent and permanent closeout output,
including the expansion proof, package, and terminal checkpoint. A separate job
downloads the artifact and verifies input/output hashes, manifests, embedded
archives, exact main/base/school identities, and the unapproved owner-scan
boundary. Both execution and independent verification must pass; candidate
results do not authorize Stage 5 or a Freeze. Preserve the verified terminal
checkpoint durably before reporting completion. The existing preflight and Git
bundle modes remain unchanged.

### Original descriptive-root ZIP preservation

When the accepted Stage 3B parent is a manifested current-root or descriptive-root ZIP whose
original bytes cannot be reproduced by the canonical directory serializer,
use the existing checkpoint-directory runner with an outer
`checkpoint-manifest.json` declaring
`transport_kind="ORIGINAL_STAGE3B_ZIP_PARTS_V1"`. The isolated Research
transport directory contains only that manifest and contiguous binary
`parts/000000.bin`, `parts/000001.bin`, ... blobs. Transfer the immutable
original ZIP programmatically; never reconstruct historical evidence from chat
or require owner-operated transport. The outer manifest binds exactly the
school, immutable Research-base SHA, original checkpoint SHA-256 and size,
original inner manifest SHA-256, and a filename-keyed part map with exact byte
sizes and SHA-256 values. Commit this transport on a separate non-mergeable
Research data ref with the original authority receipt as parent. The same
existing author request binds the exact transport commit, directory, outer
manifest Git blob and original ZIP SHA-256.

The materializer checks exact Git member population and hashes, contiguous
part order, the original ZIP SHA-256 and size, and every original manifested
member. It uses the permanent Stage 3B root layout resolver and manifest
validator; only an exact terminal Stage 3B status is admissible for this
transport. It writes the original ZIP bytes without recompression, and retains
the outer manifest and transport proof. The independent Stage 4 verifier
recomputes the outer Git blob identity, each part boundary and hash, the
complete original member census and terminal parent authority from the
preserved ZIP. It also retains the existing exact embedded-parent and
permanent acceptance/owner-boundary checks. No successor historical authority,
acceptance bypass, or repackaging is created. The ordinary canonical-directory
transport remains unchanged.

## Research execution efficiency and bounded transport (owner-approved 2026-11-29)

This section governs **execution selection and mechanical failure recovery**, not
historical adjudication, Research acceptance criteria, or existing stage boundaries.
It applies prospectively to ordinary and All-History Expansion Research lanes;
accepted checkpoints, pinned `research_base_sha` values, and previously verified
school executions remain authoritative.

### Default execution order

1. Authenticate the authoritative Research checkpoint, immutable Research base,
   and exact protected-main tool/policy SHA. Choose the permanent repository
   operation prescribed for the current stage.
2. Prefer an already available verified exact-state runnable environment. For
   checkpoint-only operations, prefer the minimal exact-tool-file transport.
   For stages requiring project evidence, use the approved exact-SHA snapshot.
3. If direct execution is unavailable, use the **existing generic** exact-SHA
   artifact/workflow fallback prescribed earlier in this contract, including
   manifest/hash verification. An existing generic Git-object transport request,
   where specifically required by Stage 4 expansion, remains permitted.
4. If all prescribed transports are demonstrably unavailable, preserve the
   checkpoint and report the exact execution blocker. **Do not treat a new
   school-specific GitHub Actions workflow as the routine next fallback.**

No owner-operated Codespace, hand-reimplemented permanent algorithm, moving-main
snapshot, reconstructed source data, or relaxed validation is introduced by this
preference order. A school's existing accepted school-specific workflow/result
does not need to be rerun, deleted, or retroactively migrated.

### New school-specific Research Actions exception

Do not create a **new** school-specific GitHub Actions execution workflow merely
to run a permanent Research tool, preserve a checkpoint, or avoid an inconvenient
existing transport. Such a workflow is exceptional and requires a documented
Control Center scope decision establishing all of:

- the exact current Research operation/checkpoint and why its prescribed direct
  and reusable transports cannot safely execute;
- why an existing repository-owned generic operation/artifact cannot cover it;
- the minimal temporary or reusable workflow scope, authenticated input/output
  hashes and parent identity, and absence of unauthorized shared/main mutation;
- a pre-dispatch contract review of the entire job: exact paths and artifact
  availability, Git history/checkout depth, accepted schema and count
  assertions, output field names, eligibility and branch guards, and required
  success/failure handling;
- a bounded exit/recovery checkpoint and, for a reusable generic defect, a plan
  to fix the generic capability rather than repeatedly create per-school copies.

This requirement governs **new bespoke execution workflows**, not authorized
narrow generic-tool regression repairs under `AGENTS.md`. It does not revoke
existing valid workflows or the special exact-Git Stage 4 transport described
above. A Control Center exception is authorization to attempt a bounded
transport, not approval of historical facts or a protected-main basketball write.

### Failure classification and anti-loop boundary

Before rerunning a failed mechanical Research operation, classify the entire
reachable failure population from the checkpoint, permanent tool, candidate
inputs, and job logs:

- **HISTORICAL/DATA:** a genuine source, game-universe, opponent identity,
  classification, site, or provenance acceptance problem. Preserve the exact
  affected rows and resolve only under the controlling Research stage.
- **MECHANICAL/TOOLING:** a permanent-tool or workflow contract error, including
  incorrect schema/count assumptions or an incompatible guard.
- **TRANSPORT/ENVIRONMENT:** missing or incorrectly materialized input,
  unavailable Git ancestry, artifact/permission failure, or execution runtime
  fault. Do not reinterpret this as historical uncertainty.

For tooling/transport faults, classify all mechanically observable assertions
and dependency surfaces **before** changing the workflow. Validate the full
known failure family with available local/pre-dispatch checks. Prefer one
coherent deterministic correction over detect-patch-dispatch loops.

Within one Research turn allow no more than **one failed remote
candidate-validation cycle plus one corrected replacement cycle**. If the
replacement still fails, the same topology repeats unchanged, or a materially
new family appears, preserve exact checkpoint/branch/commit/run identities,
failure counts and causes, and yield at a recoverable same-stage boundary.
Do not silently bypass a check, weaken immutable-source validation, manufacture
evidence, poll repeatedly, or expand the turn into unrelated maintenance.
A failed execution is not permission to reopen accepted Research stages.

Internal deterministic checkpoints, CI results, and tooling repairs are not
additional owner gates. Owner interaction remains meaningful Research stage
result -> `Proceed` -> next stage, except for genuine historical-authority
decisions or existing explicit owner checkpoints.

### Three-school efficiency pilot

Apply this standard to the **next three eligible active Research-school
continuations**, selected by Control Center when they first require mechanical
execution after this rule becomes effective. Do not restart or interrupt an
already successful stage to enroll a school. Count each school once; no new
repository tracker schema or owner approval gate is required.

At each selected school's next ordinary durable stage report, include a
compact cumulative `RESEARCH_EXECUTION_PILOT` line or section with:
Research stage and accepted game/decision progress; count of Research chat
successions; count of owner relays for purely mechanical steps; exact remote
workflow runs and failures by the three classifications above; count of newly
created school-specific workflow files; and whether required acceptance checks
passed. Use durable repo evidence where available; mark unavailable historical
chat metrics as `NOT_VERIFIABLE` instead of inventing them.

Control Center compares the three results with the recorded November 28
Air Force/San Diego State workflow baseline and reviews exceptions after the
third school. Targets are **zero new bespoke school workflows by default,
zero unchecked repeated failure topology, fewer purely mechanical owner
relays/chat successions, and zero acceptance regressions**. No pilot target
waives a required substantive Research check or automatically triggers a
second maintenance campaign.


### Generic remote expansion Stage 7 execution

If an independently accepted terminal Stage 6 expansion checkpoint cannot be
consumed in a local genuine-Git runtime, use the existing
`research-checkpoint-directory-transport.yml` runner under
`research/checkpoint-transport-requests/stage7/**`. The request-only commit
contains `.github/research-stage7-freeze-request.json` and exactly names
protected main, runtime, immutable Research base, school, inception (empty
only under the permanent registered uncertainty contract), terminal Stage 6
receipt commit/path/blob/checkpoint digest, Stage 5 owner scan receipt
commit/path/blob, and prepared execution input commit/path/blob/SHA-256.
The production mode is `STAGE7_FREEZE`; candidate-only validation uses
`STAGE7_FREEZE_CANDIDATE_VALIDATION` on the exact scoped ref
`research/checkpoint-transport-requests/stage7/candidate/<school_key>/<runtime_sha>/<input_sha256>`.
Retain the exact direct-parent and tooling-path guards. The legacy reserved
candidate-validation ref remains accepted for recovery; new requests use the
scoped ref. Candidate artifacts are never permanent acceptance.

The input ZIP carries exact Stage 6 checkpoint manifest, status, accepted
six-file package, and approved owner scan CSV, plus the explicitly prepared
supplemental support/accounting/residual/scan/question/exclusion CSVs (and
v2 reference/scope files if applicable). The original full terminal checkpoint
and all historical evidence remain preserved at the authenticated receipt.
The runner copies source games and source notes byte-for-byte from the accepted
package. General notes retain every original byte, with only deterministic
request-bound Freeze metadata appended (immutable Research base, inherited
baseline, and exact or registered-unknown inception). The permanent writer
validates those authorities independently. The lane, not the runner, prepares
adjudicated support rows. It invokes only the permanent
`all_history_expansion_freeze.py` writer; a separate fresh full-history job
re-fetches the exact request and authority, compares the entire frozen payload
with the authenticated input, and calls the permanent independent verifier.
Both jobs bind the exact authenticated protected-main runtime and immutable
Research base. At entry and exit they independently permit only compatible
forward advancement on protected main's first-parent history. Target-school
package, selected reference rows and accounting authority must remain unchanged;
only the explicitly classified baseline-only data and presentation paths may
otherwise change. Unknown paths, runtime or controlling policy changes, target
authority changes and non-first-parent ancestry fail closed. Each job records
its observed main identities separately from the exact request and Freeze.
No automatic rebasing, historical authority, mutation or Implementation
permission is created. Current-main reconciliation at serialized integration
remains mandatory. This rule applies to Stage 7 only; other stages retain their
existing guards. No Git bundle export or school-specific workflow is created.
Candidate artifacts remain rehearsal evidence only; permanent Research Freeze
requires merged-main mode and its separate verified receipt.

A separate initial off-main repair certification/publication contract is
described in [Research repair independence](research-repair-independence.md).
An installation-only merge permits candidate-only commissioning; it has no
live publication or recovery authority until separate guarded activation after
independent operational acceptance. It never relabels a candidate artifact as a Freeze;
the independently verified publication boundary is a distinct operation.

For context conservation, process source ledgers, Git inventories, ZIP manifests
and comparisons programmatically. Preserve exact artifacts and return only
counts, digests, material exceptions and compact recovery locators. Do not
repeat verified extraction or ingest complete large inventories solely to
reproduce an authenticated result.
