"""Exact inherited publication projection; no basketball data mutations."""
import json
from card_presentation import ASSET, git, require, render_card_state

# Fixed renderer extension. The independently authenticated legacy rows are
# carried as display-only rows, never inferred as new principal tenures.
RENDERER = """  // EXPANSION_INHERITED_CARD_PROJECTION_V1
  const inherited = typeof cardPresentationConfig === "function"
    ? cardPresentationConfig().programs[key]?.home?.inherited_projection : null;
  if (inherited && !DB.annotationHomeHistory?.[key]?.length
      && primaryRows.every(row => row.display_contract === "PRINCIPAL_HOME_CHRONOLOGY_ACCOUNTING_V1")
      && JSON.stringify(eras.map((era, i) => cardPresentationHomeRow(era, i, eras)))
          === JSON.stringify(inherited.supplemental_rows)) {
    for (const [id, name, years, start, current] of inherited.rows) {
      eras.push({id, venueId: id, name, start, end: null, displayYears: years,
        ongoing: current, authoritative: true, concurrent: false, formerNames: []});
    }
    eras.sort((a,b) => a.start - b.start);
  }
"""


def install_renderer(raw):
    code = RENDERER.encode()
    if code in raw:
        require(raw.count(code) == 1, "nonunique inherited renderer")
        return raw
    require(b"EXPANSION_INHERITED_CARD_PROJECTION_V1" not in raw,
            "inherited renderer drift")
    start = raw.index(b"function baseHomeArenaEras(key) {")
    end = raw.index(b"\nfunction ", start + 1)
    part = raw[start:end]
    anchor = b"  return eras;\n}"
    require(part.count(anchor) == 1, "inherited renderer insertion mismatch")
    return raw[:start] + part.replace(anchor, code + anchor) + raw[end:]


def validate_scope_boundary(inherited, supplemental, boundary):
    """Permit only an exactly contained continuation of one physical tenure.

    The immutable renderer populations have already been authenticated. A
    supplemental interval crossing the D1 boundary must end with the same
    single, finite inherited interval, starting exactly at that boundary.
    No conflicting physical tenure may intersect that overlap.
    """
    require(all(row[3] >= boundary for row in inherited),
            "inherited and supplemental scope overlap")
    for row in supplemental:
        end = row[2].split("–")[-1]
        require(not row[4] and row[3] < boundary and end.isdigit(),
                "inherited and supplemental scope overlap")
        end = int(end)
        if end <= boundary:
            continue
        require(row[2] == f"{row[3]}–{end}", "unsupported supplemental overlap")
        matches = [old for old in inherited if old[3] < end]
        require(len(matches) == 1, "conflicting inherited overlap")
        old = matches[0]
        require(old[0] == row[0] and old[1] == row[1] and not old[4]
                and old[3] == boundary and old[2] == f"{boundary}–{end}",
                "unsupported same-facility overlap")


def authenticate(repo, sealed, main, school, old, spec):
    home = spec["entry"]["home"]
    inherited = home["inherited_projection"]
    baseline = inherited["baseline_sha"]
    require(git(repo, "merge-base", sealed, main).decode().strip() == baseline,
            "inherited baseline is not exact sealed/main common predecessor")
    paths = ["site/data/teams/" + school + ".json",
             "site/data/primary-home-history.json", "site/data/venue-name-periods.json",
             "site/data/manifest.json"]
    for path in paths + [ASSET]:
        require(git(repo, "show", baseline + ":" + path) == git(repo, "show", main + ":" + path),
                "inherited publication input changed: " + path)
    previous = json.loads(git(repo, "show", baseline + ":" + paths[0]))
    successor = json.loads(git(repo, "show", sealed + ":" + paths[0]))
    pp, sp = previous["program"], successor["program"]
    require(pp["history_coverage_status"] == "LEGACY_TOP_LEVEL_ONLY"
            and sp["history_coverage_status"] == "COMPLETE_INSTITUTIONAL"
            and pp["published_history_start_season"] == pp["d1_since_season"] == sp["d1_since_season"]
            and sp["published_history_start_season"] < pp["published_history_start_season"],
            "not an inherited Division I expansion projection")
    legacy = render_card_state(repo, baseline, school, old, {})
    supplemental = render_card_state(repo, sealed, school, old, {})
    require(legacy["unchanged"] and supplemental["unchanged"]
            and legacy["homeRows"] == inherited["rows"]
            and supplemental["homeRows"] == inherited["supplemental_rows"],
            "exact inherited or supplemental renderer mismatch")
    boundary = int(pp["d1_since_season"][:4])
    validate_scope_boundary(inherited["rows"], inherited["supplemental_rows"], boundary)
    combined = sorted(inherited["supplemental_rows"] + inherited["rows"], key=lambda r:r[3])
    require(home["expected"] == combined
            and {p["venue_id"] for p in home["patches"]} == {row[0] for row in combined},
            "inherited projection must account for every displayed identity")
    require({row[0] for row in inherited["rows"]} <=
            {game.get("venue_id") for game in successor["games"]},
            "inherited venue identity absent from sealed public games")
    return {"baseline_sha": baseline, "inherited_rows": len(inherited["rows"]),
            "supplemental_rows": len(inherited["supplemental_rows"]),
            "baseline_games": legacy["games"], "sealed_games": supplemental["games"]}


def verify_final_card(repo, sealed, school, candidate, spec):
    actual = render_card_state(repo, sealed, school, candidate, spec["entry"])
    home = spec["entry"]["home"]
    expected = [[p["venue_id"], p.get("rename", next(row[1] for row in home["expected"] if row[0] == p["venue_id"])),
                 p["display_years"], p["start_year"], p["display_years"].endswith("Present")]
                for p in home["patches"]]
    require(actual["homeRows"] == sorted(expected, key=lambda row:row[3]),
            "inherited final card does not equal complete approved grouping")
    return actual["homeRows"]
