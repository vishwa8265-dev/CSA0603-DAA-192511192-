import sys
import math
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
print("TASK 5 - ASYMPTOTIC ANALYSIS")
print("Linear: O(n), Omega(1), Theta(n) for average/worst scan.")
print("Binary: O(log n), Omega(1), Theta(log n) worst case on sorted data.")
print("Hash: expected O(1), expected Theta(1); pathological worst-case O(n).")
for n in (1_000, 10_000, 100_000, 1_000_000):
    print(f"n={n:,}: linear worst comparisons={n:,}; binary levels~{math.ceil(math.log2(n))}; hash expected probes~constant.")
