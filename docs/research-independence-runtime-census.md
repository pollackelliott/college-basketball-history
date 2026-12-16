# Research independence — bounded runtime/authority census

Base protected main: a6067612055de89be007bb9ac1fafd6f0d0cf135.
Design predecessor: 393d668929241d43365705a5f0bd2aa3d8a2bb2d.
Status: engineering candidate, not operative policy.

## Entry points and boundaries

- Stage 1: permanent early-accounting / coverage-gap / mixed terminal closeout tools; target owner authority remains separate from generic runtime repair. Stage 2: accepted full ledger and package-ready opponent capsule; no reopening identities for transport.
- Stage 3A-0: research_stage3a0.py (exact tool-only checkpoint). Stage 3A-3 Tier 1: research_stage3a3_tier1.py (immutable reference snapshot). Stage 3B and 4: checkpoint-directory transport, research_stage4.py, research_stage4_closeout.py. Direct Stage 4 runner checks exact inputs and output identity, not independent execution of an arbitrary repaired candidate. It stops before owner non-D1 scan.
- Ordinary Freeze: six-file immutable ZIP after Stage 6 self-challenge and explicit Stage 7 authority. Existing permanent research-check and self-challenge conditions are controlling; no generic remote ordinary Stage 7 writer identified in enumerated tools. Do not substitute expansion acceptance for ordinary acceptance.
- Expansion Freeze: research_stage7_runner.py and all_history_expansion_freeze.py; separate fresh verify, candidate-only flag, strict input population and inherited identities. The current runner verifies using the selected runtime: simply removing candidate_only would let a candidate control its own certification. Do not do that.
- Both direct Stage 4 and expansion Stage 7 share require_compatible_main (Stage 7 runner): exact target registry projections, immutable runtime, first-parent main and fail-closed unclassified paths. Other stage transports must be classified individually rather than inheriting blanket compatibility.
- Implementation: remote-implementation.yml strict main and control runtime; no relaxation required for an off-main Research runtime. Existing connector shadow is read-only WOULD_* observation, not a concurrency transaction or automatic publication executor.

## First implementation primitive

The proposed trusted coordinator needs an independently computed exact repair-tree receipt. Implement a small read-only Git guard with explicit trusted allowed and required changed paths, exact parent, exact candidate tree, exact regular-file blob identities and diff population; reject additions/deletions, executable/symlink/type changes, unclassified paths, verifier/orchestration changes and stale identities. This receipt proves scope only, not historical acceptance, trusted code execution, CI, repair correctness, owner authority or Freeze. Policy-defined profiles and independent acceptance must remain outside the candidate's control. No generic runtime admission or existing runner changes yet.

A later independent coordinator must use the exact authenticated protected-main version of this guard. Candidate execution should be isolated and unprivileged; a scope receipt alone is not security isolation. Do not import candidate code into the trusted coordinator or accept a candidate-generated PASS. Repairs that alter acceptance logic require independent semantic review and validation against the same substantive gates, not just output hash equality. If an unchanged trusted verifier cannot validate the repaired output, stop rather than self-certify.

Remaining: exact stage-specific profiles and dependency closure, real checkpoint transport, ordinary/expansion acceptance adapters, fresh execution and independent checks, durable continuation, and actual guarded concurrency proof. Wichita's reserved merge window remains in effect. No live school may be activated for test purposes.
