import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
from home_chronology_contract import principal_chronology_report, relationship_identity


class TempleApprovedPrincipalOverlapTests(unittest.TestCase):
    def setUp(self):
        common = dict(source_program_key='temple', city='Philadelphia', state='PA',
                      relationship_type='PRIMARY_HOME', relationship_date_precision='YEAR',
                      site_rule='Apply only to independently accepted HOME rows; exact game-level exceptions outside tenure explicitly listed in notes and bound assignment sidecar.')
        self.a = dict(common, venue_key='mcgonigle-hall', venue_id='VEN-000441',
                      canonical_name='McGonigle Hall', relationship_start='1969', relationship_end='1997',
                      source_basis='0030 institutional 2009 game notes p4 describe primary tenure 1969–70 through 1996–97; accepted 198 HOME games including 2009 occasional return. https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/owlsports.com/documents/2009/12/30/game_notes_niu_123009.pdf#page=4 ; 1955–84 Palestra evidence preserved; no exclusive claim.')
        self.b = dict(common, venue_key='palestra', venue_id='VEN-000159',
                      canonical_name='The Palestra', relationship_start='1955', relationship_end='1984',
                      source_basis='Primary 1955–1984 explicitly documented by https://www.inquirer.com/college-sports/temple/palestra-anniversary-home-court-owls-john-chaney-20261211.html ; accepted 208 HOME games including later occasional returns. Overlap with South Hall/McGonigle retained.')

    def report(self, rows, school='temple'):
        return principal_chronology_report(school, rows,
            expected_relationships=[relationship_identity(r) for r in rows], require_registered=True)

    def test_exact_approved_pair_preserves_both_primary_tenures(self):
        for rows in ([self.a, self.b], [self.b, self.a]):
            result = self.report(rows)
            self.assertEqual(result['status'], 'MECHANICALLY_READY')
            self.assertEqual(result['principal_relationship_count'], 2)
            self.assertEqual({r['display_years'] for r in result['projection']}, {'1969–1997', '1955–1984'})
            self.assertEqual({r['display_role'] for r in result['projection']}, {'primary'})

    def test_changed_identity_bounds_or_evidence_rejected(self):
        for change in (dict(venue_id='VEN-999999'), dict(venue_key='other'),
                       dict(relationship_start='1968'), dict(relationship_end='1998'),
                       dict(canonical_name='Other Hall'), dict(city='Other City'), dict(state='NJ'),
                       dict(source_basis='owner approved'), dict(site_rule='HOME')):
            with self.subTest(change=change):
                result = self.report([dict(self.a, **change), self.b])
                self.assertEqual(result['status'], 'BLOCKED')
                self.assertTrue(any('unsupported principal tenure overlap' in e for e in result['errors']))

    def test_unapproved_school_rejected(self):
        rows = [dict(r, source_program_key='example') for r in (self.a, self.b)]
        self.assertEqual(self.report(rows, 'example')['status'], 'BLOCKED')

    def test_duplicate_and_third_overlaps_rejected(self):
        for extra in (dict(self.a), dict(self.a, venue_key='third-arena', venue_id='VEN-999999')):
            self.assertEqual(self.report([self.a, self.b, extra])['status'], 'BLOCKED')


if __name__ == '__main__':
    unittest.main()
