"""Render multi-coordinate integer-cone frontier diagnostics."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()


def read_rows(path: Path) -> tuple[dict[str, str], ...]:
    """Read frontier rows."""
    with path.open(newline="") as handle:
        return tuple(csv.DictReader(handle))


def parse_float(row: dict[str, str], key: str) -> float:
    """Parse a float field."""
    return float(row[key])


def render(rows: tuple[dict[str, str], ...], *, output: Path) -> None:
    """Render frontier diagnostics."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    output.parent.mkdir(parents=True, exist_ok=True)
    colors = {
        "ab_local_top_floor": "#9333ea",
        "cyclic_matched": "#0f766e",
    }

    fig, axes = plt.subplots(1, 3, figsize=(14.5, 4.4), dpi=180)
    fig.suptitle("Integer-supplied words: multi-coordinate frontier test", fontsize=14)

    for group in sorted({row["control_group"] for row in rows}):
        selected = [row for row in rows if row["control_group"] == group]
        color = colors.get(group, "#334155")
        marker = "x" if group == "ab_local_top_floor" else "o"
        axes[0].scatter(
            [parse_float(row, "floor_ratio") for row in selected],
            [parse_float(row, "joint_mean_percentile") for row in selected],
            s=18,
            alpha=0.75,
            color=color,
            marker=marker,
            label=group,
        )
        axes[1].scatter(
            [parse_float(row, "green_loss_low_percentile") for row in selected],
            [parse_float(row, "mass_delay_low_percentile") for row in selected],
            s=18,
            alpha=0.75,
            color=color,
            marker=marker,
            label=group,
        )
        axes[2].scatter(
            [parse_float(row, "local_minima_high_percentile") for row in selected],
            [parse_float(row, "well_distance_low_percentile") for row in selected],
            s=18,
            alpha=0.75,
            color=color,
            marker=marker,
            label=group,
        )

    axes[0].set_xlabel("AB floor ratio")
    axes[0].set_ylabel("joint mean percentile")
    axes[0].set_title("Joint frontier score")
    axes[1].set_xlabel("Green loss low percentile")
    axes[1].set_ylabel("mass delay low percentile")
    axes[1].set_title("Green/mass frontier")
    axes[2].set_xlabel("local-minimum high percentile")
    axes[2].set_ylabel("moving-well low-distance percentile")
    axes[2].set_title("pressure / moving-well geometry")

    for ax in axes:
        ax.grid(True, alpha=0.25)
    axes[0].legend(frameon=False, fontsize=8)
    fig.tight_layout()
    fig.savefig(output)
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, required=True)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("working_data/ab_green_visuals/integer_cone_frontier.png"),
    )
    args = parser.parse_args()
    render(read_rows(args.csv), output=args.output)
    print(f"rendered integer-cone frontier display: {args.output}")


if __name__ == "__main__":
    main()
