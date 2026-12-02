"""Exact relationship/physical-anchor partition for expansion Phase 0.

The caller must authenticate the Stage 1 report and candidate package. This
module checks row preservation and distinguishes appended tenure rows from
physical anchors; it does not allocate IDs or authorize global changes.
"""
from collections import Counter
import hashlib
import json

CONTRACT = "VENUE_RELATIONSHIP_SUPPORT_V1"
ACTIONS = ("NEW_SUPPLEMENTAL", "REUSE_INHERITED", "EXTEND_INHERITED",
           "ADD_INHERITED_RELATIONSHIP", "ADD_SUPPLEMENTAL_RELATIONSHIP")
APPEND = {"NEW_SUPPLEMENTAL", "ADD_INHERITED_RELATIONSHIP", "ADD_SUPPLEMENTAL_RELATIONSHIP"}


def row_hash(row):
    return hashlib.sha256((json.dumps(dict(row), ensure_ascii=False, sort_keys=True,
                                      separators=(",", ":")) + "\n").encode()).hexdigest()


def partition_relationships(inherited, candidate, provenance, counts):
    """Return exact indexes for each operation; refuse unproven row changes.

    Preserve original order and bind additions/extensions to their actual
    canonical row digest. A physical registration candidate is an anchor,
    not every appended row. Legacy callers retain their original partition.
    """
    if set(counts) != set(ACTIONS) or any(type(n) is not int or n < 0 for n in counts.values()):
        raise ValueError("invalid relationship action counts")
    if len(candidate) < len(inherited):
        raise ValueError("inherited relationship removed")
    by_hash = {}
    for i, row in enumerate(inherited):
        by_hash.setdefault(row_hash(row), []).append(i)
    inherited_keys = {r["venue_key"] for r in inherited}
    touched, support_ids, anchors = set(), set(), {}
    additions, observed = [], Counter()
    next_index = len(inherited)
    for proof in provenance:
        action = proof["action"]
        sid = proof["support_id"]
        key = proof["venue_key"]
        predecessor = proof["baseline_row_sha256"]
        if action not in ACTIONS or not sid or sid in support_ids or not key:
            raise ValueError("invalid relationship provenance")
        support_ids.add(sid)
        observed[action] += 1
        if action in {"REUSE_INHERITED", "EXTEND_INHERITED", "ADD_INHERITED_RELATIONSHIP"}:
            matches = by_hash.get(predecessor, [])
            if len(matches) != 1 or inherited[matches[0]]["venue_key"] != key:
                raise ValueError("inherited relationship predecessor absent or ambiguous")
            old_index = matches[0]
        elif predecessor:
            raise ValueError("unexpected inherited predecessor hash")
        if action in APPEND:
            index = next_index
            next_index += 1
            if index >= len(candidate):
                raise ValueError("missing appended relationship")
            if action == "NEW_SUPPLEMENTAL":
                if key in inherited_keys or key in anchors:
                    raise ValueError("duplicate physical anchor")
                anchors[key] = index
            elif action == "ADD_INHERITED_RELATIONSHIP" and candidate[index].get("venue_id") != inherited[old_index].get("venue_id"):
                raise ValueError("inherited addition changed physical ID")
            additions.append({"index": index, "action": action, "venue_key": key})
        else:
            index = old_index
            if index in touched:
                raise ValueError("inherited relationship targeted twice")
            touched.add(index)
            if action == "REUSE_INHERITED" and candidate[index] != inherited[index]:
                raise ValueError("inherited reuse changed row")
        if candidate[index]["venue_key"] != key or row_hash(candidate[index]) != proof["candidate_sha256"]:
            raise ValueError("candidate relationship hash or key mismatch")
    if next_index != len(candidate) or any(observed[a] != counts[a] for a in ACTIONS):
        raise ValueError("relationship population mismatch")
    if any(candidate[i] != r for i, r in enumerate(inherited) if i not in touched):
        raise ValueError("unproven inherited relationship change")
    for item in additions:
        if item["action"] == "ADD_SUPPLEMENTAL_RELATIONSHIP":
            anchor = anchors.get(item["venue_key"])
            if anchor is None or candidate[item["index"]].get("venue_id") != candidate[anchor].get("venue_id"):
                raise ValueError("additional supplemental tenure lacks matching physical anchor")
    return {"physical_anchor_indexes": sorted(anchors.values()),
            "appended_relationships": additions,
            "inherited_relationship_count": len(inherited),
            "appended_relationship_count": len(additions),
            "physical_anchor_count": len(anchors)}


def registration_anchor_rows(candidate, partition):
    """One virtual census row per new physical facility, with all its aliases.

    The anchor is a copy; independent tenure rows and their evidence are not
    rewritten. The union makes later-name collision checks at least as strict
    as those on the first tenure alone.
    """
    result = []
    for index in partition["physical_anchor_indexes"]:
        anchor = dict(candidate[index])
        aliases = [v.strip() for v in anchor.get("aliases", "").split(";") if v.strip()]
        for item in partition["appended_relationships"]:
            if item["venue_key"] != anchor["venue_key"] or item["index"] == index:
                continue
            row = candidate[item["index"]]
            for alias in row.get("aliases", "").split(";"):
                alias = alias.strip()
                if alias and alias not in aliases:
                    aliases.append(alias)
        if "aliases" in anchor or aliases:
            anchor["aliases"] = ";".join(aliases)
        result.append(anchor)
    return result


def global_census_support_rows(support, registered):
    """Preserve inherited reuse checks; count each new anchor only once.

    Additional tenure of a newly introduced physical facility does not count
    as another registration. An inherited relationship may never fall through
    into a new-global-registration classification if its identity is missing.
    Only call after exact relationship materialization has been validated.
    """
    keys = {r.get("venue_key", "").strip() for r in registered}
    result = []
    for item in support:
        action = item["support_action"].strip()
        if action not in ACTIONS:
            raise ValueError("unknown venue relationship support action")
        if action == "ADD_SUPPLEMENTAL_RELATIONSHIP":
            continue
        if action != "NEW_SUPPLEMENTAL" and item["venue_key"].strip() not in keys:
            raise ValueError("inherited physical venue missing from current registry")
        result.append(item)
    return result
