import sys
from pathlib import Path

# Add parent directory to Python path
sys.path.insert(0, str(Path(__file__).parent.parent))

import time
import random
import matplotlib.pyplot as plt
import seaborn as sns

from algorithms.linear_search import linear_search
from algorithms.binary_search import binary_search
from algorithms.jump_search import jump_search
from algorithms.interpolation_search import interpolation_search
from algorithms.exponential_search import exponential_search

sns.set(style="darkgrid")

def measure_time(func, arr, target):
    start = time.perf_counter()
    func(arr, target)
    end = time.perf_counter()
    return end - start

def run_benchmark():
    sizes = [1000, 5000, 10000, 20000, 50000]
    
    results = {
        "Linear": [],
        "Binary": [],
        "Jump": [],
        "Interpolation": [],
        "Exponential": []
    }

    for n in sizes:
        arr = sorted(random.sample(range(n * 10), n))
        target = arr[random.randint(0, n - 1)]

        results["Linear"].append(measure_time(linear_search, arr, target))
        results["Binary"].append(measure_time(binary_search, arr, target))
        results["Jump"].append(measure_time(jump_search, arr, target))
        results["Interpolation"].append(measure_time(interpolation_search, arr, target))
        results["Exponential"].append(measure_time(exponential_search, arr, target))

    # Generate comparison chart (all algorithms)
    plt.figure(figsize=(10, 6))
    for key in results:
        plt.plot(sizes, results[key], marker='o', label=key)

    plt.xlabel("Input Size (n)")
    plt.ylabel("Execution Time (seconds)")
    plt.title("Search Algorithms Performance Comparison")
    plt.yscale('log')  # Use logarithmic scale to show all algorithms
    plt.legend()
    plt.grid(True, alpha=0.3, which='both')
    plt.tight_layout()
    plt.show()

    # Generate individual charts for each algorithm
    colors = ['blue', 'green', 'red', 'purple', 'orange']
    for i, (key, color) in enumerate(zip(results.keys(), colors)):
        plt.figure(figsize=(8, 5))
        plt.plot(sizes, results[key], marker='o', color=color, linewidth=2)
        plt.xlabel("Input Size (n)")
        plt.ylabel("Execution Time (seconds)")
        plt.title(f"{key} Search - Performance Analysis")
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.show()

if __name__ == "__main__":
    run_benchmark()
