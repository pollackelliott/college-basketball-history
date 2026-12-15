# Owner annotation closeout, December 1, 2026. These are display-only
# overlays against already accepted physical identities. Keep the original
# baseline for all non-targeted cards; do not promote one-off HOME games.
# Each tuple: physical ID, display name (None=preserve), display years
# (None=preserve), former names (None=preserve), start sort year,
# role, merge disjoint stints of this ID, accepted-ledger guard.
# A source guard is an exact field comparison, or a substring of notes/site_rule.
ANNOTATION_HOME_OVERRIDES = {
    # Owner-approved former name, bound to the accepted physical ledger only.
    "new-mexico": [
        ("VEN-000208", None, "1966–Present", ["University Arena"], 1966, "primary", False, {"canonical_name": "The Pit", "relationship_type": "PRIMARY_HOME", "relationship_start": "1966-12-01", "relationship_end": "", "aliases_contains": "University Arena"}),
    ],
    "byu": [
        ("VEN-000599", None, "1902–1927", None, 1902, "primary", False, {"relationship_start": "1902-1903", "relationship_end": "1927-1928", "last_assigned_game": "1927-12-22"}),
        ("VEN-000600", None, "1928–1946", None, 1928, "primary", False, {"first_assigned_game": "1928-01-07", "relationship_end": "1945-1946"}),
    ],
    "colorado-state": [
        ("VEN-000481", None, "1966–Present", None, 1966, "primary", False, {"first_assigned_game": "1966-01-24", "relationship_end": ""}),
    ],
    "louisville": [
        ("VEN-000248", "Jefferson County Armory", "1945–1957", None, 1945, "primary", False, {"relationship_start": "1945-01-13", "notes_contains": "home court before Freedom Hall"}),
    ],
    "northwestern": [
        ("VEN-000160", "Old Patten Gymnasium", "1910–1939", None, 1910, "primary", False, {"last_assigned_game": "1939-02-25", "notes_contains": "Separate from 1940 replacement"}),
        ("VEN-000865", None, "1940–1952", None, 1940, "interim", False, {"first_assigned_game": "1940-01-06", "last_assigned_game": "1952-03-01", "notes_contains": "Documented interim home facility"}),
        ("VEN-000044", None, "1941–1951", None, 1941, "shared_interim", False, {"notes_contains": "Off-campus Chicago Stadium home dates"}),
        ("VEN-000229", None, "1952–1982; 1983–2017; 2018–Present", ["McGaw Hall"], 1952, "primary", False, {"relationship_start": "1952-12-06", "relationship_end": ""}),
        ("VEN-000006", "Alumni Hall (DePaul)", "1982–1983", None, 1982, "temporary", False, {"notes_contains": "1982-83 home games were played at DePaul's Alumni Hall"}),
        ("VEN-000004", None, "2017–2018", None, 2017, "temporary", False, {"notes_contains": "All Northwestern home games in 2017-18"}),
    ],
    "stanford": [
        ("VEN-000422", None, "1922–1968", None, 1922, "primary", False, {"first_assigned_game": "1922-01-14", "last_assigned_game": "1968-12-21"}),
        ("VEN-000542", None, "1969–2004; 2005–Present", None, 1969, "primary", False, {"first_assigned_game": "1969-01-03", "relationship_end": "2025-2026"}),
        ("VEN-000606", None, "Nov–Dec 2004", None, 2004, "temporary", False, {"relationship_type": "TEMPORARY_HOME", "first_assigned_game": "2004-11-28", "last_assigned_game": "2004-12-23"}),
    ],
    "tennessee": [
        ("VEN-000211", "Thompson-Boling Arena at Food City Center", "1987–Present", ["Thompson-Boling Arena"], 1987, "primary", False, {"relationship_start": "1987-12-03", "aliases_contains": "Thompson-Boling Arena at Food City Center"}),
    ],
    "virginia-tech": [
        ("VEN-000329", None, "1962–Present", None, 1962, "primary", False, {"first_assigned_game": "1962-01-03", "relationship_end": "2025-2026"}),
    ],
    "george-mason": [
        ("VEN-000576", None, "1985–Present", ["Patriot Center"], 1985, "primary", False, {"relationship_start": "1985-86", "relationship_end": "2025-26"}),
    ],
    "george-washington": [
        ("VEN-000434", None, "1975–Present", None, 1975, "primary", False, {"relationship_start": "1975-76", "relationship_end": "2025-26"}),
    ],
    "florida": [
        ("VEN-000154", None, None, None, None, "primary", False, {"relationship_start": "1980-12-30", "relationship_end": "present", "aliases_contains": "Exactech Arena at the Stephen C. O’Connell Center"}),
    ],
    "duquesne": [
        ("VEN-000241", "Civic Arena", None, None, None, "primary", False, {"relationship_start": "1964-1965", "relationship_end": "1987-1988", "aliases_contains": "Civic Arena"}),
        ("VEN-000167", None, "2019–2020", None, 2019, "temporary", False, {"relationship_type": "ALTERNATE_HOME_PER_GAME_ACCEPTED", "canonical_name": "PPG Paints Arena"}),
        ("VEN-000863", "UPMC Cooper Fieldhouse", "1988–2019; 2021–Present", ["A.J. Palumbo Center"], 1988, "primary", False, {"relationship_type": "PRIMARY_HOME_WITH_PER_GAME_ACCEPTED_REOPENING", "relationship_start": "1988-1989", "notes_contains": "renovation displacement"}),
        ("VEN-001064", None, "2019–2021", None, 2019, "temporary", False, {"relationship_type": "TEMPORARY_HOME_PER_GAME_ACCEPTED", "relationship_start": "2019-11-12", "relationship_end": "2021-01-30"}),
        ("VEN-000907", None, "2020", None, 2020, "temporary", False, {"relationship_type": "TEMPORARY_HOME_PER_GAME_ACCEPTED", "relationship_start": "2020-01-02", "relationship_end": "2020-02-29"}),
    ],
    "la-salle": [
        # Checkpoint 0013: historical display only, not a formal naming-period registration.
        # https://www.washingtonpost.com/archive/business/1997/02/21/stadiums-in-overtime/80d7a5f0-210e-48c3-a67f-760e7dae2307/
        ("VEN-000209", "CoreStates Spectrum", None, None, None, "primary", False, {"relationship_start": "1996-97", "relationship_end": "1997-98", "relationship_type": "PRIMARY_HOME_WITH_PER_GAME_EXCEPTIONS"}),
        ("VEN-000563", "Philadelphia Civic Center", "1989–1996", None, 1989, "primary", False, {"site_rule_contains": "primary HOME under Philadelphia Civic Center season chronology 1989-90 through 1995-96"}),
        ("VEN-000864", "John E. Glaser Arena", "1998–Present", ["Tom Gola Arena"], 1998, "primary", False, {"site_rule_contains": "primary Tom Gola HOME chronology 1998-99 through 2023-24; primary John E. Glaser HOME from 2024-25"}),
    ],
    "miami": [
        ("VEN-000722", "Miami Beach Auditorium", "Dates not established", None, 0, "documented", False, {"site_rule_contains": "ROW_SPECIFIC_ONLY", "relationship_start": "", "relationship_end": ""}),
    ],
    "notre-dame": [
        ("VEN-000809", "Notre Dame Fieldhouse (original)", "1899", None, 1899, "primary", False, {"relationship_start": "1899-01-25"}),
        ("VEN-000810", "Notre Dame Fieldhouse (rebuilt)", None, None, None, "primary", False, {"relationship_start": "1908-01-15"}),
        ("VEN-000098", None, "1968–Present", None, 1968, "primary", False, {"relationship_start": "1968-12-07", "relationship_end": "2026-03-04"}),
    ],
    "oregon": [
        ("VEN-000384", None, "1910–1926", None, 1910, "primary", False, {"first_assigned_game": "1910-02-12", "last_assigned_game": "1926-02-19"}),
        ("VEN-000126", None, "1927–2011", None, 1927, "primary", False, {"first_assigned_game": "1927-01-14", "last_assigned_game": "2011-01-01"}),
        ("VEN-000306", None, "2011–Present", None, 2011, "primary", False, {"first_assigned_game": "2011-01-13", "relationship_end": ""}),
    ],
    "richmond": [
        ("VEN-001111", "Blues’ Armory", "1947–1950", None, 1947, "primary", False, {"relationship_type": "alternate_home", "source_basis_contains": "The 1947-48 and 1948-49 season notes continue Blues"}),
        ("VEN-001114", "Grays’ Armory", "1950–1951", None, 1950, "primary", False, {"relationship_type": "alternate_home", "source_basis_contains": "Every one of the nine accepted 1950-51 HOME rows is explicitly coded HG"}),
    ],
    "providence": [
        ("VEN-000838", None, "1955–1972; 2020–2021", None, 1955, "primary", False, {"site_rule_contains": "temporary home for every 2020-21 HOME game"}),
        ("VEN-000011", None, "1972–2020; 2021–Present", ["Providence Civic Center", "Dunkin’ Donuts Center"], 1972, "primary", False, {"notes_contains": "renamed Amica Mutual Pavilion in September 2022"}),
    ],
    "san-jose-state": [
        ("VEN-001036", None, "1989–Present", ["The Event Center"], 1989, "primary", False, {"relationship_start": "1989-90", "relationship_end": "2025-26"}),
    ],
    "syracuse": [
        # Owner-approved historical display only; exact sponsorship day unverified.
        ("VEN-000755", "State Fair Coliseum", "1947–1951", None, 1947, "primary", False, {"relationship_type": "PRIMARY_HOME", "relationship_start": "1947-1948", "relationship_end": "1950-1951", "aliases_contains": "State Fair Coliseum"}),
        ("VEN-000750", None, "1908–1947; 1952–1955", None, 1908, "primary", False, {"relationship_type": "PRIMARY_HOME_NONCONTIGUOUS", "notes_contains": "primary home 1952-53 through 1954-55"}),
        ("VEN-000757", "Onondaga County War Memorial", "1951–1952 (documented home games); 1955–1962", None, 1951, "primary", False, {"relationship_start": "1955-1956", "notes_contains": "Seven documented Syracuse HOME games"}),
        ("VEN-000096", "JMA Wireless Dome", "1980–Present", ["Carrier Dome"], 1980, "primary", False, {"relationship_start": "1980-1981", "aliases_contains": "JMA Wireless Dome"}),
    ],
    "marquette": [
        ("VEN-000224", "Milwaukee Arena", "1950–1988", None, 1950, "primary", False, {"relationship_start": "1950-11-25", "relationship_end": "1988-03-12"}),
    ],
    "new-haven": [
        ("VEN-000309", None, "2025–Present", ["Charger Gymnasium"], 2025, "primary", False, {"relationship_start": "2025-2026", "relationship_end": "2025-2026", "notes_contains": "No alternate New Haven HOME site appears"}),
    ],
    "nevada": [
        ("VEN-000579", None, "1983–Present", None, 1983, "primary", False, {"relationship_start": "1983-84", "relationship_end": "2025-26"}),
        ("VEN-001167", None, "1977–1983", None, 1977, "primary", False, {"relationship_type": "primary_home_exception", "relationship_start": "1977-78", "relationship_end": "1982-83"}),
    ],
    "vcu": [
        ("VEN-000175", None, "1979–1999", None, 1979, "primary", False, {"notes_contains": "From 1979-80 through 1997-98 the Coliseum is the documented normal HOME default"}),
    ],
    "hawai-i": [
        ("VEN-000194", "Bankoh Arena at Stan Sheriff Center", "1994–Present", ["Special Events Arena", "Stan Sheriff Center", "SimpliFi Arena at Stan Sheriff Center"], 1994, "primary", False, {"aliases_contains": "Bankoh Arena at Stan Sheriff Center"}),
    ],
    "loyola-chicago": [
        ("VEN-000800", None, None, None, None, "primary", True, {}),
        ("VEN-000339", "UIC Pavilion", None, [], None, "primary", False, {"canonical_name": "UIC Pavilion", "aliases_contains": "Credit Union 1 Arena"}),
    ],
    "depaul": [
        ("VEN-000508", None, None, None, None, "primary", True, {}),
        ("VEN-000044", None, None, None, None, "primary", True, {}),
    ],
    "nebraska": [
        ("VEN-000310", None, None, None, None, "primary", True, {}),
    ],
    "seton-hall": [
        ("VEN-000870", None, None, None, None, "primary", True, {}),
        ("VEN-000028", None, "1981–2007", None, 1981, "primary", False, {"relationship_start": "1981-1982", "relationship_end": "2006-2007"}),
    ],
    "texas-state": [
        ("VEN-001008", None, "1982–Present", ["Strahan Coliseum"], 1982, "primary", False, {"known_opened": "1982", "relationship_start": "1984-1985", "site_rule_contains": "historical label Strahan Coliseum"}),
    ],
    "wagner": [
        ("VEN-000914", None, "1976–Present", ["Sutter Gymnasium"], 1976, "primary", False, {"relationship_start": "1976-1977", "notes_contains": "Sutter Gymnasium (1951) became expanded Spiro Sports Center in 1999"}),
    ],
    "xavier": [
        ("VEN-000685", None, None, None, None, "primary", True, {}),
    ],
    "tcu": [
        ("VEN-000370", None, None, ["Daniel-Meyer Coliseum"], None, "primary", True, {"aliases_contains": "Daniel-Meyer Coliseum"}),
    ],
    "georgia-tech": [
        ("VEN-000249", None, None, ["Alexander Memorial Coliseum"], None, "primary", False, {"aliases_contains": "Alexander Memorial Coliseum"}),
    ],
    "houston": [
        ("VEN-000291", None, None, ["Hofheinz Pavilion"], None, "primary", False, {"aliases_contains": "Hofheinz Pavilion"}),
    ],
}

# Known names of the same building, without inventing a formal former-name
# period or overriding the accepted school-facing display preference.
ANNOTATION_ALTERNATE_NAMES = {
    ("florida", "VEN-000154"): ["Exactech Arena"],
    ("seton-hall", "VEN-000028"): ["Continental Airlines Arena", "Meadowlands Arena", "IZOD Center"],
    ("duquesne", "VEN-000241"): ["Mellon Arena"],
}


# Exact accepted expansion successor of the inherited Strahan display guard.
# The Research principal-accounting block binds this same physical relationship
# to 1982-83 through 2025-26 (owner approval 8719b18eeece8e240ca55b365050bdc1c0d1a88d).
# This is display compatibility only: the sealed chronology independently
# authenticates the relationship, and the old display years/name are unchanged.
ANNOTATION_EXPANSION_SUCCESSOR_GUARDS = {
    ("texas-state", "VEN-001008"): {
        "venue_key": "strahan-arena-at-the-university-events-center",
        "canonical_name": "Strahan Arena at the University Events Center",
        "aliases": "Strahan Coliseum",
        "known_opened": "1982",
        "relationship_type": "PRIMARY_HOME",
        "relationship_start": "1982-1983",
        "relationship_end": "2025-2026",
        "relationship_date_precision": "SEASON_ERA",
        "first_assigned_game": "1982-11-30",
        "site_rule_contains": "historical label Strahan Coliseum",
    },
}


def build_annotation_overrides(program_key, rows):
    result = []
    for venue_id, name, years, former, start, role, group, guard in ANNOTATION_HOME_OVERRIDES.get(program_key, []):
        def matches(row, evidence=guard):
            if row.get("venue_id") != venue_id or row.get("source_program_key") != program_key:
                return False
            for field, expected in evidence.items():
                if field.endswith("_contains"):
                    if expected not in (row.get(field[:-9]) or ""):
                        return False
                elif (row.get(field) or "") != expected:
                    return False
            return True
        candidates = [row for row in rows if matches(row)]
        if not candidates:
            successor_guard = ANNOTATION_EXPANSION_SUCCESSOR_GUARDS.get((program_key, venue_id))
            if successor_guard is not None:
                candidates = [row for row in rows if matches(row, successor_guard)]
                if len(candidates) != 1:
                    candidates = []
        if not candidates:
            raise ValueError(f"{program_key}: annotation display evidence changed for {venue_id}")
        row = candidates[0]
        payload = {"venue_id": venue_id, "name": name or row["canonical_name"], "role": role}
        if name is not None:
            payload["rename"] = name
        if years is not None:
            payload.update(display_years=years, start_year=start)
        if former is not None:
            payload["former_names"] = former
        alternate_names = ANNOTATION_ALTERNATE_NAMES.get((program_key, venue_id))
        if alternate_names:
            accepted_names = {row["canonical_name"], *(x.strip() for x in (row.get("aliases") or "").split(";"))}
            if not set(alternate_names) <= accepted_names:
                raise ValueError(f"{program_key}: alternate venue names changed for {venue_id}")
            payload["alternate_names"] = alternate_names
        if group:
            payload["coalesce"] = True
        result.append(payload)
    return result


# Owner-approved historical decision packet 0013. One concise footnote per
# affected panel; these are context, not new game-level venue assignments.
# Packet decisions SHA-256: fba4e521f666d8146e9f046f34519cef3bfae720033df90cab7684a86d0346b7
# Duquesne: https://goduquesne.com/news/2023/11/16/mens-basketball-dukes-close-homestand-by-hosting-rider
# New Haven: https://newhavenchargers.com/news/2022/6/9/general-former-charger-jeffery-p-hazell-83-10-hon-commits-3-million-for-charger-gym-renovations.aspx
# Providence: https://friars.com/sports/2018/6/15/facilities-prov-alumnihall-dev-html
# VCU: https://magazine.vcu.edu/2022-fall/the-franklin-street-gem/
ANNOTATION_CONTEXT_NOTES = {
    "duquesne": ("No varsity team, 1943–46; shared home courts, 1946–48 (Gardens, local school gyms).", (
        ("VEN-001062", "relationship_end", "1942-1943"),
        ("VEN-001061", "relationship_start", "1948-1949"),
    )),
    "new-haven": ("Home use documented by 2009 (before published coverage).", (
        ("VEN-000309", "aliases_contains", "Charger Gymnasium"),
    )),
    "providence": ("Earlier home games: Harkins Hall (1931–46), Rhode Island Auditorium (1932–53), Mt. Pleasant High (1948–55).", (
        ("VEN-000832", "first_assigned_game", "1931-02-21"),
        ("VEN-000837", "first_assigned_game", "1932-01-30"),
        ("VEN-000835", "first_assigned_game", "1948-12-08"),
    )),
    "san-jose-state": ("1958–76: mixed home sites, including Civic Auditorium; Spartan Gym documented through 1974.", (
        ("VEN-000626", "last_assigned_game", "1974-01-05"),
        ("VEN-001192", "relationship_start", "1979-80"),
    )),
    "vcu": ("Coliseum also an alternate home, 1971–1979.", (
        ("VEN-000175", "relationship_type", "alternate_home_then_primary_home"),
    )),
}


def build_annotation_note(program_key, rows):
    spec = ANNOTATION_CONTEXT_NOTES.get(program_key)
    if spec is None:
        return ""
    note, guards = spec
    if len(note) > 120 or "\n" in note:
        raise ValueError(f"{program_key}: home-history note exceeds concise presentation limit")
    for venue_id, field, expected in guards:
        def matches(row):
            if row.get("venue_id") != venue_id or row.get("source_program_key") != program_key:
                return False
            if field.endswith("_contains"):
                return expected in (row.get(field[:-9]) or "")
            return (row.get(field) or "") == expected
        if not any(matches(row) for row in rows):
            raise ValueError(f"{program_key}: annotation note evidence changed for {venue_id}")
    return note
