# Unpublished sealed application supersession — implementation draft

This is a development recovery note, not an active repository policy or executable
authorization. It records the narrow transaction shape for the explicit New
Mexico corrective scope (checkpoint 0016) and the two-decision owner approval
(checkpoint 0017). Do not dispatch an operation based on this note.

## Exact transaction boundaries

Let P be the authenticated preapply predecessor, G the old sealed application,
S the corrected permanent sealed application reconstructed from P, and C the
publication envelope. Authenticate both P->G and P->S with the ordinary
sealed-apply verifier. C has ordered parents [G,S] and precisely S's tree.
C is a fast-forward descendant of G. The old seal remains directly reachable
through G, while the corrected tree contains its one active corrected seal.
Neither ordinary release manifest is rewritten to pretend that G is P.
Do not use an unguarded branch reset, force-push, or manual edit to sealed data.

The core helper in this draft establishes these two parent/tree/archive
boundaries and exact carried decision rows. It does not authenticate a remote
request, publish a ref, create owner authority, or certify a corrected apply.

## Remaining integration in this same tooling branch

1. Authenticate 0017 against 0016, original guarded apply/readiness proof,
   exact original and corrected map/challenge bytes, current protected main,
   controller IDLE, live G, and original open unmerged release PR. Re-run
   permanent census/proposal on an isolated named P worktree; independently
   reproduce the 355 unchanged plus two approved decisions. Invoke ordinary
   fill, preseal, real cryptographic seal, and apply primitives with their
   current-main runtime, then preserve all exact approval/seal/manifests.
2. Re-run the full apply from P in an independent disposable worktree using
   the same exact sealed bytes before publication. Require identical S tree.
   Reuse the prior exact NIT row and presentation equivalence checks, and
   classify the entire G->S changed path population. Do not publish if an
   unrelated historical or public-data change survives.
3. Add a narrowly validated operation to the existing request/control runner,
   with original G and P separately bound. Use global lock, archived request,
   durable hash-bound sidecars, write-ahead before publication, ref CAS with
   expected G, finalization and exact recovery classification. Preserve the
   prepared C identity, corrected apply S, and both sealed authorities.
   Recovery must classify G as not published, exact C as published, anything
   else as diverged. No synthetic ordinary apply successor or bypass.
4. Add independent fresh replay and release-readiness adapter: ordinary
   release manifest remains the P->S manifest. Authenticate the C envelope
   and both apply boundaries, verify the ordinary permanent release gates on
   exact C, and use the new corrected seal only. Extend Preview/Gate2 and
   Production authority plumbing only as needed to carry this exact proof.
5. Add exact runtime candidate rehearsal covering the full new operation
   (including no-ref-publication rehearsal, fresh replay, failure/recovery
   and downstream release binding), ordinary regression checks, and complete
   required exact-head validation before a tooling merge. Current recovered
   control authority references the older main, so bind historical main
   separately from current PR base rather than weakening stability checks.
   No live request before the merged runtime and control workflow match.

This draft is not ready to merge or execute. No live school/control/main
mutation is authorized by the development commit.
