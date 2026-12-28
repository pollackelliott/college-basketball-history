import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'tools'))
from home_chronology_contract import PHYSICAL_ONLY_ASSIGNMENT, select_physical_venue_relationship, project_primary_rows
from onboarding_hardening import refresh_venue_assignment_summaries
from stage_research_portfolio import refresh_local_venue_assignment_summaries

class PhysicalOnlyVenueTests(unittest.TestCase):
    def row(self, **changes):
        row = dict(source_program_key='test-school', venue_key='test-gym', venue_id='VEN-000001', canonical_name='Test Gym', aliases='', city='Test City', state='NC', venue_type='', known_opened='', known_closed='', venue_date_precision='', relationship_type=PHYSICAL_ONLY_ASSIGNMENT, relationship_start='1948-1949', relationship_end='1948-1949', relationship_date_precision='SEASON', site_rule='UNKNOWN', source_basis='Accepted exact-game venue evidence; H/A/N not established', games_currently_assigned='1', first_assigned_game='', last_assigned_game='')
        row.update(changes)
        return row

    def choose(self, rows, site='UNKNOWN', season='1948-49', date=''):
        return select_physical_venue_relationship(rows, game_date=date, site_type=site, season_label=season)

    def test_known_building_unknown_site_single_and_repeated(self):
        unknown = self.row()
        neutral = self.row(relationship_type='PER_GAME_NEUTRAL_ASSIGNMENT', site_rule='NEUTRAL')
        self.assertIs(self.choose([unknown]), unknown)
        self.assertIs(self.choose([neutral, unknown]), unknown)
        self.assertIs(self.choose([unknown, neutral], 'NEUTRAL'), neutral)
        self.assertEqual(project_primary_rows('test-school', [unknown], strict=True), [])
        day = self.row(relationship_start='1949-02-25', relationship_end='1949-02-25', relationship_date_precision='DAY')
        self.assertIs(self.choose([day], date='1949-02-25'), day)

    def test_unknown_site_does_not_relax_identity_or_relationship_checks(self):
        unknown = self.row()
        neutral = self.row(relationship_type='PER_GAME_NEUTRAL_ASSIGNMENT', site_rule='NEUTRAL')
        earlier = dict(neutral, relationship_start='1947-1948', relationship_end='1947-1948')
        cases = [([], 'UNKNOWN', '1948-49'), ([neutral, earlier], 'UNKNOWN', '1948-49'), ([unknown], 'NEUTRAL', '1948-49'), ([unknown, neutral], 'AWAY', '1948-49'), ([unknown], 'UNKNOWN', '1949-50'), ([dict(unknown, source_basis='')], 'UNKNOWN', '1948-49'), ([dict(unknown, city='')], 'UNKNOWN', '1948-49'), ([dict(unknown, site_rule='NEUTRAL')], 'NEUTRAL', '1948-49'), ([dict(unknown, relationship_end='PRESENT')], 'UNKNOWN', '1948-49'), ([unknown, dict(unknown)], 'UNKNOWN', '1948-49'), ([unknown, dict(neutral, city='Other City')], 'UNKNOWN', '1948-49'), ([unknown, dict(neutral, relationship_type='UNSUPPORTED', site_rule='UNKNOWN')], 'UNKNOWN', '1948-49')]
        for rows, site, season in cases:
            with self.subTest(rows=rows, site=site, season=season), self.assertRaises(ValueError):
                self.choose(rows, site, season)

    def test_assignment_summaries_partition_by_site_not_just_season(self):
        unknown = self.row(games_currently_assigned='0')
        neutral = self.row(relationship_type='PER_GAME_NEUTRAL_ASSIGNMENT', site_rule='NEUTRAL', games_currently_assigned='2')
        games = [dict(source_game_id=gid, curated_venue_name='Test Gym', city='Test City', state='NC', curated_site_type=site, season_label='1948-1949', game_date='') for gid, site in [('g1', 'UNKNOWN'), ('g2', 'NEUTRAL')]]
        updated, _ = refresh_venue_assignment_summaries(games, [unknown, neutral], accepted_venue_keys_by_game={'g1':'test-gym','g2':'test-gym'})
        self.assertEqual([r['games_currently_assigned'] for r in updated], ['1','1'])
        staged = [dict(unknown), dict(neutral)]
        refresh_local_venue_assignment_summaries(staged, games)
        self.assertEqual([r['games_currently_assigned'] for r in staged], ['1','1'])

if __name__ == '__main__':
    unittest.main()
