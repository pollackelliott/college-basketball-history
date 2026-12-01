# san-jose-state source notes

Generated mechanically from durable Research checkpoint evidence. Literal row-level evidence remains preserved in source-games.csv.

## Research coverage declaration

- Primary-source historical results cutoff: 2025-2026
- Required completed-season cutoff: 2025-2026
- These cutoffs come from explicit Research source inventory and target coverage. A media-guide title or filename never establishes the results cutoff.

## Complete institutional Research scope

The following structured scope authority was carried from the Research checkpoint.

```json
{
  "institutional_season_population": {
    "active_varisty_seasons": 116,
    "calendar_seasons_inclusive": 117,
    "extension_active_season_ranges": [
      "1909-10..1917-18",
      "1919-20..1936-37",
      "1943-44"
    ],
    "extension_active_seasons": 28,
    "first_season": "1909-10",
    "last_completed_season": "2025-26",
    "no_games_played_seasons": [
      "1918-19"
    ],
    "parent_covered_active_seasons": 88
  },
  "kind": "COMPLETE_INSTITUTIONAL_RESEARCH_SCOPE_V1",
  "owner_scope_supersession": {
    "accepted_scope": "1937-38..1938-39|1950-51+",
    "effective_classification": {
      "non_d1_intervals": [
        "1909-10..1936-37",
        "1939-40..1949-50"
      ],
      "top_level_intervals": [
        "1937-38..1938-39",
        "1950-51+"
      ]
    },
    "source": "owner-supplied ruling attached to recovery turn",
    "source_sha256": "8e9795a95e77956d87cb51c06777ffdfe1978806bbca88e541ca4360931b640c",
    "status": "APPROVED_FINAL",
    "supersedes_protected_main_scope": "1952-53+"
  },
  "parent_artifact_name": "san-jose-state-stage3b-other-postseason-owner-conflict-0001.zip",
  "parent_artifact_sha256": "afb7a3fe8fdb12381e259023c5b152da72e0ddc05b45bbbe7b2d27dde9877492",
  "preservation_rule": "PRESERVE_ACCEPTED_PARENT_WORK_EXCEPT_GENUINE_CONTRADICTION",
  "program_inception_season": "1909-10",
  "publication_universe": "INCEPTION_THROUGH_PRESENT",
  "required_completed_season_cutoff": "2025-26",
  "research_base_sha": "e7706912f5b7988d48faae47f33a48bd6a8abc62",
  "schema_version": 1,
  "school_key": "san-jose-state",
  "top_level_scope": "1937-38..1938-39|1950-51+",
  "transition_mode": "IN_PROGRESS_RETROFIT"
}
```

## Durable row-level source families


## Stage 6 adversarial NCAA round review (accepted before Research Freeze)

The 1980 NCAA Tournament field contained 48 teams, with 16 byes to the second round, as documented by the NCAA Tournament Facts. The NCAA official 1980 bracket places the San José State–Missouri game on March 6 in the **First Round**. The package's prior `R64` label is therefore historically misleading under the repository's rule that `R64` can represent only a round of 64 actually contested. Since the controlled `curated_postseason_round` vocabulary contains no `R48`/`First Round`, the accepted portfolio leaves that curated field blank while preserving `source_round=First Round` and all date, game, score, site and literal evidence. This is not an unknown tournament stage; it is a controlled-vocabulary limitation. Missouri's modern media notes retrospectively label the same 1980 game R64, but the actual 1980 bracket structure is controlling under the project's historical-round standard.

Sources and rule:
- NCAA original 1980 bracket (Missouri 61–San José State 51, March 6, first round): https://s3.amazonaws.com/fs.ncaa.org/Docs/stats/m_final4/Brackets.pdf
- NCAA Tournament Facts (1980 48-team field; 16 first-round byes): https://fs.ncaa.org.s3.amazonaws.com/Docs/stats/m_final4/Tournament.pdf
- Missouri official 2026 game notes (Lincoln, NE site; retrospective R64 presentation): https://mutigers.com/documents/download/2026/3/17/33_Miami.pdf
- Controlling: docs/research-freeze-self-challenge.md §7: R64 only for an actual round of 64; no historical bracket inference

Three NCAA round assignments were reviewed as a class: 1951 BYU first round of 16 (`Sweet Sixteen`) retained, 1980 Missouri first round of 48 (`R64`) cleared, and 1996 Kentucky first round of 64 (`R64`) retained. No other accepted NCAA game data changed.


## Stage 6 terminal adversarial self-challenge

The accepted Stage 6 final self-challenge passed and its hash-bound checkpoint is preserved as the predecessor of the Research Freeze. The residuals below are documented research-accounted historical uncertainty, not source omissions silently normalized in Stage 7.

- `RESEARCHED_UNRESOLVED_HOME_VENUE`: 333 exact-building unknowns (162 pre-1932; 171 from the mixed-site Spartan Gym / Civic Auditorium period). Established HOME and locality facts are retained. Previously adjudicated reciprocal same-game venue corrections and explicit HOME relationships remain accepted.
- `UNKNOWN` H/A/N: 32 games (11 from 1909-11, 17 from 1937-38, four other ancient games); all have substantive row-level research accounting. Five exact reciprocal-supported classifications were repaired during Stage 6; no geography-based classifications were invented.
- Unknown exact dates: 43, including 28 in 1941-42, after five source/reciprocal-supported date recoveries during Stage 6.
- Unknown on-court scores: five preserved accepted early-history uncertainty cases.
- Modern regular-season neutral with conflicting exact-building evidence: `SJSU-2007-08-007`; preserve the accepted NEUTRAL classification and the venue uncertainty.
- Non-NCAA postseason exact-building residual: 11 historically researched games (two missing locality); individualized source-family exhaustion is preserved in the Stage 6 checkpoint. NCAA physical-site gaps remain zero.
- Venue identity: 49 package physical venue rows; 42 key-matched reuses at immutable Research base; seven original base-provisional rows; zero ambiguous physical identities. Lee's Family Forum uses base ID `VEN-000399`.
- Opponent identity: 170 current-D1 keys reference-matched, 155 distinct NON_D1 keys checked for direct current-program collision, ten higher-risk historical aliases challenged; zero known current-program key splits or ambiguous matches. Stage 5 NON_D1 owner list approved in full.
- Historical source conflict retained: `SJSU-1941-42-021` Pacific accepted 37-40 versus later source 36-40. No unauthorized score decision was made.
- NCAA rounds: all three reviewed; unsupported 1980 48-team-field `R64` removed while original `First Round` evidence remains.
- Permanent Research acceptance: PASS, zero errors and warnings; zero HOME chronology conflicts, HOME publication blockers, NCAA site gaps, or unaccounted material site gaps.

Stage 6 final self-challenge checkpoint SHA-256: `e546944ab955e6a74f17e7e89dfdda1556efdd61cfa72f918c3343eaa71eef66`. The Stage 6 package itself is preserved byte-for-byte inside that predecessor checkpoint. Stage 7 changed only these two narrative presentation files to reflect the terminal Research state. No game, opponent, venue, or conference rows were changed at Stage 7.
