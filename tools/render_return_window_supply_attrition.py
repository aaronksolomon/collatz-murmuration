"""Render compact visuals for return-window supply attrition summaries."""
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

import matplotlib.pyplot as plt


@dataclass(frozen=True)
class Summary:
    """One attrition summary row."""

    row: tuple[int, int]
    group: str
    entry_cap: float
    min_return_bits: float
    total: int
    danger_count: int
    danger_entry_q_count: int
    danger_entry_min: float


def parse_float(text: str) -> float:
    """Parse a possibly nan/inf float."""
    try:
        return float(text)
    except ValueError:
        return float("nan")


def read_summaries(paths: tuple[Path, ...]) -> tuple[Summary, ...]:
    """Read summary CSV files."""
    summaries = []
    for path in paths:
        with path.open(newline="") as handle:
            for row in csv.DictReader(handle):
                summaries.append(
                    Summary(
                        row=(int(row["length"]), int(row["odd_steps"])),
                        group=row["group"],
                        entry_cap=float(row["entry_cap"]),
                        min_return_bits=float(row["min_return_bits"]),
                        total=int(row["total"]),
                        danger_count=int(row["danger_count"]),
                        danger_entry_q_count=int(row["danger_entry_q_count"]),
                        danger_entry_min=parse_float(row["danger_entry_min"]),
                    )
                )
    return tuple(summaries)


def palette(groups: tuple[str, ...]) -> dict[str, str]:
    """Return stable colors for source groups."""
    colors = {
        "supplied": "#0072B2",
        "ab": "#000000",
        "ab-local": "#D55E00",
        "random": "#009E73",
    }
    fallback = plt.get_cmap("tab10").colors
    return {
        group: colors.get(group, fallback[index % len(fallback)])
        for index, group in enumerate(groups)
    }


def render(summaries: tuple[Summary, ...], *, output: Path) -> None:
    """Render attrition curves."""
    if not summaries:
        raise SystemExit("no summaries to render")
    output.parent.mkdir(parents=True, exist_ok=True)
    rows = tuple(sorted({summary.row for summary in summaries}))
    groups = tuple(
        group
        for group in ("supplied", "ab", "ab-local", "random")
        if any(summary.group == group for summary in summaries)
    )
    colors = palette(groups)
    fig, axes = plt.subplots(len(rows), 2, figsize=(12, 4 * len(rows)), squeeze=False)
    fig.suptitle("Return-Window Supply Attrition", fontsize=14)

    for row_index, row in enumerate(rows):
        row_summaries = [summary for summary in summaries if summary.row == row]
        q_values = sorted({summary.min_return_bits for summary in row_summaries})
        q_value = q_values[-1]
        selected = [summary for summary in row_summaries if summary.min_return_bits == q_value]

        ax = axes[row_index][0]
        for group in groups:
            group_rows = sorted(
                (summary for summary in selected if summary.group == group),
                key=lambda summary: summary.entry_cap,
            )
            if not group_rows:
                continue
            ax.plot(
                [summary.entry_cap for summary in group_rows],
                [summary.danger_entry_q_count for summary in group_rows],
                "o-",
                color=colors[group],
                label=group,
            )
        ax.set_title(f"row ({row[0]},{row[1]}), Q >= {q_value:g}")
        ax.set_xlabel("entry cap bits")
        ax.set_ylabel("danger + entry + Q count")
        ax.grid(alpha=0.25)
        ax.legend(fontsize=8)

        ax = axes[row_index][1]
        min_points = []
        for group in groups:
            values = [
                summary.danger_entry_min
                for summary in selected
                if summary.group == group and isfinite(summary.danger_entry_min)
            ]
            if values:
                min_points.append((group, min(values)))
        ax.bar(
            [group for group, _value in min_points],
            [value for _group, value in min_points],
            color=[colors[group] for group, _value in min_points],
        )
        ax.axhline(row[0], color="#666666", linestyle="--", linewidth=1, label="row length")
        ax.set_title("minimum danger entry bits")
        ax.set_ylabel("bits")
        ax.grid(axis="y", alpha=0.25)
        ax.legend(fontsize=8)

    fig.tight_layout()
    fig.savefig(output, dpi=180)
    print(f"wrote {output}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--summary-csv", action="append", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    render(read_summaries(tuple(args.summary_csv)), output=args.output)


if __name__ == "__main__":
    main()
