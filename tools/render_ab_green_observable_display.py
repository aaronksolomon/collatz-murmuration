"""Render moving-lower-envelope diagnostics for AB/Green row data."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.survey_integer_near_cycles import parse_row


@dataclass(frozen=True)
class H2Point:
    """One H2 move summary."""

    removed: int
    inserted: int
    floor_bits: float
    active_log2: float
    global_log2: float
    new_well: int


@dataclass(frozen=True)
class SuppliedPoint:
    """One supplied frontier summary."""

    source_set: str
    floor: float
    mass_delay: float
    floor_bits: float
    active_log2: float
    global_log2: float
    min_defect_index: int
    new_well: int


def parse_float(text: str) -> float:
    """Parse a CSV float field, treating blanks as zero."""
    return 0.0 if text == "" else float(text)


def first_int(text: str) -> int:
    """Return the first integer in a whitespace-separated field."""
    return int(text.split()[0])


def read_h2(path: Path) -> tuple[H2Point, ...]:
    """Read H2 move table."""
    points = []
    with path.open(newline="") as handle:
        for row in csv.DictReader(handle):
            points.append(
                H2Point(
                    removed=int(row["removed_one"]),
                    inserted=int(row["inserted_one"]),
                    floor_bits=float(row["floor_loss_bits"]),
                    active_log2=parse_float(row["active_loss_log2"]),
                    global_log2=parse_float(row["global_loss_log2"]),
                    new_well=first_int(row["new_wells"]),
                )
            )
    return tuple(points)


def read_supplied(path: Path) -> tuple[SuppliedPoint, ...]:
    """Read supplied exact feature table."""
    points = []
    with path.open(newline="") as handle:
        for row in csv.DictReader(handle):
            points.append(
                SuppliedPoint(
                    source_set=f"{Path(row['source']).name}:{row['set']}",
                    floor=float(row["floor"]),
                    mass_delay=float(row["mass_delay"]),
                    floor_bits=float(row["floor_loss_bits"]),
                    active_log2=parse_float(row["active_loss_log2"]),
                    global_log2=parse_float(row["global_loss_log2"]),
                    min_defect_index=int(row["min_defect_index"]),
                    new_well=first_int(row["active_wells"]),
                )
            )
    return tuple(points)


def render_display(
    *,
    row: tuple[int, int],
    h2: tuple[H2Point, ...],
    supplied: tuple[SuppliedPoint, ...],
    output: Path,
) -> None:
    """Render the moving-lower-envelope diagnostic display."""
    import matplotlib
    import numpy as np

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    output.parent.mkdir(parents=True, exist_ok=True)
    supplied_top = sorted(supplied, key=lambda item: item.floor, reverse=True)[:18]

    fig, axes = plt.subplots(2, 2, figsize=(13, 10), dpi=180)
    fig.suptitle(f"Row ({row[0]},{row[1]}): moving lower-envelope diagnostics", fontsize=15)

    ax = axes[0, 0]
    ax.scatter(
        [point.active_log2 for point in h2],
        [point.global_log2 for point in h2],
        c=[point.floor_bits for point in h2],
        s=6,
        alpha=0.28,
        cmap="viridis",
        label="H2 moves",
    )
    ax.scatter(
        [point.active_log2 for point in supplied_top],
        [point.global_log2 for point in supplied_top],
        s=58,
        color="#ef4444",
        edgecolor="white",
        linewidth=0.8,
        label="supplied top",
        zorder=3,
    )
    max_axis = max(
        [point.global_log2 for point in h2],
        default=1,
    )
    ax.plot([0, max_axis], [0, max_axis], color="#111827", linestyle="--", linewidth=1)
    ax.set_xlabel("fixed AB-active-well loss log2")
    ax.set_ylabel("moving lower-envelope loss log2")
    ax.set_title("Fixed well misses many global losses")
    ax.grid(True, alpha=0.22)
    ax.legend(fontsize=8)

    ax = axes[0, 1]
    h2_active_zero = [point for point in h2 if point.active_log2 == 0.0]
    h2_active_pos = [point for point in h2 if point.active_log2 > 0.0]
    bins = np.linspace(0, max(point.floor_bits for point in h2), 36)
    ax.hist(
        [point.floor_bits for point in h2_active_zero],
        bins=bins,
        color="#2563eb",
        alpha=0.62,
        label="H2 active loss = 0",
    )
    ax.hist(
        [point.floor_bits for point in h2_active_pos],
        bins=bins,
        color="#f97316",
        alpha=0.55,
        label="H2 active loss > 0",
    )
    for point in supplied_top[:8]:
        ax.axvline(point.floor_bits, color="#dc2626", linewidth=1.0, alpha=0.5)
    ax.set_xlabel("multiplicative floor-loss bits")
    ax.set_ylabel("H2 count")
    ax.set_title("Floor loss survives even when fixed well is silent")
    ax.grid(True, alpha=0.22)
    ax.legend(fontsize=8)

    ax = axes[1, 0]
    ax.scatter(
        [point.new_well for point in h2],
        [point.floor_bits for point in h2],
        c=[(point.inserted - point.removed) % row[0] for point in h2],
        s=6,
        alpha=0.25,
        cmap="twilight",
        label="H2",
    )
    ax.scatter(
        [point.new_well for point in supplied_top],
        [point.floor_bits for point in supplied_top],
        s=58,
        color="#ef4444",
        edgecolor="white",
        linewidth=0.8,
        label="supplied top",
        zorder=3,
    )
    ax.set_xlabel("new active well / lower-envelope coordinate")
    ax.set_ylabel("multiplicative floor-loss bits")
    ax.set_title("Moving well is structured, not noise")
    ax.grid(True, alpha=0.22)
    ax.legend(fontsize=8)

    ax = axes[1, 1]
    ax.scatter(
        [point.mass_delay for point in supplied],
        [point.floor for point in supplied],
        c=[point.global_log2 for point in supplied],
        s=34,
        alpha=0.78,
        cmap="magma",
        edgecolor="white",
        linewidth=0.4,
    )
    ax.axhline(0.2, color="#111827", linestyle="--", linewidth=1, alpha=0.65)
    ax.axvline(0.35, color="#111827", linestyle="--", linewidth=1, alpha=0.65)
    ax.set_xlabel("mass delay")
    ax.set_ylabel("AB floor ratio")
    ax.set_title("Supplied frontier colored by lower-envelope loss")
    ax.grid(True, alpha=0.22)

    fig.tight_layout()
    fig.savefig(output)
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=parse_row, default=(317, 200))
    parser.add_argument("--h2-csv", type=Path, required=True)
    parser.add_argument("--supplied-csv", type=Path, required=True)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("working_data/ab_green_visuals/row_317_200_observable_display.png"),
    )
    args = parser.parse_args()

    render_display(
        row=args.row,
        h2=read_h2(args.h2_csv),
        supplied=read_supplied(args.supplied_csv),
        output=args.output,
    )
    print(f"rendered observable display: {args.output}")


if __name__ == "__main__":
    main()
