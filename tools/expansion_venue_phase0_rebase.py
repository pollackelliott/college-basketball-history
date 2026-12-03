"""Representation-only physical rebase of frozen expansion relationship rows.

The authenticated partition comes from Stage 1/Integration Freeze. Register
one anchor per new physical building. Never use an anchor's derived game
summary as the summary of any individual institutional relationship.
"""
from stage_research_portfolio import rebase_venues, venue_chronology_conflicts
from venue_geography import normalize_jurisdiction
from onboarding_plan import WorkflowError


def rebase_relationships(school, candidate, partition, anchors, global_venues,
                         global_names, *, existing_school_venues,
                         venue_reconciliation, source_games):
    indexes = partition["physical_anchor_indexes"]
    if len(indexes) != len(anchors):
        raise WorkflowError("relationship anchor population drift")
    original = [dict(row) for row in candidate]
    anchor_inputs = [dict(row) for row in anchors]
    if any(original[index]["venue_key"] != anchor["venue_key"]
           for index, anchor in zip(indexes, anchor_inputs)):
        raise WorkflowError("relationship anchor order drift")
    anchor_keys = {row["venue_key"] for row in anchor_inputs}
    if len(anchor_keys) != len(anchor_inputs):
        raise WorkflowError("duplicate physical registration anchor")
    if any(key not in anchor_keys or item.get("action") not in {
            "REUSE_CURRENT_IDENTITY", "REGISTER_DISTINCT_KEYED_IDENTITY"
    } for key, item in venue_reconciliation.items()):
        raise WorkflowError("relationship rebase requires exact physical-anchor reconciliation")
    # Existing permanent identity selection and collision rules remain in force.
    # Source games are available for foreign jurisdiction evidence, but the
    # virtual anchors are NOT the population for assignment-summary refresh.
    rebased, registry, names, mappings = rebase_venues(
        school, anchor_inputs, global_venues, global_names,
        existing_school_venues=existing_school_venues,
        venue_reconciliation=venue_reconciliation, source_games=source_games,
        refresh_assignment_summaries=False,
    )
    if len(rebased) != len(indexes) or len(mappings) != len(indexes):
        raise WorkflowError("physical registration changed anchor population")
    final_by_key = {}
    final_ids, final_keys = set(), set()
    inherited = original[:partition["inherited_relationship_count"]]
    inherited_keys = {row["venue_key"] for row in inherited}
    inherited_ids = {row["venue_id"] for row in inherited if row.get("venue_id")}
    for index, final, mapping in zip(indexes, rebased, mappings):
        key = original[index]["venue_key"]
        final_id, final_key = final.get("venue_id"), final.get("venue_key")
        if (mapping.get("venue_key") != key or not final_id or not final_key
                or mapping.get("final_venue_id") != final_id
                or mapping.get("final_venue_key") != final_key
                or final_key in inherited_keys or final_id in inherited_ids
                or final_key in final_keys or final_id in final_ids):
            raise WorkflowError("physical registration collided with another relationship anchor")
        final_by_key[key] = final
        final_ids.add(final_id)
        final_keys.add(final_key)
    registered_by_id = {}
    for row in registry:
        if row["venue_id"] in registered_by_id:
            raise WorkflowError("ambiguous global physical identity after rebase")
        registered_by_id[row["venue_id"]] = row
    output = [dict(row) for row in original]
    for item in partition["appended_relationships"]:
        index, key, action = item["index"], item["venue_key"], item["action"]
        row = output[index]
        if row["venue_key"] != key:
            raise WorkflowError("relationship rebase row key drift")
        if action == "ADD_INHERITED_RELATIONSHIP":
            # An inherited addition may not cause a registry or geography rewrite.
            registered = registered_by_id.get(row.get("venue_id"))
            if (not registered or registered["venue_key"] != key
                    or row.get("city", "").strip().casefold() != registered.get("city", "").strip().casefold()
                    or normalize_jurisdiction(row.get("state", "")) != normalize_jurisdiction(registered.get("state", ""))):
                raise WorkflowError("inherited tenure physical identity no longer matches registry")
        else:
            final = final_by_key.get(key)
            if final is None:
                raise WorkflowError("relationship has no rebased physical anchor")
            for field in ("venue_id", "venue_key", "city", "state"):
                if field in row:
                    row[field] = final[field]
            note = row.get("notes", "").strip()
            row["notes"] = note + (" " if note else "") + (
                f"Integration rebase resolved final global venue ID {row['venue_id']}."
            )
            registered = registered_by_id[row["venue_id"]]
        conflicts = venue_chronology_conflicts(original[index], registered)
        if conflicts:
            raise WorkflowError("relationship physical venue chronology conflict: " + "; ".join(conflicts))
    allowed = {"venue_id", "venue_key", "city", "state", "notes"}
    if (output[:len(inherited)] != inherited or any(
            {field for field in before.keys() | after.keys()
             if before.get(field) != after.get(field)} - allowed
            for before, after in zip(original, output))):
        raise WorkflowError("relationship rebase changed historical evidence or assignment summary")
    return output, registry, names, mappings
