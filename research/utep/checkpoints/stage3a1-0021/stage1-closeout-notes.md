# UTEP — Stage 1 final mechanical closeout — checkpoint 0003

## Binding authority and stop

- Ordinary complete-institutional Research, UTEP, same branch `research/utep`; immutable `research_base_sha` `0e5da26f5d8144c172e12984ace82161ee6462ad`.
- Explicit final owner top-level classification `INCEPTION+` supersedes default protected-main reference `1950-51+` for UTEP; preserved in accepted owner scope ruling and `stage4-authoring/institutional-scope.json`. No shared or protected-main mutation.
- Institution's researched varsity beginning: **1914-15**; accepted historical results through **2025-26**. Both the primary source's actual results cutoff and required completed-season cutoff are **2025-26**.
- Prior checkpoint 0002 Research commit `bf8675e1cbecc4dda84126b2cf9d659d0cd294b8`; parent archive SHA-256 `62338679a2e255a6f2706afe52bf71e86cb0b05a00bbf014e7041a339b43d169`; uploaded institutional PDF SHA-256 `372e3a961f196b37df66a56ade3c6d084306dd84ad94c44594c7c6fc1120f532`.
- **STAGE 1 COMPLETE; STOP before Stage 2**. This is not Research Frozen, Stage 2, or Implementation.

## Independent full-source reconciliation

- All **14 original PDF score-list pages (125–138)** independently scanned for numeric-score `W/L` entries, matching accepted ledger page counts page-for-page; **2,677** originally listed competitive-result rows, of which **one** is an administrative-only unplayed 1919-20 NMSU 2-0 forfeit.
- **2,676** identified and accepted on-court games, 1,499 W and 1,177 L, spanning **105** active varsity seasons, with **7** explicitly no-game seasons across **112** census seasons.
- Accepted taxonomy matches exact year-specific source footnotes: **2,538 regular season, 78 conference tournament, 30 NCAA, 17 NIT, 13 other postseason**. Full independent tournament source-table year counts preserved from checkpoint 0002, and zero unclassified game types.
- Every seasonal game count and on-court W/L recomputed from exact rows and matched the committed census. Only the three previously explained administrative/source-heading exceptions remain: 1919-20 2-0 forfeit, 1945-46 conflicting season heading (8–10 vs 15 games 4–11, supported by 587–765 season statistics), and 1995-96 played Hawaii win later administratively forfeited.
- Five repeated same-opponent/same-score groups remain **ten separate source-supported games**; no score-based deduplication. Seven cancelled/postponed schedule entries remain excluded from played games.
- Eight preserved nonblocking institutional/reciprocal field contradictions remain explicitly row-queued; none changes game identity, inclusion, on-court result, or season count. Do not silently repair source literals from a tournament-summary table.

## New mechanical extraction corrections discovered at closeout

The former extraction parser failed to clear pending tokens when encountering `Postponed` or `CXL`, which joined **five** cancelled/postponed schedule entries to the *next actually played game*. The five affected game IDs, old/new literal dates, opponent strings, original context, exact source PDF page, and source-literal line are preserved in `stage1-extraction-repairs.csv`. This successor **repairs only** their game-row `source_date_literal`, `source_opponent_literal`, `source_literal_line`, and the source-site token, while leaving all 2,676 game identities, results, score literals, taxonomy, inclusion, and counts intact.

An additional **38** row-level `source_literally_indicates_site` values were empty because an explicit `at` or `vs.` was immediately preceded by a literal source tournament footnote marker (e.g. `^vs.` or `#at`). These raw **tokens** were recovered mechanically from the unchanged original opponent string; this is *not* permission to classify H/A/N or infer a site/venue. Full before/after provenance is in the same repair table.

The repaired full ledger is revalidated word-for-word against page-specific extracted PDF text. The accepted game IDs and all non-repaired fields match checkpoint 0002. The amended ledger, exact diff log, independent closeout checks, raw historical transcription, season census, administrative distinctions and exact residuals are manifest-hashed. Parent checkpoint 0002 remains unmodified.

## Next permitted stage

Research Stage 2 opponent identities only after an explicit subsequent owner `Proceed`. Stage 2 must carry the structured game type and exact original source fields, and may not infer H/A/N from at/vs raw tokens absent the documented source convention.
