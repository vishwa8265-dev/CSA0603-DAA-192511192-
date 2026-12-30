import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
print("TASK 3 - MATHEMATICAL DERIVATION")
print("Linear: C(n)=k if target at 1-based position k; absent => n.")
print("  Best C(n)=1; worst C(n)=n; average successful C(n)=(n+1)/2.")
print("  Therefore search T(n)=Theta(n) average/worst; Theta(1) best.")
print("Binary: T(n)=T(floor(n/2))+c, T(1)=c.")
print("  After j levels n/2^j <= 1 => j >= log2(n), so T(n)=Theta(log n).")
print("  If unsorted, sorting Theta(n log n) + one query Theta(log n) = Theta(n log n).")
print("Hash: n expected O(1) insertions => build Theta(n); query expected Theta(1).")
print("  q queries after build: expected Theta(n+q); memory O(n).")
