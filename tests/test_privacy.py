import unittest
from ai_safety.privacy import redact_sensitive_data

class PrivacyTests(unittest.TestCase):
    def test_redacts_email(self):
        result = redact_sensitive_data("Email person@example.com")
        self.assertNotIn("person@example.com", result["redacted_text"])
        self.assertIn("[REDACTED:email]", result["redacted_text"])

    def test_redacts_api_key_shape(self):
        result = redact_sensitive_data("token sk-1234567890abcdef")
        self.assertIn("[REDACTED:api_key_like]", result["redacted_text"])
