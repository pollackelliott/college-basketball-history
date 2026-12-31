"""Bind immutable Research chronology to authenticated Phase 0 identity mappings.

The caller owns archive and transaction authentication. This helper performs
no registration, historical adjudication, or publication activation. It never
rewrites the independently authored source-notes declaration.
"""
from __future__ import annotations

import copy
import csv
import hashlib
import io
import json
import re

from home_chronology_accounting import accounting_report, read_accounting_block
from home_chronology_contract import relationship_identity, project_primary_rows

KIND = "HOME_CHRONOLOGY_PHASE0_IDENTITY_PROOF_V1"


def _sha(data):
    return hashlib.sha256(data).hexdigest()


def _json_sha(value):
    return _sha((json.dumps(value, ensure_ascii=False, sort_keys=True,
                            separators=(",", ":")) + "\n").encode("utf-8"))


def _rows(data):
    return list(csv.DictReader(io.StringIO(data.decode("utf-8-sig"), newline="")))


def _principal_by_identity(school, rows, *, registered):
    result = {}
    for row in rows:
        if not project_primary_rows(school, [row], strict=True, require_registered=registered):
            continue
        identity = relationship_identity(row)
        if identity in result:
            raise ValueError("duplicate principal relationship in Phase 0 proof")
        result[identity] = row
    return result


def _preserved_ledger_keys(row):
    """Recognize only the explicit ledger-key declaration, never names."""
    match = re.match(r"Preserved ledger venue keys: ([a-z0-9-]+(?:; [a-z0-9-]+)*)\. ",
                     row.get("notes", ""))
    if not match:
        return set()
    keys = match.group(1).split("; ")
    if len(keys) != len(set(keys)):
        raise ValueError("duplicate preserved ledger key")
    return set(keys)


def _card_bindings(model, principal, candidates, rows, registry_rows, *, staged):
    """Authenticate the entire approved card, without extending principal chronology.

    Candidates come only from Phase 0 venue mappings (or exact inherited
    identities); the staged verifier checks their registered IDs and ledger.
    Additional facilities must be explicitly approved concurrent relationships.
    """
    fields = {"research_venue_key", "research_venue_id", "final_venue_key", "final_venue_id"}
    items = []
    for item in candidates:
        if not isinstance(item, dict) or set(item) not in (fields, fields | {"approved_card_research_key"}):
            raise ValueError("invalid approved card physical binding schema")
        if any(not isinstance(v, str) for v in item.values()):
            raise ValueError("invalid approved card physical binding value")
        clean = {k: item[k] for k in fields}
        if clean not in items:
            items.append(clean)
    key_field = "final_venue_key" if staged else "research_venue_key"
    id_field = "final_venue_id" if staged else "research_venue_id"
    result = []
    for card_row in model["rows"]:
        source = card_row["venue_id"]
        direct = [item for item in items if source in
                  (item["research_venue_key"], item["research_venue_id"])]
        if direct:
            matches = direct
        else:
            if not re.fullmatch(r"[a-z0-9-]+", source):
                raise ValueError("invalid preserved approved card key: " + source)
            if any(source == r.get("venue_key", "").strip() for r in registry_rows + rows):
                raise ValueError("approved card key collides with physical identity: " + source)
            declared = [r for r in rows if source in _preserved_ledger_keys(r)]
            matches = [item for item in items if declared and all(
                r.get("venue_key", "").strip() == item[key_field]
                and r.get("venue_id", "").strip() == item[id_field]
                and item["research_venue_key"] in _preserved_ledger_keys(r)
                for r in declared)]
        if len(matches) != 1:
            raise ValueError("approved arena physical identity not uniquely rebound: " + source)
        item = dict(matches[0])
        key, vid = item["final_venue_key"], item["final_venue_id"]
        if not key or not vid or [r["venue_id"].strip() for r in registry_rows
                if r["venue_key"].strip() == key] != [vid] or [
                r["venue_key"].strip() for r in registry_rows
                if r["venue_id"].strip() == vid] != [key]:
            raise ValueError("approved card physical binding registry mismatch")
        matched_rows = [r for r in rows if r.get("venue_key", "").strip() == item[key_field]
                        and r.get("venue_id", "").strip() == item[id_field]]
        is_principal = item in principal
        if is_principal:
            relevant = [r for r in matched_rows if project_primary_rows(
                r["source_program_key"], [r], strict=True, require_registered=staged)]
        else:
            # An independently approved concurrent card facility is not a
            # principal tenure. Require its explicit preserved role/range.
            if card_row["role"] != "concurrent":
                raise ValueError("unaccounted approved card physical identity: " + source)
            relevant = [r for r in matched_rows if r.get("relationship_type") == "SECONDARY_HOME"]
            marker = "Approved card relationship: concurrent; " + card_row["years"] + "."
            if not relevant or any(marker not in r.get("notes", "") for r in relevant):
                raise ValueError("unaccounted concurrent approved card relationship: " + source)
            ranges = []
            for r in relevant:
                start, end = r["relationship_start"], r["relationship_end"]
                if r["relationship_date_precision"] != "YEAR":
                    raise ValueError("unsupported concurrent approved card precision")
                ranges.append(start + "–" + ("Present" if end.lower() == "present" else
                                             "Unknown" if end.lower() == "unknown" else end))
            if "; ".join(sorted(ranges)) != card_row["years"]:
                raise ValueError("concurrent approved card dates differ from ledger")
        if not relevant:
            raise ValueError("approved card physical identity lacks ledger relationship")
        if not direct:
            if any(source not in _preserved_ledger_keys(r)
                   or item["research_venue_key"] not in _preserved_ledger_keys(r)
                   for r in relevant):
                raise ValueError("inconsistent preserved approved card key: " + source)
            item["approved_card_research_key"] = source
        result.append(item)
    if len({b["final_venue_id"] for b in result}) != len(result):
        raise ValueError("approved card collapses distinct physical identities")
    if not all(any({k: b[k] for k in fields} == item for b in result) for item in principal):
        raise ValueError("approved card omits sealed principal physical identity")
    return result


def build_identity_proof(*, school_key, research_base_sha, source_notes_bytes,
                         frozen_venues_bytes, staged_venues_bytes, registry_rows,
                         venue_mappings):
    """Resolve declared identities only through exact authenticated rebase outputs.

    Ordinary rebase may emit repeated mappings for several tenures. Expansion
    emits only physical anchors; inherited rows may remain exact and unmapped.
    Validate all declared relationships before and after the representation
    transition, including the zero-game and zero-relationship cases.
    """
    original = read_accounting_block(source_notes_bytes.decode("utf-8-sig"))
    if original is None:
        return None
    if not research_base_sha:
        raise ValueError("authenticated chronology Research base required")
    frozen = _rows(frozen_venues_bytes)
    staged = _rows(staged_venues_bytes)
    report = accounting_report(original, frozen, school_key=school_key,
                               research_base_sha=research_base_sha, required=True)
    if report["status"] != "MECHANICALLY_READY":
        raise ValueError("frozen chronology blocked: " + "; ".join(report["errors"]))
    before = _principal_by_identity(school_key, frozen, registered=False)
    after = _principal_by_identity(school_key, staged, registered=True)
    mappings = {}
    for mapping in venue_mappings:
        key = mapping["venue_key"].strip()
        target = (mapping["research_venue_id"].strip(), mapping["final_venue_key"].strip(),
                  mapping["final_venue_id"].strip())
        if key and target[1] and target[2]:
            mappings.setdefault(key, set()).add(target)
    registered = {}
    ids = {}
    for row in registry_rows:
        key, vid = row["venue_key"].strip(), row["venue_id"].strip()
        registered.setdefault(key, []).append(vid)
        ids.setdefault(vid, []).append(key)
    resolved = copy.deepcopy(original)
    bindings, final_to_original = {}, {}
    used = set()
    for record in resolved["principal_relationships"]:
        identity = tuple(record["identity"])
        row = before[identity]
        key, old_id = identity[1], row["venue_id"].strip()
        candidates = mappings.get(key, set())
        if candidates:
            if len(candidates) != 1:
                raise ValueError("ambiguous principal physical-key rebase: " + key)
            research_id, final_key, final_id = next(iter(candidates))
            if old_id != research_id:
                raise ValueError("principal rebase research ID mismatch: " + key)
        else:
            # Only an exact, already registered inherited identity may have no
            # mapping. Never select a final building by name or geography.
            final_key, final_id = key, old_id
        if not final_id or registered.get(final_key) != [final_id] or ids.get(final_id) != [final_key]:
            raise ValueError("principal rebase lacks exact registered physical identity: " + key)
        if final_to_original.setdefault(final_key, key) != key:
            raise ValueError("principal rebase collapses distinct physical keys")
        target_identity = (identity[0], final_key, *identity[2:])
        if target_identity in used or target_identity not in after or after[target_identity]["venue_id"].strip() != final_id:
            raise ValueError("principal relationship not preserved by identity rebase: " + key)
        used.add(target_identity)
        if any(row.get(field, "") != after[target_identity].get(field, "") for field in
               ("canonical_name", "source_basis", "site_rule", "relationship_type", "relationship_start",
                "relationship_end", "relationship_date_precision")):
            raise ValueError("principal historical evidence changed during identity rebase: " + key)
        binding = {"research_venue_key": key, "research_venue_id": old_id,
                   "final_venue_key": final_key, "final_venue_id": final_id}
        if bindings.setdefault(key, binding) != binding:
            raise ValueError("inconsistent principal physical mapping across tenures")
        record["identity"] = list(target_identity)
    if used != set(after):
        raise ValueError("unaccounted staged principal relationship")
    from home_arena_presentation import read_card_authority, validate_card_authority, rebase_approved_model
    card = read_card_authority(source_notes_bytes.decode("utf-8-sig"), school_key)
    card_bindings = None
    if card is not None:
        model = validate_card_authority(card, school_key)
        principal = list(bindings.values())
        # Preserve the legacy proof shape whenever exact direct principal
        # bindings already reproduce the approved card.
        try:
            rebase_approved_model(model, principal)
        except ValueError:
            candidates = list(principal)
            for key, options in mappings.items():
                if len(options) != 1:
                    continue
                old_id, final_key, final_id = next(iter(options))
                candidates.append(dict(research_venue_key=key, research_venue_id=old_id,
                                       final_venue_key=final_key, final_venue_id=final_id))
            card_bindings = _card_bindings(model, principal, candidates, frozen, registry_rows, staged=False)
            if card_bindings != _card_bindings(model, principal, card_bindings, staged, registry_rows, staged=True):
                raise ValueError("preserved approved card key changed during rebase")
            # Preserve exact concurrent historical fields across the rebase.
            for item in card_bindings:
                if any(item["research_venue_key"] == p["research_venue_key"] for p in principal):
                    continue
                fields = ("canonical_name", "relationship_type", "relationship_start", "relationship_end",
                          "relationship_date_precision", "site_rule", "source_basis")
                before_rows = sorted(tuple(r.get(f, "") for f in fields) for r in frozen
                    if r["venue_key"] == item["research_venue_key"] and r["relationship_type"] == "SECONDARY_HOME")
                after_rows = sorted(tuple(r.get(f, "") for f in fields) for r in staged
                    if r["venue_key"] == item["final_venue_key"] and r["relationship_type"] == "SECONDARY_HOME")
                if before_rows != after_rows:
                    raise ValueError("concurrent approved card historical evidence changed")
            rebase_approved_model(model, card_bindings)
    final = accounting_report(resolved, staged, school_key=school_key,
                              research_base_sha=research_base_sha, required=True, require_registered=True)
    if final["status"] != "MECHANICALLY_READY":
        raise ValueError("staged chronology blocked: " + "; ".join(final["errors"]))
    return {"kind": KIND, "school_key": school_key, "research_base_sha": research_base_sha,
            "source_notes_sha256": _sha(source_notes_bytes),
            "original_accounting_sha256": _json_sha(original),
            "frozen_venues_sha256": _sha(frozen_venues_bytes),
            "staged_venues_sha256": _sha(staged_venues_bytes),
            "physical_bindings": [bindings[key] for key in sorted(bindings)],
            "resolved_accounting": resolved,
            **({"card_physical_bindings": card_bindings} if card_bindings is not None else {})}


def verify_staged_identity_proof(proof, *, school_key, research_base_sha,
                                 source_notes_bytes, staged_venues_bytes, registry_rows):
    """Verify proof already authenticated by its containing transaction/manifest.

    The exact Phase 0 member hashes are checked here. The original archive
    and frozen venue hash must be authenticated by the outer lifecycle caller;
    this function is not an alternative to fresh Phase 0 replay.
    """
    fields = {
            "kind", "school_key", "research_base_sha", "source_notes_sha256",
            "original_accounting_sha256", "frozen_venues_sha256", "staged_venues_sha256",
            "physical_bindings", "resolved_accounting"}
    if not isinstance(proof, dict) or set(proof) not in (fields, fields | {"card_physical_bindings"}):
        raise ValueError("invalid chronology identity proof schema")
    import re
    if (proof["kind"] != KIND or proof["school_key"] != school_key
            or not research_base_sha or proof["research_base_sha"] != research_base_sha
            or any(not isinstance(proof[field], str) or not re.fullmatch(r"[0-9a-f]{64}", proof[field])
                   for field in ("frozen_venues_sha256", "staged_venues_sha256", "original_accounting_sha256", "source_notes_sha256"))
            or proof["source_notes_sha256"] != _sha(source_notes_bytes)
            or proof["staged_venues_sha256"] != _sha(staged_venues_bytes)):
        raise ValueError("chronology identity proof authority or member hash mismatch")
    original = read_accounting_block(source_notes_bytes.decode("utf-8-sig"))
    if original is None or _json_sha(original) != proof["original_accounting_sha256"]:
        raise ValueError("original chronology declaration mismatch")
    from home_chronology_accounting import validate_accounting
    identities = validate_accounting(original, school_key=school_key, research_base_sha=research_base_sha)
    bindings = proof["physical_bindings"]
    if not isinstance(bindings, list):
        raise ValueError("invalid chronology physical binding population")
    mapping = {}
    used_ids, used_keys = set(), set()
    for item in bindings:
        if (not isinstance(item, dict) or set(item) != {"research_venue_key", "research_venue_id", "final_venue_key", "final_venue_id"}
                or any(not isinstance(v, str) for v in item.values())):
            raise ValueError("invalid chronology physical binding")
        key, target, vid = (item[k] for k in ("research_venue_key", "final_venue_key", "final_venue_id"))
        if not key or not target or not vid or key in mapping or target in used_keys or vid in used_ids:
            raise ValueError("ambiguous chronology physical binding")
        if ([r["venue_id"].strip() for r in registry_rows if r["venue_key"].strip() == target] != [vid]
                or [r["venue_key"].strip() for r in registry_rows if r["venue_id"].strip() == vid] != [target]):
            raise ValueError("chronology physical binding registry mismatch")
        mapping[key] = item
        used_keys.add(target)
        used_ids.add(vid)
    if set(mapping) != {identity[1] for identity in identities}:
        raise ValueError("chronology physical binding population mismatch")
    resolved = copy.deepcopy(original)
    staged = _rows(staged_venues_bytes)
    actual = _principal_by_identity(school_key, staged, registered=True)
    if "card_physical_bindings" in proof:
        from home_arena_presentation import read_card_authority, validate_card_authority, rebase_approved_model
        card = read_card_authority(source_notes_bytes.decode("utf-8-sig"), school_key)
        if card is None or not isinstance(proof["card_physical_bindings"], list):
            raise ValueError("preserved approved card key lacks card authority")
        model = validate_card_authority(card, school_key)
        card_bindings = proof["card_physical_bindings"]
        if card_bindings != _card_bindings(model, bindings, card_bindings, staged, registry_rows, staged=True):
            raise ValueError("preserved approved card key proof mismatch")
        rebase_approved_model(model, card_bindings)
    for record in resolved["principal_relationships"]:
        identity = record["identity"]
        item = mapping[identity[1]]
        identity[1] = item["final_venue_key"]
        if tuple(identity) not in actual or actual[tuple(identity)]["venue_id"].strip() != item["final_venue_id"]:
            raise ValueError("chronology staged relationship identity mismatch")
    if resolved != proof["resolved_accounting"]:
        raise ValueError("resolved chronology declaration drift")
    final = accounting_report(resolved, staged, school_key=school_key,
                              research_base_sha=research_base_sha, required=True, require_registered=True)
    if final["status"] != "MECHANICALLY_READY":
        raise ValueError("staged chronology blocked: " + "; ".join(final["errors"]))
    return resolved


SEALED_FIELD = "principal_chronology_publication_authority"
PROOF_FIELD = "principal_chronology_identity_proof"


PREVIEW_NAME = "phase0-preview.json"


def validate_expansion_preview_binding(freeze_bytes, preview_bytes, *, school_key):
    """Check the revised preview envelope; outer caller authenticates archived bytes."""
    from expansion_venue_phase0_contract import CONTRACT, verify_relationship_preview_counts
    freeze = json.loads(freeze_bytes)
    preview = json.loads(preview_bytes)
    if (not isinstance(freeze, dict) or not isinstance(preview, dict)
            or freeze.get("kind") != "ALL_HISTORY_EXPANSION_INTEGRATION_FREEZE"
            or freeze.get("venue_relationship_contract") != CONTRACT
            or freeze.get("school_key") != school_key
            or freeze.get("status") != "INTEGRATION_FROZEN"
            or preview.get("kind") != "ALL_HISTORY_EXPANSION_PHASE0_DISPOSABLE_PREVIEW"
            or preview.get("status") != "DISPOSABLE_ONLY_NOT_PUBLISHED"
            or preview.get("school_key") != school_key
            or preview.get("integration_freeze_sha256") != _sha(freeze_bytes)
            or preview.get("protected_main_sha") != freeze.get("protected_main_sha")
            or preview.get("research_base_sha") != freeze.get("research_base_sha")
            or any(preview.get(field) is not False for field in
                   ("authorized_live_mutation", "branch_published", "lock_acquired"))):
        raise ValueError("expansion chronology preview authority mismatch")
    if verify_relationship_preview_counts(freeze, preview) is None:
        raise ValueError("revised expansion chronology partition absent")
    proof = preview.get(PROOF_FIELD)
    frozen = freeze.get("candidate_member_sha256") or {}
    staged = preview.get("six_file_preview_sha256") or {}
    if (not isinstance(proof, dict) or proof.get("kind") != KIND
            or proof.get("school_key") != school_key
            or proof.get("research_base_sha") != freeze.get("research_base_sha")
            or not frozen.get("venues.csv") or proof.get("frozen_venues_sha256") != frozen["venues.csv"]
            or not frozen.get("source-notes.md") or proof.get("source_notes_sha256") != frozen["source-notes.md"]
            or proof.get("source_notes_sha256") != staged.get("source-notes.md")
            or not staged.get("venues.csv") or proof.get("staged_venues_sha256") != staged["venues.csv"]):
        raise ValueError("expansion chronology preview proof/member binding mismatch")
    return proof


def expansion_seal_authority(repo, school_key, freeze_bytes, preview_bytes):
    """Consume the already authenticated exact preview in a staged worktree."""
    proof = validate_expansion_preview_binding(freeze_bytes, preview_bytes, school_key=school_key)
    freeze = json.loads(freeze_bytes)
    school = repo / "schools" / school_key
    verify_staged_identity_proof(proof, school_key=school_key,
        research_base_sha=freeze["research_base_sha"],
        source_notes_bytes=(school / "source-notes.md").read_bytes(),
        staged_venues_bytes=(school / "venues.csv").read_bytes(),
        registry_rows=_rows((repo / "data/reference/venues.csv").read_bytes()))
    research_hash = freeze.get("research_freeze_zip_sha256")
    if not isinstance(research_hash, str) or not re.fullmatch(r"[0-9a-f]{64}", research_hash):
        raise ValueError("expansion chronology original Research archive binding absent")
    return {"kind": "HOME_CHRONOLOGY_SEALED_AUTHORITY_V1", "workflow": "ALL_HISTORY_EXPANSION",
            "integration_freeze_sha256": _sha(freeze_bytes), "research_zip_sha256": research_hash,
            "phase0_preview_sha256": _sha(preview_bytes), "identity_proof": copy.deepcopy(proof)}


SCOPE_SUCCESSOR_WORKFLOW = "PRE_PUBLICATION_SCOPE_SUPERSESSION"


def validate_scope_successor_freeze(manifest, school_key):
    """Recognize the exact ordinary Phase 0 scope-successor envelope.

    This checks internal bindings in already authenticated Freeze bytes; it
    cannot authenticate an archive or grant a supersession. The remote
    transaction owns spec/Freeze/predecessor authentication and fresh replay.
    Both the chronology seal and disposable copy must consume the same
    augmented manifest, never strip its workflow marker or invent authority.
    """
    app = manifest.get("principal_chronology_applicability")
    marked = manifest.get("workflow_kind") == SCOPE_SUCCESSOR_WORKFLOW
    if not marked:
        if "scope_supersession" in manifest or (
                isinstance(app, dict) and "scope_successor_lineage" in app):
            raise ValueError("scope successor workflow marker mismatch")
        return False

    scope = manifest.get("scope_supersession")
    lineage = app.get("scope_successor_lineage") if isinstance(app, dict) else None

    def check(condition, field):
        if not condition:
            raise ValueError("scope successor Freeze binding mismatch: " + field)

    def hex_digest(value, length=64):
        return isinstance(value, str) and re.fullmatch(
            r"[0-9a-f]{" + str(length) + r"}", value) is not None

    check("kind" not in manifest and manifest.get("schema_version") == 2
          and manifest.get("status") == "INTEGRATION_FROZEN"
          and manifest.get("school_key") == school_key,
          "ordinary topology")
    check(isinstance(scope, dict) and scope.get("schema_version") == 1
          and scope.get("authority_kind") == "OWNER_AND_CONTROL_CENTER_SUPERSESSION"
          and scope.get("retained_semantic_equivalence") == "PASS",
          "supersession authority")
    check(isinstance(lineage, dict)
          and lineage.get("kind") == "SCOPE_SUCCESSOR_CHRONOLOGY_LINEAGE_V1"
          and lineage.get("school_key") == school_key, "chronology lineage")
    for field in ("original_research_zip_sha256", "candidate_zip_sha256",
                  "scope_supersession_spec_sha256", "superseded_phase0_successor_sha256",
                  "superseded_successor_sha256", "superseded_successor_verification_sha256",
                  "superseded_integration_freeze_sha256", "superseded_semantic_snapshot_sha256",
                  "retained_source_game_ids_sha256", "excluded_source_game_ids_sha256",
                  "predecessor_retained_semantic_sha256", "candidate_semantic_sha256",
                  "proof_sha256"):
        check(hex_digest(scope.get(field)), field)
    for field in ("current_main_venues_sha256", "scope_spec_sha256",
                  "scope_replay_proof_sha256"):
        check(hex_digest(lineage.get(field)), field)
    # The raw owner-spec hash and canonical replay-spec hash are distinct
    # identities. They are independently authenticated by the outer runner.
    members = lineage.get("predecessor_member_sha256")
    check(isinstance(members, dict)
          and set(members) == {"conferences.csv", "notes.md", "opponents.csv",
                               "source-games.csv", "source-notes.md", "venues.csv"}
          and all(hex_digest(value) for value in members.values()),
          "predecessor member hashes")
    check(hex_digest(manifest.get("research_base_sha"), 40)
          and scope.get("research_base_sha") == lineage.get("research_base_sha")
          == manifest.get("research_base_sha"), "Research base")
    check(hex_digest(scope.get("target_predecessor_sha"), 40)
          and scope["target_predecessor_sha"] == lineage.get("predecessor_commit_sha"),
          "predecessor")
    check(scope["original_research_zip_sha256"] == lineage.get("original_zip_sha256")
          and scope["candidate_zip_sha256"] == lineage.get("candidate_zip_sha256")
          == manifest.get("research_zip_sha256"), "archive identities")
    guard = manifest.get("source_game_semantic_guard")
    check(isinstance(guard, dict)
          and scope["candidate_semantic_sha256"] == guard.get("snapshot_sha256"),
          "semantic snapshot")
    from home_chronology_applicability import ORDINARY, chronology_applicability
    original = chronology_applicability(
        school_key=school_key, workflow_kind=ORDINARY,
        actual_zip_sha256=scope["original_research_zip_sha256"],
        research_base_sha=manifest["research_base_sha"])
    check(lineage.get("original_applicability") == original
          and app == dict(original, status="AUTHENTICATED_SCOPE_SUCCESSOR",
                          scope_successor_lineage=lineage),
          "original chronology applicability")
    accounted = isinstance(manifest.get(PROOF_FIELD), dict)
    check((accounted and lineage.get("accounting_status") == "MECHANICALLY_READY")
          or (not accounted and not original["accounting_required"]
              and lineage.get("accounting_status") == "NOT_EVALUATED"),
          "chronology proof applicability")
    if "postseal_widening" in scope:
        widening = scope["postseal_widening"]
        check(isinstance(widening, dict)
              and widening.get("kind") == "POSTSEAL_SCOPE_WIDENING_V1"
              and scope.get("excluded_source_game_count") == 0
              and widening.get("old_release_authority") == "SUPERSEDED"
              and all(widening.get(key) is True for key in
                      ("fresh_stage2_required", "fresh_gate1_required",
                       "fresh_seal_required", "fresh_gate2_required")),
              "post-seal stale authority")
        prior = widening.get("prior_sealed_decisions")
        check(isinstance(prior, dict)
              and prior.get("kind") == "PRIOR_SEALED_DECISIONS_CARRY_FORWARD_EVIDENCE"
              and prior.get("reuse_as_release_authority") is False
              and prior.get("fresh_stage2_decision_equivalence_required") is True
              and hex_digest(widening.get("prior_approved_plan_sha256"))
              and prior.get("approved_plan_sha256") == widening["prior_approved_plan_sha256"],
              "prior decisions are evidence only")
    return True


def ordinary_seal_authority(repo, school_key):
    """Consume the original ordinary Integration Freeze, not a caller's projection.

    The guarded runner authenticates the exact Freeze sidecar and its Phase 0
    transaction. Existing ordinary rehearsal validation independently checks
    its semantic guard. Here bind the proof, raw Freeze and staged members
    to the seal, including the exact physical mappings. Revised expansion
    instead requires the separately authenticated original Phase 0 preview.
    """
    school = repo / "schools" / school_key
    notes = school / "source-notes.md"
    notes_bytes = notes.read_bytes() if notes.is_file() else b""
    declaration = read_accounting_block(notes_bytes.decode("utf-8-sig"))
    path = repo / ".onboarding" / school_key / "integration-freeze.json"
    raw = path.read_bytes() if path.is_file() else None
    manifest = json.loads(raw) if raw is not None else {}
    if not isinstance(manifest, dict):
        raise ValueError("invalid chronology Integration Freeze object")
    scope_successor = validate_scope_successor_freeze(manifest, school_key)
    if declaration is None:
        if PROOF_FIELD in manifest or "venue_relationship_contract" in manifest:
            raise ValueError("chronology proof has no original declaration")
        return None
    if manifest.get("kind") == "ALL_HISTORY_EXPANSION_INTEGRATION_FREEZE":
        preview = path.with_name(PREVIEW_NAME)
        if not preview.is_file():
            raise ValueError("revised expansion chronology requires authenticated Phase 0 preview transport")
        return expansion_seal_authority(repo, school_key, raw, preview.read_bytes())
    if ("kind" in manifest or ("workflow_kind" in manifest and not scope_successor)
            or manifest.get("schema_version") != 2
            or manifest.get("school_key") != school_key
            or manifest.get("status") != "INTEGRATION_FROZEN"
            or not isinstance(manifest.get("history_scope"), dict)
            or manifest["history_scope"].get("history_scope_status") != "OWNER_CONFIRMED"
            or any(not isinstance(manifest.get(field), str) or not re.fullmatch(pattern, manifest[field])
                   for field, pattern in (("research_base_sha", r"[0-9a-f]{40}"),
                       ("integration_base_sha", r"[0-9a-f]{40}"),
                       ("origin_main_sha", r"[0-9a-f]{40}"),
                       ("research_zip_sha256", r"[0-9a-f]{64}")))):
        raise ValueError("accounted chronology requires ordinary Integration Freeze authority")
    proof = manifest.get(PROOF_FIELD)
    if not isinstance(proof, dict):
        raise ValueError("required Phase 0 chronology identity proof absent")
    venues_bytes = (school / "venues.csv").read_bytes()
    member_hashes = manifest.get("package_member_sha256")
    if (not isinstance(member_hashes, dict)
            or member_hashes.get("source-notes.md") != _sha(notes_bytes)
            or member_hashes.get("venues.csv") != _sha(venues_bytes)):
        raise ValueError("chronology Integration Freeze member hash mismatch")
    registry = _rows((repo / "data/reference/venues.csv").read_bytes())
    verify_staged_identity_proof(proof, school_key=school_key,
        research_base_sha=manifest["research_base_sha"], source_notes_bytes=notes_bytes,
        staged_venues_bytes=venues_bytes, registry_rows=registry)
    mappings = manifest.get("venue_mapping")
    if not isinstance(mappings, list):
        raise ValueError("chronology Integration Freeze venue mapping absent")
    for binding in proof.get("card_physical_bindings", proof["physical_bindings"]):
        key = binding["research_venue_key"]
        candidates = {(m["research_venue_id"].strip(), m["final_venue_key"].strip(),
                       m["final_venue_id"].strip()) for m in mappings if m["venue_key"].strip() == key}
        expected = (binding["research_venue_id"], binding["final_venue_key"], binding["final_venue_id"])
        if candidates != {expected}:
            raise ValueError("chronology proof differs from ordinary Phase 0 venue mapping: " + key)
    return {"kind": "HOME_CHRONOLOGY_SEALED_AUTHORITY_V1", "workflow": "ORDINARY_RESEARCH",
            "integration_freeze_sha256": _sha(raw), "research_zip_sha256": manifest["research_zip_sha256"],
            "identity_proof": copy.deepcopy(proof)}


def verify_applied_chronology(repo, approved, *, staged_venues_bytes):
    """Verify the exact sealed chronology after reconciliation, not a new Freeze.

    The caller authenticates the approved plan and its predecessor (or the
    already checked pre-apply bytes within the disposable transaction).
    Ignore no historical fields. Reuse the existing exact GAME_SITE suffix
    verifier for owner-sealed additions; all original venue bytes must survive.
    No ignored Integration Freeze or preview is needed in the applied tree.
    """
    if SEALED_FIELD not in approved:
        return None
    from onboarding_plan import canonical_json, sha256_text
    from frozen_venue_authority import (
        SEMANTIC_PHASE_POST_RECONCILIATION,
        recover_frozen_venue_bytes,
    )
    from venue_maintenance_chronology import recover_premaintenance_bytes
    school_key = approved["school_key"]
    digest = approved.get("approved_plan_hash")
    unhashed = dict(approved)
    unhashed.pop("approved_plan_hash", None)
    if not isinstance(digest, str) or sha256_text(canonical_json(unhashed)) != digest:
        raise ValueError("applied chronology approved-plan hash mismatch")
    authority = approved[SEALED_FIELD]
    fields = {"kind", "workflow", "integration_freeze_sha256",
              "research_zip_sha256", "identity_proof"}
    if not isinstance(authority, dict):
        raise ValueError("invalid applied chronology authority")
    workflow = authority.get("workflow")
    if workflow == "ALL_HISTORY_EXPANSION":
        fields.add("phase0_preview_sha256")
    if (set(authority) != fields or authority.get("kind") != "HOME_CHRONOLOGY_SEALED_AUTHORITY_V1"
            or workflow not in {"ORDINARY_RESEARCH", "ALL_HISTORY_EXPANSION"}
            or any(not isinstance(authority[field], str)
                   or not re.fullmatch(r"[0-9a-f]{64}", authority[field])
                   for field in fields if field.endswith("_sha256"))):
        raise ValueError("invalid applied chronology authority")
    proof = authority["identity_proof"]
    school = repo / "schools" / school_key
    notes = (school / "source-notes.md").read_bytes()
    venues_path = school / "venues.csv"
    files = approved["input_fingerprint"]["files"]
    freeze_path = ".onboarding/" + school_key + "/integration-freeze.json"
    expected_inputs = {
        freeze_path: authority["integration_freeze_sha256"],
        "schools/" + school_key + "/source-notes.md": _sha(notes),
        "schools/" + school_key + "/venues.csv": _sha(staged_venues_bytes),
    }
    if workflow == "ALL_HISTORY_EXPANSION":
        expected_inputs[".onboarding/" + school_key + "/" + PREVIEW_NAME] = authority["phase0_preview_sha256"]
    if any(files.get(path) != expected for path, expected in expected_inputs.items()):
        raise ValueError("applied chronology sealed input binding mismatch")

    resolved = verify_staged_identity_proof(
        proof, school_key=school_key, research_base_sha=proof["research_base_sha"],
        source_notes_bytes=notes, staged_venues_bytes=staged_venues_bytes,
        registry_rows=_rows((repo / "data/reference/venues.csv").read_bytes()),
    )
    actual = venues_path.read_bytes()
    patches = [item for item in approved.get("decisions", []) if item.get("venue_relationship_patch")]
    def matches(raw):
        if patches:
            return recover_frozen_venue_bytes(
                repo, school_key, venues_path, proof["staged_venues_sha256"], approved,
                semantic_phase=SEMANTIC_PHASE_POST_RECONCILIATION, current_bytes=raw,
            ) == staged_venues_bytes
        return raw == staged_venues_bytes
    if not matches(actual):
        prior = recover_premaintenance_bytes(repo, school_key, actual)
        if not matches(prior):
            raise ValueError("applied chronology changed frozen venue bytes outside exact sealed GAME_SITE delta")
    report = accounting_report(
        resolved, _rows(actual), school_key=school_key,
        research_base_sha=proof["research_base_sha"], required=True, require_registered=True,
    )
    if report["status"] != "MECHANICALLY_READY":
        raise ValueError("applied chronology accounting blocked: " + "; ".join(report["errors"]))
    return {"status": "PASS", "approved_plan_hash": digest, "workflow": workflow,
            "research_zip_sha256": authority["research_zip_sha256"],
            "integration_freeze_sha256": authority["integration_freeze_sha256"],
            "staged_venues_sha256": proof["staged_venues_sha256"],
            "applied_venues_sha256": _sha(actual),
            "source_notes_sha256": _sha(notes),
            "sealed_game_site_additions": len(patches)}


def verify_archived_chronology(repo, approved, *, staged_venues_bytes):
    """Read the existing tracked archive, compare exact authority, then verify it."""
    if SEALED_FIELD not in approved:
        return None
    digest = approved["approved_plan_hash"]
    path = repo / "data/reconciliation/onboarding-decisions" / (
        approved["school_key"] + "-" + digest[:12] + ".json")
    raw = path.read_bytes()
    archived = json.loads(raw)
    if archived != approved or raw != (json.dumps(approved, indent=2, ensure_ascii=False) + "\n").encode("utf-8"):
        raise ValueError("applied chronology archive differs from exact approved plan")
    proof = verify_applied_chronology(repo, archived, staged_venues_bytes=staged_venues_bytes)
    return dict(proof, archive_path=path.relative_to(repo).as_posix(), archive_sha256=_sha(raw))


def archived_publication_accounting(repo, school_key, *, approved_plan=None, allow_unsealed=False):
    """Recover publication authority from the existing sealed-plan archive.

    The enclosing sealed apply/release or committed repository authenticates the
    archive's provenance. A self-hash is an integrity check, not a new historical
    approval. Do not use ignored Phase 0 files or infer expected rows from venues.
    Legacy packages have neither a declaration nor a chronology-bearing archive.
    The sole unsealed exception is the existing provisional expansion projection;
    callers must preserve its inherited public feed rather than project new rows.
    """
    from frozen_venue_authority import (
        SEMANTIC_PHASE_POST_RECONCILIATION, recover_frozen_venue_bytes,
    )
    school = repo / "schools" / school_key
    notes = school / "source-notes.md"
    declaration = read_accounting_block(notes.read_text(encoding="utf-8-sig")) if notes.is_file() else None
    directory = repo / "data/reconciliation/onboarding-decisions"
    pattern = re.compile(re.escape(school_key) + r"-[0-9a-f]{12}\.json")
    candidates = []
    for path in sorted(directory.glob(school_key + "-*.json")):
        if not pattern.fullmatch(path.name):
            continue
        raw = path.read_bytes()
        # Do not reinterpret pre-contract legacy archives. For a declared school,
        # parse every exact school archive, even if the new field was stripped.
        if declaration is None and SEALED_FIELD.encode() not in raw:
            continue
        plan = json.loads(raw)
        if not isinstance(plan, dict):
            raise ValueError(f"{school_key}: malformed chronology archive")
        if SEALED_FIELD not in plan:
            continue
        digest = plan.get("approved_plan_hash")
        if (plan.get("school_key") != school_key or not isinstance(digest, str)
                or not re.fullmatch(r"[0-9a-f]{64}", digest)
                or path.name != f"{school_key}-{digest[:12]}.json"):
            raise ValueError(f"{school_key}: chronology archive filename or identity mismatch")
        candidates.append(plan)
    if not candidates:
        if approved_plan is not None and SEALED_FIELD in approved_plan:
            raise ValueError(f"{school_key}: required sealed chronology archive absent")
        if declaration is not None and not allow_unsealed:
            raise ValueError(f"{school_key}: required sealed chronology archive absent")
        return None
    if len(candidates) != 1 or declaration is None:
        raise ValueError(f"{school_key}: missing declaration or ambiguous chronology archive")
    approved = candidates[0]
    if approved_plan is not None and SEALED_FIELD in approved_plan and approved != approved_plan:
        raise ValueError(f"{school_key}: chronology archive differs from approved release plan")
    authority = approved[SEALED_FIELD]
    proof = authority["identity_proof"]
    venues_path = school / "venues.csv"
    # Match the accepted post-apply verifier: derive a GAME_SITE suffix only
    # when the exact approved plan actually authorizes additions. Otherwise
    # the entire applied file must equal the hash-bound frozen bytes.
    # The ordinary identity proof still validates the registered physical IDs.
    def recover(raw):
        if any(item.get("venue_relationship_patch") for item in approved["decisions"]):
            return recover_frozen_venue_bytes(
                repo, school_key, venues_path, proof["staged_venues_sha256"], approved,
                semantic_phase=SEMANTIC_PHASE_POST_RECONCILIATION, current_bytes=raw,
            )
        return raw if _sha(raw) == proof["staged_venues_sha256"] else None
    actual = venues_path.read_bytes()
    staged = recover(actual)
    if staged is None:
        from venue_maintenance_chronology import recover_premaintenance_bytes
        staged = recover(recover_premaintenance_bytes(repo, school_key, actual))
    if staged is None:
        raise ValueError(f"{school_key}: applied chronology changed frozen venue bytes outside exact sealed GAME_SITE delta")
    verify_archived_chronology(repo, approved, staged_venues_bytes=staged)
    return {"research_base_sha": proof["research_base_sha"],
            "resolved_accounting": proof["resolved_accounting"]}
