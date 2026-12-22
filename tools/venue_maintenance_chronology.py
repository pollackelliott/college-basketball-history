"""Exact non-principal venue maintenance successor proofs for sealed chronology.

The protected repository (or its guarded maintenance transaction) authenticates
the declared spec and receipt, as it does the sealed onboarding archive. A
receipt is not a replacement Freeze: replay the exact affected school ledger
from its plan-bound predecessor, then require the original sealed verification.
Principal relationships and sealed GAME_SITE rows remain outside this route.
"""
from __future__ import annotations

import base64
import csv
import hashlib
import io
import json
from pathlib import Path

from home_chronology_contract import project_primary_rows

DIRECTORY = "data/reconciliation/venue-maintenance-chronology-proofs"
SPEC_DIRECTORY = "data/reconciliation/venue-identity-maintenance"
KIND = "VENUE_MAINTENANCE_CHRONOLOGY_PROOF_V1"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def receipt_path(spec):
    spec = Path(spec)
    if spec.parent.as_posix() != SPEC_DIRECTORY or spec.suffix != ".json":
        raise ValueError("chronology maintenance requires repository spec path")
    return f"{DIRECTORY}/{spec.name}"


def _read(raw):
    reader = csv.DictReader(io.StringIO(raw.decode("utf-8-sig"), newline=""))
    rows = list(reader)
    if not reader.fieldnames or any(None in row or None in row.values() for row in rows):
        raise ValueError("invalid chronology maintenance ledger")
    return list(reader.fieldnames), rows


def _render(raw, fields, rows):
    out = io.StringIO(newline="")
    writer = csv.DictWriter(out, fieldnames=fields,
                            lineterminator="\r\n" if b"\r\n" in raw else "\n")
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue().encode("utf-8-sig" if raw.startswith(b"\xef\xbb\xbf") else "utf-8")


def _replay(before, path, plan, registry):
    from venue_identity_transaction import clean, merge_text
    fields, rows = _read(before)
    school = Path(path).parent.name
    if not {"venue_id", "venue_key", "city", "state", "notes"} <= set(fields):
        raise ValueError("chronology maintenance ledger columns missing")
    principal_before = project_primary_rows(school, rows, strict=True)
    operations = [(False, x) for x in plan["geography_corrections"]] + [
        (True, x) for x in plan["merges"]]
    touched = False
    for merging, op in operations:
        refs = [x for x in op["school_files"] if x["path"] == path]
        old_id = op["absorbed_venue_id"] if merging else op["venue_id"]
        old_key = op["absorbed_venue_key"] if merging else op["venue_key"]
        matches = [row for row in rows if clean(row["venue_id"]) == old_id]
        if len(refs) > 1 or len(matches) != (refs[0]["row_count"] if refs else 0):
            raise ValueError("chronology maintenance school count mismatch")
        if not matches:
            continue
        touched = True
        for row in matches:
            if clean(row["venue_key"]) != old_key:
                raise ValueError("chronology maintenance key mismatch")
            if (project_primary_rows(school, [row], strict=True)
                    or clean(row["relationship_type"]).upper() == "GAME_SITE"):
                raise ValueError("chronology maintenance principal or sealed GAME_SITE delta forbidden")
            if merging:
                row.update(venue_id=op["survivor_venue_id"], venue_key=op["survivor_venue_key"],
                           city=op["city"], state=op["state"])
                row["notes"] = merge_text(row["notes"],
                    f"Shared-reference reconciliation remapped retired {old_id} to {op['survivor_venue_id']}.")
            else:
                row.update(city=op["to_city"], state=op["to_state"])
    if not touched or principal_before != project_primary_rows(school, rows, strict=True):
        raise ValueError("chronology maintenance changed principal projection or has no declared delta")
    # Check every transformed destination against the final registry, never a
    # name-based guess. Intermediate geography corrections can be absorbed.
    by_id = {row["venue_id"]: row for row in registry}
    for merging, op in operations:
        if not any(x["path"] == path for x in op["school_files"]):
            continue
        vid = op["survivor_venue_id"] if merging else op["venue_id"]
        key = op["survivor_venue_key"] if merging else op["venue_key"]
        city, state = (op["city"], op["state"]) if merging else (op["to_city"], op["to_state"])
        for merge in plan["merges"]:
            if merge["absorbed_venue_id"] == vid:
                vid, key = merge["survivor_venue_id"], merge["survivor_venue_key"]
                city, state = merge["city"], merge["state"]
        registered = by_id.get(vid, {})
        if (registered.get("venue_key"), registered.get("city"), registered.get("state")) != (key, city, state):
            raise ValueError("chronology maintenance registry destination mismatch")
        if merging and op["absorbed_venue_id"] in by_id:
            raise ValueError("chronology maintenance retired identity still registered")
    return _render(before, fields, rows)


def _authenticate_plan(repo, plan):
    from venue_identity_transaction import load_spec, htext, stable
    if not isinstance(plan, dict) or plan.get("schema_version") != 1 or plan.get("blockers") != []:
        raise ValueError("chronology maintenance plan invalid")
    core = dict(plan)
    expected = core.pop("plan_sha256", None)
    if htext(stable(core)) != expected:
        raise ValueError("chronology maintenance plan hash mismatch")
    spec = plan["spec"]
    receipt_path(spec)
    raw = (repo / spec).read_bytes()
    if digest(raw) != plan["fingerprints"].get(spec):
        raise ValueError("chronology maintenance declared spec hash mismatch")
    declared = load_spec(repo / spec)
    for group in ("merges", "geography_corrections"):
        if len(declared[group]) != len(plan[group]):
            raise ValueError("chronology maintenance declared operation count mismatch")
        for wanted, actual in zip(declared[group], plan[group]):
            if any(actual.get(k) != v for k, v in wanted.items()):
                raise ValueError("chronology maintenance declared operation mismatch")


def prepare_receipt(repo, plan, originals):
    """Called only after exact plan-bound apply, before validation/publication."""
    sealed = repo / "data/reconciliation/onboarding-decisions"
    affected = {}
    registry = _read((repo / "data/reference/venues.csv").read_bytes())[1]
    for absolute, before in sorted(originals.items()):
        path = absolute.relative_to(repo).as_posix()
        if not path.startswith("schools/") or not path.endswith("/venues.csv"):
            continue
        school = absolute.parent.name
        if not any(b'"principal_chronology_publication_authority"' in p.read_bytes()
                   for p in sealed.glob(school + "-*.json")):
            continue
        after = absolute.read_bytes()
        if before == after:
            continue
        _authenticate_plan(repo, plan)
        if digest(before) != plan["fingerprints"].get(path) or _replay(before, path, plan, registry) != after:
            raise ValueError("chronology maintenance exact ledger replay mismatch")
        affected[path] = {"before_b64": base64.b64encode(before).decode("ascii"),
                          "after_sha256": digest(after)}
    if not affected:
        return None
    target = repo / receipt_path(plan["spec"])
    if target.exists():
        raise ValueError("chronology maintenance receipt already exists")
    payload = {"kind": KIND, "plan": plan, "school_ledgers": affected}
    return target, (json.dumps(payload, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode("utf-8")


def recover_premaintenance_bytes(repo, school, actual):
    """Return a verified predecessor only; the caller still proves sealed bytes.

    Fail closed on ambiguous chains or tampered matching receipts. Unrelated
    maintenance receipts do not authorize any change to this school's ledger.
    """
    path = f"schools/{school}/venues.csv"
    registry = _read((repo / "data/reference/venues.csv").read_bytes())[1]
    seen = {digest(actual)}
    current = actual
    while True:
        candidates = []
        for file in sorted((repo / DIRECTORY).glob("*.json")):
            doc = json.loads(file.read_bytes())
            entry = doc.get("school_ledgers", {}).get(path)
            if not entry or entry.get("after_sha256") != digest(current):
                continue
            if (set(doc) != {"kind", "plan", "school_ledgers"} or doc["kind"] != KIND
                    or set(entry) != {"before_b64", "after_sha256"}
                    or file.relative_to(repo).as_posix() != receipt_path(doc["plan"]["spec"])):
                raise ValueError("chronology maintenance receipt invalid")
            plan = doc["plan"]
            _authenticate_plan(repo, plan)
            before = base64.b64decode(entry["before_b64"], validate=True)
            if (digest(before) != plan["fingerprints"].get(path)
                    or _replay(before, path, plan, registry) != current):
                raise ValueError("chronology maintenance receipt replay mismatch")
            candidates.append(before)
        if not candidates:
            return current
        if len(candidates) != 1 or digest(candidates[0]) in seen:
            raise ValueError("chronology maintenance receipt chain ambiguous")
        current = candidates[0]
        seen.add(digest(current))
