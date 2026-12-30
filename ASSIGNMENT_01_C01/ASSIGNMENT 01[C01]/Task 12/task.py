from common_algorithms import *
print("TASK 12 - DAY-4 DESIGN CHALLENGE")
print("A. Impact: 1,000,000 records and 50,000 searches/hour; daily updates make workload read-heavy.")
print("50,000 x 24 = 1,200,000 searches/day if rate is sustained.")
print("B. Evaluation: linear worst-case O(n); binary O(log n) after sorting; hash expected O(1) after O(n) build.")
print("C. Redesign: maintain persistent registration-number -> record index; apply daily delta batch.")
print("Full build expected Theta(n); daily batch expected Theta(delta_n); lookup expected Theta(1).")
print("D. Defence: one index build/update is reused across many searches; validate with benchmark, memory and correctness tests.")
