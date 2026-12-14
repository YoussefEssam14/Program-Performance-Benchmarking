# Computer Organization – Performance Lab (Program Performance Benchmarking)

Team members: Moaz Gaballah, Youssef Essam, Eslam Balbaa, Mahmoud Hussein, Mohanad Ahmed

## How to run (Group 4a – Memory)

```
python memory_benchmark.py
```

- Language: Python 3, source: written by the team
- Creates a list/array of 10^6, 10^7, 10^8 items and sums it
- Each size runs 5 times; the average time is printed
- Keep the laptop plugged in and close other applications

---

## 1. Device specifications

| Member | CPU | Cores | RAM | GPU | Storage (SSD/HDD) | OS |
|---|---|---|---|---|---|---|
| Moaz Gaballah | | | | | | |
| Youssef Essam | | | | | | |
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

### Group 3: Graphics – Program: ______ (Owner: ___ )
Language/source: ______

| Input size | Moaz (FPS) | Youssef (FPS) | Eslam (FPS) | Mahmoud (FPS) | Mohanad (FPS) |
|---|---|---|---|---|---|
| Size 1 | | | | | |
| Size 2 | | | | | |
| Size 3 | | | | | |

### Group 4: Memory – Program 4a: Create a large list/array and sum its elements (Owner: ___ )
Language/source: Python 3, written by the team (structure used: list / array)

| Items | Moaz Gaballah | Youssef Essam | Eslam Balbaa | Mahmoud Hussein | Mohanad Ahmed |
|---|---|---|---|---|---|
| 10^6 | | | | | |
| 10^7 | | | | | |
| 10^8 | | | | | |

Raw runs (one table per device):

| Device | Size | Run 1 | Run 2 | Run 3 | Run 4 | Run 5 | Average | Std Dev |
|---|---|---|---|---|---|---|---|---|
| Moaz Gaballah | 10^6 | | | | | | | |
| Moaz Gaballah | 10^7 | | | | | | | |
| Moaz Gaballah | 10^8 | | | | | | | |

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
| Moaz Gaballah | | |
| Youssef Essam | | |
| Eslam Balbaa | | |
| Mahmoud Hussein | | |
| Mohanad Ahmed | | |