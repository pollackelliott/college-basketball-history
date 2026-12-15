"""Exact season-population nonadmission is distinct from individual exclusions."""
import copy
import json
import tempfile
import unittest
from pathlib import Path

import research_stage1_early_accounting_closeout as acc


class SeasonPopulationNonadmissionTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.registry = Path(self.tmp.name) / "authority.json"
        self.owner = "https://github.com/example/repo/blob/approved/owner.json"
        self.base = "a" * 40
        self.parent = "b" * 64
        self.members = {
            "structured-stage1-ledger.csv": b"research_game_id,season_label,game_inclusion\nA,1901-02,INCLUDED\n",
            "candidate-source-rows.csv": b"research_id,season,source_line\nA,1901-02,played\nX,1901-02,forfeit\n",
            "season-census.csv": b"season_label,accepted_or_identified_rows,known_played_wins,known_played_losses,known_played_ties,source_aggregate_wins,source_aggregate_losses,source_aggregate_games\n1901-02,1,1,0,0,1,0,1\n1902-03,0,0,0,0,,,\n",
            "owner.json": b"Owner approves nonadmission of separate suspension population in 1902-03.",
            "source1.txt": b"Suspension; independent team 20-13",
            "source2.txt": b"Earlier totals include 20-13",
        }
        self.residuals = [
            {"blocker_id": "E", "class": acc.EXCLUSION_BLOCKER,
             "season": "1901-02", "research_game_id": "X"},
            {"blocker_id": "S", "class": "UNRESOLVED_SEASON_POPULATION_ELIGIBILITY_EXCLUSION",
             "season": "1902-03"},
        ]
        def source(name, literal):
            return {"source_member": name, "member_sha256": acc.digest(self.members[name]),
                    "literal_excerpt": literal, "source_citation": "Institutional source",
                    "authority": "Institutional record"}
        self.exclusion = dict(source("candidate-source-rows.csv", "X,1901-02,forfeit"),
            blocker_id="E", candidate_id="X", season="1901-02",
            disposition="OWNER_APPROVED_NONADMISSION_UNRESOLVED_VARSITY_ELIGIBILITY",
            competitive_eligibility_established=False, claims_game_never_played=False,
            remaining_actionable_leads=[], historical_basis="Participation unestablished")
        self.population = {
            "blocker_id": "S", "season": "1902-03", "owner_disposition": self.owner,
            "owner_approval_member": "owner.json",
            "owner_approval_sha256": acc.digest(self.members["owner.json"]),
            "original_candidates_sha256": acc.digest(self.members["candidate-source-rows.csv"]),
            "original_candidate_game_ids": [], "identified_competitive_rows": 0,
            "recognized_varsity_eligibility_established": False,
            "competitive_game_count_established": False,
            "claims_no_basketball_played": False, "claims_zero_varsity_activity": False,
            "remaining_actionable_leads": [], "historical_basis": "Separate population",
            "source_assertions": [source("source1.txt", "Suspension; independent team 20-13"),
                                  source("source2.txt", "Earlier totals include 20-13")],
        }

    def audit(self, legacy=False, alter_authority=None):
        evidence = {"schema_version": 1, "school_key": "example", "research_base_sha": self.base,
                    "accounting_contradiction_seasons": [], "active_unquantified_seasons": [],
                    "eligibility_exclusions": [self.exclusion]}
        partition = {"aggregate": [], "accounting": [], "unquantified": [],
                     "unknown_result": [], "eligibility_exclusion": ["E"]}
        if not legacy:
            evidence["season_population_nonadmissions"] = [self.population]
            partition["season_population_nonadmission"] = ["S"]
        self.members[acc.COMPOSED_EVIDENCE] = acc.json_bytes(evidence)
        self.members["blocking-residuals.json"] = acc.json_bytes(self.residuals)
        authority = dict(copy.deepcopy(evidence), input_schema=acc.COMPOSED_SCHEMA,
            owner_disposition=self.owner, parent_checkpoint_sha256=self.parent,
            aggregate_only_seasons=[], identified_rows=1, blocker_partition=partition)
        for member, field in (("structured-stage1-ledger.csv", "identified_ledger_sha256"),
                              ("season-census.csv", "season_census_sha256"),
                              ("blocking-residuals.json", "blocking_residuals_sha256"),
                              (acc.COMPOSED_EVIDENCE, "component_evidence_sha256")):
            authority[field] = acc.digest(self.members[member])
        if alter_authority:
            alter_authority(authority)
        self.registry.write_bytes(acc.json_bytes({"schema_version": 1,
            "authority_type": "OWNER_APPROVED_EARLY_HISTORY_ACCOUNTING_CLOSEOUT", "cases": [authority]}))
        return acc.audit_composed_components(self.members, self.parent, "example",
                                             self.base, self.residuals, self.registry)

    def test_exact_population_and_individual_exclusion(self):
        report = self.audit()
        self.assertEqual(report["status"], "PASS", report)
        self.assertEqual(report["season_population_nonadmissions"], [self.population])
        self.assertEqual(report["eligibility_exclusions"], [self.exclusion])

    def test_legacy_individual_exclusion_unchanged(self):
        self.residuals.pop()
        report = self.audit(legacy=True)
        self.assertEqual(report["status"], "PASS", report)
        self.assertNotIn("season_population_nonadmissions", report)
        self.exclusion["candidate_id"] = ""
        self.assertEqual(self.audit(legacy=True)["status"], "FAIL")

    def test_invalid_population_fields_fail_even_when_registry_rebound(self):
        for field, value in (
            ("season", "1901-02"), ("blocker_id", "E"),
            ("owner_disposition", "https://github.com/other/owner"),
            ("owner_approval_sha256", "0" * 64), ("original_candidates_sha256", "0" * 64),
            ("original_candidate_game_ids", ["X"]), ("identified_competitive_rows", 1),
            ("recognized_varsity_eligibility_established", True),
            ("competitive_game_count_established", True),
            ("claims_no_basketball_played", True), ("claims_zero_varsity_activity", True),
            ("remaining_actionable_leads", ["unresolved"]), ("source_assertions", []),
        ):
            with self.subTest(field=field):
                old = self.population[field]
                self.population[field] = value
                self.assertEqual(self.audit()["status"], "FAIL")
                self.population[field] = old

    def test_candidate_game_in_population_fails_even_when_rebound(self):
        self.members["candidate-source-rows.csv"] += b"Y,1902-03,unresolved\n"
        self.population["original_candidates_sha256"] = acc.digest(self.members["candidate-source-rows.csv"])
        self.assertEqual(self.audit()["status"], "FAIL")

    def test_census_inferred_record_fails_even_when_rebound(self):
        self.members["season-census.csv"] = self.members["season-census.csv"].replace(
            b"1902-03,0,0,0,0,,,", b"1902-03,0,0,0,0,20,13,33")
        self.assertEqual(self.audit()["status"], "FAIL")

    def test_fabricated_blocker_game_id_fails(self):
        self.residuals[1]["research_game_id"] = "Y"
        self.assertEqual(self.audit()["status"], "FAIL")

    def test_literal_and_registry_binding_fail(self):
        self.population["source_assertions"][0]["literal_excerpt"] = "fabricated"
        self.assertEqual(self.audit()["status"], "FAIL")
        self.population["source_assertions"][0]["literal_excerpt"] = "Suspension; independent team 20-13"
        self.assertEqual(self.audit()["status"], "PASS")

        self.assertEqual(self.audit(alter_authority=lambda a: a.pop("season_population_nonadmissions"))["status"], "FAIL")
