# Computer Organization – Performance Lab (Program Performance Benchmarking)

Team members: Moaz Gaballah, Youssef Essam, Eslam Balbaa, Mahmoud Hussein, Mohanad Ahmed

## How to run

Run all commands from the repository root (on Windows, you can use `py` instead of `python3`). Keep the laptop plugged in and close other applications.

### Group 1a – CPU (single core)

```bash
python3 group1_cpu/group1a_primes.py > results/group1a_<member>.txt
```

- Language: Python 3 (standard library only; single-core Sieve of Eratosthenes with `bytearray`), written by the team
- Counts prime numbers up to 10^6 (78,498), 10^7 (664,579), and 10^8 (5,761,455)
- Each size runs 5 times; every run time, the prime count, the average and the standard deviation are printed

### Group 2b – Multi-core / Parallel

```bash
python3 group2_parallel/group2b_primes_parallel.py > results/group2b_<member>.txt
```

- Language: Python 3 (standard library only: `concurrent.futures.ProcessPoolExecutor`), written by the team
- Uses **processes** instead of threads so CPU-bound work bypasses Python's GIL and achieves true multi-core speedup
- Counts prime numbers up to 10^8 (5,761,455) using a segmented Sieve of Eratosthenes with a fixed 1 MB sub-segment size (keeps cache behavior constant across worker counts)
- Tests `1`, `2`, `4`, and `8` worker processes; each worker count runs 5 times (worker pool is warmed up before timing)
- Prints every run time, verified prime count, average, standard deviation, speedup (`T1 / Tn`), and parallel efficiency

### Group 3c – Graphics

```bash
python3 group3_graphics/group3c_rotating_cubes.py > results/group3c_<member>.txt
```

- Language: Python 3 (standard library only: `tkinter`), written by the team
- Renders rotating 3D wireframe cubes (800×600 canvas) for `10`, `100`, and `1,000` cubes
- Each size runs 5 times for 3 seconds per run; every run FPS, frame count, average and standard deviation are printed
- Requires a graphical display environment (window stays open while benchmarking)

### Group 4a – Memory

```bash
python3 group4_memory/group4a_array_sum.py > results/group4a_<member>.txt
```

- Language: Python 3, written by the team
- Creates a list/array of 10^6, 10^7, and 10^8 items and sums it
- Each size runs 5 times; every run time, the average and the standard deviation are printed

### Group 5a – Disk / Files

```bash
python3 group5_disk/group5a_file_write_read.py > results/group5a_<member>.txt
```

- Language: Python 3 (standard library only), written by the team
- Writes and then reads a deterministic text file of 10 MB (10 MiB), 100 MB (100 MiB), and 1 GB (1,024 MiB) using a fixed-seed 1 MiB ASCII text block and `os.fsync()` to flush writes to physical storage
- Creates the temporary file in the OS local temp directory (outside the repo / cloud-sync folders) and deletes it after each run
- On Linux where `/tmp` is mounted as RAM-backed `tmpfs`, prefix with `TMPDIR=/var/tmp` to benchmark physical storage instead of RAM
- Each size runs 5 times; total, write, and read times, plus average and standard deviation are printed
- Ensure at least 2 GB of free disk space

## File naming convention

All lowercase, no spaces, words separated by underscores.

```
Program-Performance-Benchmarking/
├── README.md
├── group1_cpu/      group1<letter>_<name>.py      e.g. group1a_primes.py
├── group2_parallel/ group2<letter>_<name>.py      e.g. group2b_primes_threads.py
├── group3_graphics/ group3<letter>_<name>.py      e.g. group3a_bouncing_balls.py
├── group4_memory/   group4a_array_sum.py
├── group5_disk/     group5<letter>_<name>.py      e.g. group5a_file_write_read.py
└── results/         group<N><letter>_<member>.txt e.g. group4a_moaz.txt
```

- Program files: `group<number><letter>_<short_name>.py`
- Results files: `group<number><letter>_<member first name>.txt` (one per member per program)
- Save results by running: `python3 group4_memory/group4a_array_sum.py > results/group4a_<member>.txt`
- Members: `moaz`, `youssef`, `eslam`, `mahmoud`, `mohanad`
- Everyone uses the same sizes and 5 runs so the devices can be compared

---

## 1. Device specifications

| Member | CPU | Cores | RAM | GPU | Storage (SSD/HDD) | OS |
|---|---|---|---|---|---|---|
| Moaz Gaballah | AMD Ryzen 7 7435S | 8 (16 threads) | 16 GB DDR5-4800 | NVIDIA RTX 4050 (6 GB) | 512 GB M.2 NVMe Gen 4 SSD | Ubuntu 26.04 LTS |
| Youssef Essam | Intel Core i5-14450HX | 10 (16 threads) | 16 GB DDR5-5600 | NVIDIA GeForce RTX 3050 (6 GB) | 1 TB M.2 NVMe SSD | Ubuntu 26.04 LTS |
| Eslam Balbaa | Intel Core i7-13700HX | 16 (24 threads) | 16 GB DDR5-4800 | NVIDIA GeForce RTX 4060 (8 GB) | 512 GB M.2 NVMe SSD | Windows 11 |
| Mahmoud Hussein | Intel Core i5-10500H | 6 (12 threads) | 32 GB DDR4-2933 | NVIDIA GeForce RTX 3050 Ti (4 GB) | 1 TB M.2 NVMe SSD (Crucial P3) | Windows 11 |
| Mohanad Ahmed | Intel Core i5-7300U | 2 (4 threads) | 8 GB DDR4-2400 | Intel HD Graphics 620 (integrated) | 256 GB SATA SSD (SK hynix SC308) | Windows 10 Pro |

---

## 2. Results

Each table: average ± standard deviation of the 5 runs (seconds; FPS for graphics).

### Group 1: CPU (single core) – Program 1a: Count prime numbers up to 10^6, 10^7, 10^8 (Owner: Eslam Balbaa)
Language/source: Python 3 (single-core Sieve of Eratosthenes using `bytearray`, written by the team)

| Input size | Moaz Gaballah | Youssef Essam | Eslam Balbaa | Mahmoud Hussein | Mohanad Ahmed |
|---|---|---|---|---|---|
| 10^6 | 0.0561 ± 0.0017 s | 0.0550 ± 0.0006 s | 0.0480 ± 0.0029 s | 0.1842 ± 0.0871 s | 0.1001 ± 0.0058 s |
| 10^7 | 0.7111 ± 0.0489 s | 0.5832 ± 0.0107 s | 0.4949 ± 0.0027 s | 1.2528 ± 0.0367 s | 1.0172 ± 0.0154 s |
| 10^8 | 6.6512 ± 0.2808 s | 6.5496 ± 0.1379 s | 5.5033 ± 0.0655 s | 14.0862 ± 1.0249 s | 10.7717 ± 0.0529 s |

Raw runs (one table per device):

| Device | Size | Run 1 | Run 2 | Run 3 | Run 4 | Run 5 | Average | Std Dev |
|---|---|---|---|---|---|---|---|---|
| Moaz Gaballah | 10^6 | 0.0545 | 0.0587 | 0.0547 | 0.0559 | 0.0568 | 0.0561 | 0.0017 |
| Moaz Gaballah | 10^7 | 0.6898 | 0.6536 | 0.7869 | 0.7070 | 0.7182 | 0.7111 | 0.0489 |
| Moaz Gaballah | 10^8 | 7.0612 | 6.4198 | 6.4340 | 6.8220 | 6.5193 | 6.6512 | 0.2808 |
| Youssef Essam | 10^6 | 0.0560 | 0.0548 | 0.0546 | 0.0552 | 0.0544 | 0.0550 | 0.0006 |
| Youssef Essam | 10^7 | 0.5960 | 0.5673 | 0.5891 | 0.5809 | 0.5824 | 0.5832 | 0.0107 |
| Youssef Essam | 10^8 | 6.5716 | 6.5934 | 6.5090 | 6.7262 | 6.3476 | 6.5496 | 0.1379 |
| Eslam Balbaa | 10^6 | 0.0502 | 0.0517 | 0.0476 | 0.0450 | 0.0457 | 0.0480 | 0.0029 |
| Eslam Balbaa | 10^7 | 0.4991 | 0.4932 | 0.4963 | 0.4923 | 0.4938 | 0.4949 | 0.0027 |
| Eslam Balbaa | 10^8 | 5.4062 | 5.5840 | 5.5359 | 5.4991 | 5.4914 | 5.5033 | 0.0655 |
| Mahmoud Hussein | 10^6 | 0.3360 | 0.1689 | 0.1381 | 0.1180 | 0.1600 | 0.1842 | 0.0871 |
| Mahmoud Hussein | 10^7 | 1.3175 | 1.2457 | 1.2356 | 1.2370 | 1.2280 | 1.2528 | 0.0367 |
| Mahmoud Hussein | 10^8 | 12.7465 | 14.1026 | 14.0667 | 15.6250 | 13.8903 | 14.0862 | 1.0249 |
| Mohanad Ahmed | 10^6 | 0.1069 | 0.1057 | 0.0978 | 0.0946 | 0.0957 | 0.1001 | 0.0058 |
| Mohanad Ahmed | 10^7 | 1.0164 | 1.0026 | 1.0394 | 1.0031 | 1.0243 | 1.0172 | 0.0154 |
| Mohanad Ahmed | 10^8 | 10.7913 | 10.7262 | 10.7923 | 10.7101 | 10.8389 | 10.7717 | 0.0529 |

Analysis: fastest device and why:
- **Fastest device:** **Eslam Balbaa** (Intel Core i7-13700HX, Windows 11) won every input size: `0.0480 s` (`10^6`), `0.4949 s` (`10^7`), and `5.5033 s` (`10^8`).
- **Why:** Because the Sieve of Eratosthenes is single-threaded, performance depends on single-core IPC, boost clock frequency, and L1/L2/L3 cache speed rather than core count. The i7-13700HX boosts higher on a single P-core than the i5-14450HX (`6.5496 s`) and Ryzen 7 7435S (`6.6512 s`), and significantly outpaces the older i5-7300U (`10.7717 s`) and i5-10500H (`14.0862 s`, likely throttled or running lower sustained clocks under Windows 11).
- **Scaling:** Each 10× increase in `n` increased runtime by ~10–11.5× (consistent with $O(n \log \log n)$ work plus growing cache misses once the `bytearray` exceeds L3 cache at `10^8`, which is 100 MB).

### Group 2: Multi-core / parallel – Program 2b: Parallel prime counting up to 10^8 (Owner: Mohanad Ahmed)
Language/source: Python 3 (standard library only; segmented Sieve of Eratosthenes using `ProcessPoolExecutor` with 1 MB fixed segments, written by the team)

| Workers | Moaz Gaballah | Youssef Essam | Eslam Balbaa | Mahmoud Hussein | Mohanad Ahmed |
|---|---|---|---|---|---|
| 1 | 9.9130 ± 0.1299 s | 9.0676 ± 0.0886 s | 7.4498 ± 0.0409 s | 35.9842 ± 4.4346 s | 16.2652 ± 0.2773 s |
| 2 | 4.9843 ± 0.1044 s | 4.9830 ± 0.3672 s | 3.6747 ± 0.0242 s | 16.2298 ± 1.1948 s | 9.6716 ± 0.9465 s |
| 4 | 2.4848 ± 0.0278 s | 2.5259 ± 0.1154 s | 2.1251 ± 0.0115 s | 12.4263 ± 0.8979 s | 9.6731 ± 0.0772 s |
| 8 | 1.2411 ± 0.0188 s | 1.7693 ± 0.1050 s | 1.3667 ± 0.0315 s | 10.1301 ± 0.8914 s | 10.7786 ± 0.9678 s |

Raw runs (one table per device):

| Device | Workers | Run 1 | Run 2 | Run 3 | Run 4 | Run 5 | Average | Std Dev | Speedup (T1/Tn) |
|---|---|---|---|---|---|---|---|---|---|
| Moaz Gaballah | 1 | 10.1006 | 9.8873 | 9.7356 | 9.9139 | 9.9274 | 9.9130 | 0.1299 | 1.00x (100.0%) |
| Moaz Gaballah | 2 | 5.0464 | 4.8118 | 5.0356 | 5.0667 | 4.9608 | 4.9843 | 0.1044 | 1.99x (99.4%) |
| Moaz Gaballah | 4 | 2.4500 | 2.4900 | 2.4902 | 2.4691 | 2.5246 | 2.4848 | 0.0278 | 3.99x (99.7%) |
| Moaz Gaballah | 8 | 1.2194 | 1.2277 | 1.2680 | 1.2431 | 1.2474 | 1.2411 | 0.0188 | 7.99x (99.8%) |
| Youssef Essam | 1 | 8.9923 | 9.1867 | 9.0694 | 8.9723 | 9.1173 | 9.0676 | 0.0886 | 1.00x (100.0%) |
| Youssef Essam | 2 | 4.7775 | 4.8237 | 4.8544 | 4.8213 | 5.6379 | 4.9830 | 0.3672 | 1.82x (91.0%) |
| Youssef Essam | 4 | 2.4407 | 2.6999 | 2.4593 | 2.4404 | 2.5893 | 2.5259 | 0.1154 | 3.59x (89.7%) |
| Youssef Essam | 8 | 1.7490 | 1.8289 | 1.9104 | 1.7239 | 1.6345 | 1.7693 | 0.1050 | 5.12x (64.1%) |
| Eslam Balbaa | 1 | 7.4582 | 7.4305 | 7.5116 | 7.4007 | 7.4482 | 7.4498 | 0.0409 | 1.00x (100.0%) |
| Eslam Balbaa | 2 | 3.6708 | 3.7159 | 3.6635 | 3.6705 | 3.6527 | 3.6747 | 0.0242 | 2.03x (101.4%) |
| Eslam Balbaa | 4 | 2.1443 | 2.1189 | 2.1142 | 2.1226 | 2.1255 | 2.1251 | 0.0115 | 3.51x (87.6%) |
| Eslam Balbaa | 8 | 1.4223 | 1.3568 | 1.3580 | 1.3479 | 1.3483 | 1.3667 | 0.0315 | 5.45x (68.1%) |
| Mahmoud Hussein | 1 | 36.7242 | 43.4241 | 33.4244 | 33.6305 | 32.7177 | 35.9842 | 4.4346 | 1.00x (100.0%) |
| Mahmoud Hussein | 2 | 15.6196 | 15.9932 | 17.8762 | 16.8912 | 14.7690 | 16.2298 | 1.1948 | 2.22x (110.9%) |
| Mahmoud Hussein | 4 | 11.6076 | 11.9396 | 13.6144 | 13.1555 | 11.8144 | 12.4263 | 0.8979 | 2.90x (72.4%) |
| Mahmoud Hussein | 8 | 10.3940 | 9.6129 | 9.1383 | 10.0170 | 11.4882 | 10.1301 | 0.8914 | 3.55x (44.4%) |
| Mohanad Ahmed | 1 | 16.6943 | 16.0175 | 16.3890 | 16.1040 | 16.1211 | 16.2652 | 0.2773 | 1.00x (100.0%) |
| Mohanad Ahmed | 2 | 8.6597 | 9.4247 | 9.2557 | 11.1884 | 9.8296 | 9.6716 | 0.9465 | 1.68x (84.1%) |
| Mohanad Ahmed | 4 | 9.5772 | 9.7305 | 9.7705 | 9.6368 | 9.6503 | 9.6731 | 0.0772 | 1.68x (42.0%) |
| Mohanad Ahmed | 8 | 9.7975 | 10.4049 | 11.4343 | 12.1208 | 10.1358 | 10.7786 | 0.9678 | 1.51x (18.9%) |

Speedup (T1 / Tn) and why it is not perfect (cross-device comparison across all 5 devices):
- **Physical core scaling (1 → 2 workers):** Speedup reached **1.68×** (84.1% parallel efficiency), from `16.2652 s` down to `9.6716 s`. It falls short of `2.00×` due to Amdahl's Law (serial base-prime sieve and summation), IPC/pickling overhead, shared L3 cache/memory bandwidth contention, and OS scheduling variance (`± 0.9465 s`).
- **Hyper-Threading plateau (2 → 4 workers):** On Mohanad's **2-core / 4-thread** Intel Core i5-7300U, adding a 3rd and 4th worker yielded **no additional speedup** (`9.6716 s` → `9.6731 s`, still `1.68×`, dropping efficiency to `42.0%`) because SMT threads compete for the same 2 physical cores' execution units.
- **Oversubscription slowdown (4 → 8 workers):** Running 8 worker processes on 4 logical CPUs **degraded performance** to `10.7786 s` (`1.51×`, `18.9%` efficiency) due to context switching, cache thrashing, and scheduling overhead.
- **Youssef Essam (10 cores / 16 threads — Intel Core i5-14450HX):** Scaled strongly through all tested worker counts: `1.82×` (`91.0%`) at 2 workers, `3.59×` (`89.7%`) at 4 workers, and `5.12×` (`64.1%`) at 8 workers, cutting runtime from `9.0676 s` to `1.7693 s`. Efficiency drops from `89.7%` at 4 workers to `64.1%` at 8 workers as work spills across slower hybrid/E-cores, all-core boost clocks drop, and workers share L3 cache/memory bandwidth alongside process/IPC overhead.
- **Moaz Gaballah (8 cores / 16 threads — AMD Ryzen 7 7435S):** Achieved near-ideal linear scaling across all tested worker counts: `1.99×` (`99.4%`) at 2 workers, `3.99×` (`99.7%`) at 4 workers, and `7.99×` (`99.8%`) at 8 workers, cutting runtime from `9.9130 s` to `1.2411 s` (fastest 8-worker runtime overall). Unlike hybrid Intel CPUs, all 8 physical cores on the Ryzen 7 7435S are homogeneous, and the fixed 1 MB segment keeps working sets cache-resident.
- **Eslam Balbaa (16 cores / 24 threads — Intel Core i7-13700HX):** Achieved the fastest runtimes at 1, 2, and 4 workers (`7.4498 s` → `3.6747 s` → `2.1251 s`), scaling to `2.03×` (`101.4%`) at 2 workers, `3.51×` (`87.6%`) at 4 workers, and `5.45×` (`68.1%`, `1.3667 s`) at 8 workers. Efficiency drops at 4–8 workers due to hybrid P-core/E-core scheduling, lower all-core boost clocks, and shared L3 cache/IPC overhead.
- **Mahmoud Hussein (6 cores / 12 threads — Intel Core i5-10500H):** Unlike Mohanad's 2-core CPU, Mahmoud's 6-core/12-thread processor continued scaling through **4 workers (`2.90×`, `72.4%` efficiency)** and **8 workers (`3.55×`, `44.4%` efficiency)**, reducing runtime from `35.9842 s` down to `10.1301 s` (slightly outperforming Mohanad at 8 workers). The slight apparent super-linear speedup at 2 workers (`2.22×`) stems from elevated variance in the 1-worker baseline (Run 2 spiked to `43.42 s`, raising `T1` mean; against the `~33.3 s` steady runs, 2-worker speedup is `~2.05×`). Efficiency drops to `44.4%` at 8 workers because 8 processes exceed the 6 physical cores (2 workers share SMT pipelines), all-core Turbo boost drops relative to single-core boost, and workers contend for shared L3 cache/memory bandwidth.
- **Note on Python parallelism:** `ProcessPoolExecutor` (separate processes) is used instead of `threading` because CPython's Global Interpreter Lock (GIL) prevents multiple threads from executing CPU-bound Python bytecode in parallel across cores.
- **Comparison with Group 1a:** `group2b` at 1 worker (`16.2652 s`) is slower than `group1a` (`10.7717 s`) on the same CPU because the segmented sieve pays offset math (`seg[multiple - seg_low]`) and loops over 1,229 base primes across 100 segments.

### Group 3: Graphics – Program: 3c Rotating 3D Cubes (Owner: Youssef Essam)
Language/source: Python 3 (Tkinter canvas 3D projection, written by the team)

| Input size | Moaz (FPS) | Youssef (FPS) | Eslam (FPS) | Mahmoud (FPS) | Mohanad (FPS) |
|---|---|---|---|---|---|
| 10 cubes | 577.76 ± 52.32 | 1479.35 ± 68.11 | 417.48 ± 14.14 | 86.44 ± 16.92 | 133.94 ± 7.08 |
| 100 cubes | 132.35 ± 2.04 | 305.00 ± 12.70 | 48.35 ± 1.62 | 12.68 ± 0.76 | 15.68 ± 0.18 |
| 1000 cubes | 17.18 ± 0.31 | 39.93 ± 0.19 | 5.15 ± 0.02 | 1.08 ± 0.17 | 1.65 ± 0.01 |

Raw runs (one table per device):

| Device | Size | Run 1 | Run 2 | Run 3 | Run 4 | Run 5 | Average | Std Dev |
|---|---|---|---|---|---|---|---|---|
| Moaz Gaballah | 10 cubes | 494.94 | 564.58 | 604.61 | 632.39 | 592.28 | 577.76 | 52.32 |
| Moaz Gaballah | 100 cubes | 132.45 | 131.81 | 134.80 | 133.38 | 129.31 | 132.35 | 2.04 |
| Moaz Gaballah | 1000 cubes | 17.48 | 17.41 | 17.30 | 16.76 | 16.96 | 17.18 | 0.31 |
| Youssef Essam | 10 cubes | 1427.50 | 1397.95 | 1570.73 | 1502.96 | 1497.60 | 1479.35 | 68.11 |
| Youssef Essam | 100 cubes | 304.92 | 301.06 | 312.57 | 286.41 | 320.05 | 305.00 | 12.70 |
| Youssef Essam | 1000 cubes | 39.93 | 39.68 | 39.80 | 40.09 | 40.15 | 39.93 | 0.19 |
| Eslam Balbaa | 10 cubes | 415.57 | 432.47 | 416.13 | 395.79 | 427.45 | 417.48 | 14.14 |
| Eslam Balbaa | 100 cubes | 47.15 | 46.15 | 48.94 | 49.68 | 49.81 | 48.35 | 1.62 |
| Eslam Balbaa | 1000 cubes | 5.16 | 5.13 | 5.14 | 5.19 | 5.16 | 5.15 | 0.02 |
| Mahmoud Hussein | 10 cubes | 64.76 | 73.63 | 99.19 | 89.86 | 104.78 | 86.44 | 16.92 |
| Mahmoud Hussein | 100 cubes | 12.74 | 13.03 | 12.77 | 13.44 | 11.41 | 12.68 | 0.76 |
| Mahmoud Hussein | 1000 cubes | 1.13 | 0.86 | 1.31 | 1.12 | 0.98 | 1.08 | 0.17 |
| Mohanad Ahmed | 10 cubes | 124.74 | 135.69 | 128.83 | 138.23 | 142.21 | 133.94 | 7.08 |
| Mohanad Ahmed | 100 cubes | 15.51 | 15.83 | 15.84 | 15.76 | 15.47 | 15.68 | 0.18 |
| Mohanad Ahmed | 1000 cubes | 1.64 | 1.65 | 1.66 | 1.65 | 1.65 | 1.65 | 0.01 |

Analysis:
- **Fastest device:** **Youssef Essam** (Ubuntu 26.04 LTS) achieved the highest FPS at every size: `1479.35 FPS` (10 cubes), `305.00 FPS` (100 cubes), and `39.93 FPS` (1,000 cubes), followed by **Moaz Gaballah** (also Ubuntu 26.04 LTS) at `577.76`, `132.35`, and `17.18 FPS`.
- **Why OS & CPU mattered more than the GPU:** Although Tkinter renders onto a canvas window, all 3D rotation math, projection, and `canvas.coords()` updates run sequentially in Python/Tcl on the CPU rather than on the dedicated GPU. Consequently, Eslam's RTX 4060 (`5.15 FPS` at 1,000 cubes) trailed both Linux laptops (RTX 3050 / RTX 4050) by a wide margin—demonstrating that X11/Tk drawing overhead on Linux is substantially faster than GDI/Tkinter rendering on Windows, and explaining why even Mohanad's older Intel HD 620 (`1.65 FPS`) edged out Mahmoud's RTX 3050 Ti (`1.08 FPS`).
- **Scaling:** Increasing cube count 10× drops FPS roughly 7–10× at high cube counts (`305 → 39.9 FPS`, `48.4 → 5.15 FPS`, `132.4 → 17.2 FPS`), as per-frame work scales linearly with the number of cubes and edges.

### Group 4: Memory – Program 4a: Create a large list/array and sum its elements (Owner: Moaz Gaballah)
Language/source: Python 3, written by the team (structure used: list / array)

| Items | Moaz Gaballah | Youssef Essam | Eslam Balbaa | Mahmoud Hussein | Mohanad Ahmed |
|---|---|---|---|---|---|
| 10^6 | 0.0649 ± 0.0058 s | 0.0367 ± 0.0014 s | 0.0699 ± 0.0015 s | 0.1669 ± 0.0154 s | 0.1330 ± 0.0047 s |
| 10^7 | 0.6222 ± 0.0091 s | 0.3734 ± 0.0019 s | 0.7741 ± 0.0066 s | 1.3456 ± 0.0359 s | 1.3381 ± 0.0298 s |
| 10^8 | 6.0417 ± 0.0014 s | 3.7422 ± 0.0067 s | 7.2683 ± 0.5746 s | 17.3125 ± 3.1829 s | 14.2923 ± 0.7105 s |

Raw runs (one table per device):

| Device | Size | Run 1 | Run 2 | Run 3 | Run 4 | Run 5 | Average | Std Dev |
|---|---|---|---|---|---|---|---|---|
| Moaz Gaballah | 10^6 | 0.0660 | 0.0621 | 0.0720 | 0.0678 | 0.0567 | 0.0649 | 0.0058 |
| Moaz Gaballah | 10^7 | 0.6335 | 0.6203 | 0.6144 | 0.6298 | 0.6131 | 0.6222 | 0.0091 |
| Moaz Gaballah | 10^8 | 6.0439 | 6.0405 | 6.0417 | 6.0417 | 6.0405 | 6.0417 | 0.0014 |
| Youssef Essam | 10^6 | 0.0386 | 0.0380 | 0.0358 | 0.0357 | 0.0356 | 0.0367 | 0.0014 |
| Youssef Essam | 10^7 | 0.3748 | 0.3717 | 0.3726 | 0.3760 | 0.3719 | 0.3734 | 0.0019 |
| Youssef Essam | 10^8 | 3.7441 | 3.7350 | 3.7370 | 3.7520 | 3.7428 | 3.7422 | 0.0067 |
| Eslam Balbaa | 10^6 | 0.0708 | 0.0684 | 0.0689 | 0.0720 | 0.0695 | 0.0699 | 0.0015 |
| Eslam Balbaa | 10^7 | 0.7825 | 0.7705 | 0.7798 | 0.7703 | 0.7676 | 0.7741 | 0.0066 |
| Eslam Balbaa | 10^8 | 8.0205 | 7.3040 | 7.6069 | 6.6572 | 6.7531 | 7.2683 | 0.5746 |
| Mahmoud Hussein | 10^6 | 0.1828 | 0.1834 | 0.1600 | 0.1592 | 0.1492 | 0.1669 | 0.0154 |
| Mahmoud Hussein | 10^7 | 1.3984 | 1.3455 | 1.3335 | 1.3517 | 1.2988 | 1.3456 | 0.0359 |
| Mahmoud Hussein | 10^8 | 14.0906 | 15.0930 | 15.9621 | 21.1140 | 20.3028 | 17.3125 | 3.1829 |
| Mohanad Ahmed | 10^6 | 0.1304 | 0.1379 | 0.1343 | 0.1263 | 0.1362 | 0.1330 | 0.0047 |
| Mohanad Ahmed | 10^7 | 1.3873 | 1.3326 | 1.3410 | 1.3115 | 1.3183 | 1.3381 | 0.0298 |
| Mohanad Ahmed | 10^8 | 14.7973 | 13.0861 | 14.7019 | 14.2157 | 14.6604 | 14.2923 | 0.7105 |

Analysis: how time grows with size, effect of RAM, surprising results:
- **Fastest device:** **Youssef Essam** (16 GB DDR5-5600, Ubuntu 26.04 LTS) led at every size: `0.0367 s` (`10^6`), `0.3734 s` (`10^7`), and `3.7422 s` (`10^8`)—about `1.6×` faster than Moaz (`6.0417 s`), `1.9×` faster than Eslam (`7.2683 s`), and `3.8–4.6×` faster than Mohanad (`14.2923 s`) and Mahmoud (`17.3125 s`).
- **Scaling with size:** Execution time scales almost perfectly linearly with item count (`O(n)`): every 10× increase in array size takes ~10× longer across all devices (e.g. Youssef: `0.0367 s → 0.3734 s → 3.7422 s`; Moaz: `0.0649 s → 0.6222 s → 6.0417 s`).
- **Effect of RAM & Python overhead:** `array("q", range(n))` stores compact 8-byte signed integers (800 MB at `10^8` items), so all 5 devices (8–32 GB RAM) fit the array comfortably in RAM without swapping. Performance is driven by DDR5 vs. DDR4 memory bandwidth (5600 vs. 4800 vs. 2933/2400 MT/s), single-core CPU speed for building/iterating the CPython `range` and `sum()`, and OS/allocator efficiency (Linux vs. Windows).
- **Surprising result:** Despite having **32 GB RAM**, Mahmoud's DDR4-2933 laptop (`17.3125 ± 3.1829 s`) was slower and far more variable at `10^8` than Mohanad's **8 GB DDR4-2400** laptop (`14.2923 ± 0.7105 s`), showing that capacity beyond what fits in RAM does not help—single-core runtime stability and background load/throttling dominate.

### Group 5: Disk / files – Program 5a: Write and then read a large text file (10 MB, 100 MB, 1 GB) (Owner: Mahmoud Hussein)
Language/source: Python 3 (standard library only; deterministic 1 MiB ASCII text block with `flush()` + `os.fsync()` on writes and 1 MiB sequential UTF-8 reads, written by the team)

| Input size | Moaz Gaballah | Youssef Essam | Eslam Balbaa | Mahmoud Hussein | Mohanad Ahmed |
|---|---|---|---|---|---|
| 10 MB | 0.0294 ± 0.0024 s | 0.0152 ± 0.0012 s | 0.2671 ± 0.0235 s | 0.1236 ± 0.0217 s | 0.1487 ± 0.0144 s |
| 100 MB | 0.2243 ± 0.0235 s | 0.1196 ± 0.0017 s | 0.4246 ± 0.1501 s | 0.3863 ± 0.0409 s | 0.6527 ± 0.0062 s |
| 1 GB | 1.8058 ± 0.0870 s | 1.1556 ± 0.0702 s | 3.9197 ± 0.4531 s | 2.6396 ± 0.1994 s | 5.5139 ± 0.1330 s |

Raw runs (total time = write + read, one table per device):

| Device | Size | Run 1 | Run 2 | Run 3 | Run 4 | Run 5 | Average | Std Dev |
|---|---|---|---|---|---|---|---|---|
| Moaz Gaballah | 10 MB | 0.0335 | 0.0279 | 0.0282 | 0.0277 | 0.0294 | 0.0294 | 0.0024 |
| Moaz Gaballah | 100 MB | 0.2475 | 0.2302 | 0.2377 | 0.2194 | 0.1865 | 0.2243 | 0.0235 |
| Moaz Gaballah | 1 GB | 1.7701 | 1.7847 | 1.7404 | 1.7752 | 1.9587 | 1.8058 | 0.0870 |
| Youssef Essam | 10 MB | 0.0169 | 0.0149 | 0.0156 | 0.0148 | 0.0136 | 0.0152 | 0.0012 |
| Youssef Essam | 100 MB | 0.1220 | 0.1201 | 0.1173 | 0.1196 | 0.1190 | 0.1196 | 0.0017 |
| Youssef Essam | 1 GB | 1.2039 | 1.1668 | 1.2393 | 1.0869 | 1.0811 | 1.1556 | 0.0702 |
| Eslam Balbaa | 10 MB | 0.2802 | 0.2873 | 0.2712 | 0.2271 | 0.2695 | 0.2671 | 0.0235 |
| Eslam Balbaa | 100 MB | 0.4419 | 0.2615 | 0.2854 | 0.5266 | 0.6075 | 0.4246 | 0.1501 |
| Eslam Balbaa | 1 GB | 4.0899 | 3.3872 | 3.6826 | 4.5886 | 3.8500 | 3.9197 | 0.4531 |
| Mahmoud Hussein | 10 MB | 0.1121 | 0.1037 | 0.1546 | 0.1379 | 0.1097 | 0.1236 | 0.0217 |
| Mahmoud Hussein | 100 MB | 0.4354 | 0.4147 | 0.3403 | 0.3913 | 0.3497 | 0.3863 | 0.0409 |
| Mahmoud Hussein | 1 GB | 2.3808 | 2.8022 | 2.4730 | 2.8115 | 2.7308 | 2.6396 | 0.1994 |
| Mohanad Ahmed | 10 MB | 0.1737 | 0.1409 | 0.1387 | 0.1421 | 0.1483 | 0.1487 | 0.0144 |
| Mohanad Ahmed | 100 MB | 0.6457 | 0.6525 | 0.6540 | 0.6491 | 0.6621 | 0.6527 | 0.0062 |
| Mohanad Ahmed | 1 GB | 5.3591 | 5.4031 | 5.5261 | 5.6747 | 5.6066 | 5.5139 | 0.1330 |

Write vs. Read breakdown (Moaz Gaballah — 512 GB M.2 NVMe Gen 4 SSD, run with `TMPDIR=/var/tmp` to avoid RAM-backed `tmpfs` `/tmp`):

| Size | Write Mean ± SD (s) | Read Mean ± SD (s) | Total Mean ± SD (s) | Effective Write / Read (MiB/s) |
|---|---|---|---|---|
| 10 MB (10 MiB) | 0.0161 ± 0.0020 | 0.0132 ± 0.0009 | 0.0294 ± 0.0024 | 621 / 758 |
| 100 MB (100 MiB) | 0.1157 ± 0.0086 | 0.1085 ± 0.0157 | 0.2243 ± 0.0235 | 864 / 922 |
| 1 GB (1,024 MiB) | 0.9926 ± 0.0830 | 0.8132 ± 0.0166 | 1.8058 ± 0.0870 | 1032 / 1259 |

Write vs. Read breakdown (Youssef Essam — default `/tmp`, mounted as RAM-backed `tmpfs` on Ubuntu 26.04 LTS):

| Size | Write Mean ± SD (s) | Read Mean ± SD (s) | Total Mean ± SD (s) | Effective Write / Read (MiB/s) |
|---|---|---|---|---|
| 10 MB (10 MiB) | 0.0053 ± 0.0007 | 0.0099 ± 0.0008 | 0.0152 ± 0.0012 | 1887 / 1010 |
| 100 MB (100 MiB) | 0.0425 ± 0.0010 | 0.0771 ± 0.0007 | 0.1196 ± 0.0017 | 2353 / 1297 |
| 1 GB (1,024 MiB) | 0.4129 ± 0.0449 | 0.7427 ± 0.0335 | 1.1556 ± 0.0702 | 2480 / 1379 |

Write vs. Read breakdown (Eslam Balbaa — 512 GB M.2 NVMe SSD, Windows 11):

| Size | Write Mean ± SD (s) | Read Mean ± SD (s) | Total Mean ± SD (s) | Effective Write / Read (MiB/s) |
|---|---|---|---|---|
| 10 MB (10 MiB) | 0.0164 ± 0.0013 | 0.2507 ± 0.0232 | 0.2671 ± 0.0235 | 610 / 40 |
| 100 MB (100 MiB) | 0.1251 ± 0.0238 | 0.2995 ± 0.1366 | 0.4246 ± 0.1501 | 799 / 334 |
| 1 GB (1,024 MiB) | 1.7137 ± 0.2193 | 2.2059 ± 0.3005 | 3.9197 ± 0.4531 | 598 / 464 |

Write vs. Read breakdown (Mahmoud Hussein — Crucial P3 1 TB NVMe SSD):

| Size | Write Mean ± SD (s) | Read Mean ± SD (s) | Total Mean ± SD (s) | Effective Write / Read (MiB/s) |
|---|---|---|---|---|
| 10 MB (10 MiB) | 0.0219 ± 0.0048 | 0.1017 ± 0.0175 | 0.1236 ± 0.0217 | 456 / 98 |
| 100 MB (100 MiB) | 0.1757 ± 0.0358 | 0.2106 ± 0.0251 | 0.3863 ± 0.0409 | 569 / 475 |
| 1 GB (1,024 MiB) | 1.5253 ± 0.1772 | 1.1143 ± 0.0490 | 2.6396 ± 0.1994 | 671 / 919 |

Write vs. Read breakdown (Mohanad Ahmed — SK hynix SC308 256 GB SATA SSD):

| Size | Write Mean ± SD (s) | Read Mean ± SD (s) | Total Mean ± SD (s) | Effective Write / Read (MiB/s) |
|---|---|---|---|---|
| 10 MB (10 MiB) | 0.0548 ± 0.0041 | 0.0939 ± 0.0133 | 0.1487 ± 0.0144 | 182 / 106 |
| 100 MB (100 MiB) | 0.4722 ± 0.0025 | 0.1805 ± 0.0063 | 0.6527 ± 0.0062 | 212 / 554 |
| 1 GB (1,024 MiB) | 4.2833 ± 0.0662 | 1.2307 ± 0.0684 | 5.5139 ± 0.1330 | 239 / 832 |

*(Note: On Youssef's Ubuntu 26.04 LTS system, `/tmp` is mounted as `tmpfs`, so his `2,480 MiB/s` write result measures RAM-backed filesystem speed rather than physical NVMe throughput; Moaz's run used `TMPDIR=/var/tmp` on physical ext4 NVMe storage and is the fastest verified disk result at `1.8058 s` / `1,032 MiB/s` write. On Mohanad's SATA SSD, the immediate read speed of `832 MiB/s` exceeds the SATA III interface limit of ~550 MB/s because the just-written file is largely served from the OS page cache in RAM, while the `os.fsync()` write phase measures true SATA SSD throughput at `239 MiB/s`.)*

Analysis (cross-device comparison across all 5 devices):
- **Fastest physical storage:** **Moaz Gaballah** (512 GB M.2 NVMe Gen 4 SSD, Linux ext4 via `TMPDIR=/var/tmp`) at `1.8058 s` total (`1,032 MiB/s` write, `1,259 MiB/s` read), ahead of **Mahmoud Hussein** (`2.6396 s`, `671 MiB/s` write), **Eslam Balbaa** (`3.9197 s`, `598 MiB/s` write), and **Mohanad Ahmed**'s SATA SSD (`5.5139 s`, `239 MiB/s` write). **Youssef Essam** recorded the lowest raw time (`1.1556 s`), but because his default `/tmp` is RAM-backed `tmpfs`, it is excluded from physical SSD rankings.
- **Primary hardware tested:** Secondary storage (NVMe/SATA sequential write throughput and `os.fsync()` flush latency), with the OS page cache (RAM) and single-core UTF-8 text decoding affecting the immediate read phase.
- **Scaling with input size:** Write time scaled nearly linearly with size across all devices. On Windows, read time showed a large fixed open/inspection latency (~90 ms on Mahmoud and Mohanad; ~240 ms on Eslam) that dominated small 10 MB files and amortized by 1 GB, whereas Linux had negligible fixed open overhead.
- **Surprising result:** On Windows laptops, reading 10 MB took **4.6× to 15.3× longer than writing 10 MB** (e.g., Eslam: `0.2507 s` read vs. `0.0164 s` write) due to file-open metadata and real-time antivirus scanning of newly flushed `.txt` files—a pattern absent on Linux (`0.0132 s` read vs. `0.0161 s` write for Moaz).

---

## 3. Charts

- Time (or FPS for Graphics) vs. input size, one line per device (for each program)
- Speedup vs. number of workers (Group 2b)
- Regenerate all charts from the tables above with `python3 charts/generate_charts.py` (or `py charts/generate_charts.py` on Windows)

### Group 1a: CPU (Prime Counting)
![Group 1a: CPU Prime Counting](charts/group1a_cpu_primes.png)

### Group 2b: Multi-core / Parallel (Parallel Prime Counting Speedup)
![Group 2b: Parallel Prime Counting Speedup](charts/group2b_parallel_speedup.png)

### Group 3c: Graphics (Rotating 3D Cubes)
![Group 3c: Graphics Rotating 3D Cubes](charts/group3c_graphics_cubes.png)

### Group 4a: Memory (Array Sum)
![Group 4a: Memory Array Sum](charts/group4a_memory_array_sum.png)

### Group 5a: Disk / Files (File Write and Read)
![Group 5a: Disk File Write and Read](charts/group5a_disk_io.png)

---

## 4. Overall analysis

- **Fastest device for each program and why:**
  - **Group 1a (CPU, single core):** **Eslam Balbaa** (`5.5033 s` at `10^8`) — highest single-core P-core boost/IPC on the Intel Core i7-13700HX.
  - **Group 2b (Multi-core, 8 workers):** **Moaz Gaballah** (`1.2411 s`, `7.99×` speedup) — homogeneous 8-core AMD Ryzen 7 7435S avoided hybrid P/E-core imbalance and achieved `99.8%` efficiency (Eslam was fastest at 1, 2, and 4 workers).
  - **Group 3c (Graphics, Tkinter 3D):** **Youssef Essam** (`39.93 FPS` at 1,000 cubes) — fast single-core CPU + lower Linux X11/Tk drawing overhead than Windows.
  - **Group 4a (Memory, array sum):** **Youssef Essam** (`3.7422 s` at `10^8`) — fastest RAM bandwidth (DDR5-5600) paired with strong single-core performance on Linux.
  - **Group 5a (Disk I/O, 1 GB):** **Moaz Gaballah** (`1.8058 s`, `1,032 MiB/s` write) among physical SSD runs via `TMPDIR=/var/tmp`. *(Youssef's `1.1556 s` used Ubuntu's RAM-backed `/tmp` `tmpfs`.)*
- **Which part of the computer affected each program most (CPU, graphics, memory, disk):**
  - **Group 1a:** Single-core CPU frequency/IPC and cache hierarchy (once the sieve reaches 100 MB at `10^8`).
  - **Group 2b:** Physical core count, homogeneous vs. hybrid core design, and shared L3 cache/memory bandwidth.
  - **Group 3c:** Single-core CPU + GUI toolkit/OS windowing stack (Tkinter/Tcl) rather than the dedicated GPU.
  - **Group 4a:** Memory bandwidth (DDR5 vs. DDR4) and single-core Python interpreter/allocator speed.
  - **Group 5a:** Physical storage write throughput and `os.fsync()` latency, with OS page cache (RAM) and Windows real-time AV scanning heavily affecting reads.
- **How time grew with input size:**
  - **Group 1a:** Roughly `10–11.5×` per `10×` increase in `n` ($O(n \log \log n)$ plus cache effects).
  - **Group 3c:** FPS dropped roughly `7–10×` per `10×` increase in cubes ($O(n)$ per frame).
  - **Group 4a:** Almost strictly linear (`~10×` per `10×` increase in items, $O(n)$).
  - **Group 5a:** Write times scaled linearly with size; read times followed fixed-overhead + linear scaling (pronounced on Windows for 10 MB files).
- **Parallel speedup and why it is not perfect:**
  - Using `ProcessPoolExecutor` bypasses Python's GIL, enabling true multi-core speedup (`7.99×` on 8 homogeneous cores for Moaz; `5.45×` for Eslam; `5.12×` for Youssef; `3.55×` for Mahmoud; plateau at `1.68×` on Mohanad's 2-core CPU).
  - Speedup falls short of ideal linear due to Amdahl's Law (serial base-prime sieve and aggregation), IPC/pickling overhead, shared L3/memory contention, lower all-core boost clocks, hybrid P/E-core asymmetry, SMT contention, and oversubscription (e.g., 8 workers on 4 logical threads slowed Mohanad down).
- **Surprising results:**
  - **Dedicated GPU didn't win Group 3c:** Both Linux laptops beat Eslam's RTX 4060 by 3–8× because Tkinter is CPU-bound and OS-windowing-bound.
  - **RAM capacity didn't win Group 4a:** Mahmoud's 32 GB DDR4-2933 laptop was slower and noisier at `10^8` than Mohanad's 8 GB DDR4-2400 laptop.
  - **Linux vs. Windows Disk I/O:** On Windows, reading 10 MB took `4.6–15.3×` longer than writing due to Defender/metadata latency; meanwhile, Ubuntu's default `tmpfs` `/tmp` can accidentally turn a disk benchmark into a RAM benchmark if `TMPDIR` isn't redirected to physical storage.

## 5. Conclusion and member contributions

| Member | Program prepared | Contribution |
|---|---|---|
| Moaz Gaballah | Group 4a (Memory - Array Sum) | Prepared Group 4a program, benchmarked Group 1a, Group 2b, Group 3c, Group 4a & Group 5a on local device |
| Youssef Essam | Group 3c (Graphics - Rotating 3D Cubes) | Prepared Group 3c program, benchmarked Group 1a, Group 2b, Group 3c, Group 4a & Group 5a on local device |
| Eslam Balbaa | Group 1a (CPU - Prime Counting) | Prepared Group 1a program, benchmarked Group 1a, Group 2b, Group 3c, Group 4a & Group 5a on local device |
| Mahmoud Hussein | Group 5a (Disk / Files - Large Text File Write & Read) | Prepared Group 5a program, benchmarked Group 1a, Group 2b, Group 3c, Group 4a & Group 5a on local device |
| Mohanad Ahmed | Group 2b (Multi-core / Parallel - Parallel Prime Counting) | Prepared Group 2b program, benchmarked Group 1a, Group 2b, Group 3c, Group 4a & Group 5a on local device |
