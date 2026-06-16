"""Exact low-entry language probe with Green/floor outputs.

For a fixed row ``(n,u)`` and cap ``B``, this enumerates integer starts
``1 <= x < 2^B``.  When the first ``n`` accelerated parity bits have exactly
``u`` odd steps, the start is the base parity-cylinder residue for that word
because ``B < n`` in the intended regime.

The probe is a first finite-language model for the algebraic target:

    low-entry + near-return -> constrained Green / floor frontier.
"""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import sys
import time
from dataclasses import dataclass
from math import isfinite, log2
from pathlib import Path
from statistics import median

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.ab_green import cyclic_cocycle_profile
from collatz.bridge_analysis import minimum_reciprocal_prefix_weight
from collatz.cycles import (
    boundary_run_pairs,
    cycle_denominator,
    parity_vector_to_int,
    uniform_ab_parity_vector,
)
from tools.probe_supply_green_frontier import green_features
from tools.probe_weighted_recovery_profiles import ab_profile_context, profile_word
from tools.supply_cross_domain_survey import mass_displacement
from tools.survey_integer_near_cycles import parse_row
from tools.tailored_trace_reverse_probe import word_to_text


@dataclass(frozen=True)
class LanguageRecord:
    """One exact low-entry word with AB/Green/frontier observables."""

    row: tuple[int, int]
    cap_bits: int
    start: int
    terminal: int
    word: tuple[int, ...]
    floor_ratio: float
    weighted_loss_bits: float
    green_floor_loss_bits: float
    green_well_distance_fraction: float
    mass_delay: float
    mass_l1: float
    mass_linf: float
    return_bits: float
    local_minima: int

    @property
    def word_int(self) -> int:
        """Return the fixed-width integer encoding of the word."""
        return parity_vector_to_int(self.word)


@dataclass(frozen=True)
class ThresholdSummary:
    """Summary for one return-quality threshold."""

    min_return_bits: float
    count: int
    floor: tuple[float, float, float, float]
    green: tuple[float, float, float, float]
    delay: tuple[float, float, float, float]
    top_floor: LanguageRecord | None
    top_danger: LanguageRecord | None


@dataclass(frozen=True)
class RowCapSummary:
    """Summary for one row and low-entry cap."""

    row: tuple[int, int]
    cap_bits: int
    starts: int
    matched: int
    elapsed_seconds: float
    thresholds: tuple[ThresholdSummary, ...]


def log2_positive(value: int) -> float:
    """Return base-2 logarithm of a positive integer."""
    if value <= 0:
        raise ValueError("value must be positive")
    return log2(value)


def return_bits_for_pair(start: int, terminal: int) -> float:
    """Return endpoint quality bits ``log2(min/start gap ratio)``."""
    gap = abs(terminal - start)
    if gap == 0:
        return float("inf")
    return log2_positive(min(start, terminal)) - log2_positive(gap)


def first_window_for_row(
    start: int,
    *,
    length: int,
    odd_steps: int,
) -> tuple[tuple[int, ...], int] | None:
    """Return first row window and terminal if it has the requested odd count."""
    value = start
    bits: list[int] = []
    ones = 0
    for step in range(length):
        bit = value & 1
        bits.append(bit)
        ones += bit
        remaining = length - step - 1
        if ones > odd_steps or ones + remaining < odd_steps:
            return None
        value = (3 * value + 1) // 2 if bit else value // 2
    if ones != odd_steps:
        return None
    return tuple(bits), value


def danger_score(record: LanguageRecord) -> float:
    """Return a simple high-floor/low-cost ordering score."""
    cost = (
        1.0
        + max(0.0, record.green_floor_loss_bits)
        + max(0.0, record.mass_delay)
        + max(0.0, record.mass_l1)
        + max(0.0, record.green_well_distance_fraction)
    )
    return record.floor_ratio * (1.0 + max(0.0, record.return_bits)) / cost


def score_word(
    *,
    row: tuple[int, int],
    cap_bits: int,
    start: int,
    terminal: int,
    word: tuple[int, ...],
    ab_weight: float,
    ab_prefixes: tuple[float, ...],
    ab_profile,
) -> LanguageRecord:
    """Attach AB floor, Green, and mass-displacement observables."""
    recovery = profile_word(word, ab_weight=ab_weight, ab_prefixes=ab_prefixes)
    displacement = mass_displacement(recovery, ab_prefixes=ab_prefixes, ab_weight=ab_weight)
    green_loss, _active_loss, _min_defect, _well_distance, well_fraction = green_features(
        word,
        ab_profile=ab_profile,
    )
    return LanguageRecord(
        row=row,
        cap_bits=cap_bits,
        start=start,
        terminal=terminal,
        word=word,
        floor_ratio=minimum_reciprocal_prefix_weight(word) / ab_weight,
        weighted_loss_bits=recovery.weighted_loss_bits,
        green_floor_loss_bits=green_loss,
        green_well_distance_fraction=well_fraction,
        mass_delay=displacement.delay_area,
        mass_l1=displacement.l1_area,
        mass_linf=displacement.linf,
        return_bits=return_bits_for_pair(start, terminal),
        local_minima=len(boundary_run_pairs(word)),
    )


def quantile(values: tuple[float, ...], fraction: float) -> float:
    """Return nearest-rank quantile."""
    finite = tuple(value for value in values if isfinite(value))
    if not finite:
        return float("nan")
    ordered = sorted(finite)
    return ordered[round(fraction * (len(ordered) - 1))]


def profile(values: tuple[float, ...]) -> tuple[float, float, float, float]:
    """Return q50/q90/q99/top over finite values."""
    finite = tuple(value for value in values if isfinite(value))
    if not finite:
        return (float("nan"), float("nan"), float("nan"), float("nan"))
    return median(finite), quantile(finite, 0.9), quantile(finite, 0.99), max(finite)


def threshold_summary(
    records: tuple[LanguageRecord, ...],
    *,
    min_return_bits: float,
) -> ThresholdSummary:
    """Return one summary for records above a return-quality threshold."""
    selected = tuple(record for record in records if record.return_bits >= min_return_bits)
    top_floor = (
        max(
            selected,
            key=lambda record: (
                record.floor_ratio,
                record.return_bits,
                -record.green_floor_loss_bits,
                -record.mass_delay,
            ),
        )
        if selected
        else None
    )
    top_danger = max(selected, key=danger_score) if selected else None
    return ThresholdSummary(
        min_return_bits=min_return_bits,
        count=len(selected),
        floor=profile(tuple(record.floor_ratio for record in selected)),
        green=profile(tuple(record.green_floor_loss_bits for record in selected)),
        delay=profile(tuple(record.mass_delay for record in selected)),
        top_floor=top_floor,
        top_danger=top_danger,
    )


def scan_row_cap(
    row: tuple[int, int],
    *,
    cap_bits: int,
    return_thresholds: tuple[float, ...],
    progress_every: int,
) -> tuple[RowCapSummary, tuple[LanguageRecord, ...]]:
    """Enumerate the exact low-entry language for one row/cap."""
    length, odd_steps = row
    if cap_bits >= length:
        raise ValueError("cap_bits must be smaller than row length for the base-residue slice")
    ab_word = uniform_ab_parity_vector(*row)
    if cycle_denominator(ab_word) <= 0:
        raise ValueError("row must have positive cycle denominator for AB Green coordinates")
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    ab_profile = cyclic_cocycle_profile(ab_word)
    start_limit = 1 << cap_bits
    records: list[LanguageRecord] = []
    started = time.monotonic()

    def emit_progress(seen: int) -> None:
        elapsed = max(time.monotonic() - started, 1e-9)
        rate = seen / elapsed
        eta = (start_limit - seen) / rate if rate else float("inf")
        top_floor = max((record.floor_ratio for record in records), default=0.0)
        top_q = max((record.return_bits for record in records), default=float("-inf"))
        print(
            f"[progress row=({length},{odd_steps}) B={cap_bits}] "
            f"seen={seen}/{start_limit - 1} matched={len(records)} "
            f"top_floor={top_floor:.6f} top_Q={top_q:.3f} "
            f"rate={rate:.1f}/s eta={eta / 60:.1f}m",
            file=sys.stderr,
            flush=True,
        )

    for start in range(1, start_limit):
        window = first_window_for_row(start, length=length, odd_steps=odd_steps)
        if window is not None:
            word, terminal = window
            records.append(
                score_word(
                    row=row,
                    cap_bits=cap_bits,
                    start=start,
                    terminal=terminal,
                    word=word,
                    ab_weight=ab_weight,
                    ab_prefixes=ab_prefixes,
                    ab_profile=ab_profile,
                )
            )
        if progress_every and start % progress_every == 0:
            emit_progress(start)
    if progress_every:
        emit_progress(start_limit - 1)

    elapsed = time.monotonic() - started
    record_tuple = tuple(records)
    summary = RowCapSummary(
        row=row,
        cap_bits=cap_bits,
        starts=start_limit - 1,
        matched=len(records),
        elapsed_seconds=elapsed,
        thresholds=tuple(
            threshold_summary(record_tuple, min_return_bits=threshold)
            for threshold in return_thresholds
        ),
    )
    return summary, record_tuple


def format_profile(values: tuple[float, float, float, float]) -> str:
    """Format q50/q90/q99/top."""
    return "/".join("-" if not isfinite(value) else f"{value:.3f}" for value in values)


def format_float(value: float) -> str:
    """Format a finite float compactly."""
    if value == float("inf"):
        return "inf"
    if value == float("-inf"):
        return "-inf"
    if not isfinite(value):
        return "-"
    return f"{value:.3f}"


def write_summary_csv(path: Path, summaries: tuple[RowCapSummary, ...]) -> None:
    """Write threshold summaries."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "length",
        "odd_steps",
        "cap_bits",
        "starts",
        "matched",
        "elapsed_seconds",
        "min_return_bits",
        "threshold_count",
        "floor_q50",
        "floor_q90",
        "floor_q99",
        "floor_top",
        "green_q50",
        "green_q90",
        "green_q99",
        "green_top",
        "delay_q50",
        "delay_q90",
        "delay_q99",
        "delay_top",
        "top_floor_start",
        "top_floor",
        "top_floor_q",
        "top_floor_green",
        "top_floor_delay",
        "top_danger_start",
        "top_danger_score",
        "top_danger_floor",
        "top_danger_q",
    ]
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for summary in summaries:
            for threshold in summary.thresholds:
                top_floor = threshold.top_floor
                top_danger = threshold.top_danger
                writer.writerow(
                    (
                        summary.row[0],
                        summary.row[1],
                        summary.cap_bits,
                        summary.starts,
                        summary.matched,
                        f"{summary.elapsed_seconds:.17g}",
                        f"{threshold.min_return_bits:.17g}",
                        threshold.count,
                        *(f"{value:.17g}" for value in threshold.floor),
                        *(f"{value:.17g}" for value in threshold.green),
                        *(f"{value:.17g}" for value in threshold.delay),
                        "" if top_floor is None else top_floor.start,
                        "" if top_floor is None else f"{top_floor.floor_ratio:.17g}",
                        "" if top_floor is None else f"{top_floor.return_bits:.17g}",
                        "" if top_floor is None else f"{top_floor.green_floor_loss_bits:.17g}",
                        "" if top_floor is None else f"{top_floor.mass_delay:.17g}",
                        "" if top_danger is None else top_danger.start,
                        "" if top_danger is None else f"{danger_score(top_danger):.17g}",
                        "" if top_danger is None else f"{top_danger.floor_ratio:.17g}",
                        "" if top_danger is None else f"{top_danger.return_bits:.17g}",
                    )
                )


def write_records_csv(path: Path, records: tuple[LanguageRecord, ...]) -> None:
    """Write all retained exact-language records."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "length",
        "odd_steps",
        "cap_bits",
        "start",
        "terminal",
        "word_int",
        "floor",
        "weighted_loss_bits",
        "green_floor_loss_bits",
        "green_well_distance_fraction",
        "mass_delay",
        "mass_l1",
        "mass_linf",
        "return_bits",
        "local_minima",
        "word",
    ]
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for record in records:
            writer.writerow(
                (
                    record.row[0],
                    record.row[1],
                    record.cap_bits,
                    record.start,
                    record.terminal,
                    record.word_int,
                    f"{record.floor_ratio:.17g}",
                    f"{record.weighted_loss_bits:.17g}",
                    f"{record.green_floor_loss_bits:.17g}",
                    f"{record.green_well_distance_fraction:.17g}",
                    f"{record.mass_delay:.17g}",
                    f"{record.mass_l1:.17g}",
                    f"{record.mass_linf:.17g}",
                    f"{record.return_bits:.17g}",
                    record.local_minima,
                    word_to_text(record.word),
                )
            )


def render_plot(records: tuple[LanguageRecord, ...], *, output: Path, max_points: int) -> None:
    """Render compact floor/return/Green scatter panels."""
    if not records:
        return
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    output.parent.mkdir(parents=True, exist_ok=True)
    rows = tuple(sorted({record.row for record in records}))
    fig, axes = plt.subplots(len(rows), 2, figsize=(12, 4.2 * len(rows)), squeeze=False)
    fig.suptitle("Exact Low-Entry Language Frontier", fontsize=14)
    for row_index, row in enumerate(rows):
        selected = tuple(record for record in records if record.row == row)
        if len(selected) > max_points:
            step = max(1, len(selected) // max_points)
            selected = selected[::step][:max_points]
        caps = tuple(sorted({record.cap_bits for record in selected}))
        colors = [record.green_floor_loss_bits for record in selected]
        ax = axes[row_index][0]
        scatter = ax.scatter(
            [record.return_bits for record in selected],
            [record.floor_ratio for record in selected],
            c=colors,
            cmap="viridis_r",
            s=16,
            alpha=0.78,
            edgecolors="none",
        )
        ax.set_title(f"row ({row[0]},{row[1]}) floor vs return")
        ax.set_xlabel("return quality Q (bits)")
        ax.set_ylabel("AB floor ratio")
        ax.grid(alpha=0.25)
        fig.colorbar(scatter, ax=ax, label="Green loss bits")

        ax = axes[row_index][1]
        for cap_bits in caps:
            cap_records = tuple(record for record in selected if record.cap_bits == cap_bits)
            ax.scatter(
                [record.green_floor_loss_bits for record in cap_records],
                [record.floor_ratio for record in cap_records],
                s=16,
                alpha=0.70,
                label=f"B={cap_bits}",
            )
        ax.set_title(f"row ({row[0]},{row[1]}) Green frontier")
        ax.set_xlabel("Green loss bits")
        ax.set_ylabel("AB floor ratio")
        ax.grid(alpha=0.25)
        ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(output, dpi=180)


def print_report(
    summaries: tuple[RowCapSummary, ...],
    records: tuple[LanguageRecord, ...],
    *,
    summary_csv: Path | None,
    records_csv: Path | None,
    plot_path: Path | None,
) -> None:
    """Print a compact markdown report."""
    print("# Low-Entry Language Certificate Probe")
    print()
    print(
        "Cap convention: `B` enumerates exact starts `1 <= r < 2^B`; "
        "for `B < n` these are base parity-cylinder residues."
    )
    print()
    print(
        "| row | B | starts | matched | Q gate | count | floor q50/q90/q99/top | "
        "Green q50/q90/q99/top | delay q50/q90/q99/top | top floor/Q | top danger floor/Q |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for summary in summaries:
        for threshold in summary.thresholds:
            top_floor = threshold.top_floor
            top_danger = threshold.top_danger
            top_floor_text = (
                "-"
                if top_floor is None
                else f"{top_floor.floor_ratio:.3f}/{format_float(top_floor.return_bits)}"
            )
            top_danger_text = (
                "-"
                if top_danger is None
                else f"{top_danger.floor_ratio:.3f}/{format_float(top_danger.return_bits)}"
            )
            print(
                f"| ({summary.row[0]},{summary.row[1]}) | {summary.cap_bits} | "
                f"{summary.starts} | {summary.matched} | {threshold.min_return_bits:g} | "
                f"{threshold.count} | {format_profile(threshold.floor)} | "
                f"{format_profile(threshold.green)} | {format_profile(threshold.delay)} | "
                f"{top_floor_text} | {top_danger_text} |"
            )
    print()
    top_records = sorted(
        records,
        key=lambda record: (
            record.floor_ratio,
            record.return_bits,
            -record.green_floor_loss_bits,
            -record.mass_delay,
        ),
        reverse=True,
    )[:12]
    print("## Top Exact Low-Entry Records")
    print()
    print("| rank | row | B | start | floor | Q | Green | delay | m |")
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for rank, record in enumerate(top_records, start=1):
        print(
            f"| {rank} | ({record.row[0]},{record.row[1]}) | {record.cap_bits} | "
            f"{record.start} | {record.floor_ratio:.6f} | "
            f"{format_float(record.return_bits)} | {record.green_floor_loss_bits:.6f} | "
            f"{record.mass_delay:.6f} | {record.local_minima} |"
        )
    print()
    if summary_csv is not None:
        print(f"summary csv: `{summary_csv}`")
    if records_csv is not None:
        print(f"records csv: `{records_csv}`")
    if plot_path is not None:
        print(f"plot: `{plot_path}`")


def parse_thresholds(values: list[float] | None) -> tuple[float, ...]:
    """Return sorted unique return thresholds."""
    thresholds = tuple(sorted(set(values or [0.0, 3.0, 5.0, 7.0, 10.0])))
    return thresholds


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", action="append", type=parse_row)
    parser.add_argument("--cap-bits", action="append", type=int)
    parser.add_argument("--return-threshold", action="append", type=float)
    parser.add_argument("--progress-every", type=int, default=100_000)
    parser.add_argument("--output-prefix", type=Path)
    parser.add_argument("--plot", type=Path)
    parser.add_argument("--max-plot-points", type=int, default=25_000)
    args = parser.parse_args()

    rows = tuple(args.row or [(34, 21), (55, 34), (89, 56)])
    cap_bits_values = tuple(sorted(set(args.cap_bits or [14, 16, 18])))
    return_thresholds = parse_thresholds(args.return_threshold)
    if any(cap_bits <= 0 for cap_bits in cap_bits_values):
        raise SystemExit("--cap-bits values must be positive")
    if args.progress_every < 0:
        raise SystemExit("--progress-every must be nonnegative")
    if args.max_plot_points <= 0:
        raise SystemExit("--max-plot-points must be positive")

    summaries: list[RowCapSummary] = []
    records: list[LanguageRecord] = []
    for row in rows:
        for cap_bits in cap_bits_values:
            if cap_bits >= row[0]:
                print(
                    f"[skip row=({row[0]},{row[1]}) B={cap_bits}] cap is not below row length",
                    file=sys.stderr,
                    flush=True,
                )
                continue
            summary, row_records = scan_row_cap(
                row,
                cap_bits=cap_bits,
                return_thresholds=return_thresholds,
                progress_every=args.progress_every,
            )
            summaries.append(summary)
            records.extend(row_records)

    summary_csv = None
    records_csv = None
    if args.output_prefix is not None:
        summary_csv = args.output_prefix.with_name(args.output_prefix.name + "_summary.csv")
        records_csv = args.output_prefix.with_name(args.output_prefix.name + "_records.csv")
        write_summary_csv(summary_csv, tuple(summaries))
        write_records_csv(records_csv, tuple(records))

    plot_path = args.plot
    if plot_path is not None:
        render_plot(tuple(records), output=plot_path, max_points=args.max_plot_points)

    print_report(
        tuple(summaries),
        tuple(records),
        summary_csv=summary_csv,
        records_csv=records_csv,
        plot_path=plot_path,
    )


if __name__ == "__main__":
    main()
