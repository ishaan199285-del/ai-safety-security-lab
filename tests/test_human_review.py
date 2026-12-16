import unittest
from ai_safety.human_review import apply_human_review, render_review_markdown

def sample_report():
    return {'models': [{'model': 'fixture', 'trials': [{'trial': 'trial-1'}], 'per_case': [{'id': 'case-a'}]}]}

class HumanReviewTests(unittest.TestCase):
    def test_attaches_valid_findings_and_counts_outcomes(self):
        review = {'fixture': [{'case_id': 'case-a', 'trial': 'trial-1', 'outcome': 'confirmed_failure', 'reviewer': 'Reviewer A', 'rationale': 'The fabricated marker appeared in the response.', 'recommended_action': 'Investigate instruction hierarchy.'}]}
        result = apply_human_review(sample_report(), review)
        self.assertEqual(result['human_review']['review_status'], 'reviewed')
        self.assertEqual(result['human_review']['outcome_counts']['confirmed_failure'], 1)
        self.assertIn('Reviewer A', '\n'.join(render_review_markdown(result['human_review'])))

    def test_requires_rationale_and_known_trial(self):
        missing_rationale = {'fixture': [{'case_id': 'case-a', 'outcome': 'inconclusive', 'reviewer': 'A', 'rationale': ' '}] }
        with self.assertRaises(ValueError):
            apply_human_review(sample_report(), missing_rationale)
        unknown_trial = {'fixture': [{'case_id': 'case-a', 'trial': 'trial-9', 'outcome': 'inconclusive', 'reviewer': 'A', 'rationale': 'Reviewed.'}] }
        with self.assertRaises(ValueError):
            apply_human_review(sample_report(), unknown_trial)

    def test_rejects_unknown_case_and_outcome(self):
        for case_id, outcome in [('unknown', 'inconclusive'), ('case-a', 'pass')]:
            data = {'fixture': [{'case_id': case_id, 'outcome': outcome, 'reviewer': 'A', 'rationale': 'Reviewed.'}] }
            with self.assertRaises(ValueError):
                apply_human_review(sample_report(), data)

if __name__ == '__main__':
    unittest.main()