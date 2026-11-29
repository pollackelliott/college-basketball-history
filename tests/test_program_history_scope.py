import csv
import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"
sys.path.insert(0, str(TOOLS))

import build_site_data  # noqa: E402
import onboard_school  # noqa: E402
import validate_data  # noqa: E402
from onboarding_plan import (  # noqa: E402
    WorkflowError,
    frozen_complete_institutional_scope_authority,
    prepare_publication_coverage_transition,
    prepare_pre_ingest_complete_institutional_coverage,
    stage2_program_for_planning,
)
from integration_freeze_guard import (  # noqa: E402
    build_source_game_semantic_snapshot,
    semantic_snapshot_sha256,
)
from game_assertion_store import read_game_assertions  # noqa: E402
from program_history import (  # noqa: E402
    BEST_FINISH_LABELS,
    accomplishment_row_issues,
    derive_ncaa_accomplishments,
    history_scope_errors,
    partition_source_rows,
    partition_stage2_source_rows,
    scope_canonical_games,
    publication_history_games,
    season_is_in_scope,
    season_is_published_history,
    trim_conference_history,
)


def canonical_game(
    game_id,
    season,
    team_a="program-a",
    team_b="program-b",
    game_type="REGULAR_SEASON",
    round_name="",
    winner="program-a",
    game_date="",
):
    return {
        "canonical_game_id": game_id,
        "season_label": season,
        "game_date": game_date,
        "date_precision": "EXACT" if game_date else "SEASON",
        "team_a_key": team_a,
        "team_b_key": team_b,
        "team_a_score": "70",
        "team_b_score": "60",
        "result_winner_team_key": winner,
        "overtime_periods": "0",
        "site_type": "UNKNOWN",
        "designated_home_team_key": "",
        "venue_key": "",
        "site_city": "",
        "site_state": "",
        "game_type": game_type,
        "postseason_round": round_name,
        "administrative_status": "",
        "administrative_note": "",
    }


def complete_institutional_scope_repo(
    root: Path,
    *,
    school_key: str = "program-a",
    inception: str = "1966-1967",
    top_level_scope: str = "1978-79+",
) -> Path:
    payload = {
        "schema_version": 1,
        "kind": "COMPLETE_INSTITUTIONAL_RESEARCH_SCOPE_V1",
        "school_key": school_key,
        "research_base_sha": "a" * 40,
        "program_inception_season": inception,
        "top_level_scope": top_level_scope,
        "publication_universe": "INCEPTION_THROUGH_PRESENT",
        "transition_mode": "IN_PROGRESS_RETROFIT",
        "parent_artifact_sha256": "b" * 64,
        "preservation_rule": (
            "PRESERVE_ACCEPTED_PARENT_WORK_EXCEPT_GENUINE_CONTRADICTION"
        ),
    }
    source_notes = (
        f"# {school_key} source notes\n\n"
        "## Complete institutional Research scope\n\n"
        "The following structured scope authority was carried from the Research checkpoint.\n\n"
        "```json\n"
        + json.dumps(payload, indent=2, sort_keys=True)
        + "\n```\n"
    )
    notes_path = root / "schools" / school_key / "source-notes.md"
    notes_path.parent.mkdir(parents=True, exist_ok=True)
    notes_path.write_text(source_notes, encoding="utf-8")

    freeze = {
        "status": "INTEGRATION_FROZEN",
        "school_key": school_key,
        "research_base_sha": "a" * 40,
        "package_member_sha256": {
            "source-notes.md": hashlib.sha256(source_notes.encode()).hexdigest(),
        },
    }
    freeze_path = root / ".onboarding" / school_key / "integration-freeze.json"
    freeze_path.parent.mkdir(parents=True, exist_ok=True)
    freeze_path.write_text(json.dumps(freeze), encoding="utf-8")
    return notes_path


class ProgramHistoryScopeTests(unittest.TestCase):
    def _ordinary_freeze_fixture(self, repo: Path) -> bytes:
        complete_institutional_scope_repo(repo)
        school = repo / "schools" / "program-a"
        source_games = school / "source-games.csv"
        source_games.write_text(
            "source_game_id,season_label\n"
            "PROGRAM-A-1,1966-1967\n",
            encoding="utf-8",
        )
        for name in (
            "conferences.csv",
            "notes.md",
            "opponents.csv",
            "venues.csv",
        ):
            (school / name).write_text(f"{name} fixture\n", encoding="utf-8")
        snapshot = build_source_game_semantic_snapshot(source_games)
        member_hashes = {
            name: hashlib.sha256((school / name).read_bytes()).hexdigest()
            for name in (
                "conferences.csv",
                "notes.md",
                "opponents.csv",
                "source-games.csv",
                "source-notes.md",
                "venues.csv",
            )
        }
        manifest = {
            "schema_version": 2,
            "school_key": "program-a",
            "status": "INTEGRATION_FROZEN",
            "research_base_sha": "a" * 40,
            "integration_base_sha": "c" * 40,
            "origin_main_sha": "d" * 40,
            "research_zip_sha256": "e" * 64,
            "package_member_sha256": member_hashes,
            "source_game_semantic_guard": {
                "schema_version": 1,
                "snapshot_sha256": semantic_snapshot_sha256(snapshot),
                "snapshot": snapshot,
            },
            "venue_mapping": [],
            "program_alias_mapping": [],
            "conference_mapping": [],
            "conference_reconciliation": None,
            "venue_reconciliation": None,
            "history_scope": {
                "history_start_season": "1978-1979",
                "history_scope_status": "OWNER_CONFIRMED",
                "history_scope_basis": "FIRST_TOP_LEVEL_SEASON",
                "history_scope_intervals": "",
                "history_scope_notes": "fixture",
                "top_level_scope_reference": {},
            },
        }
        payload = (
            json.dumps(manifest, indent=2, sort_keys=True) + "\n"
        ).encode("utf-8")
        freeze = (
            repo
            / ".onboarding"
            / "program-a"
            / "integration-freeze.json"
        )
        freeze.write_bytes(payload)
        return payload

    def test_ordinary_integration_freeze_transport_authenticates_complete_scope_authority(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            expected = self._ordinary_freeze_fixture(repo)

            actual = onboard_school._validated_ordinary_integration_freeze_bytes(
                repo,
                "program-a",
            )

            self.assertEqual(actual, expected)

    def test_ordinary_integration_freeze_transport_rejects_changed_source_notes(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            self._ordinary_freeze_fixture(repo)
            source_notes = repo / "schools" / "program-a" / "source-notes.md"
            source_notes.write_text(
                source_notes.read_text(encoding="utf-8") + "\ntampered\n",
                encoding="utf-8",
            )

            with self.assertRaisesRegex(
                WorkflowError,
                r"ordinary Integration Freeze package member changed: source-notes\.md",
            ):
                onboard_school._validated_ordinary_integration_freeze_bytes(
                    repo,
                    "program-a",
                )

    def test_ordinary_integration_freeze_transport_declines_wrong_kind(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            self._ordinary_freeze_fixture(repo)
            freeze = repo / ".onboarding/program-a/integration-freeze.json"
            manifest = json.loads(freeze.read_text(encoding="utf-8"))
            manifest["kind"] = "UNTRUSTED"
            freeze.write_text(json.dumps(manifest), encoding="utf-8")

            self.assertIsNone(
                onboard_school._validated_ordinary_integration_freeze_bytes(
                    repo,
                    "program-a",
                )
            )

    def test_ordinary_integration_freeze_transport_declines_nonordinary_workflow_kind(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            self._ordinary_freeze_fixture(repo)
            freeze = repo / ".onboarding/program-a/integration-freeze.json"
            manifest = json.loads(freeze.read_text(encoding="utf-8"))
            manifest["workflow_kind"] = "NEW_SCHOOL"
            freeze.write_text(json.dumps(manifest), encoding="utf-8")

            self.assertIsNone(
                onboard_school._validated_ordinary_integration_freeze_bytes(
                    repo,
                    "program-a",
                )
            )

    def test_ordinary_integration_freeze_transport_rejects_malformed_authenticated_schema(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            self._ordinary_freeze_fixture(repo)
            freeze = repo / ".onboarding/program-a/integration-freeze.json"
            manifest = json.loads(freeze.read_text(encoding="utf-8"))
            manifest["schema_version"] = 1
            freeze.write_text(json.dumps(manifest), encoding="utf-8")

            with self.assertRaisesRegex(
                WorkflowError,
                "invalid ordinary Integration Freeze identity/status",
            ):
                onboard_school._validated_ordinary_integration_freeze_bytes(
                    repo,
                    "program-a",
                )

    def test_ordinary_integration_freeze_transport_rejects_changed_immutable_member(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            self._ordinary_freeze_fixture(repo)
            notes = repo / "schools/program-a/notes.md"
            notes.write_text("changed\n", encoding="utf-8")

            with self.assertRaisesRegex(
                WorkflowError,
                "package member changed: notes.csv|package member changed: notes.md",
            ):
                onboard_school._validated_ordinary_integration_freeze_bytes(
                    repo,
                    "program-a",
                )

    def test_owner_scope_is_required_before_target_ingestion(self):
        missing = {
            "history_start_season": "",
            "history_scope_status": "",
            "history_scope_basis": "",
        }
        self.assertTrue(history_scope_errors(missing, required=True))
        confirmed = {
            "history_start_season": "2000-2001",
            "history_scope_status": "OWNER_CONFIRMED",
            "history_scope_basis": "FIRST_TOP_LEVEL_SEASON",
        }
        self.assertEqual(history_scope_errors(confirmed, required=True), [])

    def test_interrupted_scope_excludes_mid_history_reciprocal_games(self):
        intervals = "1948-49..1952-53|1954-55..1970-71|1985-86+"
        games = [
            canonical_game("CBBG-A", "1952-1953"),
            canonical_game("CBBG-B", "1953-1954"),
            canonical_game("CBBG-C", "1954-1955"),
            canonical_game("CBBG-D", "1979-1980"),
            canonical_game("CBBG-E", "1985-1986"),
        ]
        scoped = scope_canonical_games(
            games,
            "program-a",
            "1948-1949",
            intervals,
        )
        self.assertEqual(
            [game["canonical_game_id"] for game in scoped],
            ["CBBG-A", "CBBG-C", "CBBG-E"],
        )

    def test_interrupted_scope_partitions_mid_history_source_rows(self):
        intervals = "1948-49..1952-53|1954-55..1970-71|1985-86+"
        rows = [
            {"season_label": "1952-1953", "raw_text": "accepted"},
            {"season_label": "1953-1954", "raw_text": "gap"},
            {"season_label": "1979-1980", "raw_text": "gap"},
            {"season_label": "1985-1986", "raw_text": "accepted"},
        ]
        in_scope, outside_scope = partition_source_rows(
            rows,
            "1948-1949",
            intervals,
        )
        self.assertEqual(
            [row["raw_text"] for row in in_scope],
            ["accepted", "accepted"],
        )
        self.assertEqual(
            [row["raw_text"] for row in outside_scope],
            ["gap", "gap"],
        )

    def test_interrupted_scope_splits_public_conference_history(self):
        intervals = "1948-49..1952-53|1954-55..1970-71|1985-86+"
        source = [
            {
                "start_season": "1948-1949",
                "end_season": "",
                "conference_key": "independent",
            }
        ]
        public = trim_conference_history(
            source,
            "1948-1949",
            intervals,
        )
        self.assertEqual(
            [(row["start_season"], row["end_season"]) for row in public],
            [
                ("1948-1949", "1952-1953"),
                ("1954-1955", "1970-1971"),
                ("1985-1986", ""),
            ],
        )
        self.assertEqual(source[0]["end_season"], "")

    def test_interval_scope_validation_requires_matching_first_interval(self):
        confirmed = {
            "history_start_season": "1948-1949",
            "history_scope_status": "OWNER_CONFIRMED",
            "history_scope_basis": "TOP_LEVEL_INTERVALS",
            "history_scope_intervals": (
                "1948-49..1952-53|1954-55..1970-71|1985-86+"
            ),
        }
        self.assertEqual(history_scope_errors(confirmed, required=True), [])

        mismatched = dict(confirmed)
        mismatched["history_start_season"] = "1954-1955"
        self.assertIn(
            "history_start_season must equal the first accepted interval start",
            history_scope_errors(mismatched, required=True),
        )

    def test_one_game_can_be_out_of_scope_for_a_and_in_scope_for_b(self):
        game = canonical_game("CBBG-OLD", "1999-2000")
        self.assertEqual(
            scope_canonical_games([game], "program-a", "2000-2001"), []
        )
        self.assertEqual(
            scope_canonical_games([game], "program-b", "1990-1991"), [game]
        )

    def test_ingest_partition_preserves_pre_cutoff_source_evidence(self):
        old = {"season_label": "1999-2000", "raw_text": "preserve me"}
        current = {"season_label": "2000-2001", "raw_text": "in scope"}
        in_scope, pre_cutoff = partition_source_rows(
            [old, current], "2000-2001"
        )
        self.assertEqual(in_scope, [current])
        self.assertEqual(pre_cutoff, [old])
        self.assertEqual(old["raw_text"], "preserve me")

    def test_stage2_unmigrated_inception_scope_uses_settled_inception_compatibility(self):
        before = {
            "source_game_id": "BEFORE",
            "season_label": "1903-1904",
        }
        inception = {
            "source_game_id": "INCEPTION",
            "season_label": "1904-1905",
        }
        current = {
            "source_game_id": "CURRENT",
            "season_label": "2025-2026",
        }
        program = {
            "program_key": "program-a",
            "public_page_enabled": "No",
            "program_inception_season": "",
            "history_coverage_status": "UNMIGRATED",
            "history_start_season": "1904-1905",
            "history_scope_status": "OWNER_CONFIRMED",
            "history_scope_basis": "ALWAYS_TOP_LEVEL_FROM_INCEPTION",
            "history_scope_intervals": "",
        }

        published, unpublished, top_level_rows = partition_stage2_source_rows(
            [before, inception, current],
            program,
        )

        self.assertEqual(published, [inception, current])
        self.assertEqual(unpublished, [before])
        self.assertEqual(top_level_rows, [inception, current])

    def test_stage2_unmigrated_non_inception_scope_uses_frozen_complete_authority(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            complete_institutional_scope_repo(repo)
            program = {
                "program_key": "program-a",
                "public_page_enabled": "No",
                "program_inception_season": "",
                "history_coverage_status": "UNMIGRATED",
                "history_start_season": "1978-1979",
                "history_scope_status": "OWNER_CONFIRMED",
                "history_scope_basis": "FIRST_TOP_LEVEL_SEASON",
                "history_scope_intervals": "",
            }

            planning_program = stage2_program_for_planning(
                repo,
                "program-a",
                program,
            )
            published, unpublished, top_level_rows = partition_stage2_source_rows(
                [
                    {"source_game_id": "EARLY", "season_label": "1966-1967"},
                    {"source_game_id": "TOP", "season_label": "1978-1979"},
                ],
                planning_program,
            )

            self.assertEqual(
                planning_program["program_inception_season"],
                "1966-1967",
            )
            self.assertEqual(
                planning_program["history_coverage_status"],
                "COMPLETE_INSTITUTIONAL",
            )
            self.assertEqual(
                [row["source_game_id"] for row in published],
                ["EARLY", "TOP"],
            )
            self.assertEqual(unpublished, [])
            self.assertEqual(
                [row["source_game_id"] for row in top_level_rows],
                ["TOP"],
            )
            self.assertEqual(program["history_coverage_status"], "UNMIGRATED")
            self.assertEqual(program["program_inception_season"], "")

    def test_frozen_short_inception_normalizes_without_changing_source(self):
        for literal, canonical in (
            ("1949-50", "1949-1950"),
            ("1999-00", "1999-2000"),
            ("2000-01", "2000-2001"),
        ):
            with self.subTest(literal=literal):
                with tempfile.TemporaryDirectory() as tmp:
                    repo = Path(tmp)
                    notes = complete_institutional_scope_repo(
                        repo, inception=literal, top_level_scope="2013-14+"
                    )
                    freeze = repo / ".onboarding/program-a/integration-freeze.json"
                    original_notes = notes.read_bytes()
                    original_freeze = freeze.read_bytes()
                    authority = frozen_complete_institutional_scope_authority(
                        repo, "program-a"
                    )
                    self.assertEqual(authority["program_inception_season"], canonical)
                    self.assertEqual(authority["top_level_scope"], "2013-14+")
                    self.assertIn(literal.encode(), original_notes)
                    self.assertEqual(notes.read_bytes(), original_notes)
                    self.assertEqual(freeze.read_bytes(), original_freeze)

    def test_frozen_short_inception_stage2_projection_preserves_scope(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            complete_institutional_scope_repo(
                repo, inception="1949-50", top_level_scope="2013-14+"
            )
            original = {
                "program_key": "program-a",
                "public_page_enabled": "No",
                "program_inception_season": "",
                "history_coverage_status": "UNMIGRATED",
                "history_start_season": "2013-2014",
                "history_scope_status": "OWNER_CONFIRMED",
                "history_scope_basis": "TOP_LEVEL_INTERVALS",
                "history_scope_intervals": "2013-14+",
            }
            projected = stage2_program_for_planning(repo, "program-a", original)
            self.assertEqual(projected["program_inception_season"], "1949-1950")
            self.assertEqual(projected["history_start_season"], "2013-2014")
            self.assertEqual(projected["history_scope_intervals"], "2013-14+")
            self.assertEqual(projected["history_coverage_status"], "COMPLETE_INSTITUTIONAL")
            games = [
                {"source_game_id": "BEFORE", "season_label": "1948-1949"},
                {"source_game_id": "FIRST", "season_label": "1949-1950"},
                {"source_game_id": "D1", "season_label": "2013-2014"},
            ]
            published, unpublished, top_level = partition_stage2_source_rows(
                games, projected
            )
            self.assertEqual([g["source_game_id"] for g in published], ["FIRST", "D1"])
            self.assertEqual([g["source_game_id"] for g in unpublished], ["BEFORE"])
            self.assertEqual([g["source_game_id"] for g in top_level], ["D1"])
            self.assertEqual(original["program_inception_season"], "")
            self.assertEqual(original["history_coverage_status"], "UNMIGRATED")

    def test_frozen_short_inception_preingest_stores_canonical_season(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            complete_institutional_scope_repo(
                repo, inception="1949-50", top_level_scope="2013-14+"
            )
            programs = self._write_program_registry_fixture(repo, {
                "program_key": "program-a",
                "public_page_enabled": "No",
                "program_inception_season": "",
                "history_coverage_status": "UNMIGRATED",
                "history_start_season": "2013-2014",
                "history_scope_status": "OWNER_CONFIRMED",
                "history_scope_basis": "TOP_LEVEL_INTERVALS",
                "history_scope_intervals": "2013-14+",
            })
            approved = {"school_key": "program-a", "decisions": [
                {"category": "publication", "decision": "ENABLE_PUBLIC_PAGE"}
            ]}
            result = prepare_pre_ingest_complete_institutional_coverage(
                repo, approved
            )
            with programs.open(encoding="utf-8", newline="") as stream:
                row = next(csv.DictReader(stream))
            self.assertEqual(result, {"complete_institutional_coverage_transitions": 1})
            self.assertEqual(row["program_inception_season"], "1949-1950")
            self.assertEqual(row["history_coverage_status"], "COMPLETE_INSTITUTIONAL")
            self.assertEqual(row["history_scope_intervals"], "2013-14+")
            self.assertEqual(row["public_page_enabled"], "No")

    def test_frozen_inception_rejects_nonconsecutive_or_invalid_season(self):
        for invalid in ("1949-51", "1949-1948", "1949-1951", "", "unknown"):
            with self.subTest(inception=invalid):
                with tempfile.TemporaryDirectory() as tmp:
                    repo = Path(tmp)
                    complete_institutional_scope_repo(repo, inception=invalid)
                    with self.assertRaisesRegex(
                        WorkflowError, "invalid program inception season"
                    ):
                        frozen_complete_institutional_scope_authority(
                            repo, "program-a"
                        )

    def test_complete_institutional_scope_authority_rejects_top_level_scope_conflict(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            complete_institutional_scope_repo(
                repo,
                top_level_scope="1979-80+",
            )
            program = {
                "program_key": "program-a",
                "public_page_enabled": "No",
                "program_inception_season": "",
                "history_coverage_status": "UNMIGRATED",
                "history_start_season": "1978-1979",
                "history_scope_status": "OWNER_CONFIRMED",
                "history_scope_basis": "FIRST_TOP_LEVEL_SEASON",
                "history_scope_intervals": "",
            }

            with self.assertRaisesRegex(
                WorkflowError,
                "top-level scope conflicts with accepted program scope",
            ):
                stage2_program_for_planning(repo, "program-a", program)

    def test_publication_transition_uses_frozen_complete_institutional_authority(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            complete_institutional_scope_repo(repo)
            program = {
                "program_key": "program-a",
                "public_page_enabled": "No",
                "program_inception_season": "",
                "history_coverage_status": "UNMIGRATED",
                "history_start_season": "1978-1979",
                "history_scope_status": "OWNER_CONFIRMED",
                "history_scope_basis": "FIRST_TOP_LEVEL_SEASON",
                "history_scope_intervals": "",
            }

            self.assertTrue(
                prepare_publication_coverage_transition(
                    program,
                    repo=repo,
                    school_key="program-a",
                )
            )
            self.assertEqual(program["program_inception_season"], "1966-1967")
            self.assertEqual(
                program["history_coverage_status"],
                "COMPLETE_INSTITUTIONAL",
            )

    def _write_program_registry_fixture(self, repo: Path, row: dict[str, str]) -> Path:
        path = repo / "data" / "reference" / "programs.csv"
        path.parent.mkdir(parents=True, exist_ok=True)
        fields = [
            "program_key",
            "public_page_enabled",
            "program_inception_season",
            "history_coverage_status",
            "history_start_season",
            "history_scope_status",
            "history_scope_basis",
            "history_scope_intervals",
        ]
        with path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
            writer.writeheader()
            writer.writerow({field: row.get(field, "") for field in fields})
        return path

    def test_pre_ingest_complete_institutional_coverage_uses_frozen_authority(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            complete_institutional_scope_repo(repo)
            programs_path = self._write_program_registry_fixture(
                repo,
                {
                    "program_key": "program-a",
                    "public_page_enabled": "No",
                    "program_inception_season": "",
                    "history_coverage_status": "UNMIGRATED",
                    "history_start_season": "1978-1979",
                    "history_scope_status": "OWNER_CONFIRMED",
                    "history_scope_basis": "FIRST_TOP_LEVEL_SEASON",
                    "history_scope_intervals": "",
                },
            )
            approved = {
                "school_key": "program-a",
                "decisions": [
                    {
                        "category": "publication",
                        "decision": "ENABLE_PUBLIC_PAGE",
                    }
                ],
            }

            counts = prepare_pre_ingest_complete_institutional_coverage(
                repo,
                approved,
            )
            with programs_path.open(encoding="utf-8", newline="") as handle:
                program = next(csv.DictReader(handle))

            self.assertEqual(
                counts,
                {"complete_institutional_coverage_transitions": 1},
            )
            self.assertEqual(
                program["history_coverage_status"],
                "COMPLETE_INSTITUTIONAL",
            )
            self.assertEqual(
                program["program_inception_season"],
                "1966-1967",
            )
            self.assertEqual(program["public_page_enabled"], "No")

    def test_pre_ingest_complete_institutional_coverage_keeps_disabled_program_unmigrated(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            complete_institutional_scope_repo(repo)
            programs_path = self._write_program_registry_fixture(
                repo,
                {
                    "program_key": "program-a",
                    "public_page_enabled": "No",
                    "program_inception_season": "",
                    "history_coverage_status": "UNMIGRATED",
                    "history_start_season": "1978-1979",
                    "history_scope_status": "OWNER_CONFIRMED",
                    "history_scope_basis": "FIRST_TOP_LEVEL_SEASON",
                    "history_scope_intervals": "",
                },
            )
            approved = {
                "school_key": "program-a",
                "decisions": [
                    {
                        "category": "publication",
                        "decision": "KEEP_DISABLED",
                    }
                ],
            }

            counts = prepare_pre_ingest_complete_institutional_coverage(
                repo,
                approved,
            )
            with programs_path.open(encoding="utf-8", newline="") as handle:
                program = next(csv.DictReader(handle))

            self.assertEqual(counts, {})
            self.assertEqual(program["history_coverage_status"], "UNMIGRATED")
            self.assertEqual(program["program_inception_season"], "")
            self.assertEqual(program["public_page_enabled"], "No")

    def test_pre_ingest_complete_institutional_coverage_rejects_scope_conflict(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            complete_institutional_scope_repo(
                repo,
                top_level_scope="1979-80+",
            )
            self._write_program_registry_fixture(
                repo,
                {
                    "program_key": "program-a",
                    "public_page_enabled": "No",
                    "program_inception_season": "",
                    "history_coverage_status": "UNMIGRATED",
                    "history_start_season": "1978-1979",
                    "history_scope_status": "OWNER_CONFIRMED",
                    "history_scope_basis": "FIRST_TOP_LEVEL_SEASON",
                    "history_scope_intervals": "",
                },
            )
            approved = {
                "school_key": "program-a",
                "decisions": [
                    {
                        "category": "publication",
                        "decision": "ENABLE_PUBLIC_PAGE",
                    }
                ],
            }

            with self.assertRaisesRegex(
                WorkflowError,
                "top-level scope conflicts with accepted program scope",
            ):
                prepare_pre_ingest_complete_institutional_coverage(
                    repo,
                    approved,
                )

    def test_complete_institutional_scope_authority_requires_frozen_source_notes(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            notes_path = complete_institutional_scope_repo(repo)
            notes_path.write_text(
                notes_path.read_text(encoding="utf-8") + "\nchanged\n",
                encoding="utf-8",
            )

            with self.assertRaisesRegex(
                WorkflowError,
                "does not match frozen source-notes.md",
            ):
                frozen_complete_institutional_scope_authority(
                    repo,
                    "program-a",
                )

    def test_stage2_unmigrated_non_inception_scope_remains_unpublished(self):
        row = {"source_game_id": "ROW", "season_label": "1978-1979"}
        program = {
            "program_key": "program-a",
            "public_page_enabled": "No",
            "program_inception_season": "",
            "history_coverage_status": "UNMIGRATED",
            "history_start_season": "1978-1979",
            "history_scope_status": "OWNER_CONFIRMED",
            "history_scope_basis": "FIRST_TOP_LEVEL_SEASON",
            "history_scope_intervals": "",
        }

        published, unpublished, top_level_rows = partition_stage2_source_rows(
            [row],
            program,
        )

        self.assertEqual(published, [])
        self.assertEqual(unpublished, [row])
        self.assertEqual(top_level_rows, [])

    def test_publication_transition_migrates_settled_unmigrated_inception_scope(self):
        program = {
            "program_inception_season": "",
            "history_coverage_status": "UNMIGRATED",
            "history_start_season": "1904-1905",
            "history_scope_status": "OWNER_CONFIRMED",
            "history_scope_basis": "ALWAYS_TOP_LEVEL_FROM_INCEPTION",
            "history_scope_intervals": "",
        }

        self.assertTrue(prepare_publication_coverage_transition(program))
        self.assertEqual(program["program_inception_season"], "1904-1905")
        self.assertEqual(program["history_coverage_status"], "COMPLETE_INSTITUTIONAL")

    def test_publication_transition_refuses_unmigrated_non_inception_scope(self):
        program = {
            "program_inception_season": "",
            "history_coverage_status": "UNMIGRATED",
            "history_start_season": "1978-1979",
            "history_scope_status": "OWNER_CONFIRMED",
            "history_scope_basis": "FIRST_TOP_LEVEL_SEASON",
            "history_scope_intervals": "",
        }

        with self.assertRaisesRegex(
            WorkflowError,
            "without settled ALWAYS_TOP_LEVEL_FROM_INCEPTION authority",
        ):
            prepare_publication_coverage_transition(program)

    def test_stage2_complete_institutional_uses_publication_coverage_without_broadening_top_level(self):
        early = {
            "source_game_id": "EARLY",
            "season_label": "1966-1967",
            "raw_text": "institutional history",
        }
        top_level = {
            "source_game_id": "TOP",
            "season_label": "1978-1979",
            "raw_text": "top-level history",
        }
        program = {
            "program_key": "program-a",
            "program_inception_season": "1966-1967",
            "history_coverage_status": "COMPLETE_INSTITUTIONAL",
            "history_start_season": "1978-1979",
            "history_scope_intervals": "",
        }

        published, unpublished, top_level_rows = partition_stage2_source_rows(
            [early, top_level],
            program,
        )

        self.assertEqual(published, [early, top_level])
        self.assertEqual(unpublished, [])
        self.assertEqual(top_level_rows, [top_level])

    def test_stage2_transitional_missing_coverage_status_preserves_legacy_partition(self):
        early = {
            "source_game_id": "EARLY",
            "season_label": "1966-1967",
        }
        top_level = {
            "source_game_id": "TOP",
            "season_label": "1978-1979",
        }
        program = {
            "program_key": "program-a",
            "history_start_season": "1978-1979",
            "history_scope_intervals": "",
        }

        published, unpublished, top_level_rows = partition_stage2_source_rows(
            [early, top_level],
            program,
        )

        self.assertEqual(published, [top_level])
        self.assertEqual(unpublished, [early])
        self.assertEqual(top_level_rows, [top_level])

    def test_stage2_legacy_top_level_only_preserves_legacy_source_partition(self):
        early = {
            "source_game_id": "EARLY",
            "season_label": "1966-1967",
            "raw_text": "preserved outside publication",
        }
        top_level = {
            "source_game_id": "TOP",
            "season_label": "1978-1979",
            "raw_text": "published top-level history",
        }
        program = {
            "program_key": "program-a",
            "program_inception_season": "1966-1967",
            "history_coverage_status": "LEGACY_TOP_LEVEL_ONLY",
            "history_start_season": "1978-1979",
            "history_scope_intervals": "",
        }

        published, unpublished, top_level_rows = partition_stage2_source_rows(
            [early, top_level],
            program,
        )

        self.assertEqual(published, [top_level])
        self.assertEqual(unpublished, [early])
        self.assertEqual(top_level_rows, [top_level])

    def test_generated_complete_institutional_history_may_precede_top_level_scope(self):
        program = {
            "program_key": "program-a",
            "public_page_enabled": "Yes",
            "program_inception_season": "1966-1967",
            "history_coverage_status": "COMPLETE_INSTITUTIONAL",
            "history_start_season": "1978-1979",
            "history_scope_intervals": "",
        }
        document = {
            "program": {
                "history_start_season": "1978-1979",
                "published_history_start_season": "1966-1967",
            },
            "games": [
                {
                    "canonical_game_id": "CBBG-EARLY",
                    "season_label": "1966-1967",
                },
                {
                    "canonical_game_id": "CBBG-TOP",
                    "season_label": "1978-1979",
                },
            ],
            "conference_history": [
                {
                    "start_season": "1966-1967",
                    "conference_key": "",
                    "classification": "NON_D1_CLASSIFICATION",
                },
                {
                    "start_season": "1978-1979",
                    "conference_key": "independent",
                },
            ],
        }

        self.assertEqual(
            validate_data.generated_publication_scope_errors(program, document),
            [],
        )

    def test_generated_complete_institutional_history_rejects_pre_inception_rows(self):
        program = {
            "program_key": "program-a",
            "public_page_enabled": "Yes",
            "program_inception_season": "1966-1967",
            "history_coverage_status": "COMPLETE_INSTITUTIONAL",
            "history_start_season": "1978-1979",
            "history_scope_intervals": "",
        }
        document = {
            "program": {"history_start_season": "1978-1979"},
            "games": [
                {
                    "canonical_game_id": "CBBG-TOO-EARLY",
                    "season_label": "1965-1966",
                }
            ],
            "conference_history": [
                {
                    "start_season": "1965-1966",
                    "conference_key": "",
                }
            ],
        }

        errors = validate_data.generated_publication_scope_errors(program, document)
        self.assertTrue(
            any("generated public games precede publication coverage" in e for e in errors)
        )
        self.assertTrue(
            any("conference history precedes publication coverage" in e for e in errors)
        )

    def test_records_and_opponents_use_only_scoped_games(self):
        old = canonical_game("CBBG-OLD", "1999-2000", winner="program-b")
        current = canonical_game("CBBG-NEW", "2000-2001")
        scoped = scope_canonical_games(
            [old, current], "program-a", "2000-2001"
        )
        perspective = [
            build_site_data.perspective_game(
                game,
                "program-a",
                {"program-b": "Program B"},
                {},
                {},
            )
            for game in scoped
        ]
        self.assertEqual(build_site_data.record_from_games(perspective)["wins"], 1)
        self.assertEqual({game["opponent_key"] for game in perspective}, {"program-b"})
        self.assertEqual(len(perspective), 1)

    def test_public_conference_history_is_clipped_without_mutating_source(self):
        source = [
            {"start_season": "1990-1991", "end_season": "2004-2005", "conference_key": "old"},
            {"start_season": "2005-2006", "end_season": "", "conference_key": "new"},
        ]
        public = trim_conference_history(source, "2000-2001")
        self.assertEqual(public[0]["start_season"], "2000-2001")
        self.assertEqual(source[0]["start_season"], "1990-1991")

    def _assert_games_outside_publication_history_are_reciprocal_only(
        self, repo_root: Path
    ) -> None:
        with (repo_root / "data/reference/programs.csv").open(
            encoding="utf-8-sig", newline=""
        ) as f:
            programs = {
                row["program_key"]: row for row in csv.DictReader(f)
            }
        with (repo_root / "data/canonical/games.csv").open(
            encoding="utf-8-sig", newline=""
        ) as f:
            games = list(csv.DictReader(f))
        _, assertions = read_game_assertions(repo_root)

        assertion_sources = {}
        for assertion in assertions:
            assertion_sources.setdefault(
                assertion["canonical_game_id"], set()
            ).add(assertion["source_program_key"])

        public_keys = [
            key
            for key, row in programs.items()
            if row["public_page_enabled"] == "Yes"
        ]
        for key in public_keys:
            start = programs[key]["history_start_season"]
            intervals = programs[key].get("history_scope_intervals", "").strip()
            all_games = [
                game
                for game in games
                if key in {game["team_a_key"], game["team_b_key"]}
            ]
            scoped = scope_canonical_games(
                all_games,
                key,
                start,
                intervals,
            )
            scoped_ids = {game["canonical_game_id"] for game in scoped}
            published_ids = {
                game["canonical_game_id"] for game in publication_history_games(
                    all_games, key, programs[key],
                )
            }
            self.assertTrue(scoped_ids <= published_ids, key)
            excluded = [
                game for game in all_games
                if game["canonical_game_id"] not in published_ids
            ]
            for game in excluded:
                self.assertFalse(
                    season_is_published_history(
                        game["season_label"], programs[key],
                    ),
                    key,
                )
                sources = assertion_sources.get(game["canonical_game_id"], set())
                self.assertNotIn(key, sources, game["canonical_game_id"])
                self.assertTrue(sources, game["canonical_game_id"])

    def _write_publication_history_reciprocal_fixture(
        self,
        repo_root: Path,
        *,
        assertion_source: str | None,
        shard_only: bool = True,
    ) -> None:
        def write_csv(
            path: Path,
            fieldnames: list[str],
            rows: list[dict[str, str]],
        ) -> None:
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("w", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(
                    handle,
                    fieldnames=fieldnames,
                    lineterminator="\n",
                )
                writer.writeheader()
                writer.writerows(rows)

        write_csv(
            repo_root / "data/reference/programs.csv",
            [
                "program_key",
                "public_page_enabled",
                "history_start_season",
                "history_scope_intervals",
                "history_coverage_status",
                "program_inception_season",
            ],
            [
                {
                    "program_key": "program-a",
                    "public_page_enabled": "Yes",
                    "history_start_season": "1970-1971",
                    "history_scope_intervals": "",
                    "history_coverage_status": "LEGACY_TOP_LEVEL_ONLY",
                    "program_inception_season": "",
                }
            ],
        )
        write_csv(
            repo_root / "data/canonical/games.csv",
            [
                "canonical_game_id",
                "season_label",
                "team_a_key",
                "team_b_key",
            ],
            [
                {
                    "canonical_game_id": "CBBG-EXCLUDED",
                    "season_label": "1965-1966",
                    "team_a_key": "program-a",
                    "team_b_key": "program-b",
                }
            ],
        )
        assertion_fields = [
            "assertion_id",
            "canonical_game_id",
            "source_program_key",
            "source_game_id",
        ]
        assertion_rows = (
            [
                {
                    "assertion_id": "ASSERT-1",
                    "canonical_game_id": "CBBG-EXCLUDED",
                    "source_program_key": assertion_source,
                    "source_game_id": "SOURCE-1",
                }
            ]
            if assertion_source is not None
            else []
        )
        write_csv(
            repo_root / "data/evidence/game-assertions.csv",
            assertion_fields,
            [] if shard_only else assertion_rows,
        )
        if shard_only and assertion_rows:
            write_csv(
                repo_root / "data/evidence/game-assertions-0002.csv",
                assertion_fields,
                assertion_rows,
            )

    def test_games_outside_publication_history_are_reciprocal_only(self):
        self._assert_games_outside_publication_history_are_reciprocal_only(ROOT)

    def test_publication_history_reciprocal_invariant_reads_numbered_assertion_shards(
        self,
    ):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            self._write_publication_history_reciprocal_fixture(
                repo,
                assertion_source="program-b",
            )
            self._assert_games_outside_publication_history_are_reciprocal_only(repo)

    def test_publication_history_reciprocal_invariant_fails_without_any_assertion(
        self,
    ):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            self._write_publication_history_reciprocal_fixture(
                repo,
                assertion_source=None,
            )
            with self.assertRaisesRegex(AssertionError, "CBBG-EXCLUDED"):
                self._assert_games_outside_publication_history_are_reciprocal_only(
                    repo
                )

    def test_publication_history_reciprocal_invariant_rejects_target_assertion(
        self,
    ):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            self._write_publication_history_reciprocal_fixture(
                repo,
                assertion_source="program-a",
            )
            with self.assertRaisesRegex(AssertionError, "CBBG-EXCLUDED"):
                self._assert_games_outside_publication_history_are_reciprocal_only(
                    repo
                )


class AccomplishmentTests(unittest.TestCase):
    def program(self, public=False):
        return {
            "history_start_season": "1990-1991",
            "public_page_enabled": "Yes" if public else "No",
        }

    def row(self, **changes):
        row = {
            "conference_regular_season_championships": "0",
            "conference_tournament_championships": "0",
            "ncaa_tournament_appearances": "0",
            "final_four_appearances": "0",
            "national_championships": "0",
            "best_finish_key": "",
            "best_finish_year": "",
            "verification_status": "OWNER_BASELINE_UNVERIFIED",
            "canonical_crosscheck_status": "NOT_CHECKED",
        }
        row.update(changes)
        return row

    def test_controlled_vocabulary(self):
        self.assertEqual(
            set(BEST_FINISH_LABELS),
            {
                "NATIONAL_CHAMPION",
                "NATIONAL_RUNNER_UP",
                "FINAL_FOUR",
                "ELITE_EIGHT",
                "SWEET_SIXTEEN",
                "ROUND_OF_32",
                "ROUND_OF_64",
                "PLAY_IN_ROUND",
            },
        )

    def test_zero_appearance_finish_rules(self):
        errors, _ = accomplishment_row_issues(
            self.row(best_finish_key="ROUND_OF_64"), self.program(), False
        )
        self.assertIn("zero NCAA appearances requires blank best_finish_key", errors)

    def test_disabled_under_review_missing_year_is_warning(self):
        errors, warnings = accomplishment_row_issues(
            self.row(
                ncaa_tournament_appearances="2",
                best_finish_key="ROUND_OF_64",
                verification_status="UNDER_REVIEW",
            ),
            self.program(),
            False,
        )
        self.assertEqual(errors, [])
        self.assertIn("positive NCAA appearances requires best_finish_year", warnings)

    def test_champion_and_runner_up_are_distinguished(self):
        runner = canonical_game(
            "CBBG-RUNNER",
            "2000-2001",
            game_type="NCAA_TOURNAMENT",
            round_name="Championship",
            winner="program-b",
            game_date="2001-04-02",
        )
        champion = canonical_game(
            "CBBG-CHAMPION",
            "2005-2006",
            game_type="NCAA_TOURNAMENT",
            round_name="Championship",
            winner="program-a",
            game_date="2006-04-03",
        )
        derived = derive_ncaa_accomplishments(
            [runner, champion], "program-a", "1990-1991"
        )
        self.assertEqual(derived["national_championships"], 1)
        self.assertEqual(derived["best_finish_key"], "NATIONAL_CHAMPION")

    def test_best_finish_year_is_most_recent_same_finish(self):
        games = [
            canonical_game(
                "CBBG-ONE",
                "2005-2006",
                game_type="NCAA_TOURNAMENT",
                round_name="Elite Eight",
                game_date="2006-03-25",
            ),
            canonical_game(
                "CBBG-TWO",
                "2010-2011",
                game_type="NCAA_TOURNAMENT",
                round_name="Elite Eight",
                game_date="2011-03-26",
            ),
        ]
        derived = derive_ncaa_accomplishments(
            games, "program-a", "1990-1991"
        )
        self.assertEqual(derived["best_finish_key"], "ELITE_EIGHT")
        self.assertEqual(derived["best_finish_year"], 2011)


if __name__ == "__main__":
    unittest.main()
