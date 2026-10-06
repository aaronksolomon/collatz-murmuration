"""Render compact visuals for word-first cylinder frontier CSVs."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from math import log2
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

import matplotlib.pyplot as plt


@dataclass(frozen=True)
class Record:
    """One rendered word-cylinder frontier record."""

    source_file: str
    set_name: str
    source: str
    row: tuple[int, int]
    floor: float
    green_loss: float
    mass_delay: float
    return_bits: float
    fixed_point_bits: float
    height_bits: float


def read_records(paths: tuple[Path, ...]) -> tuple[Record, ...]:
    """Read records from one or more frontier CSV files."""
    records = []
    seen: set[tuple[str, str, str, str]] = set()
    for path in paths:
        with path.open(newline="") as handle:
            for row in csv.DictReader(handle):
                key = (path.stem, row["length"], row["odd_steps"], row["word_int"])
                if key in seen:
                    continue
                seen.add(key)
                records.append(
                    Record(
                        source_file=path.stem,
                        set_name=row["set"],
                        source=row.get("source", ""),
                        row=(int(row["length"]), int(row["odd_steps"])),
                        floor=float(row["floor"]),
                        green_loss=float(row["green_floor_loss_bits"]),
                        mass_delay=float(row["mass_delay"]),
                        return_bits=float(row["return_bits"]),
                        fixed_point_bits=float(row["fixed_point_bits"]),
                        height_bits=float(row["height_bits"]),
                    )
                )
    return tuple(records)


def row_q(row: tuple[int, int]) -> float | None:
    """Return endpoint row-quality approximation for positive near-neutral rows."""
    length, odd_steps = row
    delta = length - odd_steps * log2(3)
    if delta <= 0:
        return None
    return -log2(2**delta - 1)


def palette(rows: tuple[tuple[int, int], ...]) -> dict[tuple[int, int], str]:
    """Return stable row colors."""
    colors = plt.get_cmap("tab10").colors
    return {row: colors[index % len(colors)] for index, row in enumerate(rows)}


def render(records: tuple[Record, ...], *, output: Path) -> None:
    """Render a 2x2 summary figure."""
    if not records:
        raise SystemExit("no records to render")
    output.parent.mkdir(parents=True, exist_ok=True)
    rows = tuple(sorted({record.row for record in records}))
    colors = palette(rows)

    fig, axes = plt.subplots(2, 2, figsize=(12, 8), constrained_layout=True)
    fig.suptitle("Word-First Integer Cylinder Frontier", fontsize=14)

    ax = axes[0][0]
    for row in rows:
        selected = [record for record in records if record.row == row]
        ax.scatter(
            [record.green_loss for record in selected],
            [record.floor for record in selected],
            s=28,
            alpha=0.75,
            color=colors[row],
            label=f"{row[0]},{row[1]}",
        )
    ax.set_xlabel("Green floor loss (bits)")
    ax.set_ylabel("AB floor ratio")
    ax.set_title("Symbolic danger: floor vs Green")
    ax.grid(alpha=0.25)
    ax.legend(fontsize=8)

    ax = axes[0][1]
    for row in rows:
        selected = [record for record in records if record.row == row]
        ax.scatter(
            [record.mass_delay for record in selected],
            [record.floor for record in selected],
            s=28,
            alpha=0.75,
            color=colors[row],
        )
    ax.set_xlabel("mass delay")
    ax.set_ylabel("AB floor ratio")
    ax.set_title("Transport cost among retained words")
    ax.grid(alpha=0.25)

    ax = axes[1][0]
    for row in rows:
        selected = [record for record in records if record.row == row]
        ax.scatter(
            [record.fixed_point_bits for record in selected],
            [record.height_bits for record in selected],
            s=28,
            alpha=0.75,
            color=colors[row],
        )
    ax.set_xlabel("rational fixed-point bits")
    ax.set_ylabel("nearest visible cylinder bits")
    ax.set_title("Fixed point vs integer cylinder scale")
    ax.grid(alpha=0.25)

    ax = axes[1][1]
    top_by_row = {
        row: max((record.return_bits for record in records if record.row == row), default=0.0)
        for row in rows
    }
    ns = [row[0] for row in rows]
    observed = [top_by_row[row] for row in rows]
    expected = [row_q(row) for row in rows]
    ax.plot(ns, observed, "o-", color="#0072B2", label="observed top Q")
    ax.plot(
        ns,
        [value if value is not None else float("nan") for value in expected],
        "s--",
        color="#D55E00",
        label="row formula",
    )
    ax.set_xlabel("row length n")
    ax.set_ylabel("endpoint quality Q (bits)")
    ax.set_title("Near-return is row-controlled")
    ax.grid(alpha=0.25)
    ax.legend(fontsize=8)

    fig.savefig(output, dpi=180)
    print(f"wrote {output}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", action="append", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    render(read_records(tuple(args.csv)), output=args.output)


if __name__ == "__main__":
    main()
