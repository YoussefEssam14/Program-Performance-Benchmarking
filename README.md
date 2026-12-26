# Computer Organization – Performance Lab (Program Performance Benchmarking)

Team members: Moaz Gaballah, Youssef Essam, Eslam Balbaa, Mahmoud Hussein, Mohanad Ahmed

## How to run (Group 1a – CPU)

```
python group1_cpu/group1a_primes.py
```

- Language: Python 3, source: written by the team (single-core Sieve of Eratosthenes with `bytearray`)
- Counts prime numbers up to 10^6 (78,498), 10^7 (664,579), and 10^8 (5,761,455)
- Each size runs 5 times; every run time, the prime count, the average and the standard deviation are printed
- Save results by running: `python group1a_primes.py > ../results/group1a_<member>.txt`
- Keep the laptop plugged in and close other applications

## How to run (Group 4a – Memory)

```
python group4a_array_sum.py
```

- Language: Python 3, source: written by the team
- Creates a list/array of 10^6, 10^7, 10^8 items and sums it
- Each size runs 5 times; every run time, the average and the standard deviation are printed
- Keep the laptop plugged in and close other applications

## How to run (Group 5a – Disk / files)

```
python group5_disk/group5a_file_write_read.py
```

- Language: Python 3 (standard library only), source: written by the team
- Writes and then reads a deterministic text file of 10 MB (10 MiB), 100 MB (100 MiB), and 1 GB (1,024 MiB) using a fixed-seed 1 MiB ASCII text block and `os.fsync()` to flush writes to physical storage
- Creates the temporary file in the OS local temp directory (outside the repo / cloud-sync folders) and deletes it after each run
- Each size runs 5 times; total, write, and read times, plus average and standard deviation are printed
- Save results by running: `python group5_disk/group5a_file_write_read.py > results/group5a_<member>.txt`
- Keep the laptop plugged in, ensure at least 2 GB of free disk space, and close other applications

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
- Save results by running: `python group4a_array_sum.py > ../results/group4a_moaz.txt`
- Members: `moaz`, `youssef`, `eslam`, `mahmoud`, `mohanad`
- Everyone uses the same sizes and 5 runs so the devices can be compared

---

## 1. Device specifications

| Member | CPU | Cores | RAM | GPU | Storage (SSD/HDD) | OS |
|---|---|---|---|---|---|---|
| Moaz Gaballah | AMD Ryzen 7 7435S | 8 (16 threads) | 16 GB DDR5-4800 | NVIDIA RTX 4050 (6 GB) | 512 GB M.2 NVMe Gen 4 SSD | Linux |
| Youssef Essam | Intel Core i5-14450HX | 10 (16 threads) | 16 GB DDR5-5600 | NVIDIA GeForce RTX 3050 (6 GB) | 1 TB M.2 NVMe SSD | Ubuntu 26.04 LTS |
| Eslam Balbaa | Intel Core i7-13700HX | 16 (24 threads) | 16 GB DDR5-4800 | NVIDIA GeForce RTX 4060 (8 GB) | 512 GB M.2 NVMe SSD | Windows 11 |
| Mahmoud Hussein | Intel Core i5-10500H | 6 (12 threads) | 32 GB DDR4-2933 | NVIDIA GeForce RTX 3050 Ti (4 GB) | 1 TB M.2 NVMe SSD (Crucial P3) | Windows 11 |
| Mohanad Ahmed | | | | | | |

---

## 2. Results

Each table: average ± standard deviation of the 5 runs (seconds; FPS for graphics).

### Group 1: CPU (single core) – Program 1a: Count prime numbers up to 10^6, 10^7, 10^8 (Owner: Eslam Balbaa)
Language/source: Python 3 (single-core Sieve of Eratosthenes using `bytearray`, written by the team)

| Input size | Moaz Gaballah | Youssef Essam | Eslam Balbaa | Mahmoud Hussein | Mohanad Ahmed |
|---|---|---|---|---|---|
| 10^6 | | 0.0550 ± 0.0006 s | 0.0480 ± 0.0029 s | 0.1842 ± 0.0871 s | |
| 10^7 | | 0.5832 ± 0.0107 s | 0.4949 ± 0.0027 s | 1.2528 ± 0.0367 s | |
| 10^8 | | 6.5496 ± 0.1379 s | 5.5033 ± 0.0655 s | 14.0862 ± 1.0249 s | |

Raw runs (one table per device):

| Device | Size | Run 1 | Run 2 | Run 3 | Run 4 | Run 5 | Average | Std Dev |
|---|---|---|---|---|---|---|---|---|
| Youssef Essam | 10^6 | 0.0560 | 0.0548 | 0.0546 | 0.0552 | 0.0544 | 0.0550 | 0.0006 |
| Youssef Essam | 10^7 | 0.5960 | 0.5673 | 0.5891 | 0.5809 | 0.5824 | 0.5832 | 0.0107 |
| Youssef Essam | 10^8 | 6.5716 | 6.5934 | 6.5090 | 6.7262 | 6.3476 | 6.5496 | 0.1379 |
| Eslam Balbaa | 10^6 | 0.0502 | 0.0517 | 0.0476 | 0.0450 | 0.0457 | 0.0480 | 0.0029 |
| Eslam Balbaa | 10^7 | 0.4991 | 0.4932 | 0.4963 | 0.4923 | 0.4938 | 0.4949 | 0.0027 |
| Eslam Balbaa | 10^8 | 5.4062 | 5.5840 | 5.5359 | 5.4991 | 5.4914 | 5.5033 | 0.0655 |
| Mahmoud Hussein | 10^6 | 0.3360 | 0.1689 | 0.1381 | 0.1180 | 0.1600 | 0.1842 | 0.0871 |
| Mahmoud Hussein | 10^7 | 1.3175 | 1.2457 | 1.2356 | 1.2370 | 1.2280 | 1.2528 | 0.0367 |
| Mahmoud Hussein | 10^8 | 12.7465 | 14.1026 | 14.0667 | 15.6250 | 13.8903 | 14.0862 | 1.0249 |

Analysis: fastest device and why:

### Group 2: Multi-core / parallel – Program: ______ (Owner: ___ )
Language/source: ______

| Threads | Moaz Gaballah | Youssef Essam | Eslam Balbaa | Mahmoud Hussein | Mohanad Ahmed |
|---|---|---|---|---|---|
| 1 | | | | | |
| 2 | | | | | |
| 4 | | | | | |
| 8 | | | | | |

Speedup (T1 / Tn) and why it is not perfect:

### Group 3: Graphics – Program: 3c Rotating 3D Cubes (Owner: Youssef Essam)
Language/source: Python 3 (Tkinter canvas 3D projection, written by the team)

| Input size | Moaz (FPS) | Youssef (FPS) | Eslam (FPS) | Mahmoud (FPS) | Mohanad (FPS) |
|---|---|---|---|---|---|
| 10 cubes | | 1479.35 ± 68.11 | 417.48 ± 14.14 | 86.44 ± 16.92 | |
| 100 cubes | | 305.00 ± 12.70 | 48.35 ± 1.62 | 12.68 ± 0.76 | |
| 1000 cubes | | 39.93 ± 0.19 | 5.15 ± 0.02 | 1.08 ± 0.17 | |

Raw runs (one table per device):

| Device | Size | Run 1 | Run 2 | Run 3 | Run 4 | Run 5 | Average | Std Dev |
|---|---|---|---|---|---|---|---|---|
| Youssef Essam | 10 cubes | 1427.50 | 1397.95 | 1570.73 | 1502.96 | 1497.60 | 1479.35 | 68.11 |
| Youssef Essam | 100 cubes | 304.92 | 301.06 | 312.57 | 286.41 | 320.05 | 305.00 | 12.70 |
| Youssef Essam | 1000 cubes | 39.93 | 39.68 | 39.80 | 40.09 | 40.15 | 39.93 | 0.19 |
| Eslam Balbaa | 10 cubes | 415.57 | 432.47 | 416.13 | 395.79 | 427.45 | 417.48 | 14.14 |
| Eslam Balbaa | 100 cubes | 47.15 | 46.15 | 48.94 | 49.68 | 49.81 | 48.35 | 1.62 |
| Eslam Balbaa | 1000 cubes | 5.16 | 5.13 | 5.14 | 5.19 | 5.16 | 5.15 | 0.02 |
| Mahmoud Hussein | 10 cubes | 64.76 | 73.63 | 99.19 | 89.86 | 104.78 | 86.44 | 16.92 |
| Mahmoud Hussein | 100 cubes | 12.74 | 13.03 | 12.77 | 13.44 | 11.41 | 12.68 | 0.76 |
| Mahmoud Hussein | 1000 cubes | 1.13 | 0.86 | 1.31 | 1.12 | 0.98 | 1.08 | 0.17 |

### Group 4: Memory – Program 4a: Create a large list/array and sum its elements (Owner: ___ )
Language/source: Python 3, written by the team (structure used: list / array)

| Items | Moaz Gaballah | Youssef Essam | Eslam Balbaa | Mahmoud Hussein | Mohanad Ahmed |
|---|---|---|---|---|---|
| 10^6 | 0.0649 ± 0.0058 s | 0.0367 ± 0.0014 s | 0.0699 ± 0.0015 s | 0.1669 ± 0.0154 s | |
| 10^7 | 0.6222 ± 0.0091 s | 0.3734 ± 0.0019 s | 0.7741 ± 0.0066 s | 1.3456 ± 0.0359 s | |
| 10^8 | 6.0417 ± 0.0014 s | 3.7422 ± 0.0067 s | 7.2683 ± 0.5746 s | 17.3125 ± 3.1829 s | |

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

Analysis: how time grows with size, effect of RAM, surprising results:

### Group 5: Disk / files – Program 5a: Write and then read a large text file (10 MB, 100 MB, 1 GB) (Owner: Mahmoud Hussein)
Language/source: Python 3 (standard library only; deterministic 1 MiB ASCII text block with `flush()` + `os.fsync()` on writes and 1 MiB sequential UTF-8 reads, written by the team)

| Input size | Moaz Gaballah | Youssef Essam | Eslam Balbaa | Mahmoud Hussein | Mohanad Ahmed |
|---|---|---|---|---|---|
| 10 MB | | 0.0152 ± 0.0012 s | 0.2671 ± 0.0235 s | 0.1236 ± 0.0217 s | |
| 100 MB | | 0.1196 ± 0.0017 s | 0.4246 ± 0.1501 s | 0.3863 ± 0.0409 s | |
| 1 GB | | 1.1556 ± 0.0702 s | 3.9197 ± 0.4531 s | 2.6396 ± 0.1994 s | |

Raw runs (total time = write + read, one table per device):

| Device | Size | Run 1 | Run 2 | Run 3 | Run 4 | Run 5 | Average | Std Dev |
|---|---|---|---|---|---|---|---|---|
| Youssef Essam | 10 MB | 0.0169 | 0.0149 | 0.0156 | 0.0148 | 0.0136 | 0.0152 | 0.0012 |
| Youssef Essam | 100 MB | 0.1220 | 0.1201 | 0.1173 | 0.1196 | 0.1190 | 0.1196 | 0.0017 |
| Youssef Essam | 1 GB | 1.2039 | 1.1668 | 1.2393 | 1.0869 | 1.0811 | 1.1556 | 0.0702 |
| Eslam Balbaa | 10 MB | 0.2802 | 0.2873 | 0.2712 | 0.2271 | 0.2695 | 0.2671 | 0.0235 |
| Eslam Balbaa | 100 MB | 0.4419 | 0.2615 | 0.2854 | 0.5266 | 0.6075 | 0.4246 | 0.1501 |
| Eslam Balbaa | 1 GB | 4.0899 | 3.3872 | 3.6826 | 4.5886 | 3.8500 | 3.9197 | 0.4531 |
| Mahmoud Hussein | 10 MB | 0.1121 | 0.1037 | 0.1546 | 0.1379 | 0.1097 | 0.1236 | 0.0217 |
| Mahmoud Hussein | 100 MB | 0.4354 | 0.4147 | 0.3403 | 0.3913 | 0.3497 | 0.3863 | 0.0409 |
| Mahmoud Hussein | 1 GB | 2.3808 | 2.8022 | 2.4730 | 2.8115 | 2.7308 | 2.6396 | 0.1994 |

Write vs. Read breakdown (Mahmoud Hussein — Crucial P3 1 TB NVMe SSD):

| Size | Write Mean ± SD (s) | Read Mean ± SD (s) | Total Mean ± SD (s) | Effective Write / Read (MiB/s) |
|---|---|---|---|---|
| 10 MB (10 MiB) | 0.0219 ± 0.0048 | 0.1017 ± 0.0175 | 0.1236 ± 0.0217 | 456 / 98 |
| 100 MB (100 MiB) | 0.1757 ± 0.0358 | 0.2106 ± 0.0251 | 0.3863 ± 0.0409 | 569 / 475 |
| 1 GB (1,024 MiB) | 1.5253 ± 0.1772 | 1.1143 ± 0.0490 | 2.6396 ± 0.1994 | 671 / 919 |

Analysis (Mahmoud Hussein — cross-device comparison to be completed once all 5 devices run):
- **Primary hardware tested:** Secondary storage (NVMe SSD sequential write throughput and `os.fsync()` flush latency), with the OS page cache (RAM) and single-core UTF-8 text decoding affecting the immediate read phase.
- **Scaling with input size:** Write time scaled nearly linearly with size (~0.022 s → 0.176 s → 1.525 s, reaching ~671 MiB/s at 1 GB). Read time followed a fixed-overhead + linear model (~0.09 s fixed open/OS-scan latency + ~1.0 ms/MiB, reaching ~919 MiB/s at 1 GB).
- **Surprising result:** At 10 MB, reading (`0.1017 s`) was ~4.6× slower than writing (`0.0219 s`) because Windows file-open metadata + Windows Defender real-time inspection on a newly flushed `.txt` file adds a ~90 ms fixed latency that dominates small files, whereas at 1 GB that fixed cost is amortized and reads (`1.1143 s`) become faster than writes (`1.5253 s`).

---

## 3. Charts

- Time (or FPS for Graphics) vs. input size, one line per device (for each program)
- Speedup vs. number of threads (Group 2 – pending Group 2 results)

### Group 1a: CPU (Prime Counting)
![Group 1a: CPU Prime Counting](charts/group1a_cpu_primes.png)

### Group 3c: Graphics (Rotating 3D Cubes)
![Group 3c: Graphics Rotating 3D Cubes](charts/group3c_graphics_cubes.png)

### Group 4a: Memory (Array Sum)
![Group 4a: Memory Array Sum](charts/group4a_memory_array_sum.png)

### Group 5a: Disk / Files (File Write and Read)
![Group 5a: Disk File Write and Read](charts/group5a_disk_io.png)

---

## 4. Overall analysis

- Fastest device for each program and why:
- Which part of the computer affected each program most (CPU, graphics, memory, disk):
- How time grew with input size:
- Parallel speedup and why it is not perfect:
- Surprising results:

## 5. Conclusion and member contributions

| Member | Program prepared | Contribution |
|---|---|---|
| Moaz Gaballah | Group 4a (Memory - Array Sum) | Prepared Group 4a program, benchmarked on local device |
| Youssef Essam | Group 3c (Graphics - Rotating 3D Cubes) | Prepared Group 3c program, benchmarked Group 1a, Group 3c, Group 4a & Group 5a on local device |
| Eslam Balbaa | Group 1a (CPU - Prime Counting) | Prepared Group 1a program, benchmarked Group 1a, Group 3c, Group 4a & Group 5a on local device |
| Mahmoud Hussein | Group 5a (Disk / Files - Large Text File Write & Read) | Prepared Group 5a program, benchmarked Group 1a, Group 3c, Group 4a & Group 5a on local device |
| Mohanad Ahmed | | |
