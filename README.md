# Computer Organization – Performance Lab (Program Performance Benchmarking)

Team members: Moaz Gaballah, Youssef Essam, Eslam Balbaa, Mahmoud Hussein, Mohanad Ahmed

## How to run (Group 4a – Memory)

```
python group4a_array_sum.py
```

- Language: Python 3, source: written by the team
- Creates a list/array of 10^6, 10^7, 10^8 items and sums it
- Each size runs 5 times; every run time, the average and the standard deviation are printed
- Keep the laptop plugged in and close other applications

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
| Eslam Balbaa | | | | | | |
| Mahmoud Hussein | | | | | | |
| Mohanad Ahmed | | | | | | |

---

## 2. Results

Each table: average ± standard deviation of the 5 runs (seconds; FPS for graphics).

### Group 1: CPU (single core) – Program: ______ (Owner: ___ )
Language/source: ______

| Input size | Moaz Gaballah | Youssef Essam | Eslam Balbaa | Mahmoud Hussein | Mohanad Ahmed |
|---|---|---|---|---|---|
| Size 1 | | | | | |
| Size 2 | | | | | |
| Size 3 | | | | | |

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
| 10 cubes | | 1479.35 ± 68.11 | | | |
| 100 cubes | | 305.00 ± 12.70 | | | |
| 1000 cubes | | 39.93 ± 0.19 | | | |

Raw runs (one table per device):

| Device | Size | Run 1 | Run 2 | Run 3 | Run 4 | Run 5 | Average | Std Dev |
|---|---|---|---|---|---|---|---|---|
| Youssef Essam | 10 cubes | 1427.50 | 1397.95 | 1570.73 | 1502.96 | 1497.60 | 1479.35 | 68.11 |
| Youssef Essam | 100 cubes | 304.92 | 301.06 | 312.57 | 286.41 | 320.05 | 305.00 | 12.70 |
| Youssef Essam | 1000 cubes | 39.93 | 39.68 | 39.80 | 40.09 | 40.15 | 39.93 | 0.19 |

### Group 4: Memory – Program 4a: Create a large list/array and sum its elements (Owner: ___ )
Language/source: Python 3, written by the team (structure used: list / array)

| Items | Moaz Gaballah | Youssef Essam | Eslam Balbaa | Mahmoud Hussein | Mohanad Ahmed |
|---|---|---|---|---|---|
| 10^6 | 0.0649 ± 0.0058 s | 0.0367 ± 0.0014 s | | | |
| 10^7 | 0.6222 ± 0.0091 s | 0.3734 ± 0.0019 s | | | |
| 10^8 | 6.0417 ± 0.0014 s | 3.7422 ± 0.0067 s | | | |

Raw runs (one table per device):

| Device | Size | Run 1 | Run 2 | Run 3 | Run 4 | Run 5 | Average | Std Dev |
|---|---|---|---|---|---|---|---|---|
| Moaz Gaballah | 10^6 | 0.0660 | 0.0621 | 0.0720 | 0.0678 | 0.0567 | 0.0649 | 0.0058 |
| Moaz Gaballah | 10^7 | 0.6335 | 0.6203 | 0.6144 | 0.6298 | 0.6131 | 0.6222 | 0.0091 |
| Moaz Gaballah | 10^8 | 6.0439 | 6.0405 | 6.0417 | 6.0417 | 6.0405 | 6.0417 | 0.0014 |
| Youssef Essam | 10^6 | 0.0386 | 0.0380 | 0.0358 | 0.0357 | 0.0356 | 0.0367 | 0.0014 |
| Youssef Essam | 10^7 | 0.3748 | 0.3717 | 0.3726 | 0.3760 | 0.3719 | 0.3734 | 0.0019 |
| Youssef Essam | 10^8 | 3.7441 | 3.7350 | 3.7370 | 3.7520 | 3.7428 | 3.7422 | 0.0067 |

Analysis: how time grows with size, effect of RAM, surprising results:

### Group 5: Disk / files – Program: ______ (Owner: ___ )
Language/source: ______

| Input size | Moaz Gaballah | Youssef Essam | Eslam Balbaa | Mahmoud Hussein | Mohanad Ahmed |
|---|---|---|---|---|---|
| Size 1 | | | | | |
| Size 2 | | | | | |
| Size 3 | | | | | |

---

## 3. Charts

- Time vs. input size, one line per device (for each program)
- Speedup vs. number of threads (Group 2)

(Insert images here)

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
| Youssef Essam | Group 3c (Graphics - Rotating 3D Cubes) | Prepared Group 3c program, benchmarked Group 3c & Group 4a on local device |
| Eslam Balbaa | | |
| Mahmoud Hussein | | |
| Mohanad Ahmed | | |