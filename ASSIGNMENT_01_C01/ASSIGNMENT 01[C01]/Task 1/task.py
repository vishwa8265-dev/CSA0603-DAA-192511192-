import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common_algorithms import *
records = [192524100, 192524363, 192524500]
target = 192524363
print("TASK 1 - ALGORITHM DESIGN")
print("1) Iterative linear search: scan each record until target is found.")
print("2) Recursive binary search: repeatedly halve a SORTED list.")
print("3) Hash-table indexing: build key -> position map, then lookup.")
print("Linear result:", linear_search(records, target))
print("Binary result:", binary_search_recursive(sorted(records), target))
print("Hash result:", hash_search(build_hash_index(records), target))
print("Preprocessing: linear none; binary sorting O(n log n); hash build expected O(n).")
