# New Mexico — Stage 6 pre-freeze adversarial self-challenge: PASS

**Status: COMPLETE_PRE_FREEZE_SELF_CHALLENGE_PASS.** This checkpoint completes Stage 6 only. The owner-approved Stage 5 NON_D1 sanity scan covers **93** distinct identities / **373** games without flagged identities, recorded durably at checkpoint 0030. **Stage 7 has not started; Research Freeze is not declared.**

### Historical authority and exact scope

- Immutable Research base: `242370fc551fd749c157c74d92917ddfafbe40e0`
- Research parent Stage 5 approval/Stage 6 census: `ef57e5f4110424980274872a29b17c95b0f8b7ad`
- Stage 3B authoritative package-ready parent: `new-mexico-stage3b-complete-checkpoint.zip`, SHA-256 `357939afb53ca310c5fd91720f590eda4796092848922e8ecb64b186ec0c2d8c`
- Protected-main tool/runtime: `9cffca5cc3d0ca14c6fd202197acd21f16870fff`
- Six-file Stage 6 package SHA-256: `72392219e7adb8298dd79787040d2a266826f3dee9be124a499b63a1b582510f`

### Exact dates and game universe

The Stage 6 parent/child audit discovered **2,890** accepted exact ISO dates lost by the Stage 4 generic projection, despite matching original literal source-date tokens and explicit evidence statuses in Stage 3B. Generic tooling-only PR [#746](https://github.com/pollackelliott/college-basketball-history/pull/746) restored them without changing the parent ledger or source evidence. The permanent Stage 4 author, permanent parent-semantic comparison and independent Research acceptance pass on the corrected package. Only `NM-1933-34-0001` (Belen Merchants) genuinely lacks date **and score**, both accepted historical field-level debt. Population remains exactly **2,891** games, including the exact accepted Stage 1 universe.

### NCAA round audit — 27 complete

All 27 NCAA Tournament rows were reviewed against actual historical brackets and institutional history. **25** receive supported standardized canonical rounds: **14 R64, 9 R32, 2 Sweet Sixteen.** Two postseason consolation rows retain `NCAA_TOURNAMENT` with **blank** canonical rounds and explicit notes: `NM-1967-68-0028` (New Mexico State, 1968 West regional third-place game) and `NM-1973-74-0029` (Dayton, 1974 West regional third-place game). No `R64` is assigned before 1978–79.

Evidence:
- ESPN historical 1968 bracket: https://a.espncdn.com/ncaatourney/brackets/1968Bracket.pdf (Santa Clara in West regional semifinal, NMSU in third-place result)
- ESPN historical 1974 bracket: https://a.espncdn.com/ncaatourney/brackets/1974Bracket.pdf (Idaho State in first round, San Francisco regional semifinal, Dayton third place)
- ESPN historical 1978 bracket: https://a.espncdn.com/ncaatourney/brackets/1978Bracket.pdf (CSU Fullerton first round)
- UNM institutional NCAA record and box-score history: https://storage.googleapis.com/golobos-prod/2020/06/a65b6b05-3546507.pdf
- 2024 Clemson official result: https://golobos.com/news/2024/03/22/lobos-fall-to-clemson-77-56-in-ncaa-tournament-first-round
- 2025 official First Round/Second Round: https://golobos.com/news/2025/03/16/new-mexico-to-meet-marquette-in-cleveland-in-ncaa-first-round and https://golobos.com/news/2025/03/23/lobos-fall-to-michigan-state-in-ncaa-second-round

Exact 27-game adjudication and its evidence pointers are preserved in `ncaa-round-audit.csv`. Only 25 `curated_postseason_round` and 27 `notes` cells changed from the date-corrected permanent Stage 4 package. All scores, opponents, H/A/N, raw literals, source/page evidence, dates, postseason classifications, venues and non-NCAA games are byte-level field-identical.

### HOME venues

- HOME games: **1,605**; exact assigned home venues: **1,492**; researched-unresolved physical home venue: **113**; city/state locality gaps: **0**.
- The 113 form one fully documented 1899–1927 pre-Carlisle era: 1 from 1890s, 20 from 1900s, 38 from 1910s, 54 from 1920s. Every row has the same accepted evidentiary basis from Stage 3A-1, later carried through Stage 3B: UNM institutional location/game evidence, Carlisle Gymnasium opening in 1928, historical gymnasium facility chronology, reciprocal Arizona site statements and attempted archival/institutional corroboration. Aggregate knowledge cannot safely assign a single exact building to individual games. They are **terminal researched historical building debt**, not merely untouched source blanks.
- All exact HOME assignments were rechecked by permanent HOME relationship chronology: **zero conflicts**, **zero HOME publication blockers**. No H/A/N inference from facility location.

### UNKNOWN H/A/N

Exactly two 1919–20 games versus Arizona (`NM-1919-20-0002` and `NM-1919-20-0003`) retain `UNKNOWN` with explicit researched status/basis. Accepted Stage 3A-1 checkpoint 0010 documented irreconcilable first-party evidence: UNM sources imply HOME in Albuquerque while Arizona sources imply HOME in Tucson for the same series. Do not invent a venue classification or reopen the accepted source conflict without genuinely new decisive evidence. **Terminal researched historical debt**, no modern institutional unknown series.

### Venue physical identity and neutral/postseason sites

- Local venue rows **61**: **59** exact global venue-ID/locality reuses, **2** provisional local candidates. No contradictory reused IDs or ambiguous supported global physical-identity matches.
- The two provisional records are Johnson Gymnasium (specific 1957–1966 UNM HOME building, not currently registered by its local key) and Moon Palace Resort (Cancun complex/site, two games, no proven physical room). The registry's `VEN-000438` is **Galactic Ballroom at Moon Palace Resort**, a *specific room*. A common resort/location name does not support assigning the Moon Palace Resort site record to that physical ballroom. These are intentionally distinct physical granularity; Implementation must rebase independently and may not silently collapse them.
- Historical regular-season neutral physical-building blanks **39**, all 1995–96 or earlier. **34** have accepted locality; **5** historically 1940–42 are locality-unknown, each individually recorded as terminal researched uncertainty after Stage 3A-3's systematic institutional/host/participant opportunity. No modern regular-season neutral venue blanks.
- NCAA exact venue/locality gaps **0**. Other postseason exact-venue gaps **0**. Accepted foreign neutral site policy retained without bespoke building archaeology. All **154** material site gaps have explicit researched accounting; **zero unaccounted material gaps**.

### Opponent identities and final acceptance

Owner-approved NON_D1 identities (93 / 373 games) preserved. Compared all 986 normalized opponent labels and keys to the current protected-main 365-current-D1-program registry. **Zero** current-program keys assigned a stale `No`, **zero** exact-name current-program key splits, **zero** ambiguous current-program matches; historical names remain separately evidenced rather than heuristically merged.

Permanent Research acceptance **PASS**, with **zero errors and zero warnings**. Permanent Stage 4 closeout parent-semantic check **PASS** (0 unexpected mismatches) and package QA **PASS**, current HOME chronology 0 conflicts, exact Stage 3B game-ID population unchanged.

**PRE-FREEZE SELF-CHALLENGE: PASS.** There is no remaining required Stage 6 source family with a supported systematic high-yield opportunity, and no identified material blocker requiring owner historical adjudication. Accepted source uncertainty remains visible and not guessed away.

**STOP:** terminal Stage 6 completion is a hard execution boundary. Do not begin Stage 7, declare RESEARCH_FROZEN, dispatch new research, or start Implementation until a new explicit owner `Proceed`.
