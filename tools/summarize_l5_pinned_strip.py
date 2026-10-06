"""Summarize parent-level L5 pinned strip candidates in ridge-basin CSVs."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path
from statistics import median


def profile(values: list[float]) -> str:
    """Return min/q50/top for floats."""
    if not values:
        return "-"
    ordered = sorted(values)
    return f"{ordered[0]:.6g}/{median(ordered):.6g}/{ordered[-1]:.6g}"


def summarize(path: Path) -> None:
    """Print a Markdown summary for one ridge-basin CSV."""
    with path.open() as handle:
        rows = list(csv.DictReader(handle))
    high_suffix = [row for row in rows if int(row["high_suffix_escape"])]
    scale_pass = [row for row in rows if int(row["scale_gate_pass"])]
    lower_witness = [row for row in rows if int(row["lambda_out_pass"])]
    residual = [
        row
        for row in rows
        if int(row["high_suffix_escape"]) and int(row["scale_gate_pass"]) and not int(row["lambda_out_pass"])
    ]
    high_and_scale = [row for row in rows if int(row["high_suffix_escape"]) and int(row["scale_gate_pass"])]
    high_qmin_minus_u = [float(row["q_min_over_ab_floor"]) - 1.0 for row in high_suffix]
    scale_suffix_minus_u = [float(row["suffix_min_q_over_ab_floor"]) - 1.0 for row in scale_pass]
    strip_width = [
        float(row["q_min_over_ab_floor"]) - (0.15 + float(row["ridge_basin_out_ab_height"]) - 10 / int(row["length"]))
        for row in residual
    ]
    print(f"## `{path}`")
    print()
    print(f"- rows: `{len(rows)}`")
    print(f"- high suffix: `{len(high_suffix)}`")
    print(f"- scale pass: `{len(scale_pass)}`")
    print(f"- outside lower-fence witnesses: `{len(lower_witness)}`")
    print(f"- high suffix and scale pass: `{len(high_and_scale)}`")
    print(f"- pinned strip residual candidates: `{len(residual)}`")
    print(f"- high-suffix `q_min/m_A-U` min/q50/top: `{profile(high_qmin_minus_u)}`")
    print(f"- scale-pass `suffix_min/m_A-U` min/q50/top: `{profile(scale_suffix_minus_u)}`")
    print(f"- residual lower-strip slack min/q50/top: `{profile(strip_width)}`")
    print()


def main() -> None:
    """Run the pinned strip summary."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="+", type=Path)
    args = parser.parse_args()
    print("# L5 Pinned Strip Summary")
    print()
    for path in args.csv:
        summarize(path)


if __name__ == "__main__":
    main()
