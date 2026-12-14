# Group 4 - Program A: create a large array and sum its elements
import time
import statistics
from array import array

SIZES = [10**6, 10**7, 10**8]
RUNS = 5

for n in SIZES:
    print(f"\n=== n = {n:,} ===")
    times = []
    for run in range(1, RUNS + 1):
        start = time.perf_counter()
        data = array("q", range(n))   # create the array
        total = sum(data)             # sum its elements
        t = time.perf_counter() - start
        times.append(t)
        print(f"Run {run}: {t:.4f} s")
        del data
    print(f"Average : {statistics.mean(times):.4f} s")
    print(f"Std dev : {statistics.stdev(times):.4f} s")
