def linear_search(arr, target):
    """
    Linear Search
    Time Complexity:
        Best: O(1)
        Average: O(n)
        Worst: O(n)
    Space Complexity: O(1)
    """
    for i, value in enumerate(arr):
        if value == target:
            return i
    return -1
