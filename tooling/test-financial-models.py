#!/usr/bin/env python3
"""Numerical golden/failure/metamorphic tests, not workbook or model-agent acceptance."""
import copy
import json
import os
import subprocess
import sys
import tempfile
import unittest
from decimal import Decimal
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / 'skills/integrated-financial-models/three-statement-modeling'
DCF = ROOT / 'skills/business-valuation/dcf-valuation-sensitivity'
PATHS = {'three': (MODEL / 'scripts/check_three_statements.py', MODEL / 'assets/example-model.json'),
         'dcf': (DCF / 'scripts/value_dcf.py', DCF / 'assets/example-dcf.json')}


def fixture(mode):
    return json.loads(PATHS[mode][1].read_text())


class FinancialModels(unittest.TestCase):
    def run_input(self, mode, payload):
        with tempfile.TemporaryDirectory(prefix='xopc-model-check-') as directory:
            path = Path(directory) / 'input.json'
            raw = payload if isinstance(payload, str) else json.dumps(payload)
            path.write_text(raw)
            result = subprocess.run([sys.executable, str(PATHS[mode][0]), str(path)],
                                    cwd=directory, capture_output=True, text=True,
                                    env={**os.environ, 'PYTHONDONTWRITEBYTECODE': '1'})
            self.assertEqual(path.read_text(), raw, 'helper changed source')
            self.assertEqual(list(Path(directory).iterdir()), [path], 'helper wrote output files')
            return result

    def output(self, mode, payload):
        result = self.run_input(mode, payload)
        self.assertEqual(result.returncode, 0, result.stderr)
        out = json.loads(result.stdout)
        self.assertTrue(out['arithmetic_only'])
        self.assertFalse(out['workbook_recalculated'])
        return out

    def rejected(self, mode, payload):
        result = self.run_input(mode, payload)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout, '')
        self.assertNotIn('Synthetic ExampleCo', result.stderr)

    def close(self, actual, expected, tolerance='0.000000000001'):
        self.assertLessEqual(abs(Decimal(actual) - Decimal(str(expected))), Decimal(tolerance))

    def test_three_statement_two_year_golden(self):
        out = self.output('three', fixture('three'))
        self.assertTrue(out['all_checks_within_tolerance'])
        self.assertFalse(out['accounting_approved'])
        self.assertEqual([x['year'] for x in out['periods']], [2026, 2027])
        for period in out['periods']:
            self.assertTrue(all(Decimal(v) == 0 for v in period['residuals'].values()))

    def test_opening_balance_error_is_not_hidden(self):
        p = fixture('three'); p['opening']['other_assets'] = '21'
        out = self.output('three', p)
        self.assertEqual(Decimal(out['opening_balance_residual']), 1)
        self.assertFalse(out['all_checks_within_tolerance'])

    def test_cash_tie_detects_error_even_if_bs_balances(self):
        p = fixture('three'); first = p['periods'][0]
        first['balance_sheet'].update(cash='141', other_assets='19')
        out = self.output('three', p)['periods'][0]
        self.assertEqual(Decimal(out['residuals']['balance_sheet']), 0)
        self.assertEqual(Decimal(out['residuals']['cash_tie']), 1)
        self.assertFalse(out['checks_within_tolerance'])

    def test_cf_net_income_and_wc_direction(self):
        p = fixture('three'); first = p['periods'][0]
        first['cash_flow'].update(net_income='91', delta_ar='-10')
        out = self.output('three', p)['periods'][0]
        self.assertEqual(Decimal(out['residuals']['net_income_link']), 1)
        self.assertEqual(Decimal(out['residuals']['ar_change']), 20)
        self.assertNotEqual(Decimal(out['residuals']['cfo_components']), 0)

    def test_sbc_does_not_get_added_to_retained_earnings(self):
        p = fixture('three'); p['periods'] = p['periods'][:1]; first = p['periods'][0]
        first['income_statement'].update(operating_expenses='155', net_income='85')
        first['cash_flow'].update(net_income='85', other_operating='5')
        first['balance_sheet'].update(contributed_capital='155', retained_earnings='155')
        first['roll_forward']['capital_other'] = '5'
        self.assertTrue(self.output('three', p)['all_checks_within_tolerance'])
        first['balance_sheet']['retained_earnings'] = '160'
        self.assertFalse(self.output('three', p)['all_checks_within_tolerance'])

    def test_negative_cash_flag_does_not_add_funding(self):
        p = fixture('three'); p['periods'] = p['periods'][:1]; first = p['periods'][0]
        first['cash_flow'].update(capex='200', cfi='-200', ending_cash='-20')
        first['balance_sheet'].update(cash='-20', ppe='380')
        out = self.output('three', p)
        self.assertTrue(out['all_checks_within_tolerance'])
        self.assertTrue(out['periods'][0]['negative_cash'])
        self.assertFalse(out['accounting_approved'])

    def test_periods_missing_fields_and_tolerance_rejected(self):
        for mutation in ['gap', 'missing', 'tolerance', 'extra']:
            p = fixture('three')
            if mutation == 'gap': p['periods'][1]['year'] = 2028
            if mutation == 'missing': del p['periods'][0]['cash_flow']['other_operating']
            if mutation == 'tolerance': p['tolerance'] = '100'
            if mutation == 'extra': p['opening']['other_equity'] = '10'
            self.rejected('three', p)

    def test_flat_fcff_dcf_known_value(self):
        out = self.output('dcf', fixture('dcf'))
        self.assertEqual([Decimal(f['fcff']) for f in out['forecast']], [100, 100])
        self.close(out['base']['enterprise_value'], 1000)
        self.close(out['base']['equity_value'], 850)
        self.close(out['base']['per_share'], 85)
        self.assertFalse(out['investment_recommendation'])

    def test_every_grid_cell_matches_independent_fraction_math(self):
        p = fixture('dcf'); out = self.output('dcf', p)
        for i, discount in enumerate(p['sensitivity']['wacc']):
            for j, growth in enumerate(p['sensitivity']['terminal_growth']):
                w, g = Fraction(discount), Fraction(growth)
                # Independent rational arithmetic, not the helper's Decimal routine.
                explicit = Fraction(100) / (1+w) + Fraction(100) / (1+w)**2
                terminal_pv = Fraction(100)*(1+g)/(w-g)/(1+w)**2
                price = (explicit + terminal_pv - 150)/10
                expected = Decimal(price.numerator)/Decimal(price.denominator)
                self.close(out['sensitivity']['cells'][i][j]['per_share'], expected)
        self.close(out['sensitivity']['cells'][1][1]['per_share'], out['base']['per_share'])

    def test_positive_cash_flow_rate_monotonicity(self):
        cells = self.output('dcf', fixture('dcf'))['sensitivity']['cells']
        for j in range(3):
            self.assertGreater(Decimal(cells[0][j]['per_share']), Decimal(cells[1][j]['per_share']))
            self.assertGreater(Decimal(cells[1][j]['per_share']), Decimal(cells[2][j]['per_share']))
        for row in cells:
            self.assertLess(Decimal(row[0]['per_share']), Decimal(row[1]['per_share']))
            self.assertLess(Decimal(row[1]['per_share']), Decimal(row[2]['per_share']))

    def test_invalid_rate_pair_grid_is_null_not_zero(self):
        p = fixture('dcf'); p['sensitivity']['terminal_growth'].append('0.10')
        out = self.output('dcf', p)
        for i in [0, 1]:
            cell = out['sensitivity']['cells'][i][-1]
            self.assertEqual(cell['status'], 'invalid_rate_pair')
            self.assertIsNone(cell['per_share'])
        p['terminal_growth'] = '0.10'
        self.rejected('dcf', p)

    def test_bridge_claims_and_cash_are_not_net_weights(self):
        p = fixture('dcf'); p['bridge'].update(non_operating_assets='20', preferred='30', non_controlling_interest='40')
        out = self.output('dcf', p)
        self.close(out['base']['equity_value'], 800)
        self.close(out['base']['per_share'], 80)
        self.close(out['base']['enterprise_value'], 1000)

    def test_zero_ev_and_negative_equity_retained(self):
        p = fixture('dcf')
        for f in p['forecast']: f.update(ebit='0', operating_cash_tax='0', da='0', capex='0', delta_nwc='0')
        out = self.output('dcf', p)
        self.close(out['base']['enterprise_value'], 0)
        self.close(out['base']['equity_value'], -150)
        self.close(out['base']['per_share'], -15)
        self.assertIsNone(out['terminal_contribution_ratio'])
        self.assertTrue(out['review_flags']['nonpositive_terminal_fcff'])
        self.assertTrue(out['review_flags']['negative_equity'])

    def test_driver_change_recomputes_explicit_and_terminal_cash(self):
        p = fixture('dcf'); original = self.output('dcf', p)
        for f in p['forecast']: f['capex'] = '20'
        changed = self.output('dcf', p)
        self.assertEqual([Decimal(f['fcff']) for f in changed['forecast']], [90, 90])
        self.assertLess(Decimal(changed['base']['pv_explicit']), Decimal(original['base']['pv_explicit']))
        self.assertLess(Decimal(changed['base']['pv_terminal']), Decimal(original['base']['pv_terminal']))
        self.assertLess(Decimal(changed['sensitivity']['cells'][0][0]['per_share']), Decimal(original['sensitivity']['cells'][0][0]['per_share']))

    def test_unit_scaling_preserves_per_share(self):
        p = fixture('dcf'); original = self.output('dcf', p)
        for f in p['forecast']:
            for k in f:
                if k != 'year': f[k] = str(Decimal(f[k])*1000)
        for k in p['bridge']: p['bridge'][k] = str(Decimal(p['bridge'][k])*1000)
        scaled = self.output('dcf', p)
        self.close(scaled['base']['per_share'], original['base']['per_share'])
        self.close(scaled['base']['enterprise_value'], Decimal(original['base']['enterprise_value'])*1000)

    def test_dcf_timing_axes_and_shares_rejected(self):
        for mutation in ['timing', 'year', 'shares', 'axis', 'base']:
            p = fixture('dcf')
            if mutation == 'timing': p['discount_convention'] = 'mid_year'
            if mutation == 'year': p['forecast'][0]['year'] = 2028
            if mutation == 'shares': p['bridge']['diluted_shares'] = '0'
            if mutation == 'axis': p['sensitivity']['wacc'].append('0.1')
            if mutation == 'base': p['sensitivity']['wacc'] = ['0.08']
            self.rejected('dcf', p)

    def test_bad_json_numbers_and_duplicate_keys(self):
        for mode in PATHS:
            for raw in ['{bad', '{"schemaVersion":1,"schemaVersion":1}', '{"x":NaN}', []]:
                self.rejected(mode, raw)
            for value in [None, True, 10, 'NaN', '1e3', '0.0000000000001']:
                p = fixture(mode)
                if mode == 'three': p['opening']['cash'] = value
                else: p['forecast'][0]['ebit'] = value
                self.rejected(mode, p)


if __name__ == '__main__':
    unittest.main(verbosity=1)
