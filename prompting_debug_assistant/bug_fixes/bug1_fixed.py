#!/usr/bin/env python3
"""Binary search: return the index of target in a sorted list, or -1."""
import bisect


def binary_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1


def binary_search_bisect(arr, target):
    """Alternative fix: delegate to the standard library."""
    i = bisect.bisect_left(arr, target)
    return i if i < len(arr) and arr[i] == target else -1


if __name__ == "__main__":
    data = [1, 3, 5, 7, 9, 11]
    cases = [(data, 7, 3), (data, 11, 5), (data, 1, 0), ([4], 4, 0),
             (data, 2, -1), (data, 12, -1), ([], 5, -1)]
    for fn in (binary_search, binary_search_bisect):
        for arr, target, expected in cases:
            got = fn(arr, target)
            assert got == expected, (fn.__name__, arr, target, got)
            print(f"{fn.__name__}({arr}, {target}) -> {got} OK")
