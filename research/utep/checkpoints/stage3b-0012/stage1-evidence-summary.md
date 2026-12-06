# UTEP Stage 1 — bounded source reconciliation 0001

Research baseline: `0e5da26f5d8144c172e12984ace82161ee6462ad` (immutable). Parent Research branch commit: `0f9a9fd9ae9ac82646751621a2a05404f387b09e`. Parent checkpoint ZIP SHA256: `9e7eb4946e0149f3d4d0dfa13978af222d3b060cd1fdff7ba4a7b2091854d3b5`.

Primary institutional source: uploaded *2026–27 UTEP Men's Basketball Record Book*, SHA256 `372e3a961f196b37df66a56ade3c6d084306dd84ad94c44594c7c6fc1120f532`.

## 1945–46 detailed score reconciliation

- Source pp126–127: fifteen results, 4–11, scored 587 and allowed 765 (verified by summing literal UTEP scores).
- Source p114: annual team averages explicitly prints `1945-46 4 11 .266 587 39.1 765 51.0`, a precise independent within-book corroboration of all fifteen scores.
- Source p126 and p139: season headings print `8-10`; preserve verbatim as a conflicting school summary. No anonymous omitted games, invented W/L, or hypothetical missing three games. The 4–11 ledger is accepted for the identified game universe.
- A separate official institutional 2023–24 record book also prints 4–11: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/utepathletics.com/documents/2023/11/1/2023-24MBB_RecordBook.pdf

## Institutional varsity inception

- Source p3 declares `First Year of Program 1913-14`; source p114 also labels a 1913–14 season with a contradictory 2–6 summary and 191/305 points; those points **exactly match** the nine 1914–15 detailed scores on p125, not evidence for a second played season.
- Source pp125 and 139–140 first explicitly list competitive-game seasons in 1914–15. UTEP official institutional history confirms school opened in September 1914: https://www.utep.edu/about/ and https://www.utep.edu/strategic-plan/about/history-is-a-woven-figure.html
- Adopt 1914–15 as the supported first competitive varsity season; preserve the older 1913–14 contradictory heading, with no invented pre-opening competitive games.

## 1919–20 2–0 New Mexico State forfeit

- Source p125: `New Mexico State* W 2-0` and footnote `* Forfeit`; source p121 official series history independently prints `1920 W 2-0 Forfeit`.
- No on-court result is established for this administrative 2–0 result. Preserve it with source game ID in the full evidence ledger but exclude it from **identified played competitive games**; preserve institution's 7–5 administrative record separately from 11 played game entries (6–5).
- Source p114 annual aggregate includes inconsistent 1919–20 scoring figures (260–209 vs literal lines 248–204), not evidence authorizing anonymous rows or a manufactured played score.

## 1995–96 played victory vs administrative forfeiture

- Source year-by-year p133 lists `$Hawaii !W 77-69`, annotated `! Forfeit to Hawaii`. The on-court 13–15 detail is corroborated by p114 13–15, while p139 12–16 reflects the administrative forfeiture. Preserve the game as an actual played win, with the administrative outcome kept separate.

## Repeat score adjudications

- p125 and series p121 document 1915 two New Mexico State losses 28–32.
- p125 and series p123 document 1934 two Texas Tech losses 20–34, with differentiated H/A series labels.
- p125 independently prints two 1934 Sul Ross losses 27–33 at separated positions in a 19-game complete 3–16 season; no independent exact dates established.
- p126 and series p121 document 1940 two New Mexico State losses 60–62 with differentiated H/A series labels.
- p126 and series p121 document 1945 two New Mexico State wins 34–32.
- Distinct authentic source entries are retained; identical opponent and score do **not** prove duplicate games.

## Remaining Stage 1 blocker

The full 2,676 accepted played rows still need structured `game_type` (regular season versus postseason). Each exact row is listed in `stage1-game-type-queue.csv`, including its source-page and source literal. Use pp74–95 (NCAA/NIT/conference/other tournaments), pp125–138 (season lines and annotations), and structured event notes. Do not begin Stage 2 until Stage 1 classification, season accounting and closeout pass.

Owner's accepted top-level equivalence scope remains exactly `INCEPTION+`; no protected-main reference is mutated.
