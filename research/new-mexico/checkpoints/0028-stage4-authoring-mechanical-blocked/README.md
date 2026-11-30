# New Mexico — Stage 4 authoring BLOCKED after bounded exact-SHA closeout

This is checkpoint 0028 of the SAME Research lane; Stage 4 is **not** complete.
Parent HEAD: 1a0779f61273a447aa41444d6a99460fbc558bc9.
Protected main: 4ad6652375b0cd366925789ebb833fb90538ba5a.
Immutable Research base: 242370fc551fd749c157c74d92917ddfafbe40e0.
Stage 3B accepted 2,891-game ledger and all 156 postseason sites remain unchanged.

Permanent Stage 4 preflight PASSED. Full original authoring closeout then failed:
* 2,890 rows lost accepted New Mexico team scores because generic projection did not recognize `new_mexico_points`.
* One aggregate HOME-venue failure covers 113 accepted historical HOME rows with explicit `RESEARCHED_UNRESOLVED_HOME_VENUE` parent status that the projection erroneously reduced to `RESEARCHED_UNRESOLVED`.

One local, unmerged, tooling-only candidate corrected those two projection symptoms without altering parent source data. On closeout, the permanent semantic comparison rejected exactly 2,890 `team_score` values because that comparison did not recognize the same score alias. The candidate did **not** PASS. It has not been published or merged as a tool correction.

The exact original and candidate machine-readable outputs and local patch diff are preserved in the gzip evidence archive. Do not mistake a local trial for permanent PASS.

**Stop:** PR #742's bounded execution limit has been reached. Next authorized Stage 4 work is a coherent generic-tool regression repair with exact source semantics and full-population validation. No New Mexico-specific workflow, Control Center historical gate, Stage 5 owner scan, Research Freeze, or Implementation is authorized by this checkpoint.
