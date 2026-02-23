import sys
from pathlib import Path

# Add parent directory to Python path
sys.path.insert(0, str(Path(__file__).parent.parent))

import time
import matplotlib.pyplot as plt
import numpy as np

from algorithms.linear_search import linear_search
from algorithms.binary_search import binary_search
from algorithms.jump_search import jump_search
from algorithms.interpolation_search import interpolation_search
from algorithms.exponential_search import exponential_search


def measure_time(func, arr, target, iterations=100):
    """Measure average execution time over multiple iterations"""
    times = []
    for _ in range(iterations):
        start = time.perf_counter()
        func(arr, target)
        end = time.perf_counter()
        times.append(end - start)
    return np.mean(times), np.std(times)


def test_linear_search_cases(size=10000):
    """
    Linear Search:
    - Best case: O(1) - Element at first position
      Why: Only 1 comparison needed. Algorithm checks sequentially from the start.
    - Worst case: O(n) - Element at last position or not found
      Why: Must traverse all n elements. Cannot skip or discard parts of the array.
    """
    arr = list(range(size))
    
    print("\n" + "="*60)
    print("LINEAR SEARCH")
    print("="*60)
    print("Why: Reviews elements one by one sequentially")
    
    # Best case: first element
    target_best = arr[0]
    time_best, std_best = measure_time(linear_search, arr, target_best)
    print(f"\n🟢 Best Case - O(1): Element at FIRST position")
    print(f"  Target: {target_best} at index 0")
    print(f"  Time: {time_best*1000:.6f} ms ± {std_best*1000:.6f} ms")
    print(f"  👉 Only 1 comparison and terminates!")
    
    # Worst case: last element
    target_worst = arr[-1]
    time_worst, std_worst = measure_time(linear_search, arr, target_worst)
    print(f"\n🔴 Worst Case - O(n): Element at LAST position")
    print(f"  Target: {target_worst} at index {size-1}")
    print(f"  Time: {time_worst*1000:.6f} ms ± {std_worst*1000:.6f} ms")
    print(f"  👉 Must traverse all {size} elements")
    
    # Not found (also worst case)
    target_not_found = size + 100
    time_not_found, std_not_found = measure_time(linear_search, arr, target_not_found)
    print(f"\n🔴 Worst Case - O(n): Element DOESN'T EXIST")
    print(f"  Target: {target_not_found} (not in array)")
    print(f"  Time: {time_not_found*1000:.6f} ms ± {std_not_found*1000:.6f} ms")
    print(f"  👉 Checked all {size} elements before giving up")
    
    print(f"\n📊 Performance Ratio (Worst/Best): {time_worst/time_best:.2f}x")
    
    return {
        'best': time_best,
        'worst': time_worst,
        'not_found': time_not_found
    }


def test_binary_search_cases(size=10000):
    """
    Binary Search: (Requires SORTED array)
    - Best case: O(1) - Element at middle position
      Why: Calculates mid and finds the value immediately.
    - Worst case: O(log n) - Element at extreme or not found
      Why: Each iteration reduces search space by half → logarithmic behavior.
    """
    arr = list(range(size))
    
    print("\n" + "="*60)
    print("BINARY SEARCH (Requires sorted array)")
    print("="*60)
    print("Why: Divides the array in half repeatedly")
    
    # Best case: middle element (found in first iteration)
    mid_index = size // 2
    target_best = arr[mid_index]
    time_best, std_best = measure_time(binary_search, arr, target_best)
    print(f"\n🟢 Best Case - O(1): Element at MIDDLE position")
    print(f"  Target: {target_best} at index {mid_index}")
    print(f"  Time: {time_best*1000:.6f} ms ± {std_best*1000:.6f} ms")
    print(f"  👉 Only 1 comparison - found at mid!")
    
    # Worst case: element that requires maximum comparisons
    target_worst = arr[0]  # First or last element typically requires more comparisons
    time_worst, std_worst = measure_time(binary_search, arr, target_worst)
    print(f"\n🔴 Worst Case - O(log n): Element at EXTREME (boundary)")
    print(f"  Target: {target_worst} at index 0")
    print(f"  Time: {time_worst*1000:.6f} ms ± {std_worst*1000:.6f} ms")
    print(f"  👉 Divides array repeatedly until found")
    
    # Not found case
    target_not_found = size + 100
    time_not_found, std_not_found = measure_time(binary_search, arr, target_not_found)
    print(f"\n🔴 Worst Case - O(log n): Element DOESN'T EXIST")
    print(f"  Target: {target_not_found} (not in array)")
    print(f"  Time: {time_not_found*1000:.6f} ms ± {std_not_found*1000:.6f} ms")
    print(f"  👉 log₂({size}) ≈ {int(np.log2(size))+1} comparisons")
    
    print(f"\n📊 Performance Ratio (Worst/Best): {time_worst/time_best:.2f}x")
    
    return {
        'best': time_best,
        'worst': time_worst,
        'not_found': time_not_found
    }


def test_jump_search_cases(size=10000):
    """
    Jump Search: (Requires sorted array)
    - Best case: O(1) - Element at first block/jump point
      Why: Found immediately at a jump position.
    - Worst case: O(√n) - Element in last block or not found
      Why: √n jumps to find block + up to √n linear comparisons in block.
      Total: √n + √n = O(√n)
    """
    arr = list(range(size))
    jump_size = int(np.sqrt(size))
    
    print("\n" + "="*60)
    print("JUMP SEARCH")
    print("="*60)
    print(f"Why: Jumps blocks (√n = {jump_size}) then linear search in block")
    print(f"Optimal jump size: √{size} = {jump_size}")
    
    # Best case: element at a jump point
    target_best = arr[jump_size]
    time_best, std_best = measure_time(jump_search, arr, target_best)
    print(f"\n🟢 Best Case - O(1): Element at JUMP POINT")
    print(f"  Target: {target_best} at index {jump_size}")
    print(f"  Time: {time_best*1000:.6f} ms ± {std_best*1000:.6f} ms")
    print(f"  👉 Found immediately at first check!")
    
    # Worst case: element at the end or just before a jump
    target_worst = arr[-1]
    time_worst, std_worst = measure_time(jump_search, arr, target_worst)
    print(f"\n🔴 Worst Case - O(√n): Element in LAST BLOCK")
    print(f"  Target: {target_worst} at index {size-1}")
    print(f"  Time: {time_worst*1000:.6f} ms ± {std_worst*1000:.6f} ms")
    print(f"  👉 Makes ~{size//jump_size} jumps + linear search in final block")
    
    # Not found case
    target_not_found = size + 100
    time_not_found, std_not_found = measure_time(jump_search, arr, target_not_found)
    print(f"\n🔴 Worst Case - O(√n): Element DOESN'T EXIST")
    print(f"  Target: {target_not_found} (not in array)")
    print(f"  Time: {time_not_found*1000:.6f} ms ± {std_not_found*1000:.6f} ms")
    print(f"  👉 All jumps + complete check of last block")
    
    print(f"\n📊 Performance Ratio (Worst/Best): {time_worst/time_best:.2f}x")
    
    return {
        'best': time_best,
        'worst': time_worst,
        'not_found': time_not_found
    }


def test_interpolation_search_cases(size=10000):
    """
    Interpolation Search: (Requires sorted and UNIFORMLY distributed array)
    - Best case: O(1) - Formula calculates exact position on first try
      Why: Position estimation is perfect for the target value.
    - Average case: O(log log n) - On uniform data
      Why: Estimates position using value distribution, not just dividing by half.
    - Worst case: O(n) - NON-uniform distribution
      Why: Formula fails, reduces search space very little → almost linear behavior.
    """
    # Uniform distribution
    arr_uniform = list(range(size))
    
    # Non-uniform distribution (exponential growth)
    arr_nonuniform = [i**2 for i in range(int(np.sqrt(size)))]
    
    print("\n" + "="*60)
    print("INTERPOLATION SEARCH")
    print("="*60)
    print("Why: Estimates position using value distribution")
    print("⚠️  Depends on UNIFORM distribution!")
    
    # Best case: uniform distribution, middle element
    target_best = arr_uniform[size // 2]
    time_best, std_best = measure_time(interpolation_search, arr_uniform, target_best)
    print(f"\n🟢 Best Case - O(1): Perfect interpolation estimate")
    print(f"  Target: {target_best} at index {size // 2}")
    print(f"  Array: UNIFORM [0, 1, 2, ..., {size-1}]")
    print(f"  Time: {time_best*1000:.6f} ms ± {std_best*1000:.6f} ms")
    print(f"  👉 pos formula points directly to correct index!")
    
    # Average case on uniform data
    print(f"\n🟡 Average Case - O(log log n): On uniform data")
    print(f"  Extremely fast due to smart position estimation!")
    
    # Worst case: non-uniform distribution
    target_worst = arr_nonuniform[len(arr_nonuniform) // 2]
    time_worst, std_worst = measure_time(interpolation_search, arr_nonuniform, target_worst)
    print(f"\n🔴 Worst Case - O(n): NON-UNIFORM distribution")
    print(f"  Target: {target_worst}")
    print(f"  Array: NON-UNIFORM [1, 4, 9, 16, ..., {arr_nonuniform[-1]}]")
    print(f"  Time: {time_worst*1000:.6f} ms ± {std_worst*1000:.6f} ms")
    print(f"  👉 Formula fails, degrades to almost linear search!")
    
    # Not found case
    target_not_found = size + 100
    time_not_found, std_not_found = measure_time(interpolation_search, arr_uniform, target_not_found)
    print(f"\n🔴 Element DOESN'T EXIST (uniform data):")
    print(f"  Target: {target_not_found} (not in array)")
    print(f"  Time: {time_not_found*1000:.6f} ms ± {std_not_found*1000:.6f} ms")
    
    print(f"\n📊 Performance Ratio (NonUniform/Best): {time_worst/time_best:.2f}x")
    
    return {
        'best': time_best,
        'worst': time_worst,
        'not_found': time_not_found
    }


def test_exponential_search_cases(size=10000):
    """
    Exponential Search: (Requires sorted array)
    - Best case: O(1) - Element is the first one (arr[0])
      Why: Immediate check before starting exponential jumps.
    - Worst case: O(log n) - Element far away or doesn't exist
      Why: Duplicates indices (1,2,4,8,16...) → O(log n) + Binary Search → O(log n)
      Total: O(log n)
    """
    arr = list(range(size))
    
    print("\n" + "="*60)
    print("EXPONENTIAL SEARCH")
    print("="*60)
    print("Why: Expands range exponentially (1,2,4,8...) + binary search")
    
    # Best case: first element
    target_best = arr[0]
    time_best, std_best = measure_time(exponential_search, arr, target_best)
    print(f"\n🟢 Best Case - O(1): Element at arr[0]")
    print(f"  Target: {target_best} at index 0")
    print(f"  Time: {time_best*1000:.6f} ms ± {std_best*1000:.6f} ms")
    print(f"  👉 Immediate check: if arr[0] == target → return 0")
    
    # Worst case: last element
    target_worst = arr[-1]
    time_worst, std_worst = measure_time(exponential_search, arr, target_worst)
    print(f"\n🔴 Worst Case - O(log n): Element FAR from beginning")
    print(f"  Target: {target_worst} at index {size-1}")
    print(f"  Time: {time_worst*1000:.6f} ms ± {std_worst*1000:.6f} ms")
    print(f"  👉 Exponential jumps (1→2→4→8...) + binary search in range")
    print(f"  👉 log₂({size}) ≈ {int(np.log2(size))+1} operations total")
    
    # Not found case
    target_not_found = size + 100
    time_not_found, std_not_found = measure_time(exponential_search, arr, target_not_found)
    print(f"\n🔴 Worst Case - O(log n): Element DOESN'T EXIST")
    print(f"  Target: {target_not_found} (not in array)")
    print(f"  Time: {time_not_found*1000:.6f} ms ± {std_not_found*1000:.6f} ms")
    print(f"  👉 Full exponential expansion + failed binary search")
    
    print(f"\n📊 Performance Ratio (Worst/Best): {time_worst/time_best:.2f}x")
    
    return {
        'best': time_best,
        'worst': time_worst,
        'not_found': time_not_found
    }


def plot_comparison(results):
    """Plot comparison of best and worst cases for all algorithms"""
    algorithms = list(results.keys())
    best_times = [results[alg]['best'] * 1000 for alg in algorithms]
    worst_times = [results[alg]['worst'] * 1000 for alg in algorithms]
    
    x = np.arange(len(algorithms))
    width = 0.35
    
    fig, ax = plt.subplots(figsize=(12, 6))
    bars1 = ax.bar(x - width/2, best_times, width, label='Best Case', color='green', alpha=0.7)
    bars2 = ax.bar(x + width/2, worst_times, width, label='Worst Case', color='red', alpha=0.7)
    
    ax.set_xlabel('Algorithm')
    ax.set_ylabel('Time (ms)')
    ax.set_title('Best vs Worst Case Performance Comparison (Array size: 10,000)')
    ax.set_xticks(x)
    ax.set_xticklabels(algorithms)
    ax.legend()
    ax.grid(True, alpha=0.3, axis='y')
    
    # Add value labels on bars
    for bars in [bars1, bars2]:
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{height:.4f}',
                   ha='center', va='bottom', fontsize=8)
    
    plt.tight_layout()
    plt.show()
    
    # Plot ratios
    ratios = [worst_times[i] / best_times[i] for i in range(len(algorithms))]
    
    fig, ax = plt.subplots(figsize=(10, 6))
    bars = ax.bar(algorithms, ratios, color='purple', alpha=0.7)
    ax.set_xlabel('Algorithm')
    ax.set_ylabel('Ratio (Worst/Best)')
    ax.set_title('Performance Ratio: Worst Case / Best Case')
    ax.grid(True, alpha=0.3, axis='y')
    
    # Add value labels
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
               f'{height:.2f}x',
               ha='center', va='bottom', fontsize=10, fontweight='bold')
    
    plt.tight_layout()
    plt.show()


def plot_scaling_analysis():
    """
    Plot individual charts for each algorithm showing how best and worst cases scale
    with input size
    """
    sizes = [1000, 5000, 10000, 20000, 50000]
    iterations = 50  # Fewer iterations for larger sizes
    
    print("\n" + "="*60)
    print("SCALING ANALYSIS: Best vs Worst Case")
    print(f"Testing sizes: {sizes}")
    print(f"Iterations per test: {iterations}")
    print("="*60)
    
    # Linear Search
    print("\nTesting Linear Search...")
    linear_best = []
    linear_worst = []
    
    for size in sizes:
        arr = list(range(size))
        # Best: first element
        time_best, _ = measure_time(linear_search, arr, arr[0], iterations)
        # Worst: last element
        time_worst, _ = measure_time(linear_search, arr, arr[-1], iterations)
        linear_best.append(time_best * 1000)
        linear_worst.append(time_worst * 1000)
    
    plt.figure(figsize=(10, 6))
    plt.plot(sizes, linear_best, marker='o', linewidth=2, color='green', label='Best Case (first element)')
    plt.plot(sizes, linear_worst, marker='s', linewidth=2, color='red', label='Worst Case (last element)')
    plt.xlabel('Input Size (n)')
    plt.ylabel('Time (ms)')
    plt.title('Linear Search: Best vs Worst Case Scaling')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()
    
    # Binary Search
    print("Testing Binary Search...")
    binary_best = []
    binary_worst = []
    
    for size in sizes:
        arr = list(range(size))
        # Best: middle element
        time_best, _ = measure_time(binary_search, arr, arr[size // 2], iterations)
        # Worst: element requiring max comparisons
        time_worst, _ = measure_time(binary_search, arr, arr[0], iterations)
        binary_best.append(time_best * 1000)
        binary_worst.append(time_worst * 1000)
    
    plt.figure(figsize=(10, 6))
    plt.plot(sizes, binary_best, marker='o', linewidth=2, color='green', label='Best Case (middle element)')
    plt.plot(sizes, binary_worst, marker='s', linewidth=2, color='red', label='Worst Case (max iterations)')
    plt.xlabel('Input Size (n)')
    plt.ylabel('Time (ms)')
    plt.title('Binary Search: Best vs Worst Case Scaling')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()
    
    # Jump Search
    print("Testing Jump Search...")
    jump_best = []
    jump_worst = []
    
    for size in sizes:
        arr = list(range(size))
        jump_size = int(np.sqrt(size))
        # Best: element at jump point
        time_best, _ = measure_time(jump_search, arr, arr[jump_size] if jump_size < size else arr[0], iterations)
        # Worst: last element
        time_worst, _ = measure_time(jump_search, arr, arr[-1], iterations)
        jump_best.append(time_best * 1000)
        jump_worst.append(time_worst * 1000)
    
    plt.figure(figsize=(10, 6))
    plt.plot(sizes, jump_best, marker='o', linewidth=2, color='green', label='Best Case (at jump point)')
    plt.plot(sizes, jump_worst, marker='s', linewidth=2, color='red', label='Worst Case (last element)')
    plt.xlabel('Input Size (n)')
    plt.ylabel('Time (ms)')
    plt.title('Jump Search: Best vs Worst Case Scaling')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()
    
    # Interpolation Search
    print("Testing Interpolation Search...")
    interp_best = []
    interp_worst = []
    
    for size in sizes:
        arr_uniform = list(range(size))
        # Best: uniform distribution, middle element
        time_best, _ = measure_time(interpolation_search, arr_uniform, arr_uniform[size // 2], iterations)
        # Worst: uniform distribution, not found
        time_worst, _ = measure_time(interpolation_search, arr_uniform, size + 100, iterations)
        interp_best.append(time_best * 1000)
        interp_worst.append(time_worst * 1000)
    
    plt.figure(figsize=(10, 6))
    plt.plot(sizes, interp_best, marker='o', linewidth=2, color='green', label='Best Case (middle, uniform)')
    plt.plot(sizes, interp_worst, marker='s', linewidth=2, color='red', label='Worst Case (not found)')
    plt.xlabel('Input Size (n)')
    plt.ylabel('Time (ms)')
    plt.title('Interpolation Search: Best vs Worst Case Scaling')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()
    
    # Exponential Search
    print("Testing Exponential Search...")
    exp_best = []
    exp_worst = []
    
    for size in sizes:
        arr = list(range(size))
        # Best: first element
        time_best, _ = measure_time(exponential_search, arr, arr[0], iterations)
        # Worst: last element
        time_worst, _ = measure_time(exponential_search, arr, arr[-1], iterations)
        exp_best.append(time_best * 1000)
        exp_worst.append(time_worst * 1000)
    
    plt.figure(figsize=(10, 6))
    plt.plot(sizes, exp_best, marker='o', linewidth=2, color='green', label='Best Case (first element)')
    plt.plot(sizes, exp_worst, marker='s', linewidth=2, color='red', label='Worst Case (last element)')
    plt.xlabel('Input Size (n)')
    plt.ylabel('Time (ms)')
    plt.title('Exponential Search: Best vs Worst Case Scaling')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()
    
    print("\n✓ Scaling analysis complete!")



def main():
    print("="*60)
    print("EXPERIMENTAL ANALYSIS: BEST AND WORST CASES")
    print("Array Size: 10,000 elements")
    print("Iterations per test: 100")
    print("="*60)
    
    results = {}
    
    results['Linear'] = test_linear_search_cases()
    results['Binary'] = test_binary_search_cases()
    results['Jump'] = test_jump_search_cases()
    results['Interpolation'] = test_interpolation_search_cases()
    results['Exponential'] = test_exponential_search_cases()
    
    print("\n" + "="*60)
    print("SUMMARY")
    print("="*60)
    
    for alg, times in results.items():
        ratio = times['worst'] / times['best']
        print(f"\n{alg} Search:")
        print(f"  Best Case:  {times['best']*1000:.6f} ms")
        print(f"  Worst Case: {times['worst']*1000:.6f} ms")
        print(f"  Ratio:      {ratio:.2f}x")
    
    # Generate comparative plots
    plot_comparison(results)
    
    # Generate individual scaling analysis plots (Best vs Worst case per algorithm)
    plot_scaling_analysis()


if __name__ == "__main__":
    main()
