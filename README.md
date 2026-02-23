# Search Algorithm Analysis

This project contains implementations and performance analysis of various search algorithms.

## Algorithms Implemented

- Linear Search
- Binary Search
- Jump Search
- Interpolation Search
- Exponential Search

## Installation

### 1. Create a virtual environment

```powershell
python -m venv venv
```

### 2. Activate the virtual environment

```powershell
venv\Scripts\Activate
```

### 3. Install dependencies

```powershell
pip install -r requirements.txt
```

## Usage

### Explore the interactive analysis (Recommended)

Open the Jupyter notebook for a comprehensive analysis with explanations:

```powershell
jupyter notebook notebooks/analysis.ipynb
```

Or use JupyterLab:

```powershell
jupyter lab notebooks/analysis.ipynb
```

The notebook includes:
- Detailed explanation of each algorithm
- Complexity analysis (best, average, worst cases)
- Visual demonstrations
- Interactive experiments
- Comparative analysis with charts

### Run general performance benchmarks

```powershell
python benchmarks/benchmark_search.py
```

This generates comparison charts for all algorithms across different input sizes.

### Run best/worst case analysis

```powershell
python benchmarks/worst_best_cases.py
```

This experimentally tests the best and worst case scenarios for each algorithm and generates:
- Detailed time measurements for each case
- Comparison charts showing best vs worst cases
- Performance ratio analysis

### Run unit tests

```powershell
python -m unittest tests/test_search_algorithms.py
```

Run with verbose output to see all individual tests:

```powershell
python -m unittest tests/test_search_algorithms.py -v
```

## Project Structure

```
search-algorithm-analysis/
├── algorithms/          # Search algorithm implementations
│   ├── binary_search.py
│   ├── exponential_search.py
│   ├── interpolation_search.py
│   ├── jump_search.py
│   ├── linear_search.py
│   └── __init__.py
├── benchmarks/          # Performance benchmarking scripts
│   ├── benchmark_search.py      # General performance comparison
│   └── worst_best_cases.py      # Best/worst case analysis
├── notebooks/           # Jupyter notebooks for analysis
│   └── analysis.ipynb
├── tests/               # Unit tests (50+ test cases)
│   └── test_search_algorithms.py
├── main.py
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.7+
- matplotlib
- seaborn
- numpy
- pandas
