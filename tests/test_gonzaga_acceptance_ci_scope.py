"""Exact one-use Gonzaga Stage 6 successor acceptance CI route; no general Stage 2 exemption."""
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import ci_stage2_rehearsal_scope as scope


class GonzagaAcceptanceScopeTests(unittest.TestCase):
    def setUp(self):
        self.base = scope.GONZAGA_ACCEPTANCE_BASE
        self.witness = scope.GONZAGA_ACCEPTANCE_WITNESS
        self.head = "1" * 40
        self.paths = set(scope.GONZAGA_ACCEPTANCE_BLOBS) | scope.GONZAGA_ACCEPTANCE_ROUTING
        self.body = ("GONZAGA_ACCEPTANCE_PROOF=" + scope.GONZAGA_ACCEPTANCE_PROOF
                     + "\nGONZAGA_ACCEPTANCE_REFRESH_REQUEST="
                     + scope.GONZAGA_ACCEPTANCE_REFRESH_REQUEST + "\n")
        self.remote = "refs/heads/research/checkpoint-transport-requests/stage4-author-candidate-validation"

    def git(self, repo, *args):
        if args[:3] == ("rev-list", "--parents", "-n"):
            sha = args[-1]
            return (sha + " " + (self.witness if sha == self.head else self.base)).encode()
        if args[0] == "diff":
            paths = (scope.GONZAGA_ACCEPTANCE_BLOBS if args[-1].startswith(self.base)
                     else scope.GONZAGA_ACCEPTANCE_ROUTING)
            return ("\0".join(sorted(paths)) + "\0").encode()
        if args[0] == "rev-parse":
            return scope.GONZAGA_ACCEPTANCE_BLOBS[args[-1].split(":", 1)[1]].encode()
        if args[0] == "ls-remote":
            return (scope.GONZAGA_ACCEPTANCE_REFRESH_REQUEST + " " + self.remote).encode()
        raise AssertionError(args)

    def verify(self, *, base=None, head=None, paths=None, body=None, git=None):
        with patch.object(scope, "git", side_effect=git or self.git), patch.object(scope.subprocess, "run") as run:
            result = scope.exact_gonzaga_acceptance_successor(
                Path("."), base or self.base, head or self.head,
                self.paths if paths is None else paths, self.body if body is None else body)
            if not result:
                run.assert_not_called()
            return result

    def test_exact_proof_and_successor(self):
        self.assertTrue(self.verify())
        self.assertEqual(scope.route_for_paths(self.paths, "pull_request",
            gonzaga_acceptance_verified=True), "DISJOINT")

    def test_prior_consumed_acceptance_route_cannot_be_replayed(self):
        self.assertFalse(self.verify(base="46b9823d4b4c6a25df209b35c530cf18250fed3e"))
        self.assertFalse(self.verify(body=self.body.replace(scope.GONZAGA_ACCEPTANCE_REFRESH_REQUEST,
            "231a9033da6410a732a5b17d8e1cfd5c98caabdc")))

    def test_no_general_bypass(self):
        self.assertEqual(scope.route_for_paths(self.paths, "pull_request"), "REPLAY")
        self.assertEqual(scope.route_for_paths(self.paths, "workflow_dispatch",
            gonzaga_acceptance_verified=True), "REPLAY")
        for paths in (self.paths | {"schools/gonzaga/venues.csv"},
                      self.paths - {"tools/onboarding_hardening.py"},
                      {"tools/onboarding_hardening.py"}, set()):
            self.assertFalse(self.verify(paths=paths))
            self.assertEqual(scope.route_for_paths(paths, "pull_request",
                gonzaga_acceptance_verified=True), "REPLAY")

    def test_missing_duplicate_changed_binding_or_base_rejected(self):
        for body in ("", self.body + self.body,
                     self.body.replace(scope.GONZAGA_ACCEPTANCE_PROOF, "wrong"),
                     self.body.replace(scope.GONZAGA_ACCEPTANCE_REFRESH_REQUEST, "wrong")):
            self.assertFalse(self.verify(body=body))
        self.assertFalse(self.verify(base="2" * 40))

    def test_changed_parent_diff_blob_or_request_rejected(self):
        for prefix in ("rev-list", "diff", "rev-parse", "ls-remote"):
            with self.subTest(prefix=prefix):
                def changed(repo, *args):
                    return b"changed" if args[0] == prefix else self.git(repo, *args)
                self.assertFalse(self.verify(git=changed))


if __name__ == "__main__":
    unittest.main()
