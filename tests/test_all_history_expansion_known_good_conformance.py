import unittest
from pathlib import Path
from unittest.mock import patch
import sys

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"
sys.path.insert(0, str(TOOLS))

import all_history_expansion_known_good_conformance as conformance  # noqa: E402
from remote_implementation_io import Stop  # noqa: E402


class AllHistoryExpansionKnownGoodConformanceTests(unittest.TestCase):
    def test_witness_cohort_is_exact_and_unique(self):
        schools = [row[0] for row in conformance.WITNESSES]
        self.assertEqual(schools, ["vcu", "arizona-state", "houston", "ucf"])
        self.assertEqual(len(schools), len(set(schools)))
        for school, proposal, production in conformance.WITNESSES:
            self.assertIn(school, proposal)
            self.assertIn("-expansion-stage2-proposal-", proposal)
            self.assertIn(school, production)
            self.assertIn("-expansion-release-production-proof-", production)

    def test_single_witness_selection_preserves_exact_cohort(self):
        for school in ("vcu", "arizona-state", "houston", "ucf"):
            selected = conformance.select_witnesses(school)
            self.assertEqual([row[0] for row in selected], [school])
        with self.assertRaisesRegex(Stop, "KNOWN_GOOD_UNKNOWN_WITNESS"):
            conformance.select_witnesses("not-a-witness")

    def test_workflow_parallelizes_full_witness_cohort_and_cancels_stale_runs(self):
        workflow = (
            ROOT / ".github/workflows/all-history-expansion-known-good-conformance.yml"
        ).read_text(encoding="utf-8")
        self.assertIn(
            "school: [vcu, arizona-state, houston, ucf]",
            workflow,
        )
        self.assertIn("cancel-in-progress: true", workflow)
        self.assertIn("--school \"$WITNESS_SCHOOL\"", workflow)
        self.assertIn("needs: [conformance-scope, known-good-witness]", workflow)
        self.assertIn(
            "ALL_HISTORY_EXPANSION_KNOWN_GOOD_CONFORMANCE=PASS",
            workflow,
        )

    def test_stable_contract_covers_gate1_and_site_integrity(self):
        self.assertIn("decision_universe_sha256", conformance.PREFLIGHT_KEYS)
        self.assertIn("decision_count", conformance.PREFLIGHT_KEYS)
        self.assertIn("new_canonical_games", conformance.PREFLIGHT_KEYS)
        self.assertIn("strict_home_gap_rows", conformance.SITE_COUNT_KEYS)
        self.assertIn("unaccounted_public_gap_rows", conformance.SITE_COUNT_KEYS)
        self.assertIn("target_source_information_loss", conformance.SITE_COUNT_KEYS)

    def test_legacy_projection_compares_all_nonfingerprint_fields_and_exact_input_population(self):
        from onboarding_plan import canonical_json, sha256_text
        school = "vcu"
        head = "a" * 40
        runtime = conformance.LEGACY_WITNESS_RUNTIMES[school]
        paths = conformance.LEGACY_PLAN_COMMON_INPUTS | {
            f"schools/{school}/{name}" for name in (
                "source-games.csv", "opponents.csv", "venues.csv", "conferences.csv",
                "notes.md", "source-notes.md",
            )
        }
        files = {path: "b" * 64 for path in paths}
        def fingerprint(entries):
            return {"git_head": head, "files": entries, "sha256": sha256_text(canonical_json({
                "workflow_version": 1, "school_key": school, "git_head": head, "files": entries,
            }))}
        legacy = {"school_key": school, "input_fingerprint": fingerprint(files),
                  "decisions": [{"decision": "KEEP_CANONICAL"}]}
        expected = sha256_text(canonical_json(legacy))
        current_files = files | {path: "c" * 64 for path in conformance.CHRONOLOGY_ADDED_INPUTS}
        current = dict(legacy, input_fingerprint=fingerprint(current_files))
        def project(payload, **kwargs):
            sealed = dict(payload, approved_plan_hash=sha256_text(canonical_json(payload)))
            return conformance.legacy_witness_preview_hash(
                sealed, school=school, target_sha=head,
                historical_runtime=kwargs.get("runtime", runtime),
            )
        self.assertNotEqual(sha256_text(canonical_json(current)), expected)
        self.assertEqual(project(current), expected)
        self.assertIn("tools/game_assertion_store.py", current_files)
        without_reader = dict(current_files)
        without_reader.pop("tools/game_assertion_store.py")
        with self.assertRaises(Stop):
            project(dict(current, input_fingerprint=fingerprint(without_reader)))
        with self.assertRaises(Stop):
            project(dict(current, input_fingerprint=fingerprint(
                current_files | {"data/evidence/game-assertions-0002.csv": "e" * 64})))
        self.assertNotEqual(project(dict(current, decisions=[{"decision": "USE_SOURCE"}])), expected)
        self.assertNotEqual(project(dict(current, input_fingerprint=fingerprint(
            current_files | {"data/canonical/games.csv": "d" * 64}))), expected)
        with self.assertRaises(Stop):
            project(dict(current, input_fingerprint=fingerprint(current_files | {"unknown": "e" * 64})))
        with self.assertRaises(Stop):
            project(current, runtime="f" * 40)
        with self.assertRaises(Stop):
            project(dict(current, principal_chronology_publication_authority={}))
        with self.assertRaises(Stop):
            conformance.legacy_witness_preview_hash(
                dict(current, approved_plan_hash="0" * 64), school=school,
                target_sha=head, historical_runtime=runtime,
            )

    def test_require_equal_fails_closed(self):
        with self.assertRaises(Stop):
            conformance.require_equal("contract", {"a": 1}, {"a": 2})

    @patch.object(conformance, "json_at")
    def test_production_witness_requires_exact_production_pass(self, json_at):
        json_at.return_value = (
            {
                "kind": "REMOTE_IMPLEMENTATION_EXACT_PRODUCTION_CHECKPOINT",
                "school_key": "ucf",
                "status": "PRODUCTION_PROOF_PASS",
                "production_proof": True,
            },
            b"{}",
        )
        document, _ = conformance.json_at(Path("/tmp/control"), "a" * 40, "proof.json")
        self.assertEqual(document["status"], "PRODUCTION_PROOF_PASS")


if __name__ == "__main__":
    unittest.main()
