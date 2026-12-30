import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
from site_completeness import source_home_chronology_report


class EnumeratedHomeExceptionTests(unittest.TestCase):
    def setUp(self):
        self.venue = dict(source_program_key='example', venue_key='arena-a',
                          canonical_name='Arena A', aliases='Arena Alias', city='Example City', state='PA',
                          relationship_type='PRIMARY_HOME', relationship_start='1955', relationship_end='1984',
                          relationship_date_precision='YEAR', source_basis='Accepted institutional and exact-game authority',
                          site_rule='Apply only to independently accepted HOME rows; exact game-level exceptions outside tenure explicitly listed in notes and bound assignment sidecar.',
                          notes='Original principal tenure preserved. Exact out-of-tenure HOME assignment IDs: EX-R001; EX-R002.')
        self.game = dict(source_program_key='example', source_game_id='EX-R001', curated_site_type='SOURCE_PROGRAM_HOME',
                         game_date='2003-03-21', season_label='2002-2003', curated_venue_name='Arena Alias', city='Example City', state='PA')

    def report(self, game=None, venue=None):
        return source_home_chronology_report([self.game if game is None else game],
                    [self.venue if venue is None else venue], school_key='example')

    def test_exact_id_preserves_fixed_tenure(self):
        for key in ('EX-R001', 'EX-R002'):
            self.assertEqual(self.report(dict(self.game, source_game_id=key))['errors'], [])
        self.assertEqual(self.venue['relationship_start'], '1955')
        self.assertEqual(self.venue['relationship_end'], '1984')

    def test_unlisted_id_or_wrong_locality_rejected(self):
        for change in (dict(source_game_id='EX-R003'), dict(city='Other City'),
                       dict(state='NJ'), dict(source_program_key='other')):
            with self.subTest(change=change):
                self.assertEqual(self.report(dict(self.game, **change))['counts']['home_chronology_conflicts'], 1)

    def test_malformed_or_unbound_authority_rejected(self):
        for change in (dict(notes='EX-R001'), dict(notes='Exact out-of-tenure HOME assignment IDs: EX-R001; EX-R001.'),
                       dict(notes='Exact out-of-tenure HOME assignment IDs: EX-R001. Extra text.'),
                       dict(notes='Exact out-of-tenure HOME assignment IDs: EX-R001. Exact out-of-tenure HOME assignment IDs: EX-R002.'),
                       dict(site_rule='Other source basis'), dict(source_basis='')):
            with self.subTest(change=change):
                self.assertEqual(self.report(venue=dict(self.venue, **change))['counts']['home_chronology_conflicts'], 1)

    def test_unlisted_inside_tenure_still_supported(self):
        self.assertEqual(self.report(dict(self.game, source_game_id='EX-R003', game_date='1970-01-01'))['errors'], [])


if __name__ == '__main__':
    unittest.main()
