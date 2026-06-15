"""Render H2 AB/Green heatmaps from an H2 move CSV."""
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

from tools.survey_integer_near_cycles import parse_row


def read_h2_csv(path: Path) -> tuple[dict[str, str], ...]:
    """Read H2 CSV rows."""
    with path.open(newline="") as handle:
        return tuple(csv.DictReader(handle))


def render_heatmap(
    rows: tuple[dict[str, str], ...],
    *,
    row: tuple[int, int],
    metric: str,
    title: str,
    output: Path,
) -> None:
    """Render one sparse H2 heatmap."""
    import matplotlib
    import numpy as np

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    length, _odd_steps = row
    matrix = np.full((length, length), np.nan)
    for item in rows:
        removed = int(item["removed_one"])
        inserted = int(item["inserted_one"])
        matrix[removed, inserted] = float(item[metric])

    output.parent.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(8.5, 7.5), dpi=180)
    image = ax.imshow(matrix, origin="lower", aspect="auto", cmap="magma")
    ax.set_xlabel("inserted one position q")
    ax.set_ylabel("removed one position p")
    ax.set_title(title)
    colorbar = fig.colorbar(image, ax=ax, shrink=0.86)
    colorbar.set_label(metric)
    fig.tight_layout()
    fig.savefig(output)
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=parse_row, default=(317, 200))
    parser.add_argument("--h2-csv", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, default=Path("working_data/ab_green_visuals"))
    args = parser.parse_args()

    rows = read_h2_csv(args.h2_csv)
    prefix = f"row_{args.row[0]}_{args.row[1]}"
    render_heatmap(
        rows,
        row=args.row,
        metric="floor_loss_bits",
        title=f"Row ({args.row[0]},{args.row[1]}): H2 global floor loss",
        output=args.output_dir / f"{prefix}_h2_floor_loss_heatmap.png",
    )
    render_heatmap(
        rows,
        row=args.row,
        metric="active_loss_log2",
        title=f"Row ({args.row[0]},{args.row[1]}): H2 AB-active-well loss",
        output=args.output_dir / f"{prefix}_h2_active_loss_heatmap.png",
    )
    print(f"rendered H2 heatmaps to {args.output_dir}")


if __name__ == "__main__":
    main()
