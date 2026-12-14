"""Versioned expansion venue relationship materialization, with no registry writes.

Physical identity and institutional tenure are different. The existing CSV
support schema is retained; the exact inherited-row hash identifies a tenure
or, for ADD_INHERITED_RELATIONSHIP, its physical anchor.
"""
from __future__ import annotations

import json
from collections import Counter, defaultdict

from home_chronology_contract import (
    _tenure_bounds, bind_inherited_relationship, relationship_identity,
    relationship_row_sha256,
)

CONTRACT = "VENUE_RELATIONSHIP_SUPPORT_V1"
ACTIONS = ("NEW_SUPPLEMENTAL", "REUSE_INHERITED", "EXTEND_INHERITED",
           "ADD_INHERITED_RELATIONSHIP", "ADD_SUPPLEMENTAL_RELATIONSHIP")


# Exact owner-approved Boise State expansion chronology (checkpoint 0072).
# The original inherited row, accepted supplemental package and exact support
# input are preserved in Stage 7 recovery checkpoint 0098. Only this pair
# normalizes an already-accepted principal home relationship while extending
# its earlier bound; it is not general authority to change a relationship role.
_BOISE_REVIEWED_ROLE_PAIR = (
    "1e7b05cb1dd762a689566cf72c7fa51d33c4c931c7183410eb713cf1235f7430",
    "60d5d0bec109a5fe16978d5c83971afa9118591cb9daf98cd2724a330e3de621",
)


def _reviewed_role_normalization(school_key, original, candidate):
    return (
        school_key == "boise-state"
        and original.get("source_program_key") == candidate.get("source_program_key") == school_key
        and original.get("venue_key") == candidate.get("venue_key") == "bronco-gym"
        and original.get("venue_id") == candidate.get("venue_id") == "VEN-000974"
        and original.get("relationship_type") == "source_program_home"
        and candidate.get("relationship_type") == "PRIMARY_HOME"
        and original.get("relationship_start") == "1970-12-01"
        and candidate.get("relationship_start") == "1956-01-13"
        and original.get("relationship_end") == candidate.get("relationship_end") == "1982-02-27"
        and original.get("relationship_date_precision") == candidate.get("relationship_date_precision") == "EXACT"
        and (relationship_row_sha256(original), relationship_row_sha256(candidate))
            == _BOISE_REVIEWED_ROLE_PAIR
    )


def materialize_venue_relationships(inherited, fields, support, extensions, school_key):
    """Append new tenures, replace only exact extensions, retain all other rows.

    NEW_SUPPLEMENTAL is one new school-local physical anchor, not permission to
    register a new global building. The existing global collision guard remains
    responsible for determining registered reuse versus actual registration.
    """
    result = [dict(row) for row in inherited]
    by_key = defaultdict(list)
    for index, row in enumerate(inherited):
        by_key[row.get("venue_key", "").strip()].append(index)
    parsed, seen_support, new_anchors = [], set(), {}
    physical_fields = set(fields) - set(extensions) - {"index"}
    for item in support:
        action, key = item["support_action"].strip(), item["venue_key"].strip()
        support_id = item["support_id"].strip()
        digest = item["baseline_row_sha256"].strip()
        changes = [v.strip() for v in item["changed_fields"].split(";") if v.strip()]
        candidate = json.loads(item["candidate_row_json"])
        if (not support_id or support_id in seen_support or action not in ACTIONS
                or not key or not item["evidence_basis"].strip()
                or not isinstance(candidate, dict) or set(candidate) != set(fields)
                or any(not isinstance(v, str) for v in candidate.values())
                or candidate["source_program_key"].strip() != school_key
                or candidate["venue_key"].strip() != key or len(changes) != len(set(changes))):
            raise ValueError("invalid venue relationship support row")
        seen_support.add(support_id)
        if action == "NEW_SUPPLEMENTAL":
            if key in by_key or key in new_anchors or digest or changes:
                raise ValueError("new physical support collides with existing anchor")
            new_anchors[key] = candidate
        parsed.append((item, action, key, digest, set(changes), candidate))

    touched, appended, counts, provenance = set(), [], Counter(), []
    for item, action, key, digest, changes, candidate in parsed:
        identity = relationship_identity(candidate)
        original = None
        if action in {"REUSE_INHERITED", "EXTEND_INHERITED", "ADD_INHERITED_RELATIONSHIP"}:
            original = bind_inherited_relationship(inherited, school_key=school_key,
                venue_key=key, predecessor_sha256=digest)
        elif action == "ADD_SUPPLEMENTAL_RELATIONSHIP":
            original = new_anchors.get(key)
            if original is None or key in by_key or digest:
                raise ValueError("additional supplemental tenure requires unique new physical anchor")
        if original is not None and any(candidate[f] != original[f] for f in physical_fields):
            raise ValueError("venue relationship changes physical identity")
        if action in {"REUSE_INHERITED", "EXTEND_INHERITED"}:
            index = next(i for i in by_key[key] if inherited[i] is original)
            if index in touched:
                raise ValueError("inherited relationship targeted more than once")
            touched.add(index)
            diff = {f for f in fields if original[f] != candidate[f]}
            if action == "REUSE_INHERITED":
                if diff or changes:
                    raise ValueError("reuse must preserve exact inherited relationship")
            else:
                if not diff or diff != changes or diff - set(extensions):
                    raise ValueError("forbidden or contradictory relationship extension")
                if any(original.get(f, "") not in candidate.get(f, "") for f in ("source_basis", "notes")):
                    raise ValueError("extension discards accepted evidence")
                chronology_fields = {"relationship_start", "relationship_end", "relationship_date_precision", "relationship_type"}
                if diff & chronology_fields:
                    if (original["relationship_type"] != candidate["relationship_type"]
                            and not _reviewed_role_normalization(school_key, original, candidate)):
                        raise ValueError("extension changes accepted relationship classification")
                    before_start, before_end = _tenure_bounds(original)
                    after_start, after_end = _tenure_bounds(candidate)
                    if ((before_start and (not after_start or after_start[0] > before_start[0]))
                            or (before_end and (not after_end or after_end[1] < before_end[1]))):
                        raise ValueError("extension contracts accepted tenure")
                result[index] = candidate
        else:
            if action != "NEW_SUPPLEMENTAL":
                if (changes or not candidate.get("source_basis", "").strip()
                        or not candidate.get("site_rule", "").strip()):
                    raise ValueError("new tenure requires independent evidence and no changed fields")
                start, end = _tenure_bounds(candidate)
                if not start or not end:
                    raise ValueError("additional tenure must have supported interval bounds")
            appended.append(candidate)
        counts[action] += 1
        provenance.append({"support_id": item["support_id"], "action": action,
            "identity": json.dumps(identity, ensure_ascii=False, separators=(",", ":")),
            "venue_key": key, "baseline_row_sha256": digest,
            "candidate_sha256": relationship_row_sha256(candidate)})

    result.extend(appended)
    affected = {key for _, _, key, _, _, _ in parsed}
    identities = set()
    physical_ids = defaultdict(set)
    for row in result:
        key, vid = row.get("venue_key", "").strip(), row.get("venue_id", "").strip()
        if vid:
            physical_ids[vid].add(key)
        if key not in affected:
            continue
        identity = relationship_identity(row)[:-1]
        if identity in identities:
            raise ValueError("duplicate institutional relationship")
        identities.add(identity)
    if any(len(keys) > 1 and keys & affected for keys in physical_ids.values()):
        raise ValueError("global venue ID collides with different physical key")
    for key in affected:
        group = [r for r in result if r.get("venue_key", "").strip() == key]
        if len({tuple(r[f] for f in sorted(physical_fields)) for r in group}) != 1:
            raise ValueError("ambiguous physical identity across relationship rows")
    return result, {action: counts[action] for action in ACTIONS}, provenance
