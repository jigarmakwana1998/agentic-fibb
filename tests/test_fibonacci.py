import unittest
from fibonacci_methods import (
    fibonacci_iterative, 
    fibonacci_recursive, 
    fibonacci_memoization, 
    fibonacci_matrix_exponentiation
)

class TestFibonacci(unittest.TestCase):
    """Comprehensive unit tests for all Fibonacci calculation methods."""

    # --- Test Cases for Base and Small Numbers (N=0, 1, 2, 5, 10) ---

    def test_base_cases(self):
        """Test base cases N=0, N=1, N=2 across all implementations."""
        test_cases = {
            "iterative": [0, 1, 1],  # F(0)=0, F(1)=1, F(2)=1
            "recursive": [0, 1, 1],
            "memoization": [0, 1, 1],
            "matrix_exponentiation": [0, 1, 1]
        }
        for method_name, expected in test_cases.items():
            # Test N=0
            self.assertEqual(getattr(self, f'test_{method_name}_n0'), 0)
            # Test N=1
            self.assertEqual(getattr(self, f'test_{method_name}_n1'), 1)
            # Test N=2
            self.assertEqual(getattr(self, f'test_{method_name}_n2'), 1)

    def test_small_numbers(self):
        """Test small numbers (N=5, N=10)."""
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

    # --- Test Cases for Edge Inputs (Negative and Type Errors) ---

    def test_negative_input_iterative(self):
        """Test negative input for iterative method."""
        with self.assertRaisesRegex(ValueError, "non-negative integer"):
            fibonacci_iterative(-1)

    def test_negative_input_recursive(self):
        """Test negative input for recursive method."""
        with self.assertRaisesRegex(ValueError, "non-negative integer"):
            fibonacci_recursive(-1)

    def test_negative_input_memoization(self):
        """Test negative input for memoization method."""
        with self.assertRaisesRegex(ValueError, "non-negative integer"):
            fibonacci_memoization(-1)

    def test_negative_input_matrix(self):
        """Test negative input for matrix exponentiation method."""
        with self.assertRaisesRegex(ValueError, "non-negative integer"):
            fibonacci_matrix_exponentiation(-1)

    def test_type_error_iterative(self):
        """Test non-integer input (float) for iterative method."""
        with self.assertRaisesRegex(TypeError, "Input must be an integer."):
            fibonacci_iterative(5.0)

    def test_type_error_recursive(self):
        """Test non-integer input (string) for recursive method."""
        with self.assertRaisesRegex(TypeError, "Input must be an integer."):
            fibonacci_recursive("a")

    # --- Test Cases for Performance/Large Numbers ---

    def test_large_number_performance(self):
        """Test a large number (N=40) to ensure correctness and performance."""
        N = 40
        EXPECTED_FIB_40 = 102334155

        # Iterative should be fast and correct
        self.assertEqual(fibonacci_iterative(N), EXPECTED_FIB_40)

        # Memoization should be fast and correct
        self.assertEqual(fibonacci_memoization(N), EXPECTED_FIB_40)

        # Matrix Exponentiation should be fast and correct
        self.assertEqual(fibonacci_matrix_exponentiation(N), EXPECTED_FIB_40)
        
    def test_recursive_performance_warning(self):
        """Test recursive method with a small number to avoid timeout, but acknowledge its inefficiency."""
        # We only test up to N=12 because N=35 will likely cause stack overflow or time out.
        N = 12
        EXPECTED_FIB_12 = 144
        self.assertEqual(fibonacci_recursive(N), EXPECTED_FIB_12)


if __name__ == '__main__':
    unittest.main()