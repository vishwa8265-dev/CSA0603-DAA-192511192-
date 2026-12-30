"""Shared search algorithms used by the 12 task folders."""
def linear_search(records, target):
    for i, value in enumerate(records):
        if value == target:
            return i
    return -1

def binary_search_recursive(records, target, low=0, high=None):
    if high is None:
        high = len(records) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if records[mid] == target:
        return mid
    if target < records[mid]:
        return binary_search_recursive(records, target, low, mid - 1)
    return binary_search_recursive(records, target, mid + 1, high)

def build_hash_index(records):
    return {value: i for i, value in enumerate(records)}

def hash_search(index, target):
    return index.get(target, -1)
