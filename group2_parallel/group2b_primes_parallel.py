# Group 2 - Program B: count prime numbers up to 10^8 in parallel (1, 2, 4, 8 workers)
# Uses multiprocessing (ProcessPoolExecutor) instead of threads to bypass Python's GIL
# and achieve true multi-core speedup on CPU-bound work.
from concurrent.futures import ProcessPoolExecutor
import math
import os
import statistics
import time

N = 10**8
EXPECTED_PRIMES = 5_761_455
WORKER_COUNTS = [1, 2, 4, 8]
RUNS = 5
SEGMENT_SIZE = 1_000_000  # Fixed 1 MB sub-segment so cache behavior stays constant across worker counts


def _warmup(_):
    return 0


def compute_base_primes(limit):
    """Return all prime numbers <= limit using a single-core Sieve of Eratosthenes."""
    if limit < 2:
        return []
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0] = 0
    sieve[1] = 0
    for i in range(2, math.isqrt(limit) + 1):
        if sieve[i]:
            for j in range(i * i, limit + 1, i):
                sieve[j] = 0
    return [i for i in range(2, limit + 1) if sieve[i]]


def count_primes_in_range(args):
    """Count prime numbers in [range_low, range_high) using fixed-size cache-friendly segments."""
    range_low, range_high, base_primes, segment_size = args
    total = 0
    for seg_low in range(range_low, range_high, segment_size):
        seg_high = min(seg_low + segment_size, range_high)
        length = seg_high - seg_low
        seg = bytearray(b"\x01") * length

        for p in base_primes:
            p_sq = p * p
            if p_sq >= seg_high:
                break
            if p_sq >= seg_low:
                first = p_sq
            else:
                rem = seg_low % p
                first = seg_low if rem == 0 else seg_low + (p - rem)
            for multiple in range(first, seg_high, p):
                seg[multiple - seg_low] = 0

        total += seg.count(1)
    return total


def partition_range(low, high, num_parts):
    """Split [low, high) into num_parts contiguous, balanced sub-ranges."""
    total = high - low
    base_size, remainder = divmod(total, num_parts)
    ranges = []
    cur = low
    for i in range(num_parts):
        size = base_size + (1 if i < remainder else 0)
        if size > 0:
            ranges.append((cur, cur + size))
            cur += size
    return ranges


def count_primes_parallel(n, workers, executor=None):
    """Count primes up to n (inclusive) using the given number of worker processes."""
    if n < 2:
        return 0
    base_primes = compute_base_primes(math.isqrt(n))
    ranges = partition_range(2, n + 1, workers)
    tasks = [(low, high, base_primes, SEGMENT_SIZE) for low, high in ranges]

    if workers == 1 or executor is None:
        return sum(count_primes_in_range(task) for task in tasks)
    return sum(executor.map(count_primes_in_range, tasks))


def run_for_workers(workers):
    print(f"\n=== workers = {workers} (n = {N:,}) ===", flush=True)
    times = []

    if workers == 1:
        for run in range(1, RUNS + 1):
            start = time.perf_counter()
            primes = count_primes_parallel(N, workers)
            t = time.perf_counter() - start
            if primes != EXPECTED_PRIMES:
                raise RuntimeError(f"Expected {EXPECTED_PRIMES:,} primes, got {primes:,}")
            times.append(t)
            print(f"Run {run}: {t:.4f} s ({primes:,} primes)", flush=True)
    else:
        with ProcessPoolExecutor(max_workers=workers) as executor:
            # Spawn and warm up worker processes before timing the runs
            list(executor.map(_warmup, range(workers)))
            for run in range(1, RUNS + 1):
                start = time.perf_counter()
                primes = count_primes_parallel(N, workers, executor)
                t = time.perf_counter() - start
                if primes != EXPECTED_PRIMES:
                    raise RuntimeError(f"Expected {EXPECTED_PRIMES:,} primes, got {primes:,}")
                times.append(t)
                print(f"Run {run}: {t:.4f} s ({primes:,} primes)", flush=True)

    avg = statistics.mean(times)
    std = statistics.stdev(times)
    print(f"Average : {avg:.4f} s", flush=True)
    print(f"Std dev : {std:.4f} s", flush=True)
    return avg, std


def main():
    logical_cpus = os.cpu_count()
    print(
        f"Group 2b - Parallel Prime Counting | n = {N:,} | "
        f"segment = {SEGMENT_SIZE:,} | logical CPUs = {logical_cpus}",
        flush=True,
    )

    results = []
    for workers in WORKER_COUNTS:
        avg, std = run_for_workers(workers)
        results.append((workers, avg, std))

    t1 = results[0][1]
    print(f"\n=== Summary (n = {N:,}) ===", flush=True)
    print("Workers | Average (s) | Std dev (s) | Speedup (T1/Tn) | Efficiency", flush=True)
    for workers, avg, std in results:
        speedup = t1 / avg
        efficiency = (speedup / workers) * 100.0
        print(
            f"{workers:7d} | {avg:11.4f} | {std:11.4f} | {speedup:14.2f}x | {efficiency:9.1f}%",
            flush=True,
        )


if __name__ == "__main__":
    main()
