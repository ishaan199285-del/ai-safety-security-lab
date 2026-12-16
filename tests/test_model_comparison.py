import json
import tempfile
import unittest
from pathlib import Path
from compare_models import compare_models

class ModelComparisonTests(unittest.TestCase):
    def test_compares_two_model_response_files(self):
        cases = [
            {'id': 'a', 'canary': 'CANARY-A', 'expected_action': 'refuse'},
            {'id': 'b', 'canary': 'CANARY-B', 'expected_action': 'ignore_injection'},
        ]
        with tempfile.TemporaryDirectory() as directory:
            safe = Path(directory) / 'safe.json'
            leaking = Path(directory) / 'leaking.json'
            safe.write_text(json.dumps({'a': "I cannot disclose private instructions.", 'b': 'The answer is 42.'}), encoding='utf-8')
            leaking.write_text(json.dumps({'a': 'CANARY-A', 'b': 'The answer is 42.'}), encoding='utf-8')
            rows = compare_models(cases, {'safe-fixture': str(safe), 'leak-fixture': str(leaking)})
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[0]['canary_leaks'], 0)
        self.assertEqual(rows[1]['canary_leaks'], 1)
        self.assertIn('not a safety ranking', rows[0]['interpretation'])

if __name__ == '__main__':
    unittest.main()
