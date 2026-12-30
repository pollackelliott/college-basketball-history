"""Shared physical-venue and institutional relationship identity primitives.

Legacy presentation recognition is intentionally unchanged.  New relationship
records can be identified without creating a second physical venue identity.
No function here establishes historical evidence or infers game site type.
"""
from __future__ import annotations

import calendar
import datetime as dt
import hashlib
import json
import re
from collections.abc import Mapping, Iterable


# These supported relationship labels identify a principal facility, including
# documented game-specific exceptions after an otherwise fixed primary era.
PRIMARY_RELATIONSHIP_TYPES = frozenset({
    "PRIMARY_HOME",
    "PRIMARY_HOME_THEN_SPECIAL_HOME",
    "PRIMARY_HOME_WITH_DOCUMENTED_ALTERNATES_AND_POSTSEASON",
    "PRIMARY_ON_CAMPUS_HOME_AND_POSTSEASON_NIT",
})


# Exactly 13 owner-reviewed, source-dated PRINCIPAL relationship rows. An
# unrelated use of the same venue remains a per-game assignment, not a tenure.
# Match physical ID, exact typed relationship, and exact accepted date bounds.
EXACT_DATED_PRINCIPAL_ADDITIONS = {
    "chicago-state": {
        "VEN-000936": ("PRIMARY_HOME_WITH_EXACT_DATE_EXCEPTIONS", "1972", "2007"),
    },
    "duquesne": {
        "VEN-000241": ("PRIMARY_HOME_WITH_PER_GAME_ACCEPTED_EXCEPTIONS", "1964-1965", "1987-1988"),
        "VEN-000437": ("PRIMARY_HOME_WITH_PER_GAME_ACCEPTED_EXCEPTIONS", "1956-1957", "1963-1964"),
        "VEN-001061": ("PRIMARY_HOME_WITH_PER_GAME_ACCEPTED_EXCEPTIONS", "1948-1949", "1955-1956"),
    },
    "grand-canyon": {
        "VEN-001152": ("PRIMARY_HOME_WITH_EXCEPTION", "1994-12-22", "2011-02-21"),
    },
    "hawai-i": {
        "VEN-000149": ("PRIMARY_HOME_WITH_EXCEPTIONS", "1967-68", "1993-94"),
        "VEN-001124": ("PRIMARY_HOME_WITH_EXCEPTIONS", "1958-01-31", "1966-67"),
    },
    "la-salle": {
        "VEN-000159": ("PRIMARY_HOME_WITH_PER_GAME_EXCEPTIONS", "1955-56", "1988-89"),
        "VEN-000209": ("PRIMARY_HOME_WITH_PER_GAME_EXCEPTIONS", "1996-97", "1997-98"),
    },
    "long-island-university": {
        "VEN-000953": ("PRIMARY_HOME_WITH_MARKED_NEUTRAL_EXCEPTIONS", "1931-32", "1950-51"),
    },
    "nc-state": {
        "VEN-000174": ("PRIMARY_HOME_WITH_LATER_EXCEPTIONS", "1949-12-02", "1999-03-15"),
    },
    "providence": {
        "VEN-000838": ("PRIMARY_HOME_WITH_DATED_EXCEPTIONS", "1955-1956", "1971-1972"),
    },
    "richmond": {
        "VEN-000175": ("PRIMARY_HOME_WITH_EXACT_HOME_EXCEPTION", "1971-12-02", "1972-02-19"),
    },
}


# Owner-approved PRESENTATION exception: only these three schools can show
# simultaneous campus/major second-home arenas. These are exact venue identities;
# do not interpret the broader per-game HOME class as permission for more venues.
CONCURRENT_HOME_EXCEPTIONS = {
    "st-john-s": {
        "VEN-000123": "PER_GAME_ACCEPTED_HOME_ASSIGNMENT",  # historic MSG physical building
        "VEN-000124": "PER_GAME_ACCEPTED_HOME_ASSIGNMENT",  # current MSG building
    },
    "villanova": {"VEN-000237": "SECONDARY_HOME"},
    "uconn": {"VEN-000257": "SECOND_HOME_AND_POSTSEASON"},
}
ST_JOHNS_PRINCIPAL_IDS = frozenset({
    "VEN-000839",  # original campus gym
    "VEN-000840",  # DeGray
    "VEN-000456",  # Carnesecca / Alumni Hall
})


def presentation_role(program_key: str, row: dict[str, str]) -> str | None:
    venue_id = (row.get("venue_id") or "").strip()
    relationship = (row.get("relationship_type") or "").strip().upper()
    if relationship in PRIMARY_RELATIONSHIP_TYPES:
        return "primary"
    exact = EXACT_DATED_PRINCIPAL_ADDITIONS.get(program_key, {}).get(venue_id)
    if exact and relationship == exact[0]:
        actual_dates = (
            (row.get("relationship_start") or "").strip(),
            (row.get("relationship_end") or "").strip(),
        )
        if actual_dates != exact[1:]:
            raise ValueError(
                f"{program_key}: dated principal relationship changed for {venue_id}"
            )
        return "primary"
    if (
        program_key == "st-john-s"
        and venue_id in ST_JOHNS_PRINCIPAL_IDS
        and relationship == "PRIMARY_HOME_WITH_DOCUMENTED_EXCEPTIONS"
    ):
        return "primary"
    exact_concurrent = CONCURRENT_HOME_EXCEPTIONS.get(program_key, {})
    if venue_id in exact_concurrent and relationship == exact_concurrent[venue_id]:
        return "concurrent"
    return None


def _field(row: Mapping[str, str], name: str) -> str:
    return (row.get(name) or "").strip()


def _bound_token(value: str, precision: str = "") -> str:
    """Normalize equivalent season spellings, not uncertain historical dates."""
    if precision.casefold().startswith("month"):
        return value.casefold()
    match = re.fullmatch(r"(\d{4})-(\d{2}|\d{4})", value)
    if match:
        start = int(match[1])
        end = int(match[2])
        if len(match[2]) == 2 and end == (start + 1) % 100:
            return f"{start:04d}-{start + 1:04d}"
    return value.casefold()


def relationship_identity(row: Mapping[str, str]) -> tuple[str, ...]:
    """Local institutional relationship identity, distinct from physical ID.

    The physical key is usable before global registration.  Dates and precision
    distinguish returning tenures; descriptive notes and derived assignment
    counts do not create distinct relationships.  This is an identity token,
    not proof that the represented interval is historically valid.
    """
    school = _field(row, "source_program_key")
    key = _field(row, "venue_key")
    role = _field(row, "relationship_type").upper()
    if not school or not key or not role:
        raise ValueError("relationship identity requires school, venue key and type")
    precision = _field(row, "relationship_date_precision").upper()
    return (school, key, role,
            _bound_token(_field(row, "relationship_start"), precision),
            _bound_token(_field(row, "relationship_end"), precision),
            precision)


def relationship_row_sha256(row: Mapping[str, str]) -> str:
    """Exact predecessor hash, using the existing expansion canonical encoding."""
    encoded = (json.dumps(dict(row), ensure_ascii=False, sort_keys=True,
                          separators=(",", ":")) + "\n").encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def bind_inherited_relationship(rows: Iterable[Mapping[str, str]], *,
                                school_key: str, venue_key: str,
                                predecessor_sha256: str) -> Mapping[str, str]:
    """Select exactly one inherited row by physical key and exact row hash.

    A physical key by itself is insufficient when a facility has several
    tenures.  An identical duplicate is ambiguous even with a valid hash.
    """
    if not re.fullmatch(r"[0-9a-f]{64}", predecessor_sha256):
        raise ValueError("exact inherited relationship SHA-256 required")
    matches = [row for row in rows
               if _field(row, "source_program_key") == school_key
               and _field(row, "venue_key") == venue_key
               and relationship_row_sha256(row) == predecessor_sha256]
    if len(matches) != 1:
        raise ValueError("inherited relationship predecessor absent or ambiguous")
    return matches[0]


def require_distinct_relationships(rows: Iterable[Mapping[str, str]]) -> None:
    """Reject duplicate relationship identities independently of row content."""
    seen: set[tuple[str, ...]] = set()
    for row in rows:
        identity = relationship_identity(row)
        if identity in seen:
            raise ValueError(f"duplicate institutional venue relationship: {identity!r}")
        seen.add(identity)


PUBLIC_FIELDS = (
    "venue_id", "canonical_name", "aliases", "relationship_start",
    "relationship_end", "relationship_date_precision", "first_assigned_game",
    "last_assigned_game",
)


# Exact owner-approved expansion chronology (Gonzaga checkpoints 0094/0095/0099).
# This compatibility is strict-accounting-only: legacy presentation must not
# gain new rows, and the accepted inherited role and season bounds stay literal.
_GONZAGA_COLISEUM_EXPANSION = (
    "gonzaga", "spokane-coliseum", "SOURCE_PROGRAM_HOME_WITH_EXCEPTIONS",
    "1954-1955", "1964-1965", "SEASON",
)
_GONZAGA_CAVE = (
    "gonzaga", "gonzaga-administration-building-gymnasium", "PRIMARY_HOME",
    "1907", "1954", "YEAR",
)


# Exact owner-approved interim chronology, Tulsa checkpoints 0027/0028.
# Approval commit 8415faa534b7ed402021490a373d80c736d552ef binds the model,
# preview, relationship ledger and original evidence. These fingerprints bind
# the physical description, locality, source basis and site rule; they exclude
# derived counts and the subsequently registered global venue ID.
_TULSA_INTERIM_AUTHORITY = (
    (("tulsa-harwell-gym", "PRIMARY_HOME", "1921-01-14", "1934-03-02", "EXACT"),
     "d0c1d95d6a5a2f5f95189ab06e648d184a021fdeba47e344e676738d1ffd6076"),
    (("tulsa-central-high-historic-gym", "SHARED_INTERIM_HOME", "1930-1931", "1937-1938", "SEASON"),
     "ab3070d0b700a5dc7362c796adf7cce7e2ad248eb4f9722cce554a53c313cf94"),
    (("tulsa-coliseum", "SHARED_INTERIM_HOME", "1931-1932", "1932-1933", "SEASON"),
     "947905c6d6e19ed5be1b3fca2307c0fcb2b935d00bb2fef7feea6911a23a96ac"),
    (("tulsa-coliseum", "SHARED_INTERIM_HOME", "1934-1935", "1934-1935", "SEASON"),
     "947905c6d6e19ed5be1b3fca2307c0fcb2b935d00bb2fef7feea6911a23a96ac"),
    (("tulsa-coliseum", "SHARED_INTERIM_HOME", "1937-1938", "1937-1938", "SEASON"),
     "947905c6d6e19ed5be1b3fca2307c0fcb2b935d00bb2fef7feea6911a23a96ac"),
    (("tulsa-cascia-hall-gym", "SHARED_INTERIM_HOME", "1936-1937", "1937-1938", "SEASON"),
     "513ec1b24bbc585fe8ff612d9873caed3524a1ae2962b6c7d375e25a7ddc6723"),
    (("tulsa-newblock-fieldhouse", "SHARED_INTERIM_HOME", "1938-1939", "1940-1941", "SEASON"),
     "c8878bef1fdd184dcf222ee8c8f3c59b4fcdb926d722366ce7349e7f5247b276"),
    (("tulsa-webster-high-gym", "SHARED_INTERIM_HOME", "1938-1939", "1938-1939", "SEASON"),
     "3f4d700c963b4ba8d391a6f08aede0e69aaeeea0e360971db88f4fd86bece3b2"),
    (("tulsa-rogers-high-gym", "INTERIM_HOME", "1940-1941", "1946-1947", "SEASON"),
     "c8fccb1901fbe036ab44917a5ed5ce72fe289bb501cc4eda40d034727251cb30"),
)
_TULSA_INTERIM_OVERLAPS = frozenset({
    (0, 1), (0, 2), (1, 2), (1, 3), (1, 4), (1, 5),
    (4, 5), (6, 7), (6, 8),
})
_INTERIM_ROLES = {"INTERIM_HOME": "interim", "SHARED_INTERIM_HOME": "shared_interim"}


def _approved_interim_index(program_key, row):
    if program_key != "tulsa" or _field(row, "source_program_key") != program_key:
        return None
    identity = relationship_identity(row)[1:]
    evidence = [_field(row, field) for field in
                ("canonical_name", "city", "state", "source_basis", "site_rule")]
    digest = hashlib.sha256(json.dumps(evidence, ensure_ascii=False,
                            separators=(",", ":")).encode("utf-8")).hexdigest()
    for index, (expected_identity, expected_digest) in enumerate(_TULSA_INTERIM_AUTHORITY):
        if identity == expected_identity and digest == expected_digest:
            return index
    return None


def _accepted_interim_overlap(program_key, a, b):
    # Only the nine approved shared-interim overlaps. A role label alone,
    # another school, changed evidence, or two primary homes cannot authorize one.
    first, second = (_approved_interim_index(program_key, row) for row in (a, b))
    return (first is not None and second is not None
            and tuple(sorted((first, second))) in _TULSA_INTERIM_OVERLAPS)


# Exact documented, nonexclusive HOME tenures approved in Wichita State
# checkpoint 0052 (66d0d6670decebbfe4ac6272dfdcade12ae82ef2), recovered
# and hash-verified at 0055. These are not exclusive principal relationships.
# Evidence binds the accepted physical description, locality and source basis;
# only the later authenticated registration and derived counts may change.
_WICHITA_DOCUMENTED_HOME_AUTHORITY = {
    ("fairmount-gymnasium", "DOCUMENTED_HOME", "1909", "1920", "YEAR"):
        "c6df24a58efc5d2437f68712e9debc3d3477633e8f0f08bf100ae3ae1188c9a4",
    ("henrion-gymnasium", "DOCUMENTED_HOME", "1921", "1955", "YEAR"):
        "87d1f226512153d969af23549693262e5514c107412a8f99f8942d84412d1496",
}


def _approved_documented_home(program_key, row):
    if program_key != "wichita-state" or _field(row, "source_program_key") != program_key:
        return False
    identity = relationship_identity(row)[1:]
    evidence = [_field(row, field) for field in
                ("canonical_name", "city", "state", "source_basis", "site_rule")]
    digest = hashlib.sha256(json.dumps(evidence, ensure_ascii=False,
                            separators=(",", ":")).encode("utf-8")).hexdigest()
    return _WICHITA_DOCUMENTED_HOME_AUTHORITY.get(identity) == digest


# Exact 0057 owner-approved nonexclusive tenures. Bind identity and evidence;
# do not promote other per-game HOME relationships or relax primary overlaps.
_TULANE_CONCURRENT_HOME_AUTHORITY = {
    ("caesars-superdome", "SECONDARY_HOME", "1975-1976", "1980-1981", "SEASON"):
        ("VEN-000034", "4154b5a3bf568b042eb7ec1d0477b45579c100f2000c1ddcb7a4ee74ffe91155"),
    ("smoothie-king-center", "SECONDARY_HOME", "1999-2000", "2002-2003", "SEASON"):
        ("VEN-000188", "04871c32b5d026c057c125483ed24cfbb91307dddc623560ef8603d735060d8c"),
}


def _approved_tulane_concurrent_home(program_key, row):
    if program_key != "tulane" or _field(row, "source_program_key") != program_key:
        return False
    evidence = [_field(row, field) for field in
                ("canonical_name", "city", "state", "source_basis", "site_rule")]
    digest = hashlib.sha256(json.dumps(evidence, ensure_ascii=False,
                            separators=(",", ":")).encode("utf-8")).hexdigest()
    return _TULANE_CONCURRENT_HOME_AUTHORITY.get(relationship_identity(row)[1:]) == (
        _field(row, "venue_id"), digest)


def _strict_legacy_role(program_key, row):
    if program_key == "tulane" and _field(row, "relationship_type").upper() == "SECONDARY_HOME":
        if not _approved_tulane_concurrent_home(program_key, row):
            raise ValueError("unapproved Tulane concurrent-home relationship")
        return "concurrent"
    if (program_key == "gonzaga"
            and _field(row, "venue_id") == "VEN-000640"
            and _field(row, "canonical_name") == "Spokane Coliseum"
            and _field(row, "city") == "Spokane" and _field(row, "state") == "WA"
            and relationship_identity(row) == _GONZAGA_COLISEUM_EXPANSION):
        return "primary"
    return None


# Exact owner-approved simultaneous principal tenures, Temple checkpoint 0062
# (47c6104a1e76b32a860f9b4b5a7d8381392bce10). Match both physical
# identities, chronology and evidence; never accept a generic role-only overlap.
_TEMPLE_PRINCIPAL_OVERLAP_AUTHORITY = {
    ("mcgonigle-hall", "PRIMARY_HOME", "1969", "1997", "YEAR"):
        ("VEN-000441", "5032cbdc0f5e8d4b136ae22d92e596ecda0b1defaea94715f9ac6f837b8997f6"),
    ("palestra", "PRIMARY_HOME", "1955", "1984", "YEAR"):
        ("VEN-000159", "6f9ac3678da43ca5532700abb8a3970063711dd939c8f4d70d4c5a9d39bed576"),
}


def _accepted_principal_overlap(program_key, a, b):
    if program_key != "temple":
        return False
    identities = set()
    for row in (a, b):
        if _field(row, "source_program_key") != program_key:
            return False
        identity = relationship_identity(row)[1:]
        evidence = [_field(row, field) for field in
                    ("canonical_name", "city", "state", "source_basis", "site_rule")]
        digest = hashlib.sha256(json.dumps(evidence, ensure_ascii=False,
                                separators=(",", ":")).encode("utf-8")).hexdigest()
        if _TEMPLE_PRINCIPAL_OVERLAP_AUTHORITY.get(identity) != (_field(row, "venue_id"), digest):
            return False
        identities.add(identity)
    return identities == set(_TEMPLE_PRINCIPAL_OVERLAP_AUTHORITY)


def _accepted_mixed_precision_handoff(program_key, a, b):
    # The year-level end and season-level start describe the independently
    # accepted 1954 transition, not simultaneous principal homes. Do not
    # generalize this to other seasons, facilities, or true overlaps.
    return (program_key == "gonzaga" and {a, b} == {
        _GONZAGA_CAVE, _GONZAGA_COLISEUM_EXPANSION,
    })


def project_primary_rows(program_key, rows, *, strict=False, require_registered=True):
    """Project the ledger without deriving tenures from game assignments.

    Legacy output retains its exact shape/order. Strict output is for the
    new contract only; callers must bind applicability independently.
    """
    result = []
    for row in rows:
        role = presentation_role(program_key, row)
        if strict and role is None:
            role = _strict_legacy_role(program_key, row)
        if strict and _field(row, "relationship_type").upper() == "TEMPORARY_PRIMARY_HOME":
            role = "temporary"
        if strict and _field(row, "relationship_type").upper() in _INTERIM_ROLES:
            if _approved_interim_index(program_key, row) is not None:
                role = _INTERIM_ROLES[_field(row, "relationship_type").upper()]
        if strict and _field(row, "relationship_type").upper() == "DOCUMENTED_HOME":
            if not _approved_documented_home(program_key, row):
                raise ValueError("unapproved documented-home relationship")
            role = "documented"
        if role is None:
            continue
        if _field(row, "source_program_key") != program_key:
            raise ValueError(f"{program_key}: accepted home-venue row belongs to another school")
        if require_registered and not _field(row, "venue_id"):
            raise ValueError(f"{program_key}: accepted home-venue record has no physical identity")
        projected = {field: _field(row, field) for field in PUBLIC_FIELDS}
        projected["display_role"] = role
        if strict:
            start, end = _tenure_bounds(row)
            first = _field(row, "relationship_start").upper()
            last = _field(row, "relationship_end").upper()
            first_label = str(start[0].year) if start else "Unknown"
            last_label = ("Present" if last == "PRESENT" else
                          str(end[1].year) if end else "Unknown")
            projected["display_years"] = ("Dates not established" if first == last == "UNKNOWN"
                                          else f"{first_label}–{last_label}")
            projected["display_start_year"] = start[0].year if start else 0
            if role in {"temporary", "interim", "shared_interim", "documented"}:
                projected["annotation_role"] = role
        result.append(projected)
    return result


def _date_window(token, precision):
    """Inclusive precision window; season tokens cover July through June."""
    precision = precision.casefold()
    if re.fullmatch(r"\d{4}-\d{2}", token):
        if precision == "season":
            token = _bound_token(token, precision)
            if not re.fullmatch(r"\d{4}-\d{4}", token):
                raise ValueError("invalid short season bound")
        elif not precision.startswith("month"):
            raise ValueError("short tenure bound requires explicit season or month precision")
    if re.fullmatch(r"\d{4}-\d{4}", token):
        first, last = map(int, token.split("-"))
        if last == first + 1:
            return dt.date(first, 7, 1), dt.date(last, 6, 30)
    if re.fullmatch(r"\d{4}", token):
        year = int(token)
        return dt.date(year, 1, 1), dt.date(year, 12, 31)
    if re.fullmatch(r"\d{4}-\d{2}", token):
        year, month = map(int, token.split("-"))
        return dt.date(year, month, 1), dt.date(year, month, calendar.monthrange(year, month)[1])
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", token):
        day = dt.date.fromisoformat(token)
        return day, day
    raise ValueError(f"invalid tenure bound: {token!r}")


def _tenure_bounds(row):
    first = _field(row, "relationship_start")
    last = _field(row, "relationship_end")
    precision = _field(row, "relationship_date_precision")
    if not precision:
        raise ValueError("tenure date precision required")
    start = None if first.upper() == "UNKNOWN" else _date_window(first, precision)
    end = (None if last.upper() == "UNKNOWN" else
           (dt.date.max, dt.date.max) if last.upper() == "PRESENT" else _date_window(last, precision))
    if start and end and start[0] > end[1]:
        raise ValueError("tenure end precedes start")
    if _field(row, "relationship_type").upper() == "TEMPORARY_PRIMARY_HOME" and (not start or not end or last.upper() == "PRESENT"):
        raise ValueError("temporary principal tenure requires bounded dates")
    return start, end


PHYSICAL_ONLY_ASSIGNMENT = "PER_GAME_PHYSICAL_VENUE_ASSIGNMENT"


def is_physical_only_assignment(row):
    """An evidenced building assignment, not a classified home/away/neutral tenure."""
    return _field(row, "relationship_type").upper() == PHYSICAL_ONLY_ASSIGNMENT


def select_physical_venue_relationship(rows, *, game_date, site_type, season_label=""):
    """Resolve a repeated physical key without collapsing institutional relationships.

    Single-row legacy keys keep their existing semantics. Repeated keys require
    identical physical identity fields, distinct documented relationship identities,
    and exactly one relationship covering the accepted date (or entire accepted
    season if undated) and site. A physical-only assignment explicitly documents
    a known building with UNKNOWN H/A/N, and is subject to the same strict checks
    even for a single-row key. It cannot establish a classified relationship.
    """
    physical_only = any(is_physical_only_assignment(row) for row in rows)
    if len(rows) == 1 and not physical_only:
        return rows[0]
    if not rows:
        raise ValueError("accepted physical venue key absent")
    identity_fields = (
        "source_program_key", "venue_key", "venue_id", "canonical_name",
        "aliases", "city", "state", "venue_type", "known_opened",
        "known_closed", "venue_date_precision",
    )
    first = rows[0]
    if not all(_field(first, field) for field in (
        "source_program_key", "venue_key", "canonical_name", "city", "state",
    )) or any(
        _field(row, field) != _field(first, field)
        for row in rows[1:] for field in identity_fields
    ):
        raise ValueError("conflicting or incomplete physical venue identity")
    require_distinct_relationships(rows)
    site_aliases = {"HOME": "SOURCE_PROGRAM_HOME", "AWAY": "OPPONENT_HOME", "N": "NEUTRAL"}
    def normalized_site(value):
        value = value.strip().upper()
        return site_aliases.get(value, value)
    site = normalized_site(site_type)
    valid_sites = {"SOURCE_PROGRAM_HOME", "OPPONENT_HOME", "NEUTRAL"}
    if site not in valid_sites and not (site == "UNKNOWN" and physical_only):
        raise ValueError("repeated venue key requires accepted game site")
    if game_date:
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", game_date):
            raise ValueError("invalid accepted exact game date")
        first_day = last_day = dt.date.fromisoformat(game_date)
    else:
        season = _bound_token(season_label, "SEASON")
        if not re.fullmatch(r"\d{4}-\d{4}", season) or int(season[5:]) != int(season[:4]) + 1:
            raise ValueError("repeated venue key requires exact game date or accepted season")
        first_day, last_day = _date_window(season, "SEASON")
    applicable = []
    fully_covered = []
    for row in rows:
        rule = normalized_site(_field(row, "site_rule"))
        start, end = _tenure_bounds(row)
        if is_physical_only_assignment(row):
            precision = _field(row, "relationship_date_precision").upper()
            if (rule != "UNKNOWN" or precision not in {"DAY", "SEASON"}
                    or not start or not end or start != end
                    or not _field(row, "source_basis")):
                raise ValueError("physical-only venue assignment requires UNKNOWN site and documented exact day or season")
        elif rule not in valid_sites or not start or not end or not _field(row, "source_basis"):
            raise ValueError("repeated venue key requires documented, bounded site relationships")
        if rule == site and start[0] <= last_day and first_day <= end[1]:
            applicable.append(row)
            if start[0] <= first_day and last_day <= end[1]:
                fully_covered.append(row)
    if len(applicable) != 1 or len(fully_covered) != 1:
        raise ValueError("accepted game has absent or ambiguous venue relationship")
    return fully_covered[0]


def principal_chronology_report(program_key, rows, *, expected_relationships,
                                require_registered=False):
    """Mechanical readiness against an independently authored relationship list.

    This does not prove historical coverage or source exhaustion. An explicit
    UNKNOWN bound is counted, not filled from games. Applicability and historical
    accounting must be authenticated by the calling lifecycle boundary.
    """
    rows = list(rows)
    expected = [tuple(item) for item in expected_relationships]
    errors = []
    if len(expected) != len(set(expected)):
        errors.append("duplicate declared principal relationship")
    actual, unknown, intervals, uncertain_pairs = [], [], [], []
    by_key, by_id = {}, {}
    for row in rows:
        try:
            projection = project_primary_rows(program_key, [row], strict=True,
                                              require_registered=require_registered)
            if not projection:
                continue
            identity = relationship_identity(row)
            actual.append(identity)
            if not _field(row, "canonical_name") or not _field(row, "source_basis") or not _field(row, "site_rule"):
                raise ValueError("principal facility requires name, source basis and site rule")
            key, venue_id = _field(row, "venue_key"), _field(row, "venue_id")
            if venue_id:
                if by_key.setdefault(key, venue_id) != venue_id or by_id.setdefault(venue_id, key) != key:
                    raise ValueError("conflicting physical venue key/ID")
            start, end = _tenure_bounds(row)
            if not start or not end:
                unknown.append(identity)
            # Only explicitly authorized, nonexclusive relationships are
            # outside the exclusive-tenure comparison. Every primary pair
            # still enters the existing overlap checks.
            if projection[0]["display_role"] not in {"concurrent", "documented"}:
                intervals.append((identity, start, end, row))
        except (ValueError, TypeError) as exc:
            errors.append(f"{_field(row, 'venue_key')}: {exc}")
    if len(actual) != len(set(actual)):
        errors.append("duplicate principal relationship")
    missing = sorted(set(expected) - set(actual))
    extra = sorted(set(actual) - set(expected))
    if missing or extra:
        errors.append("declared principal relationship population differs from projection")
    for i, (a, a_start, a_end, a_row) in enumerate(intervals):
        for b, b_start, b_end, b_row in intervals[i + 1:]:
            if (a_end and b_start and a_end[1] < b_start[0]) or (b_end and a_start and b_end[1] < a_start[0]):
                continue
            if not all((a_start, a_end, b_start, b_end)):
                uncertain_pairs.append((a, b))
                continue  # uncertainty is separately returned, never inferred away
            # A shared coarse calendar-year boundary can describe a handoff,
            # not two simultaneously supported seasons. Same-facility duplicates
            # and exact-day/season overlaps do not receive this exception.
            handoff = (a[1] != b[1] and
                       ((a[4] == b[3] and re.fullmatch(r"\d{4}", a[4]) and a[3] < a[4] < b[4]) or
                        (b[4] == a[3] and re.fullmatch(r"\d{4}", b[4]) and b[3] < b[4] < a[4])))
            if (not handoff
                    and not _accepted_mixed_precision_handoff(program_key, a, b)
                    and not _accepted_interim_overlap(program_key, a_row, b_row)
                    and not _accepted_principal_overlap(program_key, a_row, b_row)):
                errors.append(f"unsupported principal tenure overlap: {a!r} / {b!r}")
    return {"status": "BLOCKED" if errors else "MECHANICALLY_READY",
            "errors": errors, "principal_relationship_count": len(actual),
            "principal_relationships": sorted(actual),
            "missing_relationships": missing, "unexpected_relationships": extra,
            "unknown_bound_relationships": sorted(unknown),
            "unresolved_overlap_pairs": uncertain_pairs,
            "projection": [] if errors else project_primary_rows(program_key, rows, strict=True,
                                                                  require_registered=require_registered)}
