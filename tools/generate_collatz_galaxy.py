"""Render an outreach poster from exact, ordinary Collatz trajectories."""

from __future__ import annotations

import csv
import json
import os
from collections import Counter, defaultdict
from pathlib import Path

os.environ.setdefault("MPLCONFIGDIR", "/tmp/collatz-poster-mpl")

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.collections import LineCollection
from matplotlib.colors import LinearSegmentedColormap

OUTPUT = Path("working_data/collatz-galaxy")
LIMIT = 10_000
BG = "#060912"
INK = "#eff4ff"
MUTED = "#8e9bb6"
CYAN = "#74e5ff"
GOLD = "#ffc86a"


def trajectory(start: int) -> list[int]:
    """Use unaccelerated steps, stopping at the first 1."""
    if start < 1:
        raise ValueError("Starting value must be positive")
    values = [start]
    while values[-1] != 1:
        n = values[-1]
        values.append(n // 2 if n % 2 == 0 else 3 * n + 1)
        if len(values) > 100_000:
            raise RuntimeError(f"Trajectory cap reached for {start}")
    return values


def build_network() -> tuple[dict[int, int], Counter[int], dict[int, int]]:
    """Persist each start's metrics and each distinct edge before rendering."""
    parents: dict[int, int] = {}
    traffic: Counter[int] = Counter()
    depth = {1: 0}
    with (OUTPUT / "starts.csv").open("w") as handle:
        writer = csv.writer(handle)
        writer.writerow(["start", "steps_to_1", "peak"])
        for start in range(1, LIMIT + 1):
            values = trajectory(start)
            writer.writerow([start, len(values) - 1, max(values)])
            for index, n in enumerate(values[:-1]):
                parents[n] = values[index + 1]
                traffic[n] += 1
                depth[n] = len(values) - 1 - index
            if start % 1000 == 0:
                handle.flush()
                print(f"[data] starts={start:,}; edges={len(parents):,}", flush=True)
    with (OUTPUT / "edges.csv").open("w") as handle:
        writer = csv.writer(handle)
        writer.writerow(["number", "next_number", "path_count", "steps_to_1"])
        writer.writerows((n, p, traffic[n], depth[n]) for n, p in sorted(parents.items()))
    return parents, traffic, depth


def layout(parents: dict[int, int], depth: dict[int, int]) -> dict[int, tuple[float, float]]:
    """Assign angular sectors to subtrees; radius encodes steps remaining."""
    children: dict[int, list[int]] = defaultdict(list)
    for n, p in parents.items():
        children[p].append(n)
    mass: dict[int, float] = {}
    for n in sorted(depth, key=depth.get, reverse=True):
        mass[n] = sum(mass[c] for c in children[n]) if children[n] else 1.0
    polar: dict[int, tuple[float, float]] = {}
    pending = [(1, 0.12, 2 * np.pi - 0.12)]
    max_depth = max(depth.values())
    while pending:
        n, left, right = pending.pop()
        polar[n] = ((depth[n] / max_depth) ** 0.82, (left + right) / 2)
        ordered = sorted(children[n], key=lambda c: (mass[c], c))
        total = sum(mass[c] ** 0.72 for c in ordered)
        cursor = left
        for child in ordered:
            span = (right - left) * mass[child] ** 0.72 / total
            pending.append((child, cursor, cursor + span))
            cursor += span
    return polar


def edge_curve(a: tuple[float, float], b: tuple[float, float]) -> np.ndarray:
    t = np.linspace(0, 1, 12)
    radius = a[0] + (b[0] - a[0]) * t
    angle = a[1] + (b[1] - a[1]) * (3 * t**2 - 2 * t**3)
    return np.column_stack((radius * np.cos(angle), radius * np.sin(angle)))


def draw_network(fig: plt.Figure, parents: dict, traffic: Counter, depth: dict) -> None:
    ax = fig.add_axes([0.015, 0.285, 0.97, 0.59])
    ax.set_aspect("equal")
    ax.set(xlim=(-1.03, 1.03), ylim=(-1.03, 1.03))
    ax.axis("off")
    polar = layout(parents, depth)
    cmap = LinearSegmentedColormap.from_list("galaxy", ["#7665d8", "#5e97e5", "#79dded", "#ffe2a1"])
    nodes = sorted(parents, key=lambda n: traffic[n])
    segments = [edge_curve(polar[parents[n]], polar[n]) for n in nodes]
    max_depth = max(depth.values())
    colors = cmap([depth[n] / max_depth for n in nodes])
    widths = np.array([0.34 + 0.25 * np.log10(traffic[n] + 1) for n in nodes])
    for multiplier, alpha in [(10, 0.025), (4, 0.07), (1, 0.90)]:
        ax.add_collection(LineCollection(segments, colors=colors, linewidths=widths * multiplier, alpha=alpha))
    for start, color in [(27, GOLD), (26, CYAN)]:
        path = trajectory(start)
        highlighted = [edge_curve(polar[b], polar[a]) for a, b in zip(path, path[1:])]
        for width, alpha in [(5, 0.09), (1.0, 0.95)]:
            ax.add_collection(LineCollection(highlighted, colors=color, linewidths=width, alpha=alpha))
        radius, angle = polar[start]
        x, y = radius * np.cos(angle), radius * np.sin(angle)
        ax.scatter([x], [y], s=16, color=color, zorder=10)
        ax.annotate(
            str(start),
            (x, y),
            xytext=(12, 10) if start == 27 else (-35, 18),
            textcoords="offset points",
            color=color,
            fontsize=12,
            fontweight="bold",
            arrowprops={"arrowstyle": "-", "color": color, "lw": 0.6},
        )
    ax.scatter([0], [0], s=40, color=INK, zorder=11)
    ax.annotate("1", (0, 0), xytext=(12, -18), textcoords="offset points", color=INK, fontsize=11)


def draw_comparison(fig: plt.Figure) -> None:
    fig.text(0.075, 0.263, "ONE NUMBER APART. WORLDS APART.", color=INK, fontsize=16, fontweight="bold")
    fig.text(0.075, 0.236, "26", color=CYAN, fontsize=27, fontweight="bold")
    fig.text(0.15, 0.238, "10 steps  /  peak 40", color=CYAN, fontsize=12)
    fig.text(0.52, 0.236, "27", color=GOLD, fontsize=27, fontweight="bold")
    fig.text(0.595, 0.238, "111 steps  /  peak 9,232", color=GOLD, fontsize=12)
    ax = fig.add_axes([0.075, 0.118, 0.85, 0.094], facecolor=BG)
    for start, color in [(27, GOLD), (26, CYAN)]:
        values = trajectory(start)
        ax.plot(range(len(values)), values, color=color, lw=1.5)
        ax.scatter([len(values) - 1], [1], s=14, color=color, zorder=4)
    ax.set_yscale("log", base=10)
    ax.set(xlim=(0, 113), ylim=(0.7, 18_000), yticks=[1, 100, 10_000], xticks=[0, 25, 50, 75, 100])
    ax.set_yticklabels(["1", "100", "10,000"])
    ax.tick_params(colors=MUTED, labelsize=8, length=0, pad=7)
    ax.grid(axis="y", color="#293144", lw=0.5)
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.set_xlabel("STEPS TAKEN", color=MUTED, fontsize=8, labelpad=8)
    ax.text(0, 1.12, "NUMBER VALUE · LOG SCALE", transform=ax.transAxes, color=MUTED, fontsize=8)


def main() -> None:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    if (len(trajectory(26)) - 1, max(trajectory(26)), len(trajectory(27)) - 1, max(trajectory(27))) != (
        10,
        40,
        111,
        9232,
    ):
        raise RuntimeError("Reference trajectories failed validation")
    parents, traffic, depth = build_network()
    for n, p in parents.items():
        if p != (n // 2 if n % 2 == 0 else 3 * n + 1) or depth[n] != depth[p] + 1:
            raise RuntimeError(f"Invalid graph edge: {n} -> {p}")
    print("[render] Exact edges validated; composing poster", flush=True)
    plt.rcParams.update({"font.family": "DejaVu Sans", "savefig.facecolor": BG})
    fig = plt.figure(figsize=(12, 16), facecolor=BG)
    fig.text(
        0.075, 0.952, "M A T H E M A T I C S   /   E X P L O R E   T H E   U N E X P E C T E D", color=MUTED, fontsize=9
    )
    fig.text(0.07, 0.908, "THE COLLATZ GALAXY", color=INK, fontsize=37, fontweight="bold")
    fig.text(
        0.075, 0.878, "10,000 starting numbers. Two rules. One extraordinary journey.", color="#bdc9df", fontsize=13
    )
    fig.text(0.075, 0.848, "EVEN  →  DIVIDE BY 2", color=CYAN, fontsize=10, fontweight="bold")
    fig.text(0.47, 0.848, "ODD  →  MULTIPLY BY 3, ADD 1", color=GOLD, fontsize=10, fontweight="bold")
    draw_network(fig, parents, traffic, depth)
    fig.text(
        0.075,
        0.304,
        "FOLLOW THE BRANCHES INWARD. EVERY DISPLAYED PATH REACHES 1.",
        color=INK,
        fontsize=10,
        fontweight="bold",
    )
    fig.text(
        0.075,
        0.286,
        "Shared routes glow brighter. Outer branches have more steps left to travel.",
        color=MUTED,
        fontsize=9,
    )
    draw_comparison(fig)
    fig.text(0.075, 0.053, "THE LOOP AT THE END   1 → 4 → 2 → 1", color=INK, fontsize=10, fontweight="bold")
    fig.text(
        0.075,
        0.035,
        "Starts 1–10,000; exact ordinary Collatz steps, drawn up to the first 1. Artistic angular layout.",
        color=MUTED,
        fontsize=8,
    )
    fig.text(
        0.075,
        0.023,
        "This finite picture does not prove the claim for all positive integers.  /  PROTOTYPE 01",
        color=MUTED,
        fontsize=8,
    )
    for name, dpi in [("collatz-galaxy.png", 240), ("collatz-galaxy-preview.png", 90)]:
        destination = OUTPUT / name
        fig.savefig(destination, dpi=dpi)
        print(f"[saved] {destination}", flush=True)
    plt.close(fig)
    stats = {
        "starts": LIMIT,
        "nodes": len(depth),
        "edges": len(parents),
        "max_steps": max(depth.values()),
        "status": "complete",
        "validation": "all edges and depth differences checked; 26 and 27 reference checks passed",
    }
    (OUTPUT / "statistics.json").write_text(json.dumps(stats, indent=2) + "\n")
    print(json.dumps(stats), flush=True)


if __name__ == "__main__":
    main()
