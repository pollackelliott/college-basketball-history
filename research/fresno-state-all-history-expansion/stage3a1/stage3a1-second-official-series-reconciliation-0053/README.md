# Fresno State — Stage 3A-1 second institutional H/A/N tranche (checkpoint 0053)

**STAGE 3A-1 IN PROGRESS.** Same All-History Expansion Research lane. Parent `e8bef09b4dae5c26cb90fac7412d04fd93255f7b`; protected main `ee0cf100ea4a634a72dd03c564864f7039770e7f`; immutable Research base `087ac5dedc65780b65b7ae8d61e239d2033e2eea`.

A single coherent Fresno State source family — the 2025–26 official men's basketball media guide, **ALL-TIME SERIES RECORDS**, PDF pages 61–78 — was reused across 27 additional named opponent families. The evidence matcher handled both printed season-only labels and exact month/day/two-digit-year dates, applied explicit date-to-season conversion, and required a unique exact `(opponent, season, W/L, Fresno score, opponent score)` match. Only explicit unqualified H/A/N guide sites with consistent winner/result, no contrary source `at`/`vs.` token and no contrary exact-game current-main canonical site were accepted. Game labels, scores, opponents, source tokens, regular/postseason type and the 212 previously supported sites remain untouched.

**New classifications: 327** (160 HOME; 167 OPPONENT_HOME; 0 NEUTRAL).
**Cumulative: 539 / 994 regular-season sites supported** (283 HOME, 256 OPPONENT_HOME, 0 NEUTRAL); **455 UNKNOWN remain**.
New 0053 held evidence: 4 contradictory current-main exact sites, 1 source `at/vs.` contradiction, 23 no exact official guide row and 1 duplicate exact official guide row. No contradiction was silently resolved.

The ZIP contains the full 1,011-row cumulative working ledger, 455-row exact residual queue, new 327-row accepted page-level/source-literal proof, full prior 212-row accepted proof, old and new review queues, raw extracted guide rows, explicit opponent-heading crosswalk, read-only canonical Git blob SHA, the reproducible matching script, carried Stage 4 authoring sidecars, original 17-game postseason handoff, status and per-member SHA-256 manifest.

The portable binary ZIP is preserved **losslessly** across ten Git-authenticated parts due to connector payload limits. Run `python3 reassemble.py` inside this checkpoint to reconstruct it and recheck both external ZIP SHA-256 and each inner file. Original first-party PDF URL and SHA-256 are in the checkpoint.

**Next bounded assignment:** continue Stage 3A-1 H/A/N on the next meaningful high-yield historical/non-D1 evidence class from the surviving 455 rows. Stage 3A-1 is not complete. Do not begin Stage 3A-2, Stage 3A-3, postseason or Implementation; no owner decision is pending.
