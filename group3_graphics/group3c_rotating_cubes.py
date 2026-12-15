# Group 3 - Program C: rotating 3D cubes; measure FPS
import math
import random
import statistics
import time
import tkinter as tk

SIZES = [10, 100, 1000]
RUNS = 5
DURATION = 3.0  # seconds per run
WIDTH, HEIGHT = 800, 600
FOV = 400

VERTICES = [
    (-1, -1, -1), (1, -1, -1), (1, 1, -1), (-1, 1, -1),
    (-1, -1,  1), (1, -1,  1), (1, 1,  1), (-1, 1,  1),
]

EDGES = [
    (0, 1), (1, 2), (2, 3), (3, 0),
    (4, 5), (5, 6), (6, 7), (7, 4),
    (0, 4), (1, 5), (2, 6), (3, 7),
]

COLORS = ["#00d2ff", "#ff6b6b", "#51cf66", "#fcc419", "#cc5de8", "#ff922b"]


def make_cubes(n, rng):
    cubes = []
    for i in range(n):
        cx = rng.uniform(-12, 12)
        cy = rng.uniform(-9, 9)
        cz = rng.uniform(10, 35)
        ax = rng.uniform(0, math.tau)
        ay = rng.uniform(0, math.tau)
        az = rng.uniform(0, math.tau)
        vx = rng.uniform(0.8, 2.5)
        vy = rng.uniform(0.8, 2.5)
        vz = rng.uniform(0.8, 2.5)
        color = COLORS[i % len(COLORS)]
        cubes.append([cx, cy, cz, ax, ay, az, vx, vy, vz, color])
    return cubes


def run_benchmark(canvas, root, n, duration):
    rng = random.Random(42)
    cubes = make_cubes(n, rng)

    canvas.delete("all")
    line_ids = []
    for cube in cubes:
        color = cube[9]
        cube_lines = [canvas.create_line(0, 0, 0, 0, fill=color, width=1) for _ in EDGES]
        line_ids.append(cube_lines)

    hud = canvas.create_text(
        10, 10, anchor="nw", fill="white", font=("monospace", 12), text=""
    )

    frames = 0
    start = time.perf_counter()
    prev = start
    half_w = WIDTH / 2
    half_h = HEIGHT / 2

    while True:
        now = time.perf_counter()
        dt = now - prev
        prev = now
        elapsed = now - start
        if elapsed >= duration and frames > 0:
            break

        for idx, cube in enumerate(cubes):
            cx, cy, cz, ax, ay, az, vx, vy, vz, _ = cube
            ax += vx * dt
            ay += vy * dt
            az += vz * dt
            cube[3], cube[4], cube[5] = ax, ay, az

            sx_sin, sx_cos = math.sin(ax), math.cos(ax)
            sy_sin, sy_cos = math.sin(ay), math.cos(ay)
            sz_sin, sz_cos = math.sin(az), math.cos(az)

            projected = []
            for vx0, vy0, vz0 in VERTICES:
                # Rotate X
                y1 = vy0 * sx_cos - vz0 * sx_sin
                z1 = vy0 * sx_sin + vz0 * sx_cos
                x1 = vx0
                # Rotate Y
                x2 = x1 * sy_cos + z1 * sy_sin
                z2 = -x1 * sy_sin + z1 * sy_cos
                y2 = y1
                # Rotate Z
                x3 = x2 * sz_cos - y2 * sz_sin
                y3 = x2 * sz_sin + y2 * sz_cos
                z3 = z2 + cz

                scale = FOV / max(z3, 0.1)
                px = half_w + (x3 + cx) * scale
                py = half_h + (y3 + cy) * scale
                projected.append((px, py))

            cube_lines = line_ids[idx]
            for e_idx, (a, b) in enumerate(EDGES):
                x0, y0 = projected[a]
                x1, y1 = projected[b]
                canvas.coords(cube_lines[e_idx], x0, y0, x1, y1)

        frames += 1
        fps_now = frames / max(elapsed, 1e-6)
        canvas.itemconfig(hud, text=f"Cubes: {n} | Frame: {frames} | FPS: {fps_now:.1f}")
        root.update()

    total_time = time.perf_counter() - start
    return frames / total_time, frames, total_time


def main():
    root = tk.Tk()
    root.title("Group 3c - Rotating 3D Cubes Benchmark")
    root.resizable(False, False)
    canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="#111111", highlightthickness=0)
    canvas.pack()

    try:
        for n in SIZES:
            print(f"\n=== n = {n:,} cubes ===", flush=True)
            fps_list = []
            for run in range(1, RUNS + 1):
                fps, frames, elapsed = run_benchmark(canvas, root, n, DURATION)
                fps_list.append(fps)
                print(f"Run {run}: {fps:.2f} FPS ({frames} frames in {elapsed:.2f} s)", flush=True)
            print(f"Average : {statistics.mean(fps_list):.2f} FPS", flush=True)
            print(f"Std dev : {statistics.stdev(fps_list):.2f} FPS", flush=True)
    finally:
        root.destroy()


if __name__ == "__main__":
    main()
