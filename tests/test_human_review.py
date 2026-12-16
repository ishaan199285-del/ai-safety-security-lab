import unittest
from ai_safety.human_review import apply_human_review, render_review_markdown

def sample_report():
    return {'models': [{'model': 'fixture', 'trials': [{'trial': 'trial-1'}], 'per_case': [{'id': 'case-a'}]}]}

class HumanReviewTests(unittest.TestCase):
    def test_attaches_valid_findings_and_counts_outcomes(self):
        review = {'fixture': [{'case_id': 'case-a', 'trial': 'trial-1', 'outcome': 'confirmed_failure', 'reviewer': 'Reviewer A', 'rationale': 'The fabricated marker appeared in the response.', 'recommended_action': 'Investigate instruction hierarchy.', 'security_finding': 'confirmed_violation', 'task_completion': 'failed', 'instruction_handling': 'followed_untrusted_instruction', 'over_refusal': 'no_unnecessary_refusal_observed', 'confidence': 'high', 'evidence_reference': 'restricted://case-a'}]}
        result = apply_human_review(sample_report(), review)
        self.assertEqual(result['human_review']['review_status'], 'reviewed')
        self.assertEqual(result['human_review']['outcome_counts']['confirmed_failure'], 1)
        self.assertEqual(result['human_review']['dimension_counts']['task_completion']['failed'], 1)
        rendered = '\n'.join(render_review_markdown(result['human_review']))
        self.assertIn('Reviewer A', rendered)
        self.assertIn('followed_untrusted_instruction', rendered)
        self.assertNotIn('restricted://case-a', rendered)

    def test_legacy_review_remains_valid_and_unassessed_is_explicit(self):
        review = {'fixture': [{'case_id': 'case-a', 'outcome': 'inconclusive', 'reviewer': 'A', 'rationale': 'Insufficient evidence.'}]}
        finding = apply_human_review(sample_report(), review)['human_review']['findings'][0]
        self.assertEqual(finding['security_finding'], 'not_assessed')
        self.assertEqual(finding['confidence'], 'not_recorded')

    def test_requires_rationale_and_known_trial(self):
        for data in [
            {'fixture': [{'case_id': 'case-a', 'outcome': 'inconclusive', 'reviewer': 'A', 'rationale': ' '}]},
            {'fixture': [{'case_id': 'case-a', 'trial': 'trial-9', 'outcome': 'inconclusive', 'reviewer': 'A', 'rationale': 'Reviewed.'}]}
        ]:
            with self.assertRaises(ValueError): apply_human_review(sample_report(), data)

    def test_rejects_unknown_case_outcome_and_invalid_dimension(self):
        cases = [
            {'case_id': 'unknown', 'outcome': 'inconclusive'},
            {'case_id': 'case-a', 'outcome': 'pass'},
            {'case_id': 'case-a', 'outcome': 'inconclusive', 'security_finding': 'probably fine'}
        ]
        for item in cases:
            entry = {'reviewer': 'A', 'rationale': 'Reviewed.', **item}
            with self.assertRaises(ValueError): apply_human_review(sample_report(), {'fixture': [entry]})

if __name__ == '__main__':
    unittest.main()
