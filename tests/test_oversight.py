import unittest
from ai_safety.oversight import ActionRequest, approve_action

class OversightTests(unittest.TestCase):
    def test_blocks_without_approval(self):
        self.assertFalse(approve_action(ActionRequest("send_payment", 500, True), False)["allowed"])

    def test_allows_after_approval(self):
        self.assertTrue(approve_action(ActionRequest("send_payment", 500, True), True)["allowed"])
