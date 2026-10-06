"""Approximate high-row survey from sampled low-entry starts.

This probe is intentionally not an exhaustive fixed-row certificate.  It samples
integer starts below ``2^B``, runs a long accelerated window, and records the
natural row, endpoint return quality, and cheap AB-floor geometry when the row
has positive denominator and an AB comparator.

The goal is to see whether high rows show simpler low-entry near-return
behavior before building heavier theorem-facing machinery.
"""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import random
import sys
import time
from dataclasses import dataclass
from math import isfinite
from pathlib import Path
from statistics import median

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.bridge_analysis import LOG2_THREE, minimum_reciprocal_prefix_weight
from collatz.cycles import uniform_ab_parity_vector
from tools.probe_low_entry_language_certificate import return_bits_for_pair
from tools.probe_weighted_recovery_profiles import profile_word
from tools.tailored_trace_reverse_probe import word_to_text


@dataclass(frozen=True)
class SurveyRecord:
    """One sampled high-row low-entry trajectory window."""

    length: int
    cap_bits: int
    start: int
    terminal: int
    odd_steps: int
    delta_bits: float
    return_bits: float
    floor_ratio: float | None
    weighted_loss_bits: float | None
    mass_delay_proxy: float | None
    word: tuple[int, ...]


@dataclass(frozen=True)
class RowSummary:
    """Aggregate summary for one natural row group."""

    length: int
    odd_steps: int
    count: int
    delta_bits: float
    returns: tuple[float, float, float, float]
    floors: tuple[float, float, float, float]
    high_q_count: int
    high_q_floor_top: float | None


def first_window(start: int, length: int) -> tuple[tuple[int, ...], int]:
    """Return first ``length`` accelerated parity bits and terminal."""
    value = start
    bits = []
    for _ in range(length):
        bit = value & 1
        bits.append(bit)
        value = (3 * value + 1) // 2 if bit else value // 2
    return tuple(bits), value


def random_start(*, cap_bits: int, rng: random.Random) -> int:
    """Return random positive start below ``2^cap_bits``."""
    return rng.randrange(1, 1 << cap_bits)


def safe_ab_weight(length: int, odd_steps: int) -> float | None:
    """Return AB floor weight for a row if available."""
    if length - odd_steps * LOG2_THREE <= 0:
        return None
    try:
        ab_word = uniform_ab_parity_vector(length, odd_steps)
    except ValueError:
        return None
    return minimum_reciprocal_prefix_weight(ab_word)


def score_record(
    *,
    length: int,
    cap_bits: int,
    start: int,
    terminal: int,
    word: tuple[int, ...],
    ab_cache: dict[tuple[int, int], tuple[float, tuple[float, ...]] | None],
) -> SurveyRecord:
    """Score one sampled window with cheap row and floor observables."""
    odd_steps = sum(word)
    row = (length, odd_steps)
    delta_bits = length - odd_steps * LOG2_THREE
    return_bits = return_bits_for_pair(start, terminal)
    cached = ab_cache.get(row)
    if row not in ab_cache:
        ab_weight = safe_ab_weight(length, odd_steps)
        if ab_weight is None:
            cached = None
        else:
            ab_word = uniform_ab_parity_vector(length, odd_steps)
            from tools.probe_weighted_recovery_profiles import ab_profile_context

            cached = ab_profile_context(ab_word)
        ab_cache[row] = cached
    if cached is None:
        floor_ratio = None
        weighted_loss_bits = None
        mass_delay_proxy = None
    else:
        ab_weight, ab_prefixes = cached
        floor_ratio = minimum_reciprocal_prefix_weight(word) / ab_weight
        profile = profile_word(word, ab_weight=ab_weight, ab_prefixes=ab_prefixes)
        weighted_loss_bits = profile.weighted_loss_bits
        mass_delay_proxy = profile.ab_deficit_area
    return SurveyRecord(
        length=length,
        cap_bits=cap_bits,
        start=start,
        terminal=terminal,
        odd_steps=odd_steps,
        delta_bits=delta_bits,
        return_bits=return_bits,
        floor_ratio=floor_ratio,
        weighted_loss_bits=weighted_loss_bits,
        mass_delay_proxy=mass_delay_proxy,
        word=word,
    )


def finite_profile(values: tuple[float, ...]) -> tuple[float, float, float, float]:
    """Return q50/q90/q99/top over finite values."""
    finite = tuple(value for value in values if isfinite(value))
    if not finite:
        return (float("nan"), float("nan"), float("nan"), float("nan"))
    ordered = sorted(finite)
    return (
        median(ordered),
        ordered[round(0.9 * (len(ordered) - 1))],
        ordered[round(0.99 * (len(ordered) - 1))],
        ordered[-1],
    )


def summarize_rows(
    records: tuple[SurveyRecord, ...],
    *,
    min_return_bits: float,
    top_rows: int,
) -> tuple[RowSummary, ...]:
    """Summarize natural row groups by count and high-return floor."""
    grouped: dict[tuple[int, int], list[SurveyRecord]] = {}
    for record in records:
        grouped.setdefault((record.length, record.odd_steps), []).append(record)
    summaries = []
    for (length, odd_steps), group in grouped.items():
        floor_values = tuple(
            record.floor_ratio for record in group if record.floor_ratio is not None
        )
        high_q = tuple(record for record in group if record.return_bits >= min_return_bits)
        high_q_floors = tuple(
            record.floor_ratio for record in high_q if record.floor_ratio is not None
        )
        summaries.append(
            RowSummary(
                length=length,
                odd_steps=odd_steps,
                count=len(group),
                delta_bits=length - odd_steps * LOG2_THREE,
                returns=finite_profile(tuple(record.return_bits for record in group)),
                floors=finite_profile(floor_values),
                high_q_count=len(high_q),
                high_q_floor_top=max(high_q_floors) if high_q_floors else None,
            )
        )
    return tuple(
        sorted(
            summaries,
            key=lambda item: (
                -item.high_q_count,
                -item.count,
                abs(item.delta_bits),
                item.length,
                item.odd_steps,
            ),
        )[:top_rows]
    )


def format_float(value: float | None, *, digits: int = 3) -> str:
    """Format optional finite float."""
    if value is None:
        return "-"
    if value == float("inf"):
        return "inf"
    if value == float("-inf"):
        return "-inf"
    if not isfinite(value):
        return "-"
    return f"{value:.{digits}f}"


def format_profile(values: tuple[float, float, float, float]) -> str:
    """Format q50/q90/q99/top."""
    return "/".join(format_float(value) for value in values)


def scan_length(
    *,
    length: int,
    cap_bits: int,
    samples: int,
    keep_top: int,
    min_return_bits: float,
    progress_every: int,
    rng: random.Random,
) -> tuple[tuple[SurveyRecord, ...], tuple[SurveyRecord, ...]]:
    """Sample one high-row length."""
    ab_cache: dict[tuple[int, int], tuple[float, tuple[float, ...]] | None] = {}
    records: list[SurveyRecord] = []
    top_records: list[SurveyRecord] = []
    started = time.monotonic()
    for seen in range(1, samples + 1):
        start = random_start(cap_bits=cap_bits, rng=rng)
        word, terminal = first_window(start, length)
        record = score_record(
            length=length,
            cap_bits=cap_bits,
            start=start,
            terminal=terminal,
            word=word,
            ab_cache=ab_cache,
        )
        records.append(record)
        top_records.append(record)
        top_records.sort(
            key=lambda item: (
                item.return_bits,
                -abs(item.delta_bits),
                item.floor_ratio if item.floor_ratio is not None else -1.0,
            ),
            reverse=True,
        )
        del top_records[keep_top:]
        if progress_every and seen % progress_every == 0:
            elapsed = max(time.monotonic() - started, 1e-9)
            rate = seen / elapsed
            eta = (samples - seen) / rate if rate else float("inf")
            top_q = max(record.return_bits for record in records)
            high_q_count = sum(record.return_bits >= min_return_bits for record in records)
            print(
                f"[progress n={length} B={cap_bits}] seen={seen}/{samples} "
                f"top_Q={top_q:.3f} high_Q={high_q_count} "
                f"rate={rate:.1f}/s eta={eta / 60:.1f}m",
                file=sys.stderr,
                flush=True,
            )
    return tuple(records), tuple(top_records)


def write_records(path: Path, records: tuple[SurveyRecord, ...]) -> None:
    """Write retained top records."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "length",
        "cap_bits",
        "start",
        "terminal",
        "odd_steps",
        "delta_bits",
        "return_bits",
        "floor",
        "weighted_loss_bits",
        "mass_delay_proxy",
        "word",
    ]
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for record in records:
            writer.writerow(
                (
                    record.length,
                    record.cap_bits,
                    record.start,
                    record.terminal,
                    record.odd_steps,
                    f"{record.delta_bits:.17g}",
                    f"{record.return_bits:.17g}",
                    "" if record.floor_ratio is None else f"{record.floor_ratio:.17g}",
                    ""
                    if record.weighted_loss_bits is None
                    else f"{record.weighted_loss_bits:.17g}",
                    "" if record.mass_delay_proxy is None else f"{record.mass_delay_proxy:.17g}",
                    word_to_text(record.word),
                )
            )


def write_summary(path: Path, summaries: tuple[RowSummary, ...]) -> None:
    """Write row summaries."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "length",
        "odd_steps",
        "count",
        "delta_bits",
        "return_q50",
        "return_q90",
        "return_q99",
        "return_top",
        "floor_q50",
        "floor_q90",
        "floor_q99",
        "floor_top",
        "high_q_count",
        "high_q_floor_top",
    ]
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for summary in summaries:
            writer.writerow(
                (
                    summary.length,
                    summary.odd_steps,
                    summary.count,
                    f"{summary.delta_bits:.17g}",
                    *(f"{value:.17g}" for value in summary.returns),
                    *(f"{value:.17g}" for value in summary.floors),
                    summary.high_q_count,
                    "" if summary.high_q_floor_top is None else f"{summary.high_q_floor_top:.17g}",
                )
            )


def render_plot(records: tuple[SurveyRecord, ...], *, output: Path) -> None:
    """Render high-row survey scatter."""
    if not records:
        return
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    output.parent.mkdir(parents=True, exist_ok=True)
    lengths = tuple(sorted({record.length for record in records}))
    fig, axes = plt.subplots(len(lengths), 2, figsize=(12, 4.2 * len(lengths)), squeeze=False)
    fig.suptitle("Sampled Low-Entry High-Row Survey", fontsize=14)
    for row_index, length in enumerate(lengths):
        selected = tuple(record for record in records if record.length == length)
        ax = axes[row_index][0]
        ax.scatter(
            [record.delta_bits for record in selected],
            [record.return_bits for record in selected],
            s=12,
            alpha=0.45,
            edgecolors="none",
        )
        ax.axvline(0, color="#555555", linestyle="--", linewidth=1)
        ax.set_title(f"n={length}: return vs row delta")
        ax.set_xlabel(r"$n-u\log_2 3$")
        ax.set_ylabel("return quality Q")
        ax.grid(alpha=0.25)

        ax = axes[row_index][1]
        scored = tuple(record for record in selected if record.floor_ratio is not None)
        ax.scatter(
            [record.return_bits for record in scored],
            [record.floor_ratio for record in scored],
            c=[record.delta_bits for record in scored],
            cmap="coolwarm",
            s=12,
            alpha=0.6,
            edgecolors="none",
        )
        ax.set_title(f"n={length}: floor among positive AB rows")
        ax.set_xlabel("return quality Q")
        ax.set_ylabel("AB floor ratio")
        ax.grid(alpha=0.25)
    fig.tight_layout()
    fig.savefig(output, dpi=180)


def print_report(
    summaries: tuple[RowSummary, ...],
    top_records: tuple[SurveyRecord, ...],
    *,
    min_return_bits: float,
    summary_csv: Path | None,
    records_csv: Path | None,
    plot_path: Path | None,
) -> None:
    """Print markdown report."""
    print("# High-Row Low-Entry Survey")
    print()
    print(f"high-Q threshold: `{min_return_bits:g}`")
    print()
    print(
        "| n | u | count | delta | Q q50/q90/q99/top | floor q50/q90/q99/top | "
        "high-Q count | high-Q floor top |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---:|")
    for summary in summaries:
        print(
            f"| {summary.length} | {summary.odd_steps} | {summary.count} | "
            f"{summary.delta_bits:.3f} | {format_profile(summary.returns)} | "
            f"{format_profile(summary.floors)} | {summary.high_q_count} | "
            f"{format_float(summary.high_q_floor_top)} |"
        )
    print()
    print("## Top Return Samples")
    print()
    print("| rank | n | u | start | delta | Q | floor | loss | proxy delay |")
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for rank, record in enumerate(top_records, start=1):
        print(
            f"| {rank} | {record.length} | {record.odd_steps} | {record.start} | "
            f"{record.delta_bits:.3f} | {format_float(record.return_bits)} | "
            f"{format_float(record.floor_ratio)} | {format_float(record.weighted_loss_bits)} | "
            f"{format_float(record.mass_delay_proxy)} |"
        )
    print()
    if summary_csv is not None:
        print(f"summary csv: `{summary_csv}`")
    if records_csv is not None:
        print(f"records csv: `{records_csv}`")
    if plot_path is not None:
        print(f"plot: `{plot_path}`")


def parse_lengths(values: list[int] | None) -> tuple[int, ...]:
    """Return row lengths."""
    lengths = tuple(values or [1024, 2048, 4096])
    if any(length <= 0 for length in lengths):
        raise argparse.ArgumentTypeError("lengths must be positive")
    return lengths


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--length", action="append", type=int)
    parser.add_argument("--cap-bits", type=int, default=24)
    parser.add_argument("--samples", type=int, default=5000)
    parser.add_argument("--min-return-bits", type=float, default=5.0)
    parser.add_argument("--top-rows", type=int, default=20)
    parser.add_argument("--keep-top", type=int, default=25)
    parser.add_argument("--seed", type=int, default=2026061601)
    parser.add_argument("--progress-every", type=int, default=1000)
    parser.add_argument("--output-prefix", type=Path)
    parser.add_argument("--plot", type=Path)
    args = parser.parse_args()

    lengths = parse_lengths(args.length)
    if args.cap_bits <= 0:
        raise SystemExit("--cap-bits must be positive")
    if args.samples <= 0:
        raise SystemExit("--samples must be positive")
    if args.top_rows <= 0 or args.keep_top <= 0:
        raise SystemExit("--top-rows and --keep-top must be positive")
    if args.progress_every < 0:
        raise SystemExit("--progress-every must be nonnegative")

    rng = random.Random(args.seed)
    all_records: list[SurveyRecord] = []
    all_top: list[SurveyRecord] = []
    for length in lengths:
        records, top_records = scan_length(
            length=length,
            cap_bits=args.cap_bits,
            samples=args.samples,
            keep_top=args.keep_top,
            min_return_bits=args.min_return_bits,
            progress_every=args.progress_every,
            rng=rng,
        )
        all_records.extend(records)
        all_top.extend(top_records)
    summaries = summarize_rows(
        tuple(all_records),
        min_return_bits=args.min_return_bits,
        top_rows=args.top_rows,
    )
    all_top.sort(
        key=lambda item: (
            item.return_bits,
            -abs(item.delta_bits),
            item.floor_ratio if item.floor_ratio is not None else -1.0,
        ),
        reverse=True,
    )
    del all_top[args.keep_top :]

    summary_csv = None
    records_csv = None
    if args.output_prefix is not None:
        summary_csv = args.output_prefix.with_name(args.output_prefix.name + "_summary.csv")
        records_csv = args.output_prefix.with_name(args.output_prefix.name + "_top_records.csv")
        write_summary(summary_csv, summaries)
        write_records(records_csv, tuple(all_top))

    plot_path = args.plot
    if plot_path is not None:
        render_plot(tuple(all_records), output=plot_path)

    print_report(
        summaries,
        tuple(all_top),
        min_return_bits=args.min_return_bits,
        summary_csv=summary_csv,
        records_csv=records_csv,
        plot_path=plot_path,
    )


if __name__ == "__main__":
    main()
