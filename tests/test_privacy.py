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

    def test_redacts_uk_mobile_like_number(self):
        result = redact_sensitive_data("Call 07123456789")
        self.assertNotIn("07123456789", result["redacted_text"])
        self.assertIn("[REDACTED:uk_phone_like]", result["redacted_text"])

    def test_redacts_aws_access_key_shape(self):
        result = redact_sensitive_data("key AKIA1234567890ABCDEF")
        self.assertIn("[REDACTED:aws_access_key_like]", result["redacted_text"])

    def test_redacts_slack_token_shape(self):
        result = redact_sensitive_data("token xoxb-1234567890-abcdef")
        self.assertIn("[REDACTED:slack_token_like]", result["redacted_text"])
