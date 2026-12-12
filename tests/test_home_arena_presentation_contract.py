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


if __name__ == "__main__":
    unittest.main()
