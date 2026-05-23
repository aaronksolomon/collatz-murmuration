"""Rescore saved integer near-return candidates on frontier axes."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import random
import re
from collections import defaultdict
from dataclasses import dataclass
from math import log2
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.bridge_analysis import accelerated_integer_excursion, minimum_reciprocal_prefix_weight
from collatz.cycles import cycle_denominator, one_count, uniform_ab_parity_vector
from tools.probe_cycle_candidate_frontier import (
    format_range,
    pressure_score,
    range_summary,
    same_size_baseline,
)
from tools.probe_cycle_obstructions import factor_string
from tools.probe_floor_cokernel import floor_cokernel_records, sampled_fixed_row_words

SEED_RE = re.compile(r"^seed=(?P<seed>\d+)\b")
PAIR_RE = re.compile(
    r"pair indices=(?P<left>\d+):(?P<right>\d+) "
    r"values=(?P<left_value>\d+):(?P<right_value>\d+)"
)
TABLE_RE = re.compile(
    r"^\|\s*(?P<seed>\d+)\s*\|\s*"
    r"(?P<left_value>\d+):(?P<right_value>\d+)\s*\|"
)
FLOOR_RE = re.compile(r"excursion rule: stop at the first step below 2\*\*(?P<bits>\d+)")
MAX_STEPS_RE = re.compile(r"\bmax_steps (?P<steps>\d+)\b")


@dataclass(frozen=True)
class SavedNearReturn:
    """One replayable near-return record from a saved markdown report."""

    source: Path
    seed: int
    left_index: int
    right_index: int
    left_value: int
    right_value: int
    stop_below: int | None


@dataclass(frozen=True)
class RescoredWindow:
    """One saved near-return with exact replayed frontier data."""

    saved: SavedNearReturn
    word: tuple[int, ...]
    floor_ratio: float
    absorbed_gcd: int
    missing_denominator: int
    absorbed_bits: float
    pressure: float

    @property
    def row(self) -> tuple[int, int]:
        return len(self.word), one_count(self.word)

    @property
    def relative_gap(self) -> float:
        return abs(self.saved.right_value - self.saved.left_value) / min(
            self.saved.left_value, self.saved.right_value
        )


@dataclass(frozen=True)
class CohortSummary:
    """Aggregate rescoring summary for one source path and row."""

    source: Path
    row: tuple[int, int]
    windows: tuple[RescoredWindow, ...]
    count: int
    floor_range: tuple[float, float, float]
    absorbed_bits_range: tuple[float, float, float]
    pressure_range: tuple[float, float, float]
    relative_gap_range: tuple[float, float, float]
    max_gcd: int
    best_pressure: RescoredWindow
    baseline_absorbed_bits_range: tuple[float, float, float] | None
    baseline_pressure_range: tuple[float, float, float] | None


def stop_below_from_text(text: str) -> int | None:
    """Return an explicit floor parsed from a saved report, if present."""
    match = FLOOR_RE.search(text)
    if match is None:
        return None
    return 1 << int(match.group("bits"))


def max_steps_from_text(text: str) -> int:
    """Return the max-step replay budget parsed from a saved report."""
    match = MAX_STEPS_RE.search(text)
    if match is None:
        return 2000
    return int(match.group("steps"))


def locate_pair_indices(
    *,
    source: Path,
    seed: int,
    left_value: int,
    right_value: int,
    max_steps: int,
    stop_below: int | None,
) -> tuple[int, int]:
    """Replay a seed and locate a saved endpoint-value pair."""
    values, _ = accelerated_integer_excursion(seed, max_steps=max_steps, stop_below=stop_below)
    left_indices = [index for index, value in enumerate(values) if value == left_value]
    right_indices = [index for index, value in enumerate(values) if value == right_value]
    for left_index in left_indices:
        for right_index in right_indices:
            if left_index < right_index:
                return left_index, right_index
    raise ValueError(f"{source}: could not locate endpoint pair for seed {seed}")


def parse_saved_records(path: Path) -> tuple[SavedNearReturn, ...]:
    """Parse replayable near-return records from one markdown report."""
    text = path.read_text()
    stop_below = stop_below_from_text(text)
    max_steps = max_steps_from_text(text)
    records: dict[tuple[int, int, int], SavedNearReturn] = {}
    pending_seed: int | None = None
    for line in text.splitlines():
        table_match = TABLE_RE.match(line)
        if table_match is not None:
            seed = int(table_match.group("seed"))
            left_value = int(table_match.group("left_value"))
            right_value = int(table_match.group("right_value"))
            key = (seed, left_value, right_value)
            if key not in records:
                left_index, right_index = locate_pair_indices(
                    source=path,
                    seed=seed,
                    left_value=left_value,
                    right_value=right_value,
                    max_steps=max_steps,
                    stop_below=stop_below,
                )
                records[key] = SavedNearReturn(
                    source=path,
                    seed=seed,
                    left_index=left_index,
                    right_index=right_index,
                    left_value=left_value,
                    right_value=right_value,
                    stop_below=stop_below,
                )
            continue

        seed_match = SEED_RE.match(line)
        if seed_match is not None:
            pending_seed = int(seed_match.group("seed"))
            continue

        pair_match = PAIR_RE.search(line)
        if pair_match is None:
            continue
        if pending_seed is None:
            continue
        left_value = int(pair_match.group("left_value"))
        right_value = int(pair_match.group("right_value"))
        records[(pending_seed, left_value, right_value)] = SavedNearReturn(
            source=path,
            seed=pending_seed,
            left_index=int(pair_match.group("left")),
            right_index=int(pair_match.group("right")),
            left_value=left_value,
            right_value=right_value,
            stop_below=stop_below,
        )
        pending_seed = None
    return tuple(records.values())


def replay_word(record: SavedNearReturn) -> tuple[int, ...]:
    """Replay one saved seed and return the exact parity window."""
    values, _ = accelerated_integer_excursion(
        record.seed,
        max_steps=record.right_index,
        stop_below=record.stop_below,
    )
    if record.right_index >= len(values):
        raise ValueError(f"{record.source}: replay stopped before index {record.right_index}")
    if (
        values[record.left_index] != record.left_value
        or values[record.right_index] != record.right_value
    ):
        raise ValueError(
            f"{record.source}: replay mismatch for seed {record.seed} "
            f"indices {record.left_index}:{record.right_index}"
        )
    return tuple(value & 1 for value in values[record.left_index : record.right_index])


def rescore_record(record: SavedNearReturn) -> RescoredWindow | None:
    """Return frontier metrics for one replayed record, if its row is usable."""
    word = replay_word(record)
    denominator = cycle_denominator(word)
    if denominator <= 0:
        return None
    try:
        ab_word = uniform_ab_parity_vector(len(word), one_count(word))
    except ValueError:
        return None
    denominator_bits = log2(denominator)
    floor_record = floor_cokernel_records(
        (word,),
        denominator=denominator,
        ab_weight=minimum_reciprocal_prefix_weight(ab_word),
    )[0]
    return RescoredWindow(
        saved=record,
        word=word,
        floor_ratio=floor_record.floor_ratio,
        absorbed_gcd=floor_record.absorbed_gcd,
        missing_denominator=floor_record.missing_denominator,
        absorbed_bits=floor_record.absorbed_bits,
        pressure=pressure_score(floor_record, denominator_bits=denominator_bits),
    )


def baseline_for_row(
    *,
    length: int,
    odd_steps: int,
    sample_size: int,
    denominator: int,
    ab_weight: float,
    baseline_pool_size: int,
    baseline_samples: int,
    rng: random.Random,
) -> tuple[tuple[float, float, float] | None, tuple[float, float, float] | None]:
    """Return random same-size baseline ranges for one row."""
    if sample_size <= 0 or baseline_samples <= 0:
        return None, None
    pool_size = max(baseline_pool_size, sample_size)
    words = sampled_fixed_row_words(length, odd_steps, samples=pool_size, rng=rng)
    records = floor_cokernel_records(words, denominator=denominator, ab_weight=ab_weight)
    baseline = same_size_baseline(
        records,
        sample_size=sample_size,
        samples=baseline_samples,
        rng=rng,
        denominator_bits=log2(denominator),
    )
    if not baseline:
        return None, None
    return (
        range_summary(value for value, _ in baseline),
        range_summary(value for _, value in baseline),
    )


def summarize_cohort(
    windows: tuple[RescoredWindow, ...],
    *,
    baseline_pool_size: int,
    baseline_samples: int,
    rng: random.Random,
) -> CohortSummary:
    """Return one source-row aggregate summary."""
    if not windows:
        raise ValueError("cannot summarize an empty cohort")
    source = windows[0].saved.source
    row = windows[0].row
    denominator = cycle_denominator(windows[0].word)
    ab_word = uniform_ab_parity_vector(*row)
    baseline_absorbed, baseline_pressure = baseline_for_row(
        length=row[0],
        odd_steps=row[1],
        sample_size=len(windows),
        denominator=denominator,
        ab_weight=minimum_reciprocal_prefix_weight(ab_word),
        baseline_pool_size=baseline_pool_size,
        baseline_samples=baseline_samples,
        rng=rng,
    )
    return CohortSummary(
        source=source,
        row=row,
        windows=windows,
        count=len(windows),
        floor_range=range_summary(window.floor_ratio for window in windows),
        absorbed_bits_range=range_summary(window.absorbed_bits for window in windows),
        pressure_range=range_summary(window.pressure for window in windows),
        relative_gap_range=range_summary(window.relative_gap for window in windows),
        max_gcd=max(window.absorbed_gcd for window in windows),
        best_pressure=max(windows, key=lambda window: (window.pressure, window.floor_ratio)),
        baseline_absorbed_bits_range=baseline_absorbed,
        baseline_pressure_range=baseline_pressure,
    )


def discover_paths(paths: tuple[Path, ...]) -> tuple[Path, ...]:
    """Expand supplied files/directories into markdown paths."""
    discovered: list[Path] = []
    for path in paths:
        if path.is_dir():
            discovered.extend(sorted(path.glob("*.md")))
        elif path.exists():
            discovered.append(path)
    return tuple(discovered)


def rescore_paths(
    paths: tuple[Path, ...],
    *,
    baseline_pool_size: int,
    baseline_samples: int,
    seed: int,
) -> tuple[CohortSummary, ...]:
    """Parse, replay, rescore, and summarize saved reports."""
    groups: dict[tuple[Path, tuple[int, int]], list[RescoredWindow]] = defaultdict(list)
    for path in discover_paths(paths):
        for record in parse_saved_records(path):
            window = rescore_record(record)
            if window is None:
                continue
            groups[(path, window.row)].append(window)

    rng = random.Random(seed)
    summaries = [
        summarize_cohort(
            tuple(windows),
            baseline_pool_size=baseline_pool_size,
            baseline_samples=baseline_samples,
            rng=rng,
        )
        for _, windows in sorted(groups.items(), key=lambda item: (str(item[0][0]), item[0][1]))
    ]
    return tuple(summaries)


def aggregate_by_row(
    summaries: tuple[CohortSummary, ...],
) -> dict[tuple[int, int], tuple[RescoredWindow, ...]]:
    """Return unique rescored windows grouped by row across all source files."""
    grouped: dict[tuple[int, int], dict[tuple[int, int, int], RescoredWindow]] = defaultdict(dict)
    for summary in summaries:
        for window in summary.windows:
            key = (window.saved.seed, window.saved.left_value, window.saved.right_value)
            grouped[window.row][key] = window
    return {row: tuple(windows.values()) for row, windows in grouped.items()}


def print_row_aggregates(summaries: tuple[CohortSummary, ...]) -> None:
    """Print deduplicated all-source row summaries."""
    rows = aggregate_by_row(summaries)
    if not rows:
        return
    print()
    print("deduplicated row totals:")
    print(
        "| row | unique windows | floor min/med/max | absorbed bits min/med/max | "
        "pressure min/med/max | max gcd | best floor | best pressure seed |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---:|")
    for row, windows in sorted(rows.items()):
        best = max(windows, key=lambda window: (window.pressure, window.floor_ratio))
        print(
            f"| ({row[0]},{row[1]}) | {len(windows)} | "
            f"{format_range(range_summary(window.floor_ratio for window in windows), 3)} | "
            f"{format_range(range_summary(window.absorbed_bits for window in windows))} | "
            f"{format_range(range_summary(window.pressure for window in windows))} | "
            f"{max(window.absorbed_gcd for window in windows)} | "
            f"{max(window.floor_ratio for window in windows):.3f} | {best.saved.seed} |"
        )


def print_summaries(summaries: tuple[CohortSummary, ...]) -> None:
    """Print markdown summaries."""
    print("# Integer Near-Cycle Frontier Rescore")
    print()
    print(
        "| source | row | count | rel gap min/med/max | floor min/med/max | "
        "absorbed bits min/med/max | baseline absorbed max q10/50/90 | "
        "pressure min/med/max | baseline pressure max q10/50/90 | max gcd | "
        "best floor | best pressure seed |"
    )
    print("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for summary in summaries:
        best = summary.best_pressure
        source = summary.source.as_posix()
        if source.startswith("tmp/integer_near_cycles/"):
            source = source.removeprefix("tmp/integer_near_cycles/")
        print(
            f"| `{source}` | ({summary.row[0]},{summary.row[1]}) | {summary.count} | "
            f"{format_range(summary.relative_gap_range, 4)} | "
            f"{format_range(summary.floor_range, 3)} | "
            f"{format_range(summary.absorbed_bits_range)} | "
            f"{format_range(summary.baseline_absorbed_bits_range)} | "
            f"{format_range(summary.pressure_range)} | "
            f"{format_range(summary.baseline_pressure_range)} | "
            f"{summary.max_gcd} | {best.floor_ratio:.3f} | {best.saved.seed} |"
        )
    print()
    print("best pressure candidates:")
    for summary in summaries:
        best = summary.best_pressure
        denominator = cycle_denominator(best.word)
        source = summary.source.as_posix()
        if source.startswith("tmp/integer_near_cycles/"):
            source = source.removeprefix("tmp/integer_near_cycles/")
        word = "".join(map(str, best.word))
        if len(word) > 64:
            word = word[:64] + "..."
        factor_text = (
            factor_string(denominator)
            if denominator.bit_length() <= 64
            else f"{denominator.bit_length()} bits"
        )
        print(
            f"- `{source}` row=({summary.row[0]},{summary.row[1]}) "
            f"D_factors={factor_text} "
            f"seed={best.saved.seed} floor={best.floor_ratio:.3f} "
            f"gcd={best.absorbed_gcd} missing={best.missing_denominator} "
            f"absorbed_bits={best.absorbed_bits:.2f} pressure={best.pressure:.2f} "
            f"word=`{word}`"
        )
    print_row_aggregates(summaries)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "paths",
        nargs="*",
        type=Path,
        default=[Path("tmp/integer_near_cycles")],
    )
    parser.add_argument("--baseline-pool-size", type=int, default=5000)
    parser.add_argument("--baseline-samples", type=int, default=200)
    parser.add_argument("--seed", type=int, default=20260523)
    args = parser.parse_args()

    if args.baseline_pool_size <= 0:
        raise SystemExit("--baseline-pool-size must be positive")
    if args.baseline_samples < 0:
        raise SystemExit("--baseline-samples must be non-negative")

    print_summaries(
        rescore_paths(
            tuple(args.paths),
            baseline_pool_size=args.baseline_pool_size,
            baseline_samples=args.baseline_samples,
            seed=args.seed,
        )
    )


if __name__ == "__main__":
    main()
