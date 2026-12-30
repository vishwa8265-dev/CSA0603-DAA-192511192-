import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
print("TASK 2 - BASIC OPERATIONS")
rows = [
("Linear search", "A[i] == target", "Inside the loop; up to n comparisons."),
("Recursive binary search", "A[mid] == target and ordering comparison", "One middle comparison per recursive level; interval halves."),
("Hash search", "Hash/key lookup and collision equality checks", "Bucket access; expected constant work with good distribution.")
]
for name, op, why in rows:
    print(f"{name}: {op}\n  Why: {why}")
