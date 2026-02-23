def interpolation_search(arr, target):
    """
    Interpolation Search (sorted & uniformly distributed)
    Time Complexity:
        Best: O(1)
        Average: O(log log n)
        Worst: O(n)
    Space Complexity: O(1)
    """
    low, high = 0, len(arr) - 1

    while low <= high and arr[low] <= target <= arr[high]:
        if arr[high] == arr[low]:
            if arr[low] == target:
                return low
            return -1

        pos = low + int(
            (float(high - low) / (arr[high] - arr[low])) * (target - arr[low])
        )

        if arr[pos] == target:
            return pos
        elif arr[pos] < target:
            low = pos + 1
        else:
            high = pos - 1

    return -1
