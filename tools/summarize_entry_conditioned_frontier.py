"""Summarize floor frontiers after entry and return-window filters."""

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from math import isfinite
from pathlib import Path
from statistics import median


@dataclass(frozen=True)
class Placement:
    """One rooted entry/return placement."""

    entry_bits: float
    return_bits: float


@dataclass(frozen=True)
class Record:
    """One scored row word from an attrition or low-entry CSV."""

    row: tuple[int, int]
    group: str
    source: str
    floor: float
    green: float
    delay: float
    placements: tuple[Placement, ...]

    def eligible_placements(
        self,
        *,
        entry_cap: float,
        min_return_bits: float,
    ) -> tuple[Placement, ...]:
        """Return placements passing both entry and return filters."""
        return tuple(
            placement
            for placement in self.placements
            if placement.entry_bits <= entry_cap and placement.return_bits >= min_return_bits
        )


@dataclass(frozen=True)
class Summary:
    """One entry-conditioned frontier row."""

    row: tuple[int, int]
    group: str
    entry_cap: float
    min_return_bits: float
    total: int
    passing: int
    floor_median: float
    floor_q90: float
    floor_top: float
    top_entry_bits: float
    top_return_bits: float
    top_green: float
    top_delay: float
    min_green: float
    min_delay: float


def parse_float(text: str) -> float:
    """Parse a possibly blank float."""
    if text == "":
        return float("nan")
    return float(text)


def parse_root_frontier(text: str) -> tuple[Placement, ...]:
    """Parse ``root:entry:return`` frontier cells."""
    placements = []
    for item in text.split(";"):
        if not item:
            continue
        _root, entry_bits, return_bits = item.split(":", 2)
        placements.append(Placement(float(entry_bits), float(return_bits)))
    return tuple(placements)


def read_attrition_records(paths: tuple[Path, ...]) -> tuple[Record, ...]:
    """Read records written by ``probe_return_window_supply_attrition.py``."""
    records = []
    for path in paths:
        with path.open(newline="") as handle:
            for row in csv.DictReader(handle):
                placements = parse_root_frontier(row["root_frontier"])
                if not placements:
                    continue
                records.append(
                    Record(
                        row=(int(row["length"]), int(row["odd_steps"])),
                        group=row["group"],
                        source=row["source"],
                        floor=float(row["floor"]),
                        green=float(row["green_floor_loss_bits"]),
                        delay=float(row["mass_delay"]),
                        placements=placements,
                    )
                )
    return tuple(records)


def read_low_entry_records(paths: tuple[Path, ...]) -> tuple[Record, ...]:
    """Read records written by ``probe_low_entry_floor_frontier.py``."""
    records = []
    for path in paths:
        with path.open(newline="") as handle:
            for row in csv.DictReader(handle):
                records.append(
                    Record(
                        row=(int(row["length"]), int(row["odd_steps"])),
                        group="low-entry-first",
                        source=path.stem,
                        floor=float(row["floor"]),
                        green=float(row["green_floor_loss_bits"]),
                        delay=float(row["mass_delay"]),
                        placements=(
                            Placement(
                                entry_bits=float(row["start_bits"]),
                                return_bits=float(row["return_bits"]),
                            ),
                        ),
                    )
                )
    return tuple(records)


def finite(values: tuple[float, ...]) -> tuple[float, ...]:
    """Return finite values only."""
    return tuple(value for value in values if isfinite(value))


def quantile(values: tuple[float, ...], fraction: float) -> float:
    """Return nearest-rank quantile."""
    values = finite(values)
    if not values:
        return float("nan")
    ordered = sorted(values)
    return ordered[round(fraction * (len(ordered) - 1))]


def max_or_nan(values: tuple[float, ...]) -> float:
    """Return maximum finite value or NaN."""
    values = finite(values)
    return max(values) if values else float("nan")


def min_or_nan(values: tuple[float, ...]) -> float:
    """Return minimum finite value or NaN."""
    values = finite(values)
    return min(values) if values else float("nan")


def median_or_nan(values: tuple[float, ...]) -> float:
    """Return median finite value or NaN."""
    values = finite(values)
    return median(values) if values else float("nan")


def summarize_group(
    records: tuple[Record, ...],
    *,
    row: tuple[int, int],
    group: str,
    entry_cap: float,
    min_return_bits: float,
) -> Summary:
    """Summarize one group under one entry/return filter."""
    selected = tuple(record for record in records if record.row == row and record.group == group)
    passing_pairs = tuple(
        (record, record.eligible_placements(entry_cap=entry_cap, min_return_bits=min_return_bits))
        for record in selected
    )
    passing_pairs = tuple(
        (record, placements) for record, placements in passing_pairs if placements
    )
    passing = tuple(record for record, _placements in passing_pairs)
    top_pair = max(
        passing_pairs,
        key=lambda item: (
            item[0].floor,
            -item[0].green,
            -item[0].delay,
            max(placement.return_bits for placement in item[1]),
        ),
        default=None,
    )
    if top_pair is None:
        top_record = None
        top_entry = float("nan")
        top_q = float("nan")
    else:
        top_record, top_placements = top_pair
        top_entry = min(placement.entry_bits for placement in top_placements)
        top_q = max(placement.return_bits for placement in top_placements)
    return Summary(
        row=row,
        group=group,
        entry_cap=entry_cap,
        min_return_bits=min_return_bits,
        total=len(selected),
        passing=len(passing),
        floor_median=median_or_nan(tuple(record.floor for record in passing)),
        floor_q90=quantile(tuple(record.floor for record in passing), 0.9),
        floor_top=max_or_nan(tuple(record.floor for record in passing)),
        top_entry_bits=top_entry,
        top_return_bits=top_q,
        top_green=float("nan") if top_record is None else top_record.green,
        top_delay=float("nan") if top_record is None else top_record.delay,
        min_green=min_or_nan(tuple(record.green for record in passing)),
        min_delay=min_or_nan(tuple(record.delay for record in passing)),
    )


def build_summaries(
    records: tuple[Record, ...],
    *,
    entry_caps: tuple[float, ...],
    min_return_bits_values: tuple[float, ...],
) -> tuple[Summary, ...]:
    """Build all summary rows."""
    rows = tuple(sorted({record.row for record in records}))
    preferred_groups = ("supplied", "low-entry-first", "ab", "ab-local", "random")
    discovered_groups = tuple(sorted({record.group for record in records}))
    groups = tuple(
        group
        for group in (*preferred_groups, *discovered_groups)
        if any(record.group == group for record in records)
    )
    groups = tuple(dict.fromkeys(groups))
    summaries = []
    for row in rows:
        for group in groups:
            if not any(record.row == row and record.group == group for record in records):
                continue
            for entry_cap in entry_caps:
                for min_return_bits in min_return_bits_values:
                    summaries.append(
                        summarize_group(
                            records,
                            row=row,
                            group=group,
                            entry_cap=entry_cap,
                            min_return_bits=min_return_bits,
                        )
                    )
    return tuple(summaries)


def format_float(value: float, *, digits: int = 3) -> str:
    """Format finite floats for markdown."""
    if not isfinite(value):
        return "-"
    return f"{value:.{digits}f}"


def print_table(summaries: tuple[Summary, ...]) -> None:
    """Print markdown summary table."""
    print("# Entry-Conditioned Floor Frontier")
    print()
    print(
        "| row | group | entry cap | Q min | total | pass | top floor | "
        "q90 floor | median floor | top entry | top Q | Green at top | delay at top | "
        "min Green | min delay |"
    )
    print("|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for summary in summaries:
        print(
            f"| ({summary.row[0]},{summary.row[1]}) | `{summary.group}` | "
            f"{summary.entry_cap:g} | {summary.min_return_bits:g} | "
            f"{summary.total} | {summary.passing} | "
            f"{format_float(summary.floor_top)} | {format_float(summary.floor_q90)} | "
            f"{format_float(summary.floor_median)} | {format_float(summary.top_entry_bits)} | "
            f"{format_float(summary.top_return_bits)} | {format_float(summary.top_green)} | "
            f"{format_float(summary.top_delay)} | {format_float(summary.min_green)} | "
            f"{format_float(summary.min_delay)} |"
        )


def write_summary_csv(path: Path, summaries: tuple[Summary, ...]) -> None:
    """Write summaries to CSV."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "length",
        "odd_steps",
        "group",
        "entry_cap",
        "min_return_bits",
        "total",
        "passing",
        "floor_median",
        "floor_q90",
        "floor_top",
        "top_entry_bits",
        "top_return_bits",
        "top_green",
        "top_delay",
        "min_green",
        "min_delay",
    ]
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for summary in summaries:
            writer.writerow(
                (
                    summary.row[0],
                    summary.row[1],
                    summary.group,
                    f"{summary.entry_cap:.17g}",
                    f"{summary.min_return_bits:.17g}",
                    summary.total,
                    summary.passing,
                    f"{summary.floor_median:.17g}",
                    f"{summary.floor_q90:.17g}",
                    f"{summary.floor_top:.17g}",
                    f"{summary.top_entry_bits:.17g}",
                    f"{summary.top_return_bits:.17g}",
                    f"{summary.top_green:.17g}",
                    f"{summary.top_delay:.17g}",
                    f"{summary.min_green:.17g}",
                    f"{summary.min_delay:.17g}",
                )
            )


def palette(groups: tuple[str, ...]) -> dict[str, str]:
    """Return stable plotting colors."""
    colors = {
        "supplied": "#0072B2",
        "low-entry-first": "#CC79A7",
        "ab": "#000000",
        "ab-local": "#D55E00",
        "random": "#009E73",
    }
    return {group: colors.get(group, "#666666") for group in groups}


def render_plot(summaries: tuple[Summary, ...], *, output: Path) -> None:
    """Render top floor by entry cap for the strongest return threshold."""
    import matplotlib.pyplot as plt

    output.parent.mkdir(parents=True, exist_ok=True)
    rows = tuple(sorted({summary.row for summary in summaries}))
    groups = tuple(
        group
        for group in ("supplied", "low-entry-first", "ab", "ab-local", "random")
        if any(summary.group == group for summary in summaries)
    )
    colors = palette(groups)
    fig, axes = plt.subplots(len(rows), 1, figsize=(9, 3.5 * len(rows)), squeeze=False)
    fig.suptitle("Entry-Conditioned Floor Frontier", fontsize=14)
    for axis_index, row in enumerate(rows):
        ax = axes[axis_index][0]
        row_summaries = [summary for summary in summaries if summary.row == row]
        q_value = max(summary.min_return_bits for summary in row_summaries)
        for group in groups:
            group_rows = sorted(
                (
                    summary
                    for summary in row_summaries
                    if summary.group == group and summary.min_return_bits == q_value
                ),
                key=lambda summary: summary.entry_cap,
            )
            if not group_rows:
                continue
            ax.plot(
                [summary.entry_cap for summary in group_rows],
                [summary.floor_top for summary in group_rows],
                "o-",
                color=colors[group],
                label=group,
            )
        ax.axvline(row[0], color="#666666", linestyle="--", linewidth=1, label="row length")
        ax.set_title(f"row ({row[0]},{row[1]}), Q >= {q_value:g}")
        ax.set_xlabel("entry cap bits")
        ax.set_ylabel("top floor among passing words")
        ax.set_ylim(0, 1.05)
        ax.grid(alpha=0.25)
        ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(output, dpi=180)
    print(f"\nwrote plot: {output}")


def parse_float_tuple(values: list[float] | None, default: tuple[float, ...]) -> tuple[float, ...]:
    """Return unique float tuple."""
    return tuple(dict.fromkeys(values or default))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record-csv", action="append", type=Path)
    parser.add_argument("--low-entry-csv", action="append", type=Path)
    parser.add_argument("--entry-cap", action="append", type=float)
    parser.add_argument("--min-return-bits", action="append", type=float)
    parser.add_argument("--summary-csv", type=Path)
    parser.add_argument("--plot-output", type=Path)
    args = parser.parse_args()

    records = (
        *read_attrition_records(tuple(args.record_csv or ())),
        *read_low_entry_records(tuple(args.low_entry_csv or ())),
    )
    if not records:
        raise SystemExit("provide at least one --record-csv or --low-entry-csv")
    summaries = build_summaries(
        records,
        entry_caps=parse_float_tuple(args.entry_cap, (32.0, 48.0, 64.0, 96.0, 128.0, 256.0)),
        min_return_bits_values=parse_float_tuple(args.min_return_bits, (0.0, 7.0)),
    )
    print_table(summaries)
    if args.summary_csv is not None:
        write_summary_csv(args.summary_csv, summaries)
        print(f"\nwrote summary CSV: {args.summary_csv}")
    if args.plot_output is not None:
        render_plot(summaries, output=args.plot_output)


if __name__ == "__main__":
    main()
