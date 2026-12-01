# Fresno State — Stage 3A-1 systematic official-series tranche 0052

**STAGE 3A-1 IN PROGRESS.** Same Research lane, parent `d84c4cb6d362c07addf49f8799d1505189af34df`, protected `main` `ee0cf100ea4a634a72dd03c564864f7039770e7f`, immutable Research base `087ac5dedc65780b65b7ae8d61e239d2033e2eea`.

First project-canonical exact-game comparison + one target-school institutional source family: Fresno State's 2025–26 official men's basketball media guide, **ALL-TIME SERIES RECORDS** for Nevada, Pacific, San Jose State, and UC Davis. The actual source PDF SHA-256 and first-party URL are in `manifest-0052-parts.json`. Exact-game evidence matches require season, canonical opponent key, W/L, Fresno points, and opponent points, unique in both source and guide. The guide's explicit H/A/N series column is used, with its original page and table row recorded for each accepted classification.

**Accepted 212:** 123 HOME and 89 OPPONENT_HOME; 0 NEUTRAL. **Remaining 782 regular-season UNKNOWN**: 734 outside these four source families, 23 without an exact guide row, and 25 conflicts requiring bounded review (22 canonical versus guide, 3 year-by-year 'at' versus guide).

No geographic site inference. Contradictions were **not** automatically adjudicated. The full 1,011-game working ledger differs from accepted Stage 2 only in these 212 `site_type` fields. Original opponent identities, scores, source tokens and 17-game postseason handoff remain unchanged. Original Stage 4 opponents and season-coverage authoring sidecars are byte-identical to source.

The complete `fresno-stage3a1-working-0052.zip` includes full 1,011-row ledger, exact 782-row H/A/N residual queue, 212-row sourced evidence ledger, contradiction/unmatched classifications, unchanged 17-row Stage 3B handoff, original authoring sidecars, source notes, stage status and member SHA-256 manifest. Its content is stored losslessly in seven numbered binary Git blobs in `parts/` because the available connector limits binary transfer; run `python3 reassemble.py` from this checkpoint directory to verify/reconstruct it. No external process is pending.

**Next bounded assignment:** continue Stage 3A-1 from the exact residual queue and accepted evidence. Do not automatically advance to Stage 3A-2, venue excavation, Stage 3B or Implementation.
