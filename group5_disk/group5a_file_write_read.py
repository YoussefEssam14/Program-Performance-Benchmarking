# Group 5 - Program A: write and then read a large text file (10 MB, 100 MB, 1 GB)
import os
import random
import statistics
import string
import tempfile
import time

SIZES_MB = [10, 100, 1024]  # 10 MB, 100 MB, 1 GB (in MiB)
RUNS = 5
CHUNK_BYTES = 1024 * 1024   # 1 MiB
LINE_LENGTH = 64            # 63 printable ASCII chars + '\n'
PRNG_SEED = 20261212        # Fixed seed so every device writes/reads identical text


def format_size(size_mb):
    return f"{size_mb // 1024} GB" if size_mb >= 1024 and size_mb % 1024 == 0 else f"{size_mb} MB"


def build_text_block():
    """Build a deterministic 1 MiB ASCII text block (16,384 lines x 64 bytes)."""
    rng = random.Random(PRNG_SEED)
    alphabet = string.ascii_letters + string.digits + " ,.;:-_=+()[]{}<>/|@#$"
    num_lines = CHUNK_BYTES // LINE_LENGTH
    payload_len = LINE_LENGTH - 1
    block = "".join(
        "".join(rng.choices(alphabet, k=payload_len)) + "\n"
        for _ in range(num_lines)
    )
    assert len(block) == CHUNK_BYTES
    return block


def write_and_read(filepath, size_mb, block):
    expected_bytes = size_mb * CHUNK_BYTES
    try:
        # Write phase (flush + fsync to commit data to physical storage)
        t0 = time.perf_counter()
        with open(filepath, "w", encoding="utf-8", newline="\n", buffering=CHUNK_BYTES) as f:
            for _ in range(size_mb):
                f.write(block)
            f.flush()
            os.fsync(f.fileno())
        write_t = time.perf_counter() - t0

        if os.path.getsize(filepath) != expected_bytes:
            raise RuntimeError("Written file size mismatch")

        # Read phase (sequential 1 MiB UTF-8 chunks)
        chars_read = 0
        t1 = time.perf_counter()
        with open(filepath, "r", encoding="utf-8", newline="\n", buffering=CHUNK_BYTES) as f:
            while True:
                chunk = f.read(CHUNK_BYTES)
                if not chunk:
                    break
                chars_read += len(chunk)
        read_t = time.perf_counter() - t1

        if chars_read != expected_bytes:
            raise RuntimeError("Read character count mismatch")

        return write_t, read_t, write_t + read_t
    finally:
        if os.path.exists(filepath):
            try:
                os.remove(filepath)
            except OSError:
                pass


def main():
    block = build_text_block()
    # Use OS local temp folder (outside repo / OneDrive sync folders)
    filepath = os.path.join(tempfile.gettempdir(), f"group5a_benchmark_{os.getpid()}.txt")

    for size_mb in SIZES_MB:
        print(f"\n=== size = {format_size(size_mb)} ({size_mb:,} MiB) ===", flush=True)
        write_times = []
        read_times = []
        total_times = []

        for run in range(1, RUNS + 1):
            w_t, r_t, tot_t = write_and_read(filepath, size_mb, block)
            write_times.append(w_t)
            read_times.append(r_t)
            total_times.append(tot_t)
            print(
                f"Run {run}: {tot_t:.4f} s (write: {w_t:.4f} s, read: {r_t:.4f} s)",
                flush=True,
            )

        print(
            f"Average : {statistics.mean(total_times):.4f} s "
            f"(write: {statistics.mean(write_times):.4f} s, read: {statistics.mean(read_times):.4f} s)",
            flush=True,
        )
        print(
            f"Std dev : {statistics.stdev(total_times):.4f} s "
            f"(write: {statistics.stdev(write_times):.4f} s, read: {statistics.stdev(read_times):.4f} s)",
            flush=True,
        )


if __name__ == "__main__":
    main()
