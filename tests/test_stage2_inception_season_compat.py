"""Regress the newly reachable Stage 2 institutional inception-token failure.

The accepted Grand Canyon frozen Research scope contains 1949-50, while
the program registry uses 1949-1950. Conversion must be read-only, preserve
the original byte-authenticated scope payload, and reject invalid seasons.
"""
import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from onboarding_plan import (  # noqa: E402
    WorkflowError,
    frozen_complete_institutional_scope_authority,
    stage2_program_for_planning,
)
from program_history import valid_season_label  # noqa: E402


RESEARCH_BASE = "36b8e829e7e5ffde7390ec7ef00816cda3d7f663"


def make_grand_canyon_scope(repo: Path, inception: str):
    """Create the actual Grand Canyon scope shape with its exact hash guard."""
    payload = {
        "schema_version": 1,
        "kind": "COMPLETE_INSTITUTIONAL_RESEARCH_SCOPE_V1",
        "school_key": "grand-canyon",
        "research_base_sha": RESEARCH_BASE,
        "program_inception_season": inception,
        "top_level_scope": "2013-14+",
        "publication_universe": "INCEPTION_THROUGH_PRESENT",
        "transition_mode": "FROZEN_SUCCESSOR",
        "parent_artifact_sha256": "9" * 64,
        "preservation_rule": "PRESERVE_ACCEPTED_PARENT_WORK_EXCEPT_GENUINE_CONTRADICTION",
    }
    fence = chr(96) * 3
    source_notes = (
        "# Grand Canyon source notes\n\n"
        "## Complete institutional Research scope\n\n"
        "The following structured scope authority was carried from Research.\n\n"
        + fence + "json\n"
        + json.dumps(payload, indent=2, sort_keys=True)
        + "\n" + fence + "\n\n"
        "## Durable source register\n"
    )
    notes = repo / "schools" / "grand-canyon" / "source-notes.md"
    notes.parent.mkdir(parents=True)
    raw = source_notes.encode("utf-8")
    notes.write_bytes(raw)
    freeze = {
        "status": "INTEGRATION_FROZEN",
        "school_key": "grand-canyon",
        "research_base_sha": RESEARCH_BASE,
        "package_member_sha256": {
            "source-notes.md": hashlib.sha256(raw).hexdigest()
        },
    }
    frozen = repo / ".onboarding" / "grand-canyon" / "integration-freeze.json"
    frozen.parent.mkdir(parents=True)
    frozen.write_text(json.dumps(freeze), encoding="utf-8")
    return notes, raw


class Stage2InceptionSeasonCompatibilityTests(unittest.TestCase):
    def test_valid_short_and_long_seasons_normalize_without_mutating_freeze(self):
        for literal, normalized in (
            ("1949-50", "1949-1950"),
            ("1999-00", "1999-2000"),
            ("2000-01", "2000-2001"),
            ("1949-1950", "1949-1950"),
        ):
            with self.subTest(literal=literal), tempfile.TemporaryDirectory() as tmp:
                repo = Path(tmp)
                notes, raw_notes = make_grand_canyon_scope(repo, literal)
                authority = frozen_complete_institutional_scope_authority(
                    repo, "grand-canyon"
                )
                self.assertEqual(authority["program_inception_season"], normalized)
                self.assertEqual(authority["top_level_scope"], "2013-14+")
                self.assertTrue(valid_season_label(normalized))

                program = {
                    "program_key": "grand-canyon",
                    "public_page_enabled": "No",
                    "program_inception_season": "",
                    "history_coverage_status": "UNMIGRATED",
                    "history_start_season": "2013-2014",
                    "history_scope_status": "OWNER_CONFIRMED",
                    "history_scope_basis": "TOP_LEVEL_INTERVALS",
                    "history_scope_intervals": "2013-14+",
                }
                projection = stage2_program_for_planning(
                    repo, "grand-canyon", program
                )
                self.assertEqual(projection["program_inception_season"], normalized)
                self.assertEqual(
                    projection["history_coverage_status"], "COMPLETE_INSTITUTIONAL"
                )
                self.assertEqual(program["program_inception_season"], "")
                self.assertEqual(program["history_coverage_status"], "UNMIGRATED")
                self.assertEqual(notes.read_bytes(), raw_notes)

    def test_nonconsecutive_or_malformed_inception_fails_closed(self):
        for invalid in ("1949-49", "1949-51", "1949-1951", "2000-00", "", "1949"):
            with self.subTest(invalid=invalid), tempfile.TemporaryDirectory() as tmp:
                repo = Path(tmp)
                make_grand_canyon_scope(repo, invalid)
                with self.assertRaisesRegex(
                    WorkflowError, "invalid program inception season"
                ):
                    frozen_complete_institutional_scope_authority(
                        repo, "grand-canyon"
                    )

    def test_mutated_source_notes_still_fail_freeze_hash_guard(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            notes, _ = make_grand_canyon_scope(repo, "1949-50")
            notes.write_text(
                notes.read_text(encoding="utf-8") + "\nchanged\n",
                encoding="utf-8",
            )
            with self.assertRaisesRegex(
                WorkflowError, "does not match frozen source-notes.md"
            ):
                frozen_complete_institutional_scope_authority(
                    repo, "grand-canyon"
                )


class Stage2DisplaySuccessorCandidateRouteTests(unittest.TestCase):
    def test_real_school_replay_binds_intervening_key_rebase(self):
        workflow = (
            ROOT / ".github/workflows/stage2-candidate-runtime-rehearsal.yml"
        ).read_text(encoding="utf-8")
        section = workflow.split(
            "      - name: Replay live census after opponent-display normalization",
            1,
        )[1].split(
            "      - name: Require control and actual PR head remained fixed",
            1,
        )[0]
        self.assertIn("stage2_current_program_key_rebase_successor_path", section)
        self.assertIn("stage2_current_program_key_rebase_successor_sha256", section)
        self.assertIn("original_display_request.get(", section)
        self.assertIn("verify_phase0_authority(", section)
        self.assertIn("validate_candidate_scope(changed_paths)", section)
        self.assertIn("result['stage2_status'] == 'CAPABILITY_CENSUS_READY'", section)


class Stage2RegisteredKeyGitContextTests(unittest.TestCase):
    def test_key_successor_proof_receives_explicit_control_checkout(self):
        # Regresses the original failure in actual Grand Canyon candidate CI:
        # a cwd-less 'git show <control SHA>:<successor>' outside a repository.
        import remote_implementation_stage2_key_rebase as key

        control_checkout = Path("/tmp/verified-stage2-control-checkout")
        request = {
            "school_key": "grand-canyon",
            "stage2_current_program_key_rebase_successor": {
                "path": "immutable/successor.json",
                "sha256": "a" * 64,
            },
        }
        with patch.object(
            key, "_read_bound_successor",
            return_value={"prepared_commit_sha": "b" * 40},
        ) as read:
            result = key.verify_registered_key_successor(
                request,
                "c" * 40,
                phase0_sha="d" * 40,
                source_repo=control_checkout,
            )
        read.assert_called_once_with(
            request,
            "c" * 40,
            base_sha="d" * 40,
            require_verified=True,
            source_repo=control_checkout,
        )
        self.assertEqual(result["target_sha"], "b" * 40)

    def test_census_forwards_explicit_checkout_to_key_verifier(self):
        source = (
            ROOT / "tools/remote_implementation_stage2_census.py"
        ).read_text(encoding="utf-8")
        self.assertIn(
            "request, control_commit, phase0_sha=phase0_target_sha,"
            "\n            source_repo=source_repo,",
            source,
        )

    def test_candidate_rehearsal_pins_fetched_school_target(self):
        workflow = (
            ROOT / ".github/workflows/stage2-candidate-runtime-rehearsal.yml"
        ).read_text(encoding="utf-8")
        section = workflow.split(
            "      - name: Replay live census after opponent-display normalization",
            1,
        )[1].split(
            "      - name: Require control and actual PR head remained fixed",
            1,
        )[0]
        self.assertIn("target_cache_ref = 'refs/remotes/origin/stage2-display-candidate'", section)
        self.assertIn("assert fetched_target == request['target_sha']", section)


if __name__ == "__main__":
    unittest.main()
