import sys
import json
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from expansion_venue_phase0_contract import (ACTIONS, CONTRACT, global_census_support_rows,
    partition_relationships, registration_anchor_rows, row_hash)


def row(key="arena-a", vid="VEN-1", start="1980"):
    return {"venue_key": key, "venue_id": vid, "relationship_start": start}


def proof(action, candidate, old=None, sid="s1"):
    return {"action": action, "support_id": sid, "venue_key": candidate["venue_key"],
            "baseline_row_sha256": row_hash(old) if old is not None else "",
            "candidate_sha256": row_hash(candidate)}


class PartitionTests(unittest.TestCase):
    def setUp(self):
        self.old = row()
        self.early = row(start="1950")
        self.new = row("arena-b", "", "1960")
        self.returned = row("arena-b", "", "1990")
        self.support = [proof("ADD_INHERITED_RELATIONSHIP", self.early, self.old),
                        proof("ADD_SUPPLEMENTAL_RELATIONSHIP", self.returned, sid="s2"),
                        proof("NEW_SUPPLEMENTAL", self.new, sid="s3")]
        self.candidate = [self.old, self.early, self.returned, self.new]
        self.counts = {a: sum(p["action"] == a for p in self.support) for a in ACTIONS}

    def run_partition(self, candidate=None, support=None, counts=None, inherited=None):
        return partition_relationships([self.old] if inherited is None else inherited,
            self.candidate if candidate is None else candidate,
            self.support if support is None else support, self.counts if counts is None else counts)

    def test_three_appended_relationships_one_physical_anchor(self):
        result = self.run_partition()
        self.assertEqual(result["physical_anchor_indexes"], [3])
        self.assertEqual(result["appended_relationship_count"], 3)
        self.assertEqual(result["physical_anchor_count"], 1)

    def test_inherited_only_addition_requires_no_registration(self):
        counts = {a: int(a == "ADD_INHERITED_RELATIONSHIP") for a in ACTIONS}
        result = self.run_partition([self.old, self.early], self.support[:1], counts)
        self.assertEqual(result["physical_anchor_indexes"], [])

    def test_unproven_inherited_change(self):
        with self.assertRaisesRegex(ValueError, "unproven inherited"):
            self.run_partition([dict(self.old, relationship_start="1981"), *self.candidate[1:]])

    def test_hash_bound_append_order(self):
        with self.assertRaisesRegex(ValueError, "hash or key"):
            self.run_partition([self.old, self.early, self.new, self.returned])

    def test_missing_relationship(self):
        with self.assertRaisesRegex(ValueError, "missing appended"):
            self.run_partition(self.candidate[:-1])

    def test_wrong_action_count(self):
        with self.assertRaisesRegex(ValueError, "population mismatch"):
            self.run_partition(counts=dict(self.counts, NEW_SUPPLEMENTAL=2))

    def test_ambiguous_predecessor(self):
        with self.assertRaisesRegex(ValueError, "absent or ambiguous"):
            self.run_partition([self.old, *self.candidate], inherited=[self.old, self.old])

    def test_inherited_addition_cannot_change_id(self):
        bad = dict(self.early, venue_id="VEN-2")
        with self.assertRaisesRegex(ValueError, "changed physical ID"):
            self.run_partition([self.old, bad, *self.candidate[2:]],
                [proof("ADD_INHERITED_RELATIONSHIP", bad, self.old), *self.support[1:]])

    def test_new_tenure_cannot_lack_physical_anchor(self):
        with self.assertRaisesRegex(ValueError, "lacks matching physical anchor"):
            self.run_partition(self.candidate[:-1], self.support[:-1], dict(self.counts, NEW_SUPPLEMENTAL=0))

    def test_hash_bound_extension_targets_exact_inherited_row(self):
        changed = dict(self.old, relationship_start="1979")
        counts = {a: int(a == "EXTEND_INHERITED") for a in ACTIONS}
        result = self.run_partition([changed, self.early], [proof("EXTEND_INHERITED", changed, self.old)],
                                    counts, [self.old, self.early])
        self.assertEqual(result["appended_relationship_count"], 0)

    def test_anchor_union_retains_later_alias_for_collision_checks(self):
        earlier = dict(self.new, aliases="Original Hall")
        later = dict(self.returned, aliases="Later Hall;Original Hall")
        candidate = [self.old, self.early, later, earlier]
        support = [self.support[0], proof("ADD_SUPPLEMENTAL_RELATIONSHIP", later, sid="s2"),
                   proof("NEW_SUPPLEMENTAL", earlier, sid="s3")]
        partition = self.run_partition(candidate, support)
        self.assertEqual(registration_anchor_rows(candidate, partition)[0]["aliases"], "Original Hall;Later Hall")
        self.assertEqual(candidate[3], earlier)
        self.assertEqual(candidate[2], later)

    def test_registration_census_counts_anchors_not_appended_tenures(self):
        support = [{"support_action": p["action"], "venue_key": p["venue_key"]} for p in self.support]
        self.assertEqual(global_census_support_rows(support, [self.old]), [support[0], support[2]])
        with self.assertRaisesRegex(ValueError, "missing from current registry"):
            global_census_support_rows(support, [])

    def test_row_hash_matches_permanent_freeze_encoding(self):
        from all_history_expansion_freeze import canonical_row_sha256
        self.assertEqual(row_hash(self.old), canonical_row_sha256(self.old))
        self.assertEqual(row_hash(dict(self.old, canonical_name="École")),
                         canonical_row_sha256(dict(self.old, canonical_name="École")))


class IntegrationBindingTests(unittest.TestCase):
    def fixture(self, root, *, revised=True):
        from all_history_expansion_integration import PACKAGE_FILES, STAGE1_REPORT, canonical_bytes, sha256
        hashes = {}
        for name in PACKAGE_FILES:
            data = b"fixture\n"
            (root / name).write_bytes(data)
            hashes[name] = sha256(data)
        from all_history_expansion_display_successor_guard import _csv_bytes
        from expansion_venue_phase0_contract import frozen_relationship_rebase_inputs
        rows = [dict(venue_key=key, venue_id="", city="Example", state="VA", notes="")
                for key in ("inherited", "new", "new")]
        venue_bytes = _csv_bytes(list(rows[0]), rows)
        (root / "venues.csv").write_bytes(venue_bytes)
        hashes["venues.csv"] = sha256(venue_bytes)
        partition = {"physical_anchor_indexes": [1], "appended_relationship_count": 2,
                     "inherited_relationship_count": 1, "physical_anchor_count": 1,
                     "appended_relationships": [
                         {"index": 1, "venue_key": "new", "action": "NEW_SUPPLEMENTAL"},
                         {"index": 2, "venue_key": "new", "action": "ADD_SUPPLEMENTAL_RELATIONSHIP"}]}
        census = ({"venue_relationship_contract": CONTRACT, "venue_relationship_partition": partition}
                  if revised else {})
        data = canonical_bytes({"census": census})
        (root / STAGE1_REPORT).write_bytes(data)
        manifest = {"kind": "ALL_HISTORY_EXPANSION_INTEGRATION_FREEZE", "status": "INTEGRATION_FROZEN",
                    "candidate_member_sha256": hashes, "stage1_report_sha256": sha256(data),
                    "tracked_mutation": "NONE", "release_authority": False}
        if revised:
            manifest.update(census)
            manifest["venue_relationship_rebase_inputs"] = frozen_relationship_rebase_inputs(rows, partition)
        return manifest

    def verify(self, root, manifest):
        from all_history_expansion_integration import canonical_bytes, sha256, verify_manifest_bytes
        manifest = dict(manifest, manifest_self_fingerprint_sha256="")
        manifest["manifest_self_fingerprint_sha256"] = sha256(canonical_bytes(manifest))
        return verify_manifest_bytes(canonical_bytes(manifest), root)

    def test_integration_freeze_binds_exact_stage1_partition(self):
        from all_history_expansion_integration import IntegrationAuthorityError
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = self.fixture(root)
            self.assertEqual(self.verify(root, manifest)["venue_relationship_partition"],
                             manifest["venue_relationship_partition"])
            changed = dict(manifest, venue_relationship_partition={"physical_anchor_indexes": [0]})
            with self.assertRaisesRegex(IntegrationAuthorityError, "PARTITION_DRIFT"):
                self.verify(root, changed)
            del manifest["venue_relationship_partition"]
            with self.assertRaisesRegex(IntegrationAuthorityError, "PARTITION_DRIFT"):
                self.verify(root, manifest)

    def test_legacy_manifest_does_not_acquire_new_fields(self):
        from all_history_expansion_integration import IntegrationAuthorityError
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = self.fixture(root, revised=False)
            self.assertNotIn("venue_relationship_contract", self.verify(root, manifest))
            with self.assertRaisesRegex(IntegrationAuthorityError, "UNEXPECTED_VENUE_RELATIONSHIP_PARTITION"):
                self.verify(root, dict(manifest, venue_relationship_contract=CONTRACT))


if __name__ == "__main__":
    unittest.main()
