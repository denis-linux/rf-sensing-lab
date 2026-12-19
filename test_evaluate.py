import unittest
from evaluate import evaluate

class TestEvaluate(unittest.TestCase):
    def test_counts(self):
        r = evaluate([(0,0),(0,1),(1,1),(1,0)])
        self.assertEqual(r["accuracy"], .5)
        self.assertEqual(r["false_positive_rate"], .5)
        self.assertEqual(r["false_negative_rate"], .5)
    def test_empty(self):
        with self.assertRaises(ValueError):
            evaluate([])
    def test_invalid(self):
        with self.assertRaises(ValueError):
            evaluate([(2,0)])
    def test_undefined(self):
        self.assertIsNone(evaluate([(0,0)])["false_negative_rate"])

if __name__ == "__main__":
    unittest.main()
