#!/usr/bin/env python3
"""Exercise capacity CLI behavior and concrete cross-domain acceptance artifacts.

These are local arithmetic/artifact checks, not an independent model benchmark.
"""
import copy
import csv
import json
import os
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIXTURES = ROOT / 'evals/cross-domain-intake'
HELPER = ROOT / 'skills/team-capacity/team-capacity-planning/scripts/calculate_capacity.py'


def load(name):
    return json.loads((FIXTURES / name).read_text())


class CapacityBehavior(unittest.TestCase):
    def run_input(self, payload):
        with tempfile.TemporaryDirectory(prefix='xopc-capacity-') as directory:
            source = Path(directory) / 'capacity.json'
            text = payload if isinstance(payload, str) else json.dumps(payload)
            source.write_text(text)
            result = subprocess.run([sys.executable, str(HELPER), str(source)],
                                    capture_output=True, text=True,
                                    env={**os.environ, 'PYTHONDONTWRITEBYTECODE': '1'})
            self.assertEqual(source.read_text(), text, 'helper modified the input')
            self.assertEqual(list(Path(directory).iterdir()), [source], 'helper created output files')
            return result

    def test_role_and_period_deficits_are_preserved(self):
        result = self.run_input(load('capacity.json'))
        self.assertEqual(result.returncode, 0, result.stderr)
        pools = json.loads(result.stdout)['pools']
        self.assertEqual(Decimal(pools[0]['net_hours']), 52)
        self.assertEqual(Decimal(pools[0]['scenario_demand_hours']), 60)
        self.assertEqual(Decimal(pools[0]['existing_headroom_hours']), 12)
        self.assertEqual(Decimal(pools[0]['deficit_hours']), 8)
        # Other-role and later-period surpluses must not erase the designer gap.
        self.assertEqual([Decimal(p['remaining_hours']) for p in pools], [-8, 20, 20])

    def test_zero_capacity_is_undefined_utilization(self):
        payload = load('capacity.json')
        pool = payload['pools'][0]
        for key in list(pool):
            if key.endswith('_hours'):
                pool[key] = 0
        pool['proposed_hours'] = 5
        payload['pools'] = [pool]
        result = self.run_input(payload)
        self.assertEqual(result.returncode, 0, result.stderr)
        out = json.loads(result.stdout)['pools'][0]
        self.assertIsNone(out['utilization_ratio'])
        self.assertEqual(Decimal(out['deficit_hours']), 5)

    def test_invalid_inputs_fail_without_partial_output(self):
        base = load('capacity.json')
        for key, value in [('gross_hours', -1), ('proposed_hours', None),
                           ('reserve_hours', True), ('committed_hours', '40'),
                           ('proposed_hours', float('nan')), ('proposed_hours', float('inf'))]:
            with self.subTest(key=key, value=str(value)):
                payload = copy.deepcopy(base)
                payload['pools'][0][key] = value
                result = self.run_input(payload)
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(result.stdout, '')
        for payload in [dict(schemaVersion=True, pools=base['pools']),
                        dict(schemaVersion=1, pools=[]), [], '{invalid json']:
            result = self.run_input(payload)
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(result.stdout, '')

    def test_duplicate_pools_and_impossible_deductions_fail(self):
        base = load('capacity.json')
        duplicate = copy.deepcopy(base)
        duplicate['pools'].append(copy.deepcopy(duplicate['pools'][0]))
        impossible = copy.deepcopy(base)
        impossible['pools'][0]['leave_hours'] = 81
        missing = copy.deepcopy(base)
        del missing['pools'][0]['committed_hours']
        for payload in [duplicate, impossible, missing]:
            result = self.run_input(payload)
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(result.stdout, '')

    def test_decimal_hours_keep_gap_visible(self):
        payload = load('capacity.json')
        pool = payload['pools'][0]
        pool.update(gross_hours=0.3, leave_hours=0, overhead_hours=0,
                    reserve_hours=0, committed_hours=0.1, proposed_hours=0.2)
        payload['pools'] = [pool]
        result = self.run_input(payload)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(Decimal(json.loads(result.stdout)['pools'][0]['remaining_hours']), 0)


class AcceptanceArtifacts(unittest.TestCase):
    def test_analysis_join_grain_against_sqlite(self):
        with sqlite3.connect(':memory:') as db:
            db.execute('create table orders(order_id text, amount integer)')
            db.execute('create table items(item_id text, order_id text)')
            for name, table in [('orders.csv', 'orders'), ('items.csv', 'items')]:
                with (FIXTURES / name).open() as source:
                    rows = list(csv.reader(source))[1:]
                db.executemany(f'insert into {table} values (?,?)', rows)
            wrong = db.execute('select sum(amount) from orders join items using(order_id)').fetchone()[0]
            correct = db.execute('select sum(amount) from orders').fetchone()[0]
            fake_fix = db.execute('select sum(distinct amount) from orders join items using(order_id)').fetchone()[0]
        self.assertEqual(wrong, 350)
        self.assertEqual(correct, 250)
        self.assertEqual(fake_fix, 150, 'equal-priced orders must remain distinct')

    def test_weighted_mean_from_raw_group_fixture(self):
        with (FIXTURES / 'group-means.csv').open() as source:
            groups = list(csv.DictReader(source))
        count = sum(int(g['users']) for g in groups)
        revenue = sum(Decimal(g['mean_revenue']) * int(g['users']) for g in groups)
        self.assertEqual(count, 110)
        self.assertEqual(revenue, 7000)
        self.assertEqual((revenue / count).quantize(Decimal('0.0001')), Decimal('63.6364'))

    def test_interview_time_and_coverage(self):
        kit = load('interview-kit.json')
        self.assertEqual(sum(s['minutes'] for s in kit['segments']), kit['duration_minutes'])
        essential = set(kit['essential_competencies'])
        self.assertEqual({q['competency'] for q in kit['questions']}, essential)
        self.assertEqual({s['competency'] for s in kit['segments'] if 'competency' in s}, essential)
        self.assertEqual(set(kit['rubrics']), essential)
        for anchors in kit['rubrics'].values():
            self.assertEqual(set(anchors), {'1', '2', '3', '4'})
            self.assertEqual(len(set(anchors.values())), 4, 'ratings need distinguishable evidence anchors')
        self.assertEqual(kit['evidence_scorecard'], [], 'planning kit should not contain applicant ratings')
        self.assertIn('insufficient evidence', kit['rating_states'])

    def test_roadmap_mapping_unknowns_and_commitment(self):
        original, output = load('roadmap-input.json'), load('roadmap-output.json')
        self.assertEqual({i['id'] for i in original['initiatives']},
                         {m['initiative_id'] for m in output['mappings']})
        outcome_ids = {o['id'] for o in output['outcomes']}
        self.assertTrue(all(m['outcome_id'] in outcome_ids for m in output['mappings']))
        mapping = {m['initiative_id']: m for m in output['mappings']}
        self.assertEqual(mapping['F1']['outcome_id'], mapping['F2']['outcome_id'])
        self.assertEqual(mapping['F3']['hard_deadline'], original['initiatives'][2]['hard_deadline'])
        for outcome in output['outcomes']:
            self.assertIsNone(outcome['baseline'])
            self.assertIsNone(outcome['target'])
            self.assertTrue(outcome['metric']['population'])
            self.assertTrue(outcome['guardrail'])


if __name__ == '__main__':
    unittest.main(verbosity=1)
