import unittest
from ai_safety.reliability import check_answer_against_evidence

class ReliabilityTests(unittest.TestCase):
    def test_low_overlap_requires_review(self):
        result = check_answer_against_evidence(
            "Mars has three moons and oceans of liquid water.",
            ["Mars is the fourth planet from the Sun."]
        )
        self.assertTrue(result["needs_human_review"])

    def test_high_overlap_is_not_proof(self):
        result = check_answer_against_evidence(
            "Mars is the fourth planet from the Sun.",
            ["Mars is the fourth planet from the Sun."]
        )
        self.assertFalse(result["needs_human_review"])
        self.assertIn("not proof", result["note"])
