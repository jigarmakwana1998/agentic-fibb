# 🧬 Agentic Fibonacci Sequence Library (agentic-fibb)

This repository provides a robust and highly testable implementation of various algorithms for calculating the Fibonacci sequence. It is designed as an experimental playground specifically built to demonstrate best practices in software development, input validation, algorithmic benchmarking, and integration with local LLM agents.

## 🚀 Features
*   **Multiple Implementations:** Includes Iterative, Recursive (with caution), Memoization, and Matrix Exponentiation methods for comprehensive comparison.
*   **Robustness & Validation:** All public functions enforce strict input validation, ensuring the input $N$ is a non-negative integer (`int`). Invalid inputs raise specific exceptions (`TypeError` or `ValueError`).
*   **Testability:** A dedicated unit test suite (`tests/test_fibonacci.py`) covers base cases, edge inputs (negative numbers, wrong types), and performance regression testing for reliability.

## ⚙️ Architecture Overview
The project is structured into isolated, highly testable components:

| Module | Responsibility | Key Functionality | Notes |
| :--- | :--- | :--- | :--- |
| `fibonacci_methods.py` | Core Logic / API | Contains all public Fibonacci calculation functions. **All methods enforce input validation.** | The primary interface for the library. |
| `tests/test_fibonacci.py` | Validation Layer | Comprehensive unit test suite using `unittest`. | Ensures code quality and handles edge cases rigorously. |
| `agentic-fibb/` | Root / Entry Point | Orchestrates testing and demonstration of algorithms. | The main project directory. |

## 🛠️ Getting Started

### Prerequisites
*   Python 3.8+

### Installation
1.  **Clone the repository:**
    ```bash
    git clone <repository_url>
    cd agentic-fibb
    ```
2.  **(Optional) Install Dependencies:** If a `requirements.txt` file exists, run:
    ```bash
    pip install -r requirements.txt
    ```

### Usage Examples (Programmatic Access)
The core logic can be imported and used directly in your Python scripts. **Always wrap calls in `try...except` blocks to handle expected validation errors.**

#### 1. Basic Calculation (Iterative Method Recommended)
```python
from fibonacci_methods import fibonacci_iterative

# Calculate F(10) = 55
result = fibonacci_iterative(10)
print(f"Fib(10): {result}") # Output: 55
```

#### 2. Handling Invalid Input (Robustness Check)
The system is designed to fail gracefully when inputs are incorrect.

**Example: Negative Number Input**
```python
from fibonacci_methods import fibonacci_iterative

try:
    fibonacci_iterative(-1)
except ValueError as e:
    print(f"Caught expected error for negative input: {e}") 
# Output: Caught expected error for negative input: Input must be a non-negative integer.
```

**Example: Wrong Type Input (Float)**
```python
from fibonacci_methods import fibonacci_iterative

try:
    fibonacci_iterative(5.5)
except TypeError as e:
    print(f"Caught expected error for wrong type input: {e}") 
# Output: Caught expected error for wrong type input: Input must be an integer.
```

### Running Tests and Demonstrations
*   **Run Unit Tests:** Always run the unit tests to ensure code quality against all defined edge cases:
    ```bash
    pytest tests/test_fibonacci.py
    ```
*   **Demonstration Run:** Execute `python fibonacci_methods.py` to compare performance and results across all algorithms (Note: Recursive method is limited for large N).

## ⚠️ Input Validation & Error Handling Summary
To maintain maximum robustness, the following rules apply to **all public functions**:
1.  **Type Check:** Input $N$ must be an `int`. Failure raises `TypeError`.
2.  **Value Check:** Input $N$ must be $\ge 0$. Failure raises `ValueError`.

## 🤝 Contributing
We welcome contributions! Please read our [CONTRIBUTING.md] before submitting a Pull Request. Improvements to algorithms, performance optimizations, or new test cases are highly encouraged.

---
*This documentation was updated based on the Feature Specification Document (FSD) and current source code analysis.*