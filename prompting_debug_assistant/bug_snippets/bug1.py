#!/usr/bin/env python3
"""Binary search: return the index of target in a sorted list, or -1."""


def binary_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low < high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1


if __name__ == "__main__":
    data = [1, 3, 5, 7, 9, 11]
    print(binary_search(data, 7))    # expected 3
    print(binary_search(data, 11))   # expected 5
    print(binary_search([4], 4))     # expected 0
    print(binary_search(data, 2))    # expected -1
