"""Prospective card contract: exact approved model vs actual website rendering."""
import copy
import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from card_presentation import render_card_state, split_config
from home_arena_presentation import preview_text, verify_rendered
from test_card_presentation_config import render, with_config


def row(venue_id, name, years, start, current=False, role="primary", former=()):
    return dict(venue_id=venue_id, name=name, years=years, start_year=start,
                current=current, role=role, former_names=list(former), alternate_names=[])


def model(*rows):
    return {"rows": list(rows), "note": ""}


NORTHWESTERN = model(
    row("VEN-000160", "Old Patten Gymnasium", "1910–1939", 1910),
    row("VEN-000865", "Evanston Township High School", "1940–1952", 1940, role="interim"),
    row("VEN-000044", "Chicago Stadium", "1941–1951", 1941, role="shared_interim"),
    row("VEN-000229", "Welsh-Ryan Arena", "1952–1982; 1983–2017; 2018–Present", 1952, True,
        former=("McGaw Hall",)),
    row("VEN-000006", "Alumni Hall (DePaul)", "1982–1983", 1982, role="temporary"),
    row("VEN-000004", "Allstate Arena", "2017–2018", 2017, role="temporary"),
)
SDSU = model(
    row("VEN-001211", "Aztec Gym", "1933–1961", 1933),
    row("VEN-000995", "Peterson Gym", "1961–1971; 1973–1977; 1992–1995", 1961),
    row("VEN-000182", "San Diego Sports Arena", "1971–1973; 1977–1992; 1995–1997", 1971),
    row("VEN-000226", "Viejas Arena", "1997–Present", 1997, True, former=("Cox Arena",)),
)
ILLINOIS = model(
    row("VEN-000100", "Kenney Gym", "1905–1925", 1905),
    row("VEN-000086", "Huff Hall", "1925–1963", 1925),
    row("VEN-000196", "State Farm Center", "1962–Present", 1962, True, former=("Assembly Hall",)),
)



# Charlotte regression uses the six display entries in approved correction #879,
# not a claim to have recovered the unavailable original local-ID ZIP.
CHARLOTTE = model(
    row("VEN-001283", "Garinger High School Gymnasium", "1965–1968", 1965),
    row("VEN-001284", "Harrisburg Gym", "1968–1970", 1968),
    row("VEN-001280", "Belk Gymnasium", "1970–1976", 1970),
    row("VEN-000040", "Independence Arena", "1976–1988; 1993–1996", 1976,
        former=("Charlotte Coliseum I",)),
    row("VEN-000041", "Charlotte Coliseum II", "1988–1993", 1988),
    row("VEN-000480", "Halton Arena", "1996–Present", 1996, True),
)


class ApprovedCardAuthorityTest(unittest.TestCase):
    def test_exact_final_approval_survives_package_and_rebase(self):
        import hashlib
        import io
        import zipfile
        from home_arena_presentation import (checkpoint_card_authority, card_authority_block,
            card_authority_marker, read_card_authority, rebase_approved_model)
        original = copy.deepcopy(CHARLOTTE)
        bindings = []
        for index, item in enumerate(original["rows"]):
            local = "physical-" + str(index)
            bindings.append({"research_venue_key": local, "research_venue_id": "",
                             "final_venue_id": item["venue_id"], "final_venue_key": local})
            item["venue_id"] = local
        raw = json.dumps(original, ensure_ascii=False, indent=2).encode()
        digest = lambda b: hashlib.sha256(b).hexdigest()
        approval = json.dumps({"owner_card_approval": {"exact_text": "Approve. Proceed",
            "approved_checkpoint": "0025", "model_sha256": digest(raw),
            "preview_sha256": digest(preview_text(original).encode())}}).encode()
        outdated = copy.deepcopy(original)
        outdated["rows"][2]["name"] += " (Mine Shaft)"
        members = {"card-model-0024.json": json.dumps(outdated).encode(),
                   "card-model-0025.json": raw, "owner-final-card-approval-0026.json": approval}
        manifest = {"files": {name: {"sha256": digest(data)} for name, data in members.items()}}
        buffer = io.BytesIO()
        with zipfile.ZipFile(buffer, "w") as archive:
            for name, data in members.items():
                archive.writestr(name, data)
        with zipfile.ZipFile(buffer) as archive:
            authority = checkpoint_card_authority(archive, "", manifest, "charlotte")
            broken = copy.deepcopy(manifest)
            del broken["files"]["card-model-0025.json"]
            with self.assertRaisesRegex(ValueError, "absent or ambiguous"):
                checkpoint_card_authority(archive, "", broken, "charlotte")
        notes = "Accepted history\n" + card_authority_marker(authority)
        source = "Accepted chronology\n" + card_authority_block(authority)
        restored = read_card_authority(source, "charlotte", notes=notes)
        self.assertEqual(restored, authority)
        self.assertEqual(rebase_approved_model(json.loads(restored["model_json"]), bindings), CHARLOTTE)
        with self.assertRaisesRegex(ValueError, "missing"):
            read_card_authority("Accepted chronology", "charlotte", notes=notes)
        with self.assertRaises(ValueError):
            read_card_authority(source.replace("Independence Arena", "Wrong Arena"),
                                "charlotte", notes=notes)
        with self.assertRaises(ValueError):
            rebase_approved_model(original, bindings[:-1])
        self.assertIsNone(read_card_authority("legacy", "charlotte", notes="legacy"))

    def test_exact_committed_seal_renderer_proof_and_correction_boundary(self):
        import hashlib
        import tempfile
        from unittest.mock import patch
        from home_arena_presentation import (make_card_authority, card_authority_block,
            card_authority_marker, verify_approved_card, model_digest)
        from home_chronology_publication_authority import SEALED_FIELD
        from onboarding_plan import canonical_json, sha256_text
        original = model(row("local-gym", "Gym", "1996–Present", 1996, True))
        raw = json.dumps(original, ensure_ascii=False).encode()
        digest = lambda b: hashlib.sha256(b).hexdigest()
        approval = json.dumps({"exact_text": "Approved. Proceed", "approved_checkpoint": "0025",
            "model_sha256": digest(raw), "preview_sha256": digest(preview_text(original).encode())}).encode()
        authority = make_card_authority("fixture", raw, approval)
        source = card_authority_block(authority).encode()
        plan = {"school_key": "fixture", "input_fingerprint": {"files":
                {"schools/fixture/source-notes.md": digest(source)}}, SEALED_FIELD: {"identity_proof":
                {"school_key": "fixture", "source_notes_sha256": digest(source),
                 "physical_bindings": [{"research_venue_key": "local-gym", "research_venue_id": "",
                     "final_venue_key": "local-gym", "final_venue_id": "VEN-000001"}]}}}
        plan["approved_plan_hash"] = sha256_text(canonical_json(plan))
        rebased = model(row("VEN-000001", "Gym", "1996–Present", 1996, True))
        markup = '<div><div class="panel-title">Home Arena History</div>'
        for mode in ("conference-era", "conference-era-mobile"):
            markup += '<div class="' + mode + ' current"><div>Gym</div><div>1996–Present</div></div>'
        markup += '</div>'
        actual = {"homeRows": [["VEN-000001", "Gym", "1996–Present", 1996, True]],
                  "home": markup, "unchanged": True}
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            def git(*args):
                return subprocess.check_output(["git", "-C", tmp, *args], stderr=subprocess.STDOUT)
            git("init", "-q")
            git("config", "user.name", "Test")
            git("config", "user.email", "test@example.invalid")
            paths = {"schools/fixture/source-notes.md": source,
                     "schools/fixture/notes.md": card_authority_marker(authority).encode(),
                     "site/index.html": b"fixture",
                     "data/reconciliation/onboarding-decisions/fixture-" +
                     plan["approved_plan_hash"][:12] + ".json": json.dumps(plan).encode()}
            for name, content in paths.items():
                path = repo / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(content)
            git("add", ".")
            git("commit", "-qm", "fixture")
            ref = git("rev-parse", "HEAD").decode().strip()
            with patch("card_presentation.render_card_state", return_value=actual):
                proof = verify_approved_card(repo, ref, "fixture")
                self.assertEqual(proof["status"], "PASS")
                self.assertEqual(proof["ref"], ref)
                self.assertEqual(proof["model_sha256"], model_digest(rebased))
            wrong = dict(actual, homeRows=[])
            with patch("card_presentation.render_card_state", return_value=wrong):
                self.assertEqual(verify_approved_card(repo, ref, "fixture", allow_mismatch=True)["status"],
                                 "CORRECTION_REQUIRED")
                with self.assertRaises(ValueError):
                    verify_approved_card(repo, ref, "fixture")


@unittest.skipUnless(shutil.which("node"), "Node required for actual renderer proof")
class HomeArenaContractTest(unittest.TestCase):
    def actual(self, school):
        ref = subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", "HEAD"], text=True).strip()
        raw = subprocess.check_output(["git", "-C", str(ROOT), "show", ref + ":site/index.html"])
        return render_card_state(ROOT, ref, school, raw, {})

    def test_actual_reference_cards_match_both_layouts(self):
        for school, approved in (("illinois", ILLINOIS), ("northwestern", NORTHWESTERN),
                                 ("san-diego-state", SDSU)):
            with self.subTest(school=school):
                actual = self.actual(school)
                verify_rendered(approved, actual)
                self.assertNotIn("Current home", actual["home"])
                self.assertNotIn("Evanston, IL", actual["home"])
                self.assertIn('class="conference-era current"', actual["home"])
                self.assertIn('class="conference-era-mobile current"', actual["home"])

    def test_charlotte_approved_card_rejects_original_default_projection(self):
        ref = subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", "HEAD"], text=True).strip()
        raw = subprocess.check_output(["git", "-C", str(ROOT), "show", ref + ":site/index.html"])
        _, _, config = split_config(raw)
        correct = render_card_state(ROOT, ref, "charlotte", raw, {})
        verify_rendered(CHARLOTTE, correct)
        del config["programs"]["charlotte"]
        original = render_card_state(ROOT, ref, "charlotte", with_config(raw, config), {})
        self.assertEqual(len(original["homeRows"]), 7)
        self.assertEqual(original["games"], correct["games"])
        with self.assertRaises(ValueError):
            verify_rendered(CHARLOTTE, original)

    def test_drift_rejected_including_gaps_roles_and_naming(self):
        actual = self.actual("northwestern")
        for index, field, value in (
            (3, "years", "1952–Present"),
            (3, "former_names", ["McGaw Hall", "Name adopted after tenure"]),
            (1, "role", "primary"),
            (4, "name", "Name adopted after tenure"),
            (0, "name", "Old Patten Gymnasium, Evanston, IL"),
        ):
            with self.subTest(field=field):
                changed = copy.deepcopy(NORTHWESTERN)
                changed["rows"][index][field] = value
                with self.assertRaises(ValueError):
                    verify_rendered(changed, actual)
        changed = copy.deepcopy(NORTHWESTERN)
        changed["rows"].reverse()
        with self.assertRaises(ValueError):
            verify_rendered(changed, actual)
        changed = copy.deepcopy(NORTHWESTERN)
        changed["rows"].insert(4, row("VEN-000229", "Welsh-Ryan Arena", "1983–2017", 1983))
        with self.assertRaises(ValueError):
            verify_rendered(changed, actual)
        changed = copy.deepcopy(NORTHWESTERN)
        changed["rows"].insert(1, row("VEN-OCCASIONAL", "Occasional HOME", "1939–1940", 1939))
        with self.assertRaises(ValueError):
            verify_rendered(changed, actual)
        changed = copy.deepcopy(actual)
        changed["home"] = changed["home"].replace('class="conference-era-mobile current"',
                                                   'class="conference-era-mobile"', 1)
        with self.assertRaisesRegex(ValueError, "mobile"):
            verify_rendered(NORTHWESTERN, changed)

    def test_tenure_name_uses_existing_exact_guard_not_global_alias_mutation(self):
        # Synthetic evidence-shaped candidate, not a change to North Texas or any ledger.
        approved = model(row("VEN-HIST", "Men’s Gym (Snake Pit)", "1950–1973", 1950),
                         row("VEN-NOW", "UNT Coliseum (Super Pit)", "1973–Present", 1973, True))
        self.assertEqual(preview_text(approved),
                         "Home Arena History\n\nMen’s Gym (Snake Pit)\n1950–1973\n\n"
                         "UNT Coliseum (Super Pit)\n1973–Present\n")
        feed = {"teams": {"fixture": [
            {"venue_id": "VEN-HIST", "canonical_name": "Later Name",
             "display_years": "1950–1973", "display_start_year": 1950,
             "display_role": "primary", "display_contract": "PRINCIPAL_HOME_CHRONOLOGY_ACCOUNTING_V1",
             "former_names": ["Men’s Gym (Snake Pit)"], "city": "Denton", "state": "TX"},
            {"venue_id": "VEN-NOW", "canonical_name": "UNT Coliseum (Super Pit)",
             "display_years": "1973–Present", "display_start_year": 1973,
             "display_role": "primary", "display_contract": "PRINCIPAL_HOME_CHRONOLOGY_ACCOUNTING_V1",
             "former_names": []},
        ]}}
        team = {"seasons": [], "games": [], "conference_history": []}
        raw = (ROOT / "site/index.html").read_bytes()
        _, _, config = split_config(raw)
        config["programs"]["fixture"] = {"home": {"source": "rendered",
            "expected": [["VEN-HIST", "Later Name", "1950–1973", 1950, False]],
            "patches": [{"venue_id": "VEN-HIST", "rename": "Men’s Gym (Snake Pit)",
                         "display_years": "1950–1973", "start_year": 1950,
                         "role": "primary", "former_names": []}]}}
        def result(html):
            out = render(html, feed, team, {}, config_school="fixture")
            return {"home": out["markup"], "unchanged": out["unchanged"],
                    "homeRows": [[e["venueId"], e["name"], e["displayYears"], e["start"], e["ongoing"]]
                                 for e in out["rows"]]}
        with self.assertRaises(ValueError):
            verify_rendered(approved, result(raw.decode()))
        corrected = result(with_config(raw, config).decode())
        verify_rendered(approved, corrected)
        self.assertNotIn("Later Name", corrected["home"])
        self.assertNotIn("Denton", corrected["home"])
        self.assertNotIn("TX", corrected["home"])
        self.assertNotIn("Formerly", corrected["home"])
        self.assertEqual(feed["teams"]["fixture"][0]["canonical_name"], "Later Name")

    def test_year_range_format(self):
        for label, start, current in (
            ("1923–1930", 1923, False), ("1951–1956", 1951, False),
            ("1956–1982", 1956, False), ("1982–Present", 1982, True),
            ("Unknown–1930", 0, False), ("Dates not established", 0, False),
            ("1956–Unknown", 1956, False),
        ):
            self.assertIn(label, preview_text(model(row("V", "Gym", label, start, current))))
        for label in ("1923-1930", "1923 to 1930", "1923–30", "1923-24–1929-30",
                      "1923–present", "1923–1930; 1932-1940", "1923 — 1930",
                      "1923–1930 ", "1923–1920"):
            with self.subTest(label=label), self.assertRaises(ValueError):
                preview_text(model(row("V", "Gym", label, 1923)))
        fine = model(row("V", "Gym", "1923-02–1930-04", 1923))
        with self.assertRaises(ValueError):
            preview_text(fine)
        fine["precision_exceptions"] = {"V": "1923-02–1930-04"}
        self.assertIn("1923-02–1930-04", preview_text(fine))
        fine["rows"][0]["years"] = "1923 to 1930"
        fine["precision_exceptions"]["V"] = "1923 to 1930"
        with self.assertRaises(ValueError):
            preview_text(fine)
        for label in ("1923-24–1930-04", "1923-00–1930-04", "1923-02-29–1930-04",
                      "1923-02–1930-04-31", "1923-1924–1930-1931"):
            with self.subTest(exception=label), self.assertRaises(ValueError):
                invalid = model(row("V", "Gym", label, 1923))
                invalid["precision_exceptions"] = {"V": label}
                preview_text(invalid)
        actual = self.actual("northwestern")
        for label in ("1910-1939", "1910 to 1939", "1910–39", "1910-11–1938-39"):
            with self.subTest(rendered=label):
                for layout in ("desktop", "mobile"):
                    bad = copy.deepcopy(actual)
                    # Alter exactly one layout, leaving the structured rows intact.
                    if layout == "desktop":
                        bad["home"] = bad["home"].replace("1910–1939", label, 1)
                    else:
                        before, sep, after = bad["home"].rpartition("1910–1939")
                        self.assertTrue(sep)
                        bad["home"] = before + label + after
                    with self.assertRaisesRegex(ValueError, layout):
                        verify_rendered(NORTHWESTERN, bad)
                # Even matching malformed preview and public output cannot pass.
                bad = copy.deepcopy(actual)
                bad["home"] = bad["home"].replace("1910–1939", label)
                bad["homeRows"][0][2] = label
                invalid = copy.deepcopy(NORTHWESTERN)
                invalid["rows"][0]["years"] = label
                with self.assertRaisesRegex(ValueError, "range format"):
                    verify_rendered(invalid, bad)

    def test_season_endpoints_project_without_historical_mutation(self):
        from home_chronology_contract import project_primary_rows
        for first, last, expected in (
            ("1923-24", "1929-30", "1923–1930"),
            ("1951-1952", "1955-1956", "1951–1956"),
            ("1956-57", "1981-82", "1956–1982"),
            ("1982-83", "PRESENT", "1982–Present"),
        ):
            with self.subTest(first=first, last=last):
                ledger = {"source_program_key": "fixture", "venue_id": "V",
                          "venue_key": "gym", "canonical_name": "Gym",
                          "relationship_type": "PRIMARY_HOME",
                          "relationship_start": first, "relationship_end": last,
                          "relationship_date_precision": "season"}
                unchanged = copy.deepcopy(ledger)
                result, = project_primary_rows("fixture", [ledger], strict=True)
                self.assertEqual(result["display_years"], expected)
                self.assertEqual(ledger, unchanged)
                self.assertEqual(result["relationship_start"], first)
                self.assertEqual(result["relationship_end"], last)
                self.assertIn(expected, preview_text(model(row(
                    "V", "Gym", result["display_years"], result["display_start_year"],
                    last == "PRESENT"))))

    def test_explicit_empty_chronology_does_not_invent_a_card(self):
        empty = model()
        self.assertEqual(preview_text(empty), "")
        verify_rendered(empty, {"homeRows": [], "home": "", "unchanged": True})
        with self.assertRaises(ValueError):
            verify_rendered(empty, {"homeRows": [], "home": "invented", "unchanged": True})



@unittest.skipUnless(shutil.which("node"), "Node required for actual renderer proof")
class UnknownStartCardGuardTest(unittest.TestCase):
    # Immutable sealed ECU G, checkpoint 1242. The exact three-row model was
    # approved in Research checkpoint 0037 and transported through Freeze 0068.
    SEALED = "728126737be108845dfe47b29d5df50522d426cb"
    SCHOOL = "east-carolina"
    APPROVED = model(
        row("VEN-001288", "Wright Gymnasium", "Unknown–1952", 0,
            former=("Campus Building",)),
        row("VEN-001289", "Christenbury Memorial Gymnasium", "1952–1967", 1952),
        row("VEN-000742", "Williams Arena at Minges Coliseum", "1967–Present", 1967, True),
    )

    def setUp(self):
        if subprocess.check_output(["git", "-C", str(ROOT), "rev-parse",
                                    "--is-shallow-repository"]).strip() == b"true":
            self.skipTest("immutable sealed fixture requires full history")
        self.raw = (ROOT / "site/index.html").read_bytes()
        self.original = subprocess.check_output(
            ["git", "-C", str(ROOT), "show", self.SEALED + ":site/index.html"])
        self.config = split_config(self.raw)[2]
        self.entry = self.config["programs"][self.SCHOOL]

    def render(self, raw):
        return render_card_state(ROOT, self.SEALED, self.SCHOOL, raw, self.entry)

    def test_exact_sealed_ecu_approved_model(self):
        before = self.render(self.original)
        with self.assertRaises(ValueError):
            verify_rendered(self.APPROVED, before)
        after = self.render(self.raw)
        verify_rendered(self.APPROVED, after)
        self.assertEqual(after["homePatches"], self.entry["home"]["patches"])
        self.assertEqual(before["games"], 2443)
        self.assertEqual(after["games"], 2443)
        self.assertEqual(before["conference"], after["conference"])
        self.assertTrue(before["unchanged"] and after["unchanged"])
        # No change to another school's actual card.
        original_other = render_card_state(ROOT, self.SEALED, "charlotte", self.original, {})
        repaired_other = render_card_state(ROOT, self.SEALED, "charlotte", self.raw, {})
        self.assertEqual(original_other, repaired_other)
        print("ECU_UNKNOWN_START_EXACT_RENDERER=PASS 2443 games; desktop/mobile approved model")

    def test_unknown_start_rejects_fabrication_drift_and_grouping(self):
        before = self.render(self.original)
        for label, field, value in (
            ("invented start", "display_years", "1931–1952"),
            ("changed end", "display_years", "Unknown–1953"),
            ("ongoing unknown", "display_years", "Unknown–Present"),
            ("grouped unknown", "display_years", "Unknown–1945; 1946–1952"),
            ("nonzero start", "start_year", 1931),
            ("changed role", "role", "temporary"),
            ("unsafe name", "rename", "<script>"),
        ):
            with self.subTest(label=label):
                config = copy.deepcopy(self.config)
                config["programs"][self.SCHOOL]["home"]["patches"][0][field] = value
                actual = self.render(with_config(self.raw, config))
                self.assertEqual(actual["homePatches"], [])
                self.assertEqual(actual["home"], before["home"])
                self.assertTrue(actual["unchanged"])
        for label in ("known-to-unknown", "drifted feed", "rendered-only authority"):
            with self.subTest(label=label):
                config = copy.deepcopy(self.config)
                home = config["programs"][self.SCHOOL]["home"]
                if label == "known-to-unknown":
                    home["patches"][1].update(display_years="Unknown–1967", start_year=0)
                elif label == "drifted feed":
                    home["expected"][0][2] = "1931-32"
                else:
                    home["source"] = "rendered"
                    home["expected"] = [r for r in before["baselineRows"]
                                        if r[0] in {p["venue_id"] for p in home["patches"]}]
                actual = self.render(with_config(self.raw, config))
                self.assertEqual(actual["homePatches"], [])
                self.assertEqual(actual["home"], before["home"])
                self.assertTrue(actual["unchanged"])



@unittest.skipUnless(shutil.which("node"), "Node required for actual renderer proof")
class TempleConcurrentCardProjectionTest(unittest.TestCase):
    SEALED = "4dfaa5743186348a9694b557ca96ffcbdbd967f2"
    SCHOOL = "temple"

    def setUp(self):
        if subprocess.check_output(["git", "-C", str(ROOT), "rev-parse",
                                    "--is-shallow-repository"]).strip() == b"true":
            self.skipTest("immutable sealed fixture requires full history")
        self.raw = (ROOT / "site/index.html").read_bytes()
        self.original = self.read("site/index.html")
        self.feed = json.loads(self.read("site/data/primary-home-history.json"))
        self.team = json.loads(self.read("site/data/teams/temple.json"))
        self.periods = json.loads(self.read("site/data/venue-name-periods.json"))["venues"]
        from home_arena_presentation import verify_approved_card
        proof = verify_approved_card(ROOT, self.SEALED, self.SCHOOL, allow_mismatch=True)
        self.assertEqual(proof["status"], "CORRECTION_REQUIRED")
        self.assertEqual(proof["approved_model_sha256"],
                         "5200d24fd261b940e05606a710beedbd6c3bce5a267c870190af50d97fd65e6a")
        self.assertEqual(proof["model_sha256"],
                         "bce9a2c9613cd27610e799c45ce6c5860f356a5dd6985c0fe68056fb67dcedcd")
        self.approved = proof["rebased_model"]

    def read(self, path):
        return subprocess.check_output(["git", "-C", str(ROOT), "show", self.SEALED + ":" + path])

    def test_exact_approved_temple_desktop_mobile(self):
        before = render_card_state(ROOT, self.SEALED, self.SCHOOL, self.original, {})
        after = render_card_state(ROOT, self.SEALED, self.SCHOOL, self.raw, {})
        self.assertEqual(len(before["homeRows"]), 7)
        self.assertEqual(len(self.approved["rows"]), 9)
        verify_rendered(self.approved, after)
        self.assertEqual(before["games"], 3216)
        self.assertEqual(after["games"], 3216)
        self.assertEqual(before["conference"], after["conference"])
        self.assertTrue(before["unchanged"] and after["unchanged"])
        self.assertEqual(render_card_state(ROOT, self.SEALED, "syracuse", self.original, {}),
                         render_card_state(ROOT, self.SEALED, "syracuse", self.raw, {}))
        print("TEMPLE_EXACT_APPROVED_CARD_RENDERER=PASS 9 rows; 3216 public games unchanged; desktop/mobile")

    def test_projection_refuses_drift_and_existing_annotations(self):
        for label in ("changed endpoint", "changed identity", "changed naming",
                      "changed role", "missing row", "extra row", "annotation", "note"):
            with self.subTest(label=label):
                feed = copy.deepcopy(self.feed)
                rows = feed["teams"][self.SCHOOL]
                if label == "changed endpoint":
                    rows[0]["relationship_end"] = "1926"
                    rows[0]["display_years"] = "1894–1926"
                elif label == "changed identity":
                    rows[0]["venue_id"] = "VEN-999999"
                elif label == "changed naming":
                    rows[0]["former_names"] = ["Other name"]
                elif label == "changed role":
                    rows[0]["display_role"] = "concurrent"
                elif label == "missing row":
                    rows.pop(0)
                elif label == "extra row":
                    rows.append(copy.deepcopy(rows[0]))
                elif label == "annotation":
                    feed["annotation_overrides"][self.SCHOOL] = [
                        {"venue_id": "VEN-001299", "rename": "Existing annotation"}]
                else:
                    feed["annotation_notes"][self.SCHOOL] = "Existing note"
                before = render(self.original.decode(), feed, self.team, self.periods, self.SCHOOL)
                after = render(self.raw.decode(), feed, self.team, self.periods, self.SCHOOL)
                self.assertEqual(before, after)
                self.assertTrue(after["unchanged"])


if __name__ == "__main__":
    unittest.main()
