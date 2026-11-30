# UTEP Stage 2 — historical opponent identity research tranche 0002

## Governing authority and boundaries

Protected main at start: `9cffca5cc3d0ca14c6fd202197acd21f16870fff`. Immutable UTEP Research base: `0e5da26f5d8144c172e12984ace82161ee6462ad`.
Parent Research commit: `53927f9ffb6e44e5766233685f2b92480a948cf2`; parent checkpoint ZIP SHA256 `9301ad2ea879549eb2b786a305f0e9b5c88886bc7278e55afb004acf39d9471c`.
Owner's binding top-level scope: `INCEPTION+`. All 2,676 Stage 1 played-game identities, outcomes, source literals, game types and source H/A/N UNKNOWN entries are preserved without changes. Source PDF hash: `372e3a961f196b37df66a56ade3c6d084306dd84ad94c44594c7c6fc1120f532`.

## Seven coherent high-frequency identity families

Identity resolution is made from the UTEP institutional record book pp115–124 opponent-series register, pp125–138 game list, recognized university institutional-name chronology, NCAA classification where applicable, and accepted previous New Mexico Research provenance (Research frozen opponent mapping). See the machine-readable `stage2-accepted-identity-families.csv` for each exact source label population and immutable web citation URLs.

- **West Texas A&M** → `west-texas-a-m`, 55 played games. WTAMU demonstrates West Texas State institutional continuity; NCAA II, not Texas A&M or West Texas State as separate contemporaneous teams.
- **Hardin–Simmons** → `hardin-simmons`, 46. HSU documents 1934 name transition from Simmons University, NCAA III; source uses retrospective current name.
- **Sul Ross** → `sul-ross-state`, 36. Sul Ross Normal College opened 1920 and later became Sul Ross State University, currently NCAA II.
- **Western New Mexico** → `western-new-mexico`, 31. WNMU directly documents New Mexico Normal School / New Mexico Western College / Western New Mexico University historical chronology; NCAA II.
- **New Mexico Mines** → `new-mexico-tech`, 20. New Mexico School of Mines was renamed New Mexico Institute of Mining and Technology in 1951, distinct from New Mexico State and New Mexico Military.
- **El Paso High** → `el-paso-high-school`, 17. El Paso ISD and school historical records establish a high-school varsity, not UTEP or an ambiguous collegian team.
- **Eastern New Mexico** → `eastern-new-mexico`, 12. ENMU founded in 1934; institutional history and NCAA II record. Earlier literal classifications do not require school-identity splits.

All seven are current-D1 `No` under the *immutable Research base*; no synthetic inference that historical Division I membership is required or absent. The target source uses these named opponents consistently. All annotated variants are preserved in the 867-entry literal label mapping.

## Source-series aggregate conflict — preserve without hallucinating missing games

The UTEP record book's opponent-series records (pp115–124) do not reconcile with the **accepted identified played-game list** for four families. Hardin–Simmons reads 30–17 in the series versus identified 29–17 (difference +1 W); Sul Ross State reads 26–14 versus identified 22–14 (+4 W); Western New Mexico reads 30–5 versus identified 26–5 (+4 W); and Eastern New Mexico reads 13–1 versus identified 11–1 (+2 W). These are *aggregate-only* contradictions; they do not identify additional games, dates, scores, or seasons. `stage2-target-series-crosscheck.csv` preserves them. They warrant a bounded future audit if individual game identities become available, but no unidentified canonical rows were synthesized or parent Stage 1 declaration rewritten in this opponent-identity stage. The other three seven-family series records exactly match game-level W/L.

## Exact Stage 2 stopping point

The 217 newly resolved played games (24 source literals) are written through to the full `structured-stage2-ledger.csv` and `stage2-opponent-label-census.csv`; 284 games / 151 literal labels / 138 normalized identity families remain unresolved. The residual queues are exact and reproducible. Stage 2 is **NOT COMPLETE**: package-ready `stage4-authoring/opponents.csv` must not be manufactured from incomplete identities; Stage 3A-0 and Implementation remain forbidden. Continue in the same Stage 2 lane only, under a next bounded unit.
