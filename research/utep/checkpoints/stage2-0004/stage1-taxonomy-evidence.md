# UTEP Stage 1 — season-specific game-type reconciliation checkpoint 0002

**Inherited authority:** parent checkpoint 0001 at research/utep commit `b5e5e81c4f3ca2d3ddafa852099b6d6f95b4dafd`; parent ZIP SHA256 `4f7fd1e5dbfa9d25d7a07e901c7fdb7bfb66cc30f9f5fc7d4bc053e546899d8e`. Protected main at recovery `9cffca5cc3d0ca14c6fd202197acd21f16870fff`; immutable `research_base_sha` `0e5da26f5d8144c172e12984ace82161ee6462ad`.

**Owner authority:** UTEP classification `INCEPTION+`, FINAL and not re-opened. Game universe inception 1914-15 through completed 2025-26. No protected-main basketball state mutated; no Stage 2 or Implementation.

## Source-led game taxonomy

The exact source year-by-year score pages 125–138 supply game-row tournament marks and end-of-season lists. Institutional independent result sections p79 (NCAA), p88 (NIT), and p94 (conference tournaments) are used as population-level checks. A footnote symbol has meaning only **within the applicable season**, not globally. Early and modern pre-/midseason invitationals are `REGULAR_SEASON` even if their names contain Tournament, Classic or NIT. `site_type` remains unclassified; raw source strings preserved. The source itself is authoritative for date/opponent literal; discrepant summary text is not silently substituted.

| game_type | played games | W-L |
| --- | ---: | ---: |
| REGULAR_SEASON | 2538 | 1428-1110 |
| CONFERENCE_TOURNAMENT | 78 | 45-33 |
| NCAA | 30 | 14-16 |
| NIT | 17 | 6-11 |
| POSTSEASON | 13 | 6-7 |

Full played-game total: **2,676** (on-court **1,499-1,177**); one 1919-20 2-0 administrative-only forfeit excluded from played-game count, but source row retained. Exact accepted ledger IDs and all inherited literal source fields are unchanged. Seven no-games seasons and 105 played seasons retained. Every included game now has a structured taxonomy; Stage 1 mechanical closeout is a separate next bounded unit, not claimed here.

## Independent tournament count proof

- NCAA p79: **30 of 30** rows match the classified NCAA population by tournament year; aggregate 14-16.
- NIT p88: **17 of 17** rows match the classified NIT population by year; aggregate 6-11.
- WAC/C-USA tournaments p94: **78 of 78** rows match the classified conference-tournament population by year.
- CBI games: 2007-08 (1), 2008-09 (6), 2013-14 (1): **8, on-court 4-4**. Mapped to `POSTSEASON`.
- Other postseason: 1937-38 Southwestern AAU (2), 1940-41 national intercollegiate/NAIA (1), 2021-22 The Basketball Classic (2): **5**. Combined general `POSTSEASON`: **13, 6-7**.

## Critical season-specific disambiguations

- 1937-38 `&` Southwestern AAU tournament (2 games) is an organized postseason tournament: Loyola Marymount’s institutional guide separately identifies and enumerates this tournament; UTEP p126 supplies the two UTEP rows. A score discrepancy for the Loyola game is carried at game ID `UTEP-1937-38-019`, not silently altered.
- 1940-41 `#Culver-Stockton`, UTEP p126, is NAIA / National Intercollegiate postseason; independent NAIA historical championship results report Culver-Stockton 40, Texas Western 26 (1941).
- 1965-66 `^` maps to **December Rock Island tournament regular season** for two December games and **March NCAA Final Four** for Utah and Kentucky; distinguish by date and source footnote within season.
- 1985-86 `÷ Preseason NIT`; 2007-08 `+ Preseason NIT`; both in regular season.
- 2001-02 `#` November Las Vegas Tourney, *not* a postseason NIT mark.
- 2019-20 December Diamond Head Classic games carry `#` in opponent labels although its printed footnote key says `$`; separate from March 11 `vs. Marshall $` conference-tournament game.
- 2021-22 `&` The Basketball Classic only the **March** Western Illinois and Southern Utah entries; other ampersands are not postseason markers.
- 2024-25 `$` November Ball Dawgs Classic is regular season; March `#` CUSA Championship games vs Sam Houston and Liberty are postseason.
- 2025-26 no documented CUSA postseason game (guide stops after March 7 regular-season loss); do not manufacture one.

## Adversarial source-table disagreements

Exact row-level conflicting literal statements appear in `stage1-nonblocking-source-conflicts.csv` and `stage1-residuals.csv` (8 nonblocking records). Six tournament score/opponent mismatches came from the institutional p79/p88/p94 versus year-by-year score comparison: 1972 Niagara, 2004 Boise State, 2005 Boise State, 2010 Tulsa, 2015 Middle Tennessee/UAB, and 2022 Old Dominion. For each, the year-by-year game outcome and identity are supported by dated independent institutional/reciprocal evidence. Source internal 1993 Georgetown NIT dates 3/21 versus 3/23 also conflict. LMU reciprocal p1937-38 has Loyola 50–33 versus UTEP 50–23. All contradictory texts retained, W/L and identity stable. No source-derived game deleted or invented.

Institutional NCAA/NIT/conference sections have a 125-of-125 exact **year-count** match with the ledger, despite six score/opponent literal contradictions. Recomputed full Stage 1 universe parity and source records are in `stage1-taxonomy-validation.json`.

## Safe stop

Zero Stage 1 game-type blockers. Next same-stage work is a **separate final full-ledger mechanical closeout/acceptance audit**, including the explicit nonblocking source contradictions; only then assert Stage 1 COMPLETE. Do not proceed to Stage 2 merely because game-type taxonomy is done.

### Additional independent references

- NAIA official historical tournament results: https://www.naiahonors.org/records/MBBDIChampionshipHistory1223.pdf
- Loyola Marymount institutional historical results: https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/lmulions.com/documents/2005/11/16/_loyo_m_baskbl__2006-MBB-SectionF.pdf
- Contemporaneous UTEP 2010 tournament account: https://utepminers.com/news/2010/3/12/Miners_Hold_Off_Tulsa_Advance_to_C_USA_Tournament_Final.aspx
- Contemporaneous UTEP 2015 tournament account: https://utepminers.com/news/2015/3/13/Middle_Tennessee_Locks_Up_UTEP_in_C_USA_Tourney_Semifinals.aspx
- UTEP 2021–22 official schedule: https://utepminers.com/sports/mens-basketball/schedule/2021-22?grid=true
