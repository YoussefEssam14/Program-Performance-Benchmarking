"""Regenerate all benchmark charts in charts/ directly from README.md tables.

Run from the repository root:
    py charts/generate_charts.py
Requires matplotlib (`py -m pip install matplotlib`).
"""

from pathlib import Path
import re
import sys

try:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.ticker import FuncFormatter
except ImportError:
    sys.exit("matplotlib is not installed. Run: py -m pip install matplotlib")

CHARTS_DIR = Path(__file__).resolve().parent
README_PATH = CHARTS_DIR.parent / "README.md"

MEMBERS = [
    ("moaz", "Moaz Gaballah", "#2563eb", "s"),
    ("youssef", "Youssef Essam", "#16a34a", "o"),
    ("eslam", "Eslam Balbaa", "#ea580c", "^"),
    ("mahmoud", "Mahmoud Hussein", "#9333ea", "D"),
    ("mohanad", "Mohanad Ahmed", "#e11d48", "v"),
]


def parse_first_number(cell: str):
    match = re.match(r"^\s*([0-9]+(?:\.[0-9]+)?)", cell)
    return float(match.group(1)) if match else None


def parse_section_table(readme_text: str, heading_prefix: str):
    """Extract (row_labels, data_by_member_key) from the first table under a heading."""
    lines = readme_text.splitlines()
    start_idx = None
    for idx, line in enumerate(lines):
        if line.startswith(heading_prefix):
            start_idx = idx + 1
            break
    if start_idx is None:
        raise ValueError(f"Heading not found in README.md: {heading_prefix}")

    table_lines = []
    for line in lines[start_idx:]:
        stripped = line.strip()
        if stripped.startswith("|"):
            table_lines.append(stripped)
        elif table_lines:
            break

    if len(table_lines) < 3:
        raise ValueError(f"Table under '{heading_prefix}' is incomplete.")

    headers = [cell.strip().lower() for cell in table_lines[0].strip("|").split("|")]
    col_map = {}
    for col_idx, header in enumerate(headers[1:], start=1):
        for key, _, _, _ in MEMBERS:
            if key in header:
                col_map[key] = col_idx
                break

    row_labels = []
    data = {key: [] for key, _, _, _ in MEMBERS}
    for row_line in table_lines[2:]:  # skip separator row
        cells = [cell.strip() for cell in row_line.strip("|").split("|")]
        row_labels.append(cells[0])
        for key, _, _, _ in MEMBERS:
            idx = col_map.get(key)
            val = parse_first_number(cells[idx]) if idx is not None and idx < len(cells) else None
            data[key].append(val)

    return row_labels, data


def format_log_tick(val, _pos):
    if val <= 0:
        return ""
    if val >= 1 and abs(val - round(val)) < 1e-9:
        return f"{int(round(val))}"
    return f"{val:g}"


def format_x_label(label: str) -> str:
    match = re.fullmatch(r"10\^(\d+)", label.strip())
    if match:
        return rf"$10^{{{match.group(1)}}}$"
    return label


def style_axes(ax, title: str, xlabel: str, ylabel: str, y_log: bool = False):
    ax.set_title(title, fontsize=13, fontweight="bold", pad=12)
    ax.set_xlabel(xlabel, fontsize=10, labelpad=8)
    ax.set_ylabel(ylabel, fontsize=10, labelpad=8)
    if y_log:
        ax.set_yscale("log")
        ax.yaxis.set_major_formatter(FuncFormatter(format_log_tick))
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#4b5563")
    ax.spines["bottom"].set_color("#4b5563")
    ax.tick_params(axis="both", colors="#374151", labelsize=9.5)
    ax.grid(True, which="major", linestyle=":", linewidth=0.7, color="#d1d5db")


def plot_series_chart(
    filename: str,
    title: str,
    xlabel: str,
    ylabel: str,
    row_labels,
    data,
    y_log: bool = True,
    y_limits=None,
    y_ticks=None,
    legend_loc: str = "best",
):
    fig, ax = plt.subplots(figsize=(9, 5), dpi=150)
    x_positions = list(range(len(row_labels)))
    x_labels = [format_x_label(lbl) for lbl in row_labels]

    for key, display_name, color, marker in MEMBERS:
        xs = [x for x, val in zip(x_positions, data[key]) if val is not None]
        ys = [val for val in data[key] if val is not None]
        if not ys:
            continue
        ax.plot(
            xs,
            ys,
            label=display_name,
            color=color,
            marker=marker,
            linewidth=2.0,
            markersize=7,
            zorder=3,
        )

    ax.set_xticks(x_positions)
    ax.set_xticklabels(x_labels)
    style_axes(ax, title, xlabel, ylabel, y_log=y_log)
    if y_limits is not None:
        ax.set_ylim(*y_limits)
    if y_ticks is not None:
        ax.set_yticks(y_ticks)
    ax.legend(
        frameon=True,
        facecolor="white",
        edgecolor="#d1d5db",
        fontsize=9.5,
        loc=legend_loc,
        markerfirst=False,
    )
    fig.tight_layout()
    out_path = CHARTS_DIR / filename
    fig.savefig(out_path, dpi=150, facecolor="white")
    plt.close(fig)
    print(f"Saved {out_path.name}")


def plot_group2_speedup(row_labels, data):
    workers = [int(lbl) for lbl in row_labels]
    fig, ax = plt.subplots(figsize=(9, 5), dpi=150)

    # Ideal linear speedup reference line
    ax.plot(
        workers,
        workers,
        label="Ideal (linear)",
        color="#6b7280",
        linestyle="--",
        linewidth=1.5,
        zorder=2,
    )

    max_y = max(workers)
    for key, display_name, color, marker in MEMBERS:
        values = data[key]
        if not values or values[0] is None:
            continue
        t1 = values[0]
        xs = []
        speedups = []
        for w, t in zip(workers, values):
            if t is not None and t > 0:
                sp = t1 / t
                xs.append(w)
                speedups.append(sp)
                max_y = max(max_y, sp)
        if not speedups:
            continue
        ax.plot(
            xs,
            speedups,
            label=display_name,
            color=color,
            marker=marker,
            linewidth=2.0,
            markersize=7,
            zorder=3,
        )

    ax.set_xticks(workers)
    ax.set_xticklabels([str(w) for w in workers])
    ax.set_ylim(0, max_y * 1.1)
    style_axes(
        ax,
        "Group 2b: Parallel Prime Counting (Speedup vs. Workers)",
        "Number of Worker Processes",
        "Speedup (T1 / Tn)",
        y_log=False,
    )
    ax.legend(
        frameon=True,
        facecolor="white",
        edgecolor="#d1d5db",
        fontsize=9.5,
        loc="upper left",
        markerfirst=False,
    )
    fig.tight_layout()
    out_path = CHARTS_DIR / "group2b_parallel_speedup.png"
    fig.savefig(out_path, dpi=150, facecolor="white")
    plt.close(fig)
    print(f"Saved {out_path.name}")


def main():
    readme_text = README_PATH.read_text(encoding="utf-8")

    g1_labels, g1_data = parse_section_table(readme_text, "### Group 1:")
    plot_series_chart(
        "group1a_cpu_primes.png",
        "Group 1a: CPU Prime Counting (Time vs. Input Size)",
        "Input Size (N)",
        "Average Time (s, log scale)",
        g1_labels,
        g1_data,
        y_log=True,
        y_limits=(0.01, 100),
        y_ticks=[0.01, 0.1, 1, 10, 100],
        legend_loc="upper left",
    )

    g2_labels, g2_data = parse_section_table(readme_text, "### Group 2:")
    plot_group2_speedup(g2_labels, g2_data)

    g3_labels, g3_data = parse_section_table(readme_text, "### Group 3:")
    plot_series_chart(
        "group3c_graphics_cubes.png",
        "Group 3c: Graphics Rotating 3D Cubes (FPS vs. Input Size)",
        "Number of Cubes",
        "Average Frame Rate (FPS, log scale)",
        g3_labels,
        g3_data,
        y_log=True,
        y_limits=(1, 10000),
        y_ticks=[1, 10, 100, 1000, 10000],
        legend_loc="upper right",
    )

    g4_labels, g4_data = parse_section_table(readme_text, "### Group 4:")
    plot_series_chart(
        "group4a_memory_array_sum.png",
        "Group 4a: Memory Array Sum (Time vs. Input Size)",
        "Number of Items",
        "Average Time (s, log scale)",
        g4_labels,
        g4_data,
        y_log=True,
        y_limits=(0.01, 100),
        y_ticks=[0.01, 0.1, 1, 10, 100],
        legend_loc="upper left",
    )

    g5_labels, g5_data = parse_section_table(readme_text, "### Group 5:")
    plot_series_chart(
        "group5a_disk_io.png",
        "Group 5a: Disk File Write and Read (Total Time vs. File Size)",
        "File Size",
        "Average Total Time (s, log scale)",
        g5_labels,
        g5_data,
        y_log=True,
        y_limits=(0.01, 10),
        y_ticks=[0.01, 0.1, 1, 10],
        legend_loc="upper left",
    )


if __name__ == "__main__":
    main()
