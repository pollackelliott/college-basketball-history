import subprocess
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

from onboarding_plan import _home_relationship_candidates
from plan_home_chronology_remediation import (
    HomeChronologyPlanError, covered_home_relationships, relationship_covers,
)
from remote_implementation_io import Stop, verify_display_recovery_tooling_advance


class UnknownChronologyTests(unittest.TestCase):
    def test_unknown_is_not_open_and_disjoint_later_relationship_remains_usable(self):
        early = dict(venue_key="early", relationship_start="UNKNOWN", relationship_end="1951-52")
        later = dict(venue_key="later", relationship_start="1952-1953", relationship_end="present")
        for game in (
            {"game_date": "1949-02-01", "season_label": "1948-1949"},
            {"game_date": "", "season_label": "1948-1949"},
        ):
            self.assertEqual(_home_relationship_candidates(game, [early, later]), [])
        self.assertFalse(relationship_covers(early, date(1949, 2, 1)))
        for game in (
            {"game_date": "1966-02-01", "season_label": "1965-1966"},
            {"game_date": "", "season_label": "1965-1966"},
        ):
            self.assertEqual(_home_relationship_candidates(game, [early, later]), [later])
        self.assertEqual(early["relationship_start"], "UNKNOWN")

    def test_uncertain_competing_venue_blocks_determinism_and_bad_bounds_still_raise(self):
        day = date(1950, 2, 1)
        known = dict(venue_key="known", relationship_start="1949-1950", relationship_end="1950-1951")
        uncertain = dict(venue_key="other", relationship_start="UNKNOWN", relationship_end="1951-52")
        self.assertEqual(covered_home_relationships([known, uncertain], day, day), [])
        self.assertEqual(covered_home_relationships([known, dict(uncertain, venue_key="known")], day, day), [known])
        self.assertEqual(covered_home_relationships([dict(known, relationship_end="UNKNOWN")], day, day), [])
        with self.assertRaises(HomeChronologyPlanError):
            covered_home_relationships([dict(uncertain, relationship_end="bogus")], day, day)
        self.assertTrue(relationship_covers(dict(known, relationship_start="program beginning"), day))


class DisplayRecoveryAdvanceTests(unittest.TestCase):
    def test_single_exact_tooling_merge_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            def git(*args):
                return subprocess.check_output(["git", "-C", str(repo), *args], text=True).strip()
            git("init", "-b", "main")
            git("config", "user.name", "Test")
            git("config", "user.email", "test@example.com")
            git("commit", "--allow-empty", "-m", "original")
            original = git("rev-parse", "HEAD")
            def candidate(extra=None):
                git("checkout", "-B", "repair", original)
                paths = [
                    "tools/plan_home_chronology_remediation.py",
                    "tools/remote_implementation_runner.py",
                    "tools/remote_implementation_verify.py",
                ]
                if extra:
                    paths.append(extra)
                for name in paths:
                    path = repo / name
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_text("test\n")
                git("add", ".")
                git("commit", "-m", "repair")
                head = git("rev-parse", "HEAD")
                git("checkout", "-B", "main", original)
                git("merge", "--no-ff", "-m", "guarded merge", head)
                return head, git("rev-parse", "HEAD")
            head, merged = candidate()
            proof = verify_display_recovery_tooling_advance(repo, original, merged)
            self.assertEqual(proof["repair_head_sha"], head)
            self.assertEqual(proof["original_main_sha"], original)
            self.assertEqual(proof["runtime_main_sha"], merged)
            with self.assertRaisesRegex(Stop, "NOT_DIRECT_GUARDED_MERGE"):
                verify_display_recovery_tooling_advance(repo, original, head)
            _, bad = candidate("data/reference/venues.csv")
            with self.assertRaisesRegex(Stop, "OUTSIDE_REPAIR_SCOPE"):
                verify_display_recovery_tooling_advance(repo, original, bad)


if __name__ == "__main__":
    unittest.main()
