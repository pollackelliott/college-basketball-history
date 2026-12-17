"""Exact candidate CSV from checkpoint 0057; test fixture only, not authority."""
import base64
import csv
import hashlib
import io
import subprocess
import sys
import unittest
import zlib
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import ci_stage2_rehearsal_scope as guard
from home_chronology_contract import principal_chronology_report

CANDIDATE = (
    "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"
)
EXPECTED = [
    ("tulane", "devlin-fieldhouse", "PRIMARY_HOME", "1933-12-15", "1984-1985", "SEASON"),
    ("tulane", "devlin-fieldhouse", "PRIMARY_HOME", "1989-1990", "2004-2005", "SEASON"),
    ("tulane", "devlin-fieldhouse", "PRIMARY_HOME", "2005-12-27", "Present", "EXACT"),
    ("tulane", "caesars-superdome", "SECONDARY_HOME", "1975-1976", "1980-1981", "SEASON"),
    ("tulane", "smoothie-king-center", "SECONDARY_HOME", "1999-2000", "2002-2003", "SEASON"),
    ("tulane", "reed-arena", "TEMPORARY_PRIMARY_HOME", "2005-11-22", "2005-12-19", "EXACT"),
]


class TulaneCandidateTests(unittest.TestCase):
    def test_actual_candidate_bytes(self):
        from home_chronology_contract import relationship_identity
        raw = zlib.decompress(base64.b64decode(CANDIDATE, validate=True))
        self.assertEqual(hashlib.sha256(raw).hexdigest(),
            "c7da977516b791731466a9cd31564a913929e6830ef89c41e09666e98df189de")
        rows = list(csv.DictReader(io.StringIO(raw.decode("utf-8"))))
        self.assertEqual(len(rows), 21)
        fields = ("source_program_key", "venue_key", "relationship_type",
                  "relationship_start", "relationship_end", "relationship_date_precision")
        expected = [relationship_identity(dict(zip(fields, r))) for r in EXPECTED]
        original = [dict(r) for r in rows]
        report = principal_chronology_report("tulane", rows,
            expected_relationships=expected, require_registered=True)
        self.assertEqual(report["status"], "MECHANICALLY_READY", report)
        self.assertEqual(report["principal_relationship_count"], 6)
        self.assertEqual(report["unresolved_overlap_pairs"], [])
        self.assertEqual(rows, original)
        self.assertEqual(sorted(p["display_role"] for p in report["projection"]),
                         ["concurrent", "concurrent", "primary", "primary", "primary", "temporary"])

    def test_exact_scope_and_drift(self):
        base, witness, head = guard.TULANE_CHRONOLOGY_BASE, guard.TULANE_CHRONOLOGY_WITNESS, "a"*40
        paths = set(guard.TULANE_CHRONOLOGY_BLOBS) | set(guard.TULANE_CHRONOLOGY_ROUTING)
        def read_git(repo, *args):
            if args[0] == "rev-list":
                return ((head+" "+witness) if args[-1] == head else
                        (witness+" dbe04cbb2f17ef2185ebe3307398f8af5dbc6ceb "+base)).encode()
            if args[0] == "diff":
                p = guard.TULANE_CHRONOLOGY_BLOBS if args[-1] == base+".."+witness else guard.TULANE_CHRONOLOGY_ROUTING
                return ("\0".join(sorted(p))+"\0").encode()
            if args[0] == "fetch":
                return b""
            if args[-1].startswith(guard.TULANE_CHRONOLOGY_PROOF+":"):
                return guard.TULANE_CHRONOLOGY_PROOF_BLOB.encode()
            return guard.TULANE_CHRONOLOGY_BLOBS[args[-1].split(":",1)[1]].encode()
        with patch.object(guard, "git", side_effect=read_git), patch.object(guard.subprocess, "run") as run:
            self.assertTrue(guard.exact_tulane_chronology_scope(ROOT, base, head, paths))
            self.assertEqual(run.call_count, 2)
            run.reset_mock()
            self.assertFalse(guard.exact_tulane_chronology_scope(ROOT, "b"*40, head, paths))
            self.assertFalse(guard.exact_tulane_chronology_scope(ROOT, base, head, paths | {"data/canonical/games.csv"}))
            run.assert_not_called()
        for command in ("rev-list", "diff", "rev-parse", "fetch"):
            def drift(repo, *args):
                if args[0] == command:
                    if command == "fetch":
                        raise subprocess.CalledProcessError(1, "fetch")
                    return b"wrong"
                return read_git(repo, *args)
            with patch.object(guard, "git", side_effect=drift), patch.object(guard.subprocess, "run") as run:
                self.assertFalse(guard.exact_tulane_chronology_scope(ROOT, base, head, paths))
                run.assert_not_called()
        with patch.object(guard, "git", side_effect=read_git), patch.object(guard.subprocess, "run", side_effect=subprocess.CalledProcessError(1, "regression")):
            with self.assertRaises(subprocess.CalledProcessError):
                guard.exact_tulane_chronology_scope(ROOT, base, head, paths)
        self.assertEqual(guard.route_for_paths(paths, "workflow_dispatch"), "REPLAY")


if __name__ == "__main__":
    unittest.main()
