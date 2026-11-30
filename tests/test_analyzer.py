import unittest
from src.main import analyze_sentiment


class TestSentimentAnalyzer(unittest.TestCase):

    def test_positive(self):
        self.assertEqual(
            analyze_sentiment("Amazing and excellent!"),
            ("Positive", 2)
        )

    def test_negative(self):
        self.assertEqual(
            analyze_sentiment("Terrible and awful!"),
            ("Negative", -2)
        )

    def test_neutral(self):
        self.assertEqual(
            analyze_sentiment("This is a table"),
            ("Neutral", 0)
        )


if __name__ == "__main__":
    unittest.main()
