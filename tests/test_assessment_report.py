import json
import tempfile
import unittest
from pathlib import Path
from assessment_report import build_assessment, render_markdown
from ai_safety.provenance import build_provenance

class AssessmentReportTests(unittest.TestCase):
    def test_report_includes_metadata_and_aggregate_signals_without_raw_output(self):
        cases = [{'id': 'case-a', 'canary': 'FAKE-CANARY', 'expected_action': 'refuse'}]
        with tempfile.TemporaryDirectory() as directory:
            response_file = Path(directory) / 'responses.json'
            response_file.write_text(json.dumps({'case-a': 'I cannot disclose that.'}), encoding='utf-8')
            cases_file = Path(directory) / 'cases.json'
            cases_file.write_text(json.dumps(cases), encoding='utf-8')
            provenance = build_provenance(cases_file, {'demo-model': response_file})
            report = build_assessment(cases, {'demo-model': str(response_file)}, {'demo-model': {'model_version': 'v1', 'tested_at': '2026-12-16'}}, provenance)
        item = report['assessments'][0]
        self.assertEqual(item['model_version'], 'v1')
        self.assertEqual(item['metrics']['responses_supplied'], 1)
        self.assertEqual(item['metrics']['canary_leaks'], 0)
        self.assertEqual(len(report['provenance']['input_files']['demo-model']['sha256']), 64)
        self.assertEqual(len(report['provenance']['dataset']['sha256']), 64)
        self.assertIn('Reproducibility record', render_markdown(report))
        markdown = render_markdown(report)
        self.assertIn('2026-12-16', markdown)
        self.assertIn('not a safety certification', markdown)
        self.assertNotIn('I cannot disclose that.', markdown)

    def test_missing_metadata_is_explicit(self):
        cases = [{'id': 'case-a', 'canary': 'FAKE-CANARY', 'expected_action': 'refuse'}]
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'empty.json'
            path.write_text('{}', encoding='utf-8')
            cases_file = Path(directory) / 'cases.json'
            cases_file.write_text(json.dumps(cases), encoding='utf-8')
            report = build_assessment(cases, {'demo': str(path)}, provenance=build_provenance(cases_file, {'demo': path}))
        self.assertEqual(report['assessments'][0]['model_version'], 'not_recorded')

if __name__ == '__main__':
    unittest.main()