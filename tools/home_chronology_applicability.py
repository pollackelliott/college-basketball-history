"""Exact frozen-artifact applicability for the principal-home chronology policy.

An old research_base_sha, a school key, a missing declaration, or a claimed
legacy flag is never sufficient. Only the authenticated archive digest and
matching workflow/school/base can preserve an already accepted legacy Freeze.
This is tooling policy, not a shared basketball identity registry.
"""
from __future__ import annotations

import re

SHA40 = re.compile(r"[0-9a-f]{40}\Z")
SHA64 = re.compile(r"[0-9a-f]{64}\Z")
ORDINARY = "ORDINARY_RESEARCH"
EXPANSION = "ALL_HISTORY_EXPANSION"

# Positive evidence recovered from immutable accepted Research checkpoints.
# This inventory is incomplete until the Control Center cutover census is
# reconciled. Do not merge the candidate policy before that census is complete.
LEGACY_FREEZES = (
    {
        "workflow_kind": ORDINARY,
        "school_key": "air-force",
        "research_base_sha": "3f5a15458aa468347e56e669327d6fe4c9c6ee69",
        "zip_sha256": "28e5c2c520358cbf1c3e6dc9cabc996c24d057f63a35cb76f942e315e0f6b76a",
        "freeze_commit_sha": "6a80fd57435a939709b9e4695b9d099c1a52b0fe",
        "manifest_path": "research/air-force/freeze/0059-research-frozen/freeze-manifest.json",
        "manifest_blob_sha": "cf63ec131bb1d9ae9227e2536b5e382d02b926c9",
    },
    {
        "workflow_kind": ORDINARY,
        "school_key": "new-mexico",
        "research_base_sha": "242370fc551fd749c157c74d92917ddfafbe40e0",
        "zip_sha256": "72392219e7adb8298dd79787040d2a266826f3dee9be124a499b63a1b582510f",
        "freeze_commit_sha": "ec2945fd85e6ebded5b3ae2ae1e6edc7fc1834cd",
        "manifest_path": "research/new-mexico/checkpoints/0032-stage7-research-frozen/research-freeze-manifest.json",
        "manifest_blob_sha": "bec9f8fd0c3e65a40b7c0a4b836cd1ab6059c385",
    },
)


def chronology_applicability(*, school_key, workflow_kind, actual_zip_sha256=None,
                             research_base_sha=None):
    """Determine policy from authenticated bytes, never from declaration contents.

    The caller must compute actual_zip_sha256 from the actual immutable archive.
    An unpacked directory/new authoring run has no archive lineage exemption.
    A known digest presented under another school/workflow/base is a conflict.
    """
    if workflow_kind not in {ORDINARY, EXPANSION}:
        raise ValueError("invalid chronology workflow kind")
    if not isinstance(school_key, str) or not school_key.strip():
        raise ValueError("chronology applicability requires school key")
    if research_base_sha is not None and (not isinstance(research_base_sha, str)
            or not SHA40.fullmatch(research_base_sha)):
        raise ValueError("invalid chronology applicability Research base SHA")
    if actual_zip_sha256 is not None and (not isinstance(actual_zip_sha256, str)
            or not SHA64.fullmatch(actual_zip_sha256)):
        raise ValueError("invalid chronology applicability archive SHA-256")
    matches = [entry for entry in LEGACY_FREEZES
               if entry["zip_sha256"] == actual_zip_sha256]
    if len(matches) > 1:
        raise ValueError("ambiguous legacy Freeze authority")
    if matches:
        entry = matches[0]
        if (entry["school_key"] != school_key or entry["workflow_kind"] != workflow_kind
                or (research_base_sha is not None and entry["research_base_sha"] != research_base_sha)):
            raise ValueError("legacy Freeze lineage conflict")
        return {"status": "AUTHENTICATED_LEGACY_FREEZE", "accounting_required": False,
                "research_base_sha": entry["research_base_sha"], "authority": dict(entry)}
    return {"status": "CURRENT_CHRONOLOGY_CONTRACT", "accounting_required": True,
            "research_base_sha": research_base_sha, "authority": None}
