import unittest
from fibonacci_methods import (
    fibonacci_iterative, 
    fibonacci_recursive, 
    fibonacci_memoization, 
    fibonacci_matrix_exponentiation
)

class TestFibonacciMethods(unittest.TestCase):

    # --- Base Case Testing (N=0, N=1, N=2) ---

    def test_base_cases_iterative(self):
        self.assertEqual(fibonacci_iterative(0), 0)
        self.assertEqual(fibonacci_iterative(1), 1)
        self.assertEqual(fibonacci_iterative(2), 1)

    def test_base_cases_recursive(self):
        self.assertEqual(fibonacci_recursive(0), 0)
        self.assertEqual(fibonacci_recursive(1), 1)
        self.assertEqual(fibonacci_recursive(2), 1)

    def test_base_cases_memoization(self):
        # Note: Memoization uses a default dict, so we pass an empty one for clean testing
        self.assertEqual(fibonacci_memoization(0), 0)
        self.assertEqual(fibonacci_memoization(1), 1)
        self.assertEqual(fibonacci_memoization(2), 1)

    def test_base_cases_matrix(self):
        self.assertEqual(fibonacci_matrix_exponentiation(0), 0)
        self.assertEqual(fibonacci_matrix_exponentiation(1), 1)
        self.assertEqual(fibonacci_matrix_exponentiation(2), 1)

    # --- Standard Functionality Testing (N=5, N=10) ---

    def test_standard_cases(self):
        n = 5 # F(5) = 5
        self.assertEqual(fibonacci_iterative(n), 5)
        self.assertEqual(fibonacci_recursive(n), 5)
        self.assertEqual(fibonacci_memoization(n), 5)
        self.assertEqual(fibonacci_matrix_exponentiation(n), 5)

    def test_larger_standard_case(self):
        n = 10 # F(10) = 55
        self.assertEqual(fibonacci_iterative(n), 55)
        # Recursive is slow, but should pass for N=10
        self.assertEqual(fibonacci_recursive(n), 55)
        self.assertEqual(fibonacci_memoization(n), 55)
        self.assertEqual(fibonacci_matrix_exponentiation(n), 55)

    # --- Edge Input Testing (Negative and Type Errors) ---

    def test_negative_input_iterative(self):
        with self.assertRaisesRegex(ValueError, "non-negative integer"):
            fibonacci_iterative(-1)

    def test_negative_input_recursive(self):
        with self.assertRaisesRegex(ValueError, "non-negative integer"):
            fibonacci_recursive(-1)

    def test_negative_input_memoization(self):
        with self.assertRaisesRegex(ValueError, "non-negative integer"):
            fibonacci_memoization(-1)

    def test_negative_input_matrix(self):
        with self.assertRaisesRegex(ValueError, "non-negative integer"):
            fibonacci_matrix_exponentiation(-1)

    def test_float_input_iterative(self):
        with self.assertRaisesRegex(TypeError, "integer"):
            fibonacci_iterative(5.0)

    def test_string_input_memoization(self):
        with self.assertRaisesRegex(TypeError, "integer"):
            fibonacci_memoization("a")

    # --- Performance Regression Testing (N=40) ---
    
    def test_performance_large_n(self):
        n = 40 # F(40) = 102334155
        expected = 102334155

        # Iterative (Should be fast and correct)
        self.assertEqual(fibonacci_iterative(n), expected)

        # Memoization (Should be fast and correct)
        self.assertEqual(fibonacci_memoization(n), expected)

        # Matrix Exponentiation (Most efficient, should be correct)
        self.assertEqual(fibonacci_matrix_exponentiation(n), expected)

if __name__ == '__main__':
    unittest.main()