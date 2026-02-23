def binary_search(arr, target):
    """
    Binary Search (array must be sorted)
    Time Complexity:
        Best: O(1)
        Average: O(log n)
        Worst: O(log n)
    Space Complexity: O(1)
    """
    left, right = 0, len(arr) - 1

    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1
