"""Render cylinder phase scan records."""

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from pathlib import Path

import matplotlib.pyplot as plt


@dataclass(frozen=True)
class Record:
    """One phase-scan record."""

    row: tuple[int, int]
    group: str
    floor: float
    green: float
    delay: float
    phase_bits: float
    entry_bits: float


def read_records(paths: tuple[Path, ...]) -> tuple[Record, ...]:
    """Read phase-scan record CSVs."""
    records = []
    for path in paths:
        with path.open(newline="") as handle:
            for row in csv.DictReader(handle):
                records.append(
                    Record(
                        row=(int(row["length"]), int(row["odd_steps"])),
                        group=row["group"],
                        floor=float(row["floor"]),
                        green=float(row["green_floor_loss_bits"]),
                        delay=float(row["mass_delay"]),
                        phase_bits=float(row["best_phase_bits"]),
                        entry_bits=float(row["best_phase_entry_bits"]),
                    )
                )
    return tuple(records)


def group_palette(groups: tuple[str, ...]) -> dict[str, str]:
    """Return stable colorblind-safer group colors."""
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


def group_marker(group: str) -> str:
    """Return a stable marker for a group."""
    return {
        "supplied": "*",
        "ab": "X",
        "ab-local": "o",
        "random": "s",
    }.get(group, "o")


def group_size(group: str) -> int:
    """Return marker size for a group."""
    return {
        "supplied": 110,
        "ab": 100,
        "ab-local": 26,
        "random": 30,
    }.get(group, 24)


def group_alpha(group: str) -> float:
    """Return alpha for a group."""
    return {
        "supplied": 0.95,
        "ab": 0.9,
        "ab-local": 0.45,
        "random": 0.55,
    }.get(group, 0.6)


def render(records: tuple[Record, ...], *, output: Path) -> None:
    """Render row panels for phase, entry, floor, and Green/mass cost."""
    if not records:
        raise SystemExit("no records to render")
    output.parent.mkdir(parents=True, exist_ok=True)
    rows = tuple(sorted({record.row for record in records}))
    groups = tuple(
        group
        for group in ("supplied", "ab", "ab-local", "random")
        if any(record.group == group for record in records)
    )
    colors = group_palette(groups)
    fig, axes = plt.subplots(len(rows), 3, figsize=(15, 4.4 * len(rows)), squeeze=False)
    fig.suptitle("Cylinder Phase / Entry Separation", fontsize=14)

    for row_index, row in enumerate(rows):
        row_records = tuple(record for record in records if record.row == row)
        panels = (
            ("entry bits", "AB floor ratio", "entry_bits", "floor"),
            ("entry bits", "phase bits", "entry_bits", "phase_bits"),
            ("Green loss bits", "mass delay", "green", "delay"),
        )
        for ax, (xlabel, ylabel, x_attr, y_attr) in zip(axes[row_index], panels, strict=True):
            for group in groups:
                selected = tuple(record for record in row_records if record.group == group)
                if not selected:
                    continue
                ax.scatter(
                    [getattr(record, x_attr) for record in selected],
                    [getattr(record, y_attr) for record in selected],
                    s=group_size(group),
                    marker=group_marker(group),
                    c=colors[group],
                    alpha=group_alpha(group),
                    edgecolors="none" if group in {"ab-local", "random"} else "#222222",
                    linewidths=0.5,
                    label=group,
                )
            if x_attr == "entry_bits":
                ax.axvline(row[0], color="#666666", linestyle="--", linewidth=1)
            ax.set_title(f"row ({row[0]},{row[1]})")
            ax.set_xlabel(xlabel)
            ax.set_ylabel(ylabel)
            ax.grid(alpha=0.25)
        axes[row_index][0].legend(fontsize=8, loc="best")

    fig.tight_layout()
    fig.savefig(output, dpi=180)
    print(f"wrote {output}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record-csv", action="append", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    render(read_records(tuple(args.record_csv)), output=args.output)


if __name__ == "__main__":
    main()
