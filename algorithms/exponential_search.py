from algorithms.binary_search import binary_search

def exponential_search(arr, target):
    """
    Exponential Search (sorted array)
    Time Complexity:
        Best: O(1)
        Average: O(log n)
        Worst: O(log n)
    Space Complexity: O(1)
    """
    if arr[0] == target:
        return 0

    i = 1
    n = len(arr)

    while i < n and arr[i] <= target:
        i *= 2

    return binary_search(arr[:min(i, n)], target)
