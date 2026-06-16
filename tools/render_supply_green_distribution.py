"""Render supplied Green distribution summary CSVs."""

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from pathlib import Path

import matplotlib.pyplot as plt


@dataclass(frozen=True)
class Summary:
    """One supplied-distribution summary row."""

    row: tuple[int, int]
    seen: int
    eligible: int
    matched: int
    floor: tuple[float, float, float, float]
    green: tuple[float, float, float, float]
    delay: tuple[float, float, float, float]
    returns: tuple[float, float, float, float]


def read_summaries(paths: tuple[Path, ...]) -> tuple[Summary, ...]:
    """Read one or more summary CSVs."""
    summaries = []
    for path in paths:
        with path.open(newline="") as handle:
            for row in csv.DictReader(handle):
                summaries.append(
                    Summary(
                        row=(int(row["length"]), int(row["odd_steps"])),
                        seen=int(row["seen"]),
                        eligible=int(row["eligible"]),
                        matched=int(row["matched"]),
                        floor=(
                            float(row["floor_q50"]),
                            float(row["floor_q90"]),
                            float(row["floor_q99"]),
                            float(row["floor_top"]),
                        ),
                        green=(
                            float(row["green_q50"]),
                            float(row["green_q90"]),
                            float(row["green_q99"]),
                            float(row["green_top"]),
                        ),
                        delay=(
                            float(row["delay_q50"]),
                            float(row["delay_q90"]),
                            float(row["delay_q99"]),
                            float(row["delay_top"]),
                        ),
                        returns=(
                            float(row["return_q50"]),
                            float(row["return_q90"]),
                            float(row["return_q99"]),
                            float(row["return_top"]),
                        ),
                    )
                )
    return tuple(summaries)


def render(summaries: tuple[Summary, ...], *, output: Path) -> None:
    """Render floor, Green, and delay quantile panels."""
    if not summaries:
        raise SystemExit("no summaries to render")
    output.parent.mkdir(parents=True, exist_ok=True)
    summaries = tuple(sorted(summaries, key=lambda item: item.row))
    labels = [f"({summary.row[0]},{summary.row[1]})" for summary in summaries]
    x_values = range(len(summaries))
    quantile_labels = ("q50", "q90", "q99", "top")
    colors = ("#0072B2", "#009E73", "#E69F00", "#D55E00")
    markers = ("o", "s", "^", "D")
    panels = (
        ("AB floor ratio", "floor", "floor"),
        ("Green floor loss bits", "green", "Green loss bits"),
        ("Mass delay", "delay", "delay area"),
    )
    fig, axes = plt.subplots(3, 1, figsize=(10, 9), sharex=True)
    fig.suptitle("Supplied Sliding-Window Distribution", fontsize=14)
    for ax, (title, attr, ylabel) in zip(axes, panels, strict=True):
        for index, quantile_label in enumerate(quantile_labels):
            values = [getattr(summary, attr)[index] for summary in summaries]
            ax.plot(
                x_values,
                values,
                marker=markers[index],
                color=colors[index],
                label=quantile_label,
            )
        ax.set_title(title)
        ax.set_ylabel(ylabel)
        ax.grid(alpha=0.25)
        ax.legend(fontsize=8)
    axes[-1].set_xticks(list(x_values), labels)
    axes[-1].set_xlabel("row")
    for index, summary in enumerate(summaries):
        axes[0].text(
            index,
            max(summary.floor) + 0.015,
            f"{summary.matched}/{summary.eligible}",
            ha="center",
            va="bottom",
            fontsize=8,
        )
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
