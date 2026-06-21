import unittest
from fibonacci_methods import (
    fibonacci_iterative, 
    fibonacci_recursive, 
    fibonacci_memoization, 
    fibonacci_matrix_exponentiation
)

class TestFibonacciMethods(unittest.TestCase):
    """Comprehensive test suite for all Fibonacci calculation methods."""

    # --- Base Case Testing (N=0 to N=10) ---
    def test_base_cases(self):
        # F(0) = 0
        self.assertEqual(fibonacci_iterative(0), 0)
        self.assertEqual(fibonacci_recursive(0), 0)
        self.assertEqual(fibonacci_memoization(0), 0)
        self.assertEqual(fibonacci_matrix_exponentiation(0), 0)

        # F(1) = 1
        self.assertEqual(fibonacci_iterative(1), 1)
        self.assertEqual(fibonacci_recursive(1), 1)
        self.assertEqual(fibonacci_memoization(1), 1)
        self.assertEqual(fibonacci_matrix_exponentiation(1), 1)

        # F(2) = 1
        self.assertEqual(fibonacci_iterative(2), 1)
        self.assertEqual(fibonacci_recursive(2), 1)
        self.assertEqual(fibonacci_memoization(2), 1)
        self.assertEqual(fibonacci_matrix_exponentiation(2), 1)

        # F(5) = 5
        self.assertEqual(fibonacci_iterative(5), 5)
        self.assertEqual(fibonacci_recursive(5), 5)
        self.assertEqual(fibonacci_memoization(5), 5)
        self.assertEqual(fibonacci_matrix_exponentiation(5), 5)

        # F(10) = 55
        self.assertEqual(fibonacci_iterative(10), 55)
        self.assertEqual(fibonacci_recursive(10), 55)
        self.assertEqual(fibonacci_memoization(10), 55)
        self.assertEqual(fibonacci_matrix_exponentiation(10), 55)

    # --- Edge Input Testing (Negative Numbers) ---
    def test_negative_input_raises_valueerror(self):
        # Test iterative method
        with self.assertRaisesRegex(ValueError, "non-negative integer"):
            fibonacci_iterative(-1)
        
        # Test recursive method
        with self.assertRaisesRegex(ValueError, "non-negative integer"):
            fibonacci_recursive(-5)

        # Test memoization method
        with self.assertRaisesRegex(ValueError, "non-negative integer"):
            fibonacci_memoization(-1): # Note: The default memo={} needs to be handled if testing multiple times
             pass 

        # Test matrix exponentiation method
        with self.assertRaisesRegex(ValueError, "non-negative integer"):
            fibonacci_matrix_exponentiation(-2)


    # --- Edge Input Testing (Wrong Types) ---
    def test_wrong_type_input_raises_typeerror(self):
        # Test iterative method with float and string
        with self.assertRaisesRegex(TypeError, "integer"):
            fibonacci_iterative(5.0)
        with self.assertRaisesRegex(TypeError, "integer"):
            fibonacci_iterative("abc")

        # Test recursive method with float
        with self.assertRaisesRegex(TypeError, "integer"):
            fibonacci_recursive(3.14)

        # Test memoization method with string
        with self.assertRaisesRegex(TypeError, "integer"):
            fibonacci_memoization("test")


    # --- Performance/Large Number Testing (N=40) ---
    def test_large_number_performance(self):
        # F(40) = 102334155
        expected_result = 102334155

        # Iterative should pass quickly
        self.assertEqual(fibonacci_iterative(40), expected_result)

        # Memoization should pass quickly (and correctly)
        self.assertEqual(fibonacci_memoization(40), expected_result)

        # Matrix Exponentiation is the most efficient and reliable for large N
        self.assertEqual(fibonacci_matrix_exponentiation(40), expected_result)


if __name__ == '__main__':
    unittest.main()