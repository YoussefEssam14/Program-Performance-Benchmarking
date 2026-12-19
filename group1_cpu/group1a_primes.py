# Group 1 - Program A: count prime numbers up to 10^6, 10^7, and 10^8 (single core)
import math
import statistics
import time

SIZES = [10**6, 10**7, 10**8]
RUNS = 5


def count_primes(n):
    if n < 2:
        return 0
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0] = 0
    sieve[1] = 0
    limit = math.isqrt(n)
    for i in range(2, limit + 1):
        if sieve[i]:
            for j in range(i * i, n + 1, i):
                sieve[j] = 0
    return sieve.count(1)


def main():
    for n in SIZES:
        print(f"\n=== n = {n:,} ===", flush=True)
        times = []
        for run in range(1, RUNS + 1):
            start = time.perf_counter()
            primes = count_primes(n)
            t = time.perf_counter() - start
            times.append(t)
            print(f"Run {run}: {t:.4f} s ({primes:,} primes)", flush=True)
        print(f"Average : {statistics.mean(times):.4f} s", flush=True)
        print(f"Std dev : {statistics.stdev(times):.4f} s", flush=True)


if __name__ == "__main__":
    main()
