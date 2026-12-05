"""Exact Preview credential isolation and accepted Pit presentation regressions."""
import io
import os
import sys
import unittest
from pathlib import Path
from unittest.mock import patch, MagicMock
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import release_school
from home_arena_annotation_overrides import build_annotation_overrides


class PreviewAuthenticationTests(unittest.TestCase):
    url = "https://college-basketball-history-example-deploy-elliott-pollacks-projects.vercel.app/data/primary-home-history.json?release=" + "a" * 40

    def test_authenticated_request_has_only_exact_scoped_unredirected_header(self):
        response = MagicMock()
        response.__enter__.return_value = io.BytesIO(b'{"teams": {}}')
        with patch.dict(os.environ, {release_school.PREVIEW_AUTH_ENV: "test-credential"}), patch.object(release_school, "build_opener") as opener:
            opener.return_value.open.return_value = response
            self.assertEqual(release_school.preview_remote_json(self.url), {"teams": {}})
            request = opener.return_value.open.call_args.args[0]
            self.assertEqual(request.full_url, self.url)
            self.assertEqual(request.unredirected_hdrs["X-vercel-protection-bypass"], "test-credential")
            handler = opener.call_args.args[0]
            with self.assertRaisesRegex(ValueError, "redirect refused"):
                handler.redirect_request(request, None, 302, "", {}, "https://evil.invalid/")
    def test_refuses_other_origins_and_paths_before_transport(self):
        with patch.dict(os.environ, {release_school.PREVIEW_AUTH_ENV: "test-credential"}), patch.object(release_school, "build_opener") as opener:
            for url in (self.url.replace(".vercel.app", ".vercel.app.evil.invalid"),
                        self.url.replace("https:", "http:"),
                        self.url.replace("example-deploy", "user@example-deploy"),
                        self.url.replace("college-basketball-history-", "unrelated-project-"),
                        self.url.replace("primary-home-history.json", "manifest.json"),
                        self.url + "&token=other"):
                with self.subTest(url=url), self.assertRaises(ValueError):
                    release_school.preview_remote_json(url)
            opener.assert_not_called()
    def test_no_credential_preserves_public_transport(self):
        with patch.dict(os.environ, {release_school.PREVIEW_AUTH_ENV: ""}), patch.object(release_school, "remote_json", return_value={}) as public:
            self.assertEqual(release_school.preview_remote_json(self.url), {})
            public.assert_called_once_with(self.url)


class PitAnnotationTests(unittest.TestCase):
    def test_exact_guarded_annotation(self):
        row = {"source_program_key": "new-mexico", "venue_id": "VEN-000208",
               "canonical_name": "The Pit", "relationship_type": "PRIMARY_HOME",
               "relationship_start": "1966-12-01", "relationship_end": "",
               "aliases": "University Arena|Dreamstyle Arena - The Pit"}
        patch_row, = build_annotation_overrides("new-mexico", [row])
        self.assertEqual(patch_row["former_names"], ["University Arena"])
        self.assertEqual(patch_row["display_years"], "1966–Present")
        self.assertEqual(patch_row["role"], "primary")
        for changed in (dict(row, aliases="Unknown"), dict(row, relationship_end="2026"),
                        dict(row, venue_id="VEN-000001")):
            with self.assertRaises(ValueError):
                build_annotation_overrides("new-mexico", [changed])
