"""Exact multi-tenure Phase 0 inversion; real synthetic Git objects."""
import copy
import hashlib
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from all_history_expansion_display_successor_guard import _csv_bytes, _reconstruct_frozen_venues
from expansion_venue_phase0_contract import (ACTIONS, CONTRACT, frozen_relationship_rebase_inputs,
                                               reverse_relationship_rebase)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


class DisplayInverseTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.repo = Path(self.tmp.name)
        self.git("init", "-q")
        self.git("config", "user.name", "Fixture")
        self.git("config", "user.email", "fixture@example.invalid")
        self.old = {"venue_key": "arena-a", "venue_id": "VEN-000001", "city": "Example", "state": "VA",
                    "notes": "original", "relationship_start": "1980", "relationship_end": "1990",
                    "games_currently_assigned": "0"}
        earlier = dict(self.old, relationship_start="1950", relationship_end="1960", notes="earlier")
        first = dict(self.old, venue_key="arena-b", venue_id="", city="Example ", state="Virginia",
                     relationship_start="1961", relationship_end="1979", notes=" first ", games_currently_assigned="8")
        later = dict(first, relationship_start="1991", relationship_end="2000", notes="", games_currently_assigned="3")
        self.frozen = [self.old, earlier, first, later]
        self.fields = list(self.old)
        self.registry = [{"venue_key": "arena-a", "venue_id": "VEN-000001", "city": "Example", "state": "VA"},
                         {"venue_key": "arena-b-current", "venue_id": "VEN-000002", "city": "Example", "state": "VA"}]
        self.write("schools/sample/venues.csv", _csv_bytes(self.fields, [self.old]))
        self.write("data/reference/venues.csv", _csv_bytes(list(self.registry[0]), self.registry))
        self.git("add", ".")
        self.git("commit", "-qm", "Inherited baseline")
        self.parent = self.git("rev-parse", "HEAD")
        self.partition = {"inherited_relationship_count": 1, "appended_relationship_count": 3, "physical_anchor_count": 1,
                          "physical_anchor_indexes": [2], "appended_relationships": [
                              {"index": 1, "venue_key": "arena-a", "action": "ADD_INHERITED_RELATIONSHIP"},
                              {"index": 2, "venue_key": "arena-b", "action": "NEW_SUPPLEMENTAL"},
                              {"index": 3, "venue_key": "arena-b", "action": "ADD_SUPPLEMENTAL_RELATIONSHIP"}]}
        self.digest = sha(_csv_bytes(self.fields, self.frozen))
        self.manifest = {"kind": "ALL_HISTORY_EXPANSION_INTEGRATION_FREEZE", "status": "INTEGRATION_FROZEN",
                         "school_key": "sample", "integration_base_sha": self.parent,
                         "candidate_member_sha256": {"venues.csv": self.digest},
                         "venue_relationship_contract": CONTRACT, "venue_relationship_partition": self.partition,
                         "venue_relationship_rebase_inputs": frozen_relationship_rebase_inputs(self.frozen, self.partition),
                         "venue_support_actions": {a: int(a in {"NEW_SUPPLEMENTAL", "ADD_INHERITED_RELATIONSHIP", "ADD_SUPPLEMENTAL_RELATIONSHIP"}) for a in ACTIONS},
                         "venue_reconciliation_census": {"schema_version": 1, "blocker_count": 0, "venue_count": 1, "rows": [
                             {"venue_key": "arena-b", "target_venue_key": "arena-b-current", "target_venue_id": "VEN-000002",
                              "research_venue_id": "", "city": "Example", "state": "Virginia", "classification": "SAFE_REPRESENTATION_REUSE"}]}}
        self.current = copy.deepcopy(self.frozen)
        for row in self.current[2:]:
            row.update(venue_key="arena-b-current", venue_id="VEN-000002", city="Example", state="VA")
            note = row["notes"].strip()
            row["notes"] = note + (" " if note else "") + "Integration rebase resolved final global venue ID VEN-000002."
        self.write("schools/sample/venues.csv", _csv_bytes(self.fields, self.current))
        self.git("add", ".")
        self.git("commit", "-qm", "Stage sample all-history expansion Phase 0")
        self.commit = self.git("rev-parse", "HEAD")

    def git(self, *args):
        return subprocess.check_output(["git", "-C", str(self.repo), *args], stderr=subprocess.STDOUT).decode().strip()

    def write(self, path, data):
        p = self.repo / path
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)

    def verify(self, rows=None, manifest=None):
        return _reconstruct_frozen_venues(self.repo, "sample", self.commit,
            _csv_bytes(self.fields, self.current if rows is None else rows), self.digest,
            self.manifest if manifest is None else manifest)

    def test_venue_only_phase0_and_package_preserving_main_merge(self):
        from all_history_expansion_display_successor_guard import (
            PACKAGE_NAMES, permits_authenticated_display_successor,
        )
        # Add unchanged fixture members at the inherited baseline, then
        # reconstruct a real single-parent Phase 0 and two-parent main refresh.
        self.git("checkout", "--detach", self.parent)
        for name in PACKAGE_NAMES:
            if name != "venues.csv":
                self.write("schools/sample/" + name, b"unchanged fixture\n")
        self.git("add", ".")
        self.git("commit", "--amend", "-qm", "Inherited baseline with package")
        parent = self.git("rev-parse", "HEAD")
        self.manifest["integration_base_sha"] = parent
        hashes = {name: sha((self.repo / "schools/sample" / name).read_bytes())
                  for name in PACKAGE_NAMES}
        hashes["venues.csv"] = self.digest
        self.write("schools/sample/venues.csv", _csv_bytes(self.fields, self.current))
        self.git("add", ".")
        self.git("commit", "-qm", "Stage sample all-history expansion Phase 0")
        phase0 = self.git("rev-parse", "HEAD")
        def verify():
            return permits_authenticated_display_successor(
                self.repo, "sample", hashes, integration_freeze=self.manifest)
        self.assertTrue(verify())
        self.git("checkout", "--detach", parent)
        self.write("tooling.txt", b"unrelated main change\n")
        self.git("add", ".")
        self.git("commit", "-qm", "Tooling refresh")
        main = self.git("rev-parse", "HEAD")
        self.git("checkout", "--detach", phase0)
        self.git("merge", "--no-ff", "-m", "Refresh main", main)
        self.assertTrue(verify())
        self.write("schools/sample/source-games.csv", b"changed evidence\n")
        self.assertFalse(verify())
        self.git("checkout", "--", "schools/sample/source-games.csv")
        rows = copy.deepcopy(self.current)
        rows[-1]["relationship_end"] = "2001"
        self.write("schools/sample/venues.csv", _csv_bytes(self.fields, rows))
        self.assertFalse(verify())
        self.git("add", ".")
        self.git("commit", "-qm", "Unrelated venue mutation")
        self.assertFalse(verify())

    def test_exact_reuse_inverse_preserves_each_tenure_and_original_whitespace(self):
        self.assertTrue(self.verify())

    def test_historical_and_assignment_drift_fail(self):
        for index, field, value in [(0, "relationship_start", "1981"), (1, "notes", "changed"),
                                    (2, "games_currently_assigned", "9"), (3, "relationship_end", "2001")]:
            rows = copy.deepcopy(self.current)
            rows[index][field] = value
            self.assertFalse(self.verify(rows))

    def test_rebased_representation_drift_fails(self):
        for field, value in [("city", "Other"), ("state", "NY"), ("venue_id", "VEN-000003"), ("notes", "changed")]:
            rows = copy.deepcopy(self.current)
            rows[3][field] = value
            self.assertFalse(self.verify(rows))

    def test_missing_or_tampered_inverse_inputs_fail(self):
        for modify in (lambda m: m.pop("venue_relationship_rebase_inputs"),
                       lambda m: m["venue_relationship_rebase_inputs"][0]["fields"].update(notes="wrong"),
                       lambda m: m["venue_relationship_rebase_inputs"].append(m["venue_relationship_rebase_inputs"][0])):
            manifest = copy.deepcopy(self.manifest)
            modify(manifest)
            self.assertFalse(self.verify(manifest=manifest))

    def test_reordered_tenures_fail(self):
        self.assertFalse(self.verify([*self.current[:2], self.current[3], self.current[2]]))

    def test_false_new_registration_fails_against_actual_parent_registry(self):
        manifest = copy.deepcopy(self.manifest)
        manifest["venue_reconciliation_census"]["rows"][0]["classification"] = "NEW_GLOBAL_IDENTITY"
        self.assertFalse(self.verify(manifest=manifest))

    def test_new_registration_inverse(self):
        manifest = copy.deepcopy(self.manifest)
        item = manifest["venue_reconciliation_census"]["rows"][0]
        item.update(classification="NEW_GLOBAL_IDENTITY", target_venue_id="")
        registry = {r["venue_key"]: r for r in self.registry}
        registry["arena-b-current"] = dict(registry["arena-b-current"], state="Virginia")
        parent = {"arena-a": registry["arena-a"]}
        rows = copy.deepcopy(self.current)
        for row in rows[2:]:
            row.update(city="Example ", state="Virginia")
        self.assertEqual(reverse_relationship_rebase(rows, [self.old], manifest, registry, parent), self.frozen)

    def test_manifest_verifier_checks_exact_restoration_inputs(self):
        from all_history_expansion_integration import (
            PACKAGE_FILES, STAGE1_REPORT, canonical_bytes, verify_manifest_bytes, IntegrationAuthorityError,
        )
        root = self.repo / "candidate"
        root.mkdir()
        manifest = copy.deepcopy(self.manifest)
        manifest.update(tracked_mutation="NONE", release_authority=False)
        members = {name: b"fixture\n" for name in PACKAGE_FILES}
        members["venues.csv"] = _csv_bytes(self.fields, self.frozen)
        for name, data in members.items():
            (root / name).write_bytes(data)
        report = canonical_bytes({"census": {"venue_relationship_contract": CONTRACT,
                                             "venue_relationship_partition": self.partition}})
        (root / STAGE1_REPORT).write_bytes(report)
        manifest.update(candidate_member_sha256={name: sha(data) for name, data in members.items()},
                        stage1_report_sha256=sha(report))
        def check():
            manifest["manifest_self_fingerprint_sha256"] = ""
            manifest["manifest_self_fingerprint_sha256"] = sha(canonical_bytes(manifest))
            return verify_manifest_bytes(canonical_bytes(manifest), root)
        self.assertEqual(check()["venue_relationship_rebase_inputs"], self.manifest["venue_relationship_rebase_inputs"])
        manifest["venue_relationship_rebase_inputs"][0]["fields"]["notes"] = "altered"
        with self.assertRaisesRegex(IntegrationAuthorityError, "REBASE_INPUT_DRIFT"):
            check()
        del manifest["venue_relationship_rebase_inputs"]
        with self.assertRaisesRegex(IntegrationAuthorityError, "REBASE_INPUT_DRIFT"):
            check()

    def test_nested_rehearsal_requires_exact_restoration_even_without_rebase(self):
        from onboard_school import _validated_expansion_freeze_bytes, WorkflowError
        from integration_freeze_guard import build_source_game_semantic_snapshot, semantic_snapshot_sha256
        from all_history_expansion_integration import PACKAGE_FILES, canonical_bytes
        school = self.repo / "schools" / "sample"
        raw = {name: b"fixture\n" for name in PACKAGE_FILES}
        raw["venues.csv"] = _csv_bytes(self.fields, self.frozen)
        raw["source-games.csv"] = b"source_game_id\ng1\n"
        for name, data in raw.items():
            (school / name).write_bytes(data)
        snapshot = build_source_game_semantic_snapshot(school / "source-games.csv")
        manifest = copy.deepcopy(self.manifest)
        hashes = {name: sha(data) for name, data in raw.items()}
        manifest.update(schema_version=1, research_base_sha=self.parent, protected_main_sha=self.parent,
                        tracked_mutation="NONE", release_authority=False, candidate_member_sha256=hashes,
                        package_member_sha256=hashes, venue_reconciliation=None, venue_reconciliation_sha256="",
                        source_game_semantic_guard={"snapshot": snapshot, "snapshot_sha256": semantic_snapshot_sha256(snapshot)})
        folder = self.repo / ".onboarding" / "sample"
        folder.mkdir(parents=True)
        def check():
            manifest["manifest_self_fingerprint_sha256"] = ""
            manifest["manifest_self_fingerprint_sha256"] = sha(canonical_bytes(manifest))
            payload = canonical_bytes(manifest)
            (folder / "integration-freeze.json").write_bytes(payload)
            return _validated_expansion_freeze_bytes(self.repo, "sample")
        self.assertEqual(check(), (folder / "integration-freeze.json").read_bytes())
        manifest["venue_relationship_rebase_inputs"][0]["fields"]["notes"] = "changed"
        with self.assertRaisesRegex(WorkflowError, "relationship restoration invalid"):
            check()
        del manifest["venue_relationship_rebase_inputs"]
        with self.assertRaisesRegex(WorkflowError, "relationship restoration invalid"):
            check()

    def test_legacy_no_revised_authority_still_uses_existing_guard(self):
        manifest = copy.deepcopy(self.manifest)
        for name in ("venue_relationship_contract", "venue_relationship_partition", "venue_relationship_rebase_inputs"):
            del manifest[name]
        self.assertFalse(self.verify(manifest=manifest))


if __name__ == "__main__":
    unittest.main()
