import csv
import io
import json
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"
sys.path.insert(0, str(TOOLS))

import all_history_expansion_freeze as freeze  # noqa: E402
import home_chronology_applicability as chronology_policy
from home_chronology_accounting import KIND, accounting_block
from all_history_expansion_freeze import (  # noqa: E402
    CORRECTION_QUESTION_FIELDS,
    EXCLUSION_FIELDS,
    MANIFEST_MEMBER,
    NON_D1_SCAN_FIELDS,
    OPPONENT_SUPPORT_FIELDS,
    PAYLOAD_MEMBERS,
    RESIDUAL_FIELDS,
    SEASON_ACCOUNTING_FIELDS,
    VENUE_SUPPORT_FIELDS,
    ExpansionFreezeError,
    authenticate_baseline,
    canonical_json_bytes,
    canonical_row_sha256,
    freeze_expansion,
    verify_expansion,
    write_deterministic_zip,
)


SOURCE_FIELDS = [
    "source_game_id",
    "source_program_key",
    "season_label",
    "game_date",
    "source_opponent_label",
    "normalized_opponent_key",
    "normalized_opponent_name",
    "team_score",
    "opponent_score",
    "played_result",
    "overtime_periods",
    "curated_site_type",
    "curated_venue_name",
    "city",
    "state",
    "curated_game_type",
    "curated_postseason_round",
    "event_or_tournament",
    "administrative_status",
    "site_research_status",
    "site_research_basis",
    "raw_text",
    "source_page",
    "source_series_event_note",
]
OPPONENT_FIELDS = [
    "source_program_key",
    "source_opponent_label",
    "canonical_opponent_key",
    "canonical_opponent_name",
    "current_d1",
    "games_with_source_label",
    "first_season",
    "last_season",
    "resolution_status",
    "resolution_method",
    "user_choice",
    "audit_note",
]
VENUE_FIELDS = [
    "source_program_key",
    "venue_key",
    "venue_id",
    "canonical_name",
    "aliases",
    "city",
    "state",
    "venue_type",
    "known_opened",
    "known_closed",
    "venue_date_precision",
    "games_currently_assigned",
    "first_assigned_game",
    "last_assigned_game",
    "relationship_type",
    "relationship_start",
    "relationship_end",
    "relationship_date_precision",
    "site_rule",
    "source_basis",
    "notes",
]
CANONICAL_FIELDS = [
    "canonical_game_id",
    "season_label",
    "game_date",
    "date_precision",
    "team_a_key",
    "team_b_key",
    "team_a_score",
    "team_b_score",
    "result_winner_team_key",
    "overtime_periods",
    "site_type",
    "designated_home_team_key",
    "venue_key",
    "venue_id",
    "site_city",
    "site_state",
    "game_type",
    "postseason_round",
    "administrative_status",
    "administrative_note",
    "canonical_status",
    "notes",
]


def csv_bytes(fields, rows):
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
    writer.writeheader()
    for row in rows:
        writer.writerow({field: row.get(field, "") for field in fields})
    return stream.getvalue().encode("utf-8")


def write_csv(path, fields, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(csv_bytes(fields, rows))


def git(repo, *args):
    result = subprocess.run(
        ["git", *args],
        cwd=repo,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        check=False,
    )
    if result.returncode:
        raise AssertionError(result.stderr)
    return result.stdout.strip()


def source_row(source_id, season, opponent_key="lower-college", label="Lower College"):
    return {
        "source_game_id": source_id,
        "source_program_key": "legacy",
        "season_label": season,
        "game_date": season[:4] + "-12-01",
        "source_opponent_label": label,
        "normalized_opponent_key": opponent_key,
        "normalized_opponent_name": label,
        "team_score": "70",
        "opponent_score": "60",
        "played_result": "W",
        "overtime_periods": "0",
        "curated_site_type": "OPPONENT_HOME",
        "curated_venue_name": "",
        "city": "",
        "state": "",
        "curated_game_type": "REGULAR_SEASON",
        "curated_postseason_round": "",
        "event_or_tournament": "",
        "administrative_status": "",
        "site_research_status": "",
        "site_research_basis": "",
        "raw_text": f"accepted W 70-60 vs {label}",
        "source_page": f"source-{source_id}",
        "source_series_event_note": "",
    }


def opponent_row(label, key, current_d1="FALSE"):
    return {
        "source_program_key": "legacy",
        "source_opponent_label": label,
        "canonical_opponent_key": key,
        "canonical_opponent_name": label,
        "current_d1": current_d1,
        "games_with_source_label": "1",
        "first_season": "1968-1969",
        "last_season": "1969-1970",
        "resolution_status": "RESOLVED",
        "resolution_method": "EXPANSION_RESEARCH",
        "user_choice": "",
        "audit_note": "accepted supplemental identity",
    }


def venue_row(key="legacy-gym"):
    return {
        "source_program_key": "legacy",
        "venue_key": key,
        "venue_id": "VEN-000001",
        "canonical_name": "Legacy Gym",
        "aliases": "",
        "city": "Legacy",
        "state": "IL",
        "venue_type": "ARENA",
        "known_opened": "1950",
        "known_closed": "",
        "venue_date_precision": "YEAR",
        "games_currently_assigned": "2",
        "first_assigned_game": "1970-12-01",
        "last_assigned_game": "1971-12-01",
        "relationship_type": "HOME",
        "relationship_start": "1970",
        "relationship_end": "",
        "relationship_date_precision": "YEAR",
        "site_rule": "",
        "source_basis": "accepted baseline chronology",
        "notes": "",
    }


class ExpansionFreezeTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)
        self.repo = self.root / "repo"
        self.repo.mkdir()
        git(self.repo, "init")
        git(self.repo, "config", "user.email", "tests@example.invalid")
        git(self.repo, "config", "user.name", "Expansion Tests")
        self._write_baseline()
        git(self.repo, "add", ".")
        git(self.repo, "commit", "-m", "baseline")
        self.base = git(self.repo, "rev-parse", "HEAD")
        self.delta = self.root / "delta"
        self.output = self.root / "freeze.zip"
        self._write_valid_delta()

    def tearDown(self):
        self.temporary.cleanup()

    def _program(self, **overrides):
        row = {
            "program_key": "legacy",
            "program_name": "Legacy University",
            "display_name": "Legacy University",
            "nickname": "Legacy",
            "city": "Legacy",
            "state": "IL",
            "primary_hex": "#000000",
            "secondary_hex": "#FFFFFF",
            "current_d1": "Yes",
            "public_page_enabled": "Yes",
            "program_inception_season": "",
            "history_coverage_status": "LEGACY_TOP_LEVEL_ONLY",
            "history_start_season": "1970-1971",
            "history_scope_status": "OWNER_CONFIRMED",
            "history_scope_basis": "FIRST_TOP_LEVEL_SEASON",
            "history_scope_notes": "Accepted baseline top-level history.",
            "history_scope_intervals": "",
        }
        row.update(overrides)
        return row

    def _write_baseline(self, program=None, baseline_raw_text="accepted baseline"):
        program = program or self._program()
        write_csv(
            self.repo / "data/reference/programs.csv",
            list(program),
            [program],
        )
        write_csv(
            self.repo / "data/reference/program-top-level-scope.csv",
            ["school", "top_level_scope"],
            [{"school": "Legacy University", "top_level_scope": "1970-71+"}],
        )
        write_csv(
            self.repo / "data/reference/program-accomplishments.csv",
            [
                "program_key",
                "conference_regular_season_championships",
                "conference_tournament_championships",
                "ncaa_tournament_appearances",
                "final_four_appearances",
                "national_championships",
                "best_finish_key",
                "best_finish_year",
                "verification_status",
                "verification_basis",
                "canonical_crosscheck_status",
                "notes",
            ],
            [{
                "program_key": "legacy",
                "conference_regular_season_championships": "0",
                "conference_tournament_championships": "0",
                "ncaa_tournament_appearances": "0",
                "final_four_appearances": "0",
                "national_championships": "0",
                "best_finish_key": "",
                "best_finish_year": "",
                "verification_status": "VERIFIED",
                "verification_basis": "accepted baseline",
                "canonical_crosscheck_status": "PASS",
                "notes": "",
            }],
        )
        baseline_sources = [
            source_row("BASE-1", "1970-1971", "baseline-opp", "Baseline Opp"),
            source_row("BASE-2", "1971-1972", "baseline-opp", "Baseline Opp"),
        ]
        for row in baseline_sources:
            row["raw_text"] = baseline_raw_text
        write_csv(
            self.repo / "schools/legacy/source-games.csv",
            SOURCE_FIELDS,
            baseline_sources,
        )
        write_csv(
            self.repo / "schools/legacy/opponents.csv",
            OPPONENT_FIELDS,
            [opponent_row("Baseline Opp", "baseline-opp", "FALSE")],
        )
        write_csv(
            self.repo / "schools/legacy/venues.csv",
            VENUE_FIELDS,
            [venue_row()],
        )
        write_csv(
            self.repo / "schools/legacy/conferences.csv",
            [
                "source_program_key",
                "conference_key",
                "conference_name",
                "membership_start",
                "membership_end",
                "membership_type",
                "source_basis",
                "notes",
            ],
            [],
        )
        (self.repo / "schools/legacy/notes.md").write_text(
            "accepted baseline notes\n", encoding="utf-8"
        )
        (self.repo / "schools/legacy/source-notes.md").write_text(
            "accepted baseline source notes\n", encoding="utf-8"
        )
        canonical = [
            {
                "canonical_game_id": "CBBG-1",
                "season_label": "1970-1971",
                "team_a_key": "baseline-opp",
                "team_b_key": "legacy",
                "game_type": "REGULAR_SEASON",
            },
            {
                "canonical_game_id": "CBBG-2",
                "season_label": "1971-1972",
                "team_a_key": "baseline-opp",
                "team_b_key": "legacy",
                "game_type": "REGULAR_SEASON",
            },
            {
                "canonical_game_id": "CBBG-X",
                "season_label": "1969-1970",
                "team_a_key": "legacy",
                "team_b_key": "other",
                "game_type": "REGULAR_SEASON",
            },
        ]
        write_csv(
            self.repo / "data/canonical/games.csv",
            CANONICAL_FIELDS,
            canonical,
        )

    def _support_opponent(self, label="Lower College", key="lower-college"):
        candidate = opponent_row(label, key, "FALSE")
        return {
            "support_id": "OPP-1",
            "support_action": "NEW_SUPPLEMENTAL",
            "source_opponent_label": label,
            "canonical_opponent_key": key,
            "baseline_row_sha256": "",
            "changed_fields": "",
            "candidate_row_json": json.dumps(
                candidate, ensure_ascii=False, sort_keys=True, separators=(",", ":")
            ),
            "evidence_basis": "supplemental opponent research",
        }

    def _write_valid_delta(self, inception="1968-1969"):
        self.delta.mkdir(exist_ok=True)
        rows = [
            source_row("EXP-1", "1968-1969"),
            source_row("EXP-2", "1969-1970"),
        ]
        write_csv(self.delta / "expansion-source-games.csv", SOURCE_FIELDS, rows)
        write_csv(
            self.delta / "expansion-opponents.csv",
            OPPONENT_SUPPORT_FIELDS,
            [self._support_opponent()],
        )
        write_csv(
            self.delta / "expansion-venues.csv",
            VENUE_SUPPORT_FIELDS,
            [],
        )
        write_csv(
            self.delta / "expansion-season-accounting.csv",
            SEASON_ACCOUNTING_FIELDS,
            [
                {
                    "season_label": "1968-1969",
                    "activity_disposition": "ACTIVE",
                    "identified_competitive_game_count": "1",
                    "accounting_basis": "institutional results ledger",
                },
                {
                    "season_label": "1969-1970",
                    "activity_disposition": "ACTIVE",
                    "identified_competitive_game_count": "1",
                    "accounting_basis": "institutional results ledger",
                },
            ],
        )
        write_csv(
            self.delta / "expansion-exclusions.csv",
            EXCLUSION_FIELDS,
            [],
        )
        write_csv(
            self.delta / "expansion-residuals.csv",
            RESIDUAL_FIELDS,
            [],
        )
        write_csv(
            self.delta / "expansion-non-d1-scan.csv",
            NON_D1_SCAN_FIELDS,
            [{
                "opponent_key": "lower-college",
                "supplemental_game_count": "2",
                "representative_raw_labels": "Lower College",
                "support_scope": "SUPPLEMENTAL_NEW",
                "scan_disposition": "CLEARED",
                "scan_basis": "",
            }],
        )
        write_csv(
            self.delta / "expansion-baseline-correction-questions.csv",
            CORRECTION_QUESTION_FIELDS,
            [],
        )
        (self.delta / "expansion-notes.md").write_text(
            f"research_base_sha={self.base}\n"
            f"researched institutional inception={inception}\n"
            "The accepted baseline is inherited and was not reopened.\n"
            "Expansion-required seasons were researched from institutional sources.\n",
            encoding="utf-8",
        )
        # This synthetic baseline uses a generic HOME relationship, not a
        # documented principal tenure. Explicitly account for that uncertainty
        # rather than manufacturing a principal classification.
        declaration = {
            "kind": KIND, "school_key": "legacy", "research_base_sha": self.base,
            "scope_basis": "complete synthetic institutional history",
            "source_classes_examined": ["fixture institutional results and facility records"],
            "principal_relationships": [],
            "residuals": [{
                "period": "1968-1972", "issue": "fixture does not establish principal tenure",
                "disposition": "NONBLOCKING_RESEARCHED",
                "evidence_basis": "synthetic records establish generic HOME use only",
            }],
        }
        (self.delta / "expansion-source-notes.md").write_text(
            "Supplemental institutional results and schedule source family.\n"
            + accounting_block(declaration),
            encoding="utf-8",
        )

    def _freeze(self, inception="1968-1969", output=None):
        return freeze_expansion(
            self.repo,
            "legacy",
            self.delta,
            self.base,
            inception,
            output or self.output,
        )

    def _rows(self, name):
        with (self.delta / name).open(encoding="utf-8", newline="") as handle:
            return list(csv.DictReader(handle))

    def _rewrite(self, name, fields, rows):
        write_csv(self.delta / name, fields, rows)

    def _recommit_baseline(self):
        git(self.repo, "add", ".")
        git(self.repo, "commit", "-m", "alternate baseline")
        self.base = git(self.repo, "rev-parse", "HEAD")
        self._write_valid_delta()

    def _manifest(self):
        with zipfile.ZipFile(self.output) as archive:
            return json.loads(archive.read(MANIFEST_MEMBER))

    def _rewrite_artifact_manifest(self, mutate):
        with zipfile.ZipFile(self.output) as archive:
            members = {name: archive.read(name) for name in archive.namelist()}
        manifest = json.loads(members[MANIFEST_MEMBER])
        mutate(manifest)
        manifest["manifest_self_fingerprint_sha256"] = ""
        manifest["manifest_self_fingerprint_sha256"] = freeze.manifest_self_fingerprint(
            manifest
        )
        members[MANIFEST_MEMBER] = canonical_json_bytes(manifest)
        write_deterministic_zip(self.output, members)

    def test_01_valid_simple_expansion_freezes_and_verifies(self):
        report = self._freeze()
        self.assertEqual(report["status"], "EXPANSION_RESEARCH_FROZEN")
        verified = verify_expansion(self.repo, self.output)
        self.assertEqual(verified["status"], "VERIFIED_EXPANSION_RESEARCH_FROZEN")
        self.assertEqual(verified["supplemental_source_game_count"], 2)

    def test_new_writer_and_unknown_archive_require_accounting(self):
        (self.delta / "expansion-source-notes.md").write_text("Legacy source notes\n")
        with self.assertRaisesRegex(ExpansionFreezeError, "required chronology accounting absent"):
            self._freeze()
        self.assertFalse(self.output.exists())

        # Construct an exact historical-format fixture using the structural
        # contract, not a production writer bypass or a caller-supplied flag.
        baseline = authenticate_baseline(self.repo, "legacy", self.base)
        payload = freeze._read_delta_dir(self.delta)
        validated = freeze.validate_delta_payload(
            payload, baseline, "legacy", "1968-1969", require_chronology_accounting=False,
        )
        manifest = freeze.build_manifest(baseline, payload, validated, "legacy", "1968-1969")
        self.assertNotIn("venue_relationship_contract", manifest)
        members = dict(payload, **{MANIFEST_MEMBER: canonical_json_bytes(manifest)})
        write_deterministic_zip(self.output, members)
        with self.assertRaisesRegex(ExpansionFreezeError, "required chronology accounting absent"):
            verify_expansion(self.repo, self.output)
        entry = {
            "workflow_kind": chronology_policy.EXPANSION, "school_key": "legacy",
            "research_base_sha": self.base, "zip_sha256": freeze.sha256_file(self.output),
        }
        with patch.object(chronology_policy, "LEGACY_FREEZES", (entry,)):
            result = verify_expansion(self.repo, self.output)
            self.assertEqual(result["principal_chronology_applicability"]["status"],
                             "AUTHENTICATED_LEGACY_FREEZE")
            self.assertEqual(result["zip_sha256"], entry["zip_sha256"])
            # Even a known legacy school/base cannot emit a new undeclared Freeze.
            with self.assertRaisesRegex(ExpansionFreezeError, "required chronology accounting absent"):
                self._freeze(output=self.root / "new.zip")
            # A second valid legacy-format archive with changed payload is not exempt.
            payload["expansion-source-notes.md"] += b"Different archive.\n"
            manifest = freeze.build_manifest(baseline, payload, validated, "legacy", "1968-1969")
            write_deterministic_zip(self.output, dict(payload, **{MANIFEST_MEMBER: canonical_json_bytes(manifest)}))
            with self.assertRaisesRegex(ExpansionFreezeError, "required chronology accounting absent"):
                verify_expansion(self.repo, self.output)

    def _legacy_locator_fixture(self):
        rows = self._rows("expansion-source-games.csv")
        for row in rows:
            row["raw_text"] = ""
        self._rewrite("expansion-source-games.csv", SOURCE_FIELDS, rows)
        source = self.delta / "expansion-source-games.csv"
        notes = self.delta / "expansion-source-notes.md"
        evidence = {"rows": [{
            "source_game_id": row["source_game_id"], "source": "Fixture archive",
            "locator": row["source_page"], "representation": "LEGACY_SOURCE_LOCATOR",
            "source_row_sha256": canonical_row_sha256(row),
        } for row in rows]}
        raw = canonical_json_bytes(evidence)
        notes.write_bytes(notes.read_bytes() + b"\n" + freeze._LEGACY_LOCATOR_HEADING.encode()
                          + b"\n\n```json\n" + raw + b"```\n")
        binding = ("legacy", self.base, freeze.sha256_file(source), freeze.sha256_bytes(raw), len(rows))
        return binding, evidence

    def test_legacy_locator_requires_exact_bound_population_and_fresh_verify(self):
        binding, _ = self._legacy_locator_fixture()
        with self.assertRaisesRegex(ExpansionFreezeError, "unauthorized legacy"):
            self._freeze()
        with patch.object(freeze, "_LEGACY_LOCATOR_BINDING", binding):
            self._freeze()
            self.assertEqual(verify_expansion(self.repo, self.output)["status"],
                             "VERIFIED_EXPANSION_RESEARCH_FROZEN")
            self.assertEqual(self._manifest()["expansion"]["legacy_source_locator_evidence"]["count"], 2)
        with self.assertRaisesRegex(ExpansionFreezeError, "unauthorized legacy"):
            verify_expansion(self.repo, self.output)

    def test_legacy_locator_rejects_changed_rows_or_evidence(self):
        binding, _ = self._legacy_locator_fixture()
        source = self.delta / "expansion-source-games.csv"
        original = source.read_bytes()
        notes = self.delta / "expansion-source-notes.md"
        original_notes = notes.read_bytes()
        with patch.object(freeze, "_LEGACY_LOCATOR_BINDING", binding):
            rows = self._rows("expansion-source-games.csv")
            for field, value in (("source_page", "changed locator"), ("team_score", "999"),
                                 ("raw_text", "fabricated literal"), ("source_game_id", "EXP-2")):
                changed = [dict(row) for row in rows]
                changed[0][field] = value
                self._rewrite("expansion-source-games.csv", SOURCE_FIELDS, changed)
                with self.subTest(field=field), self.assertRaisesRegex(ExpansionFreezeError, "unauthorized legacy"):
                    self._freeze()
            source.write_bytes(original)
            for altered in (original_notes.replace(b"Fixture archive", b"Unverified archive"),
                            original_notes + b"\n" + freeze._LEGACY_LOCATOR_HEADING.encode() + b"\n"):
                notes.write_bytes(altered)
                with self.assertRaisesRegex(ExpansionFreezeError, "legacy source-locator"):
                    self._freeze()
            notes.write_bytes(original_notes.split(freeze._LEGACY_LOCATOR_HEADING.encode())[0])
            with self.assertRaisesRegex(ExpansionFreezeError, "must preserve literal raw_text"):
                self._freeze()

    def test_legacy_locator_requires_row_level_bijection_even_with_bound_fixture_digest(self):
        binding, evidence = self._legacy_locator_fixture()
        notes = self.delta / "expansion-source-notes.md"
        prefix = notes.read_bytes().split(freeze._LEGACY_LOCATOR_HEADING.encode())[0]
        for defect in ("duplicate", "locator", "row_digest", "source", "representation"):
            changed = json.loads(json.dumps(evidence))
            first = changed["rows"][0]
            if defect == "duplicate":
                first["source_game_id"] = changed["rows"][1]["source_game_id"]
            else:
                field = "source_row_sha256" if defect == "row_digest" else defect
                first[field] = ""
            raw = canonical_json_bytes(changed)
            notes.write_bytes(prefix + freeze._LEGACY_LOCATOR_HEADING.encode() + b"\n\n```json\n" + raw + b"```\n")
            with self.subTest(defect=defect), patch.object(freeze, "_LEGACY_LOCATOR_BINDING", (*binding[:3], freeze.sha256_bytes(raw), binding[4])):
                with self.assertRaisesRegex(ExpansionFreezeError, "legacy source-locator"):
                    self._freeze()


    def test_boise_locator_evidence_exact_subset_and_parent_binding(self):
        rows = [dict(source_game_id=str(i), source_page=f"Accepted citation {i}",
                     raw_text="" if i < 62 else f"Literal {i}") for i in range(254)]
        school, base = "boise-state", freeze._BOISE_LOCATOR_BINDING[1]
        source = canonical_json_bytes(rows)
        evidence = dict(schema_version=1, school_key=school, research_base_sha=base,
                        parent_checkpoint_sha256=freeze._BOISE_LOCATOR_PARENT_SHA256,
                        parent_ledger_sha256=freeze._BOISE_LOCATOR_LEDGER_SHA256,
                        rows=[dict(source_game_id=r["source_game_id"],
                                   representation="LEGACY_SOURCE_LOCATOR",
                                   source=r["source_page"], locator=r["source_page"],
                                   source_row_sha256=canonical_row_sha256(r),
                                   parent_row_sha256="a"*64) for r in rows[:62]])
        def verify(evidence_value=evidence, source_value=source, bound_source=source, population=rows):
            raw = canonical_json_bytes(evidence_value)
            payload = {"expansion-source-games.csv": source_value,
                       "expansion-source-notes.md": (freeze._LEGACY_LOCATOR_HEADING.encode()
                           + b"\n\n```json\n" + raw + b"```\n")}
            binding = (school, base, freeze.sha256_bytes(bound_source),
                       freeze.sha256_bytes(raw), 62)
            with patch.object(freeze, "_BOISE_LOCATOR_BINDING", binding):
                return freeze._authenticated_legacy_locator_ids(
                    payload, {"research_base_sha": base}, school, population)
        self.assertEqual(verify(), {str(i) for i in range(62)})
        for field in ("parent_checkpoint_sha256", "parent_ledger_sha256", "research_base_sha"):
            altered = dict(evidence, **{field: "0"*64})
            with self.assertRaisesRegex(ExpansionFreezeError, "parent authority"):
                verify(altered)
        for changes in (dict(locator="wrong"), dict(source="wrong"),
                        dict(parent_row_sha256="invalid"), dict(source_row_sha256="0"*64),
                        dict(source_game_id="63")):
            changed = json.loads(json.dumps(evidence))
            changed["rows"][0].update(changes)
            with self.assertRaises(ExpansionFreezeError):
                verify(changed)
        with self.assertRaises(ExpansionFreezeError):
            verify(dict(evidence, rows=evidence["rows"][:-1]))
        with self.assertRaises(ExpansionFreezeError):
            verify(source_value=source+b" ")
        altered_rows = [dict(r) for r in rows]
        altered_rows[62]["raw_text"] = ""
        with self.assertRaises(ExpansionFreezeError):
            verify(population=altered_rows)

    def test_02_identical_inputs_produce_identical_zip(self):
        second = self.root / "freeze-2.zip"
        one = self._freeze()
        two = self._freeze(output=second)
        self.assertEqual(self.output.read_bytes(), second.read_bytes())
        self.assertEqual(one["zip_sha256"], two["zip_sha256"])

    def test_03_complete_baseline_rejected(self):
        self._write_baseline(self._program(
            history_coverage_status="COMPLETE_INSTITUTIONAL",
            program_inception_season="1968-1969",
        ))
        self._recommit_baseline()
        with self.assertRaises(ExpansionFreezeError):
            self._freeze()

    def test_04_unmigrated_and_unpublished_baselines_rejected(self):
        for overrides in (
            {"history_coverage_status": "UNMIGRATED"},
            {"public_page_enabled": "No"},
        ):
            with self.subTest(overrides=overrides):
                other = self.root / ("case-" + str(len(list(self.root.iterdir()))))
                other.mkdir()
                repo = other / "repo"
                repo.mkdir()
                git(repo, "init")
                git(repo, "config", "user.email", "tests@example.invalid")
                git(repo, "config", "user.name", "Expansion Tests")
                old_repo = self.repo
                self.repo = repo
                self._write_baseline(self._program(**overrides))
                git(repo, "add", ".")
                git(repo, "commit", "-m", "baseline")
                base = git(repo, "rev-parse", "HEAD")
                self.repo = old_repo
                with self.assertRaises(ExpansionFreezeError):
                    authenticate_baseline(repo, "legacy", base)

    def test_05_wrong_or_missing_research_base_rejected(self):
        with self.assertRaises(ExpansionFreezeError):
            freeze_expansion(
                self.repo, "legacy", self.delta, "", "1968-1969", self.output
            )
        with self.assertRaises(ExpansionFreezeError):
            freeze_expansion(
                self.repo,
                "legacy",
                self.delta,
                "0" * 40,
                "1968-1969",
                self.output,
            )

    def test_06_baseline_package_member_drift_detected(self):
        self._freeze()
        self._rewrite_artifact_manifest(
            lambda manifest: manifest["baseline"]["package_member_sha256"].__setitem__(
                "notes.md", "0" * 64
            )
        )
        with self.assertRaises(ExpansionFreezeError):
            verify_expansion(self.repo, self.output)

    def test_07_baseline_program_row_drift_detected(self):
        self._freeze()
        self._rewrite_artifact_manifest(
            lambda manifest: manifest["baseline"].__setitem__(
                "program_row_sha256", "0" * 64
            )
        )
        with self.assertRaises(ExpansionFreezeError):
            verify_expansion(self.repo, self.output)

    def test_08_baseline_scope_row_drift_detected(self):
        self._freeze()
        self._rewrite_artifact_manifest(
            lambda manifest: manifest["baseline"].__setitem__(
                "top_level_scope_row_sha256", "0" * 64
            )
        )
        with self.assertRaises(ExpansionFreezeError):
            verify_expansion(self.repo, self.output)

    def test_09_baseline_source_population_hash_is_bound(self):
        self._freeze()
        self._rewrite_artifact_manifest(
            lambda manifest: manifest["baseline"].__setitem__(
                "source_game_id_population_sha256", "0" * 64
            )
        )
        with self.assertRaises(ExpansionFreezeError):
            verify_expansion(self.repo, self.output)

    def test_10_baseline_published_canonical_population_is_bound(self):
        self._freeze()
        self._rewrite_artifact_manifest(
            lambda manifest: manifest["baseline"].__setitem__(
                "publication_authorized_canonical_id_population_sha256", "0" * 64
            )
        )
        with self.assertRaises(ExpansionFreezeError):
            verify_expansion(self.repo, self.output)

    def test_11_supplemental_source_id_collision_rejected(self):
        rows = self._rows("expansion-source-games.csv")
        rows[0]["source_game_id"] = "BASE-1"
        self._rewrite("expansion-source-games.csv", SOURCE_FIELDS, rows)
        with self.assertRaises(ExpansionFreezeError):
            self._freeze()

    def test_12_duplicate_supplemental_source_ids_rejected(self):
        rows = self._rows("expansion-source-games.csv")
        rows[1]["source_game_id"] = rows[0]["source_game_id"]
        self._rewrite("expansion-source-games.csv", SOURCE_FIELDS, rows)
        with self.assertRaises(ExpansionFreezeError):
            self._freeze()

    def test_13_baseline_published_source_season_rejected(self):
        rows = self._rows("expansion-source-games.csv")
        rows[0]["season_label"] = "1970-1971"
        self._rewrite("expansion-source-games.csv", SOURCE_FIELDS, rows)
        with self.assertRaises(ExpansionFreezeError):
            self._freeze()

    def test_14_pre_inception_source_season_rejected(self):
        rows = self._rows("expansion-source-games.csv")
        rows[0]["season_label"] = "1967-1968"
        self._rewrite("expansion-source-games.csv", SOURCE_FIELDS, rows)
        with self.assertRaises(ExpansionFreezeError):
            self._freeze()

    def test_15_interrupted_history_internal_gap_is_accepted(self):
        program = self._program(
            history_start_season="1960-1961",
            history_scope_basis="TOP_LEVEL_INTERVALS",
            history_scope_intervals="1960-1961..1965-1966|1970-1971+",
        )
        self._write_baseline(program)
        write_csv(
            self.repo / "data/reference/program-top-level-scope.csv",
            ["school", "top_level_scope"],
            [{"school": "Legacy University", "top_level_scope": "1960-61..1965-66|1970-71+"}],
        )
        self._recommit_baseline()
        rows = [source_row("EXP-GAP", "1966-1967")]
        self._rewrite("expansion-source-games.csv", SOURCE_FIELDS, rows)
        self._rewrite(
            "expansion-opponents.csv",
            OPPONENT_SUPPORT_FIELDS,
            [self._support_opponent()],
        )
        accounting = []
        for year in range(1959, 1970):
            label = f"{year:04d}-{year + 1:04d}"
            if year in range(1960, 1966):
                continue
            accounting.append({
                "season_label": label,
                "activity_disposition": "ACTIVE" if year == 1966 else "DORMANT_OR_NO_TEAM",
                "identified_competitive_game_count": "1" if year == 1966 else "0",
                "accounting_basis": "expansion season accounting",
            })
        self._rewrite(
            "expansion-season-accounting.csv",
            SEASON_ACCOUNTING_FIELDS,
            accounting,
        )
        scan = self._rows("expansion-non-d1-scan.csv")
        scan[0]["supplemental_game_count"] = "1"
        self._rewrite("expansion-non-d1-scan.csv", NON_D1_SCAN_FIELDS, scan)
        (self.delta / "expansion-notes.md").write_text(
            f"research_base_sha={self.base}\n"
            "researched institutional inception=1959-1960\n"
            "The accepted baseline is inherited and was not reopened.\n",
            encoding="utf-8",
        )
        self.assertEqual(
            self._freeze(inception="1959-1960")["status"],
            "EXPANSION_RESEARCH_FROZEN",
        )

    def test_16_missing_required_season_accounting_rejected(self):
        rows = self._rows("expansion-season-accounting.csv")
        self._rewrite("expansion-season-accounting.csv", SEASON_ACCOUNTING_FIELDS, rows[:1])
        with self.assertRaises(ExpansionFreezeError):
            self._freeze()

    def test_17_extra_baseline_published_accounting_rejected(self):
        rows = self._rows("expansion-season-accounting.csv")
        rows.append({
            "season_label": "1970-1971",
            "activity_disposition": "DORMANT_OR_NO_TEAM",
            "identified_competitive_game_count": "0",
            "accounting_basis": "wrong extra row",
        })
        self._rewrite("expansion-season-accounting.csv", SEASON_ACCOUNTING_FIELDS, rows)
        with self.assertRaises(ExpansionFreezeError):
            self._freeze()

    def test_18_active_count_mismatch_rejected(self):
        rows = self._rows("expansion-season-accounting.csv")
        rows[0]["identified_competitive_game_count"] = "0"
        self._rewrite("expansion-season-accounting.csv", SEASON_ACCOUNTING_FIELDS, rows)
        with self.assertRaises(ExpansionFreezeError):
            self._freeze()

    def test_19_dormant_season_with_game_rejected(self):
        rows = self._rows("expansion-season-accounting.csv")
        rows[0]["activity_disposition"] = "DORMANT_OR_NO_TEAM"
        rows[0]["identified_competitive_game_count"] = "0"
        self._rewrite("expansion-season-accounting.csv", SEASON_ACCOUNTING_FIELDS, rows)
        with self.assertRaises(ExpansionFreezeError):
            self._freeze()

    def test_20_empty_accounting_basis_rejected(self):
        rows = self._rows("expansion-season-accounting.csv")
        rows[0]["accounting_basis"] = ""
        self._rewrite("expansion-season-accounting.csv", SEASON_ACCOUNTING_FIELDS, rows)
        with self.assertRaises(ExpansionFreezeError):
            self._freeze()

    def test_21_blocking_residual_rejects_freeze(self):
        self._rewrite(
            "expansion-residuals.csv",
            RESIDUAL_FIELDS,
            [{
                "residual_id": "RES-1",
                "season_label": "1968-1969",
                "source_game_id": "EXP-1",
                "residual_category": "SITE",
                "status": "BLOCKING",
                "research_basis": "unresolved blocker",
            }],
        )
        with self.assertRaises(ExpansionFreezeError):
            self._freeze()

    def test_22_researched_nonblocking_residual_survives_and_verifies(self):
        self._rewrite(
            "expansion-residuals.csv",
            RESIDUAL_FIELDS,
            [{
                "residual_id": "RES-1",
                "season_label": "1968-1969",
                "source_game_id": "EXP-1",
                "residual_category": "RESEARCHED_SITE_DETAIL",
                "status": "NONBLOCKING_RESEARCHED",
                "research_basis": "accepted under substantive Research policy",
            }],
        )
        self._freeze()
        self.assertEqual(
            verify_expansion(self.repo, self.output)["status"],
            "VERIFIED_EXPANSION_RESEARCH_FROZEN",
        )

    def test_23_missing_required_non_d1_scan_identity_rejected(self):
        self._rewrite("expansion-non-d1-scan.csv", NON_D1_SCAN_FIELDS, [])
        with self.assertRaises(ExpansionFreezeError):
            self._freeze()

    def test_24_unresolved_owner_flag_rejected(self):
        rows = self._rows("expansion-non-d1-scan.csv")
        rows[0]["scan_disposition"] = "UNRESOLVED"
        self._rewrite("expansion-non-d1-scan.csv", NON_D1_SCAN_FIELDS, rows)
        with self.assertRaises(ExpansionFreezeError):
            self._freeze()

    def test_25_blocks_expansion_correction_question_rejected(self):
        self._rewrite(
            "expansion-baseline-correction-questions.csv",
            CORRECTION_QUESTION_FIELDS,
            [{
                "question_id": "Q-1",
                "inherited_source_game_id": "BASE-1",
                "canonical_game_id": "CBBG-1",
                "issue": "baseline contradiction",
                "evidence_basis": "new authoritative source",
                "expansion_impact": "BLOCKS_EXPANSION",
                "disposition": "routed to correction",
            }],
        )
        with self.assertRaises(ExpansionFreezeError):
            self._freeze()

    def test_26_no_impact_correction_question_is_preserved_without_authority(self):
        self._rewrite(
            "expansion-baseline-correction-questions.csv",
            CORRECTION_QUESTION_FIELDS,
            [{
                "question_id": "Q-1",
                "inherited_source_game_id": "BASE-1",
                "canonical_game_id": "CBBG-1",
                "issue": "separate baseline question",
                "evidence_basis": "supplemental discovery",
                "expansion_impact": "NO_EXPANSION_IMPACT",
                "disposition": "separately routed; no expansion mutation authority",
            }],
        )
        self._freeze()
        manifest = self._manifest()
        self.assertEqual(
            manifest["expansion"]["baseline_correction_question_count"], 1
        )
        self.assertIn("Supplemental expansion Research authority only", manifest["authority_statement"])
        verify_expansion(self.repo, self.output)

    def test_27_support_delta_cannot_silently_overwrite_inherited_identity(self):
        baseline = authenticate_baseline(self.repo, "legacy", self.base)
        inherited = baseline["opponent_rows"][0]
        candidate = dict(inherited)
        candidate["canonical_opponent_name"] = "Rewritten Baseline Opponent"
        row = {
            "support_id": "OPP-BASE",
            "support_action": "EXTEND_INHERITED",
            "source_opponent_label": "Baseline Opp",
            "canonical_opponent_key": "baseline-opp",
            "baseline_row_sha256": canonical_row_sha256(inherited),
            "changed_fields": "canonical_opponent_name",
            "candidate_row_json": json.dumps(candidate, sort_keys=True, separators=(",", ":")),
            "evidence_basis": "attempted rewrite",
        }
        sources = self._rows("expansion-source-games.csv")
        for source in sources:
            source["source_opponent_label"] = "Baseline Opp"
            source["normalized_opponent_key"] = "baseline-opp"
            source["normalized_opponent_name"] = "Baseline Opp"
        self._rewrite("expansion-source-games.csv", SOURCE_FIELDS, sources)
        self._rewrite("expansion-opponents.csv", OPPONENT_SUPPORT_FIELDS, [row])
        scan = self._rows("expansion-non-d1-scan.csv")
        scan[0]["opponent_key"] = "baseline-opp"
        scan[0]["support_scope"] = "INHERITED_EXTENSION"
        self._rewrite("expansion-non-d1-scan.csv", NON_D1_SCAN_FIELDS, scan)
        with self.assertRaises(ExpansionFreezeError):
            self._freeze()

    def test_28_hash_bound_venue_chronology_extension_is_representable(self):
        # This is a current-contract extension test, not the legacy archive
        # exemption test. Model the synthetic unknown end explicitly before
        # accepting the baseline; never reinterpret a real inherited row.
        # Other fixtures retain the legacy blank end unchanged.
        original = dict(venue_row(), relationship_end="UNKNOWN")
        write_csv(self.repo / "schools/legacy/venues.csv", VENUE_FIELDS, [original])
        self._recommit_baseline()
        baseline = authenticate_baseline(self.repo, "legacy", self.base)
        inherited = baseline["venue_rows"][0]
        candidate = dict(inherited)
        self.assertEqual(inherited["relationship_end"], "UNKNOWN")
        candidate["relationship_start"] = "1968"
        candidate["site_rule"] = (
            "HOME relationship from 1968 with accepted earlier HOME "
            "exception at 1967-12-01."
        )
        # Extend, rather than replace, the hash-bound inherited source evidence.
        candidate["source_basis"] = inherited["source_basis"] + "; supplemental chronology evidence"
        venue_support = {
            "support_id": "VEN-EXT",
            "support_action": "EXTEND_INHERITED",
            "venue_key": "legacy-gym",
            "baseline_row_sha256": canonical_row_sha256(inherited),
            "changed_fields": (
                "relationship_start;site_rule;source_basis"
            ),
            "candidate_row_json": json.dumps(candidate, sort_keys=True, separators=(",", ":")),
            "evidence_basis": "supplemental HOME chronology topology extension",
        }
        self._rewrite("expansion-venues.csv", VENUE_SUPPORT_FIELDS, [venue_support])
        self._freeze()
        manifest = self._manifest()
        self.assertEqual(manifest["expansion"]["venue_support_count"], 1)
        verify_expansion(self.repo, self.output)

        discarded = dict(candidate, source_basis="replacement evidence only")
        bad_evidence = dict(venue_support, candidate_row_json=json.dumps(
            discarded, sort_keys=True, separators=(",", ":"),
        ))
        self._rewrite("expansion-venues.csv", VENUE_SUPPORT_FIELDS, [bad_evidence])
        with self.assertRaisesRegex(ExpansionFreezeError, "extension discards accepted evidence"):
            self._freeze()

        forbidden = dict(candidate)
        forbidden["canonical_name"] = "Different Physical Venue"
        bad_support = dict(venue_support)
        bad_support["changed_fields"] += ";canonical_name"
        bad_support["candidate_row_json"] = json.dumps(
            forbidden, sort_keys=True, separators=(",", ":")
        )
        self._rewrite("expansion-venues.csv", VENUE_SUPPORT_FIELDS, [bad_support])
        with self.assertRaises(ExpansionFreezeError):
            self._freeze()

    def test_29_freeze_contains_no_complete_inherited_package(self):
        self._freeze()
        with zipfile.ZipFile(self.output) as archive:
            names = set(archive.namelist())
        self.assertEqual(names, set(PAYLOAD_MEMBERS) | {MANIFEST_MEMBER})
        self.assertFalse(names.intersection({
            "source-games.csv", "opponents.csv", "venues.csv", "conferences.csv",
            "notes.md", "source-notes.md",
        }))

    def test_30_verify_does_not_apply_new_research_rules_to_inherited_rows(self):
        self._write_baseline(baseline_raw_text="")
        self._recommit_baseline()
        self._freeze()
        self.assertEqual(
            verify_expansion(self.repo, self.output)["status"],
            "VERIFIED_EXPANSION_RESEARCH_FROZEN",
        )

    def test_31_freeze_and_verify_do_not_mutate_tracked_repository_data(self):
        before = git(self.repo, "status", "--porcelain")
        tracked_before = git(self.repo, "ls-files", "-s")
        self._freeze()
        verify_expansion(self.repo, self.output)
        self.assertEqual(git(self.repo, "status", "--porcelain"), before)
        self.assertEqual(git(self.repo, "ls-files", "-s"), tracked_before)

    def test_32_manifest_records_exact_required_baseline_fingerprints(self):
        baseline = authenticate_baseline(self.repo, "legacy", self.base)
        self._freeze()
        manifest = self._manifest()
        recorded = manifest["baseline"]
        self.assertEqual(recorded["program_row_sha256"], baseline["program_row_sha256"])
        self.assertEqual(recorded["top_level_scope_row_sha256"], baseline["scope_row_sha256"])
        self.assertEqual(recorded["accomplishment_row_status"], "PRESENT")
        self.assertEqual(recorded["accomplishment_row_sha256"], baseline["accomplishment_row_sha256"])
        self.assertEqual(recorded["package_member_sha256"], baseline["package_member_sha256"])

    def test_33_manifest_payload_hashes_cover_all_non_manifest_members(self):
        self._freeze()
        manifest = self._manifest()
        self.assertEqual(
            set(manifest["frozen_payload_member_sha256"]),
            set(PAYLOAD_MEMBERS),
        )

    def test_34_fresh_verify_rejects_member_byte_drift(self):
        self._freeze()
        with zipfile.ZipFile(self.output) as archive:
            members = {name: archive.read(name) for name in archive.namelist()}
        members["expansion-notes.md"] += b"tampered\n"
        write_deterministic_zip(self.output, members)
        with self.assertRaises(ExpansionFreezeError):
            verify_expansion(self.repo, self.output)


    def _write_v2_mixed_delta(self):
        """One inherited unpublished game plus two genuinely new games."""
        source_path = self.repo / "schools/legacy/source-games.csv"
        with source_path.open(encoding="utf-8", newline="") as handle:
            inherited = list(csv.DictReader(handle))
        reused = source_row("BASE-EARLY", "1968-1969", "baseline-opp", "Baseline Opp")
        inherited.append(reused)
        write_csv(source_path, SOURCE_FIELDS, inherited)
        self._recommit_baseline()

        accounting = self._rows("expansion-season-accounting.csv")
        accounting[0]["identified_competitive_game_count"] = "2"
        self._rewrite("expansion-season-accounting.csv", SEASON_ACCOUNTING_FIELDS, accounting)
        write_csv(
            self.delta / "expansion-inherited-source-references.csv",
            freeze.INHERITED_SOURCE_REFERENCE_FIELDS,
            [{
                "source_game_id": "BASE-EARLY",
                "season_label": "1968-1969",
                "baseline_row_sha256": canonical_row_sha256(reused),
                "evidence_basis": "Exact inherited unpublished source-game row",
            }],
        )
        authority = {
            "baseline_scope": "1970-71+",
            "accepted_scope": "INCEPTION+",
            "authority_kind": "OWNER_SUPERSESSION",
            "owner_decision_reference": "Explicit final owner scope ruling",
            "scope_notes": "Owner confirmed top level from 1968-69 inception",
        }
        self._write_scope_authority(authority)

    def _write_scope_authority(self, authority):
        (self.delta / "expansion-scope-authority.json").write_text(
            json.dumps(authority, sort_keys=True, separators=(",", ":")) + "\n",
            encoding="utf-8",
        )

    def test_35_v2_hash_bound_inherited_unpublished_mixed_season(self):
        self._write_v2_mixed_delta()
        report = self._freeze()
        self.assertEqual(report["status"], "EXPANSION_RESEARCH_FROZEN")
        manifest = self._manifest()
        self.assertEqual(manifest["schema_version"], 2)
        self.assertEqual(manifest["expansion"]["supplemental_source_game_count"], 2)
        self.assertEqual(manifest["expansion"]["inherited_reused_source_game_count"], 1)
        self.assertEqual(manifest["expansion"]["total_expansion_source_game_count"], 3)
        self.assertEqual(
            manifest["scope_authority"]["target_program_scope_fields"]["history_start_season"],
            "1968-1969",
        )
        self.assertEqual(
            manifest["scope_authority"]["target_program_scope_fields"]["history_scope_basis"],
            "ALWAYS_TOP_LEVEL_FROM_INCEPTION",
        )
        self.assertEqual(
            manifest["scope_authority"]["baseline_scope_row_sha256"],
            authenticate_baseline(self.repo, "legacy", self.base)["scope_row_sha256"],
        )
        self.assertEqual(
            verify_expansion(self.repo, self.output)["status"],
            "VERIFIED_EXPANSION_RESEARCH_FROZEN",
        )
        with zipfile.ZipFile(self.output) as archive:
            self.assertNotIn("source-games.csv", archive.namelist())
            self.assertIn("expansion-inherited-source-references.csv", archive.namelist())

    def test_36_v2_reuses_exact_inherited_id_without_duplication(self):
        self._write_v2_mixed_delta()
        self._freeze()
        with zipfile.ZipFile(self.output) as archive:
            fields, rows = freeze._csv_bytes(
                archive.read("expansion-source-games.csv"), "supplemental"
            )
            self.assertEqual([row["source_game_id"] for row in rows], ["EXP-1", "EXP-2"])
            self.assertNotIn("BASE-EARLY", [row["source_game_id"] for row in rows])

    def test_37_v2_missing_required_inherited_reference_fails(self):
        self._write_v2_mixed_delta()
        self._rewrite(
            "expansion-inherited-source-references.csv",
            freeze.INHERITED_SOURCE_REFERENCE_FIELDS, [],
        )
        with self.assertRaisesRegex(ExpansionFreezeError, "reference census must be complete"):
            self._freeze()

    def test_38_v2_forged_reused_source_hash_fails(self):
        self._write_v2_mixed_delta()
        refs = self._rows("expansion-inherited-source-references.csv")
        refs[0]["baseline_row_sha256"] = "0" * 64
        self._rewrite(
            "expansion-inherited-source-references.csv",
            freeze.INHERITED_SOURCE_REFERENCE_FIELDS, refs,
        )
        with self.assertRaisesRegex(ExpansionFreezeError, "hash mismatch"):
            self._freeze()

    def test_39_v2_published_inherited_source_reference_fails(self):
        self._write_v2_mixed_delta()
        refs = self._rows("expansion-inherited-source-references.csv")
        refs.append({
            "source_game_id": "BASE-1",
            "season_label": "1970-1971",
            "baseline_row_sha256": "0" * 64,
            "evidence_basis": "should be prohibited",
        })
        self._rewrite(
            "expansion-inherited-source-references.csv",
            freeze.INHERITED_SOURCE_REFERENCE_FIELDS, refs,
        )
        with self.assertRaisesRegex(ExpansionFreezeError, "published"):
            self._freeze()

    def test_40_v2_mixed_season_count_cannot_omit_reused_game(self):
        self._write_v2_mixed_delta()
        accounting = self._rows("expansion-season-accounting.csv")
        accounting[0]["identified_competitive_game_count"] = "1"
        self._rewrite("expansion-season-accounting.csv", SEASON_ACCOUNTING_FIELDS, accounting)
        with self.assertRaisesRegex(ExpansionFreezeError, "ACTIVE count"):
            self._freeze()

    def test_41_v2_scope_supersession_must_claim_owner_authority(self):
        self._write_v2_mixed_delta()
        authority = json.loads(
            (self.delta / "expansion-scope-authority.json").read_text(encoding="utf-8")
        )
        authority["authority_kind"] = "BASELINE_CONFIRMED"
        self._write_scope_authority(authority)
        with self.assertRaisesRegex(ExpansionFreezeError, "OWNER_SUPERSESSION"):
            self._freeze()

    def test_42_v2_rejects_changed_baseline_scope_and_arbitrary_scope(self):
        self._write_v2_mixed_delta()
        authority = json.loads(
            (self.delta / "expansion-scope-authority.json").read_text(encoding="utf-8")
        )
        authority["baseline_scope"] = "1967-68+"
        self._write_scope_authority(authority)
        with self.assertRaisesRegex(ExpansionFreezeError, "inherited top-level scope"):
            self._freeze()
        authority["baseline_scope"] = "1970-71+"
        authority["accepted_scope"] = "1968-69..1969-70|1971-72+"
        self._write_scope_authority(authority)
        with self.assertRaisesRegex(ExpansionFreezeError, "one open first-top-level interval"):
            self._freeze()

    def test_42a_v2_owner_supersession_supports_later_first_top_level_season(self):
        self._write_v2_mixed_delta()
        authority = json.loads(
            (self.delta / "expansion-scope-authority.json").read_text(encoding="utf-8")
        )
        authority["accepted_scope"] = "1971-72+"
        authority["scope_notes"] = "Owner moved accepted top-level start one season later"
        self._write_scope_authority(authority)
        report = self._freeze()
        self.assertEqual(report["status"], "EXPANSION_RESEARCH_FROZEN")
        manifest = self._manifest()
        projected = manifest["scope_authority"]["target_program_scope_fields"]
        self.assertEqual(projected["history_start_season"], "1971-1972")
        self.assertEqual(projected["history_scope_intervals"], "")
        self.assertEqual(projected["history_scope_status"], "OWNER_CONFIRMED")
        self.assertEqual(projected["history_scope_basis"], "FIRST_TOP_LEVEL_SEASON")
        self.assertEqual(
            projected["history_scope_notes"],
            "Owner moved accepted top-level start one season later",
        )
        self.assertEqual(
            verify_expansion(self.repo, self.output)["status"],
            "VERIFIED_EXPANSION_RESEARCH_FROZEN",
        )

    def test_42b_v2_first_top_level_supersession_cannot_predate_inception(self):
        self._write_v2_mixed_delta()
        authority = json.loads(
            (self.delta / "expansion-scope-authority.json").read_text(encoding="utf-8")
        )
        authority["accepted_scope"] = "1915-16+"
        self._write_scope_authority(authority)
        with self.assertRaisesRegex(ExpansionFreezeError, "predates researched inception"):
            self._freeze()

    def test_43_v2_rejects_duplicate_id_across_new_and_reused(self):
        self._write_v2_mixed_delta()
        sources = self._rows("expansion-source-games.csv")
        sources[0]["source_game_id"] = "BASE-EARLY"
        self._rewrite("expansion-source-games.csv", SOURCE_FIELDS, sources)
        with self.assertRaises(ExpansionFreezeError):
            self._freeze()

    def test_44_v2_repeat_freeze_is_deterministic_and_fresh_verification_fail_closed(self):
        self._write_v2_mixed_delta()
        one = self._freeze()
        second = self.root / "v2-second.zip"
        two = self._freeze(output=second)
        self.assertEqual(one["zip_sha256"], two["zip_sha256"])
        self.assertEqual(self.output.read_bytes(), second.read_bytes())
        self._rewrite_artifact_manifest(
            lambda manifest: manifest["scope_authority"].__setitem__(
                "accepted_scope", "1970-71+"
            )
        )
        with self.assertRaises(ExpansionFreezeError):
            verify_expansion(self.repo, self.output)

    def test_45_v2_reused_row_may_have_research_accounted_residual(self):
        self._write_v2_mixed_delta()
        self._rewrite("expansion-residuals.csv", RESIDUAL_FIELDS, [{
            "residual_id": "R-1",
            "season_label": "1968-1969",
            "source_game_id": "BASE-EARLY",
            "residual_category": "VENUE_DETAIL",
            "status": "NONBLOCKING_RESEARCHED",
            "research_basis": "Completed bounded historical site source review",
        }])
        self._freeze()
        self.assertEqual(
            verify_expansion(self.repo, self.output)["status"],
            "VERIFIED_EXPANSION_RESEARCH_FROZEN",
        )



if __name__ == "__main__":
    unittest.main()
