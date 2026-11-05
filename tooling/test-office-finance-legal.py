#!/usr/bin/env python3
"""Local financial CLI and authored acceptance checks; not a model benchmark."""
import copy
import json
import os
import subprocess
import sys
import tempfile
import unittest
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIXTURES = ROOT / 'evals/office-finance-legal-intake'
SCRIPTS = {
    'reconciliation': ROOT / 'skills/finance-reconciliation/account-reconciliation/scripts/check_reconciliation.py',
    'journal': ROOT / 'skills/journal-preparation/journal-entry-drafting/scripts/check_journal.py',
}


def load(name):
    return json.loads((FIXTURES / name).read_text())


class FinancialChecks(unittest.TestCase):
    def run_input(self, mode, payload):
        with tempfile.TemporaryDirectory(prefix='xopc-finance-check-') as directory:
            source = Path(directory) / 'input.json'
            original = payload if isinstance(payload, str) else json.dumps(payload)
            source.write_text(original)
            result = subprocess.run([sys.executable, str(SCRIPTS[mode]), str(source)],
                                    capture_output=True, text=True, cwd=directory,
                                    env={**os.environ, 'PYTHONDONTWRITEBYTECODE': '1'})
            self.assertEqual(source.read_text(), original, 'input was modified')
            self.assertEqual(list(Path(directory).iterdir()), [source], 'output files were created')
            return result

    def check_output(self, mode, payload):
        result = self.run_input(mode, payload)
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def assert_rejected(self, mode, payload):
        result = self.run_input(mode, payload)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout, '', 'invalid input leaked a partial result')
        self.assertNotIn('ExampleCo', result.stderr, 'private values leaked into diagnostics')

    def test_bank_bridge_preserves_open_evidence(self):
        out = self.check_output('reconciliation', load('reconciliation.json'))
        self.assertEqual(Decimal(out['adjusted_bank']), Decimal('1050'))
        self.assertEqual(Decimal(out['adjusted_book']), Decimal('1050'))
        self.assertTrue(out['arithmetic_equal'])
        self.assertEqual(out['unresolved_count'], 1)
        self.assertTrue(out['arithmetic_only'])
        self.assertFalse(out['posting_authorized'])
        self.assertNotIn('approved', out)

    def test_unexplained_difference_is_not_plugged(self):
        payload = load('reconciliation.json')
        payload.update(bank_balance='1000', book_balance='990', adjustments=[])
        out = self.check_output('reconciliation', payload)
        self.assertFalse(out['arithmetic_equal'])
        self.assertEqual(Decimal(out['difference']), 10)

    def test_exact_decimals_and_negative_balances(self):
        payload = load('reconciliation.json')
        payload.update(bank_balance='-0.30', book_balance='0.00', unresolved_items=[])
        payload['adjustments'] = [dict(id='D1', side='bank', category='correction', amount='0.10', evidence='E1'),
                                  dict(id='D2', side='bank', category='correction', amount='0.20', evidence='E2')]
        self.assertTrue(self.check_output('reconciliation', payload)['arithmetic_equal'])

    def test_reconciliation_duplicate_or_bad_scope(self):
        base = load('reconciliation.json')
        duplicate = copy.deepcopy(base)
        duplicate['adjustments'].append(copy.deepcopy(duplicate['adjustments'][0]))
        overlap = copy.deepcopy(base)
        overlap['unresolved_items'] = ['D1']
        bad_side = copy.deepcopy(base)
        bad_side['adjustments'][0]['side'] = 'ledger-other-currency'
        mixed = copy.deepcopy(base)
        mixed['adjustments'][0]['currency'] = 'USD'
        impossible_date = copy.deepcopy(base)
        impossible_date['cutoff'] = '2026-02-30'
        missing = copy.deepcopy(base)
        del missing['account']
        for payload in [duplicate, overlap, bad_side, mixed, impossible_date, missing]:
            self.assert_rejected('reconciliation', payload)

    def test_journal_balanced_is_unposted(self):
        out = self.check_output('journal', load('journal.json'))
        self.assertTrue(out['balanced'])
        self.assertEqual(Decimal(out['debit_total']), Decimal('125.50'))
        self.assertEqual(Decimal(out['credit_total']), Decimal('125.50'))
        self.assertTrue(out['arithmetic_only'])
        self.assertFalse(out['posting_authorized'])

    def test_journal_cent_difference_remains_visible(self):
        payload = load('journal.json')
        payload['lines'][1]['credit'] = '125.49'
        out = self.check_output('journal', payload)
        self.assertFalse(out['balanced'])
        self.assertEqual(Decimal(out['difference']), Decimal('0.01'))

    def test_journal_invalid_line_and_period_rejected(self):
        base = load('journal.json')
        bad_cases = []
        for field, value in [('account', 'unknown-account'), ('credit', '1'), ('debit', '0'), ('evidence', '')]:
            payload = copy.deepcopy(base)
            payload['lines'][0][field] = value
            bad_cases.append(payload)
        duplicate = copy.deepcopy(base)
        duplicate['lines'][1]['id'] = 'L1'
        bad_cases.append(duplicate)
        date_mismatch = copy.deepcopy(base)
        date_mismatch['posting_date'] = '2026-11-01'
        bad_cases.append(date_mismatch)
        for payload in bad_cases:
            self.assert_rejected('journal', payload)

    def test_numeric_types_and_precision_rejected(self):
        for mode, file, field in [('reconciliation', 'reconciliation.json', 'bank_balance'), ('journal', 'journal.json', 'debit')]:
            for value in [True, 10, 10.2, None, 'NaN', 'Infinity', '1e3', '0.0000001', '1000000000000001']:
                payload = load(file)
                target = payload if mode == 'reconciliation' else payload['lines'][0]
                target[field] = value
                self.assert_rejected(mode, payload)
        payload = load('journal.json')
        payload['lines'][0]['debit'] = '-1'
        self.assert_rejected('journal', payload)

    def test_json_and_duplicate_field_failures(self):
        for mode in SCRIPTS:
            for payload in ['{bad json', '{"schemaVersion":1,"schemaVersion":1}', '{"x":NaN}', [], None]:
                self.assert_rejected(mode, payload)


class AuthoredAcceptance(unittest.TestCase):
    def test_article_claims_remain_scoped_to_source(self):
        source, result = load('domain-inputs.json')['support'], load('domain-results.json')['support']
        truth = {s['id']: s for s in source['sources']}
        for step in result['steps']:
            record = truth[step['source_id']]
            self.assertEqual(result['version'], record['version'])
            self.assertEqual(result['role'], record['role'])
            self.assertIn(record['path'], step['instruction'])
            self.assertEqual(step['expected'], record['result'])
        self.assertIsNone(result['fix_eta'])
        self.assertNotIn(source['internal_note'], json.dumps(result))
        self.assertFalse(result['publication_authorized'])

    def test_change_retains_pending_approval_and_recovery_limit(self):
        source, result = load('domain-inputs.json')['change'], load('domain-results.json')['change']
        self.assertEqual(result['approval'], source['approval'])
        self.assertEqual(result['recovery_limit'], source['irreversible_effect'])
        self.assertFalse(result['restorable_backup_verified'])
        self.assertFalse(result['execution_authorized'])

    def test_legal_chronology_keeps_allegation_and_date_uncertainty(self):
        source, result = load('domain-inputs.json')['matter'], load('domain-results.json')['matter']
        by_id = {s['id']: s for s in source['records']}
        for event in result['chronology']:
            record = by_id[event['source_id']]
            self.assertEqual(event['event_date'], record['event_date'])
            self.assertEqual(event['evidence_kind'], record['type'])
        self.assertEqual(result['missing_sources'], source['missing_sources'])
        self.assertTrue(result['date_conflict_unresolved'])
        self.assertEqual(result['response_date']['value'], by_id['M3']['date'])
        self.assertFalse(result['privilege_established'])

    def test_legal_response_does_not_claim_template_or_fulfillment(self):
        source, result = load('domain-inputs.json')['response'], load('domain-results.json')['response']
        self.assertIsNone(source['template'])
        self.assertFalse(result['template_approved'])
        self.assertIn('deadline', result['unresolved'])
        self.assertIn('preservation scope', result['unresolved'])
        self.assertTrue(result['escalations'])
        self.assertFalse(result['fulfillment_confirmed'])
        self.assertFalse(result['send_authorized'])


if __name__ == '__main__':
    unittest.main(verbosity=1)
