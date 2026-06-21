# Agentic Fibonacci Sequence Experiment Repository

This repository contains various implementations of the Fibonacci sequence calculated using different algorithmic approaches (Iterative, Recursive, Memoization, and Matrix Exponentiation). This project serves as an experiment space for testing local LLM agents, exploring code patterns, and benchmarking algorithm efficiency.

## 🚀 Getting Started

### Prerequisites
Ensure you have Python installed on your system. It is highly recommended to use a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Linux/macOS
.\venv\Scripts\activate   # On Windows
```

### Installation
Install required dependencies (if any):
```bash
pip install -r requirements.txt # Assuming a requirements file exists
```

### Running the Code
The main entry point is `fibonacci_methods.py`. You can run it to compare the performance and results of all algorithms for different inputs:

```bash
python fibonacci_methods.py
```

## 🧪 Testing Components

To ensure code quality, unit tests are crucial. We recommend using `pytest` for testing individual components.

Example test execution (assuming a `tests/` directory):
```bash
pytest tests/test_fibonacci_methods.py
```

## 📊 Benchmarking Algorithms

For rigorous performance analysis, use the dedicated benchmarking function within `fibonacci_methods.py`. This allows you to measure time complexity across different inputs ($N$).

Example benchmark run:
```python
# In a separate script or interactive session:
from fibonacci_methods import benchmark_algorithms
benchmark_algorithms(input_n=50, runs=10)
```

## ⚙️ Agent Workflow Guide

This repository structure encourages agentic development:

1.  **Task Decomposition:** Use the various Fibonacci implementations to define small, testable sub-tasks (e.g., "Implement a memoized Fibonacci calculator for N=50").
2.  **Code Review Simulation:** Agents can review these files for adherence to best practices, complexity reduction, or improved readability.
3.  **Testing Automation:** New agents can be created specifically to generate unit tests covering edge cases (e.g., $N \le 0$, $N=1$).

## 🤝 Contributing

We welcome contributions! If you have a more optimal algorithm, performance improvement, or new test case, please feel free to submit a Pull Request.

---
*Generated and updated by an AI agent.*