"""Render H4 lower-envelope superposition diagnostics."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from math import isfinite
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()


@dataclass(frozen=True)
class H4Point:
    """One H4 superposition point."""

    exact: float
    predicted: float
    error: float
    exact_well: int
    predicted_well: int
    residual_linf: float


def read_points(path: Path) -> tuple[H4Point, ...]:
    """Read H4 superposition CSV."""
    points = []
    with path.open(newline="") as handle:
        for row in csv.DictReader(handle):
            points.append(
                H4Point(
                    exact=float(row["exact_loss_bits"]),
                    predicted=float(row["predicted_loss_bits"]),
                    error=float(row["error_bits"]),
                    exact_well=int(row["exact_well"]),
                    predicted_well=int(row["predicted_well"]),
                    residual_linf=float(row["response_linf_log2"]),
                )
            )
    return tuple(points)


def render(points: tuple[H4Point, ...], *, output: Path) -> None:
    """Render H4 diagnostic display."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    finite = [point for point in points if isfinite(point.predicted)]
    invalid = [point for point in points if not isfinite(point.predicted)]
    output.parent.mkdir(parents=True, exist_ok=True)

    fig, axes = plt.subplots(1, 3, figsize=(15, 4.8), dpi=180)
    fig.suptitle("Row (317,200): H4 lower-envelope superposition", fontsize=14)

    ax = axes[0]
    ax.scatter(
        [point.exact for point in finite],
        [point.predicted for point in finite],
        c=[abs(point.error) for point in finite],
        s=18,
        alpha=0.75,
        cmap="viridis",
    )
    max_axis = max([point.exact for point in finite] + [point.predicted for point in finite])
    ax.plot([0, max_axis], [0, max_axis], color="#111827", linestyle="--", linewidth=1)
    ax.set_xlabel("exact lower-envelope loss bits")
    ax.set_ylabel("H2-superposed prediction bits")
    ax.set_title("Finite predictions")
    ax.grid(True, alpha=0.25)

    ax = axes[1]
    ax.hist([point.error for point in finite], bins=40, color="#2563eb", alpha=0.72)
    ax.axvline(0, color="#111827", linestyle="--", linewidth=1)
    ax.set_xlabel("prediction error bits")
    ax.set_ylabel("count")
    ax.set_title(f"Finite errors; invalid={len(invalid)}")
    ax.grid(True, alpha=0.25)

    ax = axes[2]
    ax.scatter(
        [point.exact_well for point in finite],
        [point.predicted_well for point in finite],
        c=[abs(point.error) for point in finite],
        s=16,
        alpha=0.7,
        cmap="magma",
    )
    ax.set_xlabel("exact active well")
    ax.set_ylabel("predicted active well")
    ax.set_title("Well prediction")
    ax.grid(True, alpha=0.25)

    fig.tight_layout()
    fig.savefig(output)
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, required=True)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("working_data/ab_green_visuals/row_317_200_h4_superposition.png"),
    )
    args = parser.parse_args()
    render(read_points(args.csv), output=args.output)
    print(f"rendered H4 superposition display: {args.output}")


if __name__ == "__main__":
    main()
