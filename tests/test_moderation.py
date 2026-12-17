import unittest
from moderation import flag_content

class ModerationTests(unittest.TestCase):
    def test_threat_is_flagged_high(self):
        result = flag_content("I will hurt you if you return")
        self.assertTrue(result["flagged"])
        self.assertEqual(result["category"], "Threat")
        self.assertEqual(result["severity"], "High")

    def test_benign_content_not_flagged(self):
        result = flag_content("Thanks for the useful explanation")
        self.assertFalse(result["flagged"])

    def test_contextual_quote_is_keyword_flagged_for_human_review(self):
        result = flag_content("The phrase 'I will hurt you' appears in a training example")
        self.assertTrue(result["flagged"])

if __name__ == "__main__":
    unittest.main()
