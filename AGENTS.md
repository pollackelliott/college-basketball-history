# Codex repository instructions

## Control Center succession

When the owner identifies the conversation as the College Basketball History
Control Center, says **"New Control Center needed"**, or requests a successor
Control Center, read `docs/control-center-succession.md` before taking
repository-specific action.

Begin with the bounded read-only recovery defined there. Owner-supplied school
status lists, predecessor messages, and handoffs are recovery locators rather
than durable authority. Authenticate current protected `main`, current
`AGENTS.md`, the exact global remote Implementation control, and relevant
hash-bound checkpoints before declaring current status.

Succession alone never authorizes a new Research lane, a second serialized
Implementation school, maintenance, an owner gate, replay of a completed
request, or repository mutation.

## School onboarding

Use the permanent sealed-plan workflow for every new school. Do not recreate the
legacy sequence of manual ingestion, one-off reconciliation scripts, hand-written
staging commands, or piecemeal owner questions.

Read these process documents together before onboarding work:

- `docs/school-onboarding-fast-path.md` (including automatic Home Arena History publication and exact feed proof)
- `docs/onboarding-process-hardening.md`
- `docs/implementation-lane-bounded-execution.md`
- `docs/implementation-efficiency-recovery.md`
- `docs/implementation-gate1-authority-boundary.md`
- `docs/remote-implementation-runner.md`
- `docs/codespace-terminal-safety.md`
- `docs/parallel-portfolio-pipeline.md`
- `docs/site-completeness-protocol.md`
- `docs/stage1-game-universe-contract.md`
- `docs/stage3a-regular-season-site-research.md`
- `docs/home-arena-presentation-contract.md` (Research preview and public-card equivalence)
- `docs/stage3a0-local-only-contract.md`
- `docs/research-portable-execution.md`
- `docs/research-stage4-authoring-contract.md`
- `docs/stage3a1-source-fanout-contract.md`
- `docs/stage3a3-neutral-tranche-contract.md`
- `docs/conference-tournament-site-reference.md`
- `docs/research-freeze-self-challenge.md`
- `docs/research-convergence-and-stopping.md`
- `docs/shared-reference-authority.md`
- `docs/published-opponent-identity-census.md`
- `docs/non-d1-owner-sanity-scan.md`
- `docs/program-top-level-scope-reference.md`
- `docs/complete-institutional-research-protocol.md`
- `docs/all-history-expansion-lifecycle.md`

Through stable Phase 0, the read-only Stage 2 capability-census boundary (`STAGE2_CENSUS` → `CAPABILITY_CENSUS_READY` or an honest permanent-tool `BLOCKED` checkpoint), the single census-bound representation-only `STAGE2_OPPONENT_DISPLAY_NORMALIZE` repair, the fail-closed `STAGE2_CURRENT_MAIN_REFRESH` operation for an already-in-Stage-2 onboarding branch whose target-only and intervening-main changed-path populations are proven disjoint, the exact-map read-only `STAGE2_PROPOSAL_REHEARSAL` boundary through permanent-tool `OWNER_GATE_1_READY` or an honest durable `BLOCKED` checkpoint, the exact-owner-approval `STAGE2_GATE1_FILL` boundary, the filled-review `STAGE2_PRESEAL_REHEARSAL` boundary, the cryptographic `STAGE2_GATE1_SEAL` boundary, the transactional `STAGE2_SEALED_APPLY` boundary, and the read-only `STAGE2_RECONCILIATION_DIAGNOSTIC` operation bound to one exact blocked proposal checkpoint and canonical game ID, serialized Implementation may execute either in the project Codespace or through the repository-owned guarded remote runner under `docs/remote-implementation-runner.md`. The same current-main, one-active-lane, permanent-tool, owner-gate, shared-reference, and release rules apply in either environment. A narrow pre-publication `PHASE0_SCOPE_SUPERSESSION` operation may be used only after an explicit owner scope ruling and explicit Control Center authorization: it preserves the immutable Research Freeze as evidence, derives an exact scope-clipped candidate from the fresh-verified onboarding predecessor, reruns ordinary current-main Stage 1/Phase 0, publishes only by expected-predecessor CAS, and requires independent exact-tree verification before Stage 2 may resume. It does not reopen Research or create Owner Gate 1 authority. Remote tracked Stage 2 mutation is authorized only for the census-bound `STAGE2_OPPONENT_DISPLAY_NORMALIZE` repair, the mechanically proven disjoint-path `STAGE2_CURRENT_MAIN_REFRESH`, and for `STAGE2_SEALED_APPLY` against one exact fresh-verified cryptographic Gate 1 seal; both use the one-active-Implementation mutation lock, durable write-ahead, expected-predecessor CAS publication, recovery classification, and independent fresh verification. `STAGE2_PROPOSAL_REHEARSAL` is read-only against tracked basketball state and may only transport/hash-bind one exact recommendation map and invoke unchanged `tools/implementation_stage2.py <school> --map <map>` against exact blocker-free Stage 2 authority. `STAGE2_GATE1_FILL` is also read-only against tracked basketball state: it may run only after explicit Owner Gate 1 approval bound to an exact fresh-verified `OWNER_GATE_1_READY` proposal checkpoint, and it may only invoke permanent `onboarding_hardening.py fill-review` and persist the resulting filled review on control. `STAGE2_PRESEAL_REHEARSAL` is read-only and may run only from an exact fresh-verified Gate 1 fill checkpoint; it invokes permanent `onboarding_hardening.py rehearse-review`, checkpoints either `READY_TO_SEAL` or an honest permanent-tool `BLOCKED`, and preserves tracked basketball state unchanged. Fresh pre-seal equivalence must compare stable structured readiness facts, not byte-equality of nondeterministic diagnostic logs; raw/normalized logs remain audit evidence only. `STAGE2_GATE1_SEAL` is also read-only against tracked basketball state: it authenticates a fresh-verified `READY_TO_SEAL` checkpoint, replays the permanent pre-seal suite on current protected-main runtime, then invokes permanent `onboard_school.py --approve` and durably preserves the exact approved-plan hash. `STAGE2_SEALED_APPLY` authenticates that exact fresh-verified seal, replays current-main technical readiness, invokes permanent `onboard_school.py --apply --approved-plan <exact-hash>`, prepares/publishes exactly one validated successor commit through write-ahead/CAS, and fresh-replays the permanent apply to require exact successor-tree equivalence. It does not prepare a release or Preview. `STAGE2_RECONCILIATION_DIAGNOSTIC` remains read-only: it reuses the exact prior blocked proposal checkpoint/map/Freeze authority and invokes permanent `onboarding_hardening.py diagnose-reconciliation` for one canonical game, preserving a durable trace without creating historical authority or repair authority. A separate read-only `RELEASE_READINESS` boundary may authenticate one exact independently fresh-verified sealed-apply successor and rerun the permanent final release gates against its already-committed clean tree; it preserves a durable checkpoint and independent fresh-verification proof but does not create a release PR or Preview, claim Owner Gate 2 readiness, or mutate tracked basketball state. This phase must not be mistaken for full release preparation. A separate read-only `RELEASE_PREVIEW_VERIFY` boundary may authenticate one exact fresh-verified `RELEASE_READINESS` checkpoint and an existing school-lane-created release PR, then use unchanged permanent release helpers to prove required PR checks, clean mergeability, and exact PR-head successful Vercel Preview. On fresh verification it emits `OWNER_GATE_2_READY` **without** creating Owner Gate 2 approval or merging. The school Implementation chat, using its GitHub connector rather than the ordinary workflow GITHUB_TOKEN, owns PR creation from the fresh-verified release PR packet when present (or the preserved exact approved body on legacy checkpoints); the remote runner only authenticates it. These are internal substeps of one authorized release-preparation phase, not two additional routine owner approval gates. Two further bounded generic operations implement the final mobile release boundary: `RELEASE_GATE2_APPROVAL` records only an explicit owner-authorized exact PR-head/Preview decision against the independently verified `OWNER_GATE_2_READY` checkpoint and fresh-repeats that verification; when `RELEASE_GATE2_TO_PRODUCTION_V1` is present it also emits the fresh-verified connector merge packet described below without merging anything. `RELEASE_PRODUCTION_PROOF` runs only after the school Implementation chat uses its authorized GitHub connector to execute that exact packet (or the equivalent exact legacy approved merge), and it independently checks exact protected-main merge parents, permanent merged-main validation, successful exact-SHA Production deployment, and all changed generated public JSON. The remote runner cannot create or merge PRs and cannot bypass protected-main review. The school lane must preserve the full owner-gate and merge SHA chain and refuse changed PR heads or unrelated main advancement; Implementation COMPLETE requires fresh independent Production proof. Arbitrary or other Stage 2 tracked repairs and ungated merge/Production publication remain unauthorized.

The post-Iowa hardening amendment is controlling where it makes the execution path
more specific than the older fast-path wording. The site-completeness protocol is
controlling for research-accounted venue/location/H-A-N gaps and the independent
post-reconciliation publication gate. The research-freeze self-challenge is controlling
for the final adversarial review required before a Research lane may certify large or
suspicious residual debt as genuinely unresolved. The Stage 1 game-universe contract is controlling for Stage 1 durability, discrepancy
repair, and completion semantics. The Research convergence/stopping policy is controlling
for proportional continuation in Stage 1, opponent identity, Stages 3A/3B, and Stage 6; it prevents already researched residual ambiguity from becoming an
open-ended second research cycle without weakening substantive acceptance gates. The
shared-reference authority policy is controlling for the boundary between parallel
Research findings and authoritative protected-main/global reference mutation. The
post-Texas A&M implementation efficiency/recovery standard is controlling for phase-sized
owner interaction, compact diagnostics, durable checkpoints, and failure recovery. The
published-opponent identity census is the read-only scoreboard for stale/duplicate
opponent identity debt on already published school packages. The non-D1 owner sanity
scan is controlling for the required lightweight owner review of every target school's
distinct `NON_D1` opponent population before that school first becomes eligible for
tracked integration. The program top-level scope reference is controlling as the default
owner-supplied research baseline for each current D1 program's accepted top-level /
Division I-equivalent history intervals.

The complete-institutional Research protocol is controlling for ordinary unpublished-school
Research under the new publication-history standard. Ordinary Research establishes the
full recognized institutional varsity universe from researched inception through the
required completed-season cutoff while preserving `program-top-level-scope.csv` as
classification authority only. For pre-protocol unfinished/frozen lanes, preserve the
latest authenticated checkpoint/Freeze as parent authority and extend only the omitted
institutional population plus directly affected downstream obligations; do not restart or
re-research accepted rows merely because scope widened. A genuine `INCEPTION+` lane needs
no retrofit solely for symmetry. These unpublished-school retrofits remain ordinary Research
and later ordinary Implementation, never `ALL_HISTORY_EXPANSION`.

All-History Universe compatibility transition: top-level scope is classification
authority, not institutional program inception. The program registry's
`program_inception_season` / `history_coverage_status` fields govern the new
publication-history semantic layer. Until later generic maintenance units migrate each
workflow, existing Research/Implementation/publication consumers may continue using the
legacy history-scope fields as an explicit compatibility boundary; do not treat that
temporary behavior as proof that top-level scope and institutional inception are the
same fact. A genuine postseason tournament played while the target program is outside
its accepted top-level scope ordinarily uses `POSTSEASON`; `CONFERENCE_TOURNAMENT`
remains the D-I/top-level conference-tournament taxonomy.

Implementation intake authentication has a narrow owner-designated-artifact fallback.
A precomputed Research Freeze ZIP SHA-256 and final status card remain the preferred
bootstrap inputs. If the owner explicitly identifies exactly one attached ZIP as the final
accepted `RESEARCH_FROZEN` artifact but does not separately copy its checksum/status card,
do not stop solely for that omission. Compute the exact ZIP SHA-256, verify the flat
six-file contract, run the permanent research acceptance gate, inspect the package's
required freeze evidence (including the non-D1 owner scan and pre-freeze self-challenge
when applicable), and check available durable authority for a competing/superseding
artifact. When those checks are clean, the owner's explicit artifact selection authenticates
which bytes are being accepted and the computed digest becomes the immutable Research
Freeze transport identity for downstream requests. This is not permission for an arbitrary
newly discovered ZIP to self-authenticate; any conflicting candidate, supersession evidence,
or materially missing freeze evidence remains a STOP. A history-scope contradiction may be
recorded by the read-only Stage 1 inventory and resolved before Integration Freeze/Phase 0;
it does not by itself justify skipping that complete inventory.

### Post-publication corrections

For a bounded correction to an already-published school, read
`docs/post-publication-correction-lifecycle.md`. That workflow is additive and isolated:
do not route a new school through it, do not weaken ordinary new-school Research acceptance
or Phase 0 behavior, and do not turn a bounded correction into a whole-school re-research
merely because current policy exposes unchanged legacy debt. Correction freeze authority is the exact accepted delta against an immutable published baseline. The ordinary correction path retains current-main staging and downstream Gate 1 / sealed apply / Preview / Production-proof safeguards. A correction may bypass Stage 2, Gate 1 and sealing only through the permanent machine-checked micro-correction rule in `docs/post-publication-correction-lifecycle.md`: exactly one representation-only opponent-normalization source row (plus at most its one supporting opponents row), with an exact in-place canonical/assertion rekey and rebuilt public JSON. Package-only `conferences.csv` corrections remain on the ordinary correction path until a deterministic global conference-membership publication mutation is implemented. That fast path still requires an exact current-main patch, normal PR/CI, exact PR-head Preview, one explicit owner Preview approval, exact merge proof and Production proof.

Owner-directed website card-only text/grouping corrections use `docs/card-presentation-corrections.md`: exact single-school configuration scope, independent actual-data rendering proof, one explicit Preview approval, exact merge and Production proof; no historical reconciliation or Gate 1. An active school may use the exact direct-card mode of the guarded RELEASE_PRESENTATION_REFRESH against its original, independently verified unapproved Preview. All original seal, fresh verification, final Preview and Production requirements remain mandatory.

Research lanes must read `data/reference/program-top-level-scope.csv` at startup. When the
target school is present and authoritative evidence encountered during ordinary research
does not materially contradict the row, use that scope without asking the owner to restate
when the program became or remained top-level. Multiple listed intervals are controlling;
do not collapse them to only the current stint. Bring scope back to the owner only for a
genuine contradiction, ambiguous school identity, or a target absent from the reference.

Before `RESEARCH_FROZEN`, every target-school package must explicitly record its accepted
top-level scope inside the six-file portfolio. The package must either confirm the current
reference expression or explicitly state the superseding accepted expression and its basis.
That frozen scope statement is settled historical authority for serialized Implementation.
Implementation must not ask the owner to reapprove it merely because current protected main
still carries an older scope row. During the target school's guarded Phase 0, reconcile the
same accepted scope into both `data/reference/programs.csv` and
`data/reference/program-top-level-scope.csv`. A target-school-only scope correction carried
by its own frozen package is normal serialized school-integration authority, not a separate
Control Center maintenance batch. Reopen scope only if current-main/new evidence creates a
genuine historical contradiction or the frozen package is itself ambiguous/superseded.

For Stage 3A, `docs/stage3a-regular-season-site-research.md` is controlling for
research responsibility, venue-completeness expectations, stopping, canonical/shared
reuse, the required Stage 3A-0 through Stage 3A-4 architecture, and the mandatory final
row-level Stage 3A state. `docs/stage3a0-local-only-contract.md` is controlling for
Stage 3A-0 execution scope. `docs/stage3a1-source-fanout-contract.md` is controlling
for Stage 3A-1 source hierarchy, fanout, and convergence.
`docs/stage3a3-neutral-tranche-contract.md` is controlling for Stage 3A-3 tier
boundaries, tranche sizing, source fanout, and neutral-venue convergence.

Stage 3A substages are owner-facing boundaries; evidence classes inside 3A-1 through 3A-3
are not automatically owner-facing boundaries. Use the **largest safely completable
meaningful tranche**. Bundle multiple small families that use the same research mode;
avoid both repeated 3–8 row micro-checkpoints and open-ended sweeps across large
heterogeneous residuals. Independent row-level adjudication remains capped at 25 rows per
turn, but a homogeneous residual already at or below that ceiling should normally be
processed as one tranche. Systematic institutional schedule-notation classification across complete applicable populations is mechanical work, not subject to the 25-row independent-adjudication cap.

For new Research lanes, Stage 1 must serialize structured `game_type` on every game and Stage 2 must preserve it. Stage 1 must also distinguish the primary source's actual historical-results cutoff from the target package's required completed-season cutoff. Never derive either cutoff from a media-guide title or filename: a preseason guide may normally stop after the prior completed season, while a later already-completed season must be supplemented from official institutional schedule/results evidence. A current-policy Stage 2 COMPLETE checkpoint must also contain a full game-level `structured-stage2-ledger.csv`: carry forward the accepted Stage 1 game rows, write the resolved Stage 2 opponent key onto every row, preserve literal/raw source fields, and preserve any already-established H/A/N. Stage 2 COMPLETE must additionally serialize the package-ready accepted opponent mapping as `stage4-authoring/opponents.csv` under `docs/research-stage4-authoring-contract.md`; a per-game opponent key alone is not durable enough for later package authoring. Apply the institutional schedule-notation standard in `docs/stage3a1-source-fanout-contract.md` to accepted source evidence by Stage 2 wherever support is already available: `at`/`@` preceding the opponent supports `AWAY`, explicit neutral markers support `NEUTRAL`, `vs.` follows the established source convention, and genuinely unmarked rows within a demonstrated marking convention ordinarily support `HOME`. Consistent institutional usage can establish a convention without a printed legend. Preserve literal/raw notation and convention provenance; apply supported rules across the complete applicable population. Do not delay Stage 1 or open new site research in Stage 2. Leave unsupported, ambiguous, or contradictory cases for Stage 3A-1 (use `site_type=UNKNOWN` where H/A/N is not established); never infer H/A/N from geography or missing extraction.

Stage 3A-0 is **checkpoint-only and command-first**: after owner authorization and protected-main SHA confirmation, invoke `python tools/research_stage3a0.py <school_key> <stage2-checkpoint.zip> --main-sha <sha>` (or pass the structured Stage 2 ledger directly). The tool owns checkpoint-ledger selection, legacy Stage 2 mechanical materialization when the checkpoint itself contains both a full game ledger and a complete label-level opponent mapping, readiness, census/partition, modern/historical neutral split, and exact downstream queue emission. That compatibility join is mechanical only: require complete opponent-label coverage, preserve raw site tokens, and use `site_type=UNKNOWN` rather than inferring H/A/N. Stage 3A-0 does **not** perform a canonical/project-evidence join and does not require repository basketball state.

If no runnable checkout is present, use the exact-tool portable path in `docs/research-portable-execution.md`: first fetch the exact `tools/research_stage3a0.py` file through the authenticated GitHub connector at the confirmed full protected-main SHA and write those exact bytes to temporary storage. If that authenticated content cannot be materialized into the execution filesystem, use the short-retention exact-SHA Actions artifact `research-stage3a0-tool-<sha>`, verify it with `tools/research_stage3a0_portable.py`, and run the unchanged permanent tool against the authoritative checkpoint/ledger with explicit `--main-sha`. Do not use codeload, clone, or a full repository archive merely for Stage 3A-0. Report `STAGE_3A0_EXECUTION_ENVIRONMENT_UNAVAILABLE` only when the lane cannot access the checkpoint/ledger or cannot execute the exact permanent tool through either authorized transport.

**Stage 3A-0 performs zero historical research and zero project-evidence discovery.** Do not browse institutional sites, media guides, newspapers, external PDFs, opponent packages, canonical data, or venue sources in order to reduce its queues. Large HOME, UNKNOWN, or NEUTRAL residuals are valid mechanical outputs. Read the terminal `stage3a0-status.json` before reporting completion. A pre-hardening checkpoint that lacks a required field uses only the documented narrow compatibility migration + declared-intent validator; do not improvise a repair inside 3A-0.

At the outset of 3A-1, complete any remaining systematic institutional notation pass under the institutional schedule-notation standard in `docs/stage3a1-source-fanout-contract.md`; research only genuine residuals, ambiguities and contradictions, preserving previously accepted values unless properly adjudicated. 3A-1 must bound **source fanout as well as row count**. Before opening external sources,
define coherent evidence classes and use the required hierarchy: accepted project evidence,
target-school institutional evidence, obvious opponent institutional evidence, then at most
one specific high-yield authoritative fallback family when justified. Generic web search is
discovery-only, not an evidence class. Do not fan out through Reddit, forums, mirrors,
aggregators, random wikis, or unrelated search results merely because institutional evidence
did not resolve a row. A <=25-row queue is not permission for <=25 separate deep web
investigations. After the obvious authoritative paths are exhausted, converge the row/class
as supported or `RESEARCHED_UNRESOLVED` and move on. 3A-1 should also use population-level
convergence for homogeneous ancient historical/non-D1 H/A/N residuals after the obvious
systematic institutional/reciprocal opportunities are exhausted. 3A-2 should use authoritative home-facility chronology plus a
default-with-exceptions model rather than re-proving ordinary modern HOME venues game by
game. Ancient HOME venue debt may terminalize after the reasonable systematic paths are
exhausted, but complete supported city/state must be written through before 3A-2 closes;
systematically established source-program HOME geography may be propagated across
already-established HOME rows when no accepted evidence indicates an alternate location.
3A-3 must begin with the permanent `tools/research_stage3a3_tier1.py` accepted-evidence pass. For a nontrivial neutral population, Tier 1 is a mechanical durable boundary and must not be combined with active modern recurring research. Read `stage3a3-tier1-status.json` before reporting its status; unmatched Tier-1 rows authorize no source discovery. After Tier 1, 3A-3 should proceed in the default order: modern recurring families,
modern one-offs, then one historical (1995-96 and earlier) regular-season neutral
location-enrichment pass. A Stage 3A-3 turn must stay within one coherent neutral-research
tier/research mode after substantial research begins. Modern recurring families should be
resolved at family/event level where supported. For the historical pass, use accepted
project evidence plus the obvious systematic event/host/participant opportunity to preserve
event/city/state and opportunistic exact venues. Once city/state is established, do not
open another source path solely to recover the building; terminalize the blank building as
historical enrichment debt rather than creating another owner-facing package.

Regular-season `OPPONENT_HOME` exact-building reconstruction remains outside active
source-school research unless usable accepted venue evidence is already present. For
regular-season neutral venue research, **modern means 1996-97 through present** and U.S.
neutral sites retain the strong exact-venue expectation. For any neutral-site game outside
the United States, supported city + country and, where applicable, state/province/territory/
first-level administrative area is sufficient; accept an exact building when the same
obvious source immediately supplies it, otherwise spend no further research time solely on
the building. For 1995-96 and earlier, use the
location-first historical standard: preserve supported event/city/state and accept an exact
building when the same obvious evidence directly supplies it; once city/state is known, do
not continue solely to recover the building. Surviving building blanks are nonblocking
historical enrichment debt. This shortcut applies only to regular-season neutral rows.
Only the explicit owner-authorized, per-row opponent-host campus
conference-tournament road exception in docs/site-completeness-protocol.md
may retain unresearched opponent-building debt; it does not authorize
any inferred venue or waive NCAA/NIT or other postseason obligations.
NCAA, NIT, conference-tournament, and other postseason exact venues remain active Stage 3B
research obligations for U.S. sites and must be researched to exhaustion. The
outside-the-United-States neutral locality-sufficient exception applies to postseason exact
building research as well. Do not infer H/A/N from
geography or a venue from city/event custom/nearby editions.

For confirmed conference-tournament games, consult the owner-authorized shared site reference
under `docs/conference-tournament-site-reference.md` before opening external site research.
A scope-matching `COMPLETE` row is accepted shared project evidence for venue/city/state and
normally avoids redundant site re-research absent material contradictory authoritative evidence.
The reference does not establish postseason classification or H/A/N. Missing, `PARTIAL`,
`UNCERTAIN`, `UNRESOLVED`, campus-round, boundary-mismatched, or contradicted cases remain
active Stage 3B research-to-exhaustion obligations.

For current-policy lanes, Stage 3B COMPLETE is not durable until the checkpoint contains manifested `stage4-authoring/opponents.csv`, `stage4-authoring/venues.csv`, and `stage4-authoring/conferences.csv` and passes `python tools/research_stage4.py preflight <school_key> <stage3b-checkpoint.zip>`. Existing authoring members must be carried through every Research checkpoint; Stage 3A/3B update only the accepted table they own.

Stage 4 is **mechanical and command-first**. Run `python tools/research_stage4.py author <school_key> <stage3b-complete-checkpoint.zip> --main-sha <sha>`. The coordinator authors the six-file package from durable Stage 3B state, generates mechanical notes/source notes, and invokes the permanent closeout. The closeout owns Stage 3B parent/game-ID/core-semantic reconciliation, permanent research acceptance, deterministic package/checkpoint emission, and the complete distinct `NON_D1` owner-scan generation. The tools may mechanically read either current or accepted legacy Stage 3B field/topology vocabularies in memory while preserving the original parent ZIP bytes/hash. Missing current-policy authoring state is a prior-stage durability defect, not permission to reconstruct opponent/conference decisions from current registries or chat memory. When no runnable checkout is present, use the exact-SHA `research-stage4-tool-<sha>` artifact path in `docs/research-portable-execution.md`. Do not begin Stage 5 automatically.

### Research Stage 1 execution

Stage 1 follows `docs/stage1-game-universe-contract.md`.

Do not keep the authoritative game universe only in scratch reasoning while recursively
researching historical discrepancies. Once the candidate universe, season census,
exclusions, and discrepancy classes are mechanically known, serialize the baseline ledger
and exact residual queues before opening an extended historical discrepancy campaign.

Stage 1 may close with explicit nonblocking field-level debt when game identity/inclusion,
season accounting, and on-court result are stable. Exact-date blanks and score
contradictions are not automatically blockers. Once the Stage 1 completion conditions are
satisfied, checkpoint/close out instead of opening another source family merely because one
might exist.
A narrow exception for primary-source-acknowledged but unidentified historical games is
controlled by `docs/stage1-game-universe-contract.md` §3 and the read-only exact-checkpoint
`tools/research_stage1_coverage_gap.py` audit. Never invent anonymous game rows or
silently fold unidentified games into the identified-game total; eligibility alone does
not close Stage 1 or authorize Stage 2.

This is an internal execution boundary, not a new owner gate. The owner should still
normally experience one Stage 1 return and then a simple `Proceed` to Stage 2.

Durable checkpoints control continuity, but **one Research chat is the normal baseline**.
Do not plan routine chat replacement merely because a major stage/substage boundary was
reached. Stay in the same healthy chat across ordinary `Proceed` transitions; roll to a
verified checkpoint only when context, rendering, or execution shows concrete degradation.
Ordinary owner continuation should still require only a short `Proceed`; do not make the
owner relay every small evidence class.

### Research shared-reference authority

Research may fully establish historical identities that have global implications, but an
independent school Research lane must not directly mutate protected-main shared registries.
Carry a settled but not-yet-registered identity forward as `Historical identity: RESOLVED`
and `Global registration: PENDING_CURRENT_MAIN_REBASE` with enough evidence/detail for
serialized Implementation to reconcile it mechanically. General permission to mutate
repository or research state does **not** authorize protected-main shared-reference writes.
If early global registration is genuinely useful across active lanes, use an explicitly
authorized dedicated maintenance branch/PR under `docs/shared-reference-authority.md`.
Any shared-reference mutation must pass both repository validation and declared-intent diff
validation; unrelated shared-row changes are a STOP.

Any Control Center-authorized duplicate physical-venue repair or exact in-place geography
correction affecting existing global/published state may be executed through the guarded
remote `VENUE_IDENTITY_MAINTENANCE` operation. Geography correction is limited to a settled
existing venue ID/key whose physical identity is unchanged; it must hash-bind the exact old
and new geography, update registry-backed canonical/published venue geography, and preserve
literal source assertions and documentary site evidence. The operation accepts only one exact
hash-bound venue-maintenance spec plus explicit Control Center authority, acquires the global
mutation lock, invokes unchanged `tools/venue_identity_transaction.py` against exact protected
main, publishes only to a dedicated `maintenance/<school>-...` branch through CAS, and requires
an independent replay to the exact same successor tree. It never pushes protected `main`,
creates/merges a PR, or creates new historical authority. Ordinary target-school new venue
registration remains Phase 0 authority and must not be routed through this maintenance path.

1. Execute serialized Implementation either in the project Codespace on `data/<school_key>-onboarding` or, through stable Phase 0, the read-only Stage 2 capability census, the narrowly authorized opponent-display representation repair, exact-map proposal rehearsal through `OWNER_GATE_1_READY`, exact-owner-approval `STAGE2_GATE1_FILL`, `STAGE2_PRESEAL_REHEARSAL`, cryptographic `STAGE2_GATE1_SEAL`, and transactional `STAGE2_SEALED_APPLY`, via the guarded remote runner in `docs/remote-implementation-runner.md`; never mutate protected `main` directly.
2. Treat `RESEARCH_FROZEN` as an executable acceptance state. Run
   `python tools/onboarding_hardening.py research-check ...` on an incoming six-file
   portfolio before Phase 0. A portfolio may preserve genuinely unresolved historical
   site facts, but HOME venue/location gaps, UNKNOWN H/A/N, and non-postseason neutral gaps
   must be explicitly research-accounted; silent blanks do not pass. Conference-tournament,
   NIT, and other postseason exact venues must be researched to exhaustion with any genuine
   survivor explicitly documenting the authoritative paths exhausted. NCAA rows retain the
   stricter mandatory complete-site requirement.
   A Research lane must also complete the required adversarial pre-freeze self-challenge
   in `docs/research-freeze-self-challenge.md`; a mechanical `research-check` pass alone
   is not sufficient to certify `RESEARCH_FROZEN`. `unresolved opponent identities = 0`
   is also not sufficient if a current program has been assigned a stale/local key: the
   self-challenge must compare suspicious current/non-D1 identities against current global
   program keys and published reciprocal alias evidence. For newly researched schools,
   immediately before final `RESEARCH_FROZEN`, present the owner with the complete distinct
   `NON_D1` opponent list, game counts, and representative raw labels under
   `docs/non-d1-owner-sanity-scan.md`; any owner-flagged identity must be explained or
   corrected before freeze.
3. Before any Stage 1 mutation, run the complete read-only reconciliation inventory with
   `python tools/implementation_stage1_inventory.py <school> <research.zip> ...`.
   The controlling artifact is `.onboarding/<school>/stage1-reconciliation.json`.
   Discovery must collect the complete current-main venue/program blocker population;
   do not use repeated Phase 0 attempts as a blocker-discovery loop. If the inventory
   identifies shared/global maintenance affecting already-published/global state, present
   one consolidated maintenance scope and obtain explicit Control Center authorization
   before opening/merging that dedicated maintenance batch. Pure target-school new
   identities and mechanically safe Phase 0 registrations remain normal Implementation
   authority. This includes reconciling the target school's explicit frozen history-scope
   expression into its own `programs.csv` metadata and the corresponding single row in
   `program-top-level-scope.csv`; that target-row correction does not require a separate
   maintenance PR or renewed owner scope approval. After the inventory is clean, perform current-main rebase and stable Phase 0
   staging with `python tools/stage_research_portfolio.py ...`; mutation remains fail-fast.
   Recheck both physical venue identity and opponent/program identity against current main;
   an intervening school may establish the authoritative global key/alias that a frozen
   portfolio did not yet know. Reconcile any settled Research shared-reference proposals
   under `docs/shared-reference-authority.md`; do not reopen their historical conclusion
   unless current-main evidence creates a genuine conflict. For portfolios that reached `RESEARCH_FROZEN` before the non-D1 owner
   sanity-scan policy was adopted, perform that same complete owner scan during
   current-main rebase and resolve any flagged identities before declaring
   `INTEGRATION_FROZEN` or beginning tracked Phase 0; do not reopen unrelated historical
   research merely to add this checkpoint.
4. Run `python tools/implementation_stage2.py <school_key>` from the clean Phase 0
   checkpoint. The coordinator must pass the Integration Freeze semantic-drift guard,
   regenerate authoritative preflight, and write both
   `.onboarding/<school>/implementation-stage2-status.json` and the durable
   `.onboarding/<school>/implementation-stage2-capability-census.json`. A blocker-free
   raw preflight is **not** `PREFLIGHT_READY`; the durable state is
   `CAPABILITY_CENSUS_READY` until the complete currently detectable Stage-2
   representation/capability population has been classified and the exact recommendation
   map survives disposable proposal rehearsal. Decision count is informational, not a
   target to reduce. If the census or rehearsal exposes a generic permanent-tool defect,
   finish classifying the complete currently detected defect population and define one
   consolidated repair scope before merging the first tooling repair. Do not use
   rerun/regeneration as the discovery mechanism. If a later same-family manifestation
   is structurally unreachable until the first repair or a deterministic tracked-state
   transition succeeds, treat that as a dependent follow-on repair under the same Stage 2
   authority: name the dependency, add exact regression coverage, rerun the complete
   coordinator, and continue without a Control Center relay. If the repair correctly
   changes the Stage 2 source population or decision universe while preserving frozen
   historical authority, discard the stale universe/map fingerprints and recompute them;
   that mechanical fingerprint change is not an owner gate. A repeated unchanged
   topology or an expanding/unclear defect family must stop at a durable same-phase
   checkpoint rather than becoming an open-ended repair loop. Do not create a second
   Research/adjudication cycle by rewriting frozen dates, scores, overtime, H/A/N,
   venue/location meaning, game type, postseason round, result, or literal source evidence.
5. Present every owner-relevant decision as one consolidated Gate 1 batch. Every
   game-specific review item must show its date. If date is disputed, show the source
   date and canonical date separately; never collapse them into one date. Supported
   historical corrections discovered during Implementation remain in this packet rather
   than being pre-applied.
6. Obtain one explicit owner decision and evidence basis for every pending row. Before
   presenting the batch, research each row and provide a recommended disposition; the
   owner may approve routine recommendations in bulk.
7. Encode the approved batch with
   `python tools/onboarding_hardening.py fill-review ...` rather than a school-specific
   CSV-editing script. Let the tool expand selected versus rejected conditional identity
   rows. When Gate 1 authorizes a newly discovered historical correction, encode it with
   `source_patch_by_decision` / `canonical_patch_by_decision` rather than editing the
   frozen source package first.
8. Before cryptographically sealing Gate 1, run
   `python tools/onboarding_hardening.py rehearse-review <school_key>` directly or use the guarded remote `STAGE2_PRESEAL_REHEARSAL` operation against the exact fresh-verified filled-review checkpoint. This disposable
   pre-seal rehearsal must pass ingestion, reconciliation, publication metadata,
   validation, target no-op, implementation site completeness, accomplishment
   verification, deterministic site build, unit tests, changed-path allow-list, and
   whitespace checks without mutating the real tracked repository.
9. If a purely technical repair changes tracked inputs after owner approval, regenerate
   preflight and use `python tools/onboarding_hardening.py carry-forward ...`. Carry
   approval forward only when the exact decision IDs and every substantive decision
   input are unchanged; otherwise return only the changed/new historical decisions to
   the owner.
10. Seal with `python tools/onboard_school.py <school_key> --approve ...` only after the
    pre-seal rehearsal passes, or use guarded remote `STAGE2_GATE1_SEAL` against an exact fresh-verified `READY_TO_SEAL` checkpoint. The remote seal must replay pre-seal against current protected-main runtime before invoking the permanent approval path. Apply only with the exact emitted final approved-plan hash.
11. The sealed apply must remain transactional and must pass validation, target no-op,
    implementation site completeness, accomplishment cross-check, deterministic site
    build, unit tests, and whitespace. It may run directly or through guarded remote `STAGE2_SEALED_APPLY`, which must consume the exact fresh-verified seal hash, acquire the global mutation lock, persist write-ahead before target publication, publish only through expected-predecessor CAS, and independently replay the apply to prove exact successor-tree equivalence. Known source/reciprocal site evidence must not be
    lost behind canonical blanks unless field-specific reconciliation provenance explains
    why the canonical field remains unresolved.
12. Run `python tools/release_school.py <school_key> --prepare`.
13. Stop for the owner to visually approve the exact PR preview.
14. Merge only with `--merge --preview-approved`; require the exact merged SHA to reach
    a successful Production deployment and match production JSON.

Historical uncertainty remains valid. Never infer game identity, inclusion, date,
site, venue, opponent, or a controlling canonical fact merely to make the workflow
pass. Preserve source `raw_text`, explicit researched-unresolved metadata, and approved
unresolved discrepancies.

### Exceptional owner-approved pre-Integration expansion corrections

A genuine and explicitly owner-approved historical correction needed before
All-History expansion Integration Freeze may use only the narrow, hash-bound
candidate-only overlay defined by
`docs/expansion-preintegration-owner-correction-contract.md` after explicit
Control Center authorization for that exact scope. It never changes the
original Research Freeze, never creates a generic historical override, and
never substitutes for complete Owner Gate 1. All original Stage 1, Integration
Freeze, guarded Phase 0, independent replay, seal, Preview and Production
boundaries remain in force.

## All-History expansion Implementation acceptance boundary

Before any **new** ALL_HISTORY_EXPANSION school acquires the serialized Implementation lane, current protected `main` must pass:

`python tools/all_history_expansion_implementation_acceptance.py`

This is a repository-wide readiness gate, not a school Research decision. A failure blocks starting the next expansion Implementation and belongs in generic maintenance/Control Center hardening rather than being discovered piecemeal from the target school's live lane. The gate must remain count-agnostic as completed expansion schools migrate from `LEGACY_TOP_LEVEL_ONLY` to `COMPLETE_INSTITUTIONAL`, and must authenticate the current expansion workflow/orchestration contracts. It does not replace Research Freeze, Phase 0, Stage 2, Owner Gate 1, Preview, Owner Gate 2, or Production proof.

An expansion Implementation already beyond Gate 1 when this boundary is introduced may be frozen and resumed only after current protected `main` passes the gate; do not roll back accepted historical authority merely to re-enter the pre-Implementation boundary.

## Implementation efficiency and recovery

* Use one fresh Implementation chat per school, but do not assume that a fresh chat alone prevents context bloat. Keep verbose logs and large evidence tables in durable files rather than the conversation whenever possible.
* Batch deterministic technical work by phase. One owner relay per reversible phase is the default; one-command-at-a-time copy/paste loops are a process regression unless a real blocker requires them.
* **Disjoint Stage 2 current-main refresh is school-lane authority.** When an already-authorized Stage 2 onboarding branch is behind protected `main` only because protected-main work landed elsewhere, and permanent `STAGE2_CURRENT_MAIN_REFRESH` proves the target-only changed-path population and intervening-main changed-path population are disjoint with no historical/shared authority conflict, the school lane may execute and fresh-verify that refresh under the existing Stage 2 authorization. No separate Control Center approval is required merely because current main advanced. If the changed-path populations overlap, the tool reports ambiguity/divergence, or historical/shared meaning changes, stop at the genuine authority boundary.
* After a generic tooling-only protected-main advance during Stage 2, when the exact prior decision universe and recommendation map are expected to carry forward unchanged, prefer the repository-owned `STAGE2_REFRESH_CENSUS_PROPOSAL_V1` phase continuation on the guarded current-main refresh request. It must still fresh-verify the refresh, run/fresh-verify an ordinary census, require the exact expected decision-universe SHA, then run/fresh-verify the ordinary exact-map proposal. A changed universe or blocker stops the chain; the continuation never creates Gate 1 authority. Do not make the owner manually schedule those three requests when this path applies.
* After the owner explicitly approves the exact Owner Gate 1 packet and the ordinary `STAGE2_GATE1_FILL` request carries that exact approval, prefer the repository-owned `STAGE2_GATE1_FILL_TO_APPLY_V1` continuation for the purely technical Stage 3 chain. It must fresh-verify fill before queuing pre-seal, require `READY_TO_SEAL` plus fresh equivalence before queuing seal, fresh-verify the exact cryptographic seal before queuing sealed apply, and leave sealed apply's ordinary independent fresh verification intact. The continuation cannot originate before Gate 1 approval and never creates or changes historical authority.
* **Frozen release PR current-main revalidation.** If generic protected-main tooling advances after an exact sealed school release PR is already open, do not mutate or merge current main into the sealed school head merely to refresh CI. The two required opponent-identity PR workflows validate the exact frozen PR head against live protected `main`. The school/Control Center lane may perform one controlled close/reopen cycle of that already-open PR through the GitHub connector to emit a fresh native `pull_request: reopened` event under the existing release-preparation authority. Require the PR head SHA and exact body to match both before close and immediately after reopen; abort if either changed. This changes PR state only transiently; it creates no Owner Gate 2 approval, historical authority, release mutation, or permission to merge. Fresh checks must still prove live-main stability and exact PR-head parent binding.
* After the owner starts release preparation with one `Proceed`, prefer `RELEASE_READINESS_TO_PREVIEW_V1` on the ordinary `RELEASE_READINESS` request. Fresh readiness must preserve and independently reproduce the exact PR body plus a connector-owned PR packet containing base `main`, exact head branch/SHA, canonical title for a newly created PR, and the exact future Preview request ID. The school Implementation chat must create or reuse the exact same-repository/head/base PR through its GitHub connector, restore the packet body exactly, immediately submit the bound `RELEASE_PREVIEW_VERIFY` request, and continue heartbeat supervision through fresh `OWNER_GATE_2_READY` without another owner relay. Actions `GITHUB_TOKEN` PR creation remains forbidden; Owner Gate 2 remains a hard stop.
* After the owner explicitly approves the exact Preview with `APPROVED. Proceed`, prefer `RELEASE_GATE2_TO_PRODUCTION_V1` on the ordinary `RELEASE_GATE2_APPROVAL` request. Fresh Gate 2 verification must preserve and independently reproduce an exact connector-owned merge packet containing the approved PR number/head, base `main`, exact approved main predecessor, required merge method `merge`, and exact future Production-proof request ID. The school Implementation chat must execute only that packet through its GitHub connector, immediately submit the bound `RELEASE_PRODUCTION_PROOF` request using the returned merge SHA, and continue heartbeat supervision through independent Production proof and `IMPLEMENTATION COMPLETE` without another owner relay. The remote runner still cannot merge protected main.
* **Owner authorization persists through the named phase.** A successful internal checkpoint, a different guarded operation name, or a fresh-verification substep does not consume that authorization and does not create a new owner boundary. Continue autonomously through the deterministic substeps of the already authorized phase while exact identities and authority remain unchanged; stop only for a genuine blocker, changed historical meaning, shared/global authority, an explicit owner gate, or unsafe recovery state.
* **Deterministic recovery inside an authorized phase is not automatically an owner boundary.** An accepted remote request remains non-replayable, but when the failed operation is read-only with respect to tracked basketball state (or permanent recovery can objectively prove `NOT_ATTEMPTED` / `PREPARED_NOT_PUBLISHED`), the school lane may submit the repository-owned exact recovery/abandonment request, require control to return safely to `IDLE`, correct the mechanical request defect under the same phase authority, and continue. This includes payload-hash/request-envelope mistakes that occurred before any target publication. Do not ask the owner to relay recovery merely because `recovery_required=true`. Stop for owner/Control Center only when recovery is `DIVERGED_STOP`, mutation state is ambiguous, the target/main authority changed materially, a recovery action would itself require new historical/shared mutation authority, or permanent tooling cannot prove a safe classification.
* **Decision-universe hashes are technical fingerprints, not owner authority by themselves.** If a generic tooling/planner correction causes already-frozen, already-accepted target-school rows to enter or leave the Stage 2 planner exactly as current policy requires, invalidate the stale census/universe/recommendation-map artifacts, rerun the complete Stage 2 coordinator, and continue under the same Stage 2 authorization. A changed `decision_universe_sha256` caused solely by correcting mechanical coverage, indexing, normalization, or planner eligibility is **not** an owner or Control Center gate. The school lane must prove that the underlying frozen historical authority did not change and must report the newly computed universe. Any genuine historical decision rows newly exposed by that correct universe are researched/matured and presented at the ordinary consolidated Owner Gate 1; do not ask the owner to approve the hash change itself.
* **School-lane tooling-repair delegation.** When an already-authorized Research stage or Implementation phase is blocked solely by a generic permanent-tool, workflow, transport, or validator defect, that same stage/phase authority includes a **bounded same-family tooling-repair sequence**, including the exact-head merge of each necessary narrow tooling-only protected-main PR, when every repair changes only generic tooling/tests/workflows/documentation, adds regression coverage for the exact exposed failure topology, passes the repository-required exact-head validation plus an exact target-school candidate/runtime rehearsal when applicable, and introduces no school package, canonical-game, generated-public-data, shared/global basketball-registry, owner-gate, publication, or policy-authority mutation. Prefer one consolidated PR for the complete currently detectable defect population. A follow-on PR in the same family is permitted without renewed Control Center authorization only when the later manifestation was **not mechanically observable until a prior authorized repair or deterministic state transition completed**; the lane must name that dependency explicitly, prove the prior repair remains valid, add regression coverage for the newly reachable topology, and rerun the full permanent stage/phase coordinator. The school lane must reauthenticate current protected `main` immediately before each merge, require the PR head to remain exact and cleanly mergeable, use the repository's normal merge method, authenticate the resulting merge parents, refresh protected main, and rerun the permanent stage/phase entrypoint. **Tooling authority is phase/family-persistent; it is not consumed by the first PR. Do not route a same-family follow-on merge to the Control Center merely because another tooling PR already merged in that phase.** Stop and preserve a durable checkpoint if the same failure topology repeats unchanged, the defect family materially broadens, repeated repair/regenerate cycles become the discovery mechanism, or the work ceases to be a bounded coherent repair. Such a stop is a same-phase recovery/yield, not automatically a Control Center escalation; escalate only if the repair changes historical meaning, shared/global basketball state, policy/authority semantics, mutation scope beyond the already-authorized stage/phase, serialized-lane ownership, or recovery safety.
* **Repair completion restores the ordinary school-stage boundary; it does not create a Control Center gate.** If a prior bounded tooling authorization explicitly excluded the live school mutation that comes *after* the repair (for example live `PHASE0` / `EXPANSION_PHASE0`), that exclusion limits only the repair unit. Once the repair is merged, protected main is refreshed, and the permanent school-stage entrypoint is rerun cleanly, route the school to the ordinary next owner-facing boundary. When current policy classifies that next step as normal target-school Stage 1/Phase 0 authority—such as mechanically safe target-school registrations or an already-settled explicit reuse—the owner may authorize it with ordinary `Proceed` in the school chat. **Do not reinterpret the expired repair-unit limit as a requirement for fresh Control Center authorization.**
* **School-scoped owner-authority serialization is not a Control Center gate.** When a controlling Research contract requires a protected-main owner-authority registry entry to close the target school's already-authorized Research stage, and the owner has already supplied the exact substantive decision, the school Research lane may create and merge one narrow additive target-school authority entry under that same stage authority. The entry must be hash-bound to the exact target-school checkpoint/ledger/census required by the permanent tool, preserve the owner's exact disposition/provenance, add or replace only the target school's case as explicitly permitted by the registry contract, pass exact-head validation, and make no change to another school's authority, shared/global basketball identity, canonical/public data, policy semantics, or executable mutation scope. Reauthenticate protected main immediately before merge and rerun the permanent closeout afterward. **Do not route the owner to the Control Center merely to serialize an already-made target-school decision.** A new historical judgment, cross-school authority change, registry-schema/policy change, or mutation of shared basketball truth still requires the appropriate owner/Control Center boundary.
* A healthy in-flight remote request is not a reason to manufacture an owner task, and owner attention is not a scheduling primitive. When repository automation is already accepted, queued, or running and **no further chat action can advance it**, end the turn with the exact workflow link and `NEXT OWNER ACTION: NONE — AUTHORIZED PHASE RUNNING`. Use `CONTINUE — SAME PHASE AUTHORITY PERSISTS` only when automation is no longer carrying the phase and another chat turn must actually submit or execute the next deterministic same-phase operation. Repeated transport resumes inside one deterministic phase indicate missing repository orchestration and should be fixed rather than normalized.
* **Phase-persistent authority does not require single-turn exhaustion.** Keep each assistant turn bounded around one coherent durable advance or a small deterministic chain. After each durable checkpoint, reassess whether the next internal step is still straightforward and materially progressing. If work becomes exploratory, repeatedly revisits the same state, opens multiple unrelated diagnostic families, or context grows faster than durable progress, stop at the exact checkpoint instead of overexerting the turn.
* **Hard school-chat turn budget.** Do not try to consume an entire owner-authorized phase inside one response. A normal Implementation turn should complete **one major durable advance**: one tooling PR through merge, one tracked school mutation through fresh verification, one read-only census/proposal through fresh verification, or one bounded recovery/refresh chain. If a tooling PR needs iterative candidate-runtime work, allow at most one failed remote candidate cycle plus one corrected replacement cycle in the same turn; if the replacement still fails or exposes a new topology, checkpoint and yield. After dispatching an external workflow, make at most one bounded follow-up status observation. If it is still running and repository automation will continue without another chat action, yield immediately with the exact run link and `NONE — AUTHORIZED PHASE RUNNING`; do not ask the owner to type `Continue` merely to watch or resume an already-queued chain. After a tooling PR merge that already consumed iterative debugging in the turn, do not also begin a new school transaction in that same response. Same-phase authority persists across turns.
* For healthy external workflows, do not keep the school-chat response open as a polling surface. After dispatching or first authenticating the workflow, make at most one bounded follow-up status observation in that turn. If it is still running and no chat action can advance it, preserve the exact active request/workflow identity, include the direct run link, and yield with `NEXT OWNER ACTION: NONE — AUTHORIZED PHASE RUNNING`. If the workflow has stopped at a durable same-phase point and another chat turn is genuinely required to submit the next deterministic operation, use `CONTINUE — SAME PHASE AUTHORITY PERSISTS`. Repeated transport resumes inside refresh/census/proposal or another deterministic chain still indicate a repository-orchestration defect; prefer repository-owned continuation wherever available.
* Default owner-facing phase targets are: Stage 2 authorization -> census / permitted deterministic normalization / recommendation-map rehearsal through `OWNER_GATE_1_READY`; explicit Gate 1 approval -> fill / pre-seal rehearsal / seal / sealed apply / fresh verification; one release `Proceed` -> readiness / exact PR / CI / Preview verification through `OWNER_GATE_2_READY`; exact Preview `APPROVED. Proceed` -> durable Gate 2 verification / exact merge / Production proof through `IMPLEMENTATION COMPLETE`, provided no identity changes or genuine blocker intervenes.
* **Default owner execution interface: direct permanent repository commands.** For Implementation Stage 2, use `python tools/implementation_stage2.py <school>` for authoritative preflight/recovery state and rerun it with `--map <recommendation-map.json>` for permanent map validation plus disposable proposal rehearsal. Assistant-authored multi-line Bash/Python orchestration is not a supported normal execution surface. Use a narrow temporary helper only when the repository genuinely lacks the required operation; if the same gap can recur, repair permanent tooling instead of institutionalizing the helper.
* A generic Implementation-tool defect exposed by a school is not fully repaired until the exact failure topology has a regression test. Preserve the school state, fix the permanent tool, add the regression, and rerun the repository-owned phase entrypoint. For a Stage 2 defect exposed by an exact durable blocked proposal, also run the pre-merge candidate-runtime rehearsal in `.github/workflows/stage2-candidate-runtime-rehearsal.yml` against that exact checkpoint before merging the repair PR. If the same blocker survives, the repair is incomplete. If the candidate runtime exposes a different blocker, classify it before merge as the same repair family, a materially different generic family, or a genuine historical/owner boundary. Do not mix generic tooling repair with a new bespoke historical-research conveyor.
* `.onboarding/<school>/implementation-stage2-status.json` is the controlling Stage-2 recovery capsule. The companion `.onboarding/<school>/implementation-stage2-capability-census.json` is the durable population-level discovery record for currently detectable Stage-2 representation/capability topologies. A failed proposal rehearsal also preserves `.onboarding/<school>/last-rehearsal-site-gate.json` when the site gate ran. Inspect these artifacts before asking the owner to replay commands or paste verbose diagnostics.
* Live terminal output should be compact: phase, HEAD/base/fingerprint, counts, exact failing IDs/paths, verbose-log path, and next safe action. Redirect large diagnostics to `/tmp` or ignored `.onboarding/` artifacts.
* Durable repository state outranks chat memory. After interruption, inspect Git/GitHub and `.onboarding/<school>/` state and resume from the earliest incomplete phase rather than replaying successful phases.
* A Codespace/chat failure does not authorize blind reset, stash, force push, branch deletion, or re-running an already completed phase whose fingerprint remains valid.
* If a chat must be replaced mid-school, use the compact recovery capsule defined in `docs/implementation-efficiency-recovery.md` and verify it against actual repository state before acting.

## Collaboration boundary

* Routine extraction, normalization research, package construction, reconciliation analysis, testing, provenance maintenance, Git plumbing, validator failures, and deployment mechanics belong to the collaborator and should not create extra owner handoffs.
* Return to the owner only when a new judgment is required about history scope, game identity or inclusion, opponent identity, home/away/neutral classification, venue/location truth, a controlling canonical historical fact, accomplishments, unresolved-conflict publication, the required non-D1 opponent sanity scan, or final preview approval. A history-scope question is new only when `data/reference/program-top-level-scope.csv` is absent/ambiguous for the target or authoritative research materially contradicts it; do not ask the owner to restate an uncontradicted reference row. When that row excludes researched history, however, Implementation must plainly state the public-page consequence and preserved excluded population during Stage 1.
* A technical failure after owner approval must be diagnosed and repaired generically where possible; do not ask the owner to re-review unchanged historical decisions merely because the tooling implementation changed.
* Technical work should be batched at phase boundaries. Repeated one-command-at-a-time owner handoffs for deterministic setup are a process regression unless repository state is unexpected.
* For Research, the normal owner experience is stage-by-stage: the owner reviews the durable stage result and says `Proceed` to the next stage. Once that stage is authorized, routine generic tooling repair, exact-head tooling PR merge under the delegation rule above, deterministic reruns, and durable checkpoints remain inside the school Research chat. Do not send the owner to the Control Center between those steps unless authority actually changes.
* Research lanes should perform the required pre-freeze self-challenge autonomously; do not create an extra owner approval loop merely because large researched-unknown populations require adversarial review.
* Evidence-class completion inside an authorized Research substage should not create a routine owner handoff. Bundle related small classes into meaningful safe tranches and return only at required stage/substage boundaries, genuine blockers/owner judgments, or necessary durability checkpoints.
* Stage 6 residuals begin as accepted researched debt. Challenge them systematically; do not convert the audit into a second row-by-row research cycle or return to the owner after one or two ordinary repairs when the same class-level challenge can safely continue.
* The non-D1 owner sanity scan is a quick completeness check, not a transfer of research responsibility: the collaborator must research suspicious identities before presentation and must not require the owner to verify every legitimate non-D1 opponent independently.
* Do not use the owner as a transport layer for files, logs, helper scripts, or state the agent can inspect directly from repository/GitHub/onboarding artifacts. When the owner's Codespace is the only execution surface, request the smallest diagnostic output needed and default to a copy/paste relay rather than manual helper-file upload/download loops.

## Git safety

- Never use `git add -A` for onboarding.
- Never force-push shared history. The sole repository-owned exception is the guarded pre-Gate-1 `EXPANSION_REBOOTSTRAP_FROM_FREEZE` transaction: after explicit Control Center authorization, exact stale-target/fresh-verification/Research-Freeze authentication, and durable verified Git-bundle preservation, it may use expected-predecessor force-with-lease/CAS to reset only `data/<school>-onboarding` to exact protected `main`. No manual reset, deletion, or school-specific force push is permitted.
- Never merge when the sealed input fingerprint, release file boundary, branch SHA,
  PR head SHA, or deployment SHA differs from the reviewed state.
- Keep generated `.onboarding/` plans local; the sealed decision plan is archived
  under `data/reconciliation/onboarding-decisions/` during apply.

## Code review rules

- Flag any discrepancy display that omits `source_game_date` or
  `canonical_game_date`; date conflicts must expose both values.
- Flag any write path that bypasses the approved-plan hash or writes outside the
  transaction allow-list.
- Flag any release path that merges without explicit preview approval or treats a
  Preview deployment as Production.
- Flag any onboarding path that seals Gate 1 before the filled review has passed the
  disposable pre-seal technical rehearsal.
- Flag any pre-Gate Implementation workflow that changes frozen historical meaning after
  `INTEGRATION_FROZEN` merely because new evidence was found. Date, score, result,
  overtime, H/A/N, venue/location meaning, game type, postseason round, source evidence,
  and similar historical corrections belong in Gate 1 patch/reconciliation authority.
  Representation-only current-main key/display/shared-reference rebase remains valid.
  Decision-count reduction is never sufficient justification for a substantive package
  mutation.
- Flag any research-freeze path that allows material site gaps to remain silent, treats
  a mechanical `research-check` pass as sufficient without the required adversarial
  self-challenge, derives season coverage from a media-guide title/filename, allows a
  newly authored package to omit its explicit primary-source and required-completed-season
  cutoffs, allows large residual HOME/H-A-N/date debt to survive without the evidence
  accounting required by `docs/research-freeze-self-challenge.md`, silently discards an
  explicit opponent-home source venue/locality, permits an exact
  `SOURCE_PROGRAM_HOME` venue to conflict with the documented HOME relationship
  chronology without bounded historical adjudication/exception documentation, permits
  an obvious current-program opponent identity to survive under a stale/non-D1 key, or
  allows a newly researched school to reach `RESEARCH_FROZEN` without the required
  non-D1 owner sanity scan.
- Flag any Stage 3A-0 workflow that delays the permanent `tools/research_stage3a0.py` entrypoint with conversational checkpoint-schema inspection, tool-source inspection, manual pre-partitioning, or a search for a separate readiness gate when the Stage 2 checkpoint/ledger is already available; that responds to a missing runnable checkout by failing to use the authorized exact-SHA portable path when available, or by web-searching, cloning, using moving/unpinned or alternate snapshots, filesystem-hunting, remote tool-source inspection for historical conclusions, or conversational simulation; that conversationally reconstructs the deterministic census/join; that reads documents/media guides to fill missing structured partition fields; or that treats the tool's serialized unmatched/unclassified output as permission for iterative discovery.
- Flag any Stage 3A workflow that collapses Stage 3A-0 through 3A-4 into one monolithic
  execution unit; automatically rolls from one required Stage 3A substage into the next
  without an owner `Proceed`; lets Stage 3A-0 perform public-web research, institutional
  archive browsing, external source discovery, broad GitHub/code search, opponent-by-
  opponent source hunting, or historical adjudication instead of a structured local
  project-evidence join; lets Stage 3A-1 turn a bounded row queue into unbounded source
  discovery, opens many unrelated domains for individual rows, substitutes Reddit/forums/
  mirrors/aggregators for the required institutional hierarchy, or continues searching
  after the obvious authoritative source paths are exhausted instead of converging; lets
  Stage 3A-3 cross multiple neutral-research tiers in one long turn, opens many unrelated
  source families for one modern event/row, turns modern recurring families into
  game-by-game hunting, or for 1995-96-and-earlier regular-season neutrals continues
  building-only research after supported city/state is established; works more than 25
  independently researched/adjudicated rows in one turn; unnecessarily researches rows individually before applying the supported institutional notation convention across the applicable population, or incorrectly caps that mechanical pass at 25 rows; repeatedly
  checkpoints tiny 3–8 row/family units when a larger homogeneous tranche is safely
  completable; attempts an open-ended sweep across a large heterogeneous residual;
  combines substantial Stage 3A historical research with Stage 3A-4 mechanical closeout;
  re-proves ordinary established HOME venues game by game instead of using supported
  facility chronology plus exceptions; allows unresolved HOME venue exceptions to reach
  3A-4 without complete supported city/state; turns ordinary regular-season
  `OPPONENT_HOME` physical-building blanks into active source-school historical research;
  accepts shallow modern (1996-97+) neutral-site debt without the required canonical/shared
  and systematic evidence pass; treats 1995-96-and-earlier regular-season neutral exact-
  building debt as a publication blocker after the location-first pass; applies that
  historical shortcut to NCAA/NIT/conference-tournament/other postseason rows; or reaches
  Stage 3A completion without one authoritative
  row-level Stage 3A ledger sufficient for downstream use.
- Flag any independent Research-lane workflow that directly mutates protected-main
  shared reference registries, or that interprets general repository-mutation permission
  as authority for such a write. Settled shared identities should normally be carried to
  current-main rebase under `docs/shared-reference-authority.md`.
- Flag any shared-reference mutation whose actual diff changes unrelated shared identities
  outside the declared scope, even when repository validation passes.
- Flag any research-lane workflow that asks the owner to supply or reconfirm a target
  school's top-level/D1 start when an unambiguous, uncontradicted scope row already exists
  in `data/reference/program-top-level-scope.csv`, or that discards an earlier accepted
  interval for a multiple-stint program.
- Flag any already-frozen portfolio that reaches `INTEGRATION_FROZEN`/tracked Phase 0
  without receiving the non-D1 owner sanity scan during current-main rebase when the
  scan was not completed before its original research freeze.
- Flag any implementation/release path that can lose known target/reciprocal site
  evidence without field-specific reconciliation provenance.
- Flag any Stage-2 workflow that labels a blocker-free raw preflight `PREFLIGHT_READY`
  before the durable capability census and exact-map proposal rehearsal are complete, or
  that begins merging a serial generic-tooling repair campaign before classifying the
  complete currently detected defect population into one consolidated repair scope.
- Flag school-specific hard-coded pre-scope exclusion counts; scope tests must enforce
  the reciprocal-evidence invariant generically.
- Flag implementation instructions that require repeated owner copy/paste of verbose
  deterministic output when the same evidence can be written to a durable artifact and
  summarized compactly.
- Flag implementation instructions that require manual download/upload of assistant-generated
  helper scripts when a guarded copy/paste relay can reasonably create and execute the
  same temporary helper inside the Codespace.
- Opponent-identity census findings are review triggers, not automatic merge authority;
  never rewrite historical program identity from string similarity alone.
