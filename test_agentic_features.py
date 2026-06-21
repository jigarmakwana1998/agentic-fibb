import unittest
from fibonacci_methods import agentic_next_number

class TestAgenticFibonacci(unittest.TestCase):
    """Tests for the new agentic number prediction logic."""

    def test_basic_prediction_high_context(self):
        # Standard sequence [0, 1, 1], high context score (should be close to pure fib)
        sequence = [0, 1, 1]
        result = agentic_next_number(sequence, context_score=0.9)
        
        # Pure Fibonacci prediction is 2. High context should keep it near 2.
        self.assertAlmostEqual(result['predicted_fibonacci'], 2)
        self.assertTrue(1.8 <= result['next_number'] <= 2.2, "Next number should be close to 2.")
        self.assertGreater(result['confidence_score'], 0.9)

    def test_basic_prediction_low_context(self):
        # Standard sequence [0, 1, 1], low context score (should show adjustment/caution)
        sequence = [0, 1, 1]
        result = agentic_next_number(sequence, context_score=0.1)

        # Pure Fibonacci prediction is 2. Low context should pull it down slightly.
        self.assertAlmostEqual(result['predicted_fibonacci'], 2)
        self.assertTrue(1.8 <= result['next_number'] <= 2.2, "Next number should be close to 2.")
        self.assertLess(result['confidence_score'], 0.95)

    def test_longer_sequence_prediction(self):
        # Sequence [1, 1, 2, 3], pure fib is 5
        sequence = [1, 1, 2, 3]
        result = agentic_next_number(sequence, context_score=0.5) # Neutral context

        self.assertAlmostEqual(result['predicted_fibonacci'], 5)
        # With neutral context (0.5), adjustment is 0, so it should be exactly 5.
        self.assertEqual(result['next_number'], 5)
        self.assertAlmostEqual(result['confidence_score'], 0.8)

    def test_invalid_sequence_length(self):
        # Test case for insufficient sequence length
        with self.assertRaisesRegex(ValueError, "Sequence must contain at least two numbers."):
            agentic_next_number([5])

    def test_type_error(self):
        # Test case for incorrect input type
        with self.assertRaises(TypeError):
            agentic_next_number("not a list")

if __name__ == '__main__':
    unittest.main()