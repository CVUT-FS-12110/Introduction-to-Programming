"""Dva způsoby řazení pro měření času (část 8)."""


def bubble_sort(data: list) -> list:
    """Sort using bubble sort (slow for large inputs)."""
    arr = data.copy()
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


def builtin_sort(data: list) -> list:
    """Sort using Python's built-in sorted()."""
    return sorted(data)
