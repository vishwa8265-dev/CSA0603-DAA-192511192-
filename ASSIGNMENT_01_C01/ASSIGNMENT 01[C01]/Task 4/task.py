import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
print("TASK 4 - CASE ANALYSIS")
print("Linear: best target first = 1 comparison; average successful = (n+1)/2; worst absent/last = n.")
print("Binary: best target at middle = 1 comparison; average and worst = Theta(log n).")
print("Hash: best/expected lookup = Theta(1); worst collision-heavy lookup = O(n).")
print("The cases differ because linear scan position varies, binary halves interval, and hashing depends on collisions.")
