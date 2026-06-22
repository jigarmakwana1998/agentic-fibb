# agentic-fibb

This project provides various methods for calculating Fibonacci numbers, optimized for different use cases.

## Features
*   `fibonacci_iterative`: Calculates F(n) using an iterative approach (O(n) time, O(1) space). Recommended for general use.
*   `fibonacci_recursive`: Calculates F(n) using simple recursion (O(2^n) time). **Warning: Very slow for n > 30.**
*   `fibonacci_memoization`: Calculates F(n) using memoization/dynamic programming (O(n) time, O(n) space).
*   `fibonacci_matrix_exponentiation`: Calculates F(n) using matrix exponentiation (O(log n) time, O(1) space). **Recommended for large inputs.**

## Testing
A comprehensive unit test suite has been added in `tests/test_fibonacci.py`. This suite covers:
*   Base cases (N=0, 1, 2).
*   Edge case handling (Negative numbers and incorrect data types) using custom exceptions (`ValueError`, `TypeError`).
*   Performance testing for large inputs (e.g., N=40).

To run tests:
`python -m unittest tests/test_fibonacci.py`