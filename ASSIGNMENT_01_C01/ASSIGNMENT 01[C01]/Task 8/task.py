from common_algorithms import *
print("TASK 8 - IMPLEMENTATION AND CORRECTNESS TESTS")
for n in (1_000, 10_000, 100_000, 1_000_000):
    data = list(range(n))
    target = n - 1
    assert linear_search(data, target) == n - 1
    assert binary_search_recursive(data, target) == n - 1
    assert hash_search(build_hash_index(data), target) == n - 1
    assert linear_search(data, -1) == -1
    assert binary_search_recursive(data, -1) == -1
    assert hash_search(build_hash_index(data), -1) == -1
    print(f"n={n:,}: present target PASS; absent target PASS; all 3 algorithms PASS")
