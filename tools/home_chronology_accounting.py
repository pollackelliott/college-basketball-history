"""Durable Research chronology accounting, distinct from mechanical readiness.

A declaration records Research's conclusions, not independently proven source
exhaustion. Applicability is supplied by an authenticated lifecycle caller,
never inferred from a missing declaration or the immutable Research base alone.
"""
from __future__ import annotations

import hashlib
import json
import re

from home_chronology_contract import principal_chronology_report

ACCOUNTING_FILE = "home-chronology-accounting.json"
HEADING = "## Principal home-facility chronology accounting"
KIND = "PRINCIPAL_HOME_CHRONOLOGY_ACCOUNTING_V1"


def _nonblank(value):
    return isinstance(value, str) and bool(value.strip())


def validate_accounting(payload, *, school_key, research_base_sha=None):
    """Validate the independently authored population and evidence accounting."""
    if not isinstance(payload, dict) or set(payload) != {
        "kind", "school_key", "research_base_sha", "scope_basis",
        "source_classes_examined", "principal_relationships", "residuals",
    } or payload.get("kind") != KIND:
        raise ValueError("invalid home chronology accounting schema")
    if payload["school_key"] != school_key:
        raise ValueError("home chronology accounting school mismatch")
    base = payload["research_base_sha"]
    if not isinstance(base, str) or not re.fullmatch(r"[0-9a-f]{40}", base):
        raise ValueError("invalid chronology accounting Research base")
    if research_base_sha is not None and base != research_base_sha:
        raise ValueError("home chronology accounting Research base mismatch")
    if not _nonblank(payload["scope_basis"]):
        raise ValueError("chronology accounting requires institutional scope basis")
    sources = payload["source_classes_examined"]
    if not isinstance(sources, list) or not sources or not all(_nonblank(s) for s in sources):
        raise ValueError("chronology accounting requires examined source classes")
    records = payload["principal_relationships"]
    if not isinstance(records, list):
        raise ValueError("invalid declared principal relationship population")
    identities = []
    for record in records:
        if not isinstance(record, dict) or set(record) != {"identity", "evidence_basis"}:
            raise ValueError("invalid principal relationship accounting record")
        identity = record["identity"]
        if (not isinstance(identity, list) or len(identity) != 6
                or not all(_nonblank(v) for v in identity) or identity[0] != school_key
                or not _nonblank(record["evidence_basis"])):
            raise ValueError("invalid principal relationship identity or evidence")
        identities.append(tuple(identity))
    if len(identities) != len(set(identities)):
        raise ValueError("duplicate declared principal relationship")
    residuals = payload["residuals"]
    if not isinstance(residuals, list):
        raise ValueError("invalid chronology residual population")
    for residual in residuals:
        if (not isinstance(residual, dict) or set(residual) != {"period", "issue", "disposition", "evidence_basis"}
                or not all(_nonblank(v) for v in residual.values())
                or residual["disposition"] not in {"BLOCKING", "NONBLOCKING_RESEARCHED"}):
            raise ValueError("invalid chronology residual accounting record")
    if not identities and not residuals:
        raise ValueError("empty chronology requires explicit historical residual accounting")
    return identities


def accounting_block(payload):
    return "\n" + HEADING + "\n\n```json\n" + json.dumps(payload, sort_keys=True, indent=2, ensure_ascii=False) + "\n```\n"


def read_accounting_block(source_notes):
    lines = source_notes.splitlines()
    positions = [i for i, line in enumerate(lines) if line.strip() == HEADING]
    if not positions:
        return None
    if len(positions) != 1:
        raise ValueError("duplicate home chronology accounting section")
    i = positions[0] + 1
    while i < len(lines) and not lines[i].strip():
        i += 1
    if i >= len(lines) or lines[i].strip() != "```json":
        raise ValueError("missing structured home chronology accounting block")
    try:
        end = lines.index("```", i + 1)
        value = json.loads("\n".join(lines[i + 1:end]))
    except (ValueError, TypeError) as exc:
        raise ValueError("invalid home chronology accounting block") from exc
    if not isinstance(value, dict):
        raise ValueError("invalid home chronology accounting object")
    return value


def accounting_report(payload, rows, *, school_key, research_base_sha=None,
                      required, require_registered=False):
    if payload is None:
        return {"status": "BLOCKED" if required else "NOT_EVALUATED",
                "errors": ["required chronology accounting absent"] if required else [],
                "historical_source_exhaustion_verified": False}
    try:
        identities = validate_accounting(payload, school_key=school_key,
                                         research_base_sha=research_base_sha)
    except ValueError as exc:
        return {"status": "BLOCKED", "errors": [str(exc)],
                "historical_source_exhaustion_verified": False}
    report = principal_chronology_report(school_key, rows,
                                        expected_relationships=identities,
                                        require_registered=require_registered)
    blocking = [r for r in payload["residuals"] if r["disposition"] == "BLOCKING"]
    if blocking:
        report["errors"].append("blocking historical chronology residuals declared")
    if (report["unknown_bound_relationships"] or report["unresolved_overlap_pairs"]) and not payload["residuals"]:
        report["errors"].append("uncertain tenure boundaries require explicit historical residual accounting")
    report["status"] = "BLOCKED" if report["errors"] else "MECHANICALLY_READY"
    report["historical_source_exhaustion_verified"] = False
    report["historical_residual_count"] = len(payload["residuals"])
    report["blocking_historical_residual_count"] = len(blocking)
    return report


def checkpoint_accounting(archive, prefix, manifest, *, school_key,
                          research_base_sha, required=False):
    """Read exactly one hash-bound declaration at the authoritative capsule path.

    A present but unauthenticated declaration is never a compatibility case.
    The caller, not the checkpoint, determines whether absence is permitted.
    """
    logical = "stage4-authoring/" + ACCOUNTING_FILE
    member = prefix + logical
    candidates = [name for name in archive.namelist()
                  if name.lower().endswith("/" + ACCOUNTING_FILE.lower())
                  or name.lower() == ACCOUNTING_FILE.lower()]
    files = manifest.get("files", {})
    if isinstance(files, dict):
        records = [files[logical]] if logical in files else []
    elif isinstance(files, list):
        records = [r for r in files if isinstance(r, dict) and r.get("name") == logical]
    else:
        raise ValueError("invalid checkpoint manifest file records")
    if not candidates and not records:
        if required:
            raise ValueError("required checkpoint chronology accounting absent")
        return None
    if candidates != [member] or len(records) != 1 or not isinstance(records[0], dict):
        raise ValueError("chronology accounting member/manifest absent or ambiguous")
    raw = archive.read(member)
    if records[0].get("sha256") != hashlib.sha256(raw).hexdigest():
        raise ValueError("chronology accounting checkpoint hash mismatch")
    payload = json.loads(raw)
    if not research_base_sha:
        raise ValueError("chronology accounting requires authenticated Research base")
    validate_accounting(payload, school_key=school_key, research_base_sha=research_base_sha)
    return payload


def verify_package_accounting(source_notes, checkpoint_payload):
    """Closeout must preserve the independently authored declaration exactly."""
    actual = read_accounting_block(source_notes)
    if actual != checkpoint_payload:
        raise ValueError("package chronology accounting differs from checkpoint authority")
    return actual
