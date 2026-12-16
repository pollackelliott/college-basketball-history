# Existing Stage 7 independence proof — reuse, not supersession

Engineering predecessor: c52c508699c18c0a2b1ccbbbb9a3e51b68f04bda.
PR 834 is already merged. Its exact candidate-only Boise proof is preserved at
8eed5bdc2aa31f279d62dee8a02de98cd6027247, research/boise-state/stage7-independence-candidate-proof.json.
It binds 254 supplemental games, request 4be23410390e44a8e7745ff137ba6c087f55939f, runtime
95f75e71799943f4db69dbca59fbe9d587286d84, workflow 49410684293, and exact Freeze ZIP
58c55042fa7fe9c891fa4c0326aa36e18c3d22b49d3940bd536aa962c29e3108. Its merge-proof
workflow source is preserved at 24dc8d51405ccee551edae8dd5f18dc202033f37.
Do not reopen Boise Research or create a superseding Freeze.

This is a useful historical exact-input regression fixture and existing implementation
of compatible main advancement, not proof of an unmerged repair reaching authoritative
Freeze during a live Implementation transaction. The missing authority/certification
and orchestration boundaries remain open. Reuse the prior proof and its real Git tests;
do not reimplement its compatibility rules or silently upgrade its candidate-only result.

The branch-scoped engineering workflow runs the exact committed scope and immutable-package
tests and existing Stage 7 regressions, with read-only credentials and a hash-bound receipt.
It cannot admit a repaired runtime, declare Freeze, publish, or certify concurrency.
No required protected-main PR checks or independent actual-school verification are implied.
Local network checkout is unavailable in this environment; the workflow supplies durable
test execution rather than relying on unverified prose about local tests.

Next unit: design and exercise the actual independently trusted coordinator boundary,
including separate job/runtime identities, authentic pre-existing authority, exact inputs,
negative candidate-control tests and read-only publication isolation. Do not treat
component PASS as the required end-to-end proof.
