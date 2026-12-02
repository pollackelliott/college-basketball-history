import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from expansion_venue_phase0_rebase import rebase_relationships
from onboarding_plan import WorkflowError
from stage_research_portfolio import rebase_venues


def venue(key, vid, start, end, count, first="", last="", **changes):
    return {"source_program_key": "sample", "venue_key": key, "venue_id": vid,
            "canonical_name": key.title(), "aliases": "", "city": "Sampleville", "state": "VA",
            "relationship_type": "PRIMARY_HOME", "relationship_start": start,
            "relationship_end": end, "relationship_date_precision": "YEAR",
            "games_currently_assigned": count, "first_assigned_game": first,
            "last_assigned_game": last, "source_basis": "facility archive", "site_rule": "accepted home chronology",
            "notes": "accepted", **changes}


class RebaseRelationshipTests(unittest.TestCase):
    def setUp(self):
        self.old = venue("arena-a", "VEN-000001", "1980", "1990", "0")
        self.earlier = venue("arena-a", "VEN-000001", "1950", "1960", "1", "1955-01-01", "1955-01-01")
        self.new = venue("arena-b", "", "1961", "1979", "1", "1970-01-01", "1970-01-01")
        self.returned = venue("arena-b", "", "1991", "2000", "1", "1995-01-01", "1995-01-01")
        self.candidate = [self.old, self.earlier, self.new, self.returned]
        self.partition = {"physical_anchor_indexes": [2], "inherited_relationship_count": 1,
            "appended_relationships": [{"index": i, "venue_key": self.candidate[i]["venue_key"], "action": action}
             for i, action in [(1, "ADD_INHERITED_RELATIONSHIP"), (2, "NEW_SUPPLEMENTAL"), (3, "ADD_SUPPLEMENTAL_RELATIONSHIP")]]}
        self.registry = [{"venue_id": "VEN-000001", "venue_key": "arena-a", "display_name": "Arena-A", "city": "Sampleville", "state": "VA"}]
        self.sources = [{"source_game_id": f"g{i}", "curated_venue_name": r["canonical_name"], "city": r["city"],
                         "state": r["state"], "game_date": r["first_assigned_game"]} for i,r in enumerate(self.candidate[1:],1)]

    def run_rebase(self, **changes):
        args = dict(school="sample", candidate=self.candidate, partition=self.partition, anchors=[self.new],
                    global_venues=[dict(r) for r in self.registry], global_names=[], existing_school_venues=[],
                    venue_reconciliation={}, source_games=self.sources)
        return rebase_relationships(**(args | changes))

    def test_real_rebase_registers_once_and_preserves_all_summaries(self):
        original = [dict(r) for r in self.candidate]
        with patch("stage_research_portfolio.refresh_local_venue_assignment_summaries", side_effect=AssertionError("anchor summary refresh forbidden")):
            result, registry, names, mappings = self.run_rebase()
        self.assertEqual(len(registry), 2)
        self.assertEqual(len(mappings), 1)
        self.assertEqual(result[:2], original[:2])
        self.assertEqual(result[2]["venue_id"], "VEN-000002")
        self.assertEqual(result[3]["venue_id"], "VEN-000002")
        self.assertEqual(self.candidate, original)
        for before, after in zip(original, result):
            for field in ("games_currently_assigned", "first_assigned_game", "last_assigned_game", "relationship_start", "relationship_end", "source_basis", "site_rule"):
                self.assertEqual(before[field], after[field])

    def test_no_game_facility_still_registered(self):
        self.new.update(games_currently_assigned="0", first_assigned_game="", last_assigned_game="")
        self.returned.update(games_currently_assigned="0", first_assigned_game="", last_assigned_game="")
        result, registry, _, _ = self.run_rebase(source_games=[])
        self.assertEqual(len(registry), 2)
        self.assertEqual([r["games_currently_assigned"] for r in result[-2:]], ["0", "0"])

    def test_inherited_only_addition_never_registers(self):
        partition = dict(self.partition, physical_anchor_indexes=[], appended_relationships=self.partition["appended_relationships"][:1])
        result, registry, _, mappings = self.run_rebase(candidate=self.candidate[:2], partition=partition, anchors=[])
        self.assertEqual(result, self.candidate[:2])
        self.assertEqual(registry, self.registry)
        self.assertEqual(mappings, [])

    def test_inherited_physical_mismatch_rejected(self):
        self.earlier["city"] = "Wrong City"
        with self.assertRaisesRegex(WorkflowError, "no longer matches registry"):
            self.run_rebase()

    def test_later_tenure_physical_chronology_checked(self):
        self.registry.append({"venue_key": "arena-b", "venue_id": "VEN-000002", "display_name": "Arena-B",
                              "city": "Sampleville", "state": "VA", "closed": "1985"})
        with self.assertRaisesRegex(WorkflowError, "physical venue chronology conflict"):
            self.run_rebase()

    def test_unbound_reconciliation_rejected(self):
        with self.assertRaisesRegex(WorkflowError, "exact physical-anchor"):
            self.run_rebase(venue_reconciliation={"arena-a": {"action": "REUSE_CURRENT_IDENTITY"}})

    def test_ordinary_rebase_default_refresh_remains_enabled(self):
        with patch("stage_research_portfolio.refresh_local_venue_assignment_summaries") as refresh:
            rebase_venues("sample", [dict(self.new)], [dict(r) for r in self.registry], [], source_games=self.sources)
            refresh.assert_called_once()


class DisposablePreviewTests(unittest.TestCase):
    def test_real_git_fixture_preview_preserves_tenures_and_registers_once(self):
        import tempfile
        import subprocess
        from all_history_expansion_integration import (MANIFEST_NAME, PACKAGE_FILES, STAGE1_REPORT,
            canonical_bytes, csv_rows, sha256, venue_reconciliation_inventory)
        from all_history_expansion_freeze import canonical_row_sha256
        from all_history_expansion_phase0_preview import preview_phase0
        from expansion_implementation_stage1 import render_csv
        from expansion_venue_phase0_contract import ACTIONS, CONTRACT, partition_relationships, registration_anchor_rows, row_hash, frozen_relationship_rebase_inputs
        fixture = RebaseRelationshipTests()
        fixture.setUp()
        original = fixture.candidate
        provenance = [{"action": action, "support_id": str(index), "venue_key": original[index]["venue_key"],
                       "candidate_sha256": row_hash(original[index]), "baseline_row_sha256": row_hash(original[0]) if index == 1 else ""}
                      for index, action in [(1, "ADD_INHERITED_RELATIONSHIP"), (2, "NEW_SUPPLEMENTAL"), (3, "ADD_SUPPLEMENTAL_RELATIONSHIP")]]
        counts = {action: sum(p["action"] == action for p in provenance) for action in ACTIONS}
        partition = partition_relationships(original[:1], original, provenance, counts)
        anchors = registration_anchor_rows(original, partition)
        program = {"program_key": "sample", "history_start_season": "1980-1981", "history_coverage_status": "LEGACY_TOP_LEVEL_ONLY",
                   "program_inception_season": "", "public_page_enabled": "Yes"}
        target = dict(program, history_coverage_status="COMPLETE_INSTITUTIONAL", program_inception_season="1950-1951")
        scope = {"school": "Sample", "top_level_scope": "1980-81+"}
        global_fields = ["venue_id", "venue_key", "display_name", "city", "state", "opened", "closed", "date_precision", "identity_status", "source_basis", "notes"]
        registry = [{field: fixture.registry[0].get(field, "") for field in global_fields}]
        global_name_fields = ["venue_id", "venue_name", "normalized_name", "name_type", "valid_from", "valid_to", "date_precision", "source_basis", "notes"]
        source_fields = list(fixture.sources[0])
        inherited = {"source-games.csv": render_csv(source_fields, []), "opponents.csv": b"source_opponent_label,canonical_opponent_key\n",
                     "venues.csv": render_csv(list(original[0]), original[:1]), "conferences.csv": b"conference_key\n",
                     "notes.md": b"# Original\n", "source-notes.md": b"# Sources\n"}
        candidate = dict(inherited, **{"source-games.csv": render_csv(source_fields, fixture.sources), "venues.csv": render_csv(list(original[0]), original)})
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); repo = root / "repo"; repo.mkdir(); frozen = root / "frozen"; frozen.mkdir()
            def git(*args):
                return subprocess.check_output(["git", "-C", str(repo), *args], stderr=subprocess.STDOUT).decode().strip()
            git("init", "-q"); git("config", "user.email", "fixture@example.invalid"); git("config", "user.name", "Fixture")
            files = {f"schools/sample/{name}": data for name, data in inherited.items()}
            files.update({"data/reference/programs.csv": render_csv(list(program), [program]),
                          "data/reference/program-top-level-scope.csv": render_csv(list(scope), [scope]),
                          "data/reference/venues.csv": render_csv(global_fields, registry),
                          "data/reference/venue-names.csv": render_csv(global_name_fields, []),
                          "data/reference/program-names.csv": b"program_key,alias_name\n"})
            for path, data in files.items():
                full = repo / path; full.parent.mkdir(parents=True, exist_ok=True); full.write_bytes(data)
            git("add", "--", "schools", "data"); git("commit", "-qm", "Synthetic inherited baseline")
            main = git("rev-parse", "HEAD"); git("update-ref", "refs/remotes/origin/main", main)
            report = {"census": {"venue_relationship_contract": CONTRACT, "venue_relationship_partition": partition,
                                 "venue_support_provenance": provenance, "venue_support_actions": counts},
                      "global_venue_reconciliation": {"counts": {"NEW_GLOBAL_VENUE_REGISTRATION_REQUIRED": 1}}}
            for name, data in candidate.items():
                (frozen / name).write_bytes(data)
            (frozen / STAGE1_REPORT).write_bytes(canonical_bytes(report))
            census = venue_reconciliation_inventory(anchors, registry, [], school_key="sample", existing_school_venues=[], venue_reconciliation={})
            manifest = {"kind": "ALL_HISTORY_EXPANSION_INTEGRATION_FREEZE", "status": "INTEGRATION_FROZEN", "school_key": "sample",
                        "protected_main_sha": main, "research_base_sha": main, "candidate_member_sha256": {k: sha256(v) for k, v in candidate.items()},
                        "stage1_report_sha256": sha256(canonical_bytes(report)), "baseline_package_member_sha256": {k: sha256(v) for k, v in inherited.items()},
                        "baseline_program_row_sha256": canonical_row_sha256(program), "frozen_program_projection_sha256": canonical_row_sha256(target),
                        "top_level_scope_row_sha256": canonical_row_sha256(scope), "frozen_scope_projection_sha256": canonical_row_sha256(scope),
                        "frozen_program_projection": target, "frozen_scope_projection": scope, "scope_mutation_authorized": False,
                        "opponent_support_actions": {"NEW_SUPPLEMENTAL": 0}, "venue_support_actions": counts,
                        "venue_relationship_contract": CONTRACT, "venue_relationship_partition": partition, "venue_reconciliation": None,
                        "venue_relationship_rebase_inputs": frozen_relationship_rebase_inputs(original, partition),
                        "venue_reconciliation_sha256": "", "venue_reconciliation_census": census,
                        "source_preservation": {"combined_count": 3, "inherited_count": 0, "supplemental_count": 3},
                        "tracked_mutation": "NONE", "release_authority": False, "required_phase0_guards": [], "manifest_self_fingerprint_sha256": ""}
            manifest["manifest_self_fingerprint_sha256"] = sha256(canonical_bytes(manifest))
            (frozen / MANIFEST_NAME).write_bytes(canonical_bytes(manifest))
            output = root / "preview"
            result = preview_phase0(repo, frozen, output)
            self.assertEqual(result["global_venue_registration_count"], 1)
            self.assertEqual(result["supplemental_relationship_count"], 3)
            self.assertEqual(result["supplemental_venue_rows_rebased"], 1)
            self.assertEqual((output / "source-games.csv").read_bytes(), candidate["source-games.csv"])
            rows = csv_rows((output / "venues.csv").read_bytes(), "fixture")[1]
            self.assertEqual(rows[:2], original[:2])
            self.assertEqual(rows[2]["venue_id"], rows[3]["venue_id"])
            self.assertEqual([r["games_currently_assigned"] for r in rows], ["0", "1", "1", "1"])
            self.assertEqual(git("status", "--porcelain"), "")


if __name__ == "__main__":
    unittest.main()
