"""Render H4 feature-scan summaries."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from collections import defaultdict
from math import isfinite
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()


def read_rows(path: Path) -> tuple[dict[str, str], ...]:
    """Read feature-scan rows."""
    with path.open(newline="") as handle:
        return tuple(csv.DictReader(handle))


def parse_float(row: dict[str, str], key: str) -> float:
    """Parse a float field."""
    return float(row[key])


def bucket(value: int, width: int) -> str:
    """Return integer bucket label."""
    start = width * (value // width)
    return f"{start}-{start + width - 1}"


def bad(row: dict[str, str]) -> bool:
    """Return whether a row is invalid or high-error."""
    return row["status"] in {"invalid", "high_error"}


def bad_rate_by_bucket(
    rows: tuple[dict[str, str], ...],
    *,
    key: str,
    width: int,
    min_count: int,
) -> tuple[tuple[str, float, int], ...]:
    """Return bad rates by integer bucket."""
    grouped: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        grouped[bucket(int(row[key]), width)].append(row)
    values = []
    for label, group in grouped.items():
        if len(group) >= min_count:
            values.append((label, sum(bad(row) for row in group) / len(group), len(group)))
    return tuple(sorted(values, key=lambda item: int(item[0].split("-", maxsplit=1)[0])))


def render(rows: tuple[dict[str, str], ...], *, output: Path) -> None:
    """Render feature-scan display."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    output.parent.mkdir(parents=True, exist_ok=True)
    colors = {
        "ordinary": "#64748b",
        "high_error": "#f97316",
        "invalid": "#dc2626",
        "well_miss": "#2563eb",
    }
    finite_rows = [
        row
        for row in rows
        if isfinite(parse_float(row, "predicted_floor_margin_bits"))
        and isfinite(parse_float(row, "correction_at_predicted_well_bits"))
    ]

    fig, axes = plt.subplots(2, 2, figsize=(12.5, 8.5), dpi=180)
    fig.suptitle("Row (317,200): H4 missing-correction feature scan", fontsize=14)

    ax = axes[0][0]
    for status, color in colors.items():
        group = [row for row in finite_rows if row["status"] == status]
        ax.scatter(
            [parse_float(row, "predicted_floor_margin_bits") for row in group],
            [parse_float(row, "correction_at_predicted_well_bits") for row in group],
            s=18,
            alpha=0.75,
            label=status,
            color=color,
            edgecolors="none",
        )
    ax.set_xlabel("predicted floor margin (bits)")
    ax.set_ylabel("correction at predicted well (bits)")
    ax.set_title("Barrier/correction at moving minimum")
    ax.grid(True, alpha=0.25)
    ax.legend(frameon=False, fontsize=8)

    ax = axes[0][1]
    for status, color in colors.items():
        group = [row for row in finite_rows if row["status"] == status]
        ax.scatter(
            [int(row["lowering_overlap_near_predicted_well"]) for row in group],
            [abs(parse_float(row, "error_bits")) for row in group],
            s=18,
            alpha=0.75,
            label=status,
            color=color,
            edgecolors="none",
        )
    ax.set_xlabel("H2 lowering-overlap count near predicted well")
    ax.set_ylabel("absolute error (bits)")
    ax.set_title("Overlap near moving minimum")
    ax.grid(True, alpha=0.25)

    ax = axes[1][0]
    overlap_groups: dict[int, list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        overlap_groups[int(row["lowering_overlap_near_predicted_well"])].append(row)
    labels = sorted(overlap_groups)
    overlap_rates = [
        sum(bad(row) for row in overlap_groups[label]) / len(overlap_groups[label])
        for label in labels
    ]
    ax.bar(
        [str(label) for label in labels],
        overlap_rates,
        color="#0f766e",
    )
    ax.set_xlabel("lowering-overlap near predicted well")
    ax.set_ylabel("bad rate")
    ax.set_ylim(0, 1)
    ax.set_title("Bad rate by local overlap")
    ax.grid(True, axis="y", alpha=0.25)

    ax = axes[1][1]
    sep_rates = bad_rate_by_bucket(rows, key="h2_well_sep", width=8, min_count=8)
    ax.bar(
        [label for label, _rate, _count in sep_rates],
        [rate for _label, rate, _count in sep_rates],
        color="#9333ea",
    )
    ax.set_xlabel("H2 well separation bucket")
    ax.set_ylabel("bad rate")
    ax.set_ylim(0, 1)
    ax.set_title("Bad rate by paired H2 well separation")
    ax.tick_params(axis="x", rotation=45)
    ax.grid(True, axis="y", alpha=0.25)

    fig.tight_layout()
    fig.savefig(output)
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, required=True)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("working_data/ab_green_visuals/row_317_200_h4_feature_scan.png"),
    )
    args = parser.parse_args()
    render(read_rows(args.csv), output=args.output)
    print(f"rendered H4 feature-scan display: {args.output}")


if __name__ == "__main__":
    main()
