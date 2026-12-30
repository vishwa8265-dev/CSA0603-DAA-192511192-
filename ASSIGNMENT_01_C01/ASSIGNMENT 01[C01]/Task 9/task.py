from common_algorithms import *
import time, statistics
print("TASK 9 - EXPERIMENTAL PERFORMANCE")
print("n,linear_absent_ms,binary_absent_ms,hash_build_ms,hash_lookup_ms")
for n in (1_000, 10_000, 100_000, 1_000_000):
    data = list(range(n))
    target = -1
    def measure(fn, reps=3):
        vals=[]
        for _ in range(reps):
            t=time.perf_counter(); fn(); vals.append((time.perf_counter()-t)*1000)
        return statistics.median(vals)
    hbuild = measure(lambda: build_hash_index(data), 2)
    h = build_hash_index(data)
    l = measure(lambda: linear_search(data, target))
    b = measure(lambda: binary_search_recursive(data, target))
    q = measure(lambda: hash_search(h, target), 100)
    print(f"{n},{l:.3f},{b:.3f},{hbuild:.3f},{q:.6f}")
print("Note: timings are environment-dependent; rerun on the submission computer.")
