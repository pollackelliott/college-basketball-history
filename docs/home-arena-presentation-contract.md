# Home Arena History presentation contract

Status: controlling prospective presentation standard for ordinary and All-History
Expansion Research previews and actual public cards. This is not historical
authority, a new owner gate, or a retrospective card-remediation campaign.

## One card model

Use the complete accepted institutional principal-home chronology, including
authenticated inherited tenures for expansions. Keep physical identities,
individual relationship intervals, aliases, naming periods, locality, evidence,
and uncertainty intact in their existing authoritative records. The public
card is a projection, not a source of game assignments or continuous tenancy.

1. Order entries by the start of their earliest accepted tenure, oldest first.
   Use the existing stable accepted order for ties; do not manufacture a start
   for an unknown interval. An explicitly unestablished date remains unknown.
2. Display the most recent supported facility name actually applicable during
   the program's playing tenure (across all its accepted stints); retain
   meaningful historical nicknames. A later registry name is not automatically
   the display name. Do not infer naming dates from unordered aliases.
3. Use concise "Formerly" subtext for significant earlier names used during
   those tenures, in chronological order; omit names adopted only after the
   program departed, unless expressly owner-approved. Preserve underlying
   aliases and naming periods, including excluded display aliases. Existing
   supported "Also known as" nickname annotations may be retained.
4. No city/state fields or redundant "Current home" text in the card. Locality
   remains required wherever the historical contract requires it. Use Present
   only for an accepted ongoing tenure and preserve current-home highlighting.
5. Include established temporary, interim and shared interim homes. Use
   concise "Temporary home", "Interim home" or "Shared interim home" subtext.
   Preserve exact owner-approved concurrent-home and documented-home display
   exceptions, without broadening them.
6. One entry per physical facility, grouping nonconsecutive tenures in
   chronological, semicolon-separated ranges (for example 1952–1982;
   1983–2017; 2018–Present). Never fill an interruption to make one range.
   Keep each underlying accepted relationship separately; group only for display.
   Different physical buildings sharing a name remain distinct.
7. Exclude occasional HOME appearances; an exact game assignment does not
   by itself establish a principal, temporary or interim tenure.
8. Do not invent a tenure, start/end date, name or facility to make a card
   look complete. Preserve unresolved gaps in Research accounting; empty
   accounted history is valid. No renewed archaeology for presentation alone.
9. Research preview and public desktop/mobile rendering must be equivalent
   in entry population, physical identity, order, displayed names, exact range
   labels, role and naming subtext, and current-home status. Preserve any
   expressly approved concise existing note.

10. Use full four-digit year ranges separated by an en dash, with capitalized
    Present for an established ongoing tenure (1923–1930, 1951–1956,
    1956–1982, 1982–Present). Convert accepted season endpoints for display
    only; use the accepted start season's first year and end season's last
    year. Never display season labels or use "to" as a separator. Preserve
    interrupted ranges and genuine uncertainty. Explicitly owner-approved
    finer-precision exceptions must be bound to the exact venue and exact
    range in the approved model's optional `precision_exceptions` mapping;
    the exception must use valid calendar month/day precision (ISO year-month
    or year-month-day endpoints), not season notation or invalid dates. This
    is not permission to bypass standard formatting.

The owner-directed examples are Illinois (Formerly Assembly Hall), Northwestern
(temporary/interim/shared interim homes and grouped Welsh-Ryan Arena stints),
San Diego State (grouped Peterson Gym/San Diego Sports Arena and Formerly Cox
Arena) and North Texas checkpoint 0052
(2d92b260804094a64627d483adf492071babffc5: Men's Gym (Snake Pit),
1950–1973; UNT Coliseum (Super Pit), 1973–Present; no invented pre-1950 tenure).
These are examples, not authority to change another school's history.

## Research and publication equivalence

At the existing Stage 3A-2 review, construct a structured presentation model
from the independently accepted chronology and naming evidence; record the
exact supporting relationship identities and naming/role evidence in the
checkpoint. Use the same stable physical key in Research until registration;
the final public comparison uses the exact registered venue ID after the
existing authenticated key-to-ID rebase. Do not replace the historical
relationship ledger with this model. Include inherited intervals, preserve
the structured model and deterministic preview text/hash with the existing
approval and Freeze evidence (no six-file schema change). For already approved
pre-contract cards, preserve the exact original approval; do not reopen or
retrofit an immutable Freeze solely for this standard.

The existing Stage 4 author and closeout automatically carry the exact manifested final owner-card approval, model bytes and deterministic preview into the existing `source-notes.md` evidence block, with a matching digest marker in `notes.md`. Stage 6/Freeze acceptance checks these bytes; the existing sealed Phase 0 chronology identity proof supplies the only permitted physical ID rebase. Keep the final approval record with the model and preview hashes in the existing manifested checkpoint. Expansion authoring preserves the same block in its existing notes members. Do not request another owner decision. Previously approved legacy cards without a structured model remain unchanged.

The machine model for the public comparison is JSON with exactly `rows` (list)
and `note` (string, empty if none), optionally `precision_exceptions` (mapping
of venue ID to exact owner-approved finer-precision range). Each row has `venue_id`, `name`, `years`,
`start_year` (0 only for unestablished start), `current` (boolean), `role`
(`primary`, `temporary`, `interim`, `shared_interim`, or an existing approved
`concurrent`/`documented` exception), `former_names` and `alternate_names`
(ordered lists of strings). Use exact evidence-supported display labels;
the model is not a new source of historical or owner authority. Its preview
text is generated by `python tools/home_arena_presentation.py preview MODEL.json`.
Research may use the same schema with stable local venue keys in the ID field;
use the existing exact mapping to registered IDs for publication.

At the existing release/Preview boundary, independently compare the approved
model (with only authenticated physical ID rebasing) against exact committed
candidate HTML and public data:

    python tools/home_arena_presentation.py verify MODEL.json --ref EXACT_SHA --school SCHOOL

The helper reuses the existing actual-data renderer proof, checks both desktop
and mobile row content/current classes, and fails on missing, additional,
ungrouped, reordered or differently annotated entries. It is a comparison
against already approved evidence, not a historical naming or tenure
adjudicator. Include its PASS/model hash and exact ref in release evidence.
Require the same comparison at independent Production proof against merged
main, alongside existing exact deployed HTML/JSON and deployment checks.
The helper does not itself authenticate a deployment or replace either gate.

Release readiness and the initial exact technical Preview record `approved_home_arena_presentation` automatically. A `CORRECTION_REQUIRED` result is only a technical predecessor for the existing direct-card refresh; it is not permission to present Gate 2 to the owner. Reuse the original Research approval and exact rebased model in that proof, without asking the owner again. The existing Gate 2 approval and independent Production paths require exact PASS and matching model hashes; Production also verifies the live HTML asset and the public renderer inputs. No additional owner gate or research stage is introduced.

Use the existing chronology accounting, archived projection, guarded
annotation and exact card-configuration machinery. If the default rendering
differs from the accepted model, correct only the target-school presentation
through the existing guarded path in docs/card-presentation-corrections.md;
do not accept a fallback or silently broaden a tenure. In particular,
unbounded registry naming lists and default separate return stints are not
sufficient proof of compliance. The original still-unapproved Gate 2 Preview
may be corrected by the existing exact direct-card refresh using the already
explicit owner-approved Research display authority when it applies unchanged;
retain the existing final Gate 2 approval. If the existing mechanism cannot
represent the accepted model, isolate that exact limitation for bounded
Control Center repair; do not fabricate history, add a new owner gate, or
modify shared publication code during an active serialized release.

This contract is prospective. No existing public JSON, renderer configuration,
historical records or immutable Freeze is rewritten by its installation.
Existing owner-approved card decisions prevail; material changes follow the
ordinary historical or card-only lifecycle as applicable.
