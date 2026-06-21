def fibonacci_iterative(n):
    """Calculates the nth Fibonacci number using iteration (most efficient for simple implementation)."""
    # Input Validation Guard Clause
    if not isinstance(n, int):
        raise TypeError("Input must be an integer.")
    if n < 0:
        raise ValueError("Input must be a non-negative integer.")

    if n <= 0:
        return 0
    a, b = 0, 1
    for _ in range(n - 1):
        a, b = b, a + b
    return b

def fibonacci_recursive(n):
    """Calculates the nth Fibonacci number using simple recursion (very slow for large n)."""
    # Input Validation Guard Clause
    if not isinstance(n, int):
        raise TypeError("Input must be an integer.")
    if n < 0:
        raise ValueError("Input must be a non-negative integer.")

    if n <= 0:
        return 0
    if n == 1:
        return 1
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)

def fibonacci_memoization(n, memo={}):
    """Calculates the nth Fibonacci number using recursion with memoization (dynamic programming)."""
    # Input Validation Guard Clause
    if not isinstance(n, int):
        raise TypeError("Input must be an integer.")
    if n < 0:
        raise ValueError("Input must be a non-negative integer.")

    if n in memo:
        return memo[n]
    if n <= 0:
        return 0
    if n == 1:
        return 1
    memo[n] = fibonacci_memoization(n - 1, memo) + fibonacci_memoization(n - 2, memo)
    return memo[n]

def fibonacci_matrix_exponentiation(n):
    """Calculates the nth Fibonacci number using matrix exponentiation (O(log n) time complexity)."""
    # Input Validation Guard Clause
    if not isinstance(n, int):
        raise TypeError("Input must be an integer.")
    if n < 0:
        raise ValueError("Input must be a non-negative integer.")

    if n <= 0:
        return 0
    if n == 1 or n == 2:
        return 1
    
    # Matrix multiplication helper function
    def multiply_matrix(A, B):
        C = [[0, 0], [0, 0]]
        for i in range(2):
            for j in range(2):
                for k in range(2):
                    C[i][j] += A[i][k] * B[k][j]
        return C

    # Matrix power function (calculates M^p)
    def matrix_power(M, p):
        if p == 1:
            return M
        if p % 2 == 0:
            half = matrix_power(M, p // 2)
            return multiply_matrix(half, half)
        else:
            return multiply_matrix(M, matrix_power(M, p - 1))

    # Base transformation matrix for Fibonacci (F(n+1), F(n); F(n), F(n-1))
    T = [[1, 1], [1, 0]]
    result_matrix = matrix_power(T, n - 1)
    
    return result_matrix[0][0]

if __name__ == "__main__":
    # Test cases (Note: These tests should ideally be moved to a dedicated test file)
    test_numbers = [0, 1, 2, 5, 10, 35]
    print("="*40)
    print("Fibonacci Sequence Methods Comparison")
    print("="*40)

    for n in test_numbers:
        try:
            print(f"Calculating Fibonacci({n}):")
            # Iterative
            iter_result = fibonacci_iterative(n)
            print(f"  Iterative: {iter_result}")

            # Recursive (Only for small numbers to avoid timeouts/stack overflow)
            if n <= 8:
                 rec_result = fibonacci_recursive(n)
                 print(f"  Recursive: {rec_result}")
            else:
                 print("  Recursive: Skipped (too slow for N > 8)")

            # Memoization
            memo_result = fibonacci_memoization(n)
            print(f"  Memoization: {memo_result}")

            # Matrix Exponentiation
            matrix_result = fibonacci_matrix_exponentiation(n)
            print(f"  Matrix Exp.: {matrix_result}")
            print("-" * 40)
        except (TypeError, ValueError) as e:
             print(f"Error calculating Fibonacci({n}): {e}")