#!/usr/bin/env python3
"""Generic physical-venue identity pre-registration guard for expansion.

Use only the newly introduced school venue supports; inherited venue
relationships are immutable accepted authority. A current-global exact key
may be reused only when geography is consistent. A name or historical alias
of a *different* registered key is a conflict/reconciliation question even
when locality agrees: similarity is not historical physical-identity consent.
"""
from __future__ import annotations

from collections import defaultdict
from typing import Any

from stage_research_portfolio import (normalize_name, normalize_jurisdiction,
                                      geography_compatible)
from stage1_venue_reconciliation import (
    explicit_reuse_locality_compatible,
    venue_reconciliation_for_row,
)


class ExpansionVenueConflict(ValueError):
    """Unsettled shared physical-venue identity; registration forbidden."""


def _locality(row: dict[str,str]) -> tuple[str,str]:
    return (
        (row.get("city") or "").strip().casefold(),
        normalize_jurisdiction(row.get("state") or ""),
    )


def _names(row: dict[str,str]) -> set[str]:
    labels=[row.get("canonical_name","")]
    labels.extend(x.strip() for x in (row.get("aliases") or "").split(";"))
    return {n for x in labels if (n:=normalize_name(x))}



def _independently_disjoint_alias_match(
    local: dict[str, str], registered: dict[str, str],
    matching_labels: list[str],
) -> bool:
    """Reject name-only *false* candidates, not unresolved physical identity.

    Only independent source-grounded local venue authority and complete,
    conflicting recorded geography can disqualify a global alias match. Missing
    locality remains ambiguous. Within one jurisdiction, different city names
    alone can refer to a single campus or a mailing/campus distinction (e.g.
    Baltimore/Catonsville), so the stronger requirement is that only the local
    *secondary* label, not its canonical physical name, matches the other
    registered venue's *display name*. Exact-key reuse and explicitly bound
    distinct registrations remain governed by their separate guards.
    """
    lc, ls = _locality(local)
    gc, gs = _locality(registered)
    if not all((lc, ls, gc, gs)):
        return False
    if not (local.get("source_basis") or "").strip() or not (
        local.get("site_rule") or ""
    ).strip():
        return False
    if geography_compatible(local, registered):
        return False
    if ls != gs:
        return True
    return (
        lc != gc
        and normalize_name(local.get("canonical_name", "")) not in matching_labels
        and normalize_name(registered.get("display_name", "")) in matching_labels
    )

def census(
    new_school_venues: list[dict[str,str]],
    global_venues: list[dict[str,str]],
    global_venue_names: list[dict[str,str]],
    venue_reconciliation: dict[str,dict[str,Any]] | None = None,
) -> dict[str,Any]:
    """Return every duplicate/alias/geography conflict, no exception hides rows.

    A precise disagreement is recorded, not arbitrated. A guard with any
    blocker is unsuitable for a live transaction, even if the ordinary
    name/geography auto-rebaser would suggest a new registry ID.
    """
    by_id: dict[str,list[dict[str,str]]] = defaultdict(list)
    by_key: dict[str,list[dict[str,str]]] = defaultdict(list)
    alias_by_name: dict[str,set[str]] = defaultdict(set)
    alias_rows: dict[tuple[str,str],list[dict[str,str]]] = defaultdict(list)
    for row in global_venues:
        vid=row.get("venue_id","").strip()
        key=row.get("venue_key","").strip()
        if vid:
            by_id[vid].append(row)
            alias_by_name[normalize_name(row.get("display_name",""))].add(vid)
        if key:
            by_key[key].append(row)
    for row in global_venue_names:
        label=normalize_name(row.get("venue_name","") or row.get("normalized_name",""))
        vid=row.get("venue_id","").strip()
        if label and vid:
            alias_by_name[label].add(vid)
            alias_rows[(vid,label)].append(row)
    conflicts: list[dict[str,Any]] = []
    classification: list[dict[str,Any]] = []
    seen_keys:set[str]=set()
    venue_reconciliation = venue_reconciliation or {}
    for row_index, local in enumerate(new_school_venues, 1):
        key=local.get("venue_key","").strip()
        labels=_names(local)
        if not key or not labels:
            conflicts.append({"class":"VENUE_NEW_SUPPORT_IDENTITY_INCOMPLETE",
                              "venue_key":key})
            continue
        if key in seen_keys:
            conflicts.append({"class":"VENUE_NEW_SUPPORT_DUPLICATE_KEY",
                              "venue_key":key})
        seen_keys.add(key)
        explicit = venue_reconciliation_for_row(
            venue_reconciliation, local, row_index
        )
        if explicit is not None and explicit.get(
            "action"
        ) == "REGISTER_DISTINCT_KEYED_IDENTITY":
            excluded = set(explicit.get("excluded_global_alias_names") or [])
            incumbent_id = explicit.get("conflicting_global_venue_id")
            incumbent_key = explicit.get("conflicting_global_venue_key")
            incumbent = by_id.get(incumbent_id, [])
            if (
                not key or explicit.get("new_global_venue_key") != key
                or key in by_key or len(incumbent) != 1
                or incumbent[0].get("venue_key") != incumbent_key
                or not excluded
                or normalize_name(local.get("canonical_name", "")) in excluded
            ):
                conflicts.append({
                    "class": "VENUE_EXPLICIT_DISTINCT_REGISTRATION_STALE",
                    "venue_key": key,
                })
                continue
            all_local_names = {
                normalize_name(value)
                for value in [local.get("canonical_name", ""),
                              *(local.get("aliases", "") or "").split(";")]
                if normalize_name(value)
            }
            if not excluded <= all_local_names:
                conflicts.append({
                    "class": "VENUE_EXPLICIT_DISTINCT_ALIAS_SUPPRESSION_NOT_FROZEN",
                    "venue_key": key,
                })
                continue
            unresolved = set()
            cross = explicit.get("cross_city_alias_separation")
            if cross is None:
                for label in all_local_names - excluded:
                    unresolved.update(alias_by_name.get(label, set()))
            else:
                # The upstream hash-bound reconciliation validated the one
                # incumbent. All other candidates retain the ordinary guard.
                for vid in sorted({v for label in all_local_names
                                   for v in alias_by_name.get(label, set())}):
                    matched = sorted(label for label in all_local_names
                                     if vid in alias_by_name.get(label, set()))
                    registered = by_id.get(vid, [])
                    if vid == incumbent_id:
                        if (len(registered) != 1 or set(matched) != excluded
                                or cross.get("expected_registered_name") != registered[0].get("display_name")
                                or cross.get("expected_registered_city") != registered[0].get("city")
                                or cross.get("expected_registered_state") != registered[0].get("state")
                                or _locality(local)[0] == _locality(registered[0])[0]
                                or _locality(local)[1] != _locality(registered[0])[1]):
                            unresolved.add(vid)
                    elif len(registered) != 1 or not _independently_disjoint_alias_match(
                        local, registered[0], matched
                    ):
                        unresolved.add(vid)
                if not excluded or not excluded <= {
                    label for label in all_local_names
                    if incumbent_id in alias_by_name.get(label, set())
                }:
                    unresolved.add(incumbent_id)
            if unresolved:
                conflicts.append({
                    "class": "VENUE_EXPLICIT_DISTINCT_UNRESOLVED_NAME_COLLISION",
                    "venue_key": key,
                    "global_ids": sorted(unresolved),
                })
                continue
            classification.append({
                "venue_key": key,
                "existing_key_reuse_id": "",
                "explicit_reuse_id": "",
                "explicit_distinct_registration": True,
                "conflicting_existing_global_venue_id": incumbent_id,
                "excluded_global_alias_names": sorted(excluded),
                "possible_existing_global_ids": [incumbent_id],
                "registration_safe": True,
            })
            continue
        expected_key_rows=by_key.get(key,[])
        if len(expected_key_rows)>1:
            conflicts.append({"class":"VENUE_GLOBAL_DUPLICATE_KEY",
                              "venue_key":key,
                              "global_ids":sorted({x.get("venue_id","") for x in expected_key_rows})})
        same_key_id=expected_key_rows[0].get("venue_id","") if len(expected_key_rows)==1 else ""
        frozen_exact_reuse=False
        if same_key_id:
            registered=expected_key_rows[0]
            frozen_exact_reuse = (
                local.get("venue_id","").strip() == same_key_id
                and _locality(registered) == _locality(local)
            )
            explicit_same = (
                explicit is not None
                and explicit.get("action") == "REUSE_CURRENT_IDENTITY"
                and explicit.get("global_venue_id") == same_key_id
                and explicit.get("global_venue_key") == key
                and explicit_reuse_locality_compatible(local, registered, explicit)
            )
            if _locality(registered)!=_locality(local) and not explicit_same:
                conflicts.append({
                    "class":"VENUE_EXACT_KEY_LOCALITY_CONFLICT",
                    "venue_key":key,
                    "local_city":local.get("city",""),
                    "local_state":local.get("state",""),
                    "global_venue_id":same_key_id,
                    "registered_city":registered.get("city",""),
                    "registered_state":registered.get("state",""),
                })
        matches=set()
        disjoint_matches: list[str] = []
        for name in labels:
            matches.update(alias_by_name.get(name,set()))
        for vid in sorted(matches):
            registered=by_id.get(vid,[])
            if len(registered)!=1:
                conflicts.append({"class":"VENUE_GLOBAL_IDENTITY_AMBIGUOUS",
                                  "venue_key":key,"global_venue_id":vid})
                continue
            row=registered[0]
            if row.get("venue_key","") == key:
                continue
            # A frozen supplemental row that already carries the exact current
            # global ID, exact key, and matching locality has authenticated the
            # physical identity. Generic same-name aliases on unrelated venues
            # must not override that stronger exact identity binding.
            if frozen_exact_reuse:
                continue
            explicit_reuse = (
                explicit is not None
                and explicit.get("action") == "REUSE_CURRENT_IDENTITY"
                and explicit.get("global_venue_id") == vid
                and explicit.get("global_venue_key") == row.get("venue_key","")
                and explicit_reuse_locality_compatible(local, row, explicit)
            )
            if explicit_reuse:
                continue
            matching_labels=sorted(n for n in labels
                                   if vid in alias_by_name.get(n,set()))
            # A newly supported venue can already have an exact current key
            # and locality after shared-reference consolidation, without a
            # frozen numeric ID. Independently documented, geographically
            # disjoint cross-jurisdiction homonyms do not compete with that
            # exact physical identity. Keep same-jurisdiction, missing-evidence,
            # mismatched-name and conflicting-ID cases fail-closed.
            documented_exact_key_reuse = (
                bool(same_key_id)
                and not local.get("venue_id", "").strip()
                and _locality(expected_key_rows[0]) == _locality(local)
                and normalize_name(expected_key_rows[0].get("display_name", ""))
                == normalize_name(local.get("canonical_name", ""))
                and _locality(local)[1] != _locality(row)[1]
            )
            if (not same_key_id or documented_exact_key_reuse) and _independently_disjoint_alias_match(
                local, row, matching_labels
            ):
                # A remote generic name is not physical identity evidence.
                # Keep it in the audit row, not the blocker population.
                disjoint_matches.append(vid)
                continue
            historical=sorted({x.get("name_type","") for n in matching_labels
                         for x in alias_rows.get((vid,n),[])})
            conflicts.append({
                "class":"VENUE_POTENTIAL_EXISTING_PHYSICAL_IDENTITY",
                "venue_key":key,
                "proposed_name":local.get("canonical_name",""),
                "local_city":local.get("city",""),
                "local_state":local.get("state",""),
                "global_venue_id":vid,
                "registered_key":row.get("venue_key",""),
                "registered_name":row.get("display_name",""),
                "registered_city":row.get("city",""),
                "registered_state":row.get("state",""),
                "matching_normalized_names":matching_labels,
                "registered_alias_types":historical,
                "locality_agrees":_locality(local)==_locality(row),
            })
        classification.append({
            "venue_key":key,
            "existing_key_reuse_id":same_key_id,
            "explicit_reuse_id":(
                explicit.get("global_venue_id","")
                if explicit is not None
                and explicit.get("action") == "REUSE_CURRENT_IDENTITY"
                else ""
            ),
            "possible_existing_global_ids":sorted(matches - set(disjoint_matches)),
            "disjoint_alias_global_ids":sorted(disjoint_matches),
            "registration_safe":not any(x.get("venue_key")==key for x in conflicts),
        })
    return {"schema_version":1,
            "status":"BLOCKED_VENUE_IDENTITY_RECONCILIATION" if conflicts else "PASS",
            "new_support_count":len(new_school_venues),
            "blocker_count":len(conflicts),
            "blockers":conflicts,
            "rows":classification}


def require_clean(census_result: dict[str,Any]) -> dict[str,Any]:
    if census_result.get("status")!="PASS" or census_result.get("blocker_count")!=0:
        raise ExpansionVenueConflict(
            "VENUE_IDENTITY_RECONCILIATION_REQUIRED:"
            + ",".join(sorted({r["venue_key"] for r in census_result["blockers"]}))
        )
    return census_result
