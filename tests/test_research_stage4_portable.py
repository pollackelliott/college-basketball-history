import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import research_stage4_portable as mod
from home_chronology_accounting import read_accounting_block
from test_research_stage4 import make_checkpoint
from test_research_stage4_closeout import fixture_chronology

ROOT = Path(__file__).resolve().parents[1]


class ResearchStage4PortableTests(unittest.TestCase):
    def test_build_and_verify_exact_tool_bundle(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            repo = root / "repo"
            tools = repo / "tools"
            tools.mkdir(parents=True)

            for name, body in {
                "research_stage4.py": "print('author')\n",
                "research_stage4_closeout.py": "print('closeout')\n",
                "research_stage4_portable.py": "print('portable')\n",
                "onboarding_hardening.py": "print('hardening')\n",
                "other_helper.py": "print('helper')\n",
            }.items():
                (tools / name).write_text(
                    body,
                    encoding="utf-8",
                )

            output = root / "bundle"
            sha = "a" * 40
            built = mod.build(repo, output, sha)

            self.assertEqual(
                built["protected_main_sha"],
                sha,
            )
            self.assertEqual(len(built["files"]), 5)

            result = mod.verify(output, sha)
            self.assertEqual(result["status"], "COMPLETE")
            self.assertEqual(result["defects"], [])

            manifest = json.loads(
                (output / mod.MANIFEST).read_text(
                    encoding="utf-8"
                )
            )
            self.assertEqual(
                manifest["entrypoint"],
                "tools/research_stage4.py",
            )
            self.assertEqual(
                {
                    item["path"]
                    for item in manifest["files"]
                },
                {
                    "tools/research_stage4.py",
                    "tools/research_stage4_closeout.py",
                    "tools/research_stage4_portable.py",
                    "tools/onboarding_hardening.py",
                    "tools/other_helper.py",
                },
            )

    def test_exact_runtime_portable_chronology_acceptance(self):
        """Exercise real candidate tools outside their checkout, not a stub.

        The ordinary checkpoint and expansion Git histories are synthetic
        regression fixtures; the runtime is the complete verified tool bundle.
        Historical expansion replay remains a separate exact-archive witness.
        """
        runtime_sha = subprocess.check_output(
            ["git", "-C", str(ROOT), "rev-parse", "HEAD"], text=True
        ).strip()
        subprocess.run(
            ["git", "-C", str(ROOT), "diff", "--exit-code", "HEAD", "--", "tools"],
            check=True, capture_output=True,
        )
        with tempfile.TemporaryDirectory() as temporary:
            work = Path(temporary)
            bundle = work / "bundle"
            manifest = mod.build(ROOT, bundle, runtime_sha)
            self.assertEqual(mod.verify(bundle, runtime_sha)["status"], "COMPLETE")
            files = {item["path"] for item in manifest["files"]}
            self.assertTrue({
                "tools/home_chronology_accounting.py",
                "tools/home_chronology_applicability.py",
                "tools/home_chronology_contract.py",
                "tools/all_history_expansion_freeze.py",
                "tools/expansion_venue_relationships.py",
            } <= files)
            env = dict(os.environ, PYTHONPATH=str(bundle / "tools"), PYTHONDONTWRITEBYTECODE="1")

            # Invoke the permanent ordinary author, including real closeout and
            # acceptance. The checkpoint is independent from the emitted notes.
            for include_chronology in (True, False):
                with self.subTest(include_chronology=include_chronology):
                    parent = work / f"ordinary-{include_chronology}.zip"
                    make_checkpoint(parent, include_chronology=include_chronology)
                    before = hashlib.sha256(parent.read_bytes()).hexdigest()
                    output = work / f"ordinary-{include_chronology}"
                    run = subprocess.run(
                        [sys.executable, str(bundle / "tools/research_stage4.py"),
                         "author", "test", str(parent), "--main-sha", runtime_sha,
                         "--output-dir", str(output)],
                        cwd=work, env=env, text=True, capture_output=True,
                    )
                    self.assertEqual(hashlib.sha256(parent.read_bytes()).hexdigest(), before)
                    if include_chronology:
                        report_path = output / "closeout" / "stage4-research-check.json"
                        diagnostics = report_path.read_text() if report_path.exists() else ""
                        self.assertEqual(run.returncode, 0, run.stdout + run.stderr + diagnostics)
                        self.assertTrue(report_path.is_file(), run.stdout + run.stderr)
                        report = json.loads(report_path.read_text())
                        self.assertEqual(report["status"], "PASS")
                        self.assertEqual(report["principal_chronology_accounting"]["status"],
                                         "MECHANICALLY_READY")
                        notes = (output / "package/source-notes.md").read_text()
                        self.assertEqual(read_accounting_block(notes), fixture_chronology())
                    else:
                        self.assertNotEqual(run.returncode, 0)
                        self.assertFalse((output / "package").exists())
                        self.assertIn("required chronology accounting absent", run.stdout)

            # Reuse the existing real-Git expansion fixture in the isolated
            # bundle. Its normal Freeze/verify and exact legacy digest rejection
            # tests execute the same permanent expansion code as the live lane.
            tests = bundle / "tests"
            tests.mkdir()
            for name in ("test_all_history_expansion_freeze.py",
                         "test_expansion_venue_relationships.py"):
                shutil.copyfile(ROOT / "tests" / name, tests / name)
            run = subprocess.run(
                [sys.executable, "-m", "unittest", "-v",
                 "test_all_history_expansion_freeze.ExpansionFreezeTests.test_01_valid_simple_expansion_freezes_and_verifies",
                 "test_all_history_expansion_freeze.ExpansionFreezeTests.test_new_writer_and_unknown_archive_require_accounting",
                 "test_expansion_venue_relationships.ExpansionRelationshipTests.test_freeze_verify_and_stage1_preserve_combined_tenures"],
                cwd=tests, env=env, text=True, capture_output=True,
            )
            self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
            shutil.rmtree(tests)
            self.assertEqual(mod.verify(bundle, runtime_sha)["status"], "COMPLETE")

    def test_verify_rejects_tampered_bundle(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            repo = root / "repo"
            tools = repo / "tools"
            tools.mkdir(parents=True)

            for name in mod.REQUIRED_FIXED:
                path = repo / name
                path.parent.mkdir(
                    parents=True,
                    exist_ok=True,
                )
                path.write_text(
                    name + "\n",
                    encoding="utf-8",
                )

            output = root / "bundle"
            sha = "b" * 40
            mod.build(repo, output, sha)
            (
                output
                / "tools"
                / "research_stage4_closeout.py"
            ).write_text(
                "tampered\n",
                encoding="utf-8",
            )

            result = mod.verify(output, sha)
            self.assertEqual(result["status"], "INVALID")
            self.assertTrue(
                any(
                    defect["reason"]
                    == "SNAPSHOT_FILE_HASH_MISMATCH"
                    for defect in result["defects"]
                )
            )


if __name__ == "__main__":
    unittest.main()
